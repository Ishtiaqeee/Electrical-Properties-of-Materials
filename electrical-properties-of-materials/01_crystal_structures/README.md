# 01 · Crystal Structures: BCC and FCC

Lattice parameter, atomic radius and atomic concentration of a cubic metal from its density and atomic mass.

![FCC copper result](figures/example_fcc_copper.png)

## 1. Problem statement

> A metal has either a body-centred cubic (BCC) or a face-centred cubic (FCC) crystal structure. Given its **density** and **atomic mass**, write a Python program that determines:
>
> 1. the lattice parameter *a*,
> 2. the atomic radius *R*,
> 3. the atomic concentration *C* (atoms per mm³).

*The wording above is reconstructed from the original submission; replace it with the exact assignment text if you have it.*

| Given | Symbol | Unit |
|-------|--------|------|
| Crystal structure | BCC or FCC | – |
| Density | ρ | kg/m³ |
| Atomic mass | M | kg/mol |
| Avogadro's number | N<sub>A</sub> | 6.022 × 10²³ mol⁻¹ |

## 2. Theory

**Atoms per unit cell** *n*: BCC → 8 × ⅛ + 1 = **2**; FCC → 8 × ⅛ + 6 × ½ = **4**.

**Lattice parameter.** The mass of one unit cell divided by its volume is the density:

$$\rho = \frac{n\,M/N_A}{a^3} \quad\Longrightarrow\quad a = \left(\frac{n\,M}{\rho\,N_A}\right)^{1/3}$$

**Atomic radius.** Atoms are treated as hard spheres that touch along the close-packed direction:

| Structure | Touching direction | Relation | Result |
|-----------|--------------------|----------|--------|
| BCC | body diagonal | $\sqrt{3}\,a = 4R$ | $R = \dfrac{\sqrt{3}}{4}\,a$ |
| FCC | face diagonal | $\sqrt{2}\,a = 4R$ | $R = \dfrac{\sqrt{2}}{4}\,a$ |

**Atomic concentration** (atoms per unit volume):

$$C = \frac{\rho\,N_A}{M} \;[\text{atoms/m}^3] \qquad\text{(equivalently } C = n/a^3\text{)}$$

Since 1 m³ = 10⁹ mm³, divide by **10⁹** to obtain atoms/mm³.

**Atomic packing factor** (used as a sanity check): $\mathrm{APF} = \dfrac{n\,\tfrac{4}{3}\pi R^3}{a^3}$ → 0.680 (BCC), 0.740 (FCC).

## 3. Solution process

1. Read structure, ρ and M; validate that the structure is BCC/FCC and the values are positive.
2. Select *n* and the ratio *R/a* from the structure.
3. Compute *a* from the density relation.
4. Compute *R = (R/a)·a*.
5. Compute *C = ρN<sub>A</sub>/M* and convert to atoms/mm³.
6. Report results and (optionally) draw the unit cell, contact geometry and result summary.

## 4. Code structure

| File | Role |
|------|------|
| `crystal.py` | Physics: structure data, `analyse()` and the `CrystalResult` dataclass |
| `materials.py` | Reference dataset of 13 BCC/FCC elements (for the survey and validation) |
| `plots.py` | Visualisations (result figure, multi-material survey) |
| `main.py` | Command-line interface (flags or interactive prompts) |
| `test_crystal.py` | Unit tests (`python -m pytest`) |

## 5. Usage

```bash
pip install -r ../requirements.txt

# Interactive (same workflow as the original script)
python main.py

# Non-interactive, with a figure
python main.py --structure FCC --density 8960 --molar-mass 63.546e-3 --plot

# Multi-material comparison figure
python main.py --survey
```

Atomic mass must be given in **kg/mol** (divide g/mol by 1000).

## 6. Worked examples

| | Copper (FCC) | Iron (BCC) |
|---|---|---|
| Input ρ (kg/m³) | 8960 | 7870 |
| Input M (kg/mol) | 63.546 × 10⁻³ | 55.845 × 10⁻³ |
| *a* | 0.3612 nm | 0.2867 nm |
| *R* | 0.1277 nm | 0.1241 nm |
| *C* (atoms/mm³) | 8.49 × 10¹⁹ | 8.49 × 10¹⁹ |
| APF | 0.740 | 0.680 |

Literature: Cu *a* = 0.3615 nm, *R* = 0.128 nm; Fe *a* = 0.2866 nm, *R* = 0.124 nm.

![BCC iron result](figures/example_bcc_iron.png)

## 7. Multi-material survey and validation

`python main.py --survey` evaluates 13 metals and compares the computed radius with tabulated values; the maximum deviation is below 0.5 %.

![Survey](figures/survey.png)

## 8. Notes

- **Unit correction.** The original submission divided by 10⁶, which gives atoms/cm³ (8.49 × 10²² for Cu). Atoms/mm³ requires 10⁹; this version uses the correct factor and is covered by a unit test.
- Avogadro's number is a constant (SI-exact) rather than a user input; it can still be overridden with `--avogadro`.
- The hard-sphere model assumes pure elements with ideal lattices; small deviations from tabulated radii arise from temperature, impurities and rounding of handbook data.
- The 3-D unit cell uses reduced spheres so atom positions remain visible; the contact-geometry panel uses true hard-sphere radii.

## 9. Possible extensions

- Diamond-cubic silicon: atoms per cell, packing factor, atomic density.
- Planar and linear atomic density for (100), (110), (111).
- Intrinsic carrier concentration as a function of temperature.
