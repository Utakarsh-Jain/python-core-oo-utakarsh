# 9.1 - Flooring Cost Estimator for Mixed Room Shapes

## Objective
Build a flooring cost estimator using polymorphism, inheritance, and method overriding. The estimator calculates areas and flooring costs for rectangular, circular, and triangular rooms without checking individual shape types.

## Project Structure

```text
t09-p01-flooring-cost-estimator/
├── src/
│   └── flooring/
│       ├── __init__.py
│       ├── shapes.py
│       └── estimator.py
├── main.py
├── pyproject.toml
├── requirements.txt
└── README.md
```

## Implementation

### Shape
- Base class defining the common `area()` interface.
- Subclasses override `area()` with their own calculations.

### Rectangle
- Accepts length and width.
- Calculates area using length × width.

### Circle
- Accepts radius.
- Calculates area using π × radius².

### Triangle
- Accepts base and height.
- Calculates area using ½ × base × height.

### estimate_cost()
- Accepts a list of shapes and a flooring rate per square metre.
- Calls `area()` on every shape without checking its type.
- Returns individual areas, total area, and total flooring cost.

## Sample Input

```python
shapes = [
    Rectangle(5, 4),
    Circle(2),
    Triangle(base=6, height=3),
]

estimate_cost(shapes, rate_per_sqm=50)
```

## Expected Output

```text
Areas: [20.0, 12.57, 9.0]
Total area: 41.57
Total flooring cost: 2078.32
```

## Run

From this problem's directory:

```powershell
$env:PYTHONPATH = "src"
python main.py
```

Enter the following values:

```text
5
4
2
6
3
50
```

## Quality Checks

Run from the Topic 9 directory:

```powershell
uv run --active python -m black --check .\t09-p01-flooring-cost-estimator
uv run --active ruff check .\t09-p01-flooring-cost-estimator
uv run --active ruff format --check .\t09-p01-flooring-cost-estimator
uv run --active mypy --strict .\t09-p01-flooring-cost-estimator\src
```

## Concepts Covered
- Polymorphism
- Inheritance
- Method overriding
- Common interfaces
- Writing reusable code without explicit type checking