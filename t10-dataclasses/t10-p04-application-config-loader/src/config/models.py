import json
import logging
from dataclasses import asdict, dataclass, field, fields
from typing import Any, cast

logger = logging.getLogger(__name__)


@dataclass
class Config:
    host: str = "localhost"
    port: int = 8080
    debug: bool = False
    tags: list[str] = field(default_factory=list)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "Config":
        allowed_keys = {item.name for item in fields(cls)}
        unknown_keys = set(data) - allowed_keys

        if unknown_keys:
            logger.warning(
                "ignoring unknown config keys: %s",
                ", ".join(sorted(unknown_keys)),
            )

        filtered_data = {
            key: value for key, value in data.items() if key in allowed_keys
        }

        return cls(**cast(Any, filtered_data))

    def to_json(self) -> str:
        return json.dumps(asdict(self))
