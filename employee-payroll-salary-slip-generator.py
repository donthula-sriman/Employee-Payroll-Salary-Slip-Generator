employee_name = input("Employee Name: ")
employee_id = input("Employee ID: ")
employee_department = input("Employee Departmet: ")
employee_designation = input("Employee Designation: ")
basic_salary = int(input("Basic Salary: "))
hra = int(input("HRA: "))
da = int(input("DA: "))
bonus = int(input("Bonus: "))
tax_deduction = int(input("Tax Deduction: "))
gross_salary = basic_salary + hra + da + bonus
net_salary = gross_salary - tax_deduction

a = "="*50
print(a)
print("               EMPLOYEE SALARY SLIP")
print(a)

print(f"Employee Name   : {employee_name}")
print(f"Employee ID     : {employee_id}")
print(f"Department      : {employee_department}")
print(f"Designation     : {employee_designation}\n")
print("-" *50)
print(f"Basic Salary    : ₹{basic_salary}")
print(f"HRA             : ₹{hra}")
print(f"DA              : ₹{da}")
print(f"Bonus           : ₹{bonus}")
print(f"Gross Salary    : ₹{gross_salary}")
print(f"Tax Deduction   : ₹{tax_deduction}")
print(f"Net Salary      : ₹{net_salary}")