# Development Environment

Use Python 3.11 or newer. The project tests Python 3.11–3.14.

```bash
git clone https://github.com/InspectAfricaPro/aviation-engineering-toolkit.git
cd aviation-engineering-toolkit
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
```

## Useful checks

```bash
python -m pytest
python -m ruff check .
python -m compileall -q tools aviation_engineering_toolkit tests examples
python -m mkdocs build --strict
```

The full CI workflow also checks package builds, public API inventory changes,
coverage on Python 3.14, workflow policies, and public import behavior.
