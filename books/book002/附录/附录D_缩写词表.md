# 附录 D　缩写词表

> 本表收录正文、代码与界面中出现的缩写；中文译名以附录 B 为准。缩写首次出现于正文时标注全称。

## D.1 工艺与指标

| 缩写 | 全称 | 中文 |
| --- | --- | --- |
| AE | Anode Effect | 阳极效应 |
| AEB | Automatic Anode Effect Extinguishing | 阳极效应自动熄灭 |
| ACD | Anode-Cathode Distance | 极距 |
| CE | Current Efficiency | 电流效率 |
| CR | Molar Ratio (NaF/AlF₃) | 分子比 |
| MHD | Magnetohydrodynamics | 磁流体力学 |
| SOP | Standard Operating Procedure | 标准作业程序 |
| TCO | Total Cost of Ownership | 总拥有成本 |
| ROI | Return on Investment | 投资回报率 |
| BOM | Bill of Materials | 物料清单 |

## D.2 计算、算法与数据

| 缩写 | 全称 | 中文 |
| --- | --- | --- |
| AI | Artificial Intelligence | 人工智能 |
| XAI | Explainable AI | 可解释人工智能 |
| ML | Machine Learning | 机器学习 |
| RL | Reinforcement Learning | 强化学习 |
| MLOps | Machine Learning Operations | 机器学习工程化运维 |
| RMSE | Root Mean Squared Error | 均方根误差 |
| SHAP | SHapley Additive exPlanations | 沙普利可解释性方法 |
| NL2SQL | Natural Language to SQL | 自然语言转查询 |
| DT | Digital Twin | 数字孪生 |
| FE / FVM | Finite Element / Volume Method | 有限元 / 有限体积法 |
| PID | Proportional-Integral-Derivative | 比例-积分-微分控制 |
| DB | Database | 数据库 |
| ETL | Extract, Transform, Load | 抽取-转换-加载 |
| API | Application Programming Interface | 应用程序接口 |
| YAML | YAML Ain't Markup Language | 结构化配置格式 |
| L1–L5 | Maturity Level 1–5 | 模型/系统成熟度分级 |

## D.3 工程、系统与通信

| 缩写 | 全称 | 中文 |
| --- | --- | --- |
| OT | Operational Technology | 运营技术（现场控制） |
| IT | Information Technology | 信息技术 |
| OPC UA | OPC Unified Architecture | 工业统一架构通信 |
| MQTT | Message Queuing Telemetry Transport | 轻量消息协议 |
| PySide6 | Qt for Python 6 | Python 绑定 Qt6 |
| QML | Qt Modeling Language | Qt 声明式界面语言 |
| QA | Quality Assurance | 质量保证 |
| CI | Continuous Integration | 持续集成 |
| SDK | Software Development Kit | 软件开发工具包 |
| UI | User Interface | 用户界面 |
| ID | Identifier | 标识符 |
| RTO | Recovery Time Objective | 故障恢复时间目标 |
| RPO | Recovery Point Objective | 故障恢复数据点目标 |
| SLA | Service Level Agreement | 服务级别约定 |

## D.4 使用约定

- 同一缩写在全书保持唯一含义；若某缩写在不同语境下有歧义，正文首次出现时写全称。
- 代码与报表中缩写大写或遵循既定写法，不随意改写；中文论述以译名为主、缩写为辅。
- 新增缩写须先补入本表，再在正文使用，保证术语可检索、可对照。
- 缩写表只收录全书实际出现的术语；未在正文、代码或界面使用的缩写不预先罗列。
- 同一缩写存在多种行业含义时，本表取本书语境下的释义，正文首次出现处用全称限定范围。
- 代码与配置中沿用既定缩写写法，不擅自改名；中文论述以译名为主、缩写为辅，读者可按本表回查全称与对照术语。

## D.5 增量纵深新增缩写（补遗：第 10–20 章加厚）

> 本节起为封版后增量扩写的补遗小节，接在 D.4 之后，不改动以上原文一字。
> 严格按 D.4「只收录全书实际出现的术语」约定，仅补本轮增量包与附录补遗中
> 真实出现、且 D.1–D.3 未收录的缩写；公式符号归附录 B.7，不在此重复罗列。

| 缩写 | 全称 | 中文 |
| --- | --- | --- |
| SLO | Service Level Objective | 服务级别目标（数据质量/平台可观测性的可机检指标，6.10、9.11） |
| KPI | Key Performance Indicator | 关键绩效指标（16.7 讨论其指标异化风险，不作单一考核目标） |
| RACI | Responsible, Accountable, Consulted, Informed | 负责/批准/咨询/知会的责任分工矩阵（14.9、16.8） |
| ROM | Reduced-Order Model | 降阶模型（13.6 适用域与外推禁令） |
| CSA | Content/Standards Authority（本书语境：方向与发布责任方） | 方向与标准、验收、发布（commit/push/tag/PyPI/站点）责任方；实现与文档不代发布 |

> `AE`（阳极效应）、`IEC`（IEC 62443）、`OT/IT`、`ROI/TCO`、`RTO/RPO`、
> `SOP`、`NL2SQL`、`CI`、`API`、`L1–L5` 等已见 D.1–D.3 或 B.4 标准索引，补遗
> 不重复登记；`AE` 在增量包中沿用「效应系数 ≤0.10 次/(槽·日)」的基线口径，
> 不改判定规则（15.10）。

## D.6 使用约定补遗：收录边界与多尺度分级

- **代码标识符、文件名与文件名占位不收录**：`EXTRA` / `CHAPTER`（渲染器
  数据契约字段）、`README` / `PROGRESS` / `WRITING_SPEC` / `build.py`
  / `wordcount.py`（文件名或文件内标记）属于工程标识符，不是术语缩写，
  读者按附录 C.7–C.9 的渲染链路回查，不在本表登记全称。
- **公式符号不收录**：Ω(v) 冻结口径包、𝒜(g,v) 柔性可行域、q_m/q_s/q_c/q_r
  折减分量、V(t) 版本集合、J(b) 判据向量等为公式符号，统一回查对应章节
  「公式推导」小节与附录 B.7，避免缩写表与公式库两处释义分叉。
- **成熟度分级有多尺度，写作用途需限定**：`L1–L5` 在模型信任爬坡（12.11）、
  组织成熟度（16.10）、价值证明（18.10）、预见路线（20.5）多处出现，含义均为
  「逐级不可跳级的证据累积」，但阈值分属各尺度、不通用；`L0–L3` 专指第 17 章
  降级档位（17.5），与成熟度 L 系列不是同一序列，引用时写明所属语境。
- **同一缩写唯一含义**：补遗缩写同样遵守 D.4 首条——全书保持唯一含义，
  首次出现写全称；`SLO` 与 D.3 已收录的 `SLA` 不同（前者是可机检目标、
  后者是服务级别约定），二者不可混用，正文按各自定义取值、带口径版本。
- **补遗随正文增补**：新增缩写先登记全称、中文与首次出现章节，再进入正文；
  未在正文、代码或界面出现的缩写不预先罗列（D.4 同源），也不把行业热点
  术语凑进来充数——词表的价值在可对照，不在数量。

## D.7 第二批新增缩写（补遗·第二批）

按 D.4 首条「只收实际出现的缩写」，扫描第二批 9 个增量包中真实出现且
本表尚未收录的条目，据实补四条；其余命中项按 D.8 边界不另立条目。

| 缩写 | 全称 | 中文 | 首次出现 |
| --- | --- | --- | --- |
| `CLA` | Contributor License Agreement | 贡献者许可协议 | 19.11 |
| `LTS` | Long-Term Support | 长期支持（版本） | 19.13 |
| `PR` | Pull Request | 变更请求 / 拉取请求 | 19.12 |
| `SBOM` | Software Bill of Materials | 软件物料清单 | 17.14 |

- `CLA` 与项目许可（19.10）配套，登记贡献授权范围，不与本表已收录的
  `SLA`（服务级别约定）、`SLO`（可机检目标）混用。
- `LTS` 指版本支持窗，不是成熟度分级；成熟度 `L1–L5`、降级档 `L0–L3`
  仍按 D.6 的语境限定使用。
- `PR` 在本表唯一含义为变更请求，不指公关或新闻稿；`SBOM` 指依赖清单，
  与 17.14 的来源 / 版本 / 校验值登记同源。

## D.8 收录边界再确认（补遗·第二批）

第二批扫描里还有若干「看似缩写」的命中，按 D.4 与 D.6 的既定边界统一
说明，避免词表被凑数条目稀释：

- **状态词不收**：`IN`（来自 `IN PROGRESS`）、`PASS` 是状态描述，不是缩写；
  `EXTRA`、`PROGRESS`、`WRITING`、`SPEC` 为代码标识符 / 文件名，按 D.5
  约定回查对应章节，不在本表登记全称。
- **组合写法不另立条目**：`L1/L2/L3`、`L2/L3` 只是 `L1–L5` / `L0–L3`
  的并列简写；`ROI-TCO`、`RTO-RPO` 是已收录 `ROI/TCO`、`RTO/RPO` 的
  连字符变体，含义不变，不重复占条目。
- **多尺度语境必须写明**：`L2`、`L3` 在不同章节分属信任爬坡、组织成熟度、
  异常分级、演练分级，引用时写明所属语境（D.6、B.9）。
- **同一缩写唯一含义**：与 D.4 首条一致；新条目先登记全称、中文与首次
  出现章节，再进入正文。行业热点术语、未在正文 / 代码 / 界面出现的缩写
  一律不预先罗列。

词表的价值在可对照、不在数量；这条边界与 B.9、E.11 的「不凑数」是同一条
纪律：宁可少收一条，也不给后来者留一个查不到出处的全称。
