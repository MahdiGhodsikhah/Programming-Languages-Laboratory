def calculate_overtime(ot_hours, hourly_rate=150000):
    return ot_hours * hourly_rate * 1.4

def calculate_insurance(base_salary):
    return base_salary * 0.07

def calculate_tax(taxable_income):
    if taxable_income <= 10000000:
        return 0
    elif taxable_income <= 20000000:
        return (taxable_income - 10000000) * 0.10

    return (10000000 * 0.10) + (taxable_income - 20000000) * 0.15

def calculate_net_salary(base_salary, housing, grocery, ot_hours, **kwargs):
    overtime = calculate_overtime(ot_hours)
    gross = base_salary + housing + grocery + overtime

    insurance = calculate_insurance(base_salary)
    tax = calculate_tax(base_salary + housing + grocery)
    deductions = insurance + tax

    if kwargs.get("is_married") == True:
        gross += 500000

    children = kwargs.get("children", 0)
    gross += children * 200000

    net_salary = gross - deductions

    return net_salary

result = calculate_net_salary(
    12000000,
    2000000,
    1000000,
    10,
    is_married=True,
    children=2
)

print("Net Salary:", result)
