# EEE311 — Electrical Properties of Materials (private source repository)

LaTeX notes, Beamer slides, solved computational assignments and the integrated course report for EEE311, B.Sc. EEE, Metropolitan University, Sylhet. Primary text: Kasap, *Principles of Electronic Materials and Devices*, 4th ed.; further reading: Sze & Lee, *Semiconductor Devices: Physics and Technology*.

## Progress

| Ch. | Directory | Notes | Slides | Assignment | Tests | Report section | Public |
|:---:|:----------|:-----:|:------:|:----------:|:-----:|:--------------:|:------:|
| 01 | `ch01_crystal-structures` | — | — | — | — | — | — |
| 02 | `ch02_classical-conduction` | — | — | — | — | — | — |
| 03 | `ch03_quantum-mechanics` | — | — | — | — | — | — |
| 04 | `ch04_band-theory` | — | — | — | — | — | — |
| 05 | `ch05_carrier-statistics` | — | — | — | — | — | — |
| 06 | `ch06_modern-theory-of-metals` | — | — | — | — | — | — |
| 07 | `ch07_dielectric-properties` | — | — | — | — | — | — |
| 08 | `ch08_magnetic-properties` | — | — | — | — | — | — |
| 09 | `ch09_superconductivity` | — | — | — | — | — | — |
| — | `report/` (Phase 2) | — | — | — | — | — | — |

Legend: ✓ delivered and gated · ◐ in progress · — not started.

## Layout

```
common/            preamble.tex (packages, palette, boxes, notation), beamer-theme.tex, references.bib
chNN_<slug>/       notes.tex, slides.tex, report_section.tex
  assignment/      assignment.tex, README.md, code/ (calc, plots, CLI, tests), figures/ (PDF + 200-dpi PNG)
report/            main.tex (private, with code appendix), public.tex (code-free)
public-repo/       README.md copied to the public PDF repository
.github/workflows/ publish-pdfs.yml
```

## Building locally

Every document compiles from its own directory, so relative paths to `../common/` resolve.

```bash
cd chNN_<slug> && latexmk -pdf notes.tex && latexmk -pdf slides.tex
cd chNN_<slug>/assignment && latexmk -pdf assignment.tex
cd report && latexmk -pdf main.tex      # private: includes code listings
cd report && latexmk -pdf public.tex    # public: code-free
pip install -r requirements.txt && pytest
```

Requires TeX Live 2023 or later (packages: latex-extra, science, pictures, publishers).

## Publishing model

- This repository is **private**. Public output is compiled PDFs only: chapter notes, chapter slides and the code-free report (`report/public.tex`). Assignment PDFs are not published.
- `.github/workflows/publish-pdfs.yml` runs on pushes to `main` that touch `notes.tex`, `slides.tex`, `report_section.tex`, `assignment/figures/`, `common/`, `report/`, `public-repo/README.md` or the workflow itself. Code, tests, `assignment.tex`, assignment READMEs and this README never trigger it.
- The workflow compiles, runs a leak check on every public PDF (code fragments, file paths, repository names, embedded `PTEX` path metadata) and only then syncs to the public repository with the generic commit message `Update PDFs`.
- The report is compiled on every run but published only when its log contains no unfilled `\TBD{}` placeholder (in practice: after Phase 2).
- Each document's timestamp is pinned to its last relevant commit (`SOURCE_DATE_EPOCH`), so untouched documents rebuild byte-identically and only changed PDFs appear in the public history.
- In LaTeX, wrap anything that must not reach public builds in `\privateonly{...}`; the report's code appendix is already inside `\ifdefined\PUBLIC\else ... \fi`.

### One-time setup

1. Create the public repository `<USER>/eepm-pdfs` (initialise it with any file so `main` exists).
2. Create a fine-grained personal access token restricted to that repository only, permission **Contents: Read and write**.
3. In this repository: *Settings → Secrets and variables → Actions → New repository secret*, name `PUBLIC_REPO_TOKEN`.
4. Replace `<USER>` in the `env` block of `.github/workflows/publish-pdfs.yml` (the workflow refuses to run with the placeholder).
5. Trigger once via *Actions → publish-pdfs → Run workflow* to verify.
