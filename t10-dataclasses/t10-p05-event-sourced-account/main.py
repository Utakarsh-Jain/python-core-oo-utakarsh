import json

from bank import Deposited, Event, Withdrawn, from_dict, replay, to_dict

account_id = input("Enter account ID: ")
event_count = int(input("Enter number of events: "))

events: list[Event] = []

for index in range(event_count):
    print(f"\nEvent {index + 1}")

    event_type = input("Enter event type (deposit/withdraw): ").strip().lower()
    amount = int(input("Enter amount: "))

    if event_type == "deposit":
        event = Deposited(account_id=account_id, amount=amount)
    elif event_type == "withdraw":
        event = Withdrawn(account_id=account_id, amount=amount)
    else:
        raise ValueError("Invalid event type")

    events.append(event)

serialized_events = json.dumps([to_dict(event) for event in events])
print("\nSerialized events:", serialized_events)

stored_events = json.loads(serialized_events)
rebuilt_events = [from_dict(event) for event in stored_events]

print("Balance:", replay(rebuilt_events))
print("Rebuilt events:", [to_dict(event) for event in rebuilt_events])
