# Energy project template

[![CI](https://github.com/pesinsean/energy-project-template/actions/workflows/ci.yml/badge.svg)](https://github.com/pesinsean/energy-project-template/actions/workflows/ci.yml)

A starting point for small Python projects on energy data. It comes with tests, code checks and a place to record where every dataset came from, so a new project can be checked by someone else from the first day.

I used the same layout for [grid-forecast-misses](https://github.com/pesinsean/grid-forecast-misses), which shows what a finished project looks like.

## What's here

| File | What it does |
|---|---|
| `src/energy_project/` | The Python package, with one example: `units.py` turns power (MW) into energy (MWh) |
| `tests/` | Tests for the example |
| `DATA_SOURCES.md` | A table for each dataset's owner, license, units and time zone |
| `docs/PROJECT_README.md` | A README outline for the new project |
| `pyproject.toml` | Package details and settings for the tests and code checks |
| `requirements-lock.txt` | The exact package versions CI installs |
| `.github/` | CI on Python 3.11 and 3.12, monthly dependency updates, and issue and pull request forms |

## Try it

Needs Python 3.11 or newer.

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]" -c requirements-lock.txt
pytest --doctest-modules src tests
ruff check . && ruff format --check .
```

## Start a new project

1. Copy this repository. On GitHub, use the **Use this template** button if it is shown.
2. Rename `src/energy_project`, and change the name everywhere it appears in `pyproject.toml`, `src/` and `tests/`.
3. Move `docs/PROJECT_README.md` to `README.md` and fill it in. Every project README needs a background section, a link to the original work if it can be shared, a method, a check against published numbers and its limits.
4. Add a row to `DATA_SOURCES.md` for each dataset before using it.
5. Update the name and year in `LICENSE`.
6. After adding a package to `pyproject.toml`, rebuild the pinned versions: `uv pip compile pyproject.toml --extra dev --universal --python-version 3.11 --no-annotate -o requirements-lock.txt`

## Why it's set up this way

- **Units and time zones are written down.** Mixing up MW and MWh, or the start and end of an hour, is an easy mistake to make with grid data and a hard one to spot later.
- **Conversions live in one place.** A reviewer can check `units.py` once instead of searching through notebooks.
- **Raw data stays out of the repository.** `data/raw/` is ignored by Git, because many datasets can't be republished.

## About

I started this template in December 2026 for my own energy projects. Built with Claude.

## License

MIT. See [LICENSE](LICENSE).
