import csv
from datetime import date
import os

def calculate_average():
    total = 0
    count = 0

    script_dir = os.path.dirname(os.path.abspath(__file__))
    csv_path = os.path.join(script_dir, "grades.csv")

    with open(csv_path, "r", encoding="utf-8") as file:
        reader = csv.reader(file)

        for row in reader:
            grade = float(row[1])
            total += grade
            count += 1

    if count > 0:
        return total / count

    return 0

def save_report(average):
    current_date = date.today()

    script_dir = os.path.dirname(os.path.abspath(__file__))
    report_path = os.path.join(script_dir, "report.txt")

    with open(report_path, "w", encoding="utf-8") as file:
        file.write(f"Date: {current_date}\n")
        file.write(f"Class Average: {average}\n")

average = calculate_average()

save_report(average)

print("Report saved successfully!")