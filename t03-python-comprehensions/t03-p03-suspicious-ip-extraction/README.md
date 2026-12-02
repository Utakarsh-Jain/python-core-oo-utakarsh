# 3.3 · Suspicious IP Extraction from Server Logs

**Difficulty:** Intermediate

## Industry Scenario
A security analyst wants the unique IP addresses that produced server errors (status 500 and above), and how many errors each caused.

## Task
Parse log lines, then use a set comprehension for unique IPs and a dict comprehension for error counts.

## Sample Input
```python
[
    "10.0.0.1 GET /home 200",
    "10.0.0.2 POST /pay 500",
    "10.0.0.3 GET /cart 502",
    "10.0.0.2 GET /pay 503",
]
```

## Sample Output
```python
ips = ["10.0.0.2", "10.0.0.3"]
counts = {"10.0.0.2": 2, "10.0.0.3": 1}
```

## Concept Used
- Parsing server log entries
- Set comprehension for unique IP addresses
- Dictionary comprehension for error counts
- Filtering records using HTTP status codes

## Execution
```powershell
uv run --active python src/suspicious_ips/analyzer.py
```