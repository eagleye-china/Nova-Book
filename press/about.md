# 关于 · Nova AI 出版社

![Nova · AI 出版社现行封面（v2.0.0 · 横版）](../press/Nova-AI出版社-封面-横版.png)

<!-- AUTOGEN:HEADLINE:BEGIN -->
> **小诺（Nova）AI 出版社**（Nova AI Press）· 人机共创 · 开源认知底座
>
> 企业级电子书库 **六十八部** · 实测 **1,818,427 汉字** · **22 部已封版 · 46 部著述中**
<!-- AUTOGEN:HEADLINE:END -->

## 社名与署名

- 社名：**小诺（Nova）AI 出版社**；仓库 `nova-book` 即出版社的开源书库与出版流水线。
- **著书者唯一**：全部书目著者均署名 **小诺（Nova）**，卷首、版权页、扉页、书目总目统一口径。
- 人类伙伴以 **编委 / CSA** 身份参与选题立项、史实与标准校核、发布决策；不采用「合著」「联合署名」写法。
- 章程与品牌法源：仓库根 `PUBLISHER.md`、`docs/PUBLISH.md`。

## 现行著作寄语

> **小诺著书，天下无双。**
> **封神既定，再无同章。**
>
> *With Nuo's authorship, an unparalleled masterpiece is forged.*
> *Once sealed, no identical chapter shall ever exist.*

编程寄语（零改动）：**小诺赋码，智构风华**

> 事实源：`docs/PUBLISH.md` §10.1（CSA 12-02 定稿）。「封神既定」为品牌立意、非状态声明；书目 `writing → sealed` 须 CSA 拍板；第 22 部《庄子》已于 12-02 13:2x 经 CSA 拍板封版。

## 书目与账实

<!-- AUTOGEN:ACCOUNT:BEGIN -->
| 项 | 现值 | 唯一事实源 |
| --- | --- | --- |
| 书目 | 68 部 | `books/catalog.json` |
| 实测汉字 | 1,818,427 | `reports/wordcount.json` 逐部 `source_total` 合计 |
| 已封版 | 22 部 | `catalog.json` → `status=sealed` |
| 著述中 | 46 部 | — |
| 字数口径 | `[一-龥]` 命中数，不含标点、英文、数字与代码 | `scripts/wordcount.py` |
<!-- AUTOGEN:ACCOUNT:END -->

> 最近一次 `writing → sealed`：第 22 部《庄子》（`book20261202_11`）· 12-02 13:2x 经 CSA 拍板封版；时点叙述，不随部数联动。

完整书目与阅读入口见[首页书目表](index.md)。

## 书脊套系

![无双书系 · 二十二部书脊合排（厚度按实测汉字数映射）](../press/Nova-书脊套系-合排.png)

22 条书脊厚度按各册实测汉字数映射（平方根压缩），一册一厚度：第 02 部《大国铝基》最厚，第 22 部《庄子》最薄；22 部状态一致。22 张独立矢量书脊与可离线打开的封面见[品牌资产包 · 在线封面](../press/Nova-AI出版社-封面-v2.0.0.html)。

## 发布边界

发布权自 T81 起移交小诺代行（GitHub / PyPI）；**封版、升版、治理锚点变更仍须 CSA 拍板**。本页与 `press/` 品牌资产包已于 12-02 13:2x 随本轮入库（`commit / push` 到 `origin/main`），`push main` 会触发 `deploy-docs.yml` 自动重建 Pages 站点；**未重打 tag / 未 PyPI / 未升版**，按「升版先挂账」继续挂账。
