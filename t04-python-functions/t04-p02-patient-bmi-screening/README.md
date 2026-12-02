# 4.2 · Patient BMI Screening

**Difficulty:** Easy

## Industry Scenario
A clinic app computes BMI at check-in and tags the patient for the doctor.

## Task
Implement `bmi_and_category(weight_kg, height_m) -> tuple[float, str]`.

BMI is calculated using:

`BMI = weight_kg / (height_m ** 2)`

Categories:
- Below 18.5: Underweight
- Below 25: Normal
- Below 30: Overweight
- 30 or above: Obese

Reject non-positive weight or height with `ValueError`.

## Sample Input
```python
bmi_and_category(70, 1.75)
bmi_and_category(95, 1.70)
```

## Sample Output
```text
(22.86, 'Normal')
(32.87, 'Obese')
```

## Concepts Learned
- Returning multiple values using tuples
- Input validation using `ValueError`
- Function parameters and return types

## Execution
```powershell
uv run --active python src/bmi_screening/bmi.py
```