# Helping with the list

[中文在下面](#一起完善这份清单)

Fixes are as welcome as new datasets. If you don't want to touch the files, open an issue, paste the link and say what's wrong or missing. That's enough.

## What fits

Open data on data.gov.sg that helps someone understand a piece of land, a building, a home or a neighbourhood in Singapore. Old data is fine if there's a good reason to keep it, as long as the row says it's old.

Please leave out anything scraped from property portals, anything behind a paywall, and links to government sites other than data.gov.sg. Most of them ask for written permission first.

## Adding or changing a row

1. Open `data/datasets.csv` and find the right section. For a new dataset, copy the row above it and fill in `section`, `name`, `name_zh`, `what`, `what_zh` and `dataset_id`. The ID is the part of the dataset's address that starts with `d_`. Leave the other columns empty.
2. Run `python scripts/build.py`. It gets the size, dates and agency from data.gov.sg, then rewrites the tables in both READMEs.
3. Send a pull request.

If you can't write one of the two languages, leave it blank and say so in the pull request.

`covers` fills itself in when data.gov.sg gives a start and an end year. Otherwise type the years, or `latest`.

## Writing the description

One or two plain sentences. Say what's inside, then the one thing you'd want to know before opening it, such as "stops in 2016" or "all the details are in one text field".

---

# 一起完善这份清单

新增数据集和改正错误都很欢迎。不想动文件的话，开一个 issue，贴上链接，说一句哪里不对或者缺了什么，就够了。

## 收什么

data.gov.sg 上的公开数据，只要能帮人看懂新加坡的一块地、一栋楼、一个家或者一个社区。旧数据也可以收，但要有留着的理由，并且在那一行写明它是旧的。

请不要放从房产网站抓来的数据、要付费才能看的内容，也不要放 data.gov.sg 以外的政府网站链接。它们大多要求先拿到书面许可。

## 怎么加，怎么改

1. 打开 `data/datasets.csv`，找到对应的主题。要加新的，就复制上面一行，填好 `section`、`name`、`name_zh`、`what`、`what_zh` 和 `dataset_id`。编号就是数据集网址里 `d_` 开头的那一串。其他几列留空。
2. 运行 `python scripts/build.py`。它会从 data.gov.sg 取回大小、日期和机构，再更新两份 README 里的表格。
3. 发一个 pull request。

只会写其中一种语言也没关系，另一种留空，在 pull request 里说一声就好。

如果 data.gov.sg 写了起止年份，`covers` 会自动填上。没有的话，自己填年份，或者填 `latest`。

## 介绍怎么写

一两句大白话就好。先说里面有什么，再说一件打开之前最该知道的事，比如“只到 2016 年”，或者“详情全挤在一个字段里”。
