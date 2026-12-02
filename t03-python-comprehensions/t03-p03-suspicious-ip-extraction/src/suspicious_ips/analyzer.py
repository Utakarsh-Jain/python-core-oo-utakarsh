"""
Problem: T03-P03 - Suspicious IP Extraction from Server Logs
Author: Utakarsh Jain

Extract unique IP addresses producing server errors and count their errors.
"""

import json


def analyze_logs(log_lines: list[str]) -> tuple[list[str], dict[str, int]]:
    """Return sorted suspicious IPs and their server error counts."""

    # Parse log lines and retain entries with HTTP status 500 or above.
    error_logs = [line.split() for line in log_lines if int(line.split()[3]) >= 500]

    # Use a set comprehension to extract unique IP addresses.
    suspicious_ips = {log[0] for log in error_logs}

    # Count server errors for each suspicious IP.
    error_counts = {
        ip: sum(1 for log in error_logs if log[0] == ip) for ip in suspicious_ips
    }

    return sorted(suspicious_ips), error_counts


def main() -> None:
    """Accept server logs and display suspicious IP analysis."""
    log_lines: list[str] = json.loads(input("Enter server logs as JSON: "))

    ips, counts = analyze_logs(log_lines)

    print("Suspicious IPs:", ips)
    print("Error counts:", counts)


if __name__ == "__main__":
    main()
