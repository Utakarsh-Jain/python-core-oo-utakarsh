# Alert system using inheritance


class InheritanceAlert:
    channel = ""
    priority = ""

    def send(self, message: str) -> str:
        return f"{self.channel}[{self.priority}]: {message}"


class NormalEmailAlert(InheritanceAlert):
    channel = "EMAIL"
    priority = "NORMAL"


class UrgentEmailAlert(InheritanceAlert):
    channel = "EMAIL"
    priority = "URGENT"


class NormalSmsAlert(InheritanceAlert):
    channel = "SMS"
    priority = "NORMAL"


class UrgentSmsAlert(InheritanceAlert):
    channel = "SMS"
    priority = "URGENT"


class NormalSlackAlert(InheritanceAlert):
    channel = "SLACK"
    priority = "NORMAL"


class UrgentSlackAlert(InheritanceAlert):
    channel = "SLACK"
    priority = "URGENT"
