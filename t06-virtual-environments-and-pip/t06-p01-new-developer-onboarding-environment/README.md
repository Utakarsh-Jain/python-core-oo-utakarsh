# T06-P01 – New Developer Onboarding Environment

## Description
Created an isolated Python virtual environment for a project and installed the Requests library without modifying the system Python environment.

## Tasks Completed
- Created a virtual environment using `python -m venv`.
- Activated the virtual environment in Windows PowerShell.
- Installed the Requests package using pip.
- Verified the active Python interpreter.
- Verified installed packages using `pip list`.

## Commands Used

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install requests
python -c "import sys; print(sys.executable)"
python -m pip --version
python -m pip list
```

## Verification
- Python interpreter: `.venv\Scripts\python.exe`
- pip version: 24.0
- Requests version: 2.34.2

The interpreter path confirms that the project uses its own virtual environment rather than the system Python installation.

## Industry Skills Learned
- Project-level environment isolation
- Virtual environment creation and activation
- Package installation using pip
- Interpreter and dependency verification

## Author
**Utakarsh Jain**