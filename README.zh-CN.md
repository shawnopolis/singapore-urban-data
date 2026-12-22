<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="images/cover-zh-dark.svg">
    <img alt="新加坡 27 个组屋市镇的天际线，从西到东排列。每扇窗代表该市镇的一千套组屋。" src="images/cover-zh-light.svg" width="100%">
  </picture>
</p>

<h1 align="center">新加坡规划和房地产公开数据清单</h1>

<p align="center">
  想了解新加坡的土地、房子和社区，先从这些公开数据看起。
</p>

<p align="center">
  <a href="README.md">English</a> · <b>简体中文</b>
</p>

<p align="center">
<!-- badges -->
<img alt="156 个数据集" src="https://img.shields.io/badge/%E6%95%B0%E6%8D%AE%E9%9B%86-156-2f7d4f">
<img alt="最近核对：2026-12-22" src="https://img.shields.io/badge/%E6%9C%80%E8%BF%91%E6%A0%B8%E5%AF%B9-2026--12--22-2f7d4f">
<img alt="许可：CC BY 4.0" src="https://img.shields.io/badge/%E8%AE%B8%E5%8F%AF-CC%20BY%204.0-2f7d4f">
<!-- /badges -->
</p>

新加坡政府在 data.gov.sg 上放了 5,600 多个数据集。如果你关心的是土地、房子，或者这座城市怎么运转，真正用得上的大概 150 个。这份清单把它们挑出来，按主题排好，每个都写了里面有什么、覆盖哪些年份、最近什么时候更新。

上面那条天际线也是用真实数据画的：从西到东 27 个组屋市镇，一扇窗代表一千套组屋。

## 从问题找数据

| 你想知道 | 打开这个 |
|:--|:--|
| 这块地能盖什么？ | [2025 总蓝图用地图](https://data.gov.sg/datasets/d_7a03324bed531cdff76a16239b0e84e1/view)，再看[建筑限高](https://data.gov.sg/datasets/d_0720d955bce304046d173d9e2a309652/view) |
| 附近的地，开发商当年花多少钱拿的？ | [市建局 1967 年以来卖出的地块](https://data.gov.sg/datasets/d_0e2b42f98535686282031a42c9c7b05a/view) |
| 这条街的组屋卖多少钱？ | [组屋转售价](https://data.gov.sg/datasets/d_8b84c4ee58e3cfc0ece0d773c8ca6abc/view) |
| 在这里租房要多少钱？ | [组屋租金](https://data.gov.sg/datasets/d_c9f57187485a850908655db0e8cfe651/view)，或者[各公寓项目租金](https://data.gov.sg/datasets/d_149ac00a2734bb0a03867bbe2ec0e7b0/view) |
| 接下来还有多少新房？ | [私宅未来供应](https://data.gov.sg/datasets/d_055b6549444dedb341c50805d9682a41/view)和[在建组屋](https://data.gov.sg/datasets/d_e4aaf26891bfe398666f7a96fe81a972/view) |
| 这一带住着什么人？ | [居民的年龄和性别](https://data.gov.sg/datasets/d_c5001956eb3cba0d6805f7c28f53d4db/view)，还有[家庭收入](https://data.gov.sg/datasets/d_f399acf41f283bc8d666880f31fe1d84/view) |
| 走到地铁站真的只要五分钟？ | [地铁站出口](https://data.gov.sg/datasets/d_b39d3a0871985372d7e1637193335da5/view) |
| 哪些地改了用途？ | 把 [2019 总蓝图](https://data.gov.sg/datasets/d_90d86daa5bfaa371668b84fa5f01424f/view)和 [2025 总蓝图](https://data.gov.sg/datasets/d_7a03324bed531cdff76a16239b0e84e1/view)叠在一起看 |
| 盖房子越来越贵了吗？ | [建材价格](https://data.gov.sg/datasets/d_29f7b431ad79f61f19a731a6a86b0247/view) |

## 用之前，先看这几条

这几个地方最容易弄错：

- **2025 总蓝图有两份用地图。** 一份停在 2025 年 12 月 1 日公布那天，另一份会跟着修订更新。想知道一块地现在的情况，用后面这份。
- **“更新”日期新，不代表数据新。** 乐龄服务那份文件写着 2024 年 6 月更新，里面的记录却停在 2016 年。请看每条下面写的年份。
- **组屋转售价分成五个文件。** 最早的两份按批准日期记录，后面三份按登记日期，所以 2012 年初接起来的地方别太当真。剩余地契从 2015 年才有。
- **2025 年住户调查用的还是 2019 年的边界。** 画地图时要配 2019 年的分区图，别用 2025 年的。
- **价格指数的起点不全一样。** 住宅是 2009 年第一季 = 100，办公和商铺是 1998 年第四季，厂房是 2012 年第四季。要放进同一张图，先换算到同一个起点。
- **统计局的表是横着的。** 每个季度或年份占一列，用之前先转成一行一条。
- **组屋停车场用的是另一套坐标。** 它用 SVY21（EPSG:3414），清单里的地图文件用的是普通经纬度。

## 清单

每条下面的小字依次是：覆盖的年份、最近更新时间、文件格式和大小、发布机构。

<!-- list -->

[规划与用地](#规划与用地) · [卖地与土地](#卖地与土地) · [组屋](#组屋) · [私宅](#私宅) · [办公、商铺与工业](#办公商铺与工业) · [建筑与施工](#建筑与施工) · [人口与家庭](#人口与家庭) · [交通](#交通) · [绿地、水与气候](#绿地水与气候) · [周边设施](#周边设施) · [税、利率与经济](#税利率与经济)

### 规划与用地

这一组都是地图图层。市建局注明总蓝图的图层只供参考，真要对一块地下决定，请以官方总蓝图为准。

| 数据集 | 里面有什么 |
|:--|:--|
| [**2025 用地图（随修订更新）**](https://data.gov.sg/datasets/d_7a03324bed531cdff76a16239b0e84e1/view) | 2025 总蓝图：全岛各地块的用途和容积率，修订后会跟着更新。想知道一块地现在能做什么，先开这份。<br><sub>最新版 · 2026-12&nbsp;更新 · GeoJSON&nbsp;189.8&nbsp;MB · 市建局</sub> |
| [**2025 用地图（公布版）**](https://data.gov.sg/datasets/d_a8c3546b26712e35021f3a681d0353ae/view) | 同一份总蓝图，停在 2025 年 12 月 1 日公布那天。适合当对比的起点。<br><sub>2025 · 2026-03&nbsp;更新 · GeoJSON&nbsp;189.6&nbsp;MB · 市建局</sub> |
| [**2019 用地图**](https://data.gov.sg/datasets/d_90d86daa5bfaa371668b84fa5f01424f/view) | 2019 总蓝图。和 2025 年的叠在一起，就能看出哪些地改了用途。<br><sub>2019 · 2026-10&nbsp;更新 · GeoJSON&nbsp;174.3&nbsp;MB · 市建局</sub> |
| [**2014 用地图**](https://data.gov.sg/datasets/d_6c3e60b98c170edc47024795330c1353/view) | 2014 总蓝图，再往前一版。<br><sub>2014 · 2026-12&nbsp;更新 · GeoJSON&nbsp;157.6&nbsp;MB · 市建局</sub> |
| [**2008 用地图**](https://data.gov.sg/datasets/d_7ea297b9bf38956bd553638e5db042cd/view) | 2008 总蓝图，主要字段一样。<br><sub>2008 · 2026-11&nbsp;更新 · GeoJSON&nbsp;142.3&nbsp;MB · 市建局</sub> |
| [**2003 用地图**](https://data.gov.sg/datasets/d_78c9a05019ea8594a657c192bddcd2d6/view) | 2003 总蓝图，清单里最早的一张用地图，适合看二十多年的变化。<br><sub>2003 · 2026-10&nbsp;更新 · GeoJSON&nbsp;133.1&nbsp;MB · 市建局</sub> |
| [**2025 分区**](https://data.gov.sg/datasets/d_704b5fbe9ee060fee8c73287ea023668/view) | 最小一级规划单元（subzone）的边界，附所属规划区和大区。<br><sub>2025 · 2026-12&nbsp;更新 · GeoJSON&nbsp;3.3&nbsp;MB · 市建局</sub> |
| [**2025 规划区**](https://data.gov.sg/datasets/d_2cc750190544007400b2cfd5d7f53209/view) | 比分区大一级，多数社区统计公布到这一级。<br><sub>2025 · 2025-12&nbsp;更新 · GeoJSON&nbsp;2.2&nbsp;MB · 市建局</sub> |
| [**2025 五大区**](https://data.gov.sg/datasets/d_4ce0038f7ac689652350bb91b7fb92ed/view) | 五个大区，画简单的地图用它就够了。<br><sub>2025 · 2025-12&nbsp;更新 · GeoJSON&nbsp;1.5&nbsp;MB · 市建局</sub> |
| [**2019 分区**](https://data.gov.sg/datasets/d_8594ae9ff96d0c708bc2af633048edfb/view) | 2025 年住户调查用的还是 2019 年的边界，做那份数据要配这张图。<br><sub>2019 · 2021-09&nbsp;更新 · GeoJSON&nbsp;3.2&nbsp;MB · 市建局</sub> |
| [**2019 规划区**](https://data.gov.sg/datasets/d_4765db0e87b9c86336792efe8a1f7a66/view) | 理由同上。<br><sub>2019 · 2019-12&nbsp;更新 · GeoJSON&nbsp;2.1&nbsp;MB · 市建局</sub> |
| [**建筑轮廓**](https://data.gov.sg/datasets/d_15dd877587e74558f4ca31e7b3fdcc09/view) | 总蓝图底图上的建筑轮廓，带建筑类型。<br><sub>最新版 · 2026-10&nbsp;更新 · GeoJSON&nbsp;59.7&nbsp;MB · 市建局</sub> |
| [**建筑限高**](https://data.gov.sg/datasets/d_0720d955bce304046d173d9e2a309652/view) | 每个受控区域最高能盖几层，或盖到海拔多少米。<br><sub>最新版 · 2026-09&nbsp;更新 · GeoJSON&nbsp;4.4&nbsp;MB · 市建局</sub> |
| [**有地住宅区**](https://data.gov.sg/datasets/d_70a5a4b67d9171dc0db6f6fd259a3215/view) | 哪里能建哪种有地住宅，限两层还是三层。优质洋房区也在里面。<br><sub>最新版 · 2025-12&nbsp;更新 · GeoJSON&nbsp;2.0&nbsp;MB · 市建局</sub> |
| [**城市设计指引范围**](https://data.gov.sg/datasets/d_48d61303f3b14f44a4113f310ffcde2b/view) | 有专门城市设计指引的片区，附每份指引的网址。<br><sub>最新版 · 2026-09&nbsp;更新 · GeoJSON&nbsp;0.2&nbsp;MB · 市建局</sub> |
| [**街区规划**](https://data.gov.sg/datasets/d_386e331f79c9fb331f32081fc5647439/view) | 新建筑要遵守同一份街区规划（street block plan）的地段。<br><sub>最新版 · 2026-09&nbsp;更新 · GeoJSON&nbsp;0.5&nbsp;MB · 市建局</sub> |
| [**保留区**](https://data.gov.sg/datasets/d_71dde3cffb001759a26674bbde7d888b/view) | 各保留区的名称和边界。<br><sub>最新版 · 2026-10&nbsp;更新 · GeoJSON&nbsp;1.0&nbsp;MB · 市建局</sub> |
| [**受保留建筑**](https://data.gov.sg/datasets/d_a328030a7344573a34fd92808cb5713c/view) | 受保留建筑本身的轮廓。<br><sub>最新版 · 2026-10&nbsp;更新 · GeoJSON&nbsp;6.0&nbsp;MB · 市建局</sub> |
| [**减少用车片区（car-lite）**](https://data.gov.sg/datasets/d_8e8e113bc395c408c2741a558d6f43af/view) | 以步行、骑车和公共交通为主来规划的片区。<br><sub>最新版 · 2025-12&nbsp;更新 · GeoJSON&nbsp;0.8&nbsp;MB · 市建局</sub> |
| [**规划中的公共空间**](https://data.gov.sg/datasets/d_1ad5ceeb3ac6ae6d25ba130c096bc12f/view) | 总蓝图要求提供公共空间的位置。<br><sub>最新版 · 2025-12&nbsp;更新 · GeoJSON&nbsp;0.1&nbsp;MB · 市建局</sub> |
| [**私人项目里的公共空间（POPS）**](https://data.gov.sg/datasets/d_414bfe55301b86a1715ff4f58dafb50e/view) | 私人项目里对公众开放的广场等空间，附面积、设施和业主。<br><sub>最新版 · 2025-09&nbsp;更新 · GeoJSON · 土地管理局</sub> |
| [**六边形网格，500 米**](https://data.gov.sg/datasets/d_c087309e1cec43d7547adf4b98dd0c75/view) | 现成的网格，方便把数据均匀地统计到图上。一共十种大小，从 20 米到 1,000 米。<br><sub>最新版 · 2025-01&nbsp;更新 · GeoJSON&nbsp;1.3&nbsp;MB · 市建局</sub> |
| [**底图：海岸线、公园和水体**](https://data.gov.sg/datasets/d_29f066d67df3eae91df8a42f443863c8/view) | 画一张干净的新加坡底图用得上。<br><sub>最新版 · 2026-12&nbsp;更新 · GeoJSON&nbsp;9.3&nbsp;MB · 土地管理局</sub> |
| [**底图：道路和等高线**](https://data.gov.sg/datasets/d_10480c0b59e65663dfae1028ff4aa8bb/view) | 快速路、主要道路、国界和等高线。文件很大。<br><sub>最新版 · 2026-10&nbsp;更新 · GeoJSON&nbsp;322.9&nbsp;MB · 土地管理局</sub> |

<p align="right"><sub><a href="#清单">回到目录</a></sub></p>

### 卖地与土地

| 数据集 | 里面有什么 |
|:--|:--|
| [**市建局 1967 年以来卖出的地块**](https://data.gov.sg/datasets/d_0e2b42f98535686282031a42c9c7b05a/view) | 近千块地，每块都有中标日期、中标者、中标价、投标数、容积率、楼面面积和地契年限。查政府卖地，先开这份。<br><sub>1967–⁠今 · 2026-12&nbsp;更新 · GeoJSON&nbsp;2.2&nbsp;MB · 市建局</sub> |
| [**市建局空地出售表**](https://data.gov.sg/datasets/d_e225b635fbe3ecf5b378447e4b517939/view) | 内容差不多，但是普通表格，还算好了每平方米楼面地价。只到 2016 年。<br><sub>1992–⁠2016 · 2024-06&nbsp;更新 · CSV&nbsp;0.1&nbsp;MB · 市建局</sub> |
| [**市建局保留建筑地块出售表**](https://data.gov.sg/datasets/d_1eefe4d027b4d59437321f25e00be9e7/view) | 市建局卖出的保留建筑地块，附中标者和价格。只到 2007 年。<br><sub>1987–⁠2007 · 2024-06&nbsp;更新 · CSV&nbsp;0.1&nbsp;MB · 市建局</sub> |
| [**土地管理局卖出的地块**](https://data.gov.sg/datasets/d_7a043a1e4dee8041cff62b2cdd152b03/view) | 招标或拍卖出去的国有土地，附中标者和价格。<br><sub>2002–⁠2026 · 2026-06&nbsp;更新 · CSV · 土地管理局</sub> |
| [**工业用地出售地块**](https://data.gov.sg/datasets/d_a751490a138b40eb13c48b0eb90e5c64/view) | 工业类政府售地的地块边界。里面的记录停在 2017 年，当历史资料看就好。<br><sub>2017 · 2024-06&nbsp;更新 · GeoJSON&nbsp;0.2&nbsp;MB · 裕廊集团</sub> |
| [**国有物业出租结果**](https://data.gov.sg/datasets/d_2057d332317dd0d045e392fe4e9aca57/view) | 每次招标谁租下来、月租多少，2017 年起还写了用途。只含非住宅。<br><sub>2004–⁠2025 · 2026-06&nbsp;更新 · CSV&nbsp;0.1&nbsp;MB · 土地管理局</sub> |
| [**闲置的国有土地和房屋**](https://data.gov.sg/datasets/d_408e0ce796d119ea87b93b2d3402e134/view) | 土地管理局还没租出去的土地和物业，附地址。<br><sub>最新版 · 2026-12&nbsp;更新 · GeoJSON&nbsp;8.7&nbsp;MB · 土地管理局</sub> |
| [**地籍图（每块地的边界）**](https://data.gov.sg/datasets/d_e7395d743076a2bcc487b0d12b9bf33b/view) | 全新加坡每块已测量土地的边界和地段编号，不含业主。<br><sub>最新版 · 2026-11&nbsp;更新 · GeoJSON&nbsp;144.9&nbsp;MB · 土地管理局</sub> |
| [**卖给私人的国有土地**](https://data.gov.sg/datasets/d_8e5a428ed5f672d184297d9abb243702/view) | 每个月卖出的总面积。<br><sub>2010–⁠2025 · 2026-06&nbsp;更新 · CSV · 土地管理局</sub> |
| [**私人房产登记文件数**](https://data.gov.sg/datasets/d_bca4d02876096ed574ca17af078c1f5a/view) | 每月登记的知会备忘（caveat）和其他文件数量，可以粗略看市场冷热。<br><sub>2010–⁠2025 · 2026-06&nbsp;更新 · CSV · 土地管理局</sub> |
| [**国土面积**](https://data.gov.sg/datasets/d_f74e5ee9575e98ba439bee67e8f9b097/view) | 1960 年起每年一个数，能看出填海一点点加出来的面积。<br><sub>1960–⁠2025 · 2026-06&nbsp;更新 · CSV · 土地管理局</sub> |
| [**填海面积（按工程）**](https://data.gov.sg/datasets/d_55b4740017623c1d5e884e0e06793e87/view) | 建屋局各填海工程的累计面积。<br><sub>1991–⁠2025 · 2026-01&nbsp;更新 · CSV · 建屋局</sub> |
| [**发展费分区图，2014**](https://data.gov.sg/datasets/d_9b76a25cbbec977b10830c2ee7cdbb4d/view) | 旧“发展费”用的分区图。2022 年 8 月起改收“土地增值费”（LBC），计算前请先核对土地管理局的现行分区。<br><sub>2014 · 2014-05&nbsp;更新 · GeoJSON&nbsp;1.2&nbsp;MB · 市建局</sub> |

<p align="right"><sub><a href="#清单">回到目录</a></sub></p>

### 组屋

| 数据集 | 里面有什么 |
|:--|:--|
| [**转售价，2017 年至今**](https://data.gov.sg/datasets/d_8b84c4ee58e3cfc0ece0d773c8ca6abc/view) | 每行一笔登记的转售，带楼号、街道、楼层段、面积、剩余地契和成交价。<br><sub>2017–⁠2026 · 2026-12&nbsp;更新 · CSV&nbsp;24.5&nbsp;MB · 建屋局</sub> |
| [**转售价，2015–2016**](https://data.gov.sg/datasets/d_ea9ed51da2787afaf8e51f827c304208/view) | 字段和上面一样。<br><sub>2015–⁠2016 · 2024-08&nbsp;更新 · CSV&nbsp;3.1&nbsp;MB · 建屋局</sub> |
| [**转售价，2012 年 3 月–2014**](https://data.gov.sg/datasets/d_2d5ff9ea31397b66239f245f57751537/view) | 同上，但没有剩余地契。<br><sub>2012–⁠2014 · 2024-08&nbsp;更新 · CSV&nbsp;4.2&nbsp;MB · 建屋局</sub> |
| [**转售价，2000–2012 年 2 月**](https://data.gov.sg/datasets/d_43f493c6c50d54243cc1eab0df142d6a/view) | 日期是批准日，不是登记日。没有剩余地契。<br><sub>2000–⁠2012 · 2024-08&nbsp;更新 · CSV&nbsp;29.4&nbsp;MB · 建屋局</sub> |
| [**转售价，1990–1999**](https://data.gov.sg/datasets/d_ebc5ab87086db484f88045b47411ebc5/view) | 日期是批准日。没有剩余地契。<br><sub>1990–⁠1999 · 2024-08&nbsp;更新 · CSV&nbsp;22.6&nbsp;MB · 建屋局</sub> |
| [**组屋转售价格指数**](https://data.gov.sg/datasets/d_14f63e595975691e7c24a27ae4c07c79/view) | 官方季度指数，2009 年第一季 = 100。<br><sub>1990–⁠2026 · 2026-10&nbsp;更新 · CSV · 建屋局</sub> |
| [**各市镇转售中位价**](https://data.gov.sg/datasets/d_b51323a474ba789fb4cc3db58a3116d4/view) | 每季一次，分房型。不想一笔笔算的时候用它。<br><sub>2007–⁠2026 · 2026-08&nbsp;更新 · CSV&nbsp;0.4&nbsp;MB · 建屋局</sub> |
| [**转售量**](https://data.gov.sg/datasets/d_02aa4bb51bc674f3a2d0b9bb6911d934/view) | 每季转售申请数，分房型。<br><sub>2007–⁠2026 · 2026-08&nbsp;更新 · CSV · 建屋局</sub> |
| [**租金，2021 年至今**](https://data.gov.sg/datasets/d_c9f57187485a850908655db0e8cfe651/view) | 每行一笔获批的出租，带楼号、房型和月租。租金由屋主自己申报，建屋局不核实。<br><sub>2021–⁠2026 · 2026-12&nbsp;更新 · CSV&nbsp;10.7&nbsp;MB · 建屋局</sub> |
| [**各市镇租金中位数**](https://data.gov.sg/datasets/d_23000a00c52996c55106084ed0339566/view) | 每季一次，分房型。<br><sub>2005–⁠2026 · 2026-10&nbsp;更新 · CSV&nbsp;0.4&nbsp;MB · 建屋局</sub> |
| [**新组屋售价**](https://data.gov.sg/datasets/d_2d493bdcc1d9a44828b6e71cb095b88d/view) | 各市镇、各房型新组屋的最低和最高售价，分津贴前和津贴后。<br><sub>2008–⁠2025 · 2026-12&nbsp;更新 · CSV · 建屋局</sub> |
| [**新组屋订购数**](https://data.gov.sg/datasets/d_e6079cb5bf0c2450372b1054f37e6e79/view) | 每个财政年度一个数。<br><sub>2008–⁠2025 · 2026-01&nbsp;更新 · CSV · 建屋局</sub> |
| [**公积金购屋津贴**](https://data.gov.sg/datasets/d_a223380e5856cf06f7eac223e5902230/view) | 每年多少户拿到津贴，分种类。<br><sub>2010–⁠2025 · 2026-12&nbsp;更新 · CSV · 建屋局</sub> |
| [**已完工和在建的组屋**](https://data.gov.sg/datasets/d_9bbcd0c9b0351c7f41c9bfdcdc746668/view) | 按市镇和年份统计的套数。<br><sub>2008–⁠2025 · 2026-12&nbsp;更新 · CSV&nbsp;0.1&nbsp;MB · 建屋局</sub> |
| [**各市镇组屋数量**](https://data.gov.sg/datasets/d_06d2fe53728d2d971f1a8beae3c882d9/view) | 每个市镇、每种房型，每年一次。封面就是用它画的。<br><sub>1996–⁠2025 · 2026-11&nbsp;更新 · CSV · 统计局</sub> |
| [**组屋楼栋资料**](https://data.gov.sg/datasets/d_17f5382f26140b1fdae0ba2ef6239d2f/view) | 每栋楼哪年建成、多少层、每种房型各几套。<br><sub>最新版 · 2026-10&nbsp;更新 · CSV&nbsp;1.0&nbsp;MB · 建屋局</sub> |
| [**组屋楼栋轮廓**](https://data.gov.sg/datasets/d_16b157c52ed637edd6ba1232e026258d/view) | 楼栋轮廓，带楼号和邮政编码。<br><sub>最新版 · 2026-11&nbsp;更新 · GeoJSON&nbsp;57.5&nbsp;MB · 建屋局</sub> |
| [**在建组屋轮廓**](https://data.gov.sg/datasets/d_e4aaf26891bfe398666f7a96fe81a972/view) | 正在建的组屋楼栋轮廓。<br><sub>最新版 · 2026-11&nbsp;更新 · GeoJSON&nbsp;4.9&nbsp;MB · 建屋局</sub> |

<p align="right"><sub><a href="#清单">回到目录</a></sub></p>

### 私宅

| 数据集 | 里面有什么 |
|:--|:--|
| [**私宅价格指数**](https://data.gov.sg/datasets/d_97f8a2e995022d311c6c68cfda6d034c/view) | 官方季度指数，分有地和非有地。2009 年第一季 = 100。<br><sub>1975–⁠2026 · 2026-10&nbsp;更新 · CSV · 市建局</sub> |
| [**各区域公寓价格指数**](https://data.gov.sg/datasets/d_f65e490a8ad430f60a9a3d9df2bff2a0/view) | 核心中央区、其他中央区和中央区以外的非有地私宅。<br><sub>2004–⁠2026 · 2026-10&nbsp;更新 · CSV · 市建局</sub> |
| [**私宅租金指数**](https://data.gov.sg/datasets/d_8e4c50283fb7052a391dfb746a05c853/view) | 分房产类型和区域，不含组屋。<br><sub>2004–⁠2026 · 2026-10&nbsp;更新 · CSV · 市建局</sub> |
| [**各公寓项目租金**](https://data.gov.sg/datasets/d_149ac00a2734bb0a03867bbe2ec0e7b0/view) | 大型公寓的租金中位数和上下四分位。只保留最近一季，想要历史数据得自己存。<br><sub>最近一季 · 2026-10&nbsp;更新 · CSV · 市建局</sub> |
| [**私宅成交量，全岛**](https://data.gov.sg/datasets/d_7c69c943d5f0d89d6a9a773d2b51f337/view) | 每季成交套数，分新售、楼花转售（sub sale）和转售。<br><sub>1999–⁠2026 · 2026-10&nbsp;更新 · CSV · 市建局</sub> |
| [**私宅成交量，核心中央区**](https://data.gov.sg/datasets/d_c287c8be114bfa7d055b27ab2c87de83/view) | 第 9、10、11 邮区，加上市中心（Downtown Core）和圣淘沙。<br><sub>2004–⁠2026 · 2026-10&nbsp;更新 · CSV · 市建局</sub> |
| [**私宅成交量，其他中央区**](https://data.gov.sg/datasets/d_5785799d63a9da091f4e0b456291eeb8/view) | 中央区里除核心以外的部分。<br><sub>2004–⁠2026 · 2026-10&nbsp;更新 · CSV · 市建局</sub> |
| [**私宅成交量，中央区以外**](https://data.gov.sg/datasets/d_1a7823f3d31e7db4b426833833762bab/view) | 中央区以外的所有地方。<br><sub>2004–⁠2026 · 2026-10&nbsp;更新 · CSV · 市建局</sub> |
| [**新盘推出量**](https://data.gov.sg/datasets/d_70824d34defde87d88faccc5d5b1c6ea/view) | 每季推出的未完工私宅，分区域。<br><sub>2004–⁠2026 · 2026-11&nbsp;更新 · CSV · 市建局</sub> |
| [**新盘售出量**](https://data.gov.sg/datasets/d_e1c5b0df62729e69c82716355ef295ba/view) | 每季卖出的未完工私宅，分区域。<br><sub>2004–⁠2026 · 2026-10&nbsp;更新 · CSV · 市建局</sub> |
| [**未售私宅**](https://data.gov.sg/datasets/d_84d05d45049108f0fd2e99b66bd19cfe/view) | 已获批但还没卖掉的私宅，分区域，也标明有没有推出。<br><sub>2006–⁠2026 · 2026-10&nbsp;更新 · CSV&nbsp;0.1&nbsp;MB · 市建局</sub> |
| [**私宅未来供应**](https://data.gov.sg/datasets/d_055b6549444dedb341c50805d9682a41/view) | 在建和规划中的私宅，分有地和非有地。不含执行共管公寓。<br><sub>1993–⁠2026 · 2026-11&nbsp;更新 · CSV · 统计局</sub> |
| [**私宅存量与空置**](https://data.gov.sg/datasets/d_01e3556fb916ca19a7e29fc39520fa78/view) | 总套数和空置套数，两个一除就是空置率。<br><sub>1988–⁠2026 · 2026-11&nbsp;更新 · CSV · 统计局</sub> |
| [**执行共管公寓推出与成交**](https://data.gov.sg/datasets/d_19c79027c2e6be3c39d637151bd2188d/view) | 每季的套数。<br><sub>2008–⁠2026 · 2026-10&nbsp;更新 · CSV · 市建局</sub> |
| [**执行共管公寓存量与未来供应**](https://data.gov.sg/datasets/d_361d4f4313d30951c76beaa343fd7ce1/view) | 现有多少、空着多少、还要建多少。<br><sub>2010–⁠2026 · 2026-11&nbsp;更新 · CSV · 统计局</sub> |
| [**每栋私宅的户数**](https://data.gov.sg/datasets/d_be71daeab5930f96b90ad2857454d876/view) | 每栋楼有多少户，带项目名、邮政编码和房产类型。<br><sub>2025&nbsp;年第四季 · 2026-02&nbsp;更新 · GeoJSON&nbsp;38.7&nbsp;MB · 市建局</sub> |
| [**房产经纪成交记录**](https://data.gov.sg/datasets/d_ee7e46d3c57f7865790704632b0aef71/view) | 组屋和私宅的买卖、租赁，带月份、地点和经纪代表哪一方。里面有经纪姓名，请当个人资料处理。<br><sub>2017–⁠今 · 2026-12&nbsp;更新 · CSV&nbsp;140.0&nbsp;MB · 房地产代理理事会</sub> |

<p align="right"><sub><a href="#清单">回到目录</a></sub></p>

### 办公、商铺与工业

| 数据集 | 里面有什么 |
|:--|:--|
| [**办公和商铺价格指数**](https://data.gov.sg/datasets/d_620ad30cf4aca7c1c25eb2eff9e4bedc/view) | 只含中央区，分市中心和边缘地带。1998 年第四季 = 100。<br><sub>1975–⁠2026 · 2026-11&nbsp;更新 · CSV · 统计局</sub> |
| [**办公租金指数**](https://data.gov.sg/datasets/d_0c8aa26a461084bdf712976aae1d810a/view) | 划分同上。<br><sub>1987–⁠2026 · 2026-11&nbsp;更新 · CSV · 统计局</sub> |
| [**商铺租金指数**](https://data.gov.sg/datasets/d_a6c0ffc105817820388fd7b46fc67b13/view) | 划分同上。<br><sub>2011–⁠2026 · 2026-11&nbsp;更新 · CSV · 统计局</sub> |
| [**厂房价格指数**](https://data.gov.sg/datasets/d_dce35e6697eadb9884f2e02af764e468/view) | 分多用户和单用户厂房。2012 年第四季 = 100。<br><sub>1975–⁠2026 · 2026-11&nbsp;更新 · CSV · 统计局</sub> |
| [**工业租金指数**](https://data.gov.sg/datasets/d_37e46b203bb77387328d25882247d000/view) | 厂房、仓库和商业园。<br><sub>1990–⁠2026 · 2026-11&nbsp;更新 · CSV · 统计局</sub> |
| [**现有与空置面积**](https://data.gov.sg/datasets/d_e9cc9d297b1cf8024cf99db4b12505cc/view) | 办公、商铺、厂房、仓库和商业园，分公共和私人部门。<br><sub>1988–⁠2026 · 2026-11&nbsp;更新 · CSV · 统计局</sub> |
| [**未来供应**](https://data.gov.sg/datasets/d_e47c0f0674b46981c4994d5257de5be4/view) | 同样几类空间的在建和规划面积，外加酒店客房。<br><sub>1991–⁠2026 · 2026-11&nbsp;更新 · CSV · 统计局</sub> |
| [**商业园用地**](https://data.gov.sg/datasets/d_7555d52fb87e75da7397bd65d4f107dd/view) | 商业园地块，带容积率。<br><sub>最新版 · 2026-07&nbsp;更新 · GeoJSON&nbsp;0.4&nbsp;MB · 裕廊集团</sub> |
| [**裕廊集团工业区**](https://data.gov.sg/datasets/d_0e6c5a63613b812b7240612c5d837a82/view) | 各工业区的名称和范围。<br><sub>最新版 · 2026-11&nbsp;更新 · GeoJSON&nbsp;1.6&nbsp;MB · 裕廊集团</sub> |
| [**裕廊集团临时出租的土地**](https://data.gov.sg/datasets/d_3023dc2a74607771e8e6196b304c9574/view) | 短期出租的地块，带用途和起止日期。<br><sub>最新版 · 2025-11&nbsp;更新 · GeoJSON&nbsp;0.5&nbsp;MB · 裕廊集团</sub> |
| [**酒店入住率和房价**](https://data.gov.sg/datasets/d_8e62605f0c1c948702b6ea0fe45242d3/view) | 每月一次，按酒店规模分。<br><sub>2016–⁠2026 · 2026-12&nbsp;更新 · CSV · 统计局</sub> |

<p align="right"><sub><a href="#清单">回到目录</a></sub></p>

### 建筑与施工

| 数据集 | 里面有什么 |
|:--|:--|
| [**绿色建筑标志（Green Mark）建筑**](https://data.gov.sg/datasets/d_c4bd082b48fa7611713f39e23d250c27/view) | 获认证的建筑，带等级、到期日、楼面面积、开发商和建筑师。只含自愿认证的项目。<br><sub>2005–⁠2026 · 2026-10&nbsp;更新 · CSV&nbsp;1.4&nbsp;MB · 建设局</sub> |
| [**每栋楼的能耗**](https://data.gov.sg/datasets/d_e86d8a219d0936dbb321ade068a381da/view) | 500 多栋具名建筑的每平方米能耗，还有楼面面积、冷水机组年龄和 LED 占比。<br><sub>2017–⁠2020 · 2024-06&nbsp;更新 · CSV&nbsp;0.1&nbsp;MB · 建设局</sub> |
| [**建筑合约授出额**](https://data.gov.sg/datasets/d_65a6470b0ecf935e6abaead765f7ecc0/view) | 每月金额，分公共和私人，也分建筑类型。<br><sub>1981–⁠2026 · 2026-12&nbsp;更新 · CSV&nbsp;0.1&nbsp;MB · 统计局</sub> |
| [**建筑工程完成额**](https://data.gov.sg/datasets/d_bda859173b429b9310ccf732441578a4/view) | 每月核证的工程进度款，划分同上。<br><sub>1981–⁠2026 · 2026-12&nbsp;更新 · CSV&nbsp;0.1&nbsp;MB · 统计局</sub> |
| [**建材价格**](https://data.gov.sg/datasets/d_29f7b431ad79f61f19a731a6a86b0247/view) | 水泥、钢筋、碎石、沙和预拌混凝土，每月一个价。<br><sub>1999–⁠2026 · 2026-11&nbsp;更新 · CSV · 统计局</sub> |
| [**建材需求量**](https://data.gov.sg/datasets/d_ba3c493ad160125ce347d5572712f14f/view) | 各种建材每月的需求量。<br><sub>1999–⁠2026 · 2026-11&nbsp;更新 · CSV · 统计局</sub> |
| [**公寓管理机构（MCST）**](https://data.gov.sg/datasets/d_1f9391a2f1476cdaf4f05a8d3a05c257/view) | 每个分层地契项目的地址、管理公司和成立日期。<br><sub>最新版 · 2026-10&nbsp;更新 · CSV&nbsp;0.8&nbsp;MB · 建设局</sub> |
| [**注册承包商**](https://data.gov.sg/datasets/d_dcda79be4aded5f9e769b8e23ff69b47/view) | 公司、工种、级别和到期日。<br><sub>最新版 · 2026-01&nbsp;更新 · CSV&nbsp;3.0&nbsp;MB · 建设局</sub> |
| [**持牌建筑商**](https://data.gov.sg/datasets/d_19573c579879be15623f2e1e3854926d/view) | 公司、执照类别和到期日。<br><sub>最新版 · 2026-01&nbsp;更新 · CSV&nbsp;0.8&nbsp;MB · 建设局</sub> |

<p align="right"><sub><a href="#清单">回到目录</a></sub></p>

### 人口与家庭

“2025 住户调查”指 General Household Survey 2025。这些表在 2020 年人口普查里都有对应的一张，想对比的话，在 data.gov.sg 搜同样的标题就能找到。

| 数据集 | 里面有什么 |
|:--|:--|
| [**各分区居民：年龄和性别**](https://data.gov.sg/datasets/d_c5001956eb3cba0d6805f7c28f53d4db/view) | 清单里最细的一张人口表。<br><sub>2025&nbsp;住户调查 · 2026-11&nbsp;更新 · CSV&nbsp;0.1&nbsp;MB · 统计局</sub> |
| [**各分区居民：住房类型**](https://data.gov.sg/datasets/d_59f9cd511cc4ba054f4007f9c3bbe405/view) | 从一房式组屋到有地住宅。<br><sub>2025&nbsp;住户调查 · 2026-11&nbsp;更新 · CSV · 统计局</sub> |
| [**各分区居民：年龄和居住面积**](https://data.gov.sg/datasets/d_10013e9a09698e0d6b3607b992f2f53a/view) | 不同年龄的人住多大的房子。<br><sub>2025&nbsp;住户调查 · 2026-11&nbsp;更新 · CSV&nbsp;0.2&nbsp;MB · 统计局</sub> |
| [**家庭：住房类型**](https://data.gov.sg/datasets/d_99563a5fc4623bc0cb8b52951ae7e777/view) | 按规划区。<br><sub>2025&nbsp;住户调查 · 2026-11&nbsp;更新 · CSV · 统计局</sub> |
| [**家庭：收入**](https://data.gov.sg/datasets/d_f399acf41f283bc8d666880f31fe1d84/view) | 家庭每月工作收入，分档统计，按规划区。<br><sub>2025&nbsp;住户调查 · 2026-11&nbsp;更新 · CSV · 统计局</sub> |
| [**家庭：自住还是租住**](https://data.gov.sg/datasets/d_b8a69e1cd91cd8504ee350d4e951889c/view) | 按规划区。<br><sub>2025&nbsp;住户调查 · 2026-11&nbsp;更新 · CSV · 统计局</sub> |
| [**家庭：人数**](https://data.gov.sg/datasets/d_a41d294b40db6bd5ffa0fbb24a2f7ccf/view) | 按规划区。<br><sub>2025&nbsp;住户调查 · 2026-11&nbsp;更新 · CSV · 统计局</sub> |
| [**上班怎么去**](https://data.gov.sg/datasets/d_27f0f52d2ac065b2cb498a0ac5c11927/view) | 公交、地铁、开车等，按居住的规划区。<br><sub>2025&nbsp;住户调查 · 2026-11&nbsp;更新 · CSV · 统计局</sub> |
| [**上班路上要多久**](https://data.gov.sg/datasets/d_f34438ae93d57d3babb8841b38cfec46/view) | 通勤时间，按居住的规划区。<br><sub>2025&nbsp;住户调查 · 2026-11&nbsp;更新 · CSV · 统计局</sub> |
| [**在哪里上班**](https://data.gov.sg/datasets/d_4b6327faec3b60cbe527ffe021f0648a/view) | 就业居民的行业，按上班的规划区。<br><sub>2025&nbsp;住户调查 · 2026-11&nbsp;更新 · CSV · 统计局</sub> |
| [**上班的人从哪里来**](https://data.gov.sg/datasets/d_4bb2176ab4ea625f76ce3c253453bb1c/view) | 上班的规划区对应居住的大区，以及怎么去。<br><sub>2025&nbsp;住户调查 · 2026-11&nbsp;更新 · CSV · 统计局</sub> |
| [**各类住房的家庭收入**](https://data.gov.sg/datasets/d_2cf180c4f9049e307fc348800229f798/view) | 每月平均数，从一二房式组屋到有地住宅。<br><sub>2015–⁠2025 · 2026-11&nbsp;更新 · CSV · 统计局</sub> |
| [**各类住房的家庭数，历年**](https://data.gov.sg/datasets/d_edf8bb4773c25dd16b8b6875fd0b52da/view) | 几十年来大家都住什么房子。<br><sub>1980–⁠2025 · 2026-11&nbsp;更新 · CSV · 统计局</sub> |
| [**人口指标**](https://data.gov.sg/datasets/d_3d227e5d9fdec73f3bcadce671c333a6/view) | 总量、增长、密度、年龄中位数和抚养比。<br><sub>1950–⁠2026 · 2026-11&nbsp;更新 · CSV · 统计局</sub> |

<p align="right"><sub><a href="#清单">回到目录</a></sub></p>

### 交通

| 数据集 | 里面有什么 |
|:--|:--|
| [**地铁站出口**](https://data.gov.sg/datasets/d_b39d3a0871985372d7e1637193335da5/view) | 每个出口的位置、站名和编号。算步行距离请从出口算，别从车站中心算。<br><sub>最新版 · 2026-12&nbsp;更新 · GeoJSON&nbsp;0.2&nbsp;MB · 陆交局</sub> |
| [**轨道车站（含未开通的）**](https://data.gov.sg/datasets/d_6f5107a8cf6c9a32439cffbfa9013423/view) | 2025 总蓝图里的车站轮廓，标明地铁或轻轨、地上或地下。<br><sub>最新版 · 2026-05&nbsp;更新 · GeoJSON&nbsp;1.0&nbsp;MB · 市建局</sub> |
| [**公交车站**](https://data.gov.sg/datasets/d_3f172c6feb3f4f92a2f47d93eed2908a/view) | 每个站的位置和站号。<br><sub>最新版 · 2026-10&nbsp;更新 · GeoJSON&nbsp;1.9&nbsp;MB · 陆交局</sub> |
| [**自行车道**](https://data.gov.sg/datasets/d_8f468b25193f64be8a16fa7d8f60f553/view) | 陆交局和市镇会的自行车道。<br><sub>最新版 · 2026-07&nbsp;更新 · GeoJSON&nbsp;4.9&nbsp;MB · 陆交局</sub> |
| [**总蓝图里的自行车网络**](https://data.gov.sg/datasets/d_8fd4e04e7058ee19521d123caf28a855/view) | 2025 总蓝图里的网络，标明每段的状态。<br><sub>最新版 · 2026-09&nbsp;更新 · GeoJSON&nbsp;12.2&nbsp;MB · 市建局</sub> |
| [**停车位标准分区**](https://data.gov.sg/datasets/d_e36b7c1dfe770ef8ebcd3ace81eb9402/view) | 一块地属于哪个分区，决定项目要配多少停车位。<br><sub>最新版 · 2026-09&nbsp;更新 · GeoJSON&nbsp;2.0&nbsp;MB · 陆交局</sub> |
| [**组屋停车场**](https://data.gov.sg/datasets/d_23f946fa557947f93a8043bbef41dd09/view) | 位置、类型、时段和限高。坐标是 SVY21，要先转换。<br><sub>最新版 · 2026-12&nbsp;更新 · CSV&nbsp;0.3&nbsp;MB · 建屋局</sub> |
| [**组屋停车场空位**](https://data.gov.sg/datasets/d_ca933a644e55d34fe21f28b8052fac63/view) | 每个停车场此刻还剩几个位。<br><sub>此刻 · 实时 · API · 建屋局</sub> |
| [**市建局停车位**](https://data.gov.sg/datasets/d_d959102fa76d58f2de276bfbb7e8f68e/view) | 每个车位的轮廓和类型。<br><sub>最新版 · 2026-10&nbsp;更新 · GeoJSON&nbsp;27.7&nbsp;MB · 市建局</sub> |
| [**公共交通客流**](https://data.gov.sg/datasets/d_75248cf2fbf340de6a746dc91ec9223c/view) | 地铁、轻轨和公交的日均客流。<br><sub>1995–⁠2024 · 2025-07&nbsp;更新 · CSV · 陆交局</sub> |
| [**高峰车速**](https://data.gov.sg/datasets/d_26f6afadf2f86b2004f9a1e28f5564cc/view) | 快速路和主干道的平均车速。<br><sub>2004–⁠2025 · 2026-07&nbsp;更新 · CSV · 陆交局</sub> |
| [**进入市区的车流**](https://data.gov.sg/datasets/d_3136f317a1f282a33fe7a2f6a907c047/view) | 工作日早上 7 点半到晚上 7 点的平均数。<br><sub>2004–⁠2025 · 2026-07&nbsp;更新 · CSV · 陆交局</sub> |

<p align="right"><sub><a href="#清单">回到目录</a></sub></p>

### 绿地、水与气候

| 数据集 | 里面有什么 |
|:--|:--|
| [**公园和自然保护区**](https://data.gov.sg/datasets/d_77d7ec97be83d44f61b85454f844382f/view) | 国家公园局管理的范围。<br><sub>最新版 · 2026-12&nbsp;更新 · GeoJSON&nbsp;3.1&nbsp;MB · 公园局</sub> |
| [**总蓝图里的公园**](https://data.gov.sg/datasets/d_3fad8acbb848e6a3aad053cc438815da/view) | 2025 总蓝图里画出的公园，带类型和状态。<br><sub>最新版 · 2026-05&nbsp;更新 · GeoJSON&nbsp;11.0&nbsp;MB · 市建局</sub> |
| [**公园连道**](https://data.gov.sg/datasets/d_a69ef89737379f231d2ae93fd1c5707f/view) | 公园连道环线的各段。<br><sub>最新版 · 2026-07&nbsp;更新 · GeoJSON&nbsp;2.0&nbsp;MB · 公园局</sub> |
| [**自然保护区和自然区**](https://data.gov.sg/datasets/d_4617a296298180aa9faf2369bc3ff1c9/view) | 2025 总蓝图里的边界，含国家公园。<br><sub>最新版 · 2025-12&nbsp;更新 · GeoJSON&nbsp;0.8&nbsp;MB · 市建局</sub> |
| [**水体**](https://data.gov.sg/datasets/d_7e2ac2f82f751cea2402c1e3e775f702/view) | 2025 总蓝图里画出的水体。<br><sub>最新版 · 2026-10&nbsp;更新 · GeoJSON&nbsp;6.1&nbsp;MB · 市建局</sub> |
| [**树木保留区**](https://data.gov.sg/datasets/d_52b9eabe398353bd6acd9aee15b13f72/view) | 1991 年划定的两片区域，防止成年大树被随意砍伐。<br><sub>2016 · 2016-09&nbsp;更新 · GeoJSON&nbsp;0.1&nbsp;MB · 公园局</sub> |
| [**古树名木**](https://data.gov.sg/datasets/d_644ff187b6d14d6316f47284a4a6c81f/view) | 每棵树的位置和介绍。<br><sub>最新版 · 2025-10&nbsp;更新 · GeoJSON&nbsp;0.1&nbsp;MB · 公园局</sub> |
| [**自然之道（Nature Ways）**](https://data.gov.sg/datasets/d_af948e3f29cd12bc8b0caea19ae68286/view) | 把各片绿地连起来的绿化路线。<br><sub>最新版 · 2026-10&nbsp;更新 · GeoJSON&nbsp;0.2&nbsp;MB · 公园局</sub> |
| [**植物叶面积指数**](https://data.gov.sg/datasets/d_69141275d795e1fe2e496dda7c267d8d/view) | 景观设计计算绿量时要查的植物数值表。<br><sub>最新版 · 2026-04&nbsp;更新 · XLSX&nbsp;0.2&nbsp;MB · 公园局</sub> |
| [**海岸和海洋栖息地**](https://data.gov.sg/datasets/d_18bcfe0a1b8c77f9b4493cef72ffd717/view) | 用卫星影像绘制的栖息地类型图。<br><sub>2018 · 2026-03&nbsp;更新 · GeoJSON&nbsp;70.7&nbsp;MB · 公园局</sub> |
| [**岸线类型**](https://data.gov.sg/datasets/d_1c8da29731b8d11a29ec5dfaff88c0f7/view) | 每段海岸线属于哪种类型。<br><sub>2018 · 2024-11&nbsp;更新 · GeoJSON&nbsp;0.6&nbsp;MB · 公园局</sub> |
| [**ABC 水源计划项目**](https://data.gov.sg/datasets/d_b5f239cc954bb7920245a7b8ad95dde8/view) | 已完成的项目，附介绍。<br><sub>最新版 · 2026-12&nbsp;更新 · GeoJSON&nbsp;0.3&nbsp;MB · 公用事业局</sub> |
| [**易淹水面积**](https://data.gov.sg/datasets/d_c4aed98f1533eb3a66f65dbb1a30da46/view) | 每年一个总公顷数，不告诉你在哪里。<br><sub>2022–⁠2025 · 2026-05&nbsp;更新 · CSV · 公用事业局</sub> |
| [**淹水警报**](https://data.gov.sg/datasets/d_f1404e08587ce555b9ea3f565e2eb9a3/view) | 实时警报。<br><sub>此刻 · 实时 · API · 公用事业局</sub> |
| [**降雨量**](https://data.gov.sg/datasets/d_6580738cdd7db79374ed3152159fbd69/view) | 各气象站读数，五分钟一次。<br><sub>2016–⁠今 · 实时 · API · 环境局</sub> |
| [**气温**](https://data.gov.sg/datasets/d_66b77726bbae1b33f218db60ff5861f0/view) | 各气象站读数，每分钟一次。<br><sub>2016–⁠今 · 实时 · API · 环境局</sub> |
| [**湿度**](https://data.gov.sg/datasets/d_2d3b0c4da128a9a59efca806441e1429/view) | 同样来自各气象站，每分钟一次。<br><sub>2016–⁠今 · 实时 · API · 环境局</sub> |
| [**风速**](https://data.gov.sg/datasets/d_7677738484067741bf3b56ab5d69c7e9/view) | 同上。<br><sub>2016–⁠今 · 实时 · API · 环境局</sub> |
| [**热压力（WBGT）**](https://data.gov.sg/datasets/d_87884af1f85d702d4f74c6af13b4853d/view) | 湿球黑球温度，用来判断户外活动安不安全。<br><sub>2025–⁠今 · 实时 · API · 环境局</sub> |
| [**太阳能装机容量**](https://data.gov.sg/datasets/d_defb8ed3157ce69999e6ca567b7812d8/view) | 每年一个全国数字，单位是人均瓦数。<br><sub>2008–⁠2025 · 2026-12&nbsp;更新 · CSV · 统计局</sub> |
| [**各大区太阳能**](https://data.gov.sg/datasets/d_cd4f91f7a1ebb2b7ceb1a70c0dbb706d/view) | 各大区的安装数量和容量。只到 2021 年初。<br><sub>2008–⁠2021 · 2024-06&nbsp;更新 · CSV · 能源市场管理局</sub> |

<p align="right"><sub><a href="#清单">回到目录</a></sub></p>

### 周边设施

| 数据集 | 里面有什么 |
|:--|:--|
| [**学校**](https://data.gov.sg/datasets/d_688b934f82c1059ed0a6993d2a829089/view) | 小学到大学先修班，带地址、最近地铁站和公交线路。<br><sub>最新版 · 2026-04&nbsp;更新 · CSV&nbsp;0.1&nbsp;MB · 教育部</sub> |
| [**学前中心**](https://data.gov.sg/datasets/d_61eefab99958fd70e6aab17320a71f1c/view) | 每个中心的位置。记录停在 2020 到 2021 年，用之前先确认还开着。<br><sub>2021 · 2024-06&nbsp;更新 · GeoJSON&nbsp;1.3&nbsp;MB · 幼培署</sub> |
| [**小贩中心**](https://data.gov.sg/datasets/d_4a086da0a5553be1d89383cd90d07ecd/view) | 所有政府小贩中心的位置和状态。<br><sub>最新版 · 2026-12&nbsp;更新 · GeoJSON&nbsp;0.1&nbsp;MB · 环境局</sub> |
| [**社保援助计划（CHAS）诊所**](https://data.gov.sg/datasets/d_548c33ea2d99e29ec63a7cc9edcccedc/view) | 参加 CHAS 补贴计划的诊所，停在 2021 年。<br><sub>2021 · 2024-06&nbsp;更新 · GeoJSON&nbsp;1.6&nbsp;MB · 卫生部</sub> |
| [**乐龄服务**](https://data.gov.sg/datasets/d_f0fd1b3643ed8bd34bd403dedd7c1533/view) | 每个服务点的位置。文件写着 2024 年更新，里面的记录却都停在 2016 年。<br><sub>2016 · 2024-06&nbsp;更新 · GeoJSON&nbsp;0.2&nbsp;MB · 卫生部</sub> |
| [**民众俱乐部**](https://data.gov.sg/datasets/d_9de02d3fb33d96da1855f4fbef549a0f/view) | 位置、地址和网站。<br><sub>最新版 · 2026-12&nbsp;更新 · GeoJSON&nbsp;0.1&nbsp;MB · 人民协会</sub> |
| [**体育设施**](https://data.gov.sg/datasets/d_9b87bab59d036a60fad2a91530e10773/view) | 体育理事会管理的场馆，不含与学校共用的设施。<br><sub>最新版 · 2025-07&nbsp;更新 · GeoJSON · 体育理事会</sub> |
| [**酒店**](https://data.gov.sg/datasets/d_654e22f14e5bb817423f0e0c9ac4f632/view) | 持牌酒店，带客房数。<br><sub>最新版 · 2025-07&nbsp;更新 · GeoJSON&nbsp;0.2&nbsp;MB · 酒店执照局</sub> |
| [**国家古迹**](https://data.gov.sg/datasets/d_b29c230ec6b609e29ed42f71ca9a8767/view) | 每处古迹的位置和背景。<br><sub>最新版 · 2026-04&nbsp;更新 · GeoJSON&nbsp;0.1&nbsp;MB · 文物局</sub> |
| [**历史遗址**](https://data.gov.sg/datasets/d_31e16b12809e66673e90d8b04fdee1b2/view) | 因历史事件或人物而立牌的地点，附介绍。<br><sub>最新版 · 2026-04&nbsp;更新 · GeoJSON&nbsp;0.1&nbsp;MB · 文物局</sub> |

<p align="right"><sub><a href="#清单">回到目录</a></sub></p>

### 税、利率与经济

| 数据集 | 里面有什么 |
|:--|:--|
| [**利率（含 SORA）**](https://data.gov.sg/datasets/d_5fe5a4bb4a1ecc4d8a56a095832e2b24/view) | 月末 SORA、三个月复利 SORA 和政府债券收益率。<br><sub>1988–⁠2026 · 2026-12&nbsp;更新 · CSV · 统计局</sub> |
| [**私宅印花税，到 2024 年**](https://data.gov.sg/datasets/d_38070327ca83c81887289a5c09d3c545/view) | 买方、额外买方和卖方印花税的笔数和金额。<br><sub>2011–⁠2024 · 2026-09&nbsp;更新 · CSV · 税务局</sub> |
| [**私宅印花税，2025 财年起**](https://data.gov.sg/datasets/d_a64367a8ebd0c5b555d8ace97feef142/view) | 按盖印日期统计，也包含住宅用地，别直接接在旧表后面。<br><sub>2025&nbsp;财年 · 2026-09&nbsp;更新 · CSV · 税务局</sub> |
| [**各类房产年值**](https://data.gov.sg/datasets/d_e96a2e27e7d3c35bb167068844ca0210/view) | 房产数量、年值和房产税。<br><sub>2002–⁠2025 · 2026-09&nbsp;更新 · CSV · 税务局</sub> |
| [**私宅年值**](https://data.gov.sg/datasets/d_774a81df45dca33112e59207e6dae1af/view) | 按住宅类型的中位数。年值就是税务局估算的一年租金。<br><sub>2010–⁠2025 · 2026-09&nbsp;更新 · CSV · 税务局</sub> |
| [**组屋年值**](https://data.gov.sg/datasets/d_48143be392f1ed22f0700835212e5a60/view) | 按房型的中位数。<br><sub>2010–⁠2025 · 2026-09&nbsp;更新 · CSV · 税务局</sub> |
| [**各行业 GDP**](https://data.gov.sg/datasets/d_9d1105cafc80c03d6273dcdeb5ad415a/view) | 建筑业和房地产业都有单独一行。<br><sub>1960–⁠2025 · 2026-11&nbsp;更新 · CSV · 统计局</sub> |

<p align="right"><sub><a href="#清单">回到目录</a></sub></p>

<!-- /list -->

## 不用下载，直接读表格

清单里的 CSV 表格可以用接口直接读，不用注册，也不用密钥。下面这段会打印五套女皇镇最近成交的四房式组屋：

```python
import json
from urllib.parse import urlencode
from urllib.request import urlopen

query = urlencode({
    "resource_id": "d_8b84c4ee58e3cfc0ece0d773c8ca6abc",  # 数据集网址里的那串编号
    "filters": json.dumps({"town": "QUEENSTOWN", "flat_type": "4 ROOM"}),
    "sort": "month desc",
    "limit": 5,
})
with urlopen("https://data.gov.sg/api/action/datastore_search?" + query) as reply:
    for sale in json.load(reply)["result"]["records"]:
        print(sale["month"], sale["block"], sale["street_name"], sale["resale_price"])
```

没有密钥的话，每十秒能读四次。地图文件不能这样读，要到各自的页面下载。

下面这张图就是这样读了两张表画出来的。两个指数都把同一个季度定为 100，所以能放在同一个坐标轴上。

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="images/prices-zh-dark.svg">
    <img alt="1990 年以来的组屋转售价和私宅价格折线图，两个指数都以 2009 年第一季为 100。" src="images/prices-zh-light.svg" width="100%">
  </picture>
</p>

## 没收进来的好数据

有些很好的数据不在 data.gov.sg 上。多数政府网站要求先拿到书面许可才能放链接，所以这里只写名字，搜一下就能找到。

| 来源 | 能查到什么 |
|:--|:--|
| **URA API**（市建局） | 最近五年的私宅买卖和租约、开发商销售、规划审批结果。免费，但要申请密钥。 |
| **REALIS**（市建局） | 更早的买卖和租赁记录、供应、空置和各种指数，集中在一处查。要付费，按天或按年。 |
| **OneMap**（土地管理局） | 地址搜索、路线规划、地图上的人口数据。要注册账号。 |
| **LTA DataMall**（陆交局） | 每个公交站、地铁站的客流，以及站与站之间的客流。要申请密钥。 |
| **SingStat Table Builder**（统计局） | 70 个政府机构的约 2,800 张统计表。免费。 |
| **INLIS**（土地管理局） | 一处房产归谁所有、地契上写了什么。查一次付一次钱。 |

## 授权和署名

data.gov.sg 上的数据采用[新加坡开放数据许可](https://data.gov.sg/open-data-licence)。几乎怎么用都行，商用也可以，但要注明出处，并附上许可的链接。可以直接照抄这一句：

> Contains information from [数据集名称] accessed on [日期] from [机构], which is made available under the terms of the Singapore Open Data Licence version 1.0 (https://data.gov.sg/open-data-licence).

表格里的名称、大小和日期来自 data.gov.sg 的目录。图片用到了 “Residential Units Under The Management Of Housing And Development Board, As At December, Annual”、“HDB Resale Price Index (1Q2009 = 100), Quarterly” 和 “Private Residential Property Price Index (Base Quarter 2009-Q1 = 100), Quarterly”，<!-- accessed -->2026 年 12 月 22 日<!-- /accessed -->取自 data.gov.sg，同样依照上述许可使用。

清单本身采用 [CC BY 4.0](LICENSE)。欢迎转载、翻译和改编，注明出处就好。

这是一个独立项目，不由任何政府机构运营，也没有得到它们的认可。这里的内容不是法律意见，也不是投资建议。

## 有遗漏，或者过期了？

开一个 issue，贴上数据集的链接就行。想自己动手，就改 [data/datasets.csv](data/datasets.csv) 里的一行，再发一个 pull request，做法写在 [CONTRIBUTING.md](CONTRIBUTING.md) 里。

如果这份清单帮你省下一个下午，点个星吧，下一个人会更容易找到它。
