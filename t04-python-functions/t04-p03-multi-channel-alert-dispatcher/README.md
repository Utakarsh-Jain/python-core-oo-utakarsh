# 4.3 · Multi-Channel Alert Dispatcher

**Difficulty:** Intermediate

## Industry Scenario
An operations team sends the same alert to many on-call engineers through different channels, sometimes with extra metadata such as region or ticket ID.

## Task
Implement:

`notify(channel, message, *recipients, priority='normal', **metadata) -> list[dict]`

Return one dispatch record per recipient. Copy the supplied metadata into every record.

## Sample Input
```python
notify("sms", "Server down", "ops1", "ops2", priority="high", region="south")
```

## Sample Output
```python
[
    {
        "channel": "sms",
        "to": "ops1",
        "msg": "Server down",
        "priority": "high",
        "region": "south",
    },
    {
        "channel": "sms",
        "to": "ops2",
        "msg": "Server down",
        "priority": "high",
        "region": "south",
    },
]
```

## Concepts Learned
- Variable-length positional arguments (`*args`)
- Keyword-only arguments
- Variable-length keyword arguments (`**kwargs`)
- Returning lists of dictionaries

## Execution
```powershell
uv run --active python src/alert_dispatcher/dispatcher.py
```