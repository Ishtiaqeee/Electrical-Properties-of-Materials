# 02 · Diamond-Cubic Silicon: Lattice, Packing and Planar Density

Lattice parameter, bond length, atomic density, packing factor and planar atomic densities of diamond-cubic semiconductors (Si, Ge, C).

![Silicon result](figures/result_si.png)

## 1. Problem statement

> Silicon crystallises in the diamond-cubic structure. Given its **density** and **atomic mass**, determine:
>
> 1. the lattice parameter *a*,
> 2. the nearest-neighbour distance (bond length) and atomic radius,
> 3. the atomic density (atoms/cm³),
> 4. the atomic packing factor,
> 5. the planar atomic density of the (100), (110) and (111) planes.

*This is a proposed extension of module 01 (BCC/FCC); adapt the wording to your course's assignment.*

| Given | Symbol | Unit |
|-------|--------|------|
| Density | ρ | kg/m³ |
| Atomic mass | M | kg/mol |
| Avogadro's number | N<sub>A</sub> | 6.022 × 10²³ mol⁻¹ |

## 2. Theory

**Structure.** Two interpenetrating FCC sublattices, the second displaced by (¼, ¼, ¼)·*a*. Every atom has 4 tetrahedrally bonded neighbours.

**Atoms per cell:** 8 × ⅛ (corners) + 6 × ½ (faces) + 4 (interior) = **8**.

**Lattice parameter:**

$$\rho = \frac{8\,M/N_A}{a^3} \;\Longrightarrow\; a = \left(\frac{8M}{\rho N_A}\right)^{1/3}$$

**Bond length and radius.** The nearest neighbours lie along the body diagonal at one quarter of its length:

$$d = \frac{\sqrt{3}}{4}\,a, \qquad R = \frac{d}{2} = \frac{\sqrt{3}}{8}\,a$$

**Atomic density:** $N = 8/a^3$.

**Packing factor:**

$$\mathrm{APF} = \frac{8\cdot\tfrac{4}{3}\pi R^3}{a^3} = \frac{\pi\sqrt{3}}{16} \approx 0.340$$

Only 34 % of the volume is filled, against 74 % for FCC. The open structure follows from the directional covalent bonding (sp³).

**Planar density** (atoms per unit area of one lattice plane):

| Plane | Atoms per area | Value (in 1/*a*²) | Si (cm⁻²) |
|-------|----------------|-------------------|-----------|
| (100) | 2 / *a*² | 2.000 | 6.78 × 10¹⁴ |
| (110) | 4 / (√2 *a*²) = 2√2 / *a*² | 2.828 | 9.59 × 10¹⁴ |
| (111) | 4 / (√3 *a*²) | 2.309 | 7.83 × 10¹⁴ |

The (110) plane contains atoms of **both** FCC sublattices, which is why its density is twice that of the FCC (110) plane. The (100) and (111) planes each contain only one sublattice.

## 3. Solution process

1. Read ρ and M (or choose the Si, Ge or C preset) and validate them.
2. Compute *a* from the density relation with *n* = 8.
3. Derive *d*, *R*, the atomic density and the packing factor from *a*.
4. Evaluate the planar densities from the closed-form coefficients.
5. Report the results and optionally draw the unit cell, the packing-factor comparison and the three planes.

## 4. Code structure

| File | Role |
|------|------|
| `diamond.py` | Physics: presets, `analyse()`, `DiamondResult`, `planar_density()` |
| `plots.py` | Unit cell with bonds, packing-factor comparison, plane figures |
| `main.py` | Command-line interface |
| `test_diamond.py` | 9 tests, including a brute-force lattice count that verifies the planar-density formulas |

## 5. Usage

```bash
pip install -r ../requirements.txt
python main.py                                # silicon report
python main.py --material Ge --plot --planes  # figures in figures/
python main.py -d 2329 -m 28.0855e-3 --plot   # custom material
python -m pytest
```

Atomic mass in **kg/mol** (divide g/mol by 1000).

## 6. Results

| | Silicon | Germanium |
|---|---|---|
| Input ρ (kg/m³) | 2329 | 5323 |
| Input M (kg/mol) | 28.0855 × 10⁻³ | 72.630 × 10⁻³ |
| *a* | 0.5431 nm | 0.5659 nm |
| *d* | 0.2352 nm | 0.2451 nm |
| *R* | 0.1176 nm | 0.1225 nm |
| Atomic density (cm⁻³) | 4.99 × 10²² | 4.41 × 10²² |
| APF | 0.340 | 0.340 |
| Planar density (100)/(110)/(111) (cm⁻²) | 6.78 / 9.59 / 7.83 × 10¹⁴ | 6.24 / 8.83 / 7.21 × 10¹⁴ |

Literature: Si *a* = 0.5431 nm, Ge *a* = 0.5658 nm, diamond *a* = 0.3567 nm.

![Planes](figures/planes_si.png)

## 7. Notes

- The hard-sphere radius *R* = *d*/2 is a geometric radius; tabulated covalent radii differ slightly.
- The planar-density formulas are verified in `test_diamond.py` by counting lattice points of a large diamond lattice that lie on each plane.
- Planar density matters in practice: oxidation rate, etch rate and interface-state density in silicon depend on the surface orientation.

## 8. Possible extensions

- Linear atomic density along [100], [110], [111].
- Zinc-blende compounds (GaAs): two different atoms on the sublattices.
- Miller-index geometry: interplanar spacing and X-ray diffraction angles.
