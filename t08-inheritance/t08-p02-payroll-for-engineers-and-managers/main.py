# Calculate monthly payroll using user input

from payroll import Engineer, Manager

engineer_name = input("Enter engineer name: ")
engineer_salary = int(input("Enter engineer base salary: "))
bonus_pct = float(input("Enter engineer bonus percentage: "))

manager_name = input("Enter manager name: ")
manager_salary = int(input("Enter manager base salary: "))
team_size = int(input("Enter manager team size: "))

engineer = Engineer(engineer_name, engineer_salary, bonus_pct)
manager = Manager(manager_name, manager_salary, team_size)

print("Engineer monthly pay:", engineer.monthly_pay())
print("Manager monthly pay:", manager.monthly_pay())
