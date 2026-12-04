# i2p-pilot-stdlib

Pilot repo for the Issue-to-PR new-project flow. It tests the path from an approved spec to small, proven pull requests.

- Language: Python 3, standard library only. No dependencies, no install step.
- Verify command: `python3 -P -m unittest discover`
- Default branch: `main`. Changes land only through pull requests; the owner merges.

## Layout

- `pilot/` the package. `pilot/__init__.py` holds `VERSION`.
- `tests/` unit tests. Discovery runs everything named `test*.py` under this folder.
