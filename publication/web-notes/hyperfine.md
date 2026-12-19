# Exercise 3. Hyperfine couplings in neutral SiV⁰

- Does the newer calculation agree more closely with both isotope measurements?
- The exercise reanalyzes published principal constants in Table I for neutral SiV⁰.
- **Source:** [Gali-Maze, arXiv v2](https://arxiv.org/pdf/1310.2137v2), Sec. II, Eqs. (1)-(2), PDF p. 2; Sec. III D / Table I, PDF p. 6.
- Table I: experimental values from paper Ref. 15; older LDA values from Ref. 35. Transcription only; no independent measurement or recomputation.

## Tensor assumptions

- Axial, real symmetric tensor; unit vector u along parallel principal axis:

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

- A, T: MHz; traceless anisotropic part: tr T = 0.
- The illustrative matrices take [111] as the z axis, the Table I polar angles (including 35.3° for the experimental ¹³C row) and an assumed azimuth of zero.
- The principal values alone cannot verify the crystallographic orientation of the measured tensor.
- Theory labels retained: LDA-nocp, HSE06-cp.
- Tabulated signs retained; no additional claim about independently measured signs.
- The introduction and methods of [arXiv v2](https://arxiv.org/pdf/1310.2137v2) name ²⁸Si. The corresponding passages in the [published article](https://doi.org/10.1103/PhysRevB.88.235205) use ²⁹Si, consistent with Table I.

## Result

- A_parallel, A_perpendicular: transcribed; A_isotropic: calculated here.

| Isotope | Source method | A parallel (MHz) | A perpendicular (MHz) | A isotropic (MHz) |
|---|---|---:|---:|---:|
| 13C | Experiment | 66.2 | 30.2 | 42.2000 |
| 13C | LDA-nocp | 51.0 | 12.0 | 25.0000 |
| 13C | HSE06-cp | 68.0 | 28.0 | 41.3333 |
| 29Si | Experiment | 76.3 | 78.9 | 78.0333 |
| 29Si | LDA-nocp | 78.0 | 82.0 | 80.6667 |
| 29Si | HSE06-cp | 92.0 | 97.0 | 95.3333 |

- Experimental principal-value span: **13C 36.0 MHz**; **29Si 2.6 MHz** → carbon more anisotropic in this comparison.
- Close A_iso alone ≠ complete tensor agreement.

![(a) Hyperfine couplings for ¹³C and ²⁹Si in neutral SiV⁰. (b) Signed differences from experiment in MHz.](../../figures/hyperfine.png)

Circles show measurements, open squares show LDA-nocp and triangles show HSE06-cp. Positive residuals in panel (b) mean that theory overestimates the measured coupling. The isotropic average follows from the two axial components. Including it in the error calculation would count the same data twice.

The mean absolute error (MAE) counts the parallel principal value once and the repeated perpendicular value twice. Each signed error δA equals theory minus experiment.

$$
\mathrm{MAE}=\frac{|\delta A_\parallel|+2|\delta A_\perp|}{3}.
$$

| Isotope | LDA-nocp MAE (MHz) | HSE06-cp MAE (MHz) |
|---|---:|---:|
| 13C | 17.2000 | 2.0667 |
| 29Si | 2.6333 | 17.3000 |

- HSE06-cp signed component errors, parallel / perpendicular:
  - 13C: **+1.8 / −2.2 MHz**.
  - 29Si: **+15.7 / +18.1 MHz**.
- The carbon principal-value span is 36.0 MHz in experiment, 39.0 MHz for LDA-nocp and 40.0 MHz for HSE06-cp. Its error increases from 3.0 to 4.0 MHz even as the mean absolute error of the three principal values falls.
- Hyperfine comparison: evidence for an electronic-structure assignment + visible quantitative mismatch.

## Checks

- Reconstructed tensors recover principal eigenvalues + isotropic averages; anisotropic traces zero to floating-point precision.
- Independent rotation preserves principal values, isotropic parts, anisotropic norms.
- Maximum checked invariant discrepancies: < 3 × 10⁻¹⁴ MHz.

## Missing inputs / next question

- The Table I caption attributes 26% of the HSE06 carbon Fermi-contact term to core spin polarization. This fraction describes the contact term itself.
- The functional and cell size also change. How much of the improved agreement survives if only the core contribution changes?
- Table I gives no uncertainty estimates for this comparison.

## Files / rerun

- Transcription + coordinate choice: [hyperfine.json](../../data/hyperfine.json).
- The [plotting script](../../figures/teaching.py) verifies its inputs against their recorded hashes before drawing the figure.
- Results: [derived quantities and errors](../../runs/first_study/hyperfine/hyperfine_derived_quantities.csv), [illustrative tensors](../../runs/first_study/hyperfine/illustrative_tensor_elements.csv), [checks](../../runs/first_study/hyperfine/metrics.json).
- Input/code snapshots + result hashes: [public provenance](../../references/public_provenance.md) ([JSON](../../references/public_provenance.json)). Original execution records local and unchanged; public record omits machine paths and commands.
- Commands: [README](../../README.md#reproduce-the-calculations).
