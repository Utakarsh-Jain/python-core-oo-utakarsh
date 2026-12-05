# Motor insurance premium calculation

from insurance.policy import Policy


class MotorPolicy(Policy):
    def __init__(self, idv: float, ncb_pct: float) -> None:
        self.idv = idv
        self.ncb_pct = ncb_pct

    def base_premium(self) -> float:
        return self.idv * 0.03

    def risk_loading(self, base: float) -> float:
        return 0.0

    def discounts(self, base: float) -> float:
        return base * self.ncb_pct / 100
