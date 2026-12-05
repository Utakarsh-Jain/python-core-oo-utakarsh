# Health insurance premium calculation

from insurance.policy import Policy


class HealthPolicy(Policy):
    def __init__(self, age: int, sum_insured: float, smoker: bool) -> None:
        self.age = age
        self.sum_insured = sum_insured
        self.smoker = smoker

    def base_premium(self) -> float:
        return self.sum_insured * 0.01

    def risk_loading(self, base: float) -> float:
        loading = 0.0

        if self.age >= 40:
            loading += base * 0.20

        if self.smoker:
            loading += base * 0.30

        return loading

    def discounts(self, base: float) -> float:
        return 0.0
