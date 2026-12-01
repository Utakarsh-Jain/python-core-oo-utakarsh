"""Detect suspicious card transactions using sliding windows."""

import ast
from collections import deque


def detect_fraud(
    transactions: list[tuple[str, str, str, int]],
) -> list[tuple[str, str]]:
    """Return the first transaction triggering each fraud rule."""
    velocity_windows: dict[str, deque[int]] = {}
    device_windows: dict[str, deque[tuple[int, str]]] = {}

    alerted_velocity: set[str] = set()
    alerted_devices: set[str] = set()
    alerts: list[tuple[str, str]] = []

    # Process transactions in timestamp order.
    for txn_id, card, device, timestamp in sorted(
        transactions, key=lambda transaction: transaction[3]
    ):
        velocity_window = velocity_windows.setdefault(card, deque())
        device_window = device_windows.setdefault(card, deque())

        # Keep transactions from the last 60 seconds.
        while velocity_window and timestamp - velocity_window[0] > 60:
            velocity_window.popleft()

        velocity_window.append(timestamp)

        # More than 3 transactions within 60 seconds.
        if len(velocity_window) > 3 and card not in alerted_velocity:
            alerts.append((txn_id, "VELOCITY"))
            alerted_velocity.add(card)

        # Keep device activity from the last 10 minutes.
        while device_window and timestamp - device_window[0][0] > 600:
            device_window.popleft()

        device_window.append((timestamp, device))

        # Count distinct devices in the active window.
        active_devices = {entry[1] for entry in device_window}

        # 3 or more distinct devices within 10 minutes.
        if len(active_devices) >= 3 and card not in alerted_devices:
            alerts.append((txn_id, "DEVICE_HOPPING"))
            alerted_devices.add(card)

    return alerts


if __name__ == "__main__":
    user_input = input("Enter transactions: ")
    transactions = ast.literal_eval(user_input)

    alerts = detect_fraud(transactions)

    print("Fraud alerts:", alerts)
