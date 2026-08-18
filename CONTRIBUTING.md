# Contributing

Thanks for contributing to plugforge! Please:

1. Fork the repo and create a feature branch.
2. Keep the core (`plugforge/`) stdlib-only; put optional deps in `[full]` extras.
3. Add tests under `tests/` and run `python -m pytest -q`.
4. Run `python -m compileall -q plugforge` before committing.
5. Sign your commits and open a PR with a clear description.

## Code style

- Python 3.9+ compatible.
- Prefer stdlib; avoid heavyweight deps in the core.
- Document public functions with docstrings.
