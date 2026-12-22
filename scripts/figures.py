"""Draws the pictures in the READMEs from data.gov.sg. Plain Python, nothing to install.

    python scripts/figures.py
"""
import datetime
import json
import re
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
IMAGES = ROOT / "images"
API = "https://data.gov.sg/api/action/datastore_search?limit=1000&resource_id="

FLATS = "d_06d2fe53728d2d971f1a8beae3c882d9"           # HDB flats in each town
HDB_PRICES = "d_14f63e595975691e7c24a27ae4c07c79"      # HDB Resale Price Index
PRIVATE_PRICES = "d_97f8a2e995022d311c6c68cfda6d034c"  # private home price index

# From west to east, going by the median position of each town's HDB car parks.
TOWNS = {
    "Jurong West": "裕廊西", "Tengah": "登加", "Jurong East": "裕廊东", "Choa Chu Kang": "蔡厝港",
    "Bukit Batok": "武吉巴督", "Clementi": "金文泰", "Bukit Panjang": "武吉班让", "Bukit Timah": "武吉知马",
    "Woodlands": "兀兰", "Queenstown": "女皇镇", "Bukit Merah": "红山", "Sembawang": "三巴旺", "Yishun": "义顺",
    "Ang Mo Kio": "宏茂桥", "Bishan": "碧山", "Central Area": "市中心", "Toa Payoh": "大巴窑",
    "Kallang/Whampoa": "加冷黄埔", "Serangoon": "实龙岗", "Geylang": "芽笼", "Hougang": "后港", "Sengkang": "盛港",
    "Punggol": "榜鹅", "Marine Parade": "马林百列", "Bedok": "勿洛", "Tampines": "淡滨尼", "Pasir Ris": "巴西立",
}

FONTS = {
    "en": "-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans',Helvetica,Arial,sans-serif",
    "zh": "-apple-system,BlinkMacSystemFont,'Segoe UI','PingFang SC','Microsoft YaHei','Noto Sans CJK SC',sans-serif",
}

COVER = {
    "light": dict(sky=("#e3f1e6", "#f7fbf7"), water="#d9ebdd", sun="#fff0bd", ground="#b3d3bb", window="#f6fcf6",
                  walls=("#2f7d4f", "#5ba679", "#3f8f60", "#7bbd94"), bushes=("#93cba5", "#b0dabd"),
                  ink="#24513a", soft="#4d7560"),
    "dark": dict(sky=("#0b1611", "#152a1e"), water="#0f1f17", sun="#ece6c4", ground="#2b4a38", window="#f7e8ae",
                 walls=("#23573a", "#37784f", "#2b6745", "#478a61"), bushes=("#1d4a31", "#285c3e"),
                 ink="#d5e8da", soft="#93b5a0"),
}

CHART = {
    "light": dict(page="#ffffff", grid="#e3e9e4", axis="#9aa89f", ink="#1f2d25", soft="#5b6b61",
                  hdb="#17603a", private="#cf7a1e"),
    "dark": dict(page="#0d1117", grid="#26302a", axis="#5d6b62", ink="#e6ede8", soft="#9dafa4",
                 hdb="#5fcf90", private="#d0771f"),
}

WORDS = {
    "en": dict(key="= 1,000 flats", cover="HDB homes by town, December {year}",
               prices="HDB resale prices and private home prices", base="Price index, first quarter of 2009 = 100",
               private="Private homes", hdb="HDB resale", latest="{value:g} in {q}Q{year}",
               source="Data: HDB and URA, from data.gov.sg"),
    "zh": dict(key="= 1,000 套组屋", cover="各市镇的组屋数量，{year} 年 12 月",
               prices="组屋转售价和私宅价格", base="价格指数，2009 年第一季 = 100",
               private="私宅", hdb="组屋转售", latest="{year} 年第 {q} 季 {value:g}",
               source="数据来自建屋局和市建局，取自 data.gov.sg"),
}


def read(dataset_id):
    request = urllib.request.Request(API + dataset_id, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(request, timeout=30) as reply:
        return json.load(reply)["result"]["records"]


def text(x, y, words, size, colour, extra=""):
    return f'<text x="{x:g}" y="{y:g}" font-size="{size}" fill="{colour}" {extra}>{words}</text>'


def svg(width, height, label, lang, parts):
    return "\n".join([
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" role="img" aria-label="{label}" '
        f'font-family="{FONTS[lang]}">', *parts, "</svg>", ""])


# ---- cover: one window for every 1,000 flats ----

def draw_cover(flats, year, theme, lang):
    c, words = COVER[theme], WORDS[lang]
    ground = 352                               # where the blocks stand
    width, height = 1280, ground + (160 if lang == "en" else 112)
    margin, wall = 30, 36                      # wall is how wide each block is
    slot = (width - 2 * margin) / len(TOWNS)   # each town gets the same strip of land
    floor, deck = 11.6, 13                     # height of a floor, and of the open ground floor

    out = [
        f'<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["sky"][0]}"/>'
        f'<stop offset="1" stop-color="{c["sky"][1]}"/></linearGradient>'
        f'<clipPath id="card"><rect width="{width}" height="{height}" rx="20"/></clipPath></defs>',
        '<g clip-path="url(#card)">',
        f'<rect width="{width}" height="{ground}" fill="url(#sky)"/>',
        f'<circle cx="{margin + 7.5 * slot:g}" cy="122" r="46" fill="{c["sun"]}"/>',
        f'<rect y="{ground}" width="{width}" height="{height - ground}" fill="{c["water"]}"/>',
        f'<rect y="{ground}" width="{width}" height="4" fill="{c["ground"]}"/>',
    ]
    for i, (town, chinese) in enumerate(TOWNS.items()):
        left = margin + i * slot + (slot - wall) / 2
        middle = left + wall / 2
        windows = round(flats[town] / 1000)
        floors = -(-windows // 4)              # four windows on each floor, rounded up
        base = ground - deck
        roof = base - floors * floor - 5
        if i % 2:                              # a bush in every other gap
            size = 7 + i % 3
            out.append(f'<circle cx="{left - 5:g}" cy="{ground - size:g}" r="{size}" fill="{c["bushes"][i % 4 // 2]}"/>')
        # water tank, walls, then the pillars of the void deck
        pillars = "".join(f"M{left + x:g} {base - 1:g}h4v{deck + 1}h-4z" for x in (0, 10.7, 21.3, 32))
        out.append(f'<path fill="{c["walls"][i % 4]}" d="M{left + 11:g} {roof + 1:g}v-6h14v6z'
                   f'M{left:g} {base:g}V{roof + 2:g}q0 -2 2 -2h{wall - 4}q2 0 2 2V{base:g}z{pillars}"/>')
        panes = "".join(f"M{left + 4 + n % 4 * 7.6:g} {base - (n // 4 + 1) * floor:g}h5.2v7.6h-5.2z" for n in range(windows))
        out.append(f'<path fill="{c["window"]}" d="{panes}"/>')
        if lang == "en":                       # names read upwards, like a reflection
            out.append(text(0, 0, town, 16.5, c["ink"],
                            f'text-anchor="end" transform="translate({middle + 5.5:g} {ground + 16}) rotate(-90)"'))
        else:                                  # one character under another
            column = "".join(f'<tspan x="{middle:g}" y="{ground + 29 + n * 21}">{character}</tspan>'
                             for n, character in enumerate(chinese))
            out.append(text(middle, ground, column, 17.5, c["ink"], 'text-anchor="middle"'))
    title = words["cover"].format(year=year)
    out += [
        f'<rect x="{margin + 5}" y="31" width="24" height="24" rx="4" fill="{c["walls"][0]}"/>',
        f'<rect x="{margin + 13}" y="37" width="8" height="12" fill="{c["window"]}"/>',
        text(margin + 39, 49.5, f'<tspan font-weight="600">{words["key"]}</tspan>'
                                f'<tspan dx="12" fill="{c["soft"]}">{title}</tspan>', 18, c["ink"]),
        "</g>",
    ]
    return svg(width, height, title, lang, out)


# ---- chart: two price indices, both 100 in 1Q2009 ----

def draw_prices(hdb, private, theme, lang):
    c, words = CHART[theme], WORDS[lang]
    width, height = 720, 412
    left, right, top, bottom = 40, 576, 84, 350
    first, last = 1990, max(hdb)[0] + 1

    def x(quarter):
        return left + (quarter[0] + (quarter[1] - 1) / 4 - first) / (last - first) * (right - left)

    ceiling = int(-(-max(*hdb.values(), *private.values()) // 50) * 50)

    def y(value):
        return bottom - value / ceiling * (bottom - top)

    out = [
        f'<rect width="{width}" height="{height}" fill="{c["page"]}"/>',
        text(4, 24, words["prices"], 19, c["ink"], 'font-weight="600"'),
        text(4, 49, words["base"], 15, c["soft"]),
    ]
    for value in range(0, ceiling + 1, 50):
        out.append(f'<path d="M{left} {y(value):g}H{right}" stroke="{c["axis"] if value == 0 else c["grid"]}"/>')
        out.append(text(left - 8, y(value) + 5, value, 14, c["soft"], 'text-anchor="end"'))
    for year in range(first, last, 5):
        out.append(text(x((year, 1)), bottom + 22, year, 14, c["soft"], 'text-anchor="middle"'))

    ends = []
    for name, series in (("private", private), ("hdb", hdb)):
        points = sorted((quarter, value) for quarter, value in series.items() if quarter[0] >= first)
        line = "L".join(f"{x(quarter):.1f} {y(value):.1f}" for quarter, value in points)
        out.append(f'<path d="M{line}" fill="none" stroke="{c[name]}" stroke-width="2.5" '
                   'stroke-linejoin="round" stroke-linecap="round"/>')
        quarter, value = points[-1]
        out.append(f'<circle cx="{x(quarter):.1f}" cy="{y(value):.1f}" r="4.5" fill="{c[name]}" '
                   f'stroke="{c["page"]}" stroke-width="2"/>')
        ends.append([y(value), words[name], words["latest"].format(value=value, year=quarter[0], q=quarter[1])])
    # names at the line ends, nudged apart so they don't touch
    ends.sort()
    overlap = 44 - (ends[1][0] - ends[0][0])
    if overlap > 0:
        ends[0][0] -= overlap / 2
        ends[1][0] += overlap / 2
    for level, name, latest in ends:
        out.append(text(right + 10, level + 1, name, 15, c["ink"], 'font-weight="600"'))
        out.append(text(right + 10, level + 19, latest, 13.5, c["soft"]))
    out.append(text(4, height - 8, words["source"], 13, c["soft"]))
    return svg(width, height, f'{words["prices"]}. {words["base"]}', lang, out)


def by_quarter(rows):
    """{"quarter": "2009-Q1", "index": "100"} -> {(2009, 1): 100.0}"""
    return {(int(row["quarter"][:4]), int(row["quarter"][-1])): float(row["index"]) for row in rows}


def stamp_date():
    """The licence asks for the date the data was accessed, so write today's into both READMEs."""
    today = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8)))  # Singapore time
    dates = {"README.md": f"{today.day} {today:%B %Y}",
             "README.zh-CN.md": f"{today.year} 年 {today.month} 月 {today.day} 日"}
    for name, date in dates.items():
        path = ROOT / name
        page = path.read_text(encoding="utf-8")
        page = re.sub(r"(<!-- accessed -->).*?(<!-- /accessed -->)", rf"\g<1>{date}\g<2>", page)
        path.write_text(page, encoding="utf-8", newline="\n")


def main():
    IMAGES.mkdir(exist_ok=True)

    # The table lists every town once for all flats, then again for each flat type. Only the first block is needed.
    rows = read(FLATS)[:len(TOWNS) + 1]
    year = max(key for key in rows[0] if key.isdigit())
    flats = {row["DataSeries"].strip(): int(row[year]) for row in rows}
    total = flats.pop("Total Residential Units")
    if set(flats) != set(TOWNS) or sum(flats.values()) != total:
        raise SystemExit("The towns don't add up to the total. Has the table changed?")

    hdb = by_quarter(read(HDB_PRICES))
    private = by_quarter(row for row in read(PRIVATE_PRICES) if row["property_type"] == "All Residential")

    for lang, tag in (("en", ""), ("zh", "zh-")):
        for theme in ("light", "dark"):
            for name, drawing in (("cover", draw_cover(flats, year, theme, lang)),
                                  ("prices", draw_prices(hdb, private, theme, lang))):
                (IMAGES / f"{name}-{tag}{theme}.svg").write_text(drawing, encoding="utf-8", newline="\n")
    stamp_date()
    print(f"Drew the cover (December {year}) and the price chart (up to {max(hdb)[1]}Q{max(hdb)[0]}).")


if __name__ == "__main__":
    main()
