# Topic 5 - Python Modules

## Overview
This topic focuses on organizing Python code into reusable modules and packages, managing imports, designing public APIs, and loading modules dynamically.

## Problems Completed

### 5.1 - Signup Form Validators Module
**Folder:** `t05-p01-signup-form-validators-module`

- Created reusable email and password validation functions.
- Imported validators into the signup module.
- Returned combined validation results with error messages.

### 5.2 - Logistics Unit Conversion Module
**Folder:** `t05-p02-logistics-unit-conversion-module`

- Created module-level conversion constants.
- Implemented kilometre-to-mile and kilogram-to-pound conversions.
- Used the `if __name__ == "__main__":` guard.
- Supported both importing and command-line execution.

### 5.3 - E-Commerce Toolkit Package Layout
**Folder:** `t05-p03-e-commerce-toolkit-package-layout`

- Organized code into pricing and inventory sub-packages.
- Implemented GST, discount, and stock functions.
- Exposed `calculate_total` through the top-level `__init__.py`.
- Used relative imports and a public API.

### 5.4 - Payment Provider Loader from Configuration
**Folder:** `t05-p04-payment-provider-loader-from-configuration`

- Created separate Razorpay and Stripe provider modules.
- Used `importlib.import_module` for dynamic imports.
- Implemented configuration-driven provider loading.
- Created `ProviderNotFoundError` for unsupported providers.

### 5.5 - Fixing a Circular Import in a Banking Package
**Folder:** `t05-p05-fixing-circular-import-banking-package`

- Reproduced a circular import between account and transaction modules.
- Fixed it using shared types in `bank/types.py`.
- Implemented an alternative solution using `typing.TYPE_CHECKING` and string annotations.
- Compared both approaches and documented the preferred solution.

## Concepts Learned

- Creating reusable Python modules
- Module-level constants and functions
- `if __name__ == "__main__"` guard
- Python packages and sub-packages
- `__init__.py` and public APIs
- Absolute and relative imports
- Dynamic imports using `importlib`
- Configuration-driven module loading
- Circular import problems and solutions
- `typing.TYPE_CHECKING`
- Dependency direction and package design

## Development Tools

- Python 3.11+
- uv
- Black
- Ruff
- Mypy

## Code Quality

All five problems were checked using Black, Ruff, and strict Mypy checks where applicable. The intentionally broken circular-import example in Problem 5.5 is excluded from Mypy checks.

## Author

**Utakarsh Jain**
