# 📘 《预构范式与契约驱动开发》 · 中文版

[English](README.md) | **简体中文**

[![PyPI version](https://badge.fury.io/py/nova-book.svg)](https://pypi.org/project/nova-book/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![GitHub Stars](https://img.shields.io/github/stars/eagleye-china/Nova-Book?style=social)](https://github.com/eagleye-china/Nova-Book)

> **“不要在设计之前写代码。最高级的代码，是在骨架里预判了所有交互的未来。”**

本仓库既是一本**开源技术专著**，也是一个**企业级出版流水线工具**。

## 📖 这是一本什么书？
这是首部将 **“预判式布局壳 (Prescient Layout Shell)”** 与 **“单向数据流契约”** 深度结合的企业级实战指南。由资深高级工程师与 AI（小诺）人机共创完成。
我们将带你从传统的“垒砖式”开发中解脱，掌握 `CARF` 方法论，用一套代码同时征服桌面端、移动端与工业大屏。

👉 **[点击这里在线阅读全书目录](books/book001/00_卷首/著书宣言.md)**

## 📥 一键下载电子书
*   👉 **[下载 PDF 版（排版精美，推荐）](articles/book001_v1.0.pdf)**
*   👉 **[下载 Word 版 (.docx)](articles/book001_v1.0.docx)**

---

## 🛠️ 这是一个什么工具？（开发者选项）
本仓库的核心是一个基于 Python 的自动化书籍构建工具（已发布至 PyPI）。你可以在你的 Markdown 工程中直接使用它，一键合并文档并生成 Word/PDF。

### 安装
```bash
pip install nova-book
```

### 核心亮点
- 🚀 **极致性能**：基于 Pandoc 底层引擎，极速转换。
- 🎨 **工业级排版**：自动注入 LaTeX 配置，完美解决中文字体、代码高亮与 Mermaid 渲染问题。
- 📦 **自动寻根**：跨平台支持，自动识别目录结构并输出至 `articles` 目录。

## 🤝 如何参与共建
我们欢迎任何 Issue 和 PR。
1. `git clone https://github.com/eagleye-china/Nova-Book.git`
2. 使用 Typora 或 Obsidian 打开 `books` 目录阅读源码。
3. 修改完成后，运行 `python scripts/build_book.py --book book001` 测试构建，提交 PR。

## 📜 开源协议
MIT License。