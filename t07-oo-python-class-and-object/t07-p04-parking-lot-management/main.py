# Manage parking operations using user input

from parking import InvalidTicketError, LotFullError, ParkingLot

capacity = int(input("Enter parking lot capacity: "))
lot = ParkingLot(capacity)

while True:
    print("\n1. Park vehicle")
    print("2. Leave parking")
    print("3. Check available slots")
    print("4. Exit")

    choice = input("Enter choice: ")

    try:
        if choice == "1":
            plate = input("Enter vehicle number: ")
            ticket_id = lot.park(plate)
            print("Ticket ID:", ticket_id)

        elif choice == "2":
            ticket_id = int(input("Enter ticket ID: "))
            hours = int(input("Enter parking hours: "))
            fee = lot.leave(ticket_id, hours)
            print("Parking fee:", fee)

        elif choice == "3":
            print("Available slots:", lot.available_slots)

        elif choice == "4":
            break

        else:
            print("Invalid choice")

    except (LotFullError, InvalidTicketError, ValueError) as error:
        print(f"{type(error).__name__}: {error}")
