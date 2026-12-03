# P05 – Supply Chain Security Audit and Hash-Locked Install

## Objective
Audit Python dependencies for known security vulnerabilities and create a reproducible, hash-verified dependency installation using `pip-audit` and `pip-tools`.

## Project Structure

```text
t06-p05-supply-chain-security-audit-and-hash-locked-install/
│
├── requirements.in
├── requirements.lock
└── README.md
```

## 1. Define Dependencies

Created `requirements.in` containing the project's direct dependency:

```text
requests
```

## 2. Install Security Tools

Installed the required tools inside the development virtual environment:

```powershell
python -m pip install pip-audit pip-tools
```

## 3. Audit Dependencies

Executed the dependency security audit:

```powershell
pip-audit
```

**Audit Result:**

```text
No known vulnerabilities found
```

No vulnerable dependencies were detected, so no security-related package upgrade was required.

## 4. Generate Hash-Locked Requirements

Generated the lock file with pinned dependency versions and SHA-256 hashes:

```powershell
pip-compile --generate-hashes requirements.in --output-file requirements.lock
```

The generated `requirements.lock` includes the resolved dependencies and their hashes.

## 5. Install Using Hash Verification

Created a separate virtual environment for the locked installation:

```powershell
uv venv .venv-locked --python 3.11 --seed
```

Installed dependencies with mandatory hash verification:

```powershell
python -m pip install --require-hashes -r requirements.lock
```

## 6. Verify Installation

Checked the installed dependency consistency:

```powershell
python -m pip check
```

**Result:**

```text
No broken requirements found.
```

## 7. Audit Locked Dependencies

Audited the exact dependency versions recorded in the lock file:

```powershell
pip-audit -r requirements.lock
```

The audit completed without reporting known vulnerabilities.

## 8. Continuous Integration

A GitHub Actions workflow can run `pip-audit` against the locked requirements during pushes and pull requests.

The workflow should be stored at the repository root:

```text
.github/workflows/security-audit.yml
```

## Concepts Practiced

- Python dependency security auditing
- `pip-audit`
- Dependency pinning
- `pip-tools`
- Hash-based dependency verification
- Reproducible installations
- Separate development and locked environments
- GitHub Actions security checks

## Conclusion

Successfully audited Python dependencies, generated a hash-locked requirements file, installed dependencies with hash verification, and verified that the environment contains no broken requirements.