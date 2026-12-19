# Where does the minority electron go?

M. Shahnoor Rahman performed the 63-atom HSE calculation on a $2\times2\times2$ mesh. Shahriar Pollob compared the occupations and projected states from that calculation with the Γ-only results.

At Γ, the two 63-atom HSE calculations for SiV⁻ describe nearly the same projected orbital pair. In the polarized Γ-only pilot, the lower member carries almost one electron. In the archived $2\times2\times2$ calculation, both members are nearly empty at Γ. **The missing occupation appears at other momenta.**

## Count the electron across the mesh

Both setups used the same ideal ionic coordinates, an 80 Ry wavefunction cutoff and 127 spin-up and 126 spin-down electrons. At Γ the spin-down pair is even, with rotation phases near ±120°. The smaller squared principal cosine between its projected space and the corresponding pilot space was 0.99994 for the equal preparation and at least 0.99939 for both polarized preparations. This compares the two-dimensional spaces within the atomic projections.

The [rounded table](mesh.csv) records four symmetry representatives. The band labels are one-based within the spin-down channel. The final column is the separation between those two eigenvalues.

| Saved momentum | Weight | Band 126 | Band 127 | Separation (meV) |
|---|---:|---:|---:|---:|
| Γ | 1/8 | ≈0 | ≈0 | 0.00060 |
| (0, 0, −½) | 3/8 | 0.9672 | 0.4868 | 180.3 |
| (0, −½, −½) | 3/8 | 0.9994 | 0.0029 | 576.9 |
| (−½, −½, −½) | 1/8 | 0.3156 | 0.3156 | 0.00059 |

$$
N_{126,127}^{\downarrow}=\sum_k w_k (f_{126,k}^{\downarrow}+f_{127,k}^{\downarrow}).
$$

The weights sum to one. With the two near-zero Γ entries represented as zero, the rounded occupations give **1.0000125 electrons per cell**, consistent with one electron at this precision. There is no factor of two for spin. At nonzero momentum the table follows band numbers only. Establishing the same defect character across the mesh requires tracking the projected orbitals through any band mixing.

The [check](check_mesh.py) verifies the representatives, multiplicities, occupation bounds and weighted sum. It uses only this compact table. The original electronic calculation and projection analysis cannot be regenerated from rounded values.

```sh
python3 -B research/validation/check_mesh.py
python3 -B -m unittest discover -s research/validation
```

## What the comparison leaves open

The archived calculation used $2\times2\times2$ sampling for both electronic momentum $k$ and exchange momentum $q$, with symmetry operations enabled. The pilot used Γ for both grids, disabled symmetry and tested different electronic starts. Several settings changed together. Their individual effects remain unresolved.

The roughly 0.52 eV polarized pilot splitting and the roughly 0.50 eV diagnostic in the 511-atom cell cannot establish size convergence. The latter calculation reached its outer exchange limit. Both comparisons concern fixed ions in one spin sector without spin-orbit coupling. Neither a unique ground state nor an optical transition follows from these level separations.

## Which calculations passed?

The archived 63-atom mesh calculation and the original Γ-only pilot reached exchange self-consistency. Three failures illustrate why a completion message alone is insufficient.

| Calculation | Stopping evidence | Treatment |
|---|---|---|
| 511 atoms, Γ only | The inner cycle converged. Outer exact exchange stopped at iteration 100 with an estimated error near $10^{-7}$ Ry. | Use for orbital diagnostics. Recheck the levels after exchange convergence. |
| First fixed 1/0 attempt from a common start | The first electronic cycle exhausted 100 iterations before an exchange update, despite a zero process exit code. | Exclude the endpoint. A separate initialization later converged. |
| Free occupations, 0.010 Ry width, $10^{-10}$ Ry target | Inner cycles converged. The exchange loop reached 100 while the site moments still drifted. | Exclude the endpoint. The successful $10^{-9}$ Ry repeat is a distinct calculation. |

## Reading the saved outputs

- **Units.** In these records the projection XML lists eigenvalues in Ry and the electronic-structure schema lists them in Ha. Use $1\ \mathrm{Ha}=2\ \mathrm{Ry}$ and compare converted energies to the printed eV values. The Γ separation above is 0.60 µeV.
- **Projectors.** Match site, species and orbital to the printed one-based projector list before using array indices. In the 511-atom record Si occupies projectors 2041 through 2044. Projector 2040 belongs to carbon. Preserve the complex coefficients for symmetry tests and report fractional occupations explicitly.
- **Exchange settings.** Read the grid actually reported in the output. The 511-atom run reports $1\times1\times1$ despite a different archived input. The effect of the hybrid functional warning about the pseudopotential core correction also remains open.

## A controlled follow-up

Repeat the polarized preparation on the unshifted small-cell mesh with symmetry averaging disabled. Confirm the directional imbalance survives the first HSE cycle. Match the geometry, electron count, spin sector, smearing and convergence targets. Record the actual exchange grid and vary it separately where possible.

If the seed survives and the converged state recovers threefold symmetry, restrict the polarization claim to the Γ-only conditions. If polarization persists, repeat with the rotated seed and compare both spin densities. Check the orbital character and weighted occupations across the mesh before attempting a matched, exchange-converged large-cell calculation.

[Orbital identification](../orbitals/README.md) · [Occupation controls](../occupations/README.md) · [Tests](test_mesh.py)
