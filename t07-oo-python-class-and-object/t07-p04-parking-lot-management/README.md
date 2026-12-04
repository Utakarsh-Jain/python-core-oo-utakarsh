# P04 - Parking Lot Management

## Objective

Build a parking lot management system using object-oriented Python. The system manages parking capacity, generates unique parking tickets, tracks parked vehicles, and calculates parking fees.

## Project Structure

```text
t07-p04-parking-lot-management/
│
├── src/
│   └── parking/
│       ├── __init__.py
│       └── parking.py
│
├── main.py
├── pyproject.toml
├── requirements.txt
└── README.md
```

## Implementation

### ParkingLot Class

Implemented the `ParkingLot` class with the following features:

- `capacity`: Stores the maximum number of vehicles allowed.
- `_tickets`: Stores active ticket IDs and their vehicle registration numbers.
- `_next_ticket_id`: Maintains the next ticket number, starting from 1.
- `RATE_PER_HOUR`: Class attribute defining the parking charge of Rs. 30 per hour.

### Methods

- `park(plate)`: Parks a vehicle and returns a unique ticket ID.
- `leave(ticket_id, hours)`: Removes a vehicle using its ticket ID and calculates the parking fee.
- `available_slots`: Read-only property that returns the number of currently available parking slots.

### Custom Exceptions

- `LotFullError`: Raised when an attempt is made to park a vehicle in a full parking lot.
- `InvalidTicketError`: Raised when an unknown ticket ID is used.

### Validation

- Parking lot capacity must be positive.
- Parking is rejected when all slots are occupied.
- Leaving with an unknown ticket raises `InvalidTicketError`.
- Parking duration must be positive.

## Sample Execution

Example operations:

```python
lot = ParkingLot(2)

lot.park("TN01AB1234")
lot.park("TN02CD5678")
lot.park("TN03EF9999")
lot.leave(1, hours=3)

print(lot.available_slots)
```

Expected output:

```text
1
2
LotFullError: No free slots
90
1
```

## Parking Fee Calculation

The parking fee is calculated using:

```text
Parking Fee = Number of Hours × Rs. 30
```

For example:

```text
3 hours × Rs. 30 = Rs. 90
```

## Setup and Execution

Activate the shared Topic 7 virtual environment from the Topic 7 root:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install exercise dependencies:

```powershell
uv pip install -r .\t07-p04-parking-lot-management\requirements.txt
```

Run from the exercise directory:

```powershell
cd .\t07-p04-parking-lot-management
$env:PYTHONPATH = "src"
python main.py
```

The program accepts user input to park vehicles, process departures, and check available slots.

## Code Quality Checks

Run from the Topic 7 root:

```powershell
uv run --active python -m black --check .\t07-p04-parking-lot-management
uv run --active ruff check .\t07-p04-parking-lot-management
uv run --active ruff format --check .\t07-p04-parking-lot-management
uv run --active mypy --strict .\t07-p04-parking-lot-management\src
```

## Concepts Practiced

- Stateful object design
- Class and instance attributes
- Encapsulation and private instance state
- Read-only properties using `@property`
- Custom exception classes
- Dictionary-based ticket management
- Input validation and exception handling

## Industry Skill Learned

Designing stateful objects that maintain internal consistency, manage resources, enforce business rules, and handle exceptional conditions using custom exceptions.