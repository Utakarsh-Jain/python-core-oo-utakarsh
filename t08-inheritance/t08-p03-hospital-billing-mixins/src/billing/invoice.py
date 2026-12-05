# Invoice model combining cooperative mixins

from billing.base import Base
from billing.mixins import AuditMixin, SoftDeleteMixin, TimestampMixin


class Invoice(AuditMixin, TimestampMixin, SoftDeleteMixin, Base):
    def __init__(self, invoice_id: int) -> None:
        self.invoice_id = invoice_id
        self.log: list[str] = []
