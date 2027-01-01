# Code Standards

The repository uses Python 3.11-compatible syntax and keeps configuration in
`pyproject.toml`.

## Python

- Follow existing module, class, function, and test naming.
- Keep public behavior explicit and type-safe.
- Validate booleans and numeric types consistently.
- Use finite-real validation for engineering inputs.
- Preserve public API compatibility.
- Do not silently change calculation behavior.

## Documentation

- Document purpose, formula, units, constraints, return values, exceptions,
  assumptions, limitations, and a working example for calculations.
- Distinguish software tests from engineering validation.
- Avoid claims of regulatory approval or operational suitability.

## Changes

- Keep changes focused and independently reviewable.
- Add tests for introduced or corrected behavior.
- Update public API inventory or documentation when public interfaces change.
- Run the repository checks described in [Testing](testing.md).
