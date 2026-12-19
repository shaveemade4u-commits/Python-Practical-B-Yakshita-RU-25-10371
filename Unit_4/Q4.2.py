# Name: B Yakshita
# ERP Number: RU-25-10371
# Unit: 4
# Question: 4.2 - Structured Data ETL Pipeline (CSV to JSON, XML and HTML)

import csv
import json
import statistics
import xml.etree.ElementTree as ET
from collections import defaultdict

# Create a sample CSV file with 10 student records.
records = [
    ["ID", "Name", "Branch", "Score", "Status"],
    [1, "Aarav", "CSE", 88, "Active"],
    [2, "Diya", "ECE", 76, "Active"],
    [3, "Rohan", "CSE", 92, "Active"],
    [4, "Meera", "IT", 65, "Active"],
    [5, "Kabir", "ECE", 54, "Inactive"],
    [6, "Anaya", "CSE", 81, "Active"],
    [7, "Ishaan", "IT", 47, "Active"],
    [8, "Sara", "ECE", 90, "Active"],
    [9, "Vihaan", "CSE", 38, "Inactive"],
    [10, "Tara", "IT", 72, "Active"]
]

with open("students.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerows(records)

with open("students.csv", "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    data = list(reader)

for row in data:
    row["ID"] = int(row["ID"])
    row["Score"] = float(row["Score"])

groups = defaultdict(list)
for row in data:
    groups[row["Branch"]].append(row["Score"])

print("--- SUMMARY STATISTICS ---")
for branch, scores in groups.items():
    print(branch, "Mean:", round(statistics.mean(scores), 2),
          "Minimum:", min(scores), "Maximum:", max(scores), "Count:", len(scores))

threshold = float(input("Enter minimum score threshold (default 60): ") or 60)
cleaned = [row for row in data if row["Score"] >= threshold]

with open("students.json", "w", encoding="utf-8") as file:
    json.dump(cleaned, file, indent=4)

root = ET.Element("Students")
for row in cleaned:
    student = ET.SubElement(root, "Student")
    for key, value in row.items():
        child = ET.SubElement(student, key)
        child.text = str(value)
ET.indent(root, space="  ")
ET.ElementTree(root).write("students.xml", encoding="utf-8", xml_declaration=True)

html = """<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<title>Student Score Report</title>
<style>
body { font-family: Arial; margin: 30px; background: #f4f6f8; }
h2 { color: #243b55; }
table { border-collapse: collapse; width: 100%; background: white; }
th, td { border: 1px solid #ccc; padding: 10px; text-align: left; }
th { background: #243b55; color: white; }
tr:nth-child(even) { background: #eef2f6; }
</style>
</head>
<body>
<h2>Student Score Report</h2>
<table><tr><th>ID</th><th>Name</th><th>Branch</th><th>Score</th><th>Status</th></tr>
"""
for row in cleaned:
    html += "<tr>" + "".join("<td>" + str(row[key]) + "</td>"
                              for key in ["ID", "Name", "Branch", "Score", "Status"]) + "</tr>\n"
html += "</table></body></html>"

with open("students.html", "w", encoding="utf-8") as file:
    file.write(html)

print("Records meeting threshold:", len(cleaned))
print("Created students.csv, students.json, students.xml and students.html")
