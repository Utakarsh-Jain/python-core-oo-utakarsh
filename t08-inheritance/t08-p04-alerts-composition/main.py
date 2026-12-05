# Compare inheritance and composition alert implementations

from alerts import (
    Alert,
    EmailChannel,
    Normal,
    NormalEmailAlert,
    SmsChannel,
    Urgent,
    UrgentSmsAlert,
)


def run_inheritance_scenarios() -> list[str]:
    alerts = [
        (UrgentSmsAlert(), "Disk full"),
        (NormalEmailAlert(), "Weekly report"),
    ]

    return [alert.send(message) for alert, message in alerts]


def run_composition_scenarios() -> list[str]:
    alerts = [
        (Alert(SmsChannel(), Urgent()), "Disk full"),
        (Alert(EmailChannel(), Normal()), "Weekly report"),
    ]

    return [alert.send(message) for alert, message in alerts]


inheritance_results = run_inheritance_scenarios()
composition_results = run_composition_scenarios()

print("Inheritance results:")
for result in inheritance_results:
    print(result)

print("\nComposition results:")
for result in composition_results:
    print(result)

print(
    "\nBoth implementations produce the same results:",
    inheritance_results == composition_results,
)
