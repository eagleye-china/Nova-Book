# Changelog
所有版本变更记录，遵循 [Semantic Versioning](https://semver.org/) 规范。

> 未发布（本地）：确立「小诺（Nova）AI 出版社」身份，著者统一署名小诺（Nova）；
> 新增 `PUBLISHER.md` 章程与 `README_EN.md`，重写 `README.md` / `README_zh.md` 书目总目；
> `pyproject.toml` 描述与著者 / 编委元数据同步。新增 book003《智慧工厂》著述。
> 11-29 16:46 工作室：封皮首创默认勾选；一书一封皮 3 张主封皮
> （`cover001` 由 `make_covers.py` 依 `BOOK_META` 程序化绘制，`cover002/003` 派生自 CSA 原图）；
> 轮播受控写回**根因修复** + 左右按钮 / 页码 / 书名标注；三书卷首三件套齐备并校准字数账本
> （`53,922 / 825,396 / 100,092`，`gap=0`、合订本零漂移）；标语改「小诺出马 翰墨生花」
> （底栏 `NovaChip` 印鉴 / 总览翰墨印鉴块）。
> 11-29 17:20 工作室：封皮定调**两层资产分工** —— 书籍卷首 / 合订本 / 出书一律用
> `images/` 下 **1536×2048 未降采样原图**（`00_封面.md` 不再引用 qrc 缩略副本）；
> `resources/images/` 的 480×640 缩略图只服务工作室轮播。book001 无 CSA 原图，
> 由 `make_covers.py` 程序化绘制全尺寸母版 `images/cover001.png` 再由母版派生缩略图，
> 两份同源；4 张既有 CSA 原图零移动 / 零改写 / 零删除。字数账本重算
> `53,922 / 825,400 / 100,096`（合计 `979,418`，`gap=0`、`merged==source` 零漂移）。
> 11-29 17:37 工作室：CSA 在 IDE 里把 `images/` 归一为 ASCII 命名 ——
> 使用中主封皮 `cover001/002/003.png`（编号即书号），备用 `cover0021/0031.png`
> 零引用；`COVER_SOURCES` 由三列简化为两列 `(文件名, 书号)`，**不再维护中文名
> 对应关系**，`images/` 与 `resources/images/` 同名。三书 `00_封面.md` 与
> 合订本引用全改 ASCII；4 张 CSA 原图仅改名、字节零改动。字数账本重算
> `53,922 / 825,392 / 100,088`（合计 `979,402`，`gap=0`、`merged==source` 零漂移）。
> 11-29 17:47 工作室：① 左侧导航改**抽屉式收起**（220px 展开 ↔ 48px 图标窄条，
> 顶栏最左加 nova-forge「收起配方库」同款 30×30 分栏按钮，收起态仍可逐页切换）；
> ② 编书表单原生 `GridLayout` → 库组件 **`NovaRow` + `NovaCol` 12 栅格**
> （3 行 / 5 列 `cols:6/6/6/6/12` + `gutter:6`），5 个 `NovaInput` 统一
> `stackLabel:true` 修掉「有值浮起 / 空值居中」的高低不平。
> **库里没有 `NovaGridLayout`**；Quasar Flex Grid 对应能力已完现于 147 冻结面
> （`NovaRow`/`NovaCol`/`NovaFlexLayout`/`NovaLayout`/`NovaDrawer`/`NovaSidebar` 等），
> 本轮 pyside-nova **零源码改动**、147 类型零漂移、指纹 `9966483dda5a53c4` 不变。
> 自检新增抽屉 220→48→220px 运行时 + 栅格静态机检 + 第六张收起态截图。
> 字数账本未动（仍 `979,402`）；版本不变，发布（commit / push / tag / PyPI / 站点）归 CSA。
> 11-29 19:22 工作室：**编撰书籍指令逻辑落地（订书单流水线）** ——
> 「下达编书指令」→ `NovaDialog`（`contentDelegate` 塞 `NovaMarkdown` 显示 md）二次确认
> → 点「确定并下单」才由 `studio.placeOrder` 原子写盘 `directives/orderYYYYMMDDhhmmss.md`
> （`*.tmp`→`os.replace`、同秒 `_2` 不覆盖、含 `json` 契约块与结束标记）；
> 取消 / ESC / 点遮罩一律零落盘。`QFileSystemWatcher` 监视 `directives/` + 220ms 去抖
> + 完整性校验 + `registry.json` 状态机 `pending→registered→drafted→done`（幂等、重启补齐），
> 小诺登记并著书：产物 `directives/work/<order_id>/`（著作计划 + 卷首骨架，章节由订单结构
> 派生、未指定不臆造），回执 + 订单台账 GFM 回 ① 行报表。
> **订单产物不写 `books/`、不计入三书汉字账本（`979,402` 零漂移）、零发布动作（归 CSA）**；
> 正式正文著述须 CSA 授权。纯核心 `directives.py` 零 Qt 依赖，`--verify` 用临时目录做真实
> 往返、真实 `directives/` 零污染；`FACILITIES` 第 9 项「订书台」实判。
> 史料口径改判：原「指令单不落盘」由 CSA 授权覆盖，自检旧断言同步改判、史料不回改。
> 版本不变，发布（commit / push / tag / PyPI / 站点）归 CSA。
> 11-29 收尾 · 工作室：**订书对话框可视性修复（坑位 49 同源 · 回库打磨）** ——
> 首轮 19:22 只对 `NovaDialog` 做了离屏冒烟（对象创建 / `popupCount=1` / 坏消息 0），
> 视觉专项截图却暴露「遮罩生效、卡片整块空白」：根因是 `NovaDialogCard.qml` 的
> `layer.effect: MultiEffect` 把整张卡片（标题 / 正文 / 内容委托 / 按钮）一并纳入
> 离屏纹理，Qt 6.12 下不渲染（与 `NovaCard` 真机白色遮挡同源）。探针关闭
> `card.layer.enabled` 后卡片完整可见，坐实根因。按「不缘木求鱼，回库组件打磨」
> 与 `NovaCard.qml` 既定范式，回 `pyside-nova` 移除 `NovaDialogCard` /
> `NovaDialogShell` 两处 `layer.effect: MultiEffect` 及未用的
> `import QtQuick.Effects`，浮起层次改由 1px 描边色阶
> `Qt.darker(NovaTheme.outline, 1.15)` 表达（2 文件 10+/20-）。
> **新增第七张正式截图** `studio_order_dialog.png` 固化打开态（标题 / 说明 /
> `NovaMarkdown` 指令单正文 / 「返回修改 · 确定并下单」双按钮 / 遮罩压暗）；
> `verify_studio.py` 加静态红线锁（两库组件源码不得再出现
> `layer.effect: MultiEffect`）+ 运行时弹层 1 层 / 卡片可见断言。
> 临时探针 `_probe_dialog_nolayer.png` 已清理。
> 生成器链重跑：`docs/ai/api/Nova.Controls.NovaDialogShell.json` 仅 **42 处机械
> 行号派生、0 处非 line 变化**；三 `--check` 全绿、**147 类型零漂移 · 命名红线 0 ·
> 指纹 `9966483dda5a53c4`** · qmllint **0 error / 571 warning 预算内** ·
> 生成器幂等复跑零新增。`--verify` **EXIT=0 全绿**（七张 1360×860 截图 ·
> Qt 坏消息 0 · 真实 `directives/` 零污染）。字数账本 `979,402` 零漂移；
> 零 commit / push / tag / PyPI / 站点，两仓 HEAD 未动，发布归 CSA。

## [0.1.0] - 2026-11-28
### ✨ Features
- 初始版本发布，搭建完整的企业级工程骨架。
- 完成 PyPI 和 GitHub 的发版流水线配置。
