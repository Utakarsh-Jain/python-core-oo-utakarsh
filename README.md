# Topic 6 - Virtual Environments and pip

## Overview

This topic focuses on Python environment management, dependency installation, reproducible builds, dependency conflict resolution, and supply-chain security.

## Project Structure

```text
t06-virtual-environments-and-pip/
│
├── t06-p01-new-developer-onboarding-environment/
├── t06-p02-reproducible-build-for-deployment/
├── t06-p03-separating-runtime-and-developer-dependencies/
├── t06-p04-resolving-a-dependency-conflict/
└── t06-p05-supply-chain-security-audit-and-hash-locked-install/
```

## Practical Exercises

### P01 – New Developer Onboarding Environment

**Objective:** Create an isolated Python environment and install project dependencies.

**Concepts practiced:**
- Creating virtual environments
- Activating and deactivating environments
- Installing packages using pip
- Managing dependencies with `requirements.txt`
- Verifying installed packages

**Tools:** Python, venv, pip

### P02 – Reproducible Build for Deployment

**Objective:** Recreate a Python environment using a dependency list and verify that both environments contain identical packages.

**Concepts practiced:**
- Capturing dependencies using `pip freeze`
- Installing dependencies from `requirements.txt`
- Creating multiple virtual environments
- Comparing installed package versions
- Reproducible environment setup

**Tools:** Python, pip, PowerShell

### P03 – Separating Runtime and Developer Dependencies

**Objective:** Separate application dependencies from development-only dependencies using `pyproject.toml`.

**Concepts practiced:**
- Python project configuration
- PEP 621 project metadata
- Runtime dependencies
- Optional development dependencies
- Installing local projects
- Installing optional dependency groups

**Tools:** Python, pip, setuptools, pytest, Ruff, mypy

### P04 – Resolving a Dependency Conflict

**Objective:** Identify and resolve incompatible package requirements between dependencies.

**Concepts practiced:**
- Dependency version conflicts
- Package version constraints
- Installing packages with `--no-deps`
- Managing constraints using `constraints.txt`
- Upgrading incompatible dependencies
- Validating dependencies using `pip check`

**Tools:** Python, pip, `constraints.txt`

### P05 – Supply Chain Security Audit and Hash-Locked Install

**Objective:** Audit dependencies for known vulnerabilities and create a reproducible installation using pinned versions and package hashes.

**Concepts practiced:**
- Dependency security auditing
- Generating hash-locked requirements
- SHA-256 package verification
- Installing dependencies with `--require-hashes`
- Auditing locked dependencies
- Continuous integration security checks

**Tools:** Python, pip, pip-tools, pip-audit, GitHub Actions

**Verification results:**
- No known vulnerabilities found during the dependency audit.
- Hash-locked installation completed successfully.
- `pip check` reported no broken requirements.

## Technologies and Tools

- Python 3.11
- pip
- venv
- uv
- requirements.txt
- pyproject.toml
- constraints.txt
- pip-tools
- pip-audit
- Git and GitHub Actions

## Key Learnings

1. Create and manage isolated Python environments.
2. Install and manage project dependencies.
3. Reproduce environments across different setups.
4. Separate runtime and development dependencies.
5. Identify and resolve dependency conflicts.
6. Audit dependencies for known security vulnerabilities.
7. Generate hash-locked dependency files.
8. Verify package integrity during installation.
9. Integrate dependency security checks into CI workflows.

## Conclusion

Successfully completed all five practical exercises covering Python virtual environments, package management, reproducible installations, dependency conflict resolution, and supply-chain security.
