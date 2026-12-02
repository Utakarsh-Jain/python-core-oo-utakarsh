import json
from typing import TypedDict


class Product(TypedDict):
    name: str
    stock: int


def get_in_stock_products(products: list[Product]) -> list[str]:
    return [product["name"].upper() for product in products if product["stock"] > 0]


def main() -> None:
    products: list[Product] = json.loads(input("Enter products as JSON: "))

    result = get_in_stock_products(products)
    print("In-stock products:", result)


if __name__ == "__main__":
    main()
