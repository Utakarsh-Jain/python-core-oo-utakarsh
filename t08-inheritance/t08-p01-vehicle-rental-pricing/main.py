# Calculate rental prices using user input

from vehicle import Bike, Car

car_name = input("Enter car name: ")
bike_name = input("Enter bike name: ")
days = int(input("Enter rental days: "))

try:
    car = Car(car_name)
    bike = Bike(bike_name)

    print("Car rental cost:", car.rent_cost(days))
    print("Bike rental cost:", bike.rent_cost(days))

except ValueError as error:
    print(f"ValueError: {error}")
