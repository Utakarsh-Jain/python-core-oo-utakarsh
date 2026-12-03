# P01 – Savings Account Basics

## Objective

Create a basic savings account using an `Account` class that manages account details, deposits, and withdrawals while preventing invalid transactions and overdrafts.

## Project Structure

```text
t07-p01-savings-account-basics/
│
├── src/
│   └── account/
│       ├── __init__.py
│       └── account.py
│
├── main.py
├── pyproject.toml
├── requirements.txt
└── README.md
```

## Implementation

### Account Class

Implemented the `Account` class with the following attributes and methods:

- `owner`: Stores the account holder's name.
- `balance`: Stores the current account balance.
- `deposit(amount)`: Adds money to the account.
- `withdraw(amount)`: Withdraws money after validating the amount and available balance.

### Validation Rules

- Reject zero or negative deposit amounts.
- Reject zero or negative withdrawal amounts.
- Prevent withdrawals exceeding the available balance.
- Raise `ValueError` when a transaction violates these rules.

### User Input

The `main.py` program accepts the account holder's name, opening balance, deposit amount, and withdrawal amount through user input.

## Sample Execution

```text
Enter account owner: Asha
Enter opening balance: 1000
Enter deposit amount: 500
Balance after deposit: 1500.0
Enter withdrawal amount: 200
Current balance: 1300.0
```

For an insufficient balance:

```text
Enter withdrawal amount: 5000
ValueError: Insufficient balance
```

## Setup and Execution

Activate the shared Topic 7 virtual environment from the topic root:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install the exercise dependencies:

```powershell
uv pip install -r requirements.txt
```

Run the program from the exercise directory:

```powershell
$env:PYTHONPATH = "src"
python main.py
```

## Code Quality Checks

Run these commands from the Topic 7 root:

```powershell
uv run --active python -m black --check .\t07-p01-savings-account-basics
uv run --active ruff check .\t07-p01-savings-account-basics
uv run --active ruff format --check .\t07-p01-savings-account-basics
uv run --active mypy --strict .\t07-p01-savings-account-basics\src
```

## Concepts Practiced

- Classes and objects
- Constructors and instance attributes
- Instance methods
- Encapsulation
- State management
- Input validation
- Exception handling using `ValueError`

## Industry Skill Learned

Encapsulating account state and transaction rules inside an object to prevent invalid operations and maintain consistent account balances.