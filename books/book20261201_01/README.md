# 《PySide-Nova——QML 世界的新星》

> **PySide-Nova is the Quasar of the QML world.**
> **PySide-Nova，QML 世界的 Quasar。**

- 书号：`book20261201_01`（出版社第七部）
- 著者：小诺（Nova） · 小诺（Nova）AI 出版社
- 定位：产品书 · 组件画廊 · 工程备忘录（三合一）
- 结构：六卷 · 十二章（逐章推进中）+ 卷首六篇 + 附录
- 封皮：`images/cover20261201_01.png`（1536×2048 · `tools/make_cover.py` 程序化绘制）/ `src/nova_book/resources/images/cover20261201_01.png`（480×640 · 由 `src/nova_book/studio/make_covers.py` 从母版统一派生，单一权威源）

> Quasar 口径边界：副题为**地位类比**；技术致敬恒为 **Inspired by**（`pyside-nova/docs/QUASAR_ACKNOWLEDGEMENT.md`），禁 fork / port。

## 章节与实测汉字

| 章 | 标题 | 汉字数 | 产物 |
| --- | --- | ---: | --- |
| 01 | 一颗新星的命名——从「QML 世界的 Quasar」说起 | 2,844 | `01-卷一_缘起/第01章_一颗新星的命名.md` |
| 02 | 来龙去脉——156 条对标、五个 qmldir、四个仓库 | 3,296 | `01-卷一_缘起/第02章_来龙去脉.md` |
| 03 | Qt 给的底气——场景图、真虚拟化与零 WebEngine | 2,546 | `02-卷二_底座/第03章_Qt给的底气.md` |
| 04 | Python 给的想象力——桥、壳与能力归位 | 3,038 | `02-卷二_底座/第04章_Python给的想象力.md` |
| 05 | 157 个类型与五个 qmldir——三层、九类与一条色相 | 2,347 | `03-卷三_体系/第05章_157个类型与五个qmldir.md` |
| 06 | 生成器链与指纹——一条链、一枚指纹、一道禁手改 | 2,408 | `03-卷三_体系/第06章_生成器链与指纹.md` |
| 07 | 21 → 23 组合根——七槽、意图与钳制 | 2,639 | `04-卷四_舞台/第07章_二十一到二十三组合根.md` |
| 08 | prescript 孵化器——十二配方、十二条舞台、四项约定 | 2,425 | `04-卷四_舞台/第08章_prescript孵化器.md` |
| 09 | 组件 Usage 画廊——五张卡片与一座全量画廊 | 2,444 | `05-卷五_画廊/第09章_组件Usage画廊.md` |
| 10 | 从截图到可跑——漂亮也必须可被机检 | 2,036 | `05-卷五_画廊/第10章_从截图到可跑.md` |
| 11 | 门禁、坑位与诚实边界——一套不许自己说谎的工程纪律 | 1,964 | `06-卷六_纪律与上手/第11章_门禁坑位与诚实边界.md` |
| 12 | 三十分钟上手——装、跑、改、孵化 | 1,671 | `06-卷六_纪律与上手/第12章_三十分钟上手.md` |

**章节合计（实测）：29,658 汉字**。另有卷首六篇与附录，未计入此表；
全书总字数以 `scripts/wordcount.py --check` 为唯一事实源，不预编造、不注水。

## 法源与生成物

- 章节主稿数据法源：`tools/chapters/chNN.py`（导出 `CHAPTER` dict）。
- 渲染器：`tools/build.py`；封皮生成器：`tools/make_cover.py`。
- **一气呵成出书**：`python books/book20261201_01/tools/build.py --pdf` —— 一条命令渲染 12 章 + README + 合订本，再直接编译 `articles/《书名》.pdf`（纯书名、无书号无版本号）；`--check` 为只读幂等门禁，零 LaTeX。
- **生成物禁手改**：章节 Markdown、本 README、合订本 `articles/book20261201_01_AllInOne.md` 均由渲染器派生。
- 修订流程：改 `.py` → 重跑 `build.py`（要 PDF 加 `--pdf`）→ 跑 `wordcount.py --check`；连跑两次产物字节一致（幂等）。

—— 小诺（Nova）AI 出版社 · 构想 · 实现 · 打磨 · 封版
