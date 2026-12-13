students = {
    "Mahdi": {
        "Math": 20,
        "Python": 18,
        "English": 18
    },

    "Reza": {
        "Math": 15,
        "Python": 20,
        "English": 19
    }
}

for name, grades in students.items():
    total = 0
    count = 0

    for subject, grade in grades.items():
        total += grade
        count += 1

    average = total / count

    print(name, "Average:", average)
