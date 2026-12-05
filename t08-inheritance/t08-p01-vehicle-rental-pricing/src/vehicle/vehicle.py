# Vehicle rental pricing using basic inheritance and method overriding


class Vehicle:
    def __init__(self, name: str, daily_rate: int) -> None:
        self.name = name
        self.daily_rate = daily_rate

    # Calculate rental cost for the given number of days
    def rent_cost(self, days: int) -> int:
        if days <= 0:
            raise ValueError("Rental days must be positive")

        return self.daily_rate * days


class Car(Vehicle):
    INSURANCE_PER_DAY = 300

    def __init__(self, name: str) -> None:
        super().__init__(name, 2000)

    # Include mandatory daily insurance in the rental cost
    def rent_cost(self, days: int) -> int:
        return super().rent_cost(days) + self.INSURANCE_PER_DAY * days


class Bike(Vehicle):
    def __init__(self, name: str) -> None:
        super().__init__(name, 500)
