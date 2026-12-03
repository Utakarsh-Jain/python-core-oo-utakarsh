# T05-P03 - E-Commerce Toolkit Package Layout

## Description
A modular e-commerce package with pricing and inventory sub-packages.

## Features
- GST calculation
- Discount calculation
- Stock availability checking
- Public API through ecom/__init__.py
- Relative imports

## Run

From the problem directory:

```powershell
$env:PYTHONPATH = "src"
uv run --active python -c "from ecom import calculate_total; print(calculate_total([1000], gst_rate=0.18))"
uv run --active python -c "from ecom.pricing.tax import gst; print(gst(1000))"