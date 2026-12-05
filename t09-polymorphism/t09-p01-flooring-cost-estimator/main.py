# Calculate flooring costs using user input

from flooring import Circle, Rectangle, Triangle, estimate_cost

length = float(input("Enter rectangle length: "))
width = float(input("Enter rectangle width: "))
radius = float(input("Enter circle radius: "))
base = float(input("Enter triangle base: "))
height = float(input("Enter triangle height: "))
rate = float(input("Enter flooring rate per sqm: "))

try:
    shapes = [
        Rectangle(length, width),
        Circle(radius),
        Triangle(base, height),
    ]

    areas, total_area, cost = estimate_cost(shapes, rate)

    print("Areas:", areas)
    print("Total area:", total_area)
    print("Total flooring cost:", cost)

except ValueError as error:
    print(f"ValueError: {error}")
