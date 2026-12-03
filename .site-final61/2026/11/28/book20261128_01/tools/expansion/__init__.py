# -*- coding: utf-8 -*-
"""Book002 分批增量纵深扩展包。

每个 ex_chXX.py 导出 EXTRA dict，字段与 tools/chapters/chXX.py 的 CHAPTER
列表型字段同名；渲染器 build.py 按 no 自动合并，支持逐批累积、幂等重跑。
"""
