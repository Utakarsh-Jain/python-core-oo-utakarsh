from customer_import import import_customers

records: list[dict[str, object]] = []
count = int(input("Enter number of customer records: "))

for index in range(count):
    print(f"\nCustomer {index + 1}")
    customer_id = int(input("Enter customer ID: "))
    age_text = input("Enter age (leave blank if missing): ").strip()

    record: dict[str, object] = {"id": customer_id}

    if age_text:
        try:
            record["age"] = int(age_text)
        except ValueError:
            record["age"] = age_text

    records.append(record)

try:
    imported_ids = import_customers(records)
    print("Imported ids:", imported_ids)

except* ValueError as group:
    print("ValueError group:", [str(error) for error in group.exceptions])

except* KeyError as group:
    print("KeyError group:", [str(error) for error in group.exceptions])
