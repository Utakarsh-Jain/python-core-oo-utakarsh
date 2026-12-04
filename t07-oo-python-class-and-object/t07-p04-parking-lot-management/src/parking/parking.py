# Parking lot with ticket tracking and custom exceptions


class LotFullError(Exception):
    """Raised when the parking lot has no free slots."""


class InvalidTicketError(Exception):
    """Raised when a ticket ID does not exist."""


class ParkingLot:
    RATE_PER_HOUR = 30

    def __init__(self, capacity: int) -> None:
        if capacity <= 0:
            raise ValueError("Capacity must be positive")

        self.capacity = capacity
        self._tickets: dict[int, str] = {}
        self._next_ticket_id = 1

    # Park a vehicle and generate a ticket
    def park(self, plate: str) -> int:
        if len(self._tickets) >= self.capacity:
            raise LotFullError("No free slots")

        ticket_id = self._next_ticket_id
        self._tickets[ticket_id] = plate
        self._next_ticket_id += 1

        return ticket_id

    # Remove a vehicle and calculate its parking fee
    def leave(self, ticket_id: int, hours: int) -> int:
        if ticket_id not in self._tickets:
            raise InvalidTicketError("Unknown ticket")

        if hours <= 0:
            raise ValueError("Hours must be positive")

        del self._tickets[ticket_id]
        return self.RATE_PER_HOUR * hours

    # Return the number of free parking slots
    @property
    def available_slots(self) -> int:
        return self.capacity - len(self._tickets)
