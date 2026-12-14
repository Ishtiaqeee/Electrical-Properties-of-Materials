# Electrical Properties of Materials

Chapter-wise computational companion to the course *Electrical Properties of Materials* (semiconductor physics and materials science): each module pairs a solved problem with clean Python, tests and publication-style figures.

> **Repository model.** This repository is **private** and holds all sources (LaTeX, code, data, figures). Only the compiled PDFs (notes, slides, code-free report) are published to a separate public repository.

## Modules

| # | Module | Topic | Key outputs |
|---|--------|-------|-------------|
| 01 | [`01_crystal_structures`](01_crystal_structures) | BCC and FCC metals | lattice parameter *a*, atomic radius *R*, atomic concentration *C*, packing factor |
| 02 | [`02_diamond_cubic_silicon`](02_diamond_cubic_silicon) | Diamond-cubic Si, Ge, C | *a*, bond length, atomic density, APF, planar densities (100)/(110)/(111) |
| 03 | [`03_intrinsic_carriers`](03_intrinsic_carriers) | Intrinsic Si, Ge, GaAs | E<sub>g</sub>(*T*), N<sub>c</sub>, N<sub>v</sub>, n<sub>i</sub>(*T*), E<sub>i</sub>, intrinsic temperature |

## Progress

| # | Code | Tests | Figures | README | LaTeX notes | Slides | Report section |
|---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| 01 | ✅ | ✅ 8 | ✅ | ✅ | ☐ | ☐ | ☐ |
| 02 | ✅ | ✅ 9 | ✅ | ✅ | ☐ | ☐ | ☐ |
| 03 | ✅ | ✅ 15 | ✅ | ✅ | ☐ | ☐ | ☐ |

Update a row only when the corresponding deliverable is committed.

## Layout

```
.
├── README.md
├── requirements.txt
├── .gitignore
├── NN_module_name/
│   ├── README.md        # problem, theory, process, results
│   ├── *.py             # physics, plotting, command-line entry point
│   ├── test_*.py        # unit tests
│   └── figures/         # generated figures
├── common/              # shared LaTeX preamble and bibliography (planned)
└── report/              # integrated report (planned)
```

## Quick start

```bash
git clone <repository-url>
cd <repository-folder>
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt

cd 01_crystal_structures && python main.py --survey
cd ../02_diamond_cubic_silicon && python main.py --material Si --plot --planes
cd ../03_intrinsic_carriers && python main.py --material Si --doping 1e16 --plot
```

Run the tests of any module with `python -m pytest` from inside its folder.

## Conventions

- SI units internally; conversions are explicit and tested.
- Physics, plotting and command-line code are separate files.
- Every module is validated against tabulated literature values.
- Textbook parameters (densities, effective masses, reference n<sub>i</sub>) live in one dataset per module; replace them with the values of your course text when reproducing its worked examples.
- One module (or chapter) per commit series, with messages of the form `feat(NN): ...` and `docs(NN): ...`.

## Publishing PDFs

Compiled PDFs are synchronised from this private repository to a public one by a GitHub Actions workflow. The public build excludes code listings and assignment solutions. See the workflow in `.github/workflows/publish-pdfs.yml` (to be added with the first LaTeX chapter).

## Licence and academic integrity

Code is shared for learning and portfolio purposes. Do not submit it as your own coursework.
