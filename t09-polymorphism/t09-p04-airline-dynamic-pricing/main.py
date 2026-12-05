from pricing import EarlyBird, LastMinute, Loyalty, price

base = float(input("Enter base fare: "))
days = int(input("Enter days to departure: "))
tier = input("Enter loyalty tier: ")

context = {
    "days_to_departure": days,
    "tier": tier,
}

strategies = [EarlyBird(), LastMinute(), Loyalty()]

final_price = price(base, context, strategies)

print(f"Final ticket price: {final_price:.2f}")
