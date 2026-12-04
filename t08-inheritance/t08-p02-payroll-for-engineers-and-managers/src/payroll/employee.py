# Employee payroll using inheritance and super()


class Employee:
    def __init__(self, name: str, base_salary: int) -> None:
        self.name = name
        self.base_salary = base_salary

    def monthly_pay(self) -> float:
        return float(self.base_salary)


class Engineer(Employee):
    def __init__(self, name: str, base_salary: int, bonus_pct: float) -> None:
        super().__init__(name, base_salary)
        self.bonus_pct = bonus_pct

    def monthly_pay(self) -> float:
        return super().monthly_pay() * (1 + self.bonus_pct / 100)


class Manager(Employee):
    ALLOWANCE_PER_REPORT = 2000

    def __init__(self, name: str, base_salary: int, team_size: int) -> None:
        super().__init__(name, base_salary)
        self.team_size = team_size

    def monthly_pay(self) -> float:
        return super().monthly_pay() + self.team_size * self.ALLOWANCE_PER_REPORT
