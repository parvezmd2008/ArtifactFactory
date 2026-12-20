import json
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment


with open("data.json", "r") as file:
    data = json.load(file)

wb = Workbook()

# =========================
# DASHBOARD SHEET
# =========================

dashboard = wb.active
dashboard.title = "Dashboard"

dashboard.merge_cells("A1:B1")

dashboard["A1"] = data["title"]
dashboard["A1"].font = Font(size=20, bold=True)
dashboard["A1"].alignment = Alignment(horizontal="center")

dashboard["A3"] = "Company"
dashboard["B3"] = data["company"]

dashboard["A4"] = "Reviewer"
dashboard["B4"] = data["reviewer"]

dashboard["A5"] = "Department"
dashboard["B5"] = data["department"]

approved = 0
review = 0
rejected = 0

for item in data["findings"]:

    status = item["status"]

    if status == "Approved":
        approved += 1

    elif status == "Review":
        review += 1

    elif status == "Rejected":
        rejected += 1

dashboard["A7"] = "Approved"
dashboard["B7"] = approved

dashboard["A8"] = "Review"
dashboard["B8"] = review

dashboard["A9"] = "Rejected"
dashboard["B9"] = rejected

green_fill = PatternFill(
    fill_type="solid",
    fgColor="92D050"
)

yellow_fill = PatternFill(
    fill_type="solid",
    fgColor="FFD966"
)

red_fill = PatternFill(
    fill_type="solid",
    fgColor="FF6666"
)

dashboard["B5"].fill = green_fill
dashboard["B6"].fill = yellow_fill
dashboard["B7"].fill = red_fill

# =========================
# FINDINGS SHEET
# =========================

findings_sheet = wb.create_sheet("Findings")

headers = [
    "Field",
    "Value",
    "Status"
]

findings_sheet.append(headers)

header_fill = PatternFill(
    fill_type="solid",
    fgColor="4F81BD"
)

for cell in findings_sheet[1]:
    cell.font = Font(
        bold=True,
        color="FFFFFF"
    )
    cell.fill = header_fill

for item in data["findings"]:

    findings_sheet.append([
        item["field"],
        item["value"],
        item["status"]
    ])

for column in findings_sheet.columns:

    max_length = 0

    column_letter = column[0].column_letter

    for cell in column:

        if cell.value:

            max_length = max(
                max_length,
                len(str(cell.value))
            )

    findings_sheet.column_dimensions[
        column_letter
    ].width = max_length + 5

# =========================
# SAVE
# =========================

wb.save("output/approval_dashboard.xlsx")

print("Excel Dashboard Generated Successfully!")