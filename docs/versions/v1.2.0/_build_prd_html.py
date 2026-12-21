# -*- coding: utf-8 -*-
from pathlib import Path

base = Path(__file__).resolve().parent
prd = (base / "prd.md").read_text(encoding="utf-8")
safe = prd.replace("</script>", "<\\/script>")

html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>智能设备管理 EMS PRD v1.2.0</title>
  <script src="https://cdn.tailwindcss.com"></script>
  <script src="https://cdn.jsdelivr.net/npm/marked@11.1.1/marked.min.js"></script>
  <script src="https://cdn.jsdelivr.net/npm/mermaid@10/dist/mermaid.min.js"></script>
  <style>
    :root {{ color-scheme: light; }}
    body {{ font-family: -apple-system, BlinkMacSystemFont, "SF Pro Text", "Segoe UI", Roboto, "Helvetica Neue", "PingFang SC", "Microsoft YaHei", sans-serif; }}
    .toc-link.active {{ color: #0f766e; font-weight: 600; background: #f1f5f9; }}
    #content {{ line-height: 1.7; color: #334155; }}
    #content h1 {{ font-size: 1.875rem; font-weight: 700; margin: 0 0 1.25rem; color: #0f172a; }}
    #content h2 {{ font-size: 1.5rem; font-weight: 700; margin: 2.5rem 0 1rem; padding-top: 0.5rem; border-top: 1px solid #e2e8f0; color: #0f172a; scroll-margin-top: 88px; }}
    #content h3 {{ font-size: 1.2rem; font-weight: 650; margin: 1.75rem 0 0.75rem; color: #1e293b; scroll-margin-top: 88px; }}
    #content h4 {{ font-size: 1.05rem; font-weight: 600; margin: 1.25rem 0 0.5rem; color: #334155; scroll-margin-top: 88px; }}
    #content p, #content li {{ color: #334155; font-size: 0.95rem; }}
    #content ul, #content ol {{ padding-left: 1.25rem; margin: 0.5rem 0 1rem; }}
    #content table {{ width: 100%; border-collapse: collapse; margin: 0.75rem 0 1.25rem; font-size: 0.9rem; }}
    #content th, #content td {{ border: 1px solid #e2e8f0; padding: 0.55rem 0.7rem; text-align: left; vertical-align: top; }}
    #content th {{ background: #f8fafc; color: #0f172a; font-weight: 600; }}
    #content blockquote {{ border-left: 3px solid #94a3b8; padding: 0.25rem 0 0.25rem 0.9rem; color: #64748b; margin: 0.75rem 0; }}
    #content code {{ background: #f1f5f9; color: #0f172a; padding: 0.1rem 0.35rem; border-radius: 0.25rem; font-size: 0.85em; }}
    #content pre {{ background: #f8fafc; color: #0f172a; border: 1px solid #e2e8f0; padding: 1rem; border-radius: 0.75rem; overflow-x: auto; margin: 0.75rem 0 1.25rem; }}
    #content pre code {{ background: transparent; color: #0f172a; padding: 0; }}
    #content hr {{ border: none; border-top: 1px solid #e2e8f0; margin: 1.5rem 0; }}
    #content a {{ color: #0f766e; text-decoration: underline; }}

    /* Mermaid：强制浅底深字，避免看不清 */
    .mermaid {{
      background: #ffffff !important;
      color: #0f172a !important;
      border: 1px solid #e2e8f0;
      border-radius: 0.75rem;
      padding: 1rem;
      margin: 0.75rem 0 1.25rem;
      overflow-x: auto;
    }}
    .mermaid svg {{ background: #ffffff !important; max-width: 100%; height: auto; }}
    .mermaid .nodeLabel,
    .mermaid .edgeLabel,
    .mermaid .label,
    .mermaid .cluster-label,
    .mermaid text,
    .mermaid .titleText,
    .mermaid foreignObject,
    .mermaid foreignObject div,
    .mermaid foreignObject span {{
      color: #0f172a !important;
      fill: #0f172a !important;
    }}
    .mermaid .edgeLabel rect {{ fill: #ffffff !important; }}
  </style>
</head>
<body class="bg-slate-100 text-slate-800">
  <header class="fixed top-0 inset-x-0 z-30 border-b border-slate-200 bg-white/90 backdrop-blur">
    <div class="mx-auto flex max-w-[1400px] items-center justify-between px-4 py-3">
      <div>
        <div class="text-sm font-semibold text-slate-900">智能设备管理（EMS）PRD</div>
        <div class="text-xs text-slate-500">版本 v1.2.0 · 2026-11-18 · 维修闭环已确认</div>
      </div>
      <div class="flex items-center gap-3 text-xs">
        <a href="../../../prototype/versions/v1.2.0/pages/flow_index.html" class="text-teal-700 hover:underline">维修流程图</a>
        <a href="prd.md" class="text-teal-700 hover:underline">Markdown 源文件</a>
      </div>
    </div>
  </header>

  <div class="mx-auto flex max-w-[1400px] gap-6 px-4 pb-16 pt-20">
    <aside class="hidden w-56 shrink-0 lg:block">
      <nav id="toc" class="sticky top-24 max-h-[calc(100vh-7rem)] overflow-y-auto rounded-2xl border border-slate-200 bg-white p-3 text-sm shadow-[0_4px_12px_rgba(0,0,0,0.05)]"></nav>
    </aside>
    <main class="min-w-0 flex-1">
      <article id="content" class="mx-auto max-w-[960px] rounded-2xl border border-slate-200 bg-white px-6 py-8 shadow-[0_4px_12px_rgba(0,0,0,0.05)] md:px-10">
        <p class="text-slate-500 text-sm">正在渲染 PRD…</p>
      </article>
    </main>
  </div>

  <script type="text/plain" id="prd-source">
{safe}
  </script>

  <script>
    mermaid.initialize({{
      startOnLoad: false,
      theme: "base",
      securityLevel: "loose",
      themeVariables: {{
        background: "#ffffff",
        primaryColor: "#f8fafc",
        primaryTextColor: "#0f172a",
        primaryBorderColor: "#64748b",
        secondaryColor: "#f1f5f9",
        secondaryTextColor: "#0f172a",
        tertiaryColor: "#ffffff",
        tertiaryTextColor: "#0f172a",
        lineColor: "#475569",
        textColor: "#0f172a",
        mainBkg: "#f8fafc",
        nodeBorder: "#64748b",
        clusterBkg: "#f8fafc",
        clusterBorder: "#cbd5e1",
        titleColor: "#0f172a",
        edgeLabelBackground: "#ffffff",
        fontFamily: "-apple-system,BlinkMacSystemFont,PingFang SC,Microsoft YaHei,sans-serif"
      }},
      flowchart: {{ curve: "basis", htmlLabels: true, padding: 12 }}
    }});

    function esc(s) {{
      return String(s)
        .replace(/&/g, "&amp;")
        .replace(/</g, "&lt;")
        .replace(/>/g, "&gt;");
    }}

    async function renderPrd(md) {{
      if (typeof marked === "undefined") {{
        throw new Error("marked 库未加载，请检查网络或 CDN");
      }}

      // 先抽出 mermaid，避免被当成深色代码块渲染
      const mermaidCodes = [];
      const mdForMarked = md.replace(/```mermaid\\s*\\n([\\s\\S]*?)```/g, function (_, code) {{
        const idx = mermaidCodes.length;
        mermaidCodes.push(String(code).trim());
        return "\\n\\n<!--MERMAID_PLACEHOLDER_" + idx + "-->\\n\\n";
      }});

      const htmlOut = typeof marked.parse === "function"
        ? marked.parse(mdForMarked, {{ gfm: true }})
        : marked(mdForMarked);

      // 占位符替换为 mermaid 容器
      let finalHtml = htmlOut;
      mermaidCodes.forEach(function (code, idx) {{
        const token = "<!--MERMAID_PLACEHOLDER_" + idx + "-->";
        const block =
          '<div class="mermaid" data-mermaid-idx="' + idx + '">' +
          esc(code) +
          "</div>";
        finalHtml = finalHtml.split(token).join(block);
        // marked 可能把注释转义/包进 p
        finalHtml = finalHtml.replace(
          new RegExp("<p>\\\\s*<!--MERMAID_PLACEHOLDER_" + idx + "-->(?:\\\\s*</p>)?", "g"),
          block
        );
      }});

      document.getElementById("content").innerHTML = finalHtml;

      const toc = document.getElementById("toc");
      const heads = document.querySelectorAll("#content h2, #content h3");
      let tocHtml = '<div class="mb-2 px-2 text-xs font-semibold uppercase tracking-wide text-slate-400">目录</div>';
      heads.forEach((h) => {{
        if (!h.id) {{
          h.id = h.textContent.trim().replace(/\\s+/g, "-");
        }}
        const indent = h.tagName === "H3" ? "pl-4" : "pl-2";
        tocHtml += '<a href="#' + h.id + '" class="toc-link block rounded-lg px-2 py-1.5 text-slate-600 hover:bg-slate-50 ' + indent + '">' + h.textContent + "</a>";
      }});
      toc.innerHTML = tocHtml || '<div class="px-2 text-slate-400 text-xs">暂无目录</div>';

      // 用 textContent 回填源码，确保 mermaid 读到未二次转义内容
      document.querySelectorAll(".mermaid[data-mermaid-idx]").forEach(function (el) {{
        const idx = Number(el.getAttribute("data-mermaid-idx"));
        if (!Number.isNaN(idx) && mermaidCodes[idx] != null) {{
          el.textContent = mermaidCodes[idx];
        }}
      }});

      try {{
        if (window.mermaid && mermaid.run) {{
          await mermaid.run({{ nodes: document.querySelectorAll("#content .mermaid") }});
        }}
      }} catch (err) {{
        console.warn("mermaid render skipped", err);
      }}
    }}

    async function loadPrd() {{
      const embedded = document.getElementById("prd-source");
      let md = embedded ? embedded.textContent : "";
      md = (md || "").replace(/^\\n/, "").trim();
      if (md.length > 20) {{
        await renderPrd(md);
        return;
      }}
      const res = await fetch("prd.md", {{ cache: "no-store" }});
      if (!res.ok) throw new Error("无法读取 prd.md：HTTP " + res.status);
      await renderPrd(await res.text());
    }}

    loadPrd().catch((e) => {{
      document.getElementById("content").innerHTML =
        "<p class='text-red-600 font-medium'>PRD 加载失败</p>" +
        "<p class='text-sm text-slate-600 mt-2'>可直接打开同目录 <a class='text-teal-700 underline' href='prd.md'>prd.md</a>。</p>" +
        "<pre class='text-xs mt-4 bg-slate-50 p-3 rounded-lg overflow-auto'>" + esc(e && e.message ? e.message : e) + "</pre>";
    }});
  </script>
</body>
</html>
"""

out = base / "prd.html"
out.write_text(html, encoding="utf-8")
print(f"wrote {out} ({out.stat().st_size} bytes), md={len(prd)} chars")
