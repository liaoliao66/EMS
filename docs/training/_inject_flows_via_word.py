# -*- coding: utf-8 -*-
"""用本机 Word COM 插入流程图，避免 python-docx 在部分客户端不显示图片。"""
from __future__ import annotations

import time
from pathlib import Path

import win32com.client as win32
from win32com.client import constants

FLOW = Path(r"I:\产品\EMS\docs\training\flows\images")
OUT_DIR = Path(r"I:\产品\EMS\docs\training")
DESKTOP = Path(r"C:\Users\杜建\Desktop")

# 优先 JPG（兼容性更好）
IMGS = [
    ("一、点巡检业务流程图", FLOW / "flow_inspect.jpg"),
    ("二、保养业务流程图", FLOW / "flow_maint.jpg"),
    ("三、维修业务流程图", FLOW / "flow_repair.jpg"),
]

NAME = "EMS核心业务流程图_点巡检保养维修_v1.0.0.docx"


def set_visible_false(word):
    word.Visible = False
    word.DisplayAlerts = 0


def build_flow_only_doc(word) -> Path:
    doc = word.Documents.Add()
    sel = word.Selection
    sel.Font.Name = "黑体"
    sel.Font.Size = 16
    sel.Font.Bold = True
    sel.TypeText("EMS 三条核心业务流程图（宣贯专用）")
    sel.TypeParagraph()
    sel.Font.Name = "宋体"
    sel.Font.Size = 10
    sel.Font.Bold = False
    sel.TypeText("v1.0.0 · 点巡检 / 保养 / 维修 · 若本节能看到三张图，说明本机可正常显示插图")
    sel.TypeParagraph()
    sel.TypeParagraph()

    for i, (title, img) in enumerate(IMGS):
        if not img.exists():
            raise FileNotFoundError(img)
        if i:
            sel.InsertBreak(constants.wdPageBreak)
        sel.Font.Name = "黑体"
        sel.Font.Size = 14
        sel.Font.Bold = True
        sel.TypeText(title)
        sel.TypeParagraph()
        sel.Font.Name = "宋体"
        sel.Font.Size = 10
        sel.Font.Bold = False
        # InlineShape 插入图片（与 Word 手动插入一致）
        shape = sel.InlineShapes.AddPicture(
            FileName=str(img.resolve()),
            LinkToFile=False,
            SaveWithDocument=True,
        )
        # 宽度约 15.5cm = 15.5 * 28.35 twips? Word uses points: 1cm≈28.35pt
        shape.Width = 15.5 * 28.35
        sel.TypeParagraph()
        sel.TypeText(f"（插图文件：{img.name}）")
        sel.TypeParagraph()

    out = OUT_DIR / NAME
    # 16 = wdFormatDocumentDefault (.docx)
    if out.exists():
        try:
            out.unlink()
        except OSError:
            pass
    doc.SaveAs2(str(out.resolve()), FileFormat=16)
    doc.Close(False)
    return out


def inject_into_deck(word, deck_path: Path) -> Path:
    """在讲解稿 7.1/8.1/9.1 标题后强制再插一次 JPG（若原图不显示，用户至少能看到新插的）。"""
    if not deck_path.exists():
        raise FileNotFoundError(deck_path)
    doc = word.Documents.Open(str(deck_path.resolve()), ReadOnly=False)
    find = word.Selection.Find

    anchors = [
        ("7.1 业务流程图", IMGS[0][1], "【点巡检业务流程图 · 下方应显示图片】"),
        ("8.1 业务流程图", IMGS[1][1], "【保养业务流程图 · 下方应显示图片】"),
        ("9.1 业务流程图", IMGS[2][1], "【维修业务流程图 · 下方应显示图片】"),
    ]

    for title, img, tip in anchors:
        word.Selection.HomeKey(Unit=constants.wdStory)
        find = word.Selection.Find
        find.ClearFormatting()
        find.Text = title
        find.Forward = True
        find.Wrap = constants.wdFindContinue
        if not find.Execute():
            continue
        # 移到该段落后
        word.Selection.EndKey(Unit=constants.wdLine)
        word.Selection.MoveRight(constants.wdCharacter, 1)
        word.Selection.TypeParagraph()
        word.Selection.Font.Name = "宋体"
        word.Selection.Font.Size = 10
        word.Selection.Font.Bold = True
        word.Selection.TypeText(tip)
        word.Selection.TypeParagraph()
        shape = word.Selection.InlineShapes.AddPicture(
            FileName=str(img.resolve()),
            LinkToFile=False,
            SaveWithDocument=True,
        )
        shape.Width = 15.5 * 28.35
        word.Selection.TypeParagraph()

    out = OUT_DIR / "EMS核心业务流程宣贯_v1.0.0.docx"
    doc.SaveAs2(str(out.resolve()), FileFormat=16)
    doc.Close(False)
    return out


def copy_to_desktop(path: Path):
    if DESKTOP.is_dir():
        dest = DESKTOP / path.name
        dest.write_bytes(path.read_bytes())
        return dest
    return None


def main():
    word = win32.DispatchEx("Word.Application")
    set_visible_false(word)
    try:
        flow_doc = build_flow_only_doc(word)
        print("FLOW_DOC", flow_doc, flow_doc.stat().st_size)
        d1 = copy_to_desktop(flow_doc)
        print("FLOW_DESK", d1)

        # 基于当前讲解稿再注入（先复制一份干净的由 python-docx 生成的版本已存在）
        deck = OUT_DIR / "EMS核心业务流程宣贯_v1.0.0.docx"
        deck2 = inject_into_deck(word, deck)
        print("DECK_DOC", deck2, deck2.stat().st_size)
        d2 = copy_to_desktop(deck2)
        print("DECK_DESK", d2)
    finally:
        word.Quit()
        time.sleep(0.5)


if __name__ == "__main__":
    main()
