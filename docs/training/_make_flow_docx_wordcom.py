# -*- coding: utf-8 -*-
"""生成「一定能看到图」的流程图 Word：本机 Word COM 插入 JPG + 新文件名。"""
from __future__ import annotations

import time
from pathlib import Path

import win32com.client as win32
from win32com.client import constants

FLOW = Path(r"I:\产品\EMS\docs\training\flows\images")
OUT_DIR = Path(r"I:\产品\EMS\docs\training")
DESKTOP = Path(r"C:\Users\杜建\Desktop")
NAME = "EMS宣贯_三条业务流程图_请打开这个.docx"

IMGS = [
    ("一、点巡检业务流程图", FLOW / "flow_inspect.jpg"),
    ("二、保养业务流程图", FLOW / "flow_maint.jpg"),
    ("三、维修业务流程图", FLOW / "flow_repair.jpg"),
]


def main():
    for _, p in IMGS:
        if not p.exists():
            raise FileNotFoundError(p)

    word = win32.DispatchEx("Word.Application")
    word.Visible = False
    word.DisplayAlerts = 0
    try:
        doc = word.Documents.Add()
        sel = word.Selection
        sel.Font.NameFarEast = "黑体"
        sel.Font.Name = "黑体"
        sel.Font.Size = 18
        sel.Font.Bold = True
        sel.TypeText("EMS 三条核心业务流程图")
        sel.TypeParagraph()
        sel.Font.NameFarEast = "宋体"
        sel.Font.Name = "宋体"
        sel.Font.Size = 11
        sel.Font.Bold = False
        sel.TypeText("请确认本页下方能看到三张图片。若仍空白，请告知使用的是 Word 还是 WPS。")
        sel.TypeParagraph()
        sel.TypeParagraph()

        for i, (title, img) in enumerate(IMGS):
            if i:
                # 7 = wdPageBreak；部分环境 constants 未生成枚举
                sel.InsertBreak(7)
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
            shape.Width = 440  # points ≈ 15.5cm
            sel.TypeParagraph()
            sel.Font.NameFarEast = "宋体"
            sel.Font.Name = "宋体"
            sel.Font.Size = 9
            sel.Font.Bold = False
            sel.TypeText(f"插图来源：{img.name}（已嵌入文档，非链接）")
            sel.TypeParagraph()

        out = OUT_DIR / NAME
        # 若被占用则换时间戳名
        if out.exists():
            try:
                out.unlink()
            except OSError:
                out = OUT_DIR / f"EMS宣贯_三条业务流程图_{int(time.time())}.docx"

        doc.SaveAs2(str(out.resolve()), FileFormat=16)
        n_shapes = doc.InlineShapes.Count
        doc.Close(False)
        print("SAVED", out, "size", out.stat().st_size, "shapes_when_saved", n_shapes)

        if DESKTOP.is_dir():
            desk = DESKTOP / out.name
            desk.write_bytes(out.read_bytes())
            print("DESKTOP", desk, desk.stat().st_size)
    finally:
        word.Quit()


if __name__ == "__main__":
    main()
