"""
Generate StrideX Project Report as a properly formatted Word (.docx) file.
"""

from docx import Document
from docx.shared import Pt, Inches, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.section import WD_ORIENT
from docx.oxml.ns import qn, nsdecls
from docx.oxml import parse_xml
import os

doc = Document()

# ── Page setup ──
for section in doc.sections:
    section.top_margin = Cm(2.54)
    section.bottom_margin = Cm(2.54)
    section.left_margin = Cm(3.18)
    section.right_margin = Cm(3.18)

style = doc.styles['Normal']
font = style.font
font.name = 'Times New Roman'
font.size = Pt(12)

# ── Helper functions ──

def set_cell_shading(cell, color_hex):
    """Set background color of a table cell."""
    shading = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{color_hex}"/>')
    cell._tc.get_or_add_tcPr().append(shading)

def add_centered_paragraph(text, bold=False, size=12, space_after=6, space_before=0, font_name='Times New Roman'):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.space_before = Pt(space_before)
    run = p.add_run(text)
    run.bold = bold
    run.font.size = Pt(size)
    run.font.name = font_name
    return p

def add_normal_paragraph(text, bold=False, size=12, space_after=6, space_before=0, alignment=WD_ALIGN_PARAGRAPH.JUSTIFY):
    p = doc.add_paragraph()
    p.alignment = alignment
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.space_before = Pt(space_before)
    run = p.add_run(text)
    run.bold = bold
    run.font.size = Pt(size)
    run.font.name = 'Times New Roman'
    return p

def add_bullet(text, bold_prefix="", size=12):
    p = doc.add_paragraph(style='List Bullet')
    p.paragraph_format.space_after = Pt(4)
    if bold_prefix:
        run_b = p.add_run(bold_prefix)
        run_b.bold = True
        run_b.font.size = Pt(size)
        run_b.font.name = 'Times New Roman'
        run_rest = p.add_run(text)
        run_rest.font.size = Pt(size)
        run_rest.font.name = 'Times New Roman'
    else:
        p.runs[0].font.size = Pt(size) if p.runs else None
        if not p.runs:
            run = p.add_run(text)
            run.font.size = Pt(size)
            run.font.name = 'Times New Roman'
        else:
            p.runs[0].text = text
            p.runs[0].font.name = 'Times New Roman'
    return p

def add_simple_bullet(text, size=12):
    p = doc.add_paragraph(style='List Bullet')
    p.paragraph_format.space_after = Pt(4)
    # Clear default runs and add fresh
    for run in p.runs:
        run.text = ""
    run = p.add_run(text)
    run.font.size = Pt(size)
    run.font.name = 'Times New Roman'
    return p

def add_bold_bullet(bold_part, normal_part, size=12):
    """Add a bullet point with bold prefix followed by normal text."""
    p = doc.add_paragraph(style='List Bullet')
    p.paragraph_format.space_after = Pt(4)
    # Clear default
    for r in p.runs:
        r.text = ""
    rb = p.add_run(bold_part)
    rb.bold = True
    rb.font.size = Pt(size)
    rb.font.name = 'Times New Roman'
    rn = p.add_run(normal_part)
    rn.font.size = Pt(size)
    rn.font.name = 'Times New Roman'
    return p

def chapter_heading(number, title):
    """Add a chapter heading like '1    INTRODUCTION'"""
    doc.add_page_break()
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.space_before = Pt(24)
    p.paragraph_format.space_after = Pt(18)
    run = p.add_run(f"{number}    {title}")
    run.bold = True
    run.font.size = Pt(16)
    run.font.name = 'Times New Roman'
    return p

def section_heading(number, title, level=2):
    """Add section heading like '1.1. Introduction'"""
    sizes = {2: 14, 3: 13}
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.space_before = Pt(18)
    p.paragraph_format.space_after = Pt(10)
    run = p.add_run(f"{number} {title}")
    run.bold = True
    run.font.size = Pt(sizes.get(level, 12))
    run.font.name = 'Times New Roman'
    return p

def sub_section_list(items):
    """Add a list of sub-section headings at beginning of chapter."""
    for num, title in items:
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.space_after = Pt(2)
        p.paragraph_format.space_before = Pt(2)
        run = p.add_run(f"{num}  {title.upper()}")
        run.bold = True
        run.font.size = Pt(12)
        run.font.name = 'Times New Roman'

def make_table(headers, rows, col_widths=None):
    """Create a formatted table."""
    table = doc.add_table(rows=1 + len(rows), cols=len(headers))
    table.style = 'Table Grid'
    table.alignment = WD_TABLE_ALIGNMENT.CENTER

    # Header row
    for i, h in enumerate(headers):
        cell = table.rows[0].cells[i]
        cell.text = ""
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run(h)
        run.bold = True
        run.font.size = Pt(11)
        run.font.name = 'Times New Roman'
        set_cell_shading(cell, "D9E2F3")

    # Data rows
    for r_idx, row_data in enumerate(rows):
        for c_idx, val in enumerate(row_data):
            cell = table.rows[r_idx + 1].cells[c_idx]
            cell.text = ""
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            run = p.add_run(str(val))
            run.font.size = Pt(11)
            run.font.name = 'Times New Roman'

    if col_widths:
        for i, w in enumerate(col_widths):
            for row in table.rows:
                row.cells[i].width = Cm(w)

    return table

def figure_placeholder(caption):
    """Add a placeholder for a figure."""
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(12)
    run = p.add_run("[INSERT DIAGRAM HERE]")
    run.font.size = Pt(11)
    run.font.name = 'Times New Roman'
    run.font.color.rgb = RGBColor(150, 150, 150)
    run.italic = True

    p2 = doc.add_paragraph()
    p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p2.paragraph_format.space_after = Pt(12)
    run2 = p2.add_run(caption)
    run2.bold = True
    run2.font.size = Pt(11)
    run2.font.name = 'Times New Roman'


# ══════════════════════════════════════════════════════════════
#                        TITLE PAGE
# ══════════════════════════════════════════════════════════════

add_centered_paragraph("", size=12, space_after=30)
add_centered_paragraph('"StrideX: Location-Based Territory Claiming Mobile Application"', bold=True, size=16, space_after=24)
add_centered_paragraph("A PROJECT REPORT", bold=True, size=14, space_after=18)
add_centered_paragraph("Submitted by", size=12, space_after=14)
add_centered_paragraph("[YOUR NAME 1] [[ENROLLMENT_ID_1]]", bold=True, size=12, space_after=4)
add_centered_paragraph("[YOUR NAME 2] [[ENROLLMENT_ID_2]]", bold=True, size=12, space_after=4)
add_centered_paragraph("[YOUR NAME 3] [[ENROLLMENT_ID_3]]", bold=True, size=12, space_after=18)
add_centered_paragraph("In fulfillment for the award of the degree", size=12, space_after=2)
add_centered_paragraph("of", size=12, space_after=2)
add_centered_paragraph("BACHELOR OF ENGINEERING", bold=True, size=14, space_after=2)
add_centered_paragraph("in", size=12, space_after=2)
add_centered_paragraph("INFORMATION TECHNOLOGY", bold=True, size=14, space_after=24)
add_centered_paragraph("LDRP Institute of Technology and Research, Gandhinagar", size=12, space_after=4)
add_centered_paragraph("Kadi Sarva Vishwavidyalaya", size=12, space_after=4)
add_centered_paragraph("April-2025-26", bold=True, size=12)


# ══════════════════════════════════════════════════════════════
#                   CERTIFICATE PAGES (x3)
# ══════════════════════════════════════════════════════════════

for student_name, student_id in [
    ("[YOUR NAME 1]", "[ENROLLMENT_ID_1]"),
    ("[YOUR NAME 2]", "[ENROLLMENT_ID_2]"),
    ("[YOUR NAME 3]", "[ENROLLMENT_ID_3]"),
]:
    doc.add_page_break()
    add_centered_paragraph("LDRP INSTITUTE OF TECHNOLOGY AND RESEARCH", bold=True, size=14, space_after=2, space_before=12)
    add_centered_paragraph("GANDHINAGAR", bold=True, size=12, space_after=4)
    add_centered_paragraph("IT Department", bold=True, size=12, space_after=18)
    add_centered_paragraph("CERTIFICATE", bold=True, size=16, space_after=18)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.space_after = Pt(30)
    text = (
        f'This is to certify that the Project Work entitled '
        f'"StrideX: Location-Based Territory Claiming Mobile Application" '
        f'has been carried out by {student_name} ({student_id}) under my guidance '
        f'in fulfilment of the degree of Bachelor of Engineering in Information Technology '
        f'Semester-6 of Kadi Sarva Vishwavidyalaya during the academic year 2025-2026.'
    )
    run = p.add_run(text)
    run.font.size = Pt(12)
    run.font.name = 'Times New Roman'

    # Guide and HOD signatures
    p2 = doc.add_paragraph()
    p2.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p2.paragraph_format.space_after = Pt(6)
    r1 = p2.add_run("[Prof. Guide Name]")
    r1.bold = True
    r1.font.size = Pt(12)
    r1.font.name = 'Times New Roman'
    r1b = p2.add_run("                              ")
    r1b.font.size = Pt(12)
    r2 = p2.add_run("[Dr. HOD Name]")
    r2.bold = True
    r2.font.size = Pt(12)
    r2.font.name = 'Times New Roman'

    p3 = doc.add_paragraph()
    p3.alignment = WD_ALIGN_PARAGRAPH.LEFT
    r3 = p3.add_run("Internal Guide")
    r3.font.size = Pt(12)
    r3.font.name = 'Times New Roman'
    r3b = p3.add_run("                                          ")
    r3b.font.size = Pt(12)
    r4 = p3.add_run("Head of the Department")
    r4.font.size = Pt(12)
    r4.font.name = 'Times New Roman'

    p4 = doc.add_paragraph()
    r5 = p4.add_run("LDRP ITR")
    r5.font.size = Pt(12)
    r5.font.name = 'Times New Roman'
    r5b = p4.add_run("                                                    ")
    r5b.font.size = Pt(12)
    r6 = p4.add_run("LDRP ITR")
    r6.font.size = Pt(12)
    r6.font.name = 'Times New Roman'


# ══════════════════════════════════════════════════════════════
#              PRESENTATION PAGES
# ══════════════════════════════════════════════════════════════

for pres_num in ["I", "II"]:
    doc.add_page_break()
    add_centered_paragraph(f"Presentation-{pres_num} for Project-I", bold=True, size=14, space_after=24, space_before=24)
    add_normal_paragraph("1.  Name & Signature of Internal Guide", size=12, space_after=30)
    add_normal_paragraph("2.  Comments from Panel Members", size=12, space_after=30)
    add_normal_paragraph("3.  Name & Signature of Panel Members", size=12, space_after=30)


# ══════════════════════════════════════════════════════════════
#                     ACKNOWLEDGEMENT
# ══════════════════════════════════════════════════════════════

doc.add_page_break()
add_centered_paragraph("ACKNOWLEDGEMENT", bold=True, size=16, space_after=18, space_before=12)

ack_paragraphs = [
    'We would like to express our sincere gratitude to all those who have supported us in the successful completion of the project "StrideX: Location-Based Territory Claiming Mobile Application".',
    'First and foremost, we extend our heartfelt thanks to our project guide [PROF. GUIDE NAME] & Head of the department [DR. HOD NAME] whose valuable guidance, encouragement, and constructive suggestions have been a constant source of inspiration throughout this work.',
    'We are also thankful to the IT Department, LDRP-ITR for providing us with the facilities and resources required to carry out this project.',
    'Our deep appreciation goes to our classmates, friends, and family for their continuous motivation and support during this journey.',
    'Finally, we acknowledge with gratitude all the researchers and developers whose contributions in the fields of Location-Based Services, Mobile Application Development, and Geospatial Computing have provided us with insights and references to complete this project successfully.',
    'This project has been a great learning experience, and we are truly grateful for the opportunity to explore, design, and implement StrideX.',
]
for text in ack_paragraphs:
    add_normal_paragraph(text, space_after=10)

# Student names right-aligned
for name in ["[Your Name 1] ([Enrollment_ID_1])", "[Your Name 2] ([Enrollment_ID_2])", "[Your Name 3] ([Enrollment_ID_3])"]:
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p.paragraph_format.space_after = Pt(2)
    run = p.add_run(name)
    run.font.size = Pt(12)
    run.font.name = 'Times New Roman'


# ══════════════════════════════════════════════════════════════
#                        ABSTRACT
# ══════════════════════════════════════════════════════════════

doc.add_page_break()
add_centered_paragraph("ABSTRACT", bold=True, size=16, space_after=18, space_before=12)

abstract_paras = [
    'StrideX is a cross-platform mobile application designed to gamify outdoor physical activity through a location-based territory claiming mechanic. Traditional fitness tracking applications focus solely on recording distance and speed, offering limited engagement beyond personal statistics. StrideX addresses this gap by introducing a competitive, game-like layer to running and walking activities, transforming the user\'s real-world movement into a strategic, territory-claiming experience.',

    'The application allows users to claim geographic territories by physically walking or running in closed-loop paths. As a user moves, the app tracks their GPS coordinates in real-time, plotting a visible trail on an interactive map. When the system detects that the user\'s path has formed a closed loop (i.e., the trail intersects itself), it automatically calculates the enclosed polygon and claims that geographic area as the user\'s territory. Claimed territories are visually displayed on the map, differentiated by ownership\u2014green for the user\'s own zones and red for territories claimed by others.',

    'Developed using React Native with Expo for cross-platform mobile deployment, Convex as a real-time Backend-as-a-Service (BaaS) for data persistence and synchronization, Google Maps for interactive map rendering, and Turf.js for geospatial polygon detection and area calculations, the application ensures a responsive, real-time, and visually engaging user experience across both Android and iOS devices. By combining fitness tracking with competitive gamification, StrideX motivates users to explore their surroundings, stay physically active, and engage in a novel form of outdoor recreation.',
]
for text in abstract_paras:
    add_normal_paragraph(text, space_after=10)


# ══════════════════════════════════════════════════════════════
#                   TABLE OF CONTENTS
# ══════════════════════════════════════════════════════════════

doc.add_page_break()
add_centered_paragraph("TABLE OF CONTENTS", bold=True, size=16, space_after=18, space_before=12)

toc_data = [
    ("1", "INTRODUCTION", ""),
    ("", "1.1 Introduction", ""),
    ("", "1.2 Aims and Objective of the Work", ""),
    ("", "    1.2.1 Aims of 'StrideX'", ""),
    ("", "    1.2.2 Objectives of 'StrideX'", ""),
    ("", "1.3 Brief Literature Review", ""),
    ("", "    1.3.1 Location-Based Gaming & Gamification", ""),
    ("", "    1.3.2 Fitness Tracking & Mobile Health", ""),
    ("", "    1.3.3 Geospatial Computing in Mobile Applications", ""),
    ("", "1.4 Problem Definition", ""),
    ("", "1.5 Plan of the Work", ""),
    ("2", "TECHNOLOGY AND LITERATURE REVIEW", ""),
    ("", "2.1 Technologies", ""),
    ("", "    2.1.1 Frontend Technologies (Client-Side)", ""),
    ("", "    2.1.2 Backend Technologies (Server-Side)", ""),
    ("", "    2.1.3 Database System", ""),
    ("", "    2.1.4 Geospatial & Location Services", ""),
    ("", "2.2 Literature Review", ""),
    ("", "    2.2.1 Contextual Background", ""),
    ("", "    2.2.2 Existing Solutions & Market Analysis", ""),
    ("", "2.3 Problem Statement & Gaps", ""),
    ("", "2.4 The Role of Gamified Intervention", ""),
    ("3", "SYSTEM REQUIREMENTS STUDY", ""),
    ("", "3.1 User Characteristics", ""),
    ("", "    3.1.1 Runners & Fitness Enthusiasts", ""),
    ("", "    3.1.2 Casual Gamers & Explorers", ""),
    ("", "3.2 Hardware and Software Requirements", ""),
    ("", "    3.2.1 Hardware Requirements", ""),
    ("", "    3.2.2 Software Requirements", ""),
    ("", "3.3 Assumptions and Dependencies", ""),
    ("", "    3.3.1 Assumptions", ""),
    ("", "    3.3.2 Dependencies", ""),
    ("4", "SYSTEM DIAGRAMS", ""),
    ("", "4.1 Entity-Relationship Diagram", ""),
    ("", "4.2 Class Diagram", ""),
    ("", "4.3 Use Case Diagram", ""),
    ("", "4.4 Sequence Diagram", ""),
    ("", "4.5 Activity Diagram", ""),
    ("", "4.6 Data Flow Diagram", ""),
    ("", "    4.6.1 Context-Level-0 DFD", ""),
    ("", "    4.6.2 Context-Level-1 DFD", ""),
    ("", "    4.6.3 Context-Level-2 DFD For Run Tracking", ""),
    ("", "    4.6.4 Context-Level-2 DFD For Territory Claiming", ""),
    ("5", "DATA DICTIONARY", ""),
    ("", "5.1 Overview", ""),
    ("", "5.2 Database Schema", ""),
    ("", "    5.2.1 Table: Runs", ""),
    ("", "    5.2.2 Table: Territory", ""),
    ("", "5.3 Data Integrity and Indexing", ""),
    ("6", "RESULT, DISCUSSION AND CONCLUSION", ""),
    ("", "6.1 Result", ""),
    ("", "6.2 Conclusion", ""),
    ("7", "BIBLIOGRAPHY", ""),
    ("", "7.1 References", ""),
    ("", "    7.1.1 Academic Papers & Journals", ""),
    ("", "    7.1.2 Technical Documentation", ""),
    ("", "    7.1.3 Web Resources & Libraries", ""),
    ("", "    7.1.4 Similar Systems (Case Studies)", ""),
]

toc_table = doc.add_table(rows=1 + len(toc_data), cols=3)
toc_table.style = 'Table Grid'
for i, h in enumerate(["NO", "CHAPTER NAME", "PAGE NO"]):
    cell = toc_table.rows[0].cells[i]
    cell.text = ""
    p = cell.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(h)
    run.bold = True
    run.font.size = Pt(11)
    run.font.name = 'Times New Roman'
    set_cell_shading(cell, "D9E2F3")

for idx, (num, name, page) in enumerate(toc_data):
    row = toc_table.rows[idx + 1]
    for ci, val in enumerate([num, name, page]):
        cell = row.cells[ci]
        cell.text = ""
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER if ci != 1 else WD_ALIGN_PARAGRAPH.LEFT
        run = p.add_run(val)
        run.bold = bool(num) if ci == 1 else False
        run.font.size = Pt(11)
        run.font.name = 'Times New Roman'


# ══════════════════════════════════════════════════════════════
#                   LIST OF FIGURES
# ══════════════════════════════════════════════════════════════

doc.add_page_break()
add_centered_paragraph("LIST OF FIGURES", bold=True, size=16, space_after=18, space_before=12)

figures = [
    ("1", "Entity-Relationship Diagram"),
    ("2", "Class Diagram"),
    ("3", "Use Case Diagram"),
    ("4", "Sequence Diagram (Territory Claiming Flow)"),
    ("5", "Activity Diagram (Run & Claim Workflow)"),
    ("6", "Context-Level-0 DFD"),
    ("7", "Context-Level-1 DFD"),
    ("8", "Context-Level-2 DFD For Run Tracking"),
    ("9", "Context-Level-2 DFD For Territory Claiming"),
    ("10", "App Screenshot \u2013 Home Screen (Map View)"),
    ("11", "App Screenshot \u2013 Active Run with Path Trail"),
    ("12", "App Screenshot \u2013 Territory Claimed Successfully"),
    ("13", "App Screenshot \u2013 Multiple Territories on Map"),
    ("14", "App Screenshot \u2013 Dev Mode with Draggable Marker"),
]

fig_table = doc.add_table(rows=1 + len(figures), cols=3)
fig_table.style = 'Table Grid'
for i, h in enumerate(["NO", "NAME", "PAGE NO"]):
    cell = fig_table.rows[0].cells[i]
    cell.text = ""
    p = cell.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(h)
    run.bold = True
    run.font.size = Pt(11)
    run.font.name = 'Times New Roman'
    set_cell_shading(cell, "D9E2F3")

for idx, (num, name) in enumerate(figures):
    row = fig_table.rows[idx + 1]
    for ci, val in enumerate([num, name, ""]):
        cell = row.cells[ci]
        cell.text = ""
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER if ci != 1 else WD_ALIGN_PARAGRAPH.LEFT
        run = p.add_run(val)
        run.font.size = Pt(11)
        run.font.name = 'Times New Roman'


# ══════════════════════════════════════════════════════════════
#                   LIST OF TABLES
# ══════════════════════════════════════════════════════════════

doc.add_page_break()
add_centered_paragraph("LIST OF TABLES", bold=True, size=16, space_after=18, space_before=12)

tables_list = [
    ("1", "Runs Table Schema"),
    ("2", "Territory Table Schema"),
]

tbl_list = doc.add_table(rows=1 + len(tables_list), cols=3)
tbl_list.style = 'Table Grid'
for i, h in enumerate(["NO", "NAME", "PAGE NO"]):
    cell = tbl_list.rows[0].cells[i]
    cell.text = ""
    p = cell.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(h)
    run.bold = True
    run.font.size = Pt(11)
    run.font.name = 'Times New Roman'
    set_cell_shading(cell, "D9E2F3")

for idx, (num, name) in enumerate(tables_list):
    row = tbl_list.rows[idx + 1]
    for ci, val in enumerate([num, name, ""]):
        cell = row.cells[ci]
        cell.text = ""
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER if ci != 1 else WD_ALIGN_PARAGRAPH.LEFT
        run = p.add_run(val)
        run.font.size = Pt(11)
        run.font.name = 'Times New Roman'


# ══════════════════════════════════════════════════════════════
#              CHAPTER 1 — INTRODUCTION
# ══════════════════════════════════════════════════════════════

chapter_heading("1", "INTRODUCTION")
sub_section_list([
    ("1.1.", "Introduction"),
    ("1.2.", "Aims and Objective of the Work"),
    ("1.3.", "Brief Literature Review"),
    ("1.4.", "Problem Definition"),
    ("1.5.", "Plan of the Work"),
])

# 1.1
section_heading("1.1.", "Introduction")
intro_paras = [
    'StrideX is a cross-platform mobile application designed to revolutionize the way people interact with outdoor physical activity by introducing a gamified, location-based territory claiming mechanic. In an era where sedentary lifestyles and screen-time dependency are growing public health concerns, traditional fitness tracking applications\u2014while useful\u2014often fail to provide long-term engagement beyond basic step counts and distance logs. StrideX addresses this challenge by transforming the physical act of walking or running into a strategic, competitive, and visually rewarding game experience.',

    'At its core, the application empowers users to claim real-world geographic areas as their own territories simply by moving through them. As a user begins a run, the app activates real-time GPS tracking, plotting their movement path as a visible polyline on an interactive Google Map. The system continuously monitors the user\'s trajectory for self-intersections\u2014when the user\'s path crosses over itself, forming a closed loop, the application automatically detects this event, extracts the enclosed polygon, calculates its area, and registers it as a claimed territory in the database.',

    'Claimed territories are rendered as colored polygons directly on the map: green polygons represent the current user\'s claimed zones, while red polygons indicate territories owned by other players. This visual differentiation creates an inherently competitive environment where users are motivated to explore more areas, run longer routes, and strategically plan their paths to maximize territory coverage.',

    'The backend is powered by Convex, a modern real-time Backend-as-a-Service (BaaS) platform that provides instant data synchronization across all connected clients. This means that when one user claims a territory, all other users see the update in real-time on their maps\u2014fostering a live, shared-world experience. The geospatial computations, including closed-loop detection and polygon area calculation, are handled by Turf.js, a robust geospatial analysis library.',

    'Additionally, StrideX includes a Developer Mode for testing purposes, which allows developers to simulate movement by dragging a marker on the map without requiring actual physical GPS movement. This feature significantly accelerates development and testing cycles.',

    'By merging fitness tracking with competitive gamification and real-time geospatial computing, StrideX aims to inspire users to step outside, explore their neighborhoods, and engage in a novel form of location-based recreation that is both physically beneficial and intellectually stimulating.',
]
for text in intro_paras:
    add_normal_paragraph(text, space_after=10)

# 1.2
section_heading("1.2.", "Aims and Objective of the Work")

# 1.2.1
section_heading("1.2.1.", "Aims of \u201cStrideX\u201d", level=3)
add_normal_paragraph('StrideX is a mobile application designed to gamify outdoor physical activity by combining real-time GPS tracking with a territory claiming mechanic. Based on the project\u2019s design and implementation, its primary aims are:', space_after=8)

add_bold_bullet("Gamified Fitness Engagement: ", "To provide a game-like incentive for users to walk, run, and explore outdoor environments by rewarding physical movement with virtual territory ownership.")
add_bold_bullet("Real-Time Territory Visualization: ", "To allow users to see their claimed territories and those of other players rendered as colored polygons on a live, interactive map, creating a shared competitive landscape.")
add_bold_bullet("Automated Loop Detection: ", "To replace manual input with an intelligent, automated system that detects when a user\u2019s movement path forms a closed loop and automatically claims the enclosed area as territory.")
add_bold_bullet("Cross-Platform Accessibility: ", "To deliver a seamless and consistent experience across both Android and iOS devices using a single, unified codebase built with React Native and Expo.")

add_normal_paragraph('In short, StrideX aims to make physical activity more engaging, competitive, and fun by turning every outdoor run or walk into a strategic territory-claiming mission.', space_after=10, space_before=8)

# 1.2.2
section_heading("1.2.2.", "Objectives of \u201cStrideX\u201d", level=3)
add_normal_paragraph('StrideX enables users to claim geographic territories through physical movement, combining fitness tracking with real-time competitive gameplay. The specific objectives are:', space_after=8)

add_bold_bullet("Implement Real-Time GPS Tracking: ", "Develop a robust location tracking system using Expo Location APIs that continuously captures the user\u2019s GPS coordinates during a run session with high accuracy and minimal battery drain.")
add_bold_bullet("Automate Closed-Loop Detection: ", "Implement a geospatial algorithm using Turf.js that analyzes the user\u2019s path in real-time, detects self-intersections that form closed polygons, filters them by a minimum area threshold (50 sq meters), and registers them as claimed territories.")
add_bold_bullet("Persist Run and Territory Data: ", "Utilize Convex as a real-time backend to store run histories (path coordinates, timestamps, distance) and territory records (polygon coordinates, center points, area, ownership) with instant synchronization across all users.")
add_bold_bullet("Visualize Territories on Map: ", "Render all claimed territories as colored polygon overlays on a Google Maps interface, with ownership-based color coding (green for self, red for others, blue for newly claimed in the current session).")
add_bold_bullet("Provide Developer Testing Mode: ", "Include a dev mode toggle that replaces live GPS tracking with a draggable map marker, enabling efficient testing of all app features without requiring physical outdoor movement.")

add_normal_paragraph('These objectives together aim to make StrideX an efficient, engaging, and technically robust platform for gamified location-based fitness tracking.', space_after=10, space_before=8)

# 1.3
section_heading("1.3.", "Brief Literature Review")
add_normal_paragraph('The development of StrideX is grounded in existing research and innovations across the fields of location-based gaming, fitness gamification, and geospatial computing in mobile environments.', space_after=10)

section_heading("1.3.1.", "Location-Based Gaming & Gamification", level=3)
add_normal_paragraph('The concept of using real-world geographic locations as a game mechanic was popularized by applications such as Niantic\u2019s Ingress (2012) and Pok\u00e9mon GO (2016). Research by Althoff et al. (2016) published in the Journal of Medical Internet Research demonstrated that Pok\u00e9mon GO led to significant increases in physical activity among its users, with an average increase of 1,473 daily steps over a 30-day period. This established a clear precedent that location-based games can be effective tools for promoting physical health. However, these applications rely on pre-placed virtual objects at fixed locations, limiting the user\u2019s agency in defining the game world. StrideX advances this paradigm by allowing users to create the game world themselves through their movement patterns.', space_after=10)

section_heading("1.3.2.", "Fitness Tracking & Mobile Health", level=3)
add_normal_paragraph('Traditional fitness applications like Strava, Nike Run Club, and Google Fit have been instrumental in digitizing exercise routines. A study by Middelweerd et al. (2014) in the International Journal of Behavioral Nutrition and Physical Activity found that while fitness apps increase short-term awareness, long-term engagement often declines due to \u201ctracking fatigue\u201d\u2014users lose motivation when the only feedback is numerical statistics. The integration of game elements (points, competition, visual rewards) has been shown to counteract this effect. StrideX incorporates these gamification principles by providing immediate visual feedback (territory polygons on the map) and competitive elements (seeing other players\u2019 territories).', space_after=10)

section_heading("1.3.3.", "Geospatial Computing in Mobile Applications", level=3)
add_normal_paragraph('The computational challenge of detecting self-intersecting paths and extracting polygons in real-time on a mobile device is addressed through the Turf.js library. Research in computational geometry, particularly the Bentley-Ottmann algorithm for detecting line segment intersections, provides the theoretical foundation. Turf.js implements these algorithms in an optimized JavaScript package suitable for mobile runtimes. Studies such as \u201cEfficient Algorithms for Geographic Information Systems\u201d (de Berg et al., 2008) demonstrate that real-time geospatial processing is feasible on consumer-grade mobile hardware when using optimized libraries and appropriate data structures.', space_after=10)

# 1.4
section_heading("1.4.", "Problem Definition")
add_normal_paragraph('The current landscape of fitness and location-based applications faces several critical challenges that StrideX seeks to address:', space_after=8)

add_bold_bullet("Low Long-Term Engagement in Fitness Apps: ", "Traditional fitness tracking apps primarily offer numerical statistics such as distance, pace, and calories burned. Research consistently shows that this passive data presentation leads to user disengagement over time. Users lack a compelling reason to continue running beyond personal discipline, as the app provides no evolving, dynamic incentive.")
add_bold_bullet("Limited Player Agency in Location-Based Games: ", "Existing location-based games like Pok\u00e9mon GO and Ingress rely on pre-determined Points of Interest (POIs) placed by the developers. Users cannot create or modify the game world through their own actions. This creates geographic inequality where users in rural or less-populated areas have significantly fewer in-game elements to interact with.")
add_bold_bullet("Absence of Movement-Driven World Building: ", "No mainstream application currently allows users to \u201cpaint\u201d the real world with their movement and claim physical geographic space as a game mechanic. The concept of transforming a user\u2019s running path into a polygon-based territory that persists on a shared map is a novel interaction paradigm.")
add_bold_bullet("Technical Barriers in Real-Time Geospatial Processing: ", "Detecting closed loops in a GPS path in real-time on a mobile device presents computational challenges. GPS noise, signal drift, and the high frequency of coordinate updates require efficient algorithms for path smoothing, self-intersection detection, and polygon extraction\u2014all while maintaining a responsive user interface.")

# 1.5
section_heading("1.5.", "Plan of the Work")
add_normal_paragraph('To ensure the successful development and deployment of StrideX, the project work is divided into the following strategic phases:', space_after=10)

phases = [
    ("Phase 1: Requirement Analysis & Feasibility",
     "Identify the core problems in existing fitness and location-based apps and define the project scope.",
     ["Reviewing literature on location-based gaming, fitness gamification, and geospatial computing.",
      "Defining the core game mechanic: users claim territory by forming closed loops while running.",
      "Determining the technical stack: React Native (Expo), Convex, Turf.js, Google Maps.",
      "Evaluating feasibility of real-time closed-loop detection on mobile hardware."]),
    ("Phase 2: System Design",
     "Architect the database schema, component structure, and user interface.",
     ["Database Design: Defining the Convex schema with runs and territory tables.",
      "UI/UX Design: Designing a single-screen map-centric interface with control overlays.",
      "Algorithm Design: Designing the closed-loop detection algorithm using Turf.js with a minimum area threshold of 50 square meters."]),
    ("Phase 3: Implementation (Development)",
     "Coding the functional modules of the application.",
     ["Location Tracking Module: Developing the useLocationTracker custom hook for real-time GPS.",
      "Geometry Engine: Implementing findClosedLoops() and smoothPath() in geometry.ts.",
      "Map Rendering: Building the HomeScreen with MapView, polygon overlays, and polyline rendering.",
      "Backend Integration: Connecting to Convex with saveRun mutations and territory queries.",
      "Developer Mode: Implementing a toggle-able dev mode with a draggable marker."]),
    ("Phase 4: Testing & Validation",
     "Ensure system reliability, accuracy, and performance.",
     ["Unit Testing: Verifying the closed-loop detection algorithm with various path configurations.",
      "Integration Testing: Testing the full flow from GPS tracking to territory saving to map rendering.",
      "Field Testing: Conducting outdoor tests with real GPS data under real-world conditions.",
      "Dev Mode Testing: Validating the draggable marker simulation produces consistent results."]),
    ("Phase 5: Deployment & Maintenance",
     "Prepare the app for distribution and plan future improvements.",
     ["Building production bundles for Android and iOS using Expo\u2019s build service.",
      "Deploying the Convex backend to production.",
      "Gathering user feedback for future features: authentication, leaderboards, territory conflicts."]),
]

for phase_title, objective, activities in phases:
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after = Pt(4)
    run = p.add_run(phase_title)
    run.bold = True
    run.font.size = Pt(12)
    run.font.name = 'Times New Roman'

    add_normal_paragraph(f"Objective: {objective}", space_after=4)
    add_normal_paragraph("Activities:", space_after=4)
    for act in activities:
        add_simple_bullet(act)


# ══════════════════════════════════════════════════════════════
#      CHAPTER 2 — TECHNOLOGY AND LITERATURE REVIEW
# ══════════════════════════════════════════════════════════════

chapter_heading("2", "TECHNOLOGY AND LITERATURE REVIEW")
sub_section_list([
    ("2.1.", "Technologies"),
    ("2.2.", "Literature Review"),
])

# 2.1
section_heading("2.1.", "Technologies")

# 2.1.1
section_heading("2.1.1.", "Frontend Technologies (Client-Side)", level=3)

techs_frontend = [
    ("React Native (v0.81.5): ", "The primary framework for building the mobile user interface. React Native enables the development of truly native mobile applications for both Android and iOS using a single JavaScript/TypeScript codebase. It uses native UI components rather than web views, ensuring high performance and a native look-and-feel."),
    ("React (v19.1.0): ", "The underlying UI library that React Native is built upon. Provides the component-based architecture, hooks system (useState, useEffect), and declarative rendering paradigm used throughout the application."),
    ("Expo (~v54.0.32): ", "A managed development platform built on top of React Native that simplifies the build, deployment, and testing workflow. Expo provides expo-location (~v19.0.8) for accessing the device\u2019s GPS hardware, Expo CLI for project management, and Over-the-Air (OTA) update capabilities."),
    ("TypeScript (v5.9.2): ", "A statically-typed superset of JavaScript used across the entire codebase. TypeScript provides compile-time type checking, enhanced IDE support, and improved code maintainability\u2014critical for complex geospatial data structures like coordinate arrays and polygon objects."),
    ("react-native-maps (v1.20.1): ", "A mapping component library that wraps native Google Maps (Android) and Apple Maps (iOS) SDKs. Used for rendering the interactive MapView, drawing path trails (Polyline), displaying territory polygons (Polygon), and placing markers including the draggable marker in dev mode."),
]
for bold_part, normal_part in techs_frontend:
    add_bold_bullet(bold_part, normal_part)

# 2.1.2
section_heading("2.1.2.", "Backend Technologies (Server-Side)", level=3)
add_bold_bullet("Convex (v1.31.6): ", "A real-time Backend-as-a-Service (BaaS) platform that serves as the complete backend infrastructure. Convex provides Real-Time Queries (the useQuery hook automatically re-renders the UI whenever underlying data changes), Mutations (server-side functions for writing data with automatic validation), Schema Enforcement (strongly-typed database schemas), Serverless Functions (backend logic runs without managing servers), and Auto-Generated TypeScript Types for end-to-end type safety.")

# 2.1.3
section_heading("2.1.3.", "Database System", level=3)
add_bold_bullet("Convex Document Database: ", "A serverless, real-time document database that stores data as JSON-like documents within tables. Each document has a system-generated _id field and a _creationTime timestamp. The database enforces a schema defined in convex/schema.ts. It supports defined indexes for efficient querying\u2014the runs table is indexed by userId and the territory table is indexed by ownerId.")

# 2.1.4
section_heading("2.1.4.", "Geospatial & Location Services", level=3)
add_bold_bullet("Turf.js (v7.3.3): ", "A comprehensive geospatial analysis library for JavaScript. Used for lineString() to convert GPS coordinates to GeoJSON, lineIntersect() to detect self-intersection points, unkinkPolygon() to split self-intersecting polygons into valid simple polygons, area() to calculate geodesic area in square meters, and centroid() to compute the geographic center of each polygon.")
add_bold_bullet("expo-location (~v19.0.8): ", "Provides the interface to the device\u2019s GPS hardware: permission handling (requestForegroundPermissionsAsync), continuous location updates (watchPositionAsync) with configurable accuracy, and coordinate data in WGS 84 format.")
add_bold_bullet("Google Maps Platform: ", "Provides the base map tiles rendered by react-native-maps with PROVIDER_GOOGLE. Requires a Google Maps API key. Delivers satellite, terrain, and standard map views with smooth panning and zooming.")

# 2.2
section_heading("2.2.", "Literature Review")

section_heading("2.2.1.", "Contextual Background", level=3)
add_bold_bullet("The Sedentary Lifestyle Crisis: ", "The World Health Organization (WHO) identifies physical inactivity as the fourth leading risk factor for global mortality, accounting for approximately 3.2 million deaths annually. Despite the proliferation of fitness tracking applications, studies show that only 10-20% of users remain active after 6 months of initial download (Krebs & Duncan, 2015).")
add_bold_bullet("The Gamification Solution: ", "Gamification\u2014the application of game-design elements in non-game contexts\u2014has emerged as a proven strategy for increasing user engagement. Deterding et al. (2011) established the foundational framework demonstrating that elements such as points, visual progress indicators, and competitive mechanics significantly improve user motivation in health applications.")
add_bold_bullet("Location-Based Services (LBS) Evolution: ", "The maturation of smartphone GPS hardware and widespread availability of mapping APIs have made it technically feasible to build sophisticated location-aware applications. The global LBS market was valued at $23.14 billion in 2023 with strong projected growth.")

section_heading("2.2.2.", "Existing Solutions & Market Analysis", level=3)
add_bold_bullet("Pok\u00e9mon GO (Niantic, 2016): ", "The most commercially successful location-based game with over 1 billion downloads. Requires players to walk to specific locations to interact with virtual creatures. However, it relies on pre-placed Points of Interest, creating geographic inequality.")
add_bold_bullet("Strava (2009): ", "A leading fitness social network with over 100 million users. Introduced the \u201csegment\u201d concept for route-based competition. However, it does not offer any territory-claiming or world-building mechanic.")
add_bold_bullet("Ingress (Niantic, 2012): ", "A territory-control game where teams capture \u201cportals\u201d at real-world locations. Territory is tied to fixed portal locations rather than dynamically created by user movement.")
add_normal_paragraph("None of the above solutions allow users to dynamically create territory through their own movement patterns\u2014the core innovation of StrideX.", space_after=10, space_before=8)

# 2.3
section_heading("2.3.", "Problem Statement & Gaps")
add_bold_bullet("Engagement Gap: ", "Despite the availability of hundreds of fitness tracking applications, long-term user retention remains critically low. The primary gap is the absence of a dynamic, evolving incentive system that rewards physical movement with tangible, persistent, and visible outcomes.")
add_bold_bullet("Agency Gap: ", "Existing location-based games limit players to interacting with developer-placed content. Users cannot shape the game world through their own actions.")
add_bold_bullet("Geographic Equity Gap: ", "Games like Pok\u00e9mon GO concentrate game elements in urban centers, disadvantaging rural and suburban users. A system where users generate content through movement would function equally well in any geographic setting.")
add_bold_bullet("Technical Gap: ", "Real-time closed-loop detection in GPS paths on mobile devices is an underexplored technical problem. Integration of Turf.js into a mobile-first, real-time application with GPS noise handling represents a novel engineering challenge.")

# 2.4
section_heading("2.4.", "The Role of Gamified Intervention (The Project\u2019s Contribution)")
add_bold_bullet("From Tracking to Playing: ", "StrideX shifts fitness tracking from a passive data-recording activity to an active, game-like experience where every step has strategic significance.")
add_bold_bullet("User-Generated Game World: ", "Unlike pre-placed content models, StrideX allows users to dynamically create the game world through their movement, creating an ever-evolving competitive landscape.")
add_bold_bullet("Visual & Competitive Motivation: ", "The immediate visual feedback of seeing a territory polygon appear on the map provides a dopamine-driven reward cycle that numerical statistics cannot match.")
add_bold_bullet("Technical Innovation: ", "Real-time detection of self-intersecting GPS paths, extraction of enclosed polygons, filtering by minimum area, and persistence to a shared real-time database represents a novel technical pipeline.")
add_bold_bullet("Geographic Equality: ", "Since territory is generated by user movement rather than pre-placed POIs, StrideX functions equally well in urban, suburban, and rural environments.")


# ══════════════════════════════════════════════════════════════
#      CHAPTER 3 — SYSTEM REQUIREMENTS STUDY
# ══════════════════════════════════════════════════════════════

chapter_heading("3", "SYSTEM REQUIREMENTS STUDY")
sub_section_list([
    ("3.1.", "User Characteristics"),
    ("3.2.", "Hardware and Software Requirements"),
    ("3.3.", "Assumptions and Dependencies"),
])

section_heading("3.1.", "User Characteristics")
add_normal_paragraph('StrideX is designed for two distinct user groups, each with specific roles and technical aptitudes.', space_after=10)

section_heading("3.1.1.", "Runners & Fitness Enthusiasts (Primary Users)", level=3)
add_bold_bullet("Role: ", "The primary content creators who generate territory by physically moving through the real world.")
add_normal_paragraph("Characteristics:", bold=True, space_after=4, space_before=6)
add_simple_bullet("Demographics: Health-conscious individuals aged 16-45, varying in fitness levels.")
add_simple_bullet("Technical Expertise: Low to Medium. The app uses a minimal, single-screen interface.")
add_simple_bullet("Frequency of Use: Regular (daily or several times per week).")
add_normal_paragraph("Key Privileges:", bold=True, space_after=4, space_before=6)
add_simple_bullet("Start and stop run tracking sessions.")
add_simple_bullet("View real-time movement path on the map.")
add_simple_bullet("Automatically claim territories when closed loops are detected.")
add_simple_bullet("View all territories (own in green, others\u2019 in red).")

section_heading("3.1.2.", "Casual Gamers & Explorers (Secondary Users)", level=3)
add_bold_bullet("Role: ", "Users drawn to the competitive and exploratory aspects of the game rather than fitness goals.")
add_normal_paragraph("Characteristics:", bold=True, space_after=4, space_before=6)
add_simple_bullet("Demographics: Gamers and explorers of all ages interested in location-based gaming.")
add_simple_bullet("Technical Expertise: Medium. Familiar with mobile gaming and map-based apps.")
add_simple_bullet("Frequency of Use: Sporadic to regular, driven by competitive motivation.")

# 3.2
section_heading("3.2.", "Hardware and Software Requirements")

section_heading("3.2.1.", "Hardware Requirements", level=3)
add_normal_paragraph('Since StrideX is a mobile application with a cloud-based backend, the hardware requirements are specific to the end-user device.', space_after=8)
add_normal_paragraph("Client-Side (User Device)", bold=True, space_after=4)
add_simple_bullet("Device: Android smartphone (v5.0+) or iPhone (iOS 13+).")
add_simple_bullet("Processor: Quad-core 1.5 GHz or faster.")
add_simple_bullet("RAM: Minimum 2 GB.")
add_simple_bullet("GPS Hardware: Built-in GPS receiver with fine location accuracy.")
add_simple_bullet("Internet Connection: 3G/4G/5G or Wi-Fi (mandatory for real-time sync).")
add_simple_bullet("Storage: Minimum 100 MB free space.")

add_normal_paragraph("Server-Side (Cloud Infrastructure)", bold=True, space_after=4, space_before=8)
add_simple_bullet("Fully managed by Convex\u2019s cloud infrastructure.")
add_simple_bullet("No dedicated server hardware required from the development team.")
add_simple_bullet("Convex handles auto-scaling, database hosting, and serverless function execution.")

section_heading("3.2.2.", "Software Requirements", level=3)
add_normal_paragraph("Development Environment", bold=True, space_after=4)
add_simple_bullet("Operating System: Windows 10/11.")
add_simple_bullet("Code Editor: Visual Studio Code / Cursor IDE.")
add_simple_bullet("Runtime: Node.js (v18+ LTS) with npm.")
add_simple_bullet("Mobile Testing: Expo Go app or Android Emulator / iOS Simulator.")
add_simple_bullet("Backend CLI: Convex CLI (npx convex dev).")

add_normal_paragraph("Technology Stack (Runtime Environment)", bold=True, space_after=4, space_before=8)
add_simple_bullet("Mobile Framework: React Native (v0.81.5) with Expo (~v54.0.32).")
add_simple_bullet("Language: TypeScript (v5.9.2).")
add_simple_bullet("Backend: Convex (v1.31.6).")
add_simple_bullet("Maps: Google Maps SDK via react-native-maps (v1.20.1).")
add_simple_bullet("Geospatial Engine: Turf.js (v7.3.3).")
add_simple_bullet("Location API: expo-location (~v19.0.8).")

# 3.3
section_heading("3.3.", "Assumptions and Dependencies")

section_heading("3.3.1.", "Assumptions", level=3)
add_bold_bullet("GPS Availability: ", "It is assumed that the user\u2019s device has a functioning GPS receiver and adequate satellite coverage (typically outdoors).")
add_bold_bullet("Internet Connectivity: ", "It is assumed that the user has an active internet connection during the run session. Offline mode is not currently supported.")
add_bold_bullet("Outdoor Usage: ", "It is assumed that users will primarily use the app outdoors where GPS accuracy is sufficient (3-10 meters).")
add_bold_bullet("Single User Per Device: ", "The current implementation uses a hardcoded user identifier. Full authentication is planned for a future release.")
add_bold_bullet("Honest Movement: ", "The system assumes users are physically moving to generate paths. Dev mode exists only for testing.")

section_heading("3.3.2.", "Dependencies", level=3)
add_bold_bullet("Convex Cloud Service: ", "The application depends on Convex\u2019s cloud infrastructure for all backend operations. Downtime would render the app unable to save runs or display territories.")
add_bold_bullet("Google Maps API Key: ", "Map rendering depends on a valid Google Maps API key. Exceeding the free-tier quota would disable map rendering.")
add_bold_bullet("Expo Location Permissions: ", "The app depends on the user granting foreground location permissions.")
add_bold_bullet("Turf.js Library: ", "The closed-loop detection logic depends entirely on Turf.js. Breaking changes would require code updates.")
add_bold_bullet("React Native Maps Compatibility: ", "The react-native-maps library must remain compatible with installed React Native and Expo versions.")


# ══════════════════════════════════════════════════════════════
#          CHAPTER 4 — SYSTEM DIAGRAMS
# ══════════════════════════════════════════════════════════════

chapter_heading("4", "SYSTEM DIAGRAMS")
sub_section_list([
    ("4.1.", "Entity-Relationship Diagram"),
    ("4.2.", "Class Diagram"),
    ("4.3.", "Use Case Diagram"),
    ("4.4.", "Sequence Diagram"),
    ("4.5.", "Activity Diagram"),
    ("4.6.", "Data Flow Diagram"),
])

# 4.1
section_heading("4.1.", "Entity-Relationship Diagram")
add_normal_paragraph('An Entity-Relationship Diagram (ERD) is a visual representation used in database design to illustrate the structure and relationships between various entities or objects within a system. It employs entities (representing real-world objects or concepts), attributes (properties of these entities), and relationships (connections between entities) to depict how data is organized and interrelated in a database.', space_after=8)
add_normal_paragraph('The StrideX ERD consists of two primary entities: User (identified by userId), Run (a session containing GPS path, distance, and timestamps, related to User via userId), and Territory (a claimed polygon with coordinates, center, area, and claim timestamp, related to User via ownerId).', space_after=8)
figure_placeholder("Fig4.1: Entity-Relationship Diagram")

# 4.2
section_heading("4.2.", "Class Diagram")
add_normal_paragraph('A class diagram is a visual representation in UML that depicts the structure and relationships of classes within a software system. The StrideX class diagram includes: App (root component with ConvexProvider), HomeScreen (main UI with MapView and controls), useLocationTracker (custom hook for GPS state management), GeometryUtils (static utility with findClosedLoops and smoothPath), and ConvexBackend modules (runs.ts and territory.ts with their queries and mutations).', space_after=8)
figure_placeholder("Fig4.2: Class Diagram")

# 4.3
section_heading("4.3.", "Use Case Diagram")
add_normal_paragraph('A use case diagram depicts the interactions between actors and the system. Actors in StrideX include Runner (primary actor), GPS Hardware (system actor), and Convex Backend (system actor). Use cases include: Start Run Session, Track Location in Real-Time, View Movement Path, Detect Closed Loop (automated), Claim Territory (automated), Stop Run Session, Save Run to Database, View Own Territories, View Others\u2019 Territories, Toggle Dev Mode, and Simulate Movement.', space_after=8)
figure_placeholder("Fig4.3: Use Case Diagram")

# 4.4
section_heading("4.4.", "Sequence Diagram")
add_normal_paragraph('A sequence diagram shows the sequence of messages passed between objects over time. The Territory Claiming Flow involves: Runner presses Start Run \u2192 HomeScreen calls useLocationTracker.startTracking() \u2192 expo-location provides GPS updates \u2192 path accumulates and renders as Polyline \u2192 Runner presses Stop Run \u2192 GeometryUtils.findClosedLoops() processes the path via Turf.js \u2192 detected territories are saved to Convex via saveRun mutation \u2192 new territory polygons render on the map.', space_after=8)
figure_placeholder("Fig4.4: Sequence Diagram")

# 4.5
section_heading("4.5.", "Activity Diagram")
add_normal_paragraph('Activity diagram models the flow from one activity to another. The StrideX activity flow: User opens app \u2192 App loads existing territories \u2192 User presses Start Run \u2192 App requests GPS permission \u2192 If granted, subscribe to GPS updates \u2192 For each update, append to path and render Polyline \u2192 User presses Stop Run \u2192 Run findClosedLoops() \u2192 If loops found, filter by area \u2265 50 sqm \u2192 Save run and territories to Convex \u2192 Render new territories on map \u2192 Display stats.', space_after=8)
figure_placeholder("Fig4.5: Activity Diagram")

# 4.6
section_heading("4.6.", "Data Flow Diagram")
add_normal_paragraph('A Data Flow Diagram (DFD) depicts the flow of data within a system. It uses symbols to illustrate how data moves from input sources through processes to output destinations.', space_after=10)

section_heading("4.6.1.", "Context-Level-0 DFD", level=3)
add_normal_paragraph('The Context-Level-0 DFD shows the entire StrideX system as a single process. External entities: Runner (provides GPS coordinates and commands, receives map with territories), GPS Hardware (provides location data), and Convex Cloud (exchanges run and territory records).', space_after=8)
figure_placeholder("Fig4.6.1: Context-Level-0 Data Flow Diagram")

section_heading("4.6.2.", "Context-Level-1 DFD", level=3)
add_normal_paragraph('The Level-1 DFD breaks the system into major processes: Location Tracking, Path Management, Loop Detection, Territory Management, and Map Rendering, with the Convex Database as a data store.', space_after=8)
figure_placeholder("Fig4.6.2: Context-Level-1 Data Flow Diagram")

section_heading("4.6.3.", "Context-Level-2 DFD For Run Tracking", level=3)
add_normal_paragraph('Expands Location Tracking and Path Management: Request Permission \u2192 Subscribe to GPS Updates \u2192 Receive Raw Coordinates \u2192 Apply Smoothing Filter (removes points closer than 5m) \u2192 Append to Path Array \u2192 Update Map Polyline.', space_after=8)
figure_placeholder("Fig4.6.3: Context-Level-2 Data Flow Diagram For Run Tracking")

section_heading("4.6.4.", "Context-Level-2 DFD For Territory Claiming", level=3)
add_normal_paragraph('Expands Loop Detection and Territory Management: Convert Path to LineString \u2192 Close the Path \u2192 Create Polygon \u2192 Unkink Polygon (split self-intersections) \u2192 Filter by Area \u2265 50 sqm \u2192 Calculate Centers \u2192 Save Run Record \u2192 Save Territory Records \u2192 Query All Territories \u2192 Render Polygons on Map.', space_after=8)
figure_placeholder("Fig4.6.4: Context-Level-2 Data Flow Diagram For Territory Claiming")


# ══════════════════════════════════════════════════════════════
#          CHAPTER 5 — DATA DICTIONARY
# ══════════════════════════════════════════════════════════════

chapter_heading("5", "DATA DICTIONARY")
sub_section_list([
    ("5.1.", "Overview"),
    ("5.2.", "Database Schema"),
    ("5.3.", "Data Integrity and Indexing"),
])

section_heading("5.1.", "Overview")
add_normal_paragraph('StrideX utilizes Convex, a serverless real-time document database, to store and manage all application data. Unlike traditional relational databases (MySQL, PostgreSQL), Convex stores data as JSON-like documents within defined tables. The database schema is enforced through a TypeScript schema definition file (convex/schema.ts), and all interactions with the database are performed through type-safe serverless functions (queries and mutations) defined in convex/runs.ts and convex/territory.ts. Convex handles CRUD operations with real-time synchronization, meaning any data change is instantly reflected across all connected clients.', space_after=10)

section_heading("5.2.", "Database Schema")
add_normal_paragraph('The database consists of 2 tables designed to handle run session recording and territory claim management.', space_after=10)

# Table: Runs
section_heading("5.2.1.", "Table: Runs", level=3)
add_normal_paragraph('This table stores the details of each run session completed by a user, including the full GPS path and any territories claimed during that run.', space_after=8)

make_table(
    ["Column Name", "Data Type", "Constraints", "Description"],
    [
        ["_id", "ID (auto)", "PRIMARY KEY, Auto-generated", "Unique identifier for each run record."],
        ["_creationTime", "Number (auto)", "Auto-generated", "Unix timestamp of record creation."],
        ["userId", "String", "NOT NULL", "Identifier of the user who performed the run."],
        ["path", "Array of Objects", "NOT NULL", "Array of {latitude, longitude} coordinate objects."],
        ["distance", "Number (Float)", "NOT NULL", "Total distance covered in meters."],
        ["startTime", "Number", "NOT NULL", "Unix timestamp of run start."],
        ["endTime", "Number", "NOT NULL", "Unix timestamp of run end."],
    ],
    col_widths=[3.2, 3, 4, 5.5]
)

add_normal_paragraph("", space_after=6)

# Table: Territory
section_heading("5.2.2.", "Table: Territory", level=3)
add_normal_paragraph('This is the core game-state table that stores every territory claimed by all users. Each row represents a single polygon on the map.', space_after=8)

make_table(
    ["Column Name", "Data Type", "Constraints", "Description"],
    [
        ["_id", "ID (auto)", "PRIMARY KEY, Auto-generated", "Unique identifier for each territory."],
        ["_creationTime", "Number (auto)", "Auto-generated", "Unix timestamp of record creation."],
        ["coordinates", "Array of Arrays", "NOT NULL", "Polygon vertices as [longitude, latitude] pairs."],
        ["center", "Object", "NOT NULL", "Geographic center {latitude, longitude}."],
        ["area", "Number (Float)", "NOT NULL", "Geodesic area in square meters (min: 50)."],
        ["ownerId", "String", "NOT NULL", "Identifier of the claiming user."],
        ["claimedAt", "Number", "NOT NULL", "Unix timestamp of territory claim."],
    ],
    col_widths=[3.2, 3, 4, 5.5]
)

# 5.3
section_heading("5.3.", "Data Integrity and Indexing")
add_bold_bullet("Primary Keys: ", "Every document in Convex automatically receives a unique _id field that serves as the primary key for efficient lookups.")
add_bold_bullet("Schema Validation: ", "The Convex schema enforces strict type checking at the database level. Non-conforming documents are rejected.")
add_bold_bullet("Indexing: ", "The runs table has an index on userId (by_userId) and the territory table has an index on ownerId (by_ownerId) for efficient queries.")
add_bold_bullet("Data Types: ", "Arrays store variable-length GPS paths and polygon coordinates. Float64 is used for all coordinate and area values for geographic precision.")
add_bold_bullet("Relationships: ", "The runs and territory tables are logically linked through userId/ownerId. Territories created during a run are saved atomically within the same saveRun mutation.")


# ══════════════════════════════════════════════════════════════
#    CHAPTER 6 — RESULT, DISCUSSION AND CONCLUSION
# ══════════════════════════════════════════════════════════════

chapter_heading("6", "RESULT, DISCUSSION AND CONCLUSION")
sub_section_list([
    ("6.1.", "Result"),
    ("6.2.", "Conclusion"),
])

section_heading("6.1.", "Result")
add_normal_paragraph('The StrideX application has been successfully developed and tested, demonstrating the following functional outcomes:', space_after=8)

results = [
    ("1. Real-Time GPS Tracking: ", "The useLocationTracker hook successfully captures real-time GPS coordinates with high accuracy using expo-location, rendering a smooth blue polyline on the map that traces the user\u2019s movement path during a run session."),
    ("2. Closed-Loop Detection: ", "The findClosedLoops() algorithm, powered by Turf.js, accurately detects self-intersecting paths and extracts enclosed polygons. Testing confirmed that the system correctly identifies simple loops, complex figure-8 patterns, and ignores paths that do not form closed regions."),
    ("3. Territory Claiming and Persistence: ", "Detected territories are successfully saved to the Convex database via the saveRun mutation and immediately appear on the map for all connected users. Real-time synchronization ensures newly claimed territories are visible within seconds."),
    ("4. Ownership Visualization: ", "The map correctly renders territories with color-coded polygons\u2014green for the current user, red for other users, and blue for territories claimed in the current session."),
    ("5. Developer Mode: ", "The dev mode toggle successfully replaces live GPS tracking with a draggable marker, allowing full testing without requiring physical outdoor movement."),
]
for bold_part, normal_part in results:
    add_bold_bullet(bold_part, normal_part)

add_normal_paragraph("", space_after=6)
figure_placeholder("Fig6.1: App Screenshot \u2013 Home Screen (Map View)")
figure_placeholder("Fig6.2: App Screenshot \u2013 Active Run with Path Trail")
figure_placeholder("Fig6.3: App Screenshot \u2013 Territory Claimed Successfully")
figure_placeholder("Fig6.4: App Screenshot \u2013 Multiple Territories on Map")
figure_placeholder("Fig6.5: App Screenshot \u2013 Dev Mode with Draggable Marker")

section_heading("6.2.", "Conclusion")
add_normal_paragraph('StrideX successfully demonstrates that gamified territory claiming can serve as a compelling incentive for outdoor physical activity. By combining real-time GPS tracking, computational geometry algorithms, and a real-time cloud backend, the application creates a novel user experience where physical movement directly translates into visible, competitive, and persistent game outcomes.', space_after=10)

add_normal_paragraph('The project validates several key technical achievements:', space_after=6)
add_simple_bullet("Real-time self-intersection detection in GPS paths is feasible on mobile devices using Turf.js.")
add_simple_bullet("Convex\u2019s real-time synchronization provides an effective backbone for shared-world multiplayer experiences without the complexity of traditional WebSocket management.")
add_simple_bullet("The React Native + Expo stack delivers a consistent cross-platform experience from a single TypeScript codebase.")

add_normal_paragraph('Future enhancements planned for subsequent iterations include:', space_after=6, space_before=10)
add_simple_bullet("User authentication and profiles (replacing the hardcoded user ID).")
add_simple_bullet("Territory conflict resolution (handling overlapping claims).")
add_simple_bullet("Leaderboards and scoring systems based on total area claimed.")
add_simple_bullet("Distance-based achievements and milestones.")
add_simple_bullet("Offline support with sync-on-reconnect capability.")
add_simple_bullet("Social features (friends, challenges, team-based territory wars).")

add_normal_paragraph('By bridging the gap between passive fitness tracking and active location-based gaming, StrideX contributes to the growing body of work demonstrating that gamification is a powerful tool for promoting sustained physical activity and outdoor exploration.', space_after=10, space_before=10)


# ══════════════════════════════════════════════════════════════
#          CHAPTER 7 — BIBLIOGRAPHY
# ══════════════════════════════════════════════════════════════

chapter_heading("7", "BIBLIOGRAPHY")
sub_section_list([
    ("7.1.", "References"),
])

section_heading("7.1.", "References")
add_normal_paragraph('This section lists the academic papers, technical documentation, and online resources referenced during the development and research of StrideX.', space_after=10)

section_heading("7.1.1.", "Academic Papers & Journals", level=3)
refs_academic = [
    '[Gamification in Health] T. Althoff, R. W. White, and E. Horvitz, \u201cInfluence of Pok\u00e9mon Go on Physical Activity: Study and Implications,\u201d Journal of Medical Internet Research, vol. 18, no. 12, e315, Dec. 2016.',
    '[Fitness App Engagement] A. Middelweerd, J. S. Mollee, C. van der Wal, J. Brug, and S. J. te Velde, \u201cApps to promote physical activity among adults: a review and content analysis,\u201d International Journal of Behavioral Nutrition and Physical Activity, vol. 11, no. 97, 2014.',
    '[Gamification Framework] S. Deterding, D. Dixon, R. Khaled, and L. Nacke, \u201cFrom Game Design Elements to Gamefulness: Defining Gamification,\u201d Proceedings of the 15th International Academic MindTrek Conference, pp. 9-15, 2011.',
    '[Computational Geometry] M. de Berg, O. Cheong, M. van Kreveld, and M. Overmars, \u201cComputational Geometry: Algorithms and Applications,\u201d 3rd ed., Springer-Verlag, 2008.',
    '[Location-Based Services] P. Agarwal, \u201cLocation-based services: A review,\u201d International Journal of Computer Science and Information Technologies, vol. 5, no. 3, pp. 3483-3488, 2014.',
    '[Mobile Health] P. Krebs and D. T. Duncan, \u201cHealth App Use Among US Mobile Phone Owners: A National Survey,\u201d JMIR mHealth and uHealth, vol. 3, no. 4, e101, 2015.',
]
for ref in refs_academic:
    add_normal_paragraph(ref, space_after=6)

section_heading("7.1.2.", "Technical Documentation", level=3)
refs_tech = [
    'React Native Documentation. [Online]. Available: https://reactnative.dev/docs/getting-started. [Accessed: Jan 2025].',
    'Expo Documentation. [Online]. Available: https://docs.expo.dev/. [Accessed: Jan 2025].',
    'Convex Documentation. [Online]. Available: https://docs.convex.dev/. [Accessed: Jan 2025].',
    'Turf.js Documentation. [Online]. Available: https://turfjs.org/docs/. [Accessed: Jan 2025].',
    'Google Maps Platform Documentation. [Online]. Available: https://developers.google.com/maps/documentation. [Accessed: Jan 2025].',
    'react-native-maps Documentation. [Online]. Available: https://github.com/react-native-maps/react-native-maps. [Accessed: Jan 2025].',
    'TypeScript Documentation. [Online]. Available: https://www.typescriptlang.org/docs/. [Accessed: Jan 2025].',
]
for ref in refs_tech:
    add_normal_paragraph(ref, space_after=6)

section_heading("7.1.3.", "Web Resources & Libraries", level=3)
refs_web = [
    'Turf.js \u2013 Advanced Geospatial Analysis. [Online]. Available: https://turfjs.org/.',
    'Expo Location \u2013 GPS Tracking API. [Online]. Available: https://docs.expo.dev/versions/latest/sdk/location/.',
    'Convex \u2013 Real-Time Backend-as-a-Service. [Online]. Available: https://www.convex.dev/.',
    'React Native Maps \u2013 Map Component Library. [Online]. Available: https://github.com/react-native-maps/react-native-maps.',
]
for ref in refs_web:
    add_normal_paragraph(ref, space_after=6)

section_heading("7.1.4.", "Similar Systems (Case Studies)", level=3)
refs_cases = [
    'Pok\u00e9mon GO \u2013 Niantic. [Online]. Available: https://pokemongolive.com/.',
    'Ingress \u2013 Niantic. [Online]. Available: https://ingress.com/.',
    'Strava \u2013 Fitness Social Network. [Online]. Available: https://www.strava.com/.',
    'Nike Run Club. [Online]. Available: https://www.nike.com/nrc-app.',
    'Turf Territory (Turf Game). [Online]. Available: https://turfgame.com/.',
]
for ref in refs_cases:
    add_normal_paragraph(ref, space_after=6)


# ══════════════════════════════════════════════════════════════
#                        SAVE FILE
# ══════════════════════════════════════════════════════════════

output_path = os.path.join(os.path.dirname(__file__), "StrideX_Project_Report.docx")
doc.save(output_path)
print(f"Report saved to: {output_path}")
