# Accounting Project

Simple, opinionated accounting ledger starter project.

Quickstart

1. Create a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

2. Install dev deps and run tests:

```powershell
pip install -r requirements.txt
pytest -q
```

Files created:
- `src/accounting/ledger.py` — core Ledger class
- `tests/test_ledger.py` — basic unit tests
- `.github/workflows/ci.yml` — GitHub Actions CI

Next steps:
- `git init` and commit
- Expand domain models (Accounts, Entries, Reports)
- Integrate persistence and CLI or web UI
