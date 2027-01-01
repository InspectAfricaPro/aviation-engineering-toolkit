# Testing

Install development dependencies before running checks:

```bash
python -m pip install -e ".[dev]"
```

Run the test suite and lint checks:

```bash
python -m pytest
python -m ruff check .
```

Run the documentation and bytecode checks:

```bash
python -m compileall -q tools aviation_engineering_toolkit tests examples
python -m mkdocs build --strict
```

On Python 3.14, CI applies the coverage gate:

```bash
python -m pytest --cov=aviation_engineering_toolkit --cov=tools \
  --cov-report=term-missing --cov-fail-under=89
```

Tests cover valid inputs, invalid inputs, boundaries, numerical behavior,
package exports, public API inventory, and workflow policies.

Passing tests establish software behavior only. They do not validate an
engineering model for an aircraft or system.
