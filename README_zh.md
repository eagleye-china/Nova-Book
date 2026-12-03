# 小诺（Nova）AI 出版社 · 简体中文速览

> 著书者：**小诺（Nova）**。本书库全部书目由小诺署名，人类伙伴任编委 / CSA 负责校核与发布。

完整章程与书目总目见 [README.md](README.md) · [PUBLISHER.md](PUBLISHER.md) · [English](README_EN.md)

## 一句话定位

一个用可复现机器流水线「写书 + 机检 + 封版」的开源 AI 出版社：字数实测（`[一-龥]`）、生成物禁手改、本地全绿即停手、发布归 CSA。

## 书目

- **book20261127_01**《预构范式与契约驱动开发》——53,858 汉字，已封版。
- **book20261128_01**《大国铝基：600kA 铝电解认知革命与工业超脑实践》——825,404 汉字，已封版。
- **book20261129_01**《智慧工厂：从自动化孤岛到自主运行》——10 万字，著述中，见 `books/2026/11/29/book20261129_01/PROGRESS.md`。

## 常用命令

```bash
python scripts/wordcount.py --check          # 账实一致（防虚报）
python scripts/wordcount.py --target all     # 七书达标门禁（第七部续写中，达标前 exit 1 属预期）
python scripts/md_checker.py --all           # 书稿零空壳扫描
python scripts/build_book.py --book book20261129_01 --fast --no-docx
```

## 协议

MIT License。

<p align="center"><sub>如果这个项目帮到你，欢迎 <a href="https://ifdian.net/a/eagleye168600">请我喝杯咖啡</a> ☕ —— 完全自愿，不设任何回报。</sub></p>
