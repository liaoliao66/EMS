# -*- coding: utf-8 -*-
"""生成三条业务线独立流程图页并截图"""
from __future__ import annotations

import subprocess
import sys
import time
from pathlib import Path
from urllib.parse import quote

ROOT = Path(r"I:\产品\EMS\docs\training\flows")
OUT = ROOT / "images"
PORT = 8767
BASE = f"http://127.0.0.1:{PORT}"
EDGE = Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe")
CHROME = Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe")
BROWSER = EDGE if EDGE.exists() else CHROME

COMMON_HEAD = """<!DOCTYPE html>
<html lang="zh-CN"><head>
<meta charset="UTF-8"/>
<script src="https://cdn.jsdelivr.net/npm/mermaid@10/dist/mermaid.min.js"></script>
<style>
body{margin:0;padding:28px 36px 40px;font-family:-apple-system,BlinkMacSystemFont,"PingFang SC","Microsoft YaHei",sans-serif;background:#fff;color:#0f172a;}
h1{font-size:22px;margin:0 0 8px;color:#0f766e;}
.desc{color:#475569;font-size:14px;line-height:1.65;margin:0 0 20px;}
.mermaid{display:flex;justify-content:center;}
.legend{margin-top:16px;font-size:12px;color:#64748b;line-height:1.7;border-top:1px solid #e2e8f0;padding-top:12px;}
</style></head><body>
"""

COMMON_TAIL = """
<script>
mermaid.initialize({startOnLoad:true,theme:'base',
themeVariables:{primaryColor:'#f0fdfa',primaryTextColor:'#0f172a',primaryBorderColor:'#0f766e',
lineColor:'#64748b',secondaryColor:'#f8fafc',tertiaryColor:'#fff',
fontFamily:'-apple-system,BlinkMacSystemFont,PingFang SC,Microsoft YaHei,sans-serif'},
flowchart:{curve:'basis',htmlLabels:true,padding:14}});
</script></body></html>
"""

PAGES = {
    "flow_点巡检.png": (
        "点巡检业务流程图",
        "主责：巡检文员（企微扫码为主）。区域建码 → 现场录入 → 正常闭环 / 异常留证；异常且「立即维修」联动故障通知。",
        """
flowchart TD
  A([开始]) --> B[选择状态正常的运营设备]
  B --> C[新增点巡检区域<br/>区域编号唯一]
  C --> D[生成区域二维码<br/>新增后永久不变]
  D --> E[下载或打包下载并现场张贴]
  E --> G{录入入口}
  G -->|企微扫码| H[扫码识别区域]
  G -->|PC 点巡检记录| I[选择已启用区域]
  H --> J[按点巡检标准逐项填写]
  I --> J
  J --> K{是否全部检查项正常?}
  K -->|是| L[说明/照片非必填]
  L --> M[保存或提交]
  M --> N([正常闭环])
  K -->|任一项异常| O[整单判定异常]
  O --> P[必须上传现场照片]
  P --> Q[必须填写维修建议]
  Q --> R{是否立即维修?}
  R -->|是| S[沉淀故障通知只读]
  S --> T([转维修：故障报修])
  R -->|否| V[保存异常记录]
  V --> W([异常留痕结束])
  M -.-> X[[平台审批承接]]
  V -.-> X
  style A fill:#ccfbf1,stroke:#0f766e
  style N fill:#ccfbf1,stroke:#0f766e
  style D fill:#f0fdfa,stroke:#0f766e
  style P fill:#ffedd5,stroke:#b45309
  style Q fill:#ffedd5,stroke:#b45309
  style S fill:#fee2e2,stroke:#b91c1c
  style T fill:#fee2e2,stroke:#b91c1c
  style W fill:#ffedd5,stroke:#b45309
  style X fill:#f1f5f9,stroke:#64748b,stroke-dasharray:4 3
""",
        "要点：区域码永久不变；任一项异常=整单异常；异常必须照片+维修建议；有巡检记录的区域不可删除。",
    ),
    "flow_保养.png": (
        "保养业务流程图",
        "主责：维保人员。通知（只读）→ 周期/专项计划 → 平台审批生效 → 派工 → 完工；周期保养回写下次保养日。",
        """
flowchart TD
  A([到达保养提醒条件]) --> B[系统生成保养通知业务记录]
  B --> C[保养通知列表只读查看]
  C --> D[新增保养计划]
  D --> E[选择正常运营设备]
  E --> F{计划类型}
  F -->|周期保养| G[带出保养项目<br/>回显上次验收日]
  F -->|专项保养| H[专项保养项目]
  G --> I[填计划时间到分<br/>人员可多选]
  H --> I
  I --> J[保存或提交]
  J --> K[[平台审批承接]]
  K --> L{计划是否生效?}
  L -->|否| M[等待 / 查看状态]
  M --> L
  L -->|是| N[保养完工选计划]
  N --> O[添加派工记录]
  O --> Q{派工时间校验}
  Q -->|交叉或早于生效| R[拦截提示]
  R --> O
  Q -->|通过| S[完工验收确认]
  S --> U{是否周期保养?}
  U -->|是| V[验收日+周期回写下次保养]
  V --> W[可能生成后续保养通知]
  W --> X([周期保养闭环])
  U -->|专项| Y[不回写下次保养]
  Y --> Z([专项保养闭环])
  style A fill:#ccfbf1,stroke:#0f766e
  style B fill:#f0fdfa,stroke:#0f766e
  style K fill:#f1f5f9,stroke:#64748b,stroke-dasharray:4 3
  style R fill:#fee2e2,stroke:#b91c1c
  style V fill:#ccfbf1,stroke:#0f766e
  style X fill:#ccfbf1,stroke:#0f766e
  style Z fill:#ffedd5,stroke:#b45309
""",
        "要点：通知页不能手工新增；未生效不能完工；派工时段不可交叉；专项不回写下次保养。",
    ),
    "flow_维修.png": (
        "维修业务流程图",
        "主责：维保人员。巡检联动或手工报修 → 计划（可多条）→ 派工（一计划一次）→ 完工（一故障一次）。",
        """
flowchart TD
  A([故障发现]) --> B{入口来源}
  B -->|巡检异常且立即维修| C[故障通知只读]
  C --> D[故障报修]
  B -->|直接报修| D
  D --> E[选设备并填写故障信息]
  E --> F[保存报修单]
  F --> G[状态:待计划]
  G --> H[新增维修计划<br/>时间晚于报修时间]
  H --> I[保存或提交]
  I --> J[[平台审批承接]]
  J --> K{是否继续加计划?}
  K -->|是 一故障多计划| H
  K -->|否| L{计划生效且故障未完工?}
  L -->|否| M[等待生效]
  M --> L
  L -->|是| N[维修派工<br/>一计划一次]
  N --> O{作废计划?}
  O -->|无派工| P[允许作废]
  O -->|已派工| Q[拦截无法作废]
  N --> R[维修完工<br/>回显全部计划与派工]
  R --> T{是否已完工过?}
  T -->|是| U[拦截:一故障一次完工]
  T -->|否| V[验收确认]
  V --> W[状态:已完工]
  W --> X[设备运行状态恢复]
  X --> Y([维修闭环结束])
  style A fill:#fee2e2,stroke:#b91c1c
  style C fill:#f8fafc,stroke:#94a3b8
  style J fill:#f1f5f9,stroke:#64748b,stroke-dasharray:4 3
  style Q fill:#fee2e2,stroke:#b91c1c
  style U fill:#fee2e2,stroke:#b91c1c
  style Y fill:#ccfbf1,stroke:#0f766e
  style N fill:#ffedd5,stroke:#b45309
  style V fill:#ccfbf1,stroke:#0f766e
""",
        "硬规则：一故障多计划 · 一计划一派工 · 一故障一完工。故障通知不能代替报修单。",
    ),
}


def write_pages():
    ROOT.mkdir(parents=True, exist_ok=True)
    files = []
    for i, (png_name, (title, desc, chart, legend)) in enumerate(PAGES.items(), 1):
        html_name = png_name.replace(".png", ".html")
        body = (
            COMMON_HEAD
            + f"<h1>{title}</h1><p class='desc'>{desc}</p>"
            + f"<pre class='mermaid'>\n{chart}\n</pre>"
            + f"<div class='legend'>{legend}</div>"
            + COMMON_TAIL
        )
        path = ROOT / html_name
        path.write_text(body, encoding="utf-8")
        files.append((png_name, html_name))
    return files


def main():
    import urllib.request

    files = write_pages()
    OUT.mkdir(parents=True, exist_ok=True)
    proc = subprocess.Popen(
        [sys.executable, "-m", "http.server", str(PORT)],
        cwd=str(ROOT),
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    try:
        for _ in range(30):
            time.sleep(0.2)
            try:
                urllib.request.urlopen(f"{BASE}/flow_点巡检.html", timeout=1)
                break
            except Exception:
                continue
        ok, fail = [], []
        for png_name, html_name in files:
            out = OUT / png_name
            tmp = OUT / f"_tmp_{png_name}"
            url = f"{BASE}/{quote(html_name)}"
            cmd = [
                str(BROWSER),
                "--headless=new",
                "--disable-gpu",
                "--hide-scrollbars",
                "--window-size=1280,2200",
                f"--screenshot={tmp.resolve()}",
                "--virtual-time-budget=8000",
                url,
            ]
            subprocess.run(cmd, capture_output=True, timeout=120, cwd=str(OUT))
            src = tmp if tmp.is_file() and tmp.stat().st_size > 5000 else (OUT / "screenshot.png")
            if src.is_file() and src.stat().st_size > 5000:
                if out.exists():
                    out.unlink()
                src.replace(out)
                ok.append(f"{png_name}:{out.stat().st_size}")
            else:
                fail.append(png_name)
            if tmp.exists() and tmp != out:
                try:
                    tmp.unlink()
                except OSError:
                    pass
        log = ROOT / "_flow_capture_log.txt"
        log.write_text("\n".join(ok + [f"FAIL {x}" for x in fail]), encoding="utf-8")
        print("OK", len(ok), "FAIL", len(fail))
        return 0 if not fail else 1
    finally:
        proc.terminate()


if __name__ == "__main__":
    raise SystemExit(main())
