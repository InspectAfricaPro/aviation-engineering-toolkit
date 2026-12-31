# Contributing to Aviation Engineering Toolkit

Thank you for your interest in contributing. This project focuses on practical, well-documented engineering tools for aviation maintenance, reliability, and aerospace research.

## Before You Start

1. Read the [README](README.md) and this guide.
2. Search existing [Issues](https://github.com/InspectAfricaPro/aviation-engineering-toolkit/issues) and [Pull Requests](https://github.com/InspectAfricaPro/aviation-engineering-toolkit/pulls).
3. Open an issue first for significant changes so we can discuss scope and approach.

## What We Welcome

- Bug fixes and improvements to existing tools
- New small, well-scoped tools or modules (especially in reliability, maintenance calculations, data analysis)
- Tests, documentation, examples, and clearer assumptions/limitations
- Refactoring that improves readability or maintainability
- Translations of documentation (if accurate)

## What We Do Not Accept

- Confidential aircraft records, customer data, personal data, credentials, or proprietary OEM documentation
- Code that claims airworthiness approval or regulatory compliance
- Large, unfocused changes without prior discussion

## Development Setup

This repository currently uses Python for most tools.

```bash
git clone https://github.com/InspectAfricaPro/aviation-engineering-toolkit.git
cd aviation-engineering-toolkit
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt   # when available
