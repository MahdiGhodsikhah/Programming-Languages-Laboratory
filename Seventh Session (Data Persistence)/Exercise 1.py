import csv
import os

def save_grade(name, grade):
    script_dir = os.path.dirname(os.path.abspath(__file__))
    csv_path = os.path.join(script_dir, "grades.csv")
    
    with open(csv_path, "a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow([name, grade])

name = input("Enter student name: ")
grade = input("Enter student grade: ")

save_grade(name, grade)

print("Student grade saved successfully!")