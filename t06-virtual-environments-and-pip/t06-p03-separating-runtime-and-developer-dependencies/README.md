# 6.3 - Separating Runtime and Developer Dependencies

## Objective
Separate runtime dependencies from developer-only dependencies using optional dependency groups in `pyproject.toml`.

## Industry Scenario
The production container was larger than necessary because testing and linting tools were installed alongside runtime packages. This task demonstrates how to keep production environments lean.

## Project Structure

```text
t06-p03-separating-runtime-and-developer-dependencies/
├── .venv/
├── pyproject.toml
└── README.md
```

## Dependency Configuration

The `pyproject.toml` file declares:

### Runtime Dependencies
- `requests`

### Development Dependencies
- `pytest`
- `ruff`
- `mypy`

Development dependencies are configured under `[project.optional-dependencies]` using the `dev` group.

## Setup

Create and activate a virtual environment:

```powershell
uv venv .venv --python 3.11 --seed
.\.venv\Scripts\Activate.ps1
```

## Installation

### 1. Install Runtime Dependencies Only

```powershell
python -m pip install .
```

Check the installed pytest package count:

```powershell
(python -m pip list --format=freeze | Select-String -Pattern "^pytest==").Count
```

**Expected Output:**
```text
0
```

### 2. Install Development Dependencies

```powershell
python -m pip install ".[dev]"
```

Check the pytest package count again:

```powershell
(python -m pip list --format=freeze | Select-String -Pattern "^pytest==").Count
```

**Expected Output:**
```text
1
```

## Verification Results

| Installation | pytest Count |
|---|---:|
| Runtime installation (`pip install .`) | 0 |
| Development installation (`pip install ".[dev]"`) | 1 |

Both installation scenarios were executed successfully.

## Key Concepts Learned
- Declaring runtime dependencies in `pyproject.toml`.
- Configuring optional dependency groups.
- Installing development dependencies using `.[dev]`.
- Separating production and development environments.
- Reducing unnecessary packages in production deployments.

## Industry Skill
Managing optional dependency groups to build lean production environments and avoid installing unnecessary developer tools in production containers.