# -*- coding: utf-8 -*-
"""用纯 HTML/CSS 画流程图（不依赖 Mermaid），截图后供 WPS 嵌入。"""
from __future__ import annotations

import subprocess
import sys
import time
from pathlib import Path
from urllib.parse import quote

ROOT = Path(r"I:\产品\EMS\docs\training\flows")
OUT = ROOT / "images"
PORT = 8771
BASE = f"http://127.0.0.1:{PORT}"
EDGE = Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe")
CHROME = Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe")
BROWSER = EDGE if EDGE.exists() else CHROME

CSS = """
*{box-sizing:border-box}
body{margin:0;padding:28px 36px 40px;font-family:"Microsoft YaHei","PingFang SC",sans-serif;background:#fff;color:#0f172a}
h1{font-size:22px;margin:0 0 8px;color:#0f766e}
.desc{color:#475569;font-size:14px;line-height:1.65;margin:0 0 20px;max-width:920px}
.legend{margin-top:18px;font-size:12px;color:#64748b;line-height:1.7;border-top:1px solid #e2e8f0;padding-top:12px;max-width:920px}
.flow{display:flex;flex-direction:column;align-items:center;gap:0;max-width:980px;margin:0 auto}
.row{display:flex;align-items:center;justify-content:center;gap:16px;flex-wrap:wrap;margin:4px 0}
.col{display:flex;flex-direction:column;align-items:center;gap:0}
.node{min-width:200px;max-width:280px;padding:10px 14px;border:1.5px solid #0f766e;border-radius:10px;background:#f0fdfa;text-align:center;font-size:13px;line-height:1.45;font-weight:600}
.node.start,.node.end{border-radius:22px;background:#ccfbf1}
.node.decision{transform:none;border-radius:8px;background:#fff7ed;border-color:#b45309;max-width:300px}
.node.warn{background:#ffedd5;border-color:#b45309}
.node.danger{background:#fee2e2;border-color:#b91c1c}
.node.mute{background:#f1f5f9;border-color:#64748b;border-style:dashed;font-weight:500}
.node.plain{background:#fff;border-color:#94a3b8}
.arrow{color:#64748b;font-size:18px;line-height:1;padding:2px 0}
.branch{display:flex;gap:28px;align-items:flex-start;justify-content:center;flex-wrap:wrap;width:100%}
.branch .arm{display:flex;flex-direction:column;align-items:center;min-width:220px}
.label{font-size:12px;color:#0f766e;font-weight:700;margin:2px 0 6px}
.label.warn{color:#b45309}
.label.danger{color:#b91c1c}
.sub{font-size:11px;font-weight:500;color:#64748b;display:block;margin-top:2px}
"""


def page(title: str, desc: str, body: str, legend: str) -> str:
    return f"""<!DOCTYPE html><html lang="zh-CN"><head><meta charset="UTF-8"/>
<style>{CSS}</style></head><body>
<h1>{title}</h1>
<p class="desc">{desc}</p>
<div class="flow">{body}</div>
<div class="legend">{legend}</div>
</body></html>"""


PAGES = {
    "flow_inspect": page(
        "点巡检业务流程图",
        "主责：巡检文员（企微扫码为主）。区域建码 → 现场录入 → 正常闭环 / 异常留证；异常且「立即维修」联动故障通知。",
        """
<div class="node start">开始</div><div class="arrow">↓</div>
<div class="node plain">选择状态正常的运营设备</div><div class="arrow">↓</div>
<div class="node plain">新增点巡检区域<span class="sub">区域编号唯一</span></div><div class="arrow">↓</div>
<div class="node">生成区域二维码<span class="sub">新增后永久不变</span></div><div class="arrow">↓</div>
<div class="node plain">下载或打包下载并现场张贴</div><div class="arrow">↓</div>
<div class="node decision">录入入口</div><div class="arrow">↓</div>
<div class="branch">
  <div class="arm"><div class="label">企微扫码</div><div class="node plain">扫码识别区域</div></div>
  <div class="arm"><div class="label">PC 点巡检记录</div><div class="node plain">选择已启用区域</div></div>
</div>
<div class="arrow">↓ 汇合</div>
<div class="node plain">按点巡检标准逐项填写</div><div class="arrow">↓</div>
<div class="node decision">是否全部检查项正常？</div>
<div class="branch" style="margin-top:8px">
  <div class="arm">
    <div class="label">是</div>
    <div class="node plain">说明/照片非必填</div><div class="arrow">↓</div>
    <div class="node plain">保存或提交</div><div class="arrow">↓</div>
    <div class="node end">正常闭环</div>
    <div class="arrow">⇣</div>
    <div class="node mute">平台审批承接（如需）</div>
  </div>
  <div class="arm">
    <div class="label warn">任一项异常</div>
    <div class="node warn">整单判定异常</div><div class="arrow">↓</div>
    <div class="node warn">必须上传现场照片</div><div class="arrow">↓</div>
    <div class="node warn">必须填写维修建议</div><div class="arrow">↓</div>
    <div class="node decision">是否立即维修？</div>
    <div class="branch" style="margin-top:6px;gap:12px">
      <div class="arm">
        <div class="label danger">是</div>
        <div class="node danger">沉淀故障通知（只读）</div><div class="arrow">↓</div>
        <div class="node danger end" style="border-radius:22px">转维修：故障报修</div>
      </div>
      <div class="arm">
        <div class="label warn">否</div>
        <div class="node plain">保存异常记录</div><div class="arrow">↓</div>
        <div class="node warn end" style="border-radius:22px">异常留痕结束</div>
        <div class="arrow">⇣</div>
        <div class="node mute">平台审批承接（如需）</div>
      </div>
    </div>
  </div>
</div>
""",
        "要点：区域码永久不变；任一项异常=整单异常；异常必须照片+维修建议；有巡检记录的区域不可删除。",
    ),
    "flow_maint": page(
        "保养业务流程图",
        "主责：维保人员。通知（只读）→ 周期/专项计划 → 平台审批生效 → 派工 → 完工；周期保养回写下次保养日。",
        """
<div class="node start">到达保养提醒条件</div><div class="arrow">↓</div>
<div class="node">系统生成保养通知业务记录</div><div class="arrow">↓</div>
<div class="node plain">保养通知列表只读查看</div><div class="arrow">↓</div>
<div class="node plain">新增保养计划 · 选择正常运营设备</div><div class="arrow">↓</div>
<div class="node decision">计划类型</div>
<div class="branch">
  <div class="arm"><div class="label">周期保养</div><div class="node plain">带出保养项目<span class="sub">回显上次验收日</span></div></div>
  <div class="arm"><div class="label">专项保养</div><div class="node plain">专项保养项目</div></div>
</div>
<div class="arrow">↓ 汇合</div>
<div class="node plain">填计划时间到分 · 人员可多选</div><div class="arrow">↓</div>
<div class="node plain">保存或提交</div><div class="arrow">↓</div>
<div class="node mute">平台审批承接</div><div class="arrow">↓</div>
<div class="node decision">计划是否生效？</div>
<div class="branch">
  <div class="arm"><div class="label warn">否</div><div class="node plain">等待 / 查看状态 → 再判断</div></div>
  <div class="arm"><div class="label">是</div><div class="node plain">保养完工选计划</div></div>
</div>
<div class="arrow">↓（生效后）</div>
<div class="node plain">添加派工记录</div><div class="arrow">↓</div>
<div class="node decision">派工时间校验</div>
<div class="branch">
  <div class="arm"><div class="label danger">交叉或早于生效</div><div class="node danger">拦截提示 → 改时间</div></div>
  <div class="arm"><div class="label">通过</div><div class="node plain">完工验收确认</div></div>
</div>
<div class="arrow">↓（通过后）</div>
<div class="node decision">是否周期保养？</div>
<div class="branch">
  <div class="arm">
    <div class="label">是</div>
    <div class="node">验收日+周期回写下次保养</div><div class="arrow">↓</div>
    <div class="node plain">可能生成后续保养通知</div><div class="arrow">↓</div>
    <div class="node end">周期保养闭环</div>
  </div>
  <div class="arm">
    <div class="label warn">专项</div>
    <div class="node warn">不回写下次保养</div><div class="arrow">↓</div>
    <div class="node warn end" style="border-radius:22px">专项保养闭环</div>
  </div>
</div>
""",
        "要点：通知页不能手工新增；未生效不能完工；派工时段不可交叉；专项不回写下次保养。",
    ),
    "flow_repair": page(
        "维修业务流程图",
        "主责：维保人员。巡检联动或手工报修 → 计划（可多条）→ 派工（一计划一次）→ 完工（一故障一次）。",
        """
<div class="node start danger" style="background:#fee2e2;border-color:#b91c1c">故障发现</div><div class="arrow">↓</div>
<div class="node decision">入口来源</div>
<div class="branch">
  <div class="arm">
    <div class="label danger">巡检异常且立即维修</div>
    <div class="node plain">故障通知只读</div><div class="arrow">↓</div>
    <div class="node plain">故障报修</div>
  </div>
  <div class="arm">
    <div class="label">直接报修</div>
    <div class="node plain">故障报修</div>
  </div>
</div>
<div class="arrow">↓ 汇合</div>
<div class="node plain">选设备并填写故障信息</div><div class="arrow">↓</div>
<div class="node plain">保存报修单 → 状态：待计划</div><div class="arrow">↓</div>
<div class="node">新增维修计划<span class="sub">时间晚于报修 · 一故障可多计划</span></div><div class="arrow">↓</div>
<div class="node plain">保存或提交</div><div class="arrow">↓</div>
<div class="node mute">平台审批承接</div><div class="arrow">↓</div>
<div class="node decision">是否继续加计划？</div>
<div class="branch">
  <div class="arm"><div class="label">是</div><div class="node plain">回到新增维修计划</div></div>
  <div class="arm"><div class="label">否</div><div class="node plain">计划生效且故障未完工</div></div>
</div>
<div class="arrow">↓</div>
<div class="node warn">维修派工 · 一计划一次</div><div class="arrow">↓</div>
<div class="node decision">作废计划？</div>
<div class="branch">
  <div class="arm"><div class="label">无派工</div><div class="node plain">允许作废</div></div>
  <div class="arm"><div class="label danger">已派工</div><div class="node danger">拦截：无法作废</div></div>
</div>
<div class="arrow">↓</div>
<div class="node plain">维修完工 · 回显全部计划与派工</div><div class="arrow">↓</div>
<div class="node decision">是否已完工过？</div>
<div class="branch">
  <div class="arm"><div class="label danger">是</div><div class="node danger">拦截：一故障一次完工</div></div>
  <div class="arm">
    <div class="label">否</div>
    <div class="node">验收确认</div><div class="arrow">↓</div>
    <div class="node plain">状态：已完工 · 设备状态恢复</div><div class="arrow">↓</div>
    <div class="node end">维修闭环结束</div>
  </div>
</div>
""",
        "硬规则：一故障多计划 · 一计划一派工 · 一故障一完工。故障通知不能代替报修单。",
    ),
}


def main():
    import urllib.request
    from PIL import Image, ImageChops

    OUT.mkdir(parents=True, exist_ok=True)
    for stem, html in PAGES.items():
        (ROOT / f"{stem}_visual.html").write_text(html, encoding="utf-8")

    proc = subprocess.Popen(
        [sys.executable, "-m", "http.server", str(PORT)],
        cwd=str(ROOT),
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    try:
        for _ in range(25):
            time.sleep(0.2)
            try:
                urllib.request.urlopen(f"{BASE}/flow_inspect_visual.html", timeout=1)
                break
            except Exception:
                continue

        def trim(im, pad=20):
            bg = Image.new(im.mode, im.size, (255, 255, 255))
            diff = ImageChops.difference(im, bg)
            diff = ImageChops.add(diff, diff, 2.0, -15)
            bbox = diff.getbbox()
            if not bbox:
                return im
            l, t, r, b = bbox
            return im.crop((max(0, l - pad), max(0, t - pad), min(im.width, r + pad), min(im.height, b + pad)))

        for stem in PAGES:
            html_name = f"{stem}_visual.html"
            tmp = OUT / f"_tmp_{stem}.png"
            url = f"{BASE}/{quote(html_name)}"
            cmd = [
                str(BROWSER), "--headless=new", "--disable-gpu", "--hide-scrollbars",
                "--window-size=1100,2400", f"--screenshot={tmp.resolve()}",
                "--virtual-time-budget=2000", url,
            ]
            subprocess.run(cmd, capture_output=True, timeout=90, cwd=str(OUT))
            src = tmp if tmp.is_file() else (OUT / "screenshot.png")
            if not src.is_file():
                print("FAIL", stem)
                continue
            im = Image.open(src).convert("RGB")
            im = trim(im)
            png = OUT / f"{stem}.png"
            jpg = OUT / f"{stem}.jpg"
            im.save(png, "PNG", optimize=True)
            im.save(jpg, "JPEG", quality=93)
            # 中文别名
            cn = {"flow_inspect": "flow_点巡检", "flow_maint": "flow_保养", "flow_repair": "flow_维修"}[stem]
            im.save(OUT / f"{cn}.png", "PNG", optimize=True)
            im.save(OUT / f"{cn}.jpg", "JPEG", quality=93)
            print("OK", stem, im.size, jpg.stat().st_size)
            try:
                tmp.unlink()
            except OSError:
                pass
    finally:
        proc.terminate()


if __name__ == "__main__":
    main()
