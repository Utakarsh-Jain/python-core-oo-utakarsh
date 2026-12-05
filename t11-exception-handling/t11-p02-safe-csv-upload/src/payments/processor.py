import csv
from pathlib import Path


class InvalidAmountError(Exception):
    pass


def process_csv(file_path: str) -> dict[str, int | list[tuple[int, str]]]:
    lock_path = Path(f"{file_path}.lock")
    processed = 0
    failed: list[tuple[int, str]] = []
    total = 0

    try:
        lock_path.touch(exist_ok=False)

        with open(file_path, newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            for line_number, row in enumerate(reader, start=2):
                try:
                    amount_text = row["amount"]
                    amount = int(amount_text)

                    if amount < 0:
                        raise InvalidAmountError(f"invalid amount: {amount_text}")

                    total += amount
                    processed += 1

                except (ValueError, InvalidAmountError) as error:
                    failed.append((line_number, str(error)))

    finally:
        lock_path.unlink(missing_ok=True)

    return {
        "processed": processed,
        "failed": failed,
        "total": total,
    }
