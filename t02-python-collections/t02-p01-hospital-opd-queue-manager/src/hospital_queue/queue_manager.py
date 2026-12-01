"""Manage hospital OPD patients using Python lists."""

import ast


def process_operations(
    operations: list[tuple[str, ...]],
) -> tuple[list[str], list[str]]:
    """Process queue operations and return served and waiting patients."""
    waiting: list[str] = []
    served: list[str] = []

    for operation in operations:
        action = operation[0]

        if action == "register":
            waiting.append(operation[1])

        elif action == "emergency":
            # Emergency patients receive priority.
            waiting.insert(0, operation[1])

        elif action == "cancel":
            patient = operation[1]

            # Cancel only if the patient is still waiting.
            if patient in waiting:
                waiting.remove(patient)

        elif action == "next":
            # Serve the first patient in the queue.
            if waiting:
                served.append(waiting.pop(0))

        else:
            raise ValueError(f"Unknown operation: {action}")

    return served, waiting


if __name__ == "__main__":
    user_input = input("Enter queue operations: ")
    operations = ast.literal_eval(user_input)

    served, waiting = process_operations(operations)

    print("Served:", served)
    print("Waiting:", waiting)
