# T06-P02 - Reproducible Build for Deployment

## Description
Created a reproducible Python environment by freezing exact dependency versions and installing them into a completely new virtual environment.

## Tasks Completed
- Created the original virtual environment.
- Installed project dependencies.
- Generated `requirements.txt` using `pip freeze`.
- Created a fresh second virtual environment.
- Installed dependencies from `requirements.txt`.
- Compared installed package versions from both environments.

## Commands Used

```powershell
python -m pip freeze > requirements.txt

python -m venv .venv2
.\.venv2\Scripts\Activate.ps1

python -m pip install -r requirements.txt
```

## Environment Comparison

```powershell
.\.venv\Scripts\python.exe -m pip freeze | Sort-Object | Set-Content original.txt

.\.venv2\Scripts\python.exe -m pip freeze | Sort-Object | Set-Content rebuilt.txt

Compare-Object (Get-Content original.txt) (Get-Content rebuilt.txt)
```

## Result
No differences were reported by `Compare-Object`.

Both environments contain identical installed packages and versions.

## Industry Skills Learned
- Dependency version pinning
- Reproducible Python environments
- Installing dependencies from requirements files
- Verifying deployment consistency

## Author
**Utakarsh Jain**