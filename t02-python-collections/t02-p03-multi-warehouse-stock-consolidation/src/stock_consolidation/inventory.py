"""Consolidate stock quantities from multiple warehouses."""

import ast


def consolidate_stock(
    wh_a: dict[str, int],
    wh_b: dict[str, int],
    reorder_level: int,
) -> tuple[dict[str, int], list[str]]:
    """Merge warehouse stock and return sorted low-stock SKUs."""
    # Start with a copy to preserve the original warehouse inventory.
    merged = wh_a.copy()

    # Add quantities for matching SKUs from the second warehouse.
    for sku, quantity in wh_b.items():
        merged[sku] = merged.get(sku, 0) + quantity

    # Identify SKUs that have reached or fallen below the reorder level.
    low_stock = sorted(
        sku for sku, quantity in merged.items() if quantity <= reorder_level
    )

    return merged, low_stock


if __name__ == "__main__":
    warehouse_a = ast.literal_eval(input("Enter Warehouse A stock: "))
    warehouse_b = ast.literal_eval(input("Enter Warehouse B stock: "))
    reorder_level = int(input("Enter reorder level: "))

    merged, low_stock = consolidate_stock(
        warehouse_a,
        warehouse_b,
        reorder_level,
    )

    print("Merged stock:", merged)
    print("Low stock:", low_stock)
