# Electrical Properties of Materials — Python Codes

Computational solutions to problems from the course *Electrical Properties of Materials* (semiconductor physics and materials science). Each module is self-contained: problem statement, theory, solution method, clean Python code, tests and publication-style figures.

## Modules

| # | Module | Topic | Status |
|---|--------|-------|--------|
| 01 | [`01_crystal_structures`](01_crystal_structures) | BCC / FCC lattice parameter, atomic radius, atomic concentration | Complete |

New modules are added one per commit, following the same layout.

## Repository layout

```
.
├── README.md
├── requirements.txt
└── NN_module_name/
    ├── README.md        # problem, theory, solution process, results
    ├── *.py             # calculation, plotting, command-line entry point
    ├── test_*.py        # unit tests
    └── figures/         # generated figures
```

## Quick start

```bash
git clone <this-repository-url>
cd <repository-folder>
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cd 01_crystal_structures
python main.py --survey
```

## Conventions

- SI units internally; unit conversions are explicit and tested.
- Physics in `*.py` calculation modules, plotting separated from computation.
- Every module ships with a validation against tabulated literature values.
