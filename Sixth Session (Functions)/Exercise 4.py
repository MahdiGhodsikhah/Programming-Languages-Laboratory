def calculate_salary(base_salary, **kwargs):
    salary = base_salary

    if "is_married" in kwargs:
        if kwargs["is_married"] == True:
            salary += 500000

    if "children" in kwargs:
        salary += kwargs["children"] * 200000

    return salary

print(calculate_salary(10000000, is_married=True, children=2))