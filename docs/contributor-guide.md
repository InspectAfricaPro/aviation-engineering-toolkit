# Contributor Quick Start

## Find work

Choose an open issue with clear acceptance criteria. Comment before beginning
substantial work so scope and ownership can be confirmed.

## Set up

```bash
git clone https://github.com/salehmahamathissene/aviation-engineering-toolkit.git
cd aviation-engineering-toolkit
python -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
```

## Validate

```bash
python -m pytest
python -m ruff check .
python -m compileall -q tools aviation_engineering_toolkit tests examples
python -m mkdocs build --strict
```

## Submit

Keep changes focused, include tests and documentation, and use the pull-request
template. Do not include confidential aircraft records, credentials, customer
data, or proprietary documentation.
