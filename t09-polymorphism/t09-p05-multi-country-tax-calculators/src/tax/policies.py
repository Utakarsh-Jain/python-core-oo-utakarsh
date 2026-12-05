from decimal import Decimal

from tax.base import TaxPolicy
from tax.registry import register


@register("IN")
class IndiaTax(TaxPolicy):
    @property
    def rate(self) -> Decimal:
        return Decimal("0.18")


@register("AE")
class UaeTax(TaxPolicy):
    @property
    def rate(self) -> Decimal:
        return Decimal("0.05")


@register("US-CA")
class CaliforniaTax(TaxPolicy):
    @property
    def rate(self) -> Decimal:
        return Decimal("0.0725")
