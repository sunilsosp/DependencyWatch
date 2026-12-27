# DependencyWatch

Offline exact-version dependency inventory comparison with a local advisory list.

## Purpose

A standalone Python 3.11+ cybersecurity learning project for authorized environments. It processes local files or sample input and reports observations without accessing external systems.

## Run

Clone this repository and run from its root. No third-party packages are required.

```bash
python main.py requirements.txt advisories.json
```

## Tests

```bash
python -m unittest -v
```

## Limitations

Not a comprehensive vulnerability scanner. No live advisory database or dependency resolution; only exact supplied versions.

## Repository structure

- `main.py` — command-line utility and analysis functions
- `test_main.py` — unit tests
- Sample files (where applicable) — synthetic input, not real user data

Created as a portfolio learning project; review and extend the implementation as part of your own practice.
