# What happens when one electron is shared between two levels?

In a 63-atom SiV⁻ cell, **sharing the minority electron equally almost closes the splitting**. Putting it in the lower level leaves a separation of about 527 meV. Shahriar Pollob adapted M. Shahnoor Rahman’s 63-atom setup for the Γ-only tests. All four calculations below start from copies of the same polarized electronic state A. The ions stay fixed throughout HSE.

![Minority-spin levels nearly coincide under equal occupation. The spread of the six carbon moments within each triangle falls towards zero for equal occupation and grows in the three polarized cases.](occupations.png)

**Panel a** shows the energies of spin-down levels 126 and 127 at Γ in meV relative to their mean in each calculation. Their vertical separation measures the splitting. The dashed level is empty and the two equally occupied levels overlap on this scale. The separate energy zeros prevent comparison of absolute level positions across cases.

**Panel b** follows the six carbon neighbors of Si. For each triangle of three, take the largest site moment minus the smallest, then plot the larger of the two spreads. The horizontal axis counts completed electronic blocks, from the initial self-consistency cycle through successive exchange updates. The printed moments are rounded to 0.0001 μB. The table uses the more precise final XML values, so a small spread can differ from the last plotted point.

| Occupation rule | Final occupations, 126 and 127 | Splitting (meV) | Final spread (μB) |
|---|---:|---:|---:|
| Fixed equal | 0.5, 0.5 | 0.085 | 0.000037 |
| Fixed integer | 1, 0 | 527.205 | 0.09366 |
| Gaussian, 0.010 Ry | 0.996758, 0.003242 | 523.801 | 0.09329 |
| Gaussian, 0.005 Ry | ≈1, ≈0 | 527.273 | 0.09437 |

## Which comparisons isolate a single change?

The **two fixed inputs** differ only in two occupation entries. The integer solution is **131.856 meV lower per cell** than the equal solution, with no smearing term in either total. This compares the total energies of two constrained electronic solutions. The 527.205 meV splitting compares two eigenvalues within the integer solution.

The **two Gaussian inputs** differ only in width. Halving it increases the splitting by 3.472 meV and leaves about $2.1 \times 10^{-8}$ electrons in the upper level. The fixed and Gaussian pairs use different initial convergence settings. All four calculations reach a final exchange error at or below $10^{-9}$ Ry.

A full-grid test gives the same trend. Comparing the spin density to its own +120° rotation gives a [relative mismatch](data/density-results.json) of 0.000512 for equal occupation, 1.04491 for integer occupation, and 1.04069 and 1.04494 for the two decreasing Gaussian widths.

The results support electronic polarization at fixed ions under Γ-only sampling. The small remaining equal-occupation splitting is sensitive to convergence settings. These tests leave the unique ground state, ionic relaxation and optical transition energies unresolved. A [separate momentum mesh calculation](../validation/README.md) gave a different occupation at Γ. Several settings differed. The [511-atom calculation](../orbitals/README.md) reached its exchange limit.

## Check the numbers

From the repository root, run `python3 -B research/occupations/measure.py` with NumPy. It checks the [input files](inputs/README.md) and [data hashes](SHA256SUMS), recomputes the splittings from [Γ eigenvalues](data/gamma.tsv) in Hartree and compares the [site moments and cell energies](data/audit-results.json). The [orientation test](orientation.md) explains how the common starting state A was prepared.
