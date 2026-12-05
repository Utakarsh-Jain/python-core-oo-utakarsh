# Demonstrate cooperative mixins and method resolution order

from billing import Invoice

invoice_id = int(input("Enter invoice ID: "))

inv = Invoice(invoice_id=invoice_id)
inv.save()

print([cls.__name__ for cls in Invoice.__mro__])
print(inv.log)
