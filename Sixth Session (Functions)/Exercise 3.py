def calculate_overtime(ot_hours, hourly_rate=150000):
    return ot_hours * hourly_rate * 1.4

def calculate_insurance(base_salary):
    return base_salary * 0.07

def calculate_tax(taxable_income):
    if taxable_income <= 10000000:
        return 0
    elif taxable_income <= 20000000:
        return (taxable_income - 10000000) * 0.10
    else:
        return (10000000 * 0.10) + (taxable_income - 20000000) * 0.15

def calculate_net_salary(base_salary, housing, grocery, ot_hours):
    ot_pay = calculate_overtime(ot_hours)
    gross = base_salary + housing + grocery + ot_pay
    insurance = calculate_insurance(base_salary)
    tax = calculate_tax(base_salary + housing + grocery)
    deductions = insurance + tax
    net = gross - deductions
    return net


print(calculate_overtime(5))

print(calculate_insurance(10000000))

print(calculate_tax(15000000))

print(calculate_net_salary(10000000, 2000000, 1000000, 5))