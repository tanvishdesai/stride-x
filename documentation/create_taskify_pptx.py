"""
Generate Taskify Project Presentation PPTX
Same style as StrideX presentation: dark theme, cyan accents, 10 slides
"""

from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.oxml.ns import qn

# Constants - matching StrideX style
SLIDE_WIDTH = 9144000   # ~10 inches
SLIDE_HEIGHT = 5143500  # ~5.63 inches

# Colors
BG_COLOR = RGBColor(0x0F, 0x17, 0x2A)       # Dark navy background
ACCENT_CYAN = RGBColor(0x38, 0xBD, 0xF8)    # Cyan accent
TEXT_LIGHT = RGBColor(0xCB, 0xD5, 0xE1)      # Light text
TEXT_DIM = RGBColor(0x94, 0xA3, 0xB8)        # Dimmer text
CARD_BG = RGBColor(0x1E, 0x29, 0x3B)         # Card background
RED_COLOR = RGBColor(0xEF, 0x44, 0x44)       # Red accent
GREEN_COLOR = RGBColor(0x22, 0xC5, 0x5E)     # Green accent
YELLOW_COLOR = RGBColor(0xFA, 0xCC, 0x15)    # Yellow accent
PURPLE_COLOR = RGBColor(0xA7, 0x8B, 0xFA)    # Purple accent

FONT_NAME = "Arial"

def set_slide_bg(slide, color=BG_COLOR):
    """Set slide background to solid color."""
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = color

def add_text_box(slide, left, top, width, height, text, font_size=12,
                 bold=False, color=TEXT_LIGHT, alignment=PP_ALIGN.LEFT,
                 font_name=FONT_NAME):
    """Add a simple text box to a slide."""
    from pptx.util import Pt
    txBox = slide.shapes.add_textbox(Emu(left), Emu(top), Emu(width), Emu(height))
    tf = txBox.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.alignment = alignment
    run = p.add_run()
    run.text = text
    run.font.name = font_name
    run.font.size = Pt(font_size)
    run.font.bold = bold
    run.font.color.rgb = color
    return txBox, tf

def add_rich_text_box(slide, left, top, width, height):
    """Add a text box and return text_frame for rich formatting."""
    txBox = slide.shapes.add_textbox(Emu(left), Emu(top), Emu(width), Emu(height))
    tf = txBox.text_frame
    tf.word_wrap = True
    return txBox, tf

def add_paragraph(tf, text, font_size=12, bold=False, color=TEXT_LIGHT, 
                  alignment=PP_ALIGN.LEFT, space_before=0, space_after=0):
    """Add a paragraph to a text frame."""
    p = tf.add_paragraph()
    p.alignment = alignment
    p.space_before = Pt(space_before)
    p.space_after = Pt(space_after)
    run = p.add_run()
    run.text = text
    run.font.name = FONT_NAME
    run.font.size = Pt(font_size)
    run.font.bold = bold
    run.font.color.rgb = color
    return p

def add_rich_paragraph(tf, parts, alignment=PP_ALIGN.LEFT, space_before=0, space_after=0):
    """Add paragraph with mixed formatting. parts = [(text, size, bold, color), ...]"""
    p = tf.add_paragraph()
    p.alignment = alignment
    p.space_before = Pt(space_before)
    p.space_after = Pt(space_after)
    for text, size, bold, color in parts:
        run = p.add_run()
        run.text = text
        run.font.name = FONT_NAME
        run.font.size = Pt(size)
        run.font.bold = bold
        run.font.color.rgb = color
    return p

def add_bullet_point(tf, text, font_size=12, bold_prefix="", color=TEXT_LIGHT, space_before=2):
    """Add a bullet point with optional bold prefix."""
    p = tf.add_paragraph()
    p.alignment = PP_ALIGN.LEFT
    p.space_before = Pt(space_before)
    
    if bold_prefix:
        run = p.add_run()
        run.text = bold_prefix
        run.font.name = FONT_NAME
        run.font.size = Pt(font_size)
        run.font.bold = True
        run.font.color.rgb = color
        
        run2 = p.add_run()
        run2.text = text
        run2.font.name = FONT_NAME
        run2.font.size = Pt(font_size)
        run2.font.bold = False
        run2.font.color.rgb = color
    else:
        run = p.add_run()
        run.text = "• " + text
        run.font.name = FONT_NAME
        run.font.size = Pt(font_size)
        run.font.bold = False
        run.font.color.rgb = color
    return p

def add_card(slide, left, top, width, height, bg_color=CARD_BG):
    """Add a colored rectangle card."""
    from pptx.enum.shapes import MSO_SHAPE
    shape = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE, Emu(left), Emu(top), Emu(width), Emu(height)
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = bg_color
    shape.line.fill.background()  # No border
    # Adjust corner radius
    shape.adjustments[0] = 0.05
    return shape

# Create presentation
prs = Presentation()
prs.slide_width = SLIDE_WIDTH
prs.slide_height = SLIDE_HEIGHT

# ============================================================
# SLIDE 1: Title Slide
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])  # Blank layout
set_slide_bg(slide)

# Title
add_text_box(slide, 914400, 800000, 7315200, 914400,
             "Taskify", font_size=36, bold=True, color=ACCENT_CYAN,
             alignment=PP_ALIGN.CENTER)

# Subtitle
add_text_box(slide, 914400, 1600000, 7315200, 600000,
             "Task Management System", font_size=18, bold=False, color=TEXT_LIGHT,
             alignment=PP_ALIGN.CENTER)

# Description
add_text_box(slide, 914400, 2100000, 7315200, 500000,
             "An AI-Powered Real-Time Collaborative Task Management Platform",
             font_size=13.5, bold=False, color=TEXT_DIM,
             alignment=PP_ALIGN.CENTER)

# Presented by
txBox, tf = add_rich_text_box(slide, 914400, 2900000, 7315200, 400000)
tf.paragraphs[0].alignment = PP_ALIGN.CENTER
add_rich_paragraph(tf, [
    ("Presented by:", 12, True, TEXT_LIGHT),
    (" 22BEIT30034  22BEIT30012  22BEIT30013", 12, False, TEXT_LIGHT)
], alignment=PP_ALIGN.CENTER)

# Guide
add_text_box(slide, 914400, 3400000, 7315200, 350000,
             "Guide: Prof. [Guide Name]", font_size=10.5, bold=False, color=TEXT_DIM,
             alignment=PP_ALIGN.CENTER)

# Department
add_text_box(slide, 914400, 3800000, 7315200, 350000,
             "Department of Information Technology, LDRP ITR, Gandhinagar • AY 2025-26",
             font_size=10.5, bold=False, color=TEXT_DIM,
             alignment=PP_ALIGN.CENTER)


# ============================================================
# SLIDE 2: Introduction & Problem Statement
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide)

add_text_box(slide, 457200, 300000, 8229600, 700000,
             "Introduction & Problem Statement", font_size=27, bold=True, color=ACCENT_CYAN)

# What is Taskify?
add_text_box(slide, 457200, 1000000, 8229600, 400000,
             "What is Taskify?", font_size=13.5, bold=False, color=TEXT_LIGHT)

txBox, tf = add_rich_text_box(slide, 457200, 1400000, 8229600, 3200000)
# Remove default empty paragraph
tf.paragraphs[0].text = ""

add_bullet_point(tf, "AI-driven web-based task management system for teams", 12, color=TEXT_LIGHT, space_before=4)
add_bullet_point(tf, "Leaders assign tasks, members track & update statuses in real-time", 12, color=TEXT_LIGHT, space_before=4)
add_bullet_point(tf, "Integrated chat system for seamless team collaboration", 12, color=TEXT_LIGHT, space_before=4)

p = tf.add_paragraph()
p.space_before = Pt(14)
run = p.add_run()
run.text = "The Problem:"
run.font.name = FONT_NAME
run.font.size = Pt(13.5)
run.font.bold = True
run.font.color.rgb = ACCENT_CYAN

add_bullet_point(tf, "Traditional task management relies on spreadsheets & email chains", 12, color=TEXT_LIGHT, space_before=4)
add_bullet_point(tf, "Poor visibility, miscommunication, and redundant coordination", 12, color=TEXT_LIGHT, space_before=4)
add_bullet_point(tf, "No real-time updates or intelligent task prioritization", 12, color=TEXT_LIGHT, space_before=4)


# ============================================================
# SLIDE 3: Problems We Solve (Table-style like StrideX)
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide)

add_text_box(slide, 457200, 300000, 8229600, 700000,
             "Problems We Solve", font_size=27, bold=True, color=ACCENT_CYAN)

# Create table
rows, cols = 5, 3
table_shape = slide.shapes.add_table(rows, cols, Emu(457200), Emu(1100000), Emu(8229600), Emu(3500000))
table = table_shape.table

# Set column widths
table.columns[0].width = Emu(1100000)
table.columns[1].width = Emu(3564800)
table.columns[2].width = Emu(3564800)

# Header row
headers = ["#", "Problem", "Taskify Solution"]
for j, header in enumerate(headers):
    cell = table.cell(0, j)
    cell.text = header
    for p in cell.text_frame.paragraphs:
        p.alignment = PP_ALIGN.CENTER
        for run in p.runs:
            run.font.name = FONT_NAME
            run.font.size = Pt(11)
            run.font.bold = True
            run.font.color.rgb = ACCENT_CYAN
    # Header cell background
    cell_fill = cell.fill
    cell_fill.solid()
    cell_fill.fore_color.rgb = RGBColor(0x1E, 0x29, 0x3B)

# Data rows
data = [
    ("1", "Manual task tracking via spreadsheets", "Automated task creation & assignment"),
    ("2", "No real-time visibility into progress", "Live status updates via WebSockets"),
    ("3", "Poor team communication channels", "Integrated real-time chat system"),
    ("4", "No intelligent prioritization", "AI-powered task recommendations"),
]

for i, (num, problem, solution) in enumerate(data, 1):
    for j, text in enumerate([num, problem, solution]):
        cell = table.cell(i, j)
        cell.text = text
        for p in cell.text_frame.paragraphs:
            p.alignment = PP_ALIGN.CENTER if j == 0 else PP_ALIGN.LEFT
            for run in p.runs:
                run.font.name = FONT_NAME
                run.font.size = Pt(10)
                run.font.bold = (j == 0)
                run.font.color.rgb = TEXT_LIGHT
        cell_fill = cell.fill
        cell_fill.solid()
        cell_fill.fore_color.rgb = RGBColor(0x15, 0x1F, 0x30) if i % 2 == 0 else RGBColor(0x1A, 0x25, 0x36)

# Style table borders
tbl = table._tbl
tblPr = tbl.tblPr if tbl.tblPr is not None else tbl._add_tblPr()


# ============================================================
# SLIDE 4: Technology Stack
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide)

# Decorative cards (left and right)
add_card(slide, 200000, 0, 200000, SLIDE_HEIGHT, RGBColor(0x38, 0xBD, 0xF8))
add_card(slide, SLIDE_WIDTH - 400000, 0, 200000, SLIDE_HEIGHT, RGBColor(0x38, 0xBD, 0xF8))

add_text_box(slide, 457200, 300000, 8229600, 700000,
             "Technology Stack", font_size=27, bold=True, color=ACCENT_CYAN,
             alignment=PP_ALIGN.CENTER)

# Frontend section
add_text_box(slide, 600000, 1100000, 3800000, 350000,
             "Frontend", font_size=15, bold=True, color=ACCENT_CYAN)

txBox, tf = add_rich_text_box(slide, 600000, 1450000, 3800000, 2000000)
tf.paragraphs[0].text = ""
add_rich_paragraph(tf, [
    ("ReactJS", 12, True, TEXT_LIGHT),
    (" – Dynamic user interface", 12, False, TEXT_LIGHT)
], space_before=4)
add_rich_paragraph(tf, [
    ("Redux Toolkit", 12, True, TEXT_LIGHT),
    (" – State management", 12, False, TEXT_LIGHT)
], space_before=4)
add_rich_paragraph(tf, [
    ("Material-UI (MUI)", 12, True, TEXT_LIGHT),
    (" – UI component library", 12, False, TEXT_LIGHT)
], space_before=4)
add_rich_paragraph(tf, [
    ("React Router", 12, True, TEXT_LIGHT),
    (" – Client-side navigation", 12, False, TEXT_LIGHT)
], space_before=4)

# Backend section
add_text_box(slide, 4800000, 1100000, 3800000, 350000,
             "Backend", font_size=15, bold=True, color=ACCENT_CYAN)

txBox, tf = add_rich_text_box(slide, 4800000, 1450000, 3800000, 2000000)
tf.paragraphs[0].text = ""
add_rich_paragraph(tf, [
    ("Node.js + ExpressJS", 12, True, TEXT_LIGHT),
    (" – RESTful API server", 12, False, TEXT_LIGHT)
], space_before=4)
add_rich_paragraph(tf, [
    ("MongoDB + Mongoose", 12, True, TEXT_LIGHT),
    (" – NoSQL database", 12, False, TEXT_LIGHT)
], space_before=4)
add_rich_paragraph(tf, [
    ("Socket.IO", 12, True, TEXT_LIGHT),
    (" – Real-time communication", 12, False, TEXT_LIGHT)
], space_before=4)
add_rich_paragraph(tf, [
    ("Passport.js + JWT", 12, True, TEXT_LIGHT),
    (" – Authentication", 12, False, TEXT_LIGHT)
], space_before=4)

# Additional tools
add_text_box(slide, 600000, 3600000, 8000000, 350000,
             "Tools: VS Code • Git/GitHub • Postman • Jest & Mocha • JOI Validation",
             font_size=10, bold=False, color=TEXT_DIM, alignment=PP_ALIGN.CENTER)


# ============================================================
# SLIDE 5: Core Modules
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide)

add_card(slide, 200000, 0, 200000, SLIDE_HEIGHT, ACCENT_CYAN)

add_text_box(slide, 457200, 300000, 8229600, 700000,
             "Core Modules & Features", font_size=27, bold=True, color=ACCENT_CYAN)

txBox, tf = add_rich_text_box(slide, 457200, 1050000, 8229600, 3800000)
tf.paragraphs[0].text = ""

# Module 1
add_rich_paragraph(tf, [
    ("1. User Management", 13.5, True, ACCENT_CYAN),
], space_before=2)
add_rich_paragraph(tf, [
    ("   Role-based access (Leader/Member/Admin) • Secure auth via Passport.js & JWT • Profile management", 10.5, False, TEXT_LIGHT)
], space_before=2)

# Module 2
add_rich_paragraph(tf, [
    ("2. Task Management", 13.5, True, ACCENT_CYAN),
], space_before=8)
add_rich_paragraph(tf, [
    ("   Create, assign & track tasks with deadlines and priorities • Task categorization by workspace", 10.5, False, TEXT_LIGHT)
], space_before=2)

# Module 3
add_rich_paragraph(tf, [
    ("3. Real-Time Collaboration", 13.5, True, ACCENT_CYAN),
], space_before=8)
add_rich_paragraph(tf, [
    ("   Live updates via WebSockets (Socket.IO) • Integrated chat system • Instant notifications", 10.5, False, TEXT_LIGHT)
], space_before=2)

# Module 4
add_rich_paragraph(tf, [
    ("4. Analytics & Reporting", 13.5, True, ACCENT_CYAN),
], space_before=8)
add_rich_paragraph(tf, [
    ("   AI-driven productivity insights • Task completion rates & workload visualization • Decision-making reports", 10.5, False, TEXT_LIGHT)
], space_before=2)

# Module 5
add_rich_paragraph(tf, [
    ("5. Admin Control", 13.5, True, ACCENT_CYAN),
], space_before=8)
add_rich_paragraph(tf, [
    ("   User role management • System performance monitoring • Audit logs & customization", 10.5, False, TEXT_LIGHT)
], space_before=2)


# ============================================================
# SLIDE 6: How It Works
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide)

add_text_box(slide, 457200, 300000, 8229600, 700000,
             "How It Works", font_size=27, bold=True, color=ACCENT_CYAN)

txBox, tf = add_rich_text_box(slide, 457200, 1050000, 8229600, 3800000)
tf.paragraphs[0].text = ""

steps = [
    'Leader creates a workspace and invites team members',
    'Tasks are created with title, description, deadline & priority',
    'Tasks assigned to specific members → instant notification via Socket.IO',
    'Members update task status: Pending → In Progress → Completed',
    'All changes broadcast to workspace in real-time',
    'AI module analyzes data → generates productivity insights',
    'Leaders & Admins access analytics dashboard for reports',
]

for step in steps:
    add_bullet_point(tf, step, 12, color=TEXT_LIGHT, space_before=6)


# ============================================================
# SLIDE 7: Database Design
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide)

add_card(slide, 200000, 0, 200000, SLIDE_HEIGHT, ACCENT_CYAN)
add_card(slide, SLIDE_WIDTH - 400000, 0, 200000, SLIDE_HEIGHT, ACCENT_CYAN)

add_text_box(slide, 457200, 300000, 8229600, 700000,
             "Database Design", font_size=27, bold=True, color=ACCENT_CYAN,
             alignment=PP_ALIGN.CENTER)

# Users & Workspaces column
add_text_box(slide, 500000, 1050000, 2600000, 300000,
             "Users Collection", font_size=13.5, bold=True, color=ACCENT_CYAN)

txBox, tf = add_rich_text_box(slide, 500000, 1350000, 2600000, 1500000)
tf.paragraphs[0].text = ""
for field, desc in [("_id:", " Unique identifier"), ("name:", " User's full name"),
                    ("email:", " Email address"), ("password:", " Encrypted"),
                    ("role:", " Leader/Member/Admin")]:
    add_rich_paragraph(tf, [(field, 10.5, True, TEXT_LIGHT), (desc, 10.5, False, TEXT_LIGHT)], space_before=2)

# Tasks Collection
add_text_box(slide, 3300000, 1050000, 2600000, 300000,
             "Tasks Collection", font_size=13.5, bold=True, color=ACCENT_CYAN)

txBox, tf = add_rich_text_box(slide, 3300000, 1350000, 2600000, 1500000)
tf.paragraphs[0].text = ""
for field, desc in [("_id:", " Unique identifier"), ("title:", " Task name"),
                    ("status:", " Pending/InProgress/Done"),
                    ("priority:", " Low/Medium/High"),
                    ("deadline:", " Due date"),
                    ("assignedTo:", " User reference")]:
    add_rich_paragraph(tf, [(field, 10.5, True, TEXT_LIGHT), (desc, 10.5, False, TEXT_LIGHT)], space_before=2)

# Workspaces & Messages
add_text_box(slide, 6100000, 1050000, 2600000, 300000,
             "Workspaces Collection", font_size=13.5, bold=True, color=ACCENT_CYAN)

txBox, tf = add_rich_text_box(slide, 6100000, 1350000, 2600000, 1500000)
tf.paragraphs[0].text = ""
for field, desc in [("_id:", " Unique identifier"), ("name:", " Workspace name"),
                    ("description:", " Purpose"),
                    ("members:", " Array of user-role pairs"),
                    ("createdAt:", " Timestamp")]:
    add_rich_paragraph(tf, [(field, 10.5, True, TEXT_LIGHT), (desc, 10.5, False, TEXT_LIGHT)], space_before=2)

# Additional collections at bottom
add_text_box(slide, 500000, 3400000, 8000000, 300000,
             "Additional: Messages Collection (senderId, workspaceId, message, timestamp) • Analytics Collection (taskStats, lastActive)",
             font_size=9, bold=False, color=TEXT_DIM, alignment=PP_ALIGN.CENTER)


# ============================================================
# SLIDE 8: Results & Achievements
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide)

add_text_box(slide, 457200, 300000, 8229600, 700000,
             "Results & Achievements", font_size=27, bold=True, color=ACCENT_CYAN)

txBox, tf = add_rich_text_box(slide, 457200, 1050000, 8229600, 3800000)
tf.paragraphs[0].text = ""

results = [
    ("Secure Authentication", " – JWT-based sessions with role-based access control"),
    ("Real-Time Collaboration", " – Instant task updates & chat via WebSockets"),
    ("AI-Powered Insights", " – Productivity analytics with visualization"),
    ("Workspace Management", " – Multiple projects with team member management"),
    ("Task Prioritization", " – AI-driven suggestions based on deadlines & workload"),
    ("Responsive UI", " – Material-UI based interface works across devices"),
]

for bold_text, normal_text in results:
    add_rich_paragraph(tf, [
        (bold_text, 13.5, True, TEXT_LIGHT),
        (normal_text, 13.5, False, TEXT_LIGHT)
    ], space_before=8)


# ============================================================
# SLIDE 9: Future Enhancements (Table style like StrideX)
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide)

add_text_box(slide, 457200, 300000, 8229600, 700000,
             "Future Enhancements", font_size=27, bold=True, color=ACCENT_CYAN)

rows, cols = 5, 3
table_shape = slide.shapes.add_table(rows, cols, Emu(457200), Emu(1100000), Emu(8229600), Emu(3500000))
table = table_shape.table

table.columns[0].width = Emu(1100000)
table.columns[1].width = Emu(3100000)
table.columns[2].width = Emu(4029600)

headers = ["#", "Enhancement", "Description"]
for j, header in enumerate(headers):
    cell = table.cell(0, j)
    cell.text = header
    for p in cell.text_frame.paragraphs:
        p.alignment = PP_ALIGN.CENTER
        for run in p.runs:
            run.font.name = FONT_NAME
            run.font.size = Pt(11)
            run.font.bold = True
            run.font.color.rgb = ACCENT_CYAN
    cell.fill.solid()
    cell.fill.fore_color.rgb = CARD_BG

future_data = [
    ("1", "Mobile Applications", "Native Android & iOS apps with push notifications"),
    ("2", "Multi-Language Support", "Expand beyond English for global team usage"),
    ("3", "Offline Mode", "Create & manage tasks offline, sync when connected"),
    ("4", "Voice-Enabled Assistance", "Voice commands for hands-free task management"),
]

for i, (num, feature, desc) in enumerate(future_data, 1):
    for j, text in enumerate([num, feature, desc]):
        cell = table.cell(i, j)
        cell.text = text
        for p in cell.text_frame.paragraphs:
            p.alignment = PP_ALIGN.CENTER if j == 0 else PP_ALIGN.LEFT
            for run in p.runs:
                run.font.name = FONT_NAME
                run.font.size = Pt(10)
                run.font.bold = (j == 0 or j == 1)
                run.font.color.rgb = TEXT_LIGHT
        cell.fill.solid()
        cell.fill.fore_color.rgb = RGBColor(0x15, 0x1F, 0x30) if i % 2 == 0 else RGBColor(0x1A, 0x25, 0x36)


# ============================================================
# SLIDE 10: Thank You
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide)

add_text_box(slide, 914400, 800000, 7315200, 914400,
             "Thank You!", font_size=36, bold=True, color=ACCENT_CYAN,
             alignment=PP_ALIGN.CENTER)

add_text_box(slide, 914400, 1700000, 7315200, 600000,
             "Questions?", font_size=18, bold=False, color=TEXT_LIGHT,
             alignment=PP_ALIGN.CENTER)

add_text_box(slide, 914400, 2400000, 7315200, 400000,
             "Key Contributions:", font_size=13.5, bold=False, color=TEXT_DIM,
             alignment=PP_ALIGN.CENTER)

contributions = [
    "AI-driven task management with real-time collaboration",
    "Secure role-based system with JWT & Passport.js",
    "WebSocket-powered live updates & integrated chat",
]

y_pos = 2900000
for contrib in contributions:
    add_text_box(slide, 914400, y_pos, 7315200, 350000,
                 contrib, font_size=12, bold=False, color=TEXT_DIM,
                 alignment=PP_ALIGN.CENTER)
    y_pos += 300000


# Save
output_path = r'c:\Users\DELL\Desktop\code_playground\StrideX\documentation\Taskify Project Presentation.pptx'
prs.save(output_path)
print(f"Presentation saved to: {output_path}")
print(f"Total slides: {len(prs.slides)}")
