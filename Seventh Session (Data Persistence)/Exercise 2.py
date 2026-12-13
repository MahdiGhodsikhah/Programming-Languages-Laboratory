import csv
import os

def calculate_average():
    total = 0
    count = 0

    # Get the directory where this script is located
    script_dir = os.path.dirname(os.path.abspath(__file__))
    csv_path = os.path.join(script_dir, "grades.csv")

    with open(csv_path, "r", encoding="utf-8") as file:
        reader = csv.reader(file)

        for row in reader:
            grade = float(row[1])
            total += grade
            count += 1

    if count > 0:
        average = total / count
        return average

    return 0

result = calculate_average()

print("Class Average:", result)