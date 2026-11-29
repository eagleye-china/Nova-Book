// src/nova_book/studio/qml/StudioTheme.qml
// 小诺工作室专属主题（唯一法源）：默认暗色 · 深墨蓝层级 · 品牌青星芒。
//
// 与 NovaTheme 的分工（不复制、不劫持库组件）：
//   NovaTheme   —— 库组件与设计令牌（几何 / 字阶 / 语义色 / AA 兜底），isDark 控制明暗。
//   StudioTheme —— 只管「工作室框架层」的专属表面与品牌（窗口 / 侧栏 / 顶栏 / 底栏 / 品牌卡）。
// 两者由 Main.qml 的 toggleTheme() 同步切换，启动即默认暗色。
//
// a11y: decorative —— 纯数据单例，不挂 Accessible.*。
pragma Singleton
import QtQuick

QtObject {
    id: st

    // ── 主题模式：工作室默认暗色 ───────────────────────────────
    property bool isDark: true
    function setDark(value) { st.isDark = value }
    function toggle() { st.isDark = !st.isDark }

    // ── 品牌（新星启卷：品牌青 → 靛紫）─────────────────────────
    readonly property color brand: "#4FC3F7"      // 品牌青 201° 的暗色态
    readonly property color brandB: "#A78BFA"     // 星芒渐变收束色
    readonly property color glow: "#7DD3FC"
    // 注意：属性名禁以 on 开头（QML 视作 on<Property> 信号处理器，坑位 82 同型）。
    readonly property color brandInk: "#0A1220"

    // ── 专属表面层级（深墨蓝，非 NovaTheme 的中性灰）────────────
    readonly property color bg: isDark ? "#0A0E16" : "#EEF2F8"
    readonly property color sidebar: isDark ? "#10151F" : "#FFFFFF"
    readonly property color topbar: isDark ? "#121826" : "#FFFFFF"
    readonly property color footer: isDark ? "#0E1320" : "#F4F6FA"
    readonly property color panel: isDark ? "#161D2B" : "#FFFFFF"
    readonly property color outline: isDark ? "#273146" : "#DDE3EC"
    readonly property color textColor: isDark ? "#E8EEF8" : "#1F2632"
    readonly property color textMuted: isDark ? "#93A1B8" : "#657088"

    // ── 品牌卡渐变端点（Rectangle + Gradient）──────────────────
    // 中亮蓝紫，白字实测对比 ≥ 5:1；徽标自身使用更亮的青紫渐变。
    readonly property color brandTop: "#3D5BD6"
    readonly property color brandBottom: "#7048D6"

    // ── qrc 资源（由 studio/resources_rc.py 注册，禁手改）────────
    readonly property url logo: "qrc:/nova_book/studio/icons/nova-studio.png"
    readonly property url mark: "qrc:/nova_book/studio/icons/nova-studio-mark.png"
}
