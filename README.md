# sp042-code — Radio node helper (invented demo data)

The code repo of the **invented** SP-042 demo project for SP Workbench. A tiny Python
package; nothing here runs on a real node.

- `src/radio_helper/` — the package
- `tests/unit/` — unit tests (CI job `unit-tests`)
- `blocktest/` — blocktests, named after the spec test points (CI job `blocktest`)

Every pull request title and direct commit message starts with the spec ID
(`FS-01.2: ...`). Built by `demo/seed.py` with back-dated history.

    PYTHONPATH=src python -m unittest discover -s tests/unit
    PYTHONPATH=src python -m unittest discover -s blocktest
