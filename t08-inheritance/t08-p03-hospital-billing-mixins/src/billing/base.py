# Base model for invoice persistence

# Base model for invoice persistence


class Base:
    log: list[str]

    def save(self) -> None:
        self.log.append("base:persisted")
