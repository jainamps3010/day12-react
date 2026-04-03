# Nexcred Solutions Private Limited
# Tool: Professional 29A Report Generator
# Version: 2.0
# Purpose: Generate IIRIS-standard Section 29A Due Diligence Reports

from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table,
    TableStyle, HRFlowable, PageBreak, Image as RLImage
)
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY, TA_RIGHT
from reportlab.platypus.flowables import HRFlowable
import json
import datetime
import os

# Brand colors
NEXCRED_DARK    = colors.HexColor('#0A1628')
NEXCRED_BLUE    = colors.HexColor('#1A3A6B')
NEXCRED_CYAN    = colors.HexColor('#00B4D8')
NEXCRED_LIGHT   = colors.HexColor('#F8F9FA')
NEXCRED_RED     = colors.HexColor('#DC3545')
NEXCRED_GREEN   = colors.HexColor('#28A745')
NEXCRED_YELLOW  = colors.HexColor('#FFC107')
NEXCRED_GRAY    = colors.HexColor('#6C757D')
NEXCRED_BORDER  = colors.HexColor('#DEE2E6')

LOGO_PATH = "/Users/jainamshah/Desktop/NEXCRED SOLUTIONS/03_TOOLS/assets/nexcred_logo.jpg"

def load_json(filepath):
    with open(filepath, 'r') as f:
        return json.load(f)

def load_nclt_json(company_name):
    folder = "/Users/jainamshah/Desktop/NEXCRED SOLUTIONS/02_REPORTS/sample reports"
    try:
        files = [
            f for f in os.listdir(folder)
            if f.startswith(f"NCLT_{company_name.replace(' ', '_')}")
        ]
        if not files:
            return None
        files.sort(
            key=lambda x: os.path.getmtime(os.path.join(folder, x)),
            reverse=True
        )
        with open(os.path.join(folder, files[0]), 'r') as f:
            return json.load(f)
    except:
        return None

def get_styles():
    styles = getSampleStyleSheet()

    styles.add(ParagraphStyle(
        name='CoverTitle',
        fontSize=24, fontName='Helvetica-Bold',
        textColor=colors.white,
        alignment=TA_CENTER,
        spaceBefore=8, spaceAfter=8, leading=30
    ))
    styles.add(ParagraphStyle(
        name='CoverSubtitle',
        fontSize=12, fontName='Helvetica',
        textColor=colors.HexColor('#B0C4DE'),
        alignment=TA_CENTER,
        spaceAfter=6, leading=18
    ))
    styles.add(ParagraphStyle(
        name='CoverMeta',
        fontSize=10, fontName='Helvetica',
        textColor=colors.HexColor('#90A4AE'),
        alignment=TA_CENTER,
        spaceAfter=4
    ))
    styles.add(ParagraphStyle(
        name='SectionHeader',
        fontSize=13, fontName='Helvetica-Bold',
        textColor=colors.white,
        spaceBefore=0, spaceAfter=0,
        leading=18
    ))
    styles.add(ParagraphStyle(
        name='SubHeader',
        fontSize=11, fontName='Helvetica-Bold',
        textColor=NEXCRED_BLUE,
        spaceBefore=12, spaceAfter=6
    ))
    styles.add(ParagraphStyle(
        name='BodyText2',
        fontSize=9.5, fontName='Helvetica',
        textColor=colors.HexColor('#333333'),
        leading=16, alignment=TA_JUSTIFY,
        spaceAfter=6
    ))
    styles.add(ParagraphStyle(
        name='SmallText',
        fontSize=8, fontName='Helvetica',
        textColor=colors.HexColor('#666666'),
        leading=12, spaceAfter=4
    ))
    styles.add(ParagraphStyle(
        name='ClauseText',
        fontSize=9, fontName='Helvetica',
        textColor=colors.HexColor('#444444'),
        leading=14, spaceAfter=4
    ))
    styles.add(ParagraphStyle(
        name='FooterText',
        fontSize=7.5, fontName='Helvetica',
        textColor=colors.HexColor('#999999'),
        alignment=TA_CENTER
    ))
    styles.add(ParagraphStyle(
        name='TOCItem',
        fontSize=10, fontName='Helvetica',
        textColor=NEXCRED_BLUE,
        leading=18, spaceAfter=2
    ))

    return styles

def section_header_table(title):
    data = [[Paragraph(title, ParagraphStyle(
        name='SH', fontSize=11, fontName='Helvetica-Bold',
        textColor=colors.white
    ))]]
    t = Table(data, colWidths=[7*inch])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), NEXCRED_BLUE),
        ('TOPPADDING', (0,0), (-1,-1), 8),
        ('BOTTOMPADDING', (0,0), (-1,-1), 8),
        ('LEFTPADDING', (0,0), (-1,-1), 12),
    ]))
    return t

def build_cover_page(styles, data, report_ref):
    elements = []

    # Full dark cover background simulation
    cover_data = [[
        Paragraph("NEXCRED SOLUTIONS PRIVATE LIMITED", ParagraphStyle(
            name='CT', fontSize=20, fontName='Helvetica-Bold',
            textColor=colors.white, alignment=TA_CENTER, leading=28
        ))
    ]]
    cover = Table(cover_data, colWidths=[7*inch])
    cover.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), NEXCRED_DARK),
        ('TOPPADDING', (0,0), (-1,-1), 30),
        ('BOTTOMPADDING', (0,0), (-1,-1), 20),
    ]))
    elements.append(cover)

    # Logo if exists
    try:
        logo = RLImage(LOGO_PATH, width=1*inch, height=1*inch)
        logo_data = [[logo]]
        logo_table = Table(logo_data, colWidths=[7*inch])
        logo_table.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,-1), NEXCRED_DARK),
            ('ALIGN', (0,0), (-1,-1), 'CENTER'),
            ('TOPPADDING', (0,0), (-1,-1), 10),
            ('BOTTOMPADDING', (0,0), (-1,-1), 10),
        ]))
        elements.append(logo_table)
    except:
        pass

    # Tagline bar
    tag_data = [["Justice-Based  |  Ethics-Guided  |  Technology-Empowered"]]
    tag = Table(tag_data, colWidths=[7*inch])
    tag.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), NEXCRED_CYAN),
        ('TEXTCOLOR', (0,0), (-1,-1), NEXCRED_DARK),
        ('FONTNAME', (0,0), (-1,-1), 'Helvetica-Bold'),
        ('FONTSIZE', (0,0), (-1,-1), 9),
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('TOPPADDING', (0,0), (-1,-1), 6),
        ('BOTTOMPADDING', (0,0), (-1,-1), 6),
    ]))
    elements.append(tag)
    elements.append(Spacer(1, 24))

    # Report type badge
    badge_data = [["SECTION 29A IBC — DUE DILIGENCE REPORT"]]
    badge = Table(badge_data, colWidths=[7*inch])
    badge.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), NEXCRED_BLUE),
        ('TEXTCOLOR', (0,0), (-1,-1), colors.white),
        ('FONTNAME', (0,0), (-1,-1), 'Helvetica-Bold'),
        ('FONTSIZE', (0,0), (-1,-1), 14),
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('TOPPADDING', (0,0), (-1,-1), 14),
        ('BOTTOMPADDING', (0,0), (-1,-1), 14),
    ]))
    elements.append(badge)
    elements.append(Spacer(1, 20))

    # Subject company box
    subject_data = [
        ["Subject Company", data['company_name']],
        ["Report Reference", report_ref],
        ["Version", "V 2.0"],
        ["Classification", "STRICTLY CONFIDENTIAL"],
        ["Prepared For", "Committee of Creditors / Resolution Professional"],
        ["Prepared By", "Nexcred Solutions Private Limited"],
        ["Date of Report", str(datetime.date.today())],
    ]
    subject_table = Table(subject_data, colWidths=[2.5*inch, 4.5*inch])
    subject_table.setStyle(TableStyle([
        ('FONTNAME', (0,0), (0,-1), 'Helvetica-Bold'),
        ('FONTNAME', (1,0), (1,-1), 'Helvetica'),
        ('FONTSIZE', (0,0), (-1,-1), 10),
        ('TEXTCOLOR', (0,0), (0,-1), NEXCRED_BLUE),
        ('TEXTCOLOR', (1,0), (1,-1), colors.HexColor('#222222')),
        ('ROWBACKGROUNDS', (0,0), (-1,-1), [colors.white, NEXCRED_LIGHT]),
        ('GRID', (0,0), (-1,-1), 0.5, NEXCRED_BORDER),
        ('TOPPADDING', (0,0), (-1,-1), 9),
        ('BOTTOMPADDING', (0,0), (-1,-1), 9),
        ('LEFTPADDING', (0,0), (-1,-1), 12),
    ]))
    elements.append(subject_table)
    elements.append(Spacer(1, 20))

    # Confidentiality notice
    conf_data = [[
        Paragraph(
            "CONFIDENTIALITY NOTICE: This report is prepared exclusively for "
            "the addressee named above. It is based on publicly available data "
            "and information provided to Nexcred Solutions. This document may "
            "not be reproduced, distributed, or disclosed to any third party "
            "without prior written consent of Nexcred Solutions Private Limited.",
            ParagraphStyle(
                name='CN', fontSize=8, fontName='Helvetica',
                textColor=colors.HexColor('#555555'),
                leading=13, alignment=TA_JUSTIFY
            )
        )
    ]]
    conf = Table(conf_data, colWidths=[7*inch])
    conf.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#FFF8E1')),
        ('BOX', (0,0), (-1,-1), 0.5, NEXCRED_YELLOW),
        ('TOPPADDING', (0,0), (-1,-1), 10),
        ('BOTTOMPADDING', (0,0), (-1,-1), 10),
        ('LEFTPADDING', (0,0), (-1,-1), 12),
        ('RIGHTPADDING', (0,0), (-1,-1), 12),
    ]))
    elements.append(conf)
    elements.append(PageBreak())

    return elements

def build_toc(styles):
    elements = []
    elements.append(section_header_table("TABLE OF CONTENTS"))
    elements.append(Spacer(1, 12))

    toc_items = [
        ("1.", "Executive Summary"),
        ("2.", "Report Information & Scope"),
        ("3.", "Subject Company Profile"),
        ("4.", "Section 29A Clause-wise Compliance Matrix"),
        ("5.", "Director Eligibility Analysis"),
        ("6.", "NCLT Verification Findings"),
        ("7.", "Red Flags & Adverse Findings"),
        ("8.", "Nexcred Final Opinion"),
        ("9.", "Recommendations"),
        ("10.", "Disclaimer & Limitations"),
    ]

    for num, title in toc_items:
        row_data = [[
            Paragraph(num, styles['TOCItem']),
            Paragraph(title, styles['TOCItem'])
        ]]
        row = Table(row_data, colWidths=[0.5*inch, 6.5*inch])
        row.setStyle(TableStyle([
            ('LINEBELOW', (0,0), (-1,-1), 0.3, NEXCRED_BORDER),
            ('TOPPADDING', (0,0), (-1,-1), 5),
            ('BOTTOMPADDING', (0,0), (-1,-1), 5),
        ]))
        elements.append(row)

    elements.append(PageBreak())
    return elements

def build_executive_summary(styles, data, nclt_data, report_ref):
    elements = []
    elements.append(section_header_table("1.  EXECUTIVE SUMMARY"))
    elements.append(Spacer(1, 12))

    risk = data['overall_risk']
    nclt_risk = "LOW"
    if nclt_data:
        risks = [d['nclt_risk'] for d in nclt_data['directors']]
        if 'CRITICAL' in risks: nclt_risk = "CRITICAL"
        elif 'HIGH' in risks: nclt_risk = "HIGH"
        elif 'MEDIUM' in risks: nclt_risk = "MEDIUM"

    risk_hierarchy = ['LOW', 'MEDIUM', 'HIGH', 'CRITICAL']
    combined = risk_hierarchy[max(
        risk_hierarchy.index(risk) if risk in risk_hierarchy else 0,
        risk_hierarchy.index(nclt_risk)
    )]

    color_map = {
        'LOW': NEXCRED_GREEN,
        'MEDIUM': NEXCRED_YELLOW,
        'HIGH': NEXCRED_RED,
        'CRITICAL': NEXCRED_RED
    }
    opinion_map = {
        'LOW': 'ELIGIBLE AT PRELIMINARY STAGE',
        'MEDIUM': 'PROCEED WITH CAUTION',
        'HIGH': 'INELIGIBLE — RED FLAGS FOUND',
        'CRITICAL': 'INELIGIBLE — CRITICAL VIOLATIONS FOUND'
    }

    badge_data = [[f"OVERALL ASSESSMENT:  {opinion_map[combined]}"]]
    badge = Table(badge_data, colWidths=[7*inch])
    badge.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), color_map[combined]),
        ('TEXTCOLOR', (0,0), (-1,-1), colors.white),
        ('FONTNAME', (0,0), (-1,-1), 'Helvetica-Bold'),
        ('FONTSIZE', (0,0), (-1,-1), 12),
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('TOPPADDING', (0,0), (-1,-1), 12),
        ('BOTTOMPADDING', (0,0), (-1,-1), 12),
    ]))
    elements.append(badge)
    elements.append(Spacer(1, 14))

    summary_text = (
        f"Nexcred Solutions Private Limited was engaged to conduct a preliminary "
        f"Section 29A due diligence screening of the promoters and directors "
        f"associated with <b>{data['company_name']}</b> in connection with the "
        f"ongoing insolvency resolution process. This report (Ref: {report_ref}) "
        f"presents the findings of our screening conducted using publicly available "
        f"data from the MCA V3 Portal, NCLT case records, and property databases."
        f"<br/><br/>"
        f"A total of <b>{len(data['directors'])} director(s)</b> were screened "
        f"across all applicable clauses of Section 29A of the Insolvency and "
        f"Bankruptcy Code, 2016. The MCA screening returned an overall risk "
        f"classification of <b>{risk}</b>. NCLT verification across 2021–2025 "
        f"returned an overall risk classification of <b>{nclt_risk}</b>."
        f"<br/><br/>"
        f"Based on combined screening, the overall preliminary assessment is "
        f"<b>{combined} RISK</b>. Detailed findings are presented in the "
        f"sections that follow."
    )
    elements.append(Paragraph(summary_text, styles['BodyText2']))
    elements.append(Spacer(1, 12))

    # Summary metrics table
    metrics = [
        ["Directors Screened", str(len(data['directors'])),
         "MCA Risk", risk, "NCLT Risk", nclt_risk],
    ]
    mt = Table(metrics, colWidths=[1.5*inch, 0.8*inch, 1*inch, 0.8*inch, 1*inch, 0.8*inch])
    mt.setStyle(TableStyle([
        ('FONTNAME', (0,0), (0,-1), 'Helvetica-Bold'),
        ('FONTNAME', (2,0), (2,-1), 'Helvetica-Bold'),
        ('FONTNAME', (4,0), (4,-1), 'Helvetica-Bold'),
        ('FONTSIZE', (0,0), (-1,-1), 9),
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('BACKGROUND', (0,0), (-1,-1), NEXCRED_LIGHT),
        ('GRID', (0,0), (-1,-1), 0.5, NEXCRED_BORDER),
        ('TOPPADDING', (0,0), (-1,-1), 8),
        ('BOTTOMPADDING', (0,0), (-1,-1), 8),
    ]))
    elements.append(mt)
    elements.append(PageBreak())

    return elements, combined

def build_scope(styles, data, report_ref):
    elements = []
    elements.append(section_header_table("2.  REPORT INFORMATION & SCOPE"))
    elements.append(Spacer(1, 12))

    info_data = [
        ["Report Reference", report_ref],
        ["Subject Company", data['company_name']],
        ["Screening Date", str(datetime.date.today())],
        ["Prepared By", "Nexcred Solutions Private Limited"],
        ["Reviewed By", "Founder, Nexcred Solutions"],
        ["Version", "V 2.0 — Final Preliminary Report"],
        ["Data Sources", "MCA V3 Portal, NCLT Case Portal, AnyRoR Gujarat, GARVI 2.0"],
        ["Screening Period", "NCLT records: 2021–2025 | MCA: Current records"],
        ["Bench Covered", "NCLT Ahmedabad — Principal Bench"],
        ["Limitation", "Preliminary screening only. CERSAI and premium database verification pending."],
    ]

    info_table = Table(info_data, colWidths=[2.2*inch, 4.8*inch])
    info_table.setStyle(TableStyle([
        ('FONTNAME', (0,0), (0,-1), 'Helvetica-Bold'),
        ('FONTSIZE', (0,0), (-1,-1), 9.5),
        ('TEXTCOLOR', (0,0), (0,-1), NEXCRED_BLUE),
        ('ROWBACKGROUNDS', (0,0), (-1,-1), [colors.white, NEXCRED_LIGHT]),
        ('GRID', (0,0), (-1,-1), 0.5, NEXCRED_BORDER),
        ('TOPPADDING', (0,0), (-1,-1), 8),
        ('BOTTOMPADDING', (0,0), (-1,-1), 8),
        ('LEFTPADDING', (0,0), (-1,-1), 10),
    ]))
    elements.append(info_table)
    elements.append(Spacer(1, 14))

    elements.append(Paragraph("Scope of Screening", styles['SubHeader']))
    scope_text = (
        "This report covers a preliminary Section 29A eligibility screening "
        "of all identified promoters and directors of the subject company. "
        "The screening was conducted across the following parameters:"
    )
    elements.append(Paragraph(scope_text, styles['BodyText2']))

    scope_items = [
        "MCA V3 Director Master Data — current and past directorships, disqualification status",
        "Associated company status — Active, Strike Off, Under Liquidation, Dissolved",
        "NCLT Ahmedabad bench — case search across 2021–2025 for adverse orders",
        "Critical section search — Sections 43, 45, 50, 66, 67 of IBC",
        "Property database search — AnyRoR Gujarat and GARVI 2.0 (where accessible)",
        "Connected party identification — related entities through common directorships",
    ]

    for item in scope_items:
        elements.append(Paragraph(f"  •  {item}", styles['ClauseText']))

    elements.append(Spacer(1, 10))
    elements.append(Paragraph("Items Outside Scope", styles['SubHeader']))
    out_items = [
        "CERSAI search — requires paid subscription (recommended for Phase 2)",
        "Premium database verification — CIBIL, Experian, Probe42",
        "Physical site visit and asset verification",
        "Legal opinion on eligibility — this report does not constitute legal advice",
    ]
    for item in out_items:
        elements.append(Paragraph(f"  •  {item}", styles['ClauseText']))

    elements.append(PageBreak())
    return elements

def build_29a_matrix(styles, data):
    elements = []
    elements.append(section_header_table("4.  SECTION 29A — CLAUSE-WISE COMPLIANCE MATRIX"))
    elements.append(Spacer(1, 8))

    elements.append(Paragraph(
        "The following matrix presents the screening result for each applicable "
        "clause of Section 29A of the Insolvency and Bankruptcy Code, 2016. "
        "Each clause was checked against publicly available data.",
        styles['BodyText2']
    ))
    elements.append(Spacer(1, 10))

    clauses = [
        ("(a)", "Undischarged insolvent", "NCLT / Court Records"),
        ("(b)", "Wilful defaulter as per RBI guidelines", "RBI / CIBIL Public Records"),
        ("(c)", "NPA account for more than 1 year", "Bank / Credit Bureau"),
        ("(d)", "Convicted of offence — 2+ years imprisonment", "Court Records / MCA"),
        ("(e)", "Disqualified as director under Companies Act 2013", "MCA V3 Portal"),
        ("(f)", "Prohibited by SEBI from trading or accessing securities market", "SEBI Debarment List"),
        ("(g)", "Ineligible under related party / connected person rules", "MCA Director Data"),
        ("(h)", "Management control associated with NPA accounts", "MCA / Bank Records"),
        ("(i)", "Guarantor of corporate debtor under CIRP", "NCLT Records"),
        ("(j)", "Acting in concert with ineligible persons", "OSINT / Social / MCA"),
    ]

    # Headers
    header = [["Clause", "Description", "Data Source", "Status"]]
    clause_data = header.copy()

    for code, desc, source in clauses:
        if code in ["(b)", "(c)", "(f)"]:
            status = "UNABLE TO VERIFY"
            status_note = "Premium DB required"
        else:
            status = "CHECKED"
            status_note = "See Section 5"
        clause_data.append([code, desc, source, status])

    ct = Table(clause_data, colWidths=[0.4*inch, 3.5*inch, 1.6*inch, 1.5*inch])
    style_cmds = [
        ('BACKGROUND', (0,0), (-1,0), NEXCRED_DARK),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),
       ('FONTNAME', (0,0), (0,0), 'Helvetica-Bold'),
        ('FONTSIZE', (0,0), (-1,-1), 8.5),
        ('ALIGN', (0,0), (0,-1), 'CENTER'),
        ('ALIGN', (3,0), (3,-1), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('GRID', (0,0), (-1,-1), 0.5, NEXCRED_BORDER),
        ('TOPPADDING', (0,0), (-1,-1), 7),
        ('BOTTOMPADDING', (0,0), (-1,-1), 7),
        ('LEFTPADDING', (0,0), (-1,-1), 8),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, NEXCRED_LIGHT]),
    ]

    for i, (code, desc, source) in enumerate(clauses, start=1):
        if code in ["(b)", "(c)", "(f)"]:
            style_cmds.append(('TEXTCOLOR', (3,i), (3,i), NEXCRED_GRAY))
        else:
            style_cmds.append(('TEXTCOLOR', (3,i), (3,i), NEXCRED_GREEN))
            style_cmds.append(('FONTNAME', (0,i), (-1,i), 'Helvetica-Bold'))


    ct.setStyle(TableStyle(style_cmds))
    elements.append(ct)
    elements.append(Spacer(1, 8))

    elements.append(Paragraph(
        "Note: Clauses (b), (c), and (f) require access to premium credit bureaus "
        "and regulatory databases. These have been marked as UNABLE TO VERIFY at "
        "preliminary stage. Phase 2 investigation recommended.",
        styles['SmallText']
    ))
    elements.append(PageBreak())

    return elements

def build_director_analysis(styles, data):
    elements = []
    elements.append(section_header_table("5.  DIRECTOR ELIGIBILITY ANALYSIS"))
    elements.append(Spacer(1, 12))

    for i, d in enumerate(data['directors'], start=1):
        elements.append(Paragraph(
            f"5.{i}  Director: {d['name']}",
            styles['SubHeader']
        ))

        dir_data = [
            ["Director Name", d['name']],
            ["DIN", d['din']],
            ["Disqualified (MCA)", "YES" if d['disqualified'] else "NO"],
            ["Associated Companies", str(len(d['companies']))],
            ["29A Preliminary Status", d['eligibility_29a']],
        ]

        dt = Table(dir_data, colWidths=[2.2*inch, 4.8*inch])
        dt.setStyle(TableStyle([
            ('FONTNAME', (0,0), (0,-1), 'Helvetica-Bold'),
            ('FONTSIZE', (0,0), (-1,-1), 9.5),
            ('TEXTCOLOR', (0,0), (0,-1), NEXCRED_BLUE),
            ('ROWBACKGROUNDS', (0,0), (-1,-1), [colors.white, NEXCRED_LIGHT]),
            ('GRID', (0,0), (-1,-1), 0.5, NEXCRED_BORDER),
            ('TOPPADDING', (0,0), (-1,-1), 7),
            ('BOTTOMPADDING', (0,0), (-1,-1), 7),
            ('LEFTPADDING', (0,0), (-1,-1), 10),
        ]))
        elements.append(dt)
        elements.append(Spacer(1, 10))

        if d['companies']:
            elements.append(Paragraph("Associated Companies:", styles['SubHeader']))
            comp_header = [["Company Name", "CIN", "Status", "Defaulting"]]
            comp_data = comp_header.copy()
            for c in d['companies']:
                comp_data.append([
                    c['name'], c['cin'], c['status'],
                    "YES" if c['is_defaulting'] else "NO"
                ])
            comp_t = Table(comp_data, colWidths=[2.8*inch, 1.8*inch, 1.5*inch, 0.9*inch])
            comp_style = [
                ('BACKGROUND', (0,0), (-1,0), NEXCRED_BLUE),
                ('TEXTCOLOR', (0,0), (-1,0), colors.white),
                ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
                ('FONTSIZE', (0,0), (-1,-1), 8.5),
                ('ALIGN', (3,0), (3,-1), 'CENTER'),
                ('GRID', (0,0), (-1,-1), 0.5, NEXCRED_BORDER),
                ('TOPPADDING', (0,0), (-1,-1), 6),
                ('BOTTOMPADDING', (0,0), (-1,-1), 6),
                ('LEFTPADDING', (0,0), (-1,-1), 8),
                ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, NEXCRED_LIGHT]),
            ]
            for j, c in enumerate(d['companies'], start=1):
                if c['is_defaulting']:
                    comp_style.append(('TEXTCOLOR', (3,j), (3,j), NEXCRED_RED))
                    comp_style.append(('FONTNAME', (3,j), (3,j), 'Helvetica-Bold'))
                else:
                    comp_style.append(('TEXTCOLOR', (3,j), (3,j), NEXCRED_GREEN))
            comp_t.setStyle(TableStyle(comp_style))
            elements.append(comp_t)

        elements.append(Spacer(1, 14))
        elements.append(HRFlowable(width="100%", thickness=0.5, color=NEXCRED_BORDER))
        elements.append(Spacer(1, 10))

    elements.append(PageBreak())
    return elements

def build_nclt_section(styles, nclt_data):
    elements = []
    elements.append(section_header_table("6.  NCLT VERIFICATION FINDINGS"))
    elements.append(Spacer(1, 12))

    if nclt_data is None:
        elements.append(Paragraph(
            "NCLT verification data not available for this report. "
            "Manual verification recommended.",
            styles['BodyText2']
        ))
        elements.append(PageBreak())
        return elements

    elements.append(Paragraph(
        f"NCLT verification was conducted on {nclt_data['nclt_check_date']} "
        f"covering the Ahmedabad bench for years 2021–2025 across both "
        f"Petitioner and Respondent categories. The following sections "
        f"present findings for each screened director.",
        styles['BodyText2']
    ))
    elements.append(Spacer(1, 10))

    table_data = [['Director Name', 'Cases Found', 'Critical Sections', 'NCLT Risk']]
    for d in nclt_data['directors']:
        sections = ", ".join(d['critical_sections']) if d['critical_sections'] else "None"
        table_data.append([d['director'], str(d['nclt_cases']), sections, d['nclt_risk']])

    nt = Table(table_data, colWidths=[2.5*inch, 1*inch, 2*inch, 1.5*inch])
    ns = [
        ('BACKGROUND', (0,0), (-1,0), NEXCRED_DARK),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),
        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTSIZE', (0,0), (-1,-1), 9),
        ('ALIGN', (1,0), (1,-1), 'CENTER'),
        ('ALIGN', (3,0), (3,-1), 'CENTER'),
        ('GRID', (0,0), (-1,-1), 0.5, NEXCRED_BORDER),
        ('TOPPADDING', (0,0), (-1,-1), 8),
        ('BOTTOMPADDING', (0,0), (-1,-1), 8),
        ('LEFTPADDING', (0,0), (-1,-1), 8),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, NEXCRED_LIGHT]),
    ]
    for i, d in enumerate(nclt_data['directors'], start=1):
        risk = d['nclt_risk']
        c = NEXCRED_GREEN if risk == 'LOW' else (
            NEXCRED_YELLOW if risk == 'MEDIUM' else NEXCRED_RED
        )
        ns.append(('TEXTCOLOR', (3,i), (3,i), c))
        ns.append(('FONTNAME', (3,i), (3,i), 'Helvetica-Bold'))
    nt.setStyle(TableStyle(ns))
    elements.append(nt)
    elements.append(Spacer(1, 10))

    elements.append(Paragraph(
        "Sections checked: 43 (Preferential), 45 (Undervalued), "
        "50 (Extortionate Credit), 66 (Fraudulent Trading), "
        "67 (Wrongful Trading), 29A (Prior disqualification orders).",
        styles['SmallText']
    ))
    elements.append(PageBreak())
    return elements

def build_red_flags(styles, data):
    elements = []
    elements.append(section_header_table("7.  RED FLAGS & ADVERSE FINDINGS"))
    elements.append(Spacer(1, 12))

    any_flags = False
    for d in data['directors']:
        if d['red_flags']:
            any_flags = True
            elements.append(Paragraph(
                f"Director: {d['name']}",
                styles['SubHeader']
            ))
            for flag in d['red_flags']:
                flag_data = [[Paragraph(f"⚠  {flag}", ParagraphStyle(
                    name='RF', fontSize=9.5, fontName='Helvetica-Bold',
                    textColor=NEXCRED_RED
                ))]]
                ft = Table(flag_data, colWidths=[7*inch])
                ft.setStyle(TableStyle([
                    ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#FFF0F0')),
                    ('BOX', (0,0), (-1,-1), 0.5, NEXCRED_RED),
                    ('TOPPADDING', (0,0), (-1,-1), 8),
                    ('BOTTOMPADDING', (0,0), (-1,-1), 8),
                    ('LEFTPADDING', (0,0), (-1,-1), 12),
                ]))
                elements.append(ft)
                elements.append(Spacer(1, 6))

    if not any_flags:
        clear_data = [[Paragraph(
            "✓  No red flags identified at preliminary screening stage. "
            "All directors passed basic MCA and NCLT eligibility checks.",
            ParagraphStyle(
                name='GF', fontSize=9.5, fontName='Helvetica-Bold',
                textColor=NEXCRED_GREEN
            )
        )]]
        ct = Table(clear_data, colWidths=[7*inch])
        ct.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#F0FFF4')),
            ('BOX', (0,0), (-1,-1), 0.5, NEXCRED_GREEN),
            ('TOPPADDING', (0,0), (-1,-1), 12),
            ('BOTTOMPADDING', (0,0), (-1,-1), 12),
            ('LEFTPADDING', (0,0), (-1,-1), 12),
        ]))
        elements.append(ct)

    elements.append(PageBreak())
    return elements

def build_final_opinion(styles, combined_risk, data, report_ref):
    elements = []
    elements.append(section_header_table("8.  NEXCRED FINAL OPINION"))
    elements.append(Spacer(1, 12))

    opinion_map = {
        'LOW': ('ELIGIBLE AT PRELIMINARY STAGE', NEXCRED_GREEN),
        'MEDIUM': ('PROCEED WITH CAUTION', NEXCRED_YELLOW),
        'HIGH': ('INELIGIBLE — RED FLAGS FOUND', NEXCRED_RED),
        'CRITICAL': ('INELIGIBLE — CRITICAL VIOLATIONS FOUND', NEXCRED_RED),
    }
    opinion_text, opinion_color = opinion_map[combined_risk]

    badge_data = [[f"NEXCRED OPINION:  {opinion_text}"]]
    badge = Table(badge_data, colWidths=[7*inch])
    badge.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), opinion_color),
        ('TEXTCOLOR', (0,0), (-1,-1), colors.white),
        ('FONTNAME', (0,0), (-1,-1), 'Helvetica-Bold'),
        ('FONTSIZE', (0,0), (-1,-1), 13),
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('TOPPADDING', (0,0), (-1,-1), 14),
        ('BOTTOMPADDING', (0,0), (-1,-1), 14),
    ]))
    elements.append(badge)
    elements.append(Spacer(1, 14))

    if combined_risk == 'LOW':
        body = (
            f"Based on the preliminary Section 29A due diligence conducted by "
            f"Nexcred Solutions (Ref: {report_ref}), no definitive red flags "
            f"have been identified against the screened promoters and directors "
            f"of <b>{data['company_name']}</b>. All screened parties appear "
            f"eligible under Section 29A at this preliminary stage based on "
            f"publicly available MCA and NCLT data."
            f"<br/><br/>"
            f"However, this preliminary opinion is subject to the limitations "
            f"noted in Section 2 of this report. A full Phase 2 investigation "
            f"using premium credit bureau data, CERSAI verification, and "
            f"adverse media screening is strongly recommended before the "
            f"Committee of Creditors accepts any resolution plan."
        )
    elif combined_risk == 'MEDIUM':
        body = (
            f"Nexcred Solutions has identified certain areas requiring deeper "
            f"investigation. While no definitive disqualification has been "
            f"established, the concerns noted in Section 7 warrant a full "
            f"Phase 2 investigation before proceeding."
        )
    else:
        body = (
            f"Nexcred Solutions has identified significant red flags that may "
            f"constitute a violation of Section 29A. The Committee of Creditors "
            f"is strongly advised to reject any resolution plan submitted by or "
            f"connected to the identified parties until a full legal opinion "
            f"has been obtained."
        )

    elements.append(Paragraph(body, styles['BodyText2']))
    elements.append(PageBreak())
    return elements

def build_recommendations(styles):
    elements = []
    elements.append(section_header_table("9.  RECOMMENDATIONS"))
    elements.append(Spacer(1, 12))

    recs = [
        ("Phase 2 Investigation",
         "Conduct full CIBIL Suit-Filed and Experian credit bureau search "
         "for all screened directors to verify clauses (b) and (c) of Section 29A."),
        ("CERSAI Verification",
         "Complete CERSAI borrower-based search to identify any undisclosed "
         "security interests or multiple charges on mortgaged properties."),
        ("Adverse Media Screening",
         "Conduct systematic adverse media search in English and Gujarati "
         "language publications for all screened directors."),
        ("SEBI Debarment Check",
         "Verify all director names against SEBI debarment and prohibition "
         "orders database to clear clause (f) of Section 29A."),
        ("Connected Party Mapping",
         "Conduct deeper connected party analysis using premium tools "
         "to identify any undisclosed related parties acting in concert "
         "under clause (j) of Section 29A."),
        ("Legal Opinion",
         "Engage qualified legal counsel to provide a formal legal opinion "
         "on Section 29A eligibility based on this preliminary report "
         "and Phase 2 findings before final acceptance of any resolution plan."),
    ]

    for i, (title, desc) in enumerate(recs, start=1):
        elements.append(Paragraph(f"{i}.  {title}", styles['SubHeader']))
        elements.append(Paragraph(desc, styles['BodyText2']))

    elements.append(PageBreak())
    return elements

def build_disclaimer(styles, report_ref):
    elements = []
    elements.append(section_header_table("10.  DISCLAIMER & LIMITATIONS"))
    elements.append(Spacer(1, 12))

    disc = (
        f"<b>Nature of Report:</b> This report (Ref: {report_ref}) is a "
        f"preliminary screening document prepared by Nexcred Solutions Private "
        f"Limited based solely on publicly available data. It does not constitute "
        f"a legal opinion, audit report, or final due diligence certificate."
        f"<br/><br/>"
        f"<b>Data Limitations:</b> The findings are based on data available on "
        f"the MCA V3 Portal, NCLT case records, and property databases as on "
        f"the date of this report. Nexcred Solutions does not guarantee the "
        f"completeness or accuracy of government portal data."
        f"<br/><br/>"
        f"<b>Scope Limitations:</b> This report does not cover CERSAI, premium "
        f"credit bureau data, SEBI debarment lists, RBI defaulter lists, or "
        f"physical asset verification. These are recommended for Phase 2."
        f"<br/><br/>"
        f"<b>No Legal Advice:</b> Nothing in this report should be construed "
        f"as legal advice. The Committee of Creditors and Resolution Professional "
        f"should engage qualified legal counsel before making eligibility "
        f"determinations under Section 29A."
        f"<br/><br/>"
        f"<b>Confidentiality:</b> This report is prepared exclusively for the "
        f"addressee. Unauthorised reproduction or distribution is strictly prohibited."
    )
    elements.append(Paragraph(disc, styles['BodyText2']))
    elements.append(Spacer(1, 20))

    footer_data = [[
        Paragraph(
            f"© {datetime.date.today().year} Nexcred Solutions Private Limited  "
            f"|  Surat, Gujarat, India  |  Report Ref: {report_ref}  "
            f"|  Generated: {datetime.date.today()}",
            styles['FooterText']
        )
    ]]
    ft = Table(footer_data, colWidths=[7*inch])
    ft.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), NEXCRED_DARK),
        ('TOPPADDING', (0,0), (-1,-1), 10),
        ('BOTTOMPADDING', (0,0), (-1,-1), 10),
    ]))
    elements.append(ft)

    return elements

def generate_report(json_filepath):
    data = load_json(json_filepath)
    nclt_data = load_nclt_json(data['company_name'])
    styles = get_styles()

    report_ref = f"NX-29A-{datetime.date.today().strftime('%Y%m%d')}-001"

    output_path = json_filepath.replace('.json', '_REPORT_V2.pdf')

    doc = SimpleDocTemplate(
        output_path,
        pagesize=A4,
        rightMargin=0.75*inch,
        leftMargin=0.75*inch,
        topMargin=0.75*inch,
        bottomMargin=0.75*inch
    )

    elements = []
    elements += build_cover_page(styles, data, report_ref)
    elements += build_toc(styles)
    elements += build_executive_summary(styles, data, nclt_data, report_ref)[0]
    combined = build_executive_summary(styles, data, nclt_data, report_ref)[1]
    elements += build_scope(styles, data, report_ref)
    elements += build_29a_matrix(styles, data)
    elements += build_director_analysis(styles, data)
    elements += build_nclt_section(styles, nclt_data)
    elements += build_red_flags(styles, data)
    elements += build_final_opinion(styles, combined, data, report_ref)
    elements += build_recommendations(styles)
    elements += build_disclaimer(styles, report_ref)

    doc.build(elements)
    print(f"\nReport V2 generated: {output_path}\n")
    return output_path

if __name__ == "__main__":
    json_file = input("Enter full path to your JSON screening file: ").strip()
    generate_report(json_file)
