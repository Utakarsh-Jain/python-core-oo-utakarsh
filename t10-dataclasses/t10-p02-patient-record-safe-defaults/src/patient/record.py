from dataclasses import dataclass, field


@dataclass
class Patient:
    name: str
    age: int
    allergies: list[str] = field(default_factory=list)
