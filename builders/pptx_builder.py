import json
from pptx import Presentation


with open("data.json", "r") as file:
    data = json.load(file)

prs = Presentation()

# Slide 1
slide = prs.slides.add_slide(prs.slide_layouts[0])

slide.shapes.title.text = data["title"]

slide.placeholders[1].text = (
    f"Company: {data['company']}\n"
    f"Reviewer: {data['reviewer']}\n"
    f"Department: {data['department']}"
)

# Slide 2
slide = prs.slides.add_slide(prs.slide_layouts[1])

slide.shapes.title.text = "Executive Summary"

slide.placeholders[1].text = (
    f"Total Findings: {len(data['findings'])}"
)

# Slide 3
slide = prs.slides.add_slide(prs.slide_layouts[1])

slide.shapes.title.text = "Recommendations"

text_box = slide.placeholders[1]

text_box.text = ""

for rec in data["recommendations"]:
    text_box.text += f"• {rec}\n"

# Slide 4
slide = prs.slides.add_slide(prs.slide_layouts[1])

slide.shapes.title.text = "Status Chart"

slide.shapes.add_picture(
    "output/approval_chart.png",
    1000000,
    1000000,
    width=4000000
)

prs.save("output/approval_presentation.pptx")

print("PPT Generated Successfully!")