from saga import Step, run_saga


def ok() -> None:
    pass


def fail() -> None:
    raise RuntimeError("Shipment creation failed")


def refund() -> None:
    pass


def release_stock() -> None:
    pass


steps: list[Step] = [
    ("reserve_stock", ok, release_stock),
    ("charge_card", ok, refund),
    ("create_shipment", fail, ok),
]

for entry in run_saga(steps):
    print(entry)
