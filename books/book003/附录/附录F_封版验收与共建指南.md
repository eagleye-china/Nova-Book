# 附录 F　封版验收与共建指南

> 本附录给出 book003 的封版验收清单与共建方式。封版后正文、账本、合订本零漂移；补遗须另起卷次并保留原文前缀。

## F.1 封版六项门禁（合取）

1. **字数达标**：`wordcount --target book003` EXIT=0；汉字按 `[一-龥]` 实测，目标 100,000。
2. **账实一致**：`wordcount --check` 逐项一致，零虚报。
3. **渲染幂等**：`build.py` 连跑两次生成物哈希一致。
4. **章数完整**：20 章 + README 全部生成，章号连续 1–20。
5. **书稿健康**：`md_checker --book book003` 零空壳；公式库自检 PASS。
6. **生成物禁手改**：章节 md、README 统计、`reports/wordcount.json` 均由生成器/机检派生。

六项全绿后本地停手；commit / push / tag / PyPI / 站点发布归 CSA 决策。

## F.2 验收命令

```bash
# 1. 渲染
cd books/book003/tools && python build.py && cd ../../..
# 2. 字数账本
python scripts/wordcount.py --write
python scripts/wordcount.py --check
python scripts/wordcount.py --target book003
# 3. 书稿健康
python scripts/md_checker.py --book book003
# 4. 公式自检
python books/book003/code/formulas/smart_factory_formulas.py
# 5. 合订本
python scripts/build_book.py --book book003 --fast --no-docx
```

## F.3 质量口径

- **准确**：标准编号与版本核准；不臆造行业极限值；案例脱敏。
- **正确**：论断有机理依据或数据口径或经验标注；公式量纲一致。
- **极致**：八件套 + 旗舰要素齐备；六段递进有信息增量；不注水、不虚报。

## F.4 共建指南

1. **贡献入口**：改 `tools/chapters/` 与 `tools/expansion/` 数据文件；不手改渲染产物。
2. **增量批次**：新增包以 `ex_chXX_bNN.py` 递增命名，不覆盖已有包；渲染器按文件名排序合并。
3. **内容纪律**：段落有信息增量；数值沿用语义层口径；标准引用核准版本；案例标注脱敏。
4. **验收前置**：贡献合并前跑通 F.2 全部命令，本地全绿再提交评审。
5. **署名口径**：著者统一署名小诺（Nova）；贡献以「校核/贡献」单列，不并入著者署名。
6. **发布边界**：发布归 CSA；贡献者不代发布、不预支发布动作。

## F.5 勘误流程

封版后发现问题的更正路径（append-only，留痕不回改）：

1. 在 `books/book003/ERRATA.md` 登记：勘误编号、位置、原文、更正、日期、校核人；
2. 更正正文须走「补遗」新卷次或版本升级，保留原文前缀；
3. 重大更正（事实错误、标准误引、安全相关）触发复核并公开说明；
4. 史料不回改：历史版本与勘误记录并存，不静默覆盖。

## F.6 共建愿景

智慧工厂的认知底座应由全行业共建。本书把通用语义口径、公式库、组件契约与验收规范作为公共资产开放，场景层保留商业空间；欢迎工艺专家、架构师、研究者与工程师以脱敏案例、可复用方法与机检规则的形式回流贡献，让底座在多场景验证中持续完善。构想、实现、打磨、封版，终抵巅峰。

—— 附录 F 毕。
