# Name: B Yakshita
# ERP Number: RU-25-10371
# Unit: 4
# Question: 4.1 - Multi-File Log Analyzer & Report Generator

from datetime import datetime
from collections import Counter
import re

# Create a sample server log containing 20 entries.
sample_logs = [
    "2026-12-19 09:00:00 INFO Server started successfully",
    "2026-12-19 09:02:10 INFO User login successful",
    "2026-12-19 09:04:15 WARNING Disk space is getting low",
    "2026-12-19 09:06:20 INFO Backup process started",
    "2026-12-19 09:08:25 ERROR Database connection failed",
    "2026-12-19 09:10:30 INFO Retrying database connection",
    "2026-12-19 09:12:35 INFO Database connection successful",
    "2026-12-19 09:14:40 WARNING High memory usage detected",
    "2026-12-19 09:16:45 INFO User logout successful",
    "2026-12-19 09:18:50 ERROR File not found",
    "2026-12-19 09:20:55 INFO File upload started",
    "2026-12-19 09:23:00 INFO File upload completed",
    "2026-12-19 09:25:05 WARNING Slow network response",
    "2026-12-19 09:27:10 INFO Scheduled task completed",
    "2026-12-19 09:29:15 ERROR Payment service unavailable",
    "2026-12-19 09:31:20 INFO Payment retry successful",
    "2026-12-19 09:33:25 INFO Server health check passed",
    "2026-12-19 09:35:30 WARNING CPU usage is high",
    "2026-12-19 09:37:35 INFO Backup process completed",
    "2026-12-19 09:39:40 INFO Server running normally"
]

with open("server.log", "w", encoding="utf-8") as file:
    file.write("\n".join(sample_logs) + "\n")

with open("server.log", "r", encoding="utf-8") as file:
    lines = file.readlines()

severity = {"INFO": 0, "WARNING": 0, "ERROR": 0}
all_words = []
total_characters = 0

for line in lines:
    total_characters += len(line)
    for level in severity:
        if level in line:
            severity[level] += 1
    message = re.sub(r"\d{4}-\d{2}-\d{2}|\d{2}:\d{2}:\d{2}", "", line)
    all_words.extend(re.findall(r"[A-Za-z]+", message.lower()))

word_count = len(all_words)
top_words = Counter(all_words).most_common(5)

report = [
    "SERVER LOG ANALYSIS REPORT",
    "Total lines: " + str(len(lines)),
    "Total words: " + str(word_count),
    "Total characters: " + str(total_characters),
    "INFO entries: " + str(severity["INFO"]),
    "WARNING entries: " + str(severity["WARNING"]),
    "ERROR entries: " + str(severity["ERROR"]),
    "Top 5 frequent words: " + str(top_words)
]

with open("report.txt", "w", encoding="utf-8") as file:
    file.write("\n".join(report))

with open("audit.txt", "a", encoding="utf-8") as file:
    file.write("Report generated at: " + datetime.now().strftime("%Y-%m-%d %H:%M:%S") + "\n")

print("\n".join(report))
print("Files created: server.log, report.txt, audit.txt")
