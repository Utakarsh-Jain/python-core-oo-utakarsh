def import_customers(
    records: list[dict[str, object]],
) -> list[int]:
    imported_ids: list[int] = []
    errors: list[Exception] = []

    for record in records:
        customer_id = record.get("id", "unknown")

        try:
            age = record["age"]

            if not isinstance(age, int):
                raise ValueError(f"id {customer_id}: age must be int")  # noqa: TRY004

            if age < 0:
                raise ValueError(f"id {customer_id}: age must be >= 0")

            if not isinstance(customer_id, int):
                raise ValueError(f"id {customer_id}: id must be int")  # noqa: TRY004

            imported_ids.append(customer_id)

        except KeyError as error:
            errors.append(KeyError(f"id {customer_id}: missing {error.args[0]}"))
        except ValueError as error:
            errors.append(error)

    if errors:
        raise ExceptionGroup("Customer import failed", errors)

    return imported_ids
