# Demonstrate Employee string representations using user input

from employee.employee import Employee

emp_id = int(input("Enter employee ID: "))
name = input("Enter employee name: ")
dept = input("Enter department: ")
salary = int(input("Enter salary: "))

employee = Employee(emp_id, name, dept, salary)

# Display human-readable and developer-friendly output
print(employee)
print(repr(employee))
