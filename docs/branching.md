# Branching and Commit Guide

## Branches

- `main` is the protected integration branch.
- Create a focused topic branch from `main`.
- Use a short descriptive prefix such as `fix/`, `docs/`, `test/`, or `feat/`.

## Commits

- Keep commits focused and independently reviewable.
- Use imperative commit subjects under 72 characters.
- Explain compatibility or engineering impact in the commit body when relevant.
- Include the required co-author trailer when using Copilot.

## Pull requests

- Keep pull requests focused on one technical objective.
- Include tests and documentation for behavior changes.
- Preserve public APIs unless a compatibility break is explicitly discussed.
- Resolve CI failures rather than weakening checks.
- Do not merge without required reviews and passing checks.
