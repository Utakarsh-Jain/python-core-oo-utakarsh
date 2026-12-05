from decimal import Decimal

from money import Money

from tax import UnknownRegionError, tax_for

transactions = [
    ("IN", Money(Decimal(1000), "INR")),
    ("AE", Money(Decimal(1000), "AED")),
    ("US-CA", Money(Decimal(1000), "USD")),
]

for region, amount in transactions:
    print(tax_for(region, amount))

try:
    tax_for("UK", Money(Decimal(1000), "GBP"))
except UnknownRegionError as error:
    print(error)
