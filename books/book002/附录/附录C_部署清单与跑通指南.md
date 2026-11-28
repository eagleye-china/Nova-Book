# 附录 C　部署清单与 `git clone` 30 分钟跑通指南

> 本附录面向开发者与工程师：从克隆仓库到跑通公式库、语义层校验与 QML 组件骨架。
> 生产部署另需结合现场 OT/IT 环境、安全分区与验收门禁（见第 9、10、17 章）。
> 本附录跑通的是随书骨架与自检环境，不等同于现场上线；现场上线须走双轨验证与安全验收。

## C.1 环境前置清单

> 跑通随书骨架只需要 Python 与基础依赖；QML 组件骨架为可选项，
> 不安装 Qt 环境不影响公式库、语义层校验与书稿阅读。现场部署所需的 OT/IT
> 分区、冗余组网与安全验收不在本指南范围内，对应正文第 9、10、17 章。

| 项 | 要求 | 说明 |
| --- | --- | --- |
| 操作系统 | Linux / Windows / macOS | 示例命令以 Linux 为准 |
| Python | 3.10+ | 公式库与自检 |
| 依赖 | PyYAML、pytest | `pip install pyyaml pytest` |
| Qt | Qt 6.12 / PySide6 6.12 | 仅运行 QML 骨架时需要 |
| 浏览器/文档 | 任意现代浏览器 | 阅读 Markdown |
| 网络 | 可访问仓库与依赖源 | 克隆与安装依赖时需要 |

## C.2 30 分钟跑通

```bash
# 1. 克隆（本书稿随书仓库）
git clone <repo-url> al-electrolysis-book
cd al-electrolysis-book

# 2. 安装依赖
python3 -m venv .venv && source .venv/bin/activate
pip install pyyaml pytest

# 3. 跑通工艺公式库与自检
cd code/formulas
python3 al_formulas.py
python3 -m pytest test_formulas.py -q
cd ../..

# 4. 校验语义层 YAML 可被解析
python3 - <<'PY'
import yaml, pathlib
d = yaml.safe_load(pathlib.Path("code/semantics/parameters.yaml").read_text(encoding="utf-8"))
print("参数条目数:", len(d["parameters"]))
print("分组:", [g["key"] for g in d["parameter_groups"]])
PY

# 5.（可选）在 Qt Creator / Qt 运行环境中打开 QML 骨架
#    code/qml/NovaAIReportTable.qml
```

## C.3 目录清单

```
al-electrolysis-book/
├── 00-卷首/                 # 开篇寄语、卷首语
├── 01-大势与破局/           # 第 1-4 章
├── 02-基石与机理/           # 第 5-8 章
├── 03-铸剑与超脑/           # 第 9-13 章
├── 04-淬火与实战/           # 第 14-17 章
├── 05-丰碑与普惠/           # 第 18-20 章
├── 附录/                    # 附录 A-F
├── inbox/                   # 坑位与思辨素材池
├── code/
│   ├── formulas/            # 公式库 + 自检
│   ├── semantics/           # 语义层 YAML
│   └── qml/                 # 组件骨架
└── tools/                   # 章节数据与渲染器
```

## C.4 常见问题与排查

| 现象 | 可能原因 | 排查方向 |
| --- | --- | --- |
| `ModuleNotFoundError: yaml` | 虚拟环境未激活或依赖未装 | 确认 `.venv` 已激活，`pip install pyyaml` |
| pytest 用例失败 | 公式口径或边界校验被改动 | 对照附录 A 口径，检查输入单位与校验区间 |
| YAML 解析报错 | 缩进、引号或分组结构被破坏 | 用 YAML 校验器定位行号，核对 `parameters` 与 `parameter_groups` 层级 |
| QML 无法打开 | Qt/PySide6 版本不符或模块缺失 | 核对 Qt 6.12 / PySide6 6.12，确认 Qt Quick Controls 2 模块 |
| 中文乱码 | 终端编码非 UTF-8 | 设置终端编码为 UTF-8，检查文件保存编码 |
| 克隆后缺章节 | 未拉取全部分支或归档不完整 | 核对发布 ZIP 内容，重取最新阶段包 |

排查原则：先复现最小步骤，再区分环境问题、数据口径问题与代码问题；
不通过修改测试用例去“凑绿”，测试反映的是契约口径。

排查顺序建议：先确认虚拟环境与依赖版本，再跑公式自检定位是计算口径还是
输入问题；YAML 报错先看缩进与层级结构；QML 打不开先核对 Qt/PySide6 版本
与模块完整性。任何问题都保留最小复现命令与报错信息，便于在 issue 或
评审中回溯；不在未理解原因前绕过校验或删除检查项。

## C.5 生产部署门禁提示

- 先双轨验证（第 14 章），再正式切换；双轨期保留人工通道。
- AI 通道必须有 Kill Switch 与降级模式（第 17 章），并完成演练记录。
- 模型上线前通过现场落地验收规范（第 8 章），不在裸 RMSE 上放行。
- OT/IT 分区、网络隔离与访问控制按等保 / IEC 62443 要求落实（第 17 章）。
- 上线前核对语义层口径、公式版本与审计日志链路；变更须有回退预案。

## C.6 从骨架到现场的演进路径

随书骨架对应成熟度早期阶段：数据可视与规则参谋。现场落地按第 4 章四步曲与
第 12 章信任爬坡逐级推进：先补齐数据采集与口径治理，再做诊断参谋，
双轨验证达标后才考虑受控闭环；每一级门禁未通过，不进入下一级。

骨架可复用的部分是公式库、语义口径、组件契约与坑位清单；现场适配的部分
是测点接入、规则阈值、工艺边界与组织职责。从跑通示例到产线可用，中间需要
完成测点治理、样本积累、双轨比对、安全验收与人员培训，不能把示例直接当作
生产系统。每上一个新场景，先对照本书成熟度分级确认当前台阶，再规划下一
步能力与门禁条件。
