# 03 · Intrinsic Carriers in Si, Ge and GaAs

Band gap, effective densities of states, intrinsic carrier concentration and intrinsic Fermi level as functions of temperature.

![Silicon result](figures/result_si.png)

## 1. Problem statement

> For an intrinsic semiconductor (Si, Ge or GaAs) at temperature *T*, determine:
>
> 1. the band gap E<sub>g</sub>(T),
> 2. the effective densities of states N<sub>c</sub> and N<sub>v</sub>,
> 3. the intrinsic carrier concentration n<sub>i</sub>,
> 4. the position of the intrinsic Fermi level E<sub>i</sub> relative to mid-gap,
> 5. the temperature at which n<sub>i</sub> equals a given doping level.

*This is a proposed module that follows from the crystal-structure modules; adapt the wording to your course's assignment.*

| Given | Symbol | Unit |
|-------|--------|------|
| Material | Si, Ge, GaAs | – |
| Temperature | *T* | K |
| Doping level (optional) | *N* | cm⁻³ |

## 2. Theory

**Band gap (Varshni):**

$$E_g(T) = E_g(0) - \frac{\alpha T^2}{T+\beta}$$

**Effective density of states** with density-of-states effective masses:

$$N_c = 2\left(\frac{2\pi m_e^* kT}{h^2}\right)^{3/2}, \qquad N_v = 2\left(\frac{2\pi m_h^* kT}{h^2}\right)^{3/2}$$

**Intrinsic concentration** from the mass-action law $np = n_i^2 = N_c N_v e^{-E_g/kT}$ with $n = p = n_i$:

$$n_i = \sqrt{N_c N_v}\;\exp\!\left(-\frac{E_g}{2kT}\right)$$

**Intrinsic Fermi level.** Setting $n = p$ gives

$$E_i = \frac{E_c+E_v}{2} + \frac{kT}{2}\ln\frac{N_v}{N_c} = \frac{E_c+E_v}{2} + \frac{3}{4}kT\ln\frac{m_h^*}{m_e^*}$$

**Intrinsic temperature.** Doping *N* dominates the carrier population until n<sub>i</sub>(*T*) = *N*. This temperature limits the useful operating range of a device; it is solved by bisection because n<sub>i</sub>(*T*) is monotonic.

| Parameter | Si | Ge | GaAs |
|-----------|----|----|------|
| E<sub>g</sub>(0) (eV) | 1.170 | 0.7437 | 1.519 |
| α (eV/K) | 4.73 × 10⁻⁴ | 4.774 × 10⁻⁴ | 5.405 × 10⁻⁴ |
| β (K) | 636 | 235 | 204 |
| m<sub>e</sub>\*/m<sub>0</sub> | 1.08 | 0.55 | 0.067 |
| m<sub>h</sub>\*/m<sub>0</sub> | 0.81 | 0.37 | 0.48 |

## 3. Solution process

1. Validate *T* > 0 and select the material parameters.
2. Evaluate E<sub>g</sub>(*T*).
3. Evaluate N<sub>c</sub>(*T*) and N<sub>v</sub>(*T*) in cm⁻³.
4. Compute n<sub>i</sub> and E<sub>i</sub> − mid-gap.
5. If a doping level is supplied, solve n<sub>i</sub>(*T*) = *N* for the intrinsic temperature.
6. Report the results and optionally draw the band diagram, n<sub>i</sub>(*T*) and the three-material survey.

## 4. Code structure

| File | Role |
|------|------|
| `semiconductors.py` | Physics: constants, dataset, `bandgap`, `effective_dos`, `ni`, `ei_offset`, `intrinsic_temperature`, `analyse` |
| `plots.py` | Survey figure and per-material result figure |
| `main.py` | Command-line interface |
| `test_semiconductors.py` | 15 tests (band gaps, effective DOS, mass-action law, round-trip of the intrinsic temperature) |

## 5. Usage

```bash
pip install -r ../requirements.txt
python main.py                                  # Si at 300 K
python main.py --material GaAs -T 400 --plot
python main.py --material Si --doping 1e16 --plot
python main.py --survey
python -m pytest
```

## 6. Results at 300 K

| | Si | Ge | GaAs |
|---|---|---|---|
| E<sub>g</sub> (eV) | 1.125 | 0.663 | 1.423 |
| N<sub>c</sub> (cm⁻³) | 2.82 × 10¹⁹ | 1.02 × 10¹⁹ | 4.35 × 10¹⁷ |
| N<sub>v</sub> (cm⁻³) | 1.83 × 10¹⁹ | 5.65 × 10¹⁸ | 8.35 × 10¹⁸ |
| n<sub>i</sub> computed (cm⁻³) | 8.1 × 10⁹ | 2.0 × 10¹³ | 2.1 × 10⁶ |
| n<sub>i</sub> textbook (cm⁻³) | 1.0 × 10¹⁰ | 2.4 × 10¹³ | 1.8 × 10⁶ |
| Computed / textbook | 0.81 | 0.85 | 1.19 |
| E<sub>i</sub> − mid-gap (meV) | −5.6 | −7.7 | +38.2 |

For Si doped at 10¹⁶ cm⁻³ the intrinsic temperature is about 659 K.

![Survey](figures/survey.png)

## 7. Notes

- Textbook n<sub>i</sub> values differ between sources (for Si, 0.97 × 10¹⁰ to 1.5 × 10¹⁰ cm⁻³ at 300 K), and so do the quoted effective masses. Replace the dataset entries with the values from your course text when comparing to its worked examples.
- The model uses constant effective masses and the Varshni band gap, so it is meant for about 200 to 700 K. At high temperature, band-structure effects and band-gap narrowing from heavy doping are not included.
- E<sub>i</sub> lies within a few meV of mid-gap for Si and Ge, but 38 meV above it for GaAs because its electron mass is small.

## 8. Possible extensions

- Extrinsic semiconductors: charge neutrality, majority/minority carriers and E<sub>F</sub> versus doping and temperature.
- Incomplete ionisation at low temperature.
- Conductivity and resistivity from mobility models.
