# P01 – Vehicle Rental Pricing

## Objective

Implement a vehicle rental pricing system using object-oriented Python inheritance. Cars include mandatory daily insurance charges, while bikes are charged only their daily rental rate.

## Project Structure

```text
t08-p01-vehicle-rental-pricing/
│
├── src/
│   └── vehicle/
│       ├── __init__.py
│       └── vehicle.py
│
├── main.py
├── pyproject.toml
├── requirements.txt
└── README.md
```

## Implementation

### Vehicle Base Class

The `Vehicle` class provides common rental functionality.

- `name`: Stores the vehicle name.
- `daily_rate`: Stores the daily rental charge.
- `rent_cost(days)`: Calculates the rental cost based on the number of days.

### Car Subclass

The `Car` class inherits from `Vehicle`.

- Daily rental rate: Rs. 2,000
- Mandatory insurance: Rs. 300 per day
- Uses `super()` to initialize the parent class.
- Overrides `rent_cost()` to include insurance charges.

### Bike Subclass

The `Bike` class inherits from `Vehicle`.

- Daily rental rate: Rs. 500
- No additional insurance charges.
- Uses `super()` to initialize the parent class.

## Rental Cost Calculation

**Car:**

```text
Rental Cost = (Daily Rate + Insurance Per Day) × Days
            = (2000 + 300) × 3
            = Rs. 6900
```

**Bike:**

```text
Rental Cost = Daily Rate × Days
            = 500 × 3
            = Rs. 1500
```

## Sample Execution

Input:

```text
Enter car name: Swift
Enter bike name: Splendor
Enter rental days: 3
```

Output:

```text
Car rental cost: 6900
Bike rental cost: 1500
```

## Setup and Execution

Activate the shared Topic 8 virtual environment from the Topic 8 root:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install exercise dependencies:

```powershell
uv pip install -r .\t08-p01-vehicle-rental-pricing\requirements.txt
```

Run from the problem directory:

```powershell
cd .\t08-p01-vehicle-rental-pricing
$env:PYTHONPATH = "src"
python main.py
```

## Code Quality Checks

Run from the Topic 8 root:

```powershell
uv run --active python -m black --check .\t08-p01-vehicle-rental-pricing
uv run --active ruff check .\t08-p01-vehicle-rental-pricing
uv run --active ruff format --check .\t08-p01-vehicle-rental-pricing
uv run --active mypy --strict .\t08-p01-vehicle-rental-pricing\src
```

## Concepts Practiced

- Base classes and subclasses
- Inheritance
- Constructor initialization
- `super()` usage
- Method overriding
- Reusing and specializing parent class behavior
- Input validation and exception handling

## Industry Skill Learned

Applying basic inheritance and method overriding to reuse common vehicle behavior while implementing specialized rental pricing rules for different vehicle types.

## Author

**Utakarsh Jain**