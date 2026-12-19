# Exercise 3. Hyperfine couplings in neutral SiV⁰

This exercise reanalyzes the published principal values in Table I for neutral SiV⁰. It uses the reported constants directly and requires no new spin-density or EPR calculation.

## My question

What does “agreement with the hyperfine measurement” look like when I separate the isotropic and anisotropic contributions? Does the newer theoretical column improve every isotope?

Source: Gali and Maze, Sec. II, Eqs. (1)-(2), PDF p. 2; Sec. III D and Table I, PDF p. 6 ([arXiv v2](https://arxiv.org/pdf/1310.2137v2)). Table I attributes its experimental and older LDA values to the paper's Refs. 15 and 35 respectively. The exercise uses the published numbers directly.

## Assumptions and calculation

Use an axial, real symmetric tensor with a unit vector u along its parallel principal axis:

$$
A=A_\perp\mathbf1+(A_\parallel-A_\perp)uu^T.
$$

$$
A_{\mathrm{iso}}=\frac{\operatorname{tr}A}{3}
=\frac{A_\parallel+2A_\perp}{3}.
$$

$$
T=A-A_{\mathrm{iso}}\mathbf1.
$$

A and T are in MHz. The trace of T must vanish. The illustrative matrices use [111] as the z axis, the polar angles from Table I (including 35.3° for the experimental ¹³C row) and an assumed azimuth of zero. A comparison of principal values cannot verify the crystallographic orientation of the measured tensor.

The calculation retains the signs and labels of the two theoretical columns, LDA-nocp and HSE06-cp. The introduction and methods of [arXiv v2](https://arxiv.org/pdf/1310.2137v2) name ²⁸Si. The corresponding passages in the [published article](https://doi.org/10.1103/PhysRevB.88.235205) use ²⁹Si, consistent with Table I.

## Result

The first two numerical columns below are transcribed; the isotropic column is calculated here.

| Isotope | Source method | A parallel (MHz) | A perpendicular (MHz) | A isotropic (MHz) |
|---|---|---:|---:|---:|
| 13C | Experiment | 66.2 | 30.2 | 42.2000 |
| 13C | LDA-nocp | 51.0 | 12.0 | 25.0000 |
| 13C | HSE06-cp | 68.0 | 28.0 | 41.3333 |
| 29Si | Experiment | 76.3 | 78.9 | 78.0333 |
| 29Si | LDA-nocp | 78.0 | 82.0 | 80.6667 |
| 29Si | HSE06-cp | 92.0 | 97.0 | 95.3333 |

The experimental 13C principal-value span is **36.0 MHz**, versus **2.6 MHz** for 29Si. The carbon tensor is substantially more anisotropic in this comparison. Its isotropic value being close is not by itself a complete tensor-agreement test.

![(a) Hyperfine couplings for ¹³C and ²⁹Si in neutral SiV⁰. (b) Signed differences from experiment in MHz.](../figures/hyperfine.png)

Circles show measurements, open squares show LDA-nocp and triangles show HSE06-cp. Positive residuals in panel (b) mean that theory overestimates the measured coupling. The isotropic average follows from the two axial components. Including it in the error calculation would count the same data twice.

The mean absolute error (MAE) counts the parallel principal value once and the repeated perpendicular value twice. Each signed error δA equals theory minus experiment.

$$
\mathrm{MAE}=\frac{|\delta A_\parallel|+2|\delta A_\perp|}{3}.
$$

| Isotope | LDA-nocp MAE (MHz) | HSE06-cp MAE (MHz) |
|---|---:|---:|
| 13C | 17.2000 | 2.0667 |
| 29Si | 2.6333 | 17.3000 |

HSE06-cp gives signed errors of +1.8 and −2.2 MHz for carbon and +15.7 and +18.1 MHz for silicon, in parallel and perpendicular order.

The carbon principal-value span is 36.0 MHz in experiment, 39.0 MHz for LDA-nocp and 40.0 MHz for HSE06-cp. Its error increases from 3.0 to 4.0 MHz even as the mean absolute error of the three principal values falls.

The reconstructed tensors recover the expected principal eigenvalues, their isotropic averages, and zero anisotropic traces to floating-point precision. An independent coordinate rotation preserves principal values, isotropic parts, and anisotropic norms. Maximum checked invariant discrepancies are below 3e-14 MHz.

## What I understand now

The mean absolute error measures how closely the individual values match experiment. The span measures anisotropy. They answer different questions about the same tensor.

The Table I caption attributes 26% of the HSE06 carbon Fermi-contact term to core spin polarization. That fraction refers to the contact term itself. Functional and supercell size also change between columns, so the table cannot isolate how much core polarization improves agreement. Table I gives no uncertainty estimates for this comparison.

## Remaining question

What would otherwise matched calculations with and without the core term show for each isotope? Answering that requires additional electronic-structure calculations and an appropriate hyperfine implementation, not another manipulation of this table.

## Trace and rerun

- Input transcription and coordinate choice: [hyperfine.json](../data/hyperfine.json).
- The [plotting script](../figures/teaching.py) verifies its inputs against their recorded hashes before drawing the figure.
- Results: [derived quantities and errors](../runs/first_study/hyperfine/hyperfine_derived_quantities.csv), [illustrative tensor elements](../runs/first_study/hyperfine/illustrative_tensor_elements.csv), [checks](../runs/first_study/hyperfine/metrics.json).
- Input/code snapshots and result hashes: [public provenance](../references/public_provenance.md) ([JSON record](../references/public_provenance.json)). Original execution records remain local and unchanged; the public view explicitly withholds machine paths and commands.
- Run commands: [README](../README.md#reproduce-the-calculations).
