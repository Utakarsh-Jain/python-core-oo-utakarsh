# Alert system using composition


class Channel:
    name = ""


class EmailChannel(Channel):
    name = "EMAIL"


class SmsChannel(Channel):
    name = "SMS"


class SlackChannel(Channel):
    name = "SLACK"


class Priority:
    name = ""


class Normal(Priority):
    name = "NORMAL"


class Urgent(Priority):
    name = "URGENT"


class Alert:
    def __init__(self, channel: Channel, priority: Priority) -> None:
        self.channel = channel
        self.priority = priority

    def send(self, message: str) -> str:
        return f"{self.channel.name}[{self.priority.name}]: {message}"
