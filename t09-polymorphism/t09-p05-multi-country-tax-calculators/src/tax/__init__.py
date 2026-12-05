from tax.base import TaxPolicy
from tax.calculator import UnknownRegionError, tax_for
from tax.policies import CaliforniaTax, IndiaTax, UaeTax
from tax.registry import register

__all__ = [
    "CaliforniaTax",
    "IndiaTax",
    "TaxPolicy",
    "UaeTax",
    "UnknownRegionError",
    "register",
    "tax_for",
]
