# Calculate insurance premiums using user input

from insurance import HealthPolicy, MotorPolicy

age = int(input("Enter health policy holder age: "))
sum_insured = float(input("Enter health sum insured: "))
smoker_input = input("Is the policy holder a smoker (yes/no): ").strip().lower()
smoker = smoker_input == "yes"

idv = float(input("Enter motor IDV: "))
ncb_pct = float(input("Enter no-claim bonus percentage: "))

health = HealthPolicy(age, sum_insured, smoker)
motor = MotorPolicy(idv, ncb_pct)

print("Health insurance premium:", health.premium())
print("Motor insurance premium:", motor.premium())
