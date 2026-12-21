# -*- coding: utf-8 -*-
"""Batch capture EMS prototype screenshots via Edge/Chrome headless."""
from __future__ import annotations

import subprocess
import sys
import time
from pathlib import Path
from urllib.parse import quote

ROOT = Path(r"I:\产品\EMS")
PROTO = ROOT / "prototype" / "versions" / "v1.0.0"
OUT = ROOT / "docs" / "manual" / "screenshots"
PORT = 8765
BASE = f"http://127.0.0.1:{PORT}"

EDGE = Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe")
CHROME = Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe")
BROWSER = EDGE if EDGE.exists() else CHROME

SHOTS: list[tuple[str, str, dict]] = [
    ("图3.1.1-1", "基础配置_设备清单_page.html", {}),
    ("图3.1.1-2", "基础配置_设备清单_新增.html", {}),
    ("图3.1.2-1", "基础配置_保养标准_page.html", {}),
    ("图3.1.2-2", "基础配置_保养标准_新增.html", {}),
    ("图3.1.3-1", "基础配置_点巡检标准_page.html", {}),
    ("图3.1.3-2", "基础配置_点巡检标准_新增.html", {}),
    ("图3.1.4-1", "基础配置_参数配置_page.html", {}),
    ("图3.2.1-1", "设备运营_运营设备_page.html", {}),
    ("图3.2.1-2", "设备运营_运营设备_新增.html", {}),
    ("图3.2.1-3", "设备运营_运营设备_新增.html", {"step2": True}),
    ("图3.2.1-4", "设备运营_运营设备_查看.html", {}),
    ("图3.2.2-1", "设备运营_投保记录_page.html", {}),
    ("图3.2.2-2", "设备运营_投保记录_新增.html", {}),
    ("图3.2.3-1", "设备运营_理赔记录_page.html", {}),
    ("图3.2.3-2", "设备运营_理赔记录_新增.html", {}),
    ("图3.2.4-1", "设备运营_设备租赁_page.html", {}),
    ("图3.2.4-2", "设备运营_设备租赁_新增.html", {}),
    ("图3.2.5-1", "设备运营_设备报废_page.html", {}),
    ("图3.2.5-2", "设备运营_设备报废_新增.html", {}),
    ("图3.2.6-1", "设备运营_设备处置_page.html", {}),
    ("图3.2.6-2", "设备运营_设备处置_新增.html", {}),
    ("图3.3.1-1", "点巡检_点巡检区域_page.html", {}),
    ("图3.3.1-2", "点巡检_点巡检区域_新增.html", {}),
    ("图3.3.1-3", "点巡检_点巡检区域_二维码.html", {}),
    ("图3.3.2-1", "点巡检_点巡检记录_page.html", {}),
    ("图3.3.2-2", "点巡检_点巡检记录_新增正常.html", {}),
    ("图3.3.2-3", "点巡检_点巡检记录_新增异常.html", {}),
    ("图3.4.1-1", "保养管理_保养通知_page.html", {}),
    ("图3.4.1-2", "保养管理_保养通知_查看.html", {}),
    ("图3.4.2-1", "保养管理_保养计划_page.html", {}),
    ("图3.4.2-2", "保养管理_保养计划_新增周期.html", {}),
    ("图3.4.3-1", "保养管理_保养完工_page.html", {}),
    ("图3.4.3-2", "保养管理_保养完工_新增.html", {}),
    ("图3.5.1-1", "设备维修_故障通知_page.html", {}),
    ("图3.5.1-2", "设备维修_故障通知_查看.html", {}),
    ("图3.5.2-1", "设备维修_故障报修_page.html", {}),
    ("图3.5.2-2", "设备维修_故障报修_新增.html", {}),
    ("图3.5.3-1", "设备维修_维修计划_page.html", {}),
    ("图3.5.3-2", "设备维修_维修计划_新增.html", {}),
    ("图3.5.4-1", "设备维修_维修派工_page.html", {}),
    ("图3.5.4-2", "设备维修_维修派工_新增.html", {}),
    ("图3.5.5-1", "设备维修_维修完工_page.html", {}),
    ("图3.5.5-2", "设备维修_维修完工_新增.html", {}),
    ("图3.6.1-1", "运行管理_加油记录_page.html", {}),
    ("图3.6.1-2", "运行管理_加油记录_新增.html", {}),
    ("图3.7.1-1", "wecom/wecom_入口.html", {"mobile": True}),
    ("图3.7.1-2", "wecom/wecom_录入正常.html", {"mobile": True}),
    ("图3.7.1-3", "wecom/wecom_录入异常.html", {"mobile": True}),
]


def encode_url(rel: str) -> str:
    parts = rel.replace("\\", "/").split("/")
    return "/".join(quote(p, safe="") for p in parts)


def find_server() -> subprocess.Popen | None:
    import urllib.request

    try:
        urllib.request.urlopen(f"{BASE}/index.html", timeout=2)
        return None
    except Exception:
        pass

    proc = subprocess.Popen(
        [sys.executable, "-m", "http.server", str(PORT)],
        cwd=str(PROTO),
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    for _ in range(20):
        time.sleep(0.3)
        try:
            urllib.request.urlopen(f"{BASE}/index.html", timeout=1)
            return proc
        except Exception:
            continue
    raise RuntimeError("static server failed to start")


def capture_one(fig: str, rel: str, opts: dict) -> tuple[bool, str]:
    out = OUT / f"{fig}.png"
    tmp = OUT / f"_tmp_{abs(hash(fig)) % 10_000_000}.png"
    if tmp.exists():
        tmp.unlink()
    url = f"{BASE}/pages/{encode_url(rel)}"
    size = "430,932" if opts.get("mobile") else "1440,900"
    cmd = [
        str(BROWSER),
        "--headless=new",
        "--disable-gpu",
        "--hide-scrollbars",
        f"--window-size={size}",
        f"--screenshot={tmp.resolve()}",
        "--virtual-time-budget=5000",
        url,
    ]
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=90, cwd=str(OUT))
        cwd_shot = OUT / "screenshot.png"
        src = None
        if tmp.is_file() and tmp.stat().st_size > 2048:
            src = tmp
        elif cwd_shot.is_file() and cwd_shot.stat().st_size > 2048:
            src = cwd_shot
        if src:
            if out.exists():
                out.unlink()
            src.replace(out)
            return True, f"ok {out.stat().st_size}"
        err = (r.stderr or r.stdout or "")[:300]
        return False, f"empty/missing: {err}"
    except Exception as e:
        return False, str(e)
    finally:
        if tmp.exists() and tmp != out:
            try:
                tmp.unlink()
            except OSError:
                pass


def main():
    if not BROWSER.exists():
        print("NO_BROWSER")
        sys.exit(1)
    OUT.mkdir(parents=True, exist_ok=True)
    print(f"BROWSER={BROWSER}", flush=True)
    print(f"OUT={OUT}", flush=True)
    proc = find_server()
    ok, fail = [], []
    step2_tmp = PROTO / "pages" / "_tmp_运营设备_step2.html"
    try:
        step2_src = PROTO / "pages" / "设备运营_运营设备_新增.html"
        if step2_src.exists():
            html = step2_src.read_text(encoding="utf-8")
            inject = (
                "<script>document.addEventListener('DOMContentLoaded',function(){"
                "var b=document.getElementById('btnNext'); if(b) b.click();"
                "});</script>"
            )
            step2_tmp.write_text(
                html.replace("</body>", inject + "\n</body>"), encoding="utf-8"
            )

        for fig, rel, opts in SHOTS:
            use_rel = "_tmp_运营设备_step2.html" if opts.get("step2") else rel
            page = PROTO / "pages" / Path(use_rel)
            if not page.exists():
                fail.append((fig, f"missing page {page}"))
                print(f"FAIL {fig}: missing {page}", flush=True)
                continue
            success, msg = capture_one(fig, use_rel, opts)
            if success:
                ok.append(fig)
                print(f"OK {fig}: {msg}", flush=True)
            else:
                fail.append((fig, msg))
                print(f"FAIL {fig}: {msg}", flush=True)
    finally:
        if step2_tmp.exists():
            try:
                step2_tmp.unlink()
            except OSError:
                pass
        if proc:
            proc.terminate()

    print(f"\nDONE ok={len(ok)} fail={len(fail)}", flush=True)
    for f, m in fail:
        print(f"  FAIL {f}: {m}", flush=True)
    return 0 if not fail else 1


if __name__ == "__main__":
    raise SystemExit(main())
