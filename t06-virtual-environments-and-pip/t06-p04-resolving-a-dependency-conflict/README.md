# 6.4 -
 Resolving a Dependency Conflict

## Objective
Create two local Python packages with incompatible dependency requirements, reproduce the conflict using `pip check`, and resolve it by upgrading a package and applying constraints.

## Industry Scenario
Two internal SDKs require incompatible versions of the same library. Ignoring dependency warnings can cause production installation failures.

## Project Structure

```text
t06-p04-resolving-a-dependency-conflict/
├── .venv/
├── legacy-sdk/
│   ├── legacy.py
│   └── pyproject.toml
├── modern-sdk/
│   ├── modern.py
│   └── pyproject.toml
├── constraints.txt
└── README.md
```

## Initial Dependency Requirements

| Package | Version | Dependency |
|---|---|---|
| legacy-sdk | 1.0 | urllib3<2 |
| modern-sdk | 1.0 | urllib3>=2 |

These requirements cannot be satisfied by the same urllib3 version.

## Reproducing the Conflict

Install the older urllib3 version:

```powershell
python -m pip install "urllib3==1.26.18"
```

Install both local packages without resolving their dependencies:

```powershell
python -m pip install --no-deps .\legacy-sdk
python -m pip install --no-deps .\modern-sdk
```

Run the dependency check:

```powershell
python -m pip check
```

The check reports that modern-sdk requires urllib3>=2, but urllib3 1.26.18 is installed.

## Resolving the Conflict

Upgrade legacy-sdk to version 1.1 and update its dependency requirement to `urllib3>=2`.

Configure `constraints.txt`:

```text
urllib3>=2,<3
```

Install a compatible urllib3 version:

```powershell
python -m pip install -c constraints.txt --upgrade "urllib3>=2,<3"
```

Upgrade the local legacy SDK:

```powershell
python -m pip install --no-deps --upgrade .\legacy-sdk
```

## Final Verification

```powershell
python -m pip check
```

**Expected Output:**

```text
No broken requirements found.
```

## Key Concepts Learned
- Understanding dependency version constraints.
- Identifying incompatible package requirements.
- Using `pip check` to detect broken dependencies.
- Upgrading packages to compatible versions.
- Using `constraints.txt` to control dependency versions.
- Understanding why constraints cannot override contradictory package requirements.

## Industry Skill
Reading dependency resolver output and resolving package conflicts methodically for reliable Python deployments.