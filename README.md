# uv dynamic requires-python test fixture

This repository contains source distributions used by uv integration tests.

- `static/` declares `requires-python` in `pyproject.toml`.
- `dynamic/` provides the same value through a Hatch metadata hook.

Both packages expose a command that prints the running Python version.
