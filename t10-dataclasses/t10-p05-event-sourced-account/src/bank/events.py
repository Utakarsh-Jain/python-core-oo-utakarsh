from dataclasses import asdict, dataclass
from typing import TypeAlias


@dataclass(frozen=True, slots=True, kw_only=True)
class Deposited:
    account_id: str
    amount: int


@dataclass(frozen=True, slots=True, kw_only=True)
class Withdrawn:
    account_id: str
    amount: int


Event: TypeAlias = Deposited | Withdrawn

EVENT_TYPES: dict[str, type[Deposited] | type[Withdrawn]] = {
    "Deposited": Deposited,
    "Withdrawn": Withdrawn,
}


class UnknownEventError(Exception):
    pass


def to_dict(event: Event) -> dict[str, str | int]:
    return {"type": type(event).__name__, **asdict(event)}


def from_dict(data: dict[str, object]) -> Event:
    event_name = data.get("type")

    if not isinstance(event_name, str) or event_name not in EVENT_TYPES:
        raise UnknownEventError(f"Unknown event type: {event_name}")

    account_id = data.get("account_id")
    amount = data.get("amount")

    if not isinstance(account_id, str):
        raise TypeError("account_id must be a string")

    if not isinstance(amount, int) or isinstance(amount, bool):
        raise TypeError("amount must be an integer")

    event_class = EVENT_TYPES[event_name]

    return event_class(account_id=account_id, amount=amount)


def replay(events: list[Event]) -> int:
    balance = 0

    for event in events:
        if isinstance(event, Deposited):
            balance += event.amount
        else:
            balance -= event.amount

    return balance
