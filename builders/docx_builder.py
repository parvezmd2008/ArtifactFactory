import json
from datetime import datetime

from docx import Document
from docx.shared import Pt, Inches
from docx.enum.text import WD_PARAGRAPH_ALIGNMENT

with open("data.json", "r") as file:
    data = json.load(file)

doc = Document()

# =====================
# COVER PAGE
# =====================

title = doc.add_paragraph()
title.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER

run = title.add_run(data["title"])
run.bold = True
run.font.size = Pt(24)

doc.add_paragraph(
    f"Company: {data['company']}"
)

doc.add_paragraph(
    f"Reviewer: {data['reviewer']}"
)

doc.add_paragraph(
    f"Department: {data['department']}"
)

subtitle = doc.add_paragraph()
subtitle.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER

subtitle.add_run(
    f"\nGenerated: {datetime.now().strftime('%d %B %Y')}"
)

doc.add_page_break()

# =====================
# EXECUTIVE SUMMARY
# =====================

doc.add_heading(
    "Executive Summary",
    level=1
)

doc.add_paragraph(
    f"Total Findings: {len(data['findings'])}"
)

# =====================
# FINDINGS TABLE
# =====================

doc.add_heading(
    "Findings",
    level=1
)

table = doc.add_table(
    rows=1,
    cols=3
)

table.style = "Table Grid"

header = table.rows[0].cells

header[0].text = "Field"
header[1].text = "Value"
header[2].text = "Status"

for item in data["findings"]:

    row = table.add_row().cells

    row[0].text = item["field"]
    row[1].text = item["value"]
    row[2].text = item["status"]

# =====================
# CHART
# =====================

doc.add_heading(
    "Status Distribution",
    level=1
)

doc.add_picture(
    "output/approval_chart.png",
    width=Inches(4.5)
)

# =====================
# RECOMMENDATIONS
# =====================

doc.add_heading(
    "Recommendations",
    level=1
)

for rec in data["recommendations"]:

    doc.add_paragraph(
        rec,
        style="List Bullet"
    )

# =====================
# SIGNATURE
# =====================

doc.add_page_break()

doc.add_heading(
    "Approval",
    level=1
)

doc.add_paragraph("\n\n")

doc.add_paragraph(
    "________________________"
)

doc.add_paragraph(
    "Authorized Signatory"
)

filename = (
    f"approval_note_"
    f"{datetime.now().strftime('%Y%m%d_%H%M%S')}.docx"
)

doc.save(
    f"output/{filename}"
)

print("Professional DOCX Generated!")