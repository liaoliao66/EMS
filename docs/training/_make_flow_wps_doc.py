# -*- coding: utf-8 -*-
"""为 WPS 生成兼容性更好的流程图文档（.doc + .docx，JPG 嵌入）。"""
from __future__ import annotations

import time
from pathlib import Path

import win32com.client as win32

FLOW = Path(r"I:\产品\EMS\docs\training\flows\images")
OUT_DIR = Path(r"I:\产品\EMS\docs\training")
DESKTOP = Path(r"C:\Users\杜建\Desktop")

IMGS = [
    ("一、点巡检业务流程图", FLOW / "flow_inspect.jpg"),
    ("二、保养业务流程图", FLOW / "flow_maint.jpg"),
    ("三、维修业务流程图", FLOW / "flow_repair.jpg"),
]

# 0=wdFormatDocument (.doc) 对 WPS 更稳；16=docx
WD_FORMAT_DOC = 0
WD_FORMAT_DOCX = 16


def build(word, out_stem: str):
    for _, p in IMGS:
        if not p.exists():
            raise FileNotFoundError(p)

    doc = word.Documents.Add()
    sel = word.Selection
    sel.Font.NameFarEast = "黑体"
    sel.Font.Name = "黑体"
    sel.Font.Size = 18
    sel.Font.Bold = True
    sel.TypeText("EMS 三条核心业务流程图（WPS 兼容版）")
    sel.TypeParagraph()
    sel.Font.NameFarEast = "宋体"
    sel.Font.Name = "宋体"
    sel.Font.Size = 11
    sel.Font.Bold = False
    sel.TypeText("本文件使用本机 Word 插入 JPG 后另存。优先用同名 .doc 用 WPS 打开。")
    sel.TypeParagraph()
    sel.TypeParagraph()

    for i, (title, img) in enumerate(IMGS):
        if i:
            sel.InsertBreak(7)  # page break
        sel.Font.NameFarEast = "黑体"
        sel.Font.Name = "黑体"
        sel.Font.Size = 14
        sel.Font.Bold = True
        sel.TypeText(title)
        sel.TypeParagraph()
        shape = sel.InlineShapes.AddPicture(
            FileName=str(img.resolve()),
            LinkToFile=False,
            SaveWithDocument=True,
        )
        shape.Width = 440
        sel.TypeParagraph()
        sel.Font.NameFarEast = "宋体"
        sel.Font.Name = "宋体"
        sel.Font.Size = 9
        sel.Font.Bold = False
        sel.TypeText(f"插图：{img.name}")
        sel.TypeParagraph()

    results = []
    for fmt, ext in [(WD_FORMAT_DOC, ".doc"), (WD_FORMAT_DOCX, ".docx")]:
        out = OUT_DIR / f"{out_stem}{ext}"
        if out.exists():
            try:
                out.unlink()
            except OSError:
                out = OUT_DIR / f"{out_stem}_{int(time.time())}{ext}"
        doc.SaveAs2(str(out.resolve()), FileFormat=fmt)
        results.append(out)
        if DESKTOP.is_dir():
            desk = DESKTOP / out.name
            desk.write_bytes(out.read_bytes())
            results.append(desk)
    n = doc.InlineShapes.Count
    doc.Close(False)
    return results, n


def main():
    word = win32.DispatchEx("Word.Application")
    word.Visible = False
    try:
        word.DisplayAlerts = 0
    except Exception:
        pass
    try:
        paths, n = build(word, "EMS宣贯_三条业务流程图_WPS请用这个")
        print("SHAPES", n)
        for p in paths:
            print("OUT", p.exists(), p.stat().st_size if p.exists() else 0, p)
    finally:
        try:
            word.Quit()
        except Exception:
            pass
        time.sleep(0.3)


if __name__ == "__main__":
    main()
