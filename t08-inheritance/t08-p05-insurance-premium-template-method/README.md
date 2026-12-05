# 8.5 – Insurance Premium Engine with Template Method

## Objective
Implement an insurance premium calculation engine using the Template Method design pattern and abstract classes.

## Project Structure
```text
t08-p05-insurance-premium-template-method/
├── src/
│   └── insurance/
│       ├── __init__.py
│       ├── policy.py
│       ├── health.py
│       └── motor.py
├── main.py
├── pyproject.toml
├── requirements.txt
└── README.md
```

## Implementation

### Policy
- Abstract base class defining the premium calculation workflow.
- `premium()` calls `base_premium()`, `risk_loading()` and `discounts()`.
- Subclasses implement the abstract calculation methods.

### HealthPolicy
- Base premium: 1% of the sum insured.
- Adds 20% of base premium when the policyholder is aged 40 or above.
- Adds 30% of base premium for smokers.

### MotorPolicy
- Base premium: 3% of the Insured Declared Value (IDV).
- Deducts the applicable No Claim Bonus (NCB) percentage from the base premium.

## Sample Calculation

**Health Policy**
- Age: 45
- Sum insured: Rs. 5,00,000
- Smoker: Yes
- Base premium: Rs. 5,000
- Risk loading: Rs. 2,500
- Final premium: **Rs. 7,500**

**Motor Policy**
- IDV: Rs. 6,00,000
- NCB: 20%
- Base premium: Rs. 18,000
- Discount: Rs. 3,600
- Final premium: **Rs. 14,400**

## Run

From this problem's directory:

```powershell
$env:PYTHONPATH = "src"
python main.py
```

## Quality Checks

Run from the Topic 8 directory:

```powershell
uv run --active python -m black --check .\t08-p05-insurance-premium-template-method
uv run --active ruff check .\t08-p05-insurance-premium-template-method
uv run --active ruff format --check .\t08-p05-insurance-premium-template-method
uv run --active mypy --strict .\t08-p05-insurance-premium-template-method\src
```

## Concepts Covered
- Abstract base classes
- Inheritance and method overriding
- Template Method design pattern
- Reusable calculation workflows