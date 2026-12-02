"""
Problem: T04-P03 - Multi-Channel Alert Dispatcher
Author: Utakarsh Jain

Dispatch alerts to multiple recipients with additional metadata.
"""


def notify(
    channel: str,
    message: str,
    *recipients: str,
    priority: str = "normal",
    **metadata: str,
) -> list[dict[str, str]]:
    """Create one dispatch record for each recipient."""
    dispatches: list[dict[str, str]] = []

    for recipient in recipients:
        record = {
            "channel": channel,
            "to": recipient,
            "msg": message,
            "priority": priority,
            **metadata,
        }
        dispatches.append(record)

    return dispatches


def main() -> None:
    """Accept alert details and display dispatch records."""
    channel = input("Enter channel: ")
    message = input("Enter alert message: ")

    recipients_input = input("Enter recipients (comma-separated): ")
    recipients = [
        recipient.strip()
        for recipient in recipients_input.split(",")
        if recipient.strip()
    ]

    priority = input("Enter priority (default normal): ").strip() or "normal"

    region = input("Enter region (optional): ").strip()
    ticket_id = input("Enter ticket ID (optional): ").strip()

    metadata: dict[str, str] = {}

    if region:
        metadata["region"] = region

    if ticket_id:
        metadata["ticket_id"] = ticket_id

    dispatches = notify(
        channel,
        message,
        *recipients,
        priority=priority,
        **metadata,
    )

    print("Dispatch records:")
    for dispatch in dispatches:
        print(dispatch)


if __name__ == "__main__":
    main()
