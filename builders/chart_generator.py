import json
import matplotlib.pyplot as plt


with open("data.json", "r") as file:
    data = json.load(file)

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

labels = ["Approved", "Review", "Rejected"]
sizes = [approved, review, rejected]

plt.figure(figsize=(6, 6))

if sum(sizes):
    plt.pie(sizes, labels=labels, autopct="%1.1f%%")
else:
    plt.text(0.5, 0.5, "No categorized findings", ha="center", va="center")
    plt.axis("off")

plt.title("Approval Status Distribution")

plt.savefig("output/approval_chart.png")

plt.close()

print("Chart Generated Successfully!")
