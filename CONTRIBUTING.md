# Contributing to Aviation Engineering Toolkit

Contributions are welcome when they improve a clearly defined engineering or
software objective.

## Before You Start

1. Read the [README](README.md) and this guide.
2. Search existing issues and pull requests.
3. Open an issue before starting a significant change.
4. State the intended use, assumptions, validation approach, and known
   limitations of an engineering change.

## What We Welcome

- Bug fixes and focused improvements to existing tools.
- Small, well-scoped tools or modules.
- Tests, examples, documentation, and clearer assumptions or limitations.
- Refactoring that improves readability or maintainability without changing
  behavior unintentionally.

## What We Do Not Accept

- Confidential aircraft records, customer data, personal data, credentials,
  or proprietary OEM documentation.
- Code or documentation that claims airworthiness approval or regulatory
  compliance.
- Large, unfocused changes without prior discussion.

## Development Setup

This repository supports Python 3.11 through 3.14. CI tests each supported
minor version.

```bash
git clone https://github.com/InspectAfricaPro/aviation-engineering-toolkit.git
cd aviation-engineering-toolkit
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
```

On Windows, activate the environment with:

```text
.venv\Scripts\activate
```

Run the checks before submitting:

```bash
python -m pytest
python -m ruff check .
python -m compileall -q tools tests examples
python -m build
```

Pull requests targeting `main` run the full Python 3.11–3.14 matrix, Ruff,
bytecode compilation, example execution, package builds, and an installed-wheel
smoke test on Python 3.14. The pull request must have a successful `CI success`
status check before merge. Keep changes focused and resolve CI failures rather
than removing or weakening checks.

Run the example when changing reliability functionality:

```bash
python examples/reliability_example.py
```

## Engineering Changes

For calculations, include:

- the equation or method and parameter units;
- assumptions and boundary conditions;
- invalid-input behavior;
- worked examples or references that can be checked independently;
- tests for valid inputs, invalid inputs, boundaries, and mathematical
  properties; and
- a clear statement of limitations.

Do not describe reference models as universal representations of aircraft
systems or as approved maintenance data.

## Pull Requests

Use a focused pull request that explains:

- the problem and proposed change;
- compatibility implications;
- engineering assumptions;
- test coverage; and
- documentation changes.

Keep public function names stable unless a compatibility break is necessary
and explicitly discussed.

## Choosing Work

- Start with an open issue labeled `good first issue` or `help wanted`.
- Comment before beginning substantial work so maintainer feedback can confirm
  scope and avoid duplicate effort.
- Keep changes small enough to review independently.
- Add tests and documentation for behavior changes.
- Do not submit confidential aircraft records, customer data, credentials, or
  proprietary OEM documentation.

## Contributor Expectations

- Follow the repository's existing Python and documentation style.
- Run pytest, Ruff, compilation checks, and the reliability example locally.
- Keep pull requests focused on one technical objective.
- Respond to review feedback and update tests or documentation as requested.
- Do not use a pull request to claim regulatory approval or airworthiness.

## Data and Security

Do not submit sensitive or confidential data. Report suspected
vulnerabilities through [SECURITY.md](SECURITY.md), not public issues.
