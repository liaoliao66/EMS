# -*- coding: utf-8 -*-
"""EMS 核心业务宣贯定稿（对外发放版）：正式表述 + 三条业务流程图；仅输出至项目目录。"""
from __future__ import annotations

import time
from pathlib import Path

import win32com.client as win32

FLOW = Path(r"I:\产品\EMS\docs\training\flows\images")
OUT_DIR = Path(r"I:\产品\EMS\docs\training")
STEM = "智能设备管理EMS_核心业务宣贯定稿_v1.0.0"

IMGS = {
    "inspect": FLOW / "flow_inspect.jpg",
    "maint": FLOW / "flow_maint.jpg",
    "repair": FLOW / "flow_repair.jpg",
}

WD_FORMAT_DOC = 0
WD_FORMAT_DOCX = 16


class DocBuilder:
    def __init__(self, word):
        self.word = word
        self.doc = word.Documents.Add()
        self.sel = word.Selection

    def _font(self, name="宋体", size=12, bold=False):
        self.sel.Font.NameFarEast = name
        self.sel.Font.Name = name
        self.sel.Font.Size = size
        self.sel.Font.Bold = bold

    def para(self, text, name="宋体", size=12, bold=False, center=False, after=6):
        self.sel.ParagraphFormat.Alignment = 1 if center else 0
        self.sel.ParagraphFormat.SpaceAfter = after
        self.sel.ParagraphFormat.LineSpacing = 18
        self._font(name, size, bold)
        self.sel.TypeText(text)
        self.sel.TypeParagraph()

    def h1(self, text):
        self.para(text, name="黑体", size=16, bold=True, after=10)

    def h2(self, text):
        self.para(text, name="黑体", size=14, bold=True, after=8)

    def bullets(self, items, size=11):
        for it in items:
            self.sel.ParagraphFormat.Alignment = 0
            self.sel.ParagraphFormat.SpaceAfter = 3
            self._font("宋体", size, False)
            self.sel.TypeText("· " + it)
            self.sel.TypeParagraph()

    def page_break(self):
        self.sel.InsertBreak(7)

    def picture(self, path: Path, width_pt=430):
        if not path.exists():
            raise FileNotFoundError(path)
        self.sel.ParagraphFormat.Alignment = 1
        shape = self.sel.InlineShapes.AddPicture(
            FileName=str(path.resolve()),
            LinkToFile=False,
            SaveWithDocument=True,
        )
        shape.Width = width_pt
        self.sel.TypeParagraph()


def build_content(b: DocBuilder):
    # 封面
    b.para("智能设备管理（EMS）", name="宋体", size=12, center=True, after=8)
    b.para("核心业务宣贯材料", name="黑体", size=22, bold=True, center=True, after=10)
    b.para("版本：v1.0.0", size=12, center=True, after=6)
    b.para("适用对象：设备部部长、维保人员、巡检文员", size=11, center=True, after=6)
    b.para("文档性质：核心业务流程说明（不含基础配置及平台公共能力）", size=11, center=True, after=18)
    b.para("编制说明", name="黑体", size=12, bold=True, center=True, after=6)
    b.para(
        "本文档用于智能设备管理（EMS）核心业务宣贯与日常查阅，"
        "阐述产品定位、角色职责及点巡检、保养、维修等核心业务闭环。"
        "消息中心、流程审批、角色与权限由公司统一内部平台提供，本文档不展开。"
        "详细操作步骤见《智能设备管理 EMS 用户操作手册 v1.0.0》。",
        size=10,
        center=True,
        after=8,
    )

    # 一
    b.page_break()
    b.h1("一、文档范围与目标")
    b.h2("1.1 范围")
    b.bullets(
        [
            "纳入范围：运营设备在场管理要点；点巡检、保养、维修三条核心业务闭环；相关角色职责与关键业务规则。",
            "不纳入范围：设备清单、保养标准、点巡检标准、参数配置等基础配置；消息中心、审批节点、角色权限配置。",
            "基础配置维护说明见《用户操作手册》第 3.1 节。",
        ]
    )
    b.h2("1.2 目标")
    b.bullets(
        [
            "明确核心业务衔接关系：运营设备在场 → 点巡检 → 保养 / 维修。",
            "明确设备部部长、维保人员、巡检文员的职责与系统入口。",
            "明确关键业务规则与约束，降低现场操作偏差。",
        ]
    )

    # 二
    b.page_break()
    b.h1("二、核心业务概述")
    b.h2("2.1 产品定位")
    b.para(
        "智能设备管理（EMS）面向生产现场大型设备，以运营设备（在场实例）为主数据载体，"
        "串联点巡检、保养、维修及运行记录，并支持通过企业微信扫码录入点巡检结果，形成可追溯的设备运维闭环。"
        "业务单据的消息触达与审批流转由统一内部平台承接，EMS 聚焦业务数据与现场作业闭环。",
        size=11,
    )
    b.h2("2.2 业务结构")
    b.para(
        "核心结构为：运营设备进场建档 → 划分点巡检区域并生成区域二维码 → 开展日常点巡检；"
        "按周期或专项组织保养；故障发生后执行报修、计划、派工与完工。"
        "投保、理赔、租赁、报废、处置及加油记录等为并行业务，本文档仅作概要说明。",
        size=11,
    )
    b.bullets(
        [
            "运营设备：在场设备实例管理；支持三步新增；设备二维码生成后永久不变；来源为租赁的设备可办理退租。",
            "点巡检：区域二维码 + PC / 企业微信录入；异常须上传现场照片并填写维修建议；可联动故障通知。",
            "保养：保养通知（只读）→ 周期 / 专项计划 → 业务生效 → 派工 → 完工；周期保养完工后回写下次保养日期。",
            "维修：故障通知或故障报修 → 维修计划（同一故障可多计划）→ 维修派工（一计划一次）→ 维修完工（一故障一次）。",
            "并行业务：投保 / 理赔、租赁、报废 / 处置、加油记录。",
        ]
    )
    b.h2("2.3 系统入口")
    b.bullets(
        [
            "PC 端：运营设备、点巡检、保养、维修、运行管理及租赁、报废、处置等业务功能。",
            "企业微信 H5：工作台入口进入扫码点巡检，为巡检文员主要作业入口。",
            "涉及审批的业务单据（如租赁、报废、处置、保养计划等）保存或提交后，由统一内部平台承接审批。",
        ]
    )
    b.h2("2.4 角色与职责")
    b.bullets(
        [
            "设备部部长（PC）：掌握在场设备台账与业务闭环执行情况；关注租赁、报废、处置等单据进度。",
            "维保人员（PC）：处理保养通知、编制保养计划并完成派工与验收；处理故障通知或故障报修，推进维修计划、派工与完工。",
            "巡检文员（企业微信为主）：扫描点巡检区域二维码录入巡检结果；正常结果可快速提交；异常结果须上传现场照片并填写维修建议。",
        ]
    )
    b.h2("2.5 核心业务线说明")
    b.para(
        "以下第三至五章分别说明点巡检、保养、维修业务的目的、功能构成、业务流程图、作业步骤及关键规则。"
        "第六章对并行业务作概要说明，第七章汇总关键约束与角色职责要点。",
        size=11,
    )

    # 三 点巡检
    b.page_break()
    b.h1("三、点巡检业务")
    b.h2("3.1 业务目的")
    b.para(
        "将现场点巡检结果结构化记录，支撑过程追溯；异常结果可联动后续维修。"
        "主要责任角色为巡检文员（企业微信扫码）；维保人员及设备部部长可在 PC 端查询记录。",
        size=11,
    )
    b.h2("3.2 功能构成")
    b.bullets(
        [
            "点巡检区域：为运营设备划分巡检区域并生成区域二维码，用于现场张贴与扫码识别。",
            "点巡检记录（PC）：按区域及检查项录入正常 / 异常结果，支持查看详情与现场照片。",
            "企业微信扫码点巡检：通过工作台入口扫描区域二维码完成现场录入。",
        ]
    )
    b.h2("3.3 业务流程图")
    b.picture(IMGS["inspect"])
    b.para("图 3-1 点巡检业务流程图", size=10, center=True, after=10)
    b.h2("3.4 作业步骤")
    b.bullets(
        [
            "选择状态为正常的运营设备，新增点巡检区域（区域编号唯一），系统生成区域二维码（生成后永久不变）。",
            "下载单个二维码或打包下载，并在现场张贴。",
            "录入入口：通过企业微信扫码识别区域，或在 PC 端选择已启用区域。",
            "依据已启用的点巡检标准逐项填写检查结果。",
            "全部检查项正常时，巡检说明与现场照片非必填，保存或提交后形成正常闭环。",
            "任一检查项异常时，整单判定为异常，须上传现场照片并填写维修建议。",
            "异常且维修建议为「立即维修」时，系统生成故障通知（只读），转入故障报修；否则完成异常记录留痕。",
            "记录如需审批，由统一内部平台承接。",
        ]
    )
    b.h2("3.5 正常、边界与异常情形")
    b.bullets(
        [
            "正常：区域已启用并完成张贴；检查项全部正常；提交后形成闭环。",
            "边界：同一区域可多次巡检；PC 端与企业微信均可录入；已存在巡检记录的区域不可删除。",
            "异常：任一项非正常即整单异常；未上传现场照片或未填写维修建议时不可提交；区域二维码不可变更。",
        ]
    )
    b.h2("3.6 关键规则")
    b.bullets(
        [
            "区域二维码生成后永久不变。",
            "任一检查项异常，整条记录判定为异常。",
            "异常记录须同时具备现场照片与维修建议。",
            "维修建议为「立即维修」时生成故障通知；故障通知不能替代故障报修单。",
        ]
    )

    # 四 保养
    b.page_break()
    b.h1("四、保养业务")
    b.h2("4.1 业务目的")
    b.para(
        "实现保养到期可预期、计划可执行、完工可回写下次保养日期。"
        "主要责任角色为维保人员；设备部部长关注计划执行与闭环情况。",
        size=11,
    )
    b.h2("4.2 功能构成")
    b.bullets(
        [
            "保养通知：只读展示系统生成的到期提醒业务记录，不支持手工新增。",
            "保养计划：编制周期保养或专项保养计划；计划时间精确到分；保存或提交后由平台审批承接。",
            "保养完工：对已生效且未完工的计划进行派工登记与完工验收；同一计划下派工作业时间不可交叉。",
        ]
    )
    b.h2("4.3 业务流程图")
    b.picture(IMGS["maint"])
    b.para("图 4-1 保养业务流程图", size=10, center=True, after=10)
    b.h2("4.4 作业步骤")
    b.bullets(
        [
            "系统依据设备保养周期及相关规则生成保养通知，维保人员在列表中只读查看。",
            "新建保养计划：选择状态正常的运营设备，选择周期保养或专项保养，核对保养项目，填写计划时间及人员。",
            "计划保存或提交后由平台审批；计划未生效前不得进入完工环节。",
            "派工：作业时间须晚于计划生效时间；同一计划下各派工时段不得交叉，否则系统拦截。",
            "周期保养完工后，按「验收日 + 周期」回写下次保养日期，并可能生成后续保养通知。",
            "专项保养完工后，不回写下次保养日期。",
        ]
    )
    b.h2("4.5 周期保养与专项保养")
    b.bullets(
        [
            "周期保养：例行保养；完工后回写下次保养日期，并可能继续生成保养通知。",
            "专项保养：专项或临时任务；完工后不回写下次保养日期。",
        ]
    )
    b.h2("4.6 正常、边界与异常情形")
    b.bullets(
        [
            "正常：通知查看 → 编制计划 → 业务生效 → 派工 → 完工验收。",
            "边界：同一设备可存在多条保养计划；上次保养日期回显最近验收日（无则留空）。",
            "异常：计划未生效不得完工；派工时间交叉或早于计划生效时间时系统拦截。",
        ]
    )
    b.h2("4.7 关键规则")
    b.bullets(
        [
            "保养通知为业务汇总只读页，不支持手工新增。",
            "计划审批由统一内部平台承接；在 EMS 中关注计划是否生效。",
            "派工作业时间须通过系统校验。",
            "仅周期保养完工回写下次保养日期。",
        ]
    )

    # 五 维修
    b.page_break()
    b.h1("五、维修业务")
    b.h2("5.1 业务目的")
    b.para(
        "实现故障从发现到验收的全过程可追溯。"
        "主要责任角色为维保人员；点巡检异常可触发故障通知入口；设备部部长关注故障是否闭环。",
        size=11,
    )
    b.h2("5.2 功能构成")
    b.bullets(
        [
            "故障通知：只读汇总由点巡检异常且维修建议为「立即维修」生成的提醒记录，用于引导办理故障报修。",
            "故障报修：登记正式报修单；故障发生时间精确到分，且须早于当前时间。",
            "维修计划：针对未完工故障编制计划；同一故障可创建多条计划；无派工记录的计划可作废，已派工不可作废。",
            "维修派工：对已生效且未派工的计划进行派工，一计划仅允许一次派工。",
            "维修完工：对未完工故障进行一次完工验收，回显该故障下全部计划与派工信息。",
        ]
    )
    b.h2("5.3 业务流程图")
    b.picture(IMGS["repair"])
    b.para("图 5-1 维修业务流程图", size=10, center=True, after=10)
    b.h2("5.4 作业步骤")
    b.bullets(
        [
            "入口一：点巡检异常且维修建议为「立即维修」→ 查看故障通知 → 办理故障报修。",
            "入口二：直接办理故障报修。",
            "报修后进入待计划状态 → 新增维修计划（计划维修时间须晚于报修时间）→ 可视需要继续新增计划。",
            "计划保存或提交后由平台审批生效 → 办理维修派工（一计划一次）。",
            "无派工记录的计划可作废；已存在派工记录的计划不可作废。",
            "维修完工：回显全部计划与派工 → 填写验收结论并确认 → 故障状态变为已完工，设备运行状态按规则恢复。",
        ]
    )
    b.h2("5.5 故障状态")
    b.para(
        "故障报修状态一般按「待计划 → 待维修 → 待派工 → 待验收 → 已完工」推进。"
        "设备运行状态在报修且尚无计划时为故障中，存在未完工维修计划时为维修中，完工生效后按规则恢复。",
        size=11,
    )
    b.h2("5.6 关键规则")
    b.bullets(
        [
            "同一故障可创建多条维修计划。",
            "同一维修计划仅允许一次派工。",
            "同一故障仅允许一次完工验收。",
            "已派工的维修计划不可作废。",
            "故障通知不能替代故障报修单。",
            "删除报修单前，须确认不存在关联维修计划。",
        ]
    )
    b.h2("5.7 正常、边界与异常情形")
    b.bullets(
        [
            "正常：故障通知或报修 → 计划生效 → 派工 → 完工验收。",
            "边界：同一故障可拆分多条计划；派工记录可按业务状态查看或维护。",
            "异常：已派工计划不可作废；不可重复派工或重复完工；存在关联计划时不可删除报修单。",
        ]
    )

    # 六
    b.page_break()
    b.h1("六、并行业务概要")
    b.para("下列业务与核心闭环并行开展，本文档仅作概要说明，详细操作见用户操作手册。", size=11)
    b.bullets(
        [
            "投保 / 理赔：对状态正常的运营设备登记投保信息；理赔登记关联投保单号。",
            "设备租赁：登记租赁单据与协议；保存或提交后由平台审批承接。",
            "设备报废 / 处置：对符合条件的自有设备发起退出类申请；提交后由平台审批承接。",
            "加油记录：登记设备加油情况。",
        ]
    )

    # 七
    b.h1("七、关键约束与职责要点")
    b.h2("7.1 关键约束")
    b.bullets(
        [
            "运营设备二维码、点巡检区域二维码生成后永久不变。",
            "点巡检任一检查项异常即整单异常，须上传现场照片并填写维修建议。",
            "点巡检异常且维修建议为「立即维修」时，先形成故障通知，再办理故障报修。",
            "保养通知为只读业务汇总，不支持手工新增。",
            "保养派工作业时间须晚于计划生效时间，且同一计划下时段不得交叉。",
            "仅周期保养完工回写下次保养日期。",
            "维修遵循「一故障多计划、一计划一派工、一故障一完工」；已派工计划不可作废。",
            "退租仅适用于来源为租赁的运营设备。",
            "需审批的业务单据保存或提交后，由统一内部平台承接审批。",
        ]
    )
    b.h2("7.2 职责要点")
    b.bullets(
        [
            "设备部部长：确认在场设备台账完整；抽查点巡检、保养、维修闭环执行情况；关注租赁、报废、处置单据进度。",
            "维保人员：负责保养计划、派工与完工；负责故障报修及维修计划、派工与完工。",
            "巡检文员：通过企业微信完成扫码点巡检；异常结果须按规定上传照片并填写维修建议。",
        ]
    )

    # 八
    b.h1("八、相关文档")
    b.bullets(
        [
            "《智能设备管理 EMS 用户操作手册 v1.0.0》（业务操作说明自第 3.2 节起）。",
            "《智能设备管理 EMS 产品需求文档 v1.0.0》。",
        ]
    )
    b.para("— 文档结束 —", size=11, center=True, after=0)


def save_all(doc, stem: str):
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    paths = []
    for fmt, ext in [(WD_FORMAT_DOC, ".doc"), (WD_FORMAT_DOCX, ".docx")]:
        out = OUT_DIR / f"{stem}{ext}"
        if out.exists():
            try:
                out.unlink()
            except OSError:
                out = OUT_DIR / f"{stem}_{int(time.time())}{ext}"
        doc.SaveAs2(str(out.resolve()), FileFormat=fmt)
        paths.append(out)
    return paths


def main():
    for p in IMGS.values():
        if not p.exists():
            raise FileNotFoundError(p)

    word = win32.DispatchEx("Word.Application")
    word.Visible = False
    try:
        try:
            word.DisplayAlerts = 0
        except Exception:
            pass
        b = DocBuilder(word)
        b.doc.PageSetup.TopMargin = 56.7
        b.doc.PageSetup.BottomMargin = 56.7
        b.doc.PageSetup.LeftMargin = 62.0
        b.doc.PageSetup.RightMargin = 62.0
        build_content(b)
        n = b.doc.InlineShapes.Count
        paths = save_all(b.doc, STEM)
        b.doc.Close(False)
        print("SHAPES", n)
        for p in paths:
            print("OUT", p.stat().st_size, p)
    finally:
        try:
            word.Quit()
        except Exception:
            pass
        time.sleep(0.3)


if __name__ == "__main__":
    main()
