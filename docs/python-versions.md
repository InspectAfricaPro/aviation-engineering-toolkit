# Supported Python Versions

The package metadata supports Python 3.11 through 3.14.

The CI workflow tests supported minor versions on Ubuntu and runs public-import
smoke tests on Windows and macOS using Python 3.14.

## Compatibility guidance

- Use a supported Python 3.11–3.14 interpreter.
- Create a virtual environment before installing development tools.
- Runtime package dependencies are currently empty.
- Development dependencies are declared in `pyproject.toml` under the `dev`
  optional dependency group.

See [Installation](installation.md) for setup commands.
