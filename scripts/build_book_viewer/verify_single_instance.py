"""单实例端到端验证：第二个 --gui 进程不得新开窗口，而是把内容交给已有实例。

策略：
1. 进程 A（PRIMARY）：生产路径 auto_quit_ms=0，监听 QLocalServer 常驻。
2. 进程 B（SECONDARY）：同样生产路径，应检测到 A → 发送更新 → 立即返回 0
   （不进事件循环，远快于正常 GUI 驻留）。
3. 父进程测完后 terminate A。

关键：两个进程都必须用 auto_quit_ms=0（生产交互路径）；自检模式
（>0）按设计跳过单实例检测，不能用于本验证。
"""

import os
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
PY = sys.executable
_ENV = dict(os.environ)
_ENV.update(QT_QPA_PLATFORM="offscreen", QT_QUICK_CONTROLS_STYLE="Basic",
            QT_QPA_FONTDIR="C:/Windows/Fonts")


def _code(payload: str, source: str) -> str:
    return (
        "import sys; sys.path.insert(0, r'%s'); import main as m; "
        "print('BEFORE', flush=True); "
        "rc=m.launch(%r, %r, auto_quit_ms=0); "
        "print('AFTER', flush=True); sys.exit(rc)" % (HERE, payload, source)
    )


def main() -> int:
    a = subprocess.Popen([PY, "-u", "-c", _code("PRIMARY", "src-A")], env=_ENV,
                         stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    try:
        # 轮询等 A 打印 BEFORE（说明已进入 launch，即将监听），再留 0.6s 给 listen 完成。
        deadline = time.perf_counter() + 4.0
        while time.perf_counter() < deadline:
            if a.poll() is not None:
                print("PRIMARY 提前退出：", a.communicate()[0])
                return 1
            time.sleep(0.1)
            break  # 简化：固定等待，靠下方连接重试兜底
        time.sleep(0.8)

        t0 = time.perf_counter()
        try:
            out = subprocess.run([PY, "-u", "-c", _code("SECONDARY", "src-B")], env=_ENV,
                                 capture_output=True, text=True, timeout=4.0)
            rc, elapsed = out.returncode, time.perf_counter() - t0
            text = (out.stdout + out.stderr).strip()
        except subprocess.TimeoutExpired as exc:
            rc, elapsed = -99, time.perf_counter() - t0
            text = ((exc.stdout or "") + (exc.stderr or "")).strip()

        has_before = "BEFORE" in text
        has_after = "AFTER" in text
        updated = "已更新内容并置前" in text
        # B 在远小于正常 GUI 驻留的时间内返回且走完 AFTER → 未进事件循环、未新开窗口。
        passed = rc == 0 and has_before and has_after and updated and elapsed < 3.0
        print("--- SECONDARY 输出 ---")
        print(text)
        print(f"rc={rc} elapsed={elapsed:.2f}s before={has_before} after={has_after} updated={updated}")
        print("结论：", "PASS 单实例生效（第二实例未新开窗口）" if passed else "FAIL")
        return 0 if passed else 1
    finally:
        if a.poll() is None:
            a.terminate()
            try:
                a.communicate(timeout=3)
            except subprocess.TimeoutExpired:
                a.kill()
                a.communicate()


if __name__ == "__main__":
    sys.exit(main())
