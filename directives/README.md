# directives/ · 订书台目录契约

> 小诺（Nova）AI 出版社 · 编书指令流水线（CSA 11-29 19:22）。
> 本目录是**订书单的唯一落盘位置**：由 NovaStudio 的 `NovaDialog` 二次确认写入，
> 小诺通过 `QFileSystemWatcher` 监视、登记并著书。

## 目录结构

| 路径 | 角色 | 产生时机 |
| --- | --- | --- |
| `orderYYYYMMDDhhmmss.md` | 订书单（人可读指令单 + `json` 机器契约块 + 结束标记） | 对话框「确定并下单」原子写入 |
| `registry.json` | **单一法源台账**：状态机 `pending → registered → drafted → done` | 登记 / 著书 / 完成时写入 |
| `work/<order_id>/00_著作计划.md` | 著作工单骨架（章节规划由订单结构派生） | 著书阶段 |
| `work/<order_id>/01_卷首骨架.md` | 卷首三件套规划说明 | 著书阶段 |
| `README.md` | 本契约说明（静态占位，使目录恒存在） | 静态 |

## 铁律

- **只有二次确认才落盘**：取消 / ESC / 点遮罩一律零落盘。
- **原子写盘**：先写 `*.tmp` 再 `os.replace`；监视器以 `<!-- end of order -->`
  结束标记 + `json` 契约块校验完整性，半截文件拒解析并等下一次变更（上限 5 次）。
- **同秒不覆盖**：`order<时间戳>.md` 已存在则追加 `_2` / `_3`，绝不覆盖既有订单。
- **去抖与幂等**：目录变更 220ms 去抖；`registry.json` 记录状态机，重启补齐未处理
  订单、已 `done` 的订单不重复登记 / 重复著书。
- **不写 `books/`**：三书已封版；`wordcount.py` 只统计 `TARGETS` 三本，
  本目录汉字计入 **0**，字数账本零漂移。
- **零虚报**：`work/` 产物是著作计划与卷首骨架，**不是正文**；未指定章节数时
  不臆造章节。正式正文著述须 CSA 授权（会动 `books/` 与合订本账本），届时重算账本。
- **零发布动作**：commit / push / tag / PyPI / 站点全部归 CSA。

## 实现位置

| 层 | 文件 | 职责 |
| --- | --- | --- |
| 纯核心 | `src/nova_book/studio/directives.py` | 命名 / 原子写盘 / 解析 / 状态机 / 骨架 / 台账 md（零 Qt 依赖，可独立机检） |
| Qt 门面 | `src/nova_book/studio/main.py::StudioFacade` | `placeOrder` / `startWatching` / `orderFinished` 信号 / 后台线程 |
| 界面 | `src/nova_book/studio/qml/CommandPage.qml` | `NovaDialog` + `NovaMarkdown` 二次确认预览、下单 / 取消 / 回执 |
| 信号分流 | `src/nova_book/studio/qml/Main.qml` | `onOrderFinished` → ① 编书行报表 |

## 状态机

```text
（未下单）
   │ 对话框「确定并下单」
   ▼
pending ──监视器发现──▶ registered ──著书骨架──▶ drafted ──台账置位──▶ done
   │                         │                      │                    │
   └── 取消/ESC/遮罩         └── 幂等跳过            └── 幂等跳过         └── 重启补齐时跳过
       零落盘（不入状态机）
```
