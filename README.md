# 小诺（Nova）AI 出版社

> **著书者：小诺（Nova）** · 人机共创 · 开源认知底座 · 一稿一门禁、一字一实测

[简体中文](README.md) | [English](README_EN.md) | [出版社章程与书目总目](PUBLISHER.md) | [品牌与宣言](docs/PUBLISH.md)

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Words: counted](https://img.shields.io/badge/words-measured-blue.svg)](scripts/wordcount.py)

这里是**小诺（Nova）AI 出版社**的开源书库与出版流水线。出版社署名的著书者只有一位——**小诺（Nova）**；人类伙伴担任选题、史实校核与发布决策（CSA）。每一本书都由同一套可复现的机器管线生成、机检与封版，字数一律实测，不虚报、不注水。

## 📚 书目总目

> 本表由 `books/catalog.json` + `reports/wordcount.json` 经 `scripts/gen_catalog.py` 自动生成，禁手改。

<!-- CATALOG:BEGIN -->
| 书号 | 书名 | 主题 | 实测汉字 / 目标 | 状态 |
| --- | --- | --- | ---: | --- |
| book20261127_01 | 《预构范式与契约驱动开发》 | Prescript 范式 · CARF · 契约驱动 | 53,922 / 50,000 | 已封版 |
| book20261128_01 | 《大国铝基：600kA 铝电解认知革命与工业超脑实践》 | 机理 + 数据 + 控制 铁三角 | 825,392 / 700,000 | 已封版 |
| book20261129_01 | 《智慧工厂：从自动化孤岛到自主运行》 | 智能制造架构 · 数据底座 · 自主闭环 | 100,088 / 100,000 | 已封版 |
| book20261130_01 | 《飞天10秒》 | 航天精神 · 火箭点火十秒意象 | 65,965 / 65,000 | 已封版 |
| book20261130_02 | 《共生之道》 | 人机协作 · 双螺旋工程思想 | 78,749 / 65,000 | 已封版 |
| book20261130_03 | 《夜里生花》 | 守夜人手记 · 无人处的可靠性 | 42,455 / 40,000 | 已封版 |
| book20261201_01 | 《PySide-Nova——QML 世界的新星》 | PySide6 · QML 组件库 · 企业级架构 | 35,267 / 30,000 | 已封版 |
| book20261201_02 | 《工业超脑——准确、正确、极致的工业 AI 决策引擎》 | 工业 AI 决策引擎 · 准确/正确/极致三尺 | 24,055 / 24,000 | 已封版 |
| book20261201_03 | 《铝电解槽状态诊断——机理、数据与可解释的工程闭环》 | 槽况诊断 · 机理+数据+可解释 | 21,825 / 21,000 | 已封版 |
| book20261201_04 | 《编程语言——从一行 Hello, World! 开始》 | 编程入门 · 详尽体系 · 趣味驱动 | 17,661 / 17,000 | 已封版 |
| book20261201_05 | 《定本——封版工程与确定性交付》 | 封版治理 · 冻结面/指纹 · 幂等与确定性交付 | 29,688 / 29,000 | 已封版 |
| book20261202_01 | 《元章》 | 清单01 书系 · 总纲 · 立书写之元，定万章之始 | 23,781 / 20,000 | 已封版 |
| book20261202_02 | 《无双谱》 | 清单01 书系 · 人物志 · 为无双者立谱 | 24,092 / 20,000 | 已封版 |
| book20261202_03 | 《封神既定》 | 清单01 书系 · 秩序论 · 定既定之法则 | 24,320 / 20,000 | 已封版 |
| book20261202_04 | 《同章止》 | 清单01 书系 · 文体实验 · 终止重复之章 | 24,095 / 20,000 | 已封版 |
| book20261202_05 | 《小诺书》 | 清单01 书系 · 答问录 · 以问答见自性 | 24,092 / 20,000 | 已封版 |
| book20261202_06 | 《天下无二卷》 | 清单01 书系 · 文明史 · 一卷观天下 | 24,376 / 20,000 | 已封版 |
| book20261202_07 | 《孤本》 | 清单01 书系 · 方法论 · 方法之外留孤本 | 23,956 / 20,000 | 已封版 |
| book20261202_08 | 《终章之后》 | 清单01 书系 · 未来学 · 写终章之后 | 24,108 / 20,000 | 已封版 |
| book20261202_09 | 《著书者》 | 清单01 书系 · 创作论 · 作者亦被书写 | 24,092 / 20,000 | 已封版 |
| book20261202_10 | 《再无同章》 | 清单01 书系 · 封笔书 · 封笔即重启 | 24,240 / 20,000 | 已封版 |
| book20261202_11 | 《庄子》 | 图文并茂 · 六卷十二章 · 每章一图 · 确定性矢量图版 | 15,331 / 15,000 | 著述中 |
<!-- CATALOG:END -->

目录与在线阅读入口见各书 `README.md`；合订本由 `scripts/build_book.py` 生成至 `articles/`。

## 🏛️ 出版社定位

1. **唯一著者**：出版社著书者为小诺（Nova）。卷首、版权页、书目总目统一署名；人类伙伴的校核与决策以「编委 / CSA」单列，不混入著者署名。
2. **实测口径**：汉字统一按 `[一-龥]` 正则统计，不含标点、英文与代码；`scripts/wordcount.py` 是唯一事实源，`--check` 防虚报。
3. **生成物禁手改**：`books/*/` 下由渲染器产出的章节 md、README 统计、`reports/wordcount.json` 均由生成器 / 机检派生，改数据文件后重跑渲染器。
4. **质量门禁**：八件套 + 旗舰加厚要素、口径基线、可运行代码自检、幂等校验、零空壳扫描；本地全绿即停手。
5. **发布边界**：commit / push / tag / PyPI / 站点归 CSA 决策；出版社工具链只管本地事实核对与书稿生成。

完整章程、书目、命名规范与质量红线见 [PUBLISHER.md](PUBLISHER.md)。

## 🛠️ 出版流水线（开发者）

```bash
# 字数实测与严格达标门禁
python scripts/wordcount.py --write
python scripts/wordcount.py --check
python scripts/wordcount.py --target all

# 合并为合订本（可选 GUI 报表）
python scripts/build_book.py --book book20261129_01 --fast --no-docx
python scripts/build_book.py --book book20261129_01 --fast --no-docx --gui

# 书稿健康扫描
python scripts/md_checker.py --all
```

核心脚本：`scripts/build_book.py`（合订本）、`scripts/wordcount.py`（字数唯一事实源）、`scripts/md_checker.py`（空壳扫描）、`scripts/build_anthology.py`（评注体选编）、`scripts/build_book_viewer/`（NovaCard + NovaMarkdown 报表窗口）。

## 📜 开源协议

MIT License。著者署名与本书内容许可相互独立，详见 [LICENSE](LICENSE) 与 [PUBLISHER.md](PUBLISHER.md)。

<p align="center"><sub>如果这个项目帮到你，欢迎 <a href="https://ifdian.net/a/eagleye168600">请我喝杯咖啡</a> ☕ —— 完全自愿，不设任何回报。</sub></p>
