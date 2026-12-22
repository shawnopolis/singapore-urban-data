"""Keeps the list in step with data.gov.sg. Plain Python, nothing to install.

    python scripts/build.py            refresh dates and sizes, then rewrite both READMEs
    python scripts/build.py --check    change nothing, just report problems

data/datasets.csv is the source. Edit a row there, run this, and the tables follow.
"""
import csv
import datetime
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CSV = ROOT / "data" / "datasets.csv"
API = "https://api-production.data.gov.sg/v2/public/api/datasets/{}/metadata"
PAGE = "https://data.gov.sg/datasets/{}/view"
GREEN = "2f7d4f"

# section key -> heading in each language, in the order they appear
SECTIONS = {
    "planning": ("Planning and zoning", "规划与用地"),
    "land": ("Land sales and ownership", "卖地与土地"),
    "hdb": ("HDB flats", "组屋"),
    "private": ("Private homes", "私宅"),
    "commercial": ("Offices, shops and factories", "办公、商铺与工业"),
    "building": ("Buildings and construction", "建筑与施工"),
    "people": ("People and households", "人口与家庭"),
    "transport": ("Getting around", "交通"),
    "green": ("Green space, water and climate", "绿地、水与气候"),
    "amenities": ("What's nearby", "周边设施"),
    "money": ("Taxes, rates and the economy", "税、利率与经济"),
}

# a line under the heading, only where it helps
NOTES = {
    "planning": (
        "All of these are map layers. URA describes the plan layers as indicative, so check the official Master Plan before you put money on a plot.",
        "这一组都是地图图层。市建局注明总蓝图的图层只供参考，真要对一块地下决定，请以官方总蓝图为准。",
    ),
    "people": (
        "“2025 survey” is the General Household Survey. Each of those tables has a twin from Census 2020. "
        "Search data.gov.sg for the same title if you want to compare the two.",
        "“2025 住户调查”指 General Household Survey 2025。这些表在 2020 年人口普查里都有对应的一张，想对比的话，在 data.gov.sg 搜同样的标题就能找到。",
    ),
}

# official agency name -> short name in each language
AGENCIES = {
    "Building and Construction Authority": ("BCA", "建设局"),
    "Council For Estate Agencies": ("CEA", "房地产代理理事会"),
    "Early Childhood Development Agency": ("ECDA", "幼培署"),
    "Energy Market Authority": ("EMA", "能源市场管理局"),
    "Hotels Licensing Board": ("Hotels Licensing Board", "酒店执照局"),
    "Housing & Development Board": ("HDB", "建屋局"),
    "Inland Revenue Authority of Singapore": ("IRAS", "税务局"),
    "JTC Corporation": ("JTC", "裕廊集团"),
    "Land Transport Authority": ("LTA", "陆交局"),
    "Ministry of Education": ("MOE", "教育部"),
    "Ministry of Health": ("MOH", "卫生部"),
    "National Environment Agency": ("NEA", "环境局"),
    "National Heritage Board": ("NHB", "文物局"),
    "National Parks Board": ("NParks", "公园局"),
    "PUB, Singapore's national water agency": ("PUB", "公用事业局"),
    "People's Association": ("PA", "人民协会"),
    "Singapore Department of Statistics": ("SingStat", "统计局"),
    "Singapore Land Authority": ("SLA", "土地管理局"),
    "Sport Singapore": ("SportSG", "体育理事会"),
    "Urban Redevelopment Authority": ("URA", "市建局"),
}

# the few "covers" values that need translating
COVERS_ZH = {
    "latest": "最新版",
    "latest quarter": "最近一季",
    "right now": "此刻",
    "2025 survey": "2025 住户调查",
    "FY2025": "2025 财年",
    "Q4 2025": "2025 年第四季",
}


def read_rows():
    with open(CSV, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def write_rows(rows):
    with open(CSV, "w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def fetch(dataset_id):
    """Ask data.gov.sg about one dataset. Returns None if it is gone."""
    request = urllib.request.Request(API.format(dataset_id), headers={"User-Agent": "Mozilla/5.0"})
    for attempt in range(5):
        try:
            with urllib.request.urlopen(request, timeout=20) as reply:
                return json.load(reply)["data"]
        except urllib.error.HTTPError as error:
            if error.code == 404:
                return None
            time.sleep(2 + attempt)  # 429 means slow down
        except OSError:
            time.sleep(1 + attempt)
    raise SystemExit(f"data.gov.sg did not answer for {dataset_id}. Try again later.")


def refresh(rows):
    """Update the facts we don't write by hand. Returns a list of things a person should look at."""
    problems = []
    with ThreadPoolExecutor(5) as pool:
        answers = list(pool.map(lambda row: fetch(row["dataset_id"]), rows))
    for row, data in zip(rows, answers):
        if not data:
            problems.append(f"gone: {row['name']} ({row['url']})")
            continue
        if data.get("isDeprecated"):
            problems.append(f"marked as deprecated: {row['name']} ({row['url']})")
        if row["official_name"] not in ("", data["name"].strip()):
            problems.append(f"renamed: {row['official_name']} -> {data['name'].strip()}")
        size = (data.get("datasetSize") or 0) / 1e6
        row.update(
            official_name=data["name"].strip(),
            agency=data["managedBy"],
            format=data["format"],
            updated=data["lastUpdatedAt"][:10],
            size_mb=f"{size:.1f}" if size >= 0.05 else "",
            url=PAGE.format(row["dataset_id"]),
        )
        # "1990–2026" follows the catalogue when both start in the same year. Anything else,
        # such as "latest", was typed in and stays as it is.
        start, end = [(data.get(key) or "")[:4] for key in ("coverageStart", "coverageEnd")]
        if end and re.fullmatch(rf"({start}–\d{{4}})?", row["covers"]):
            row["covers"] = start if start == end else f"{start}–{end}"
        if not row["covers"]:
            problems.append(f"needs its years typed in: {row['name']}")
        if row["section"] not in SECTIONS:
            problems.append(f"left out, because there's no section called {row['section']!r}: {row['name']}")
    return problems


def table_row(row, zh):
    """Two columns only, so the tables stay readable on a phone. The small print goes under the description."""
    covers, date = row["covers"], datetime.date.fromisoformat(row["updated"])
    if zh:
        covers = COVERS_ZH.get(covers, covers.replace("now", "今"))
        updated = "实时" if row["format"] == "API" else f"{date:%Y-%m} 更新"
    else:
        covers = covers[:1].upper() + covers[1:]
        updated = "live" if row["format"] == "API" else f"updated {date:%b} {date.year}"
    size = f" {row['size_mb']} MB" if row["size_mb"] else ""
    agency = AGENCIES.get(row["agency"], (row["agency"],) * 2)[zh]
    details = [covers, updated, row["format"].replace("GEOJSON", "GeoJSON") + size, agency]
    # let the line break at the dots, not inside "24.5 MB" or "2017–2026"
    small = " · ".join(detail.replace(" ", "&nbsp;").replace("–", "–\u2060") for detail in details if detail)
    name, what = row["name"], row["what"]
    if zh:  # fall back to English if nobody has translated the row yet
        name, what = row["name_zh"] or name, row["what_zh"] or what
    return f"| [**{name}**]({row['url']}) | {what}<br><sub>{small}</sub> |"


def anchor(heading):
    """The #link GitHub makes from a heading."""
    return re.sub(r"[^\w\- ]", "", heading.lower()).replace(" ", "-")


def build_list(rows, zh):
    groups = {key: [row for row in rows if row["section"] == key] for key in SECTIONS}
    lines = [" · ".join(f"[{heading[zh]}](#{anchor(heading[zh])})" for heading in SECTIONS.values()), ""]
    head = "| 数据集 | 里面有什么 |" if zh else "| Dataset | What's inside |"
    top = "回到目录" if zh else "Back to the sections"
    for key, group in groups.items():
        lines += [f"### {SECTIONS[key][zh]}", ""]
        if key in NOTES:
            lines += [NOTES[key][zh], ""]
        lines += [head, "|:--|:--|"] + [table_row(row, zh) for row in group]
        lines += ["", f"<p align=\"right\"><sub><a href=\"#{'清单' if zh else 'the-list'}\">{top}</a></sub></p>", ""]
    return "\n".join(lines).rstrip()


def build_badges(rows, zh, today):
    def badge(label, value, alt):
        text = "-".join(urllib.parse.quote(part.replace("-", "--")) for part in (label, value))
        return f'<img alt="{alt}" src="https://img.shields.io/badge/{text}-{GREEN}">'

    count = str(len(rows))
    if zh:
        date = f"{today:%Y-%m-%d}"
        return "\n".join([badge("数据集", count, f"{count} 个数据集"), badge("最近核对", date, f"最近核对：{date}"),
                          badge("许可", "CC BY 4.0", "许可：CC BY 4.0")])
    date = f"{today.day} {today:%b %Y}"
    return "\n".join([badge("datasets", count, f"{count} datasets"), badge("last checked", date, f"Last checked {date}"),
                      badge("licence", "CC BY 4.0", "Licence: CC BY 4.0")])


def fill(text, name, content):
    """Replace whatever sits between <!-- name --> and <!-- /name -->."""
    pattern = re.compile(rf"(<!-- {name} -->\n).*?(<!-- /{name} -->)", re.S)
    if not pattern.search(text):
        raise SystemExit(f"Missing the <!-- {name} --> markers in a README.")
    return pattern.sub(lambda m: f"{m[1]}{content}\n{m[2]}", text)


def stray_links(rows):
    """Dataset links written by hand in the READMEs should also be rows in the CSV."""
    known = {row["dataset_id"] for row in rows}
    for path in ROOT.glob("README*.md"):
        for dataset_id in set(re.findall(r"datasets/(d_\w+)", path.read_text(encoding="utf-8"))) - known:
            yield f"{path.name} links to {dataset_id}, which isn't in datasets.csv"


def main():
    check_only = "--check" in sys.argv
    rows = read_rows()
    problems = refresh(rows) + list(stray_links(rows))
    if not check_only:
        write_rows(rows)
        today = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).date()  # Singapore time
        for zh, name in enumerate(["README.md", "README.zh-CN.md"]):
            path = ROOT / name
            text = path.read_text(encoding="utf-8")
            text = fill(text, "badges", build_badges(rows, zh, today))
            text = fill(text, "list", "\n" + build_list(rows, zh) + "\n")
            path.write_text(text, encoding="utf-8", newline="\n")
    print(f"{len(rows)} datasets checked, {len(problems)} to look at.")
    for problem in problems:
        print(" -", problem)
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
