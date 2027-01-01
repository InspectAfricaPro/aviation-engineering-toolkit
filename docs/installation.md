# Installation

## Runtime installation

Clone the canonical repository and install the project in a virtual environment:

```bash
git clone https://github.com/InspectAfricaPro/aviation-engineering-toolkit.git
cd aviation-engineering-toolkit
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -e .
```

On Windows Command Prompt:

```text
.venv\Scripts\activate
python -m pip install --upgrade pip
python -m pip install -e .
```

The runtime package declares no third-party dependencies.

## Development installation

Install the development extra to run tests, linting, packaging checks, and
documentation builds:

```bash
python -m pip install -e ".[dev]"
```

## Verify the installation

```python
from aviation_engineering_toolkit.analysis import mtbf_hours

assert mtbf_hours(100.0, 2) == 50.0
```
