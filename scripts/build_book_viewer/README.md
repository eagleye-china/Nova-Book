# build_book 控制台报表查看器（正式功能）

把 `build_book.py` 的控制台输出以 Markdown 渲染到 `NovaCard + NovaMarkdown` 窗口。
已于 2026-11-29 集成进 `build_book.py` 主流程（`--gui`），CLI 路径零回归。

## 用法

### 1. 构建并直接弹窗（正式入口）

```bash
python scripts/build_book.py --book book20261128_01 --fast --no-docx --gui
```

- 构建输出**照常回显到控制台**，同时弹出 Markdown 报表窗口。
- `--gui` 依赖 PySide6 + pyside-nova，仅在该参数出现时按需导入；普通构建不受影响。
- CI / 无人值守可加 `--gui-timeout 1500`（毫秒）让窗口定时关闭。
- **单实例**：重复执行 `--gui` 不会新开第二个窗口。第二实例通过 `QLocalServer` 检测
  到已有窗口后，把新报表内容发给它、置前并立即退出；已有窗口原地更新。这根治了
  真机上「多窗口完全重合 → 内容叠成两层」的假缺陷（详见坑位章节）。
  `--gui-timeout`（自检模式）按设计跳过单实例检测，避免自检实例互相干扰。

### 2. md_checker 扫描报表（同一 GUI 链路）

```bash
python scripts/md_checker.py --all --gui                 # 全量扫描汇总表
python scripts/md_checker.py --book book20261128_01 --gui        # 单本逐文件状态
python scripts/md_checker.py --all --gui --gui-timeout 1500   # CI/无人值守
```

- `md_checker.py` 复用本查看器的 `console_to_markdown()` + `launch()`：ANSI 剥离、
  `[扫描]/[完成]/[空壳]/[总结]` 标签转 emoji 列表、`--all` 手写管道汇总表转 GFM 表格。
- 来源标注如实显示 `scripts/md_checker.py --all` / `--book xxx`。
- 与 build_book 共用单实例机制：已有报表窗口时更新内容、不新开。
- CLI 路径（`--all` / `--book` 无 `--gui`）输出逐字不变。

### 3. 独立查看器（免重跑构建）

```bash
# 从已有捕获文本渲染
python scripts/build_book_viewer/main.py --raw-file /tmp/build_out.txt

# 直接跑一次构建再渲染
python scripts/build_book_viewer/main.py --book book20261128_01 --fast --no-docx

# 只看转译后的 Markdown，不开窗口
python scripts/build_book_viewer/main.py --raw-file /tmp/build_out.txt --print-only

# 管道接入（build_book 捕获文本由 stdin 传入）
python scripts/build_book_viewer/main.py --from-stdin --print-only < /tmp/build_out.txt
```

## 转译规则（`console_to_markdown`）

| 控制台元素 | Markdown 映射 |
| --- | --- |
| `========== 🚀 开始构建: book20261128_01 ==========` | `# 🚀 开始构建: book20261128_01` |
| `[合并] / [成功] / [跳过] / [封面]` | `- 🔄/✅/⏭️/🖼️ **[标签]** 正文` |
| `📊 构建产物与耗时报表` + `指标 : 数值` | GFM 表格（指标 / 数值两列） |
| ANSI 色码 `\033[xxm` | 剥离（避免渲染成乱码） |
| 纯 `====` / `----` 装饰线 | 省略（表格自带结构） |

信息逐条保留，只补结构，不增删改语义。

## 自检

```bash
python scripts/build_book_viewer/verify_offscreen.py            # 组件渲染 + 明暗双态截图
python scripts/build_book_viewer/verify_gui_integration.py      # --gui 端到端链路 + 截图
python scripts/build_book_viewer/verify_single_instance.py      # 第二个 --gui 不新开窗口
```

## 关键约束（坑位）

- `NovaCard.body` 是 `Column`，其直接子项禁用 `anchors.fill`（坑位 81 同型）。修法：先放一个显式尺寸的 `Item` 作 Column 子项，再让 `NovaMarkdown` 锚到它，外层 `clip: true`。
- **★ 真机「三处假缺陷」的真相 = 多窗口叠加（08:20/08:37/08:45/08:50 四张截图复盘）**：伙伴反复反馈「左上压扁火箭/两行引用 + 左右表格被裁/没铺满」，离屏始终无法复现。逐像素判读发现铁证：同一句引用行出现两次（字号一大一小）、火箭两个（一个被裁）、左侧红框内是**两套错位并排的完整表格**、卡片边框两条相距约 30px。而代码层 `ApplicationWindow`/`NovaMarkdown` 均唯一、`markdown: reportMd` 一次性绑定、实测 `NovaMarkdown` 只 rebuild 1 次、转译产物引用行只 1 次——**单窗口物理上无法产生两套错位表格**。根因是多次执行 `--gui` 弹出多个窗口，Qt 默认位置相同导致完全重合，内容叠成两层。**根治：`launch()` 加 `QLocalServer` 单实例**（键 `nova_build_book_viewer_single_instance`），第二实例发送新内容给已有窗口后退出，不再新开。`verify_single_instance.py` 端到端验证 0.35s 内返回、0 新窗口。
  - 教训：此前「双重 rebuild 残影 / 表格内部边距」两次诊断都是错的方向——把窗口叠加的表象当成渲染缺陷。凡真机异常先数「元素是否成对出现」排查多实例，再动组件布局。
  - `markdown` 保持 `reportMd` 一次性绑定（正确修法，保留）；**`markdown: ""` + `Qt.callLater` 延迟注入是废弃的错误修法**，勿再引入。
- **GFM 表格左右留白**：`NovaMarkdown` 内部表格固定 `x:14 / width:parent.width-28`（库组件冻结面，不可改）。当前 `anchors.margins: -12` 抵消内部 14px + 外层 `Item.clip: true`，表格贴齐卡片内容区。（注：真机曾误报的「两侧竖带」实为双窗口边框，非此边距所致。）
- **手写管道表转 GFM**：`md_checker --all` 输出的是空格填充的 `|` 列 + `---` 装饰线，转译器用 `_normalize_pipe_tables()` 把连续 ≥2 行的管道块转成规范 GFM；段落拼接对表格行不插空行，否则表格被拆成散行。build_book 无管道行，零回归。
- `NovaCard` 的 `MultiEffect` 阴影 `anchors.margins: -24` 使 `childrenRect.width` 比 `card.width` 大 48px；不要让内容直接依赖 `childrenRect`。
- QML `string.length` 按 UTF-16 码元计，Python `len()` 按 Unicode 码点计，emoji 代理对致差，比较时用 UTF-16 口径。
- 离屏需 `QT_QPA_PLATFORM=offscreen` + `QT_QUICK_CONTROLS_STYLE=Basic` + `QT_QPA_FONTDIR=C:/Windows/Fonts`；**离屏截图不等价于真机窗口**，涉及视觉裁切/残影必须以真机反馈为准，并优先排查多窗口叠加。
