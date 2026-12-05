# Cooperative mixins for hospital invoice processing

from billing.base import Base


class AuditMixin(Base):
    def save(self) -> None:
        self.log.append("audit:begin")
        super().save()


class TimestampMixin(Base):
    def save(self) -> None:
        self.log.append("timestamp:set")
        super().save()


class SoftDeleteMixin(Base):
    def save(self) -> None:
        self.log.append("softdelete:check")
        super().save()
