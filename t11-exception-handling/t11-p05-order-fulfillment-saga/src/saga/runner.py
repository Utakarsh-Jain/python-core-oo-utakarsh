from collections.abc import Callable

Step = tuple[str, Callable[[], None], Callable[[], None]]


def run_saga(steps: list[Step]) -> list[str]:
    log: list[str] = []
    completed: list[Step] = []

    for name, action, compensate in steps:
        try:
            action()
            completed.append((name, action, compensate))
            log.append(f"{name}:ok")
        except Exception:  # noqa: BLE001
            log.append(f"{name}:FAILED")

            for completed_name, _, rollback in reversed(completed):
                try:
                    rollback()
                    log.append(f"{completed_name}:rollback:ok")
                except Exception:  # noqa: BLE001
                    log.append(f"{completed_name}:rollback:FAILED")

            break

    return log
