# Data, methods and attribution

This study reproduces parts of the electronic structure picture in [Gali and Maze](https://doi.org/10.1103/PhysRevB.88.235205) and tests how a fixed-ion calculation responds to its initial electronic state and occupations. The [source register](../references/sources.md) separates the paper, preprint and subsequent measurements.

M. Shahnoor Rahman suggested studying SiV in diamond and recommended the paper by Gali and Maze. He performed the original 511-atom HSE calculation at Γ and the 63-atom HSE calculation on a $2\times2\times2$ mesh. He provided the orbital projections, access to the saved calculations and computing resources, and posed the question of which states form the $e_u$ and $e_g$ pairs.

Under Rahman’s supervision, Shahriar Pollob analyzed the orbital character and exchange convergence, investigated the splitting with 63-atom Γ-only calculations, and compared the spin densities. The [six-bond construction](../examples/six-bonds/README.md), [rotation example](../examples/rotation-pair/README.md) and three literature exercises are separate teaching calculations.

## What the stored files can reproduce

| Record | Calculation possible here | What would need the larger files |
|---|---|---|
| [511-atom orbitals](orbitals/README.md) | Check energies, local weights, projected rotation matrices and 99 exchange records | Reproject wavefunctions and reconstruct the rotation blocks |
| [Seven Γ endpoints](occupations/README.md) | Compare input settings and occupations, difference the eigenvalues and total energies, track moment spreads | Recreate the starting states and solve the electronic problem again |
| [Spin-density comparison](occupations/orientation.md) | Reconstruct the geometric permutation, compare site moments and check two exports of the full-grid residuals | Transform the original Fourier densities back to real space |
| [Mesh occupations](validation/README.md) | Sum the four weighted occupations from rounded values | Establish the orbital character at every momentum |

## Reading the records

The [Γ table](occupations/data/gamma.tsv) contains spin-down bands 120 through 132 from each final schema XML. The unit is Hartree. The [endpoint record](occupations/data/audit-results.json) includes the corresponding file hashes, exchange errors, total energies, moment histories and the two frontier occupations. The input guide explains the [seven case names](occupations/inputs/README.md).

For the original equal preparation, the two levels are **0.626 µeV** apart. In the matched equal control, they are **0.085 meV** apart. The two preparations and numerical settings differ. Compare the two fixed controls when isolating the occupation effect.

The [density record](occupations/data/density-results.json) gives each field's mismatch with its own rotation under `self_C3`. The [orientation test](occupations/orientation.md) instead compares two different fields. The [initial comparison](occupations/data/density-check.json) and the seven-case record use the same underlying densities.

## Running the analysis

Run `make setup` once, then `make replay` and `make site`. The scripts check the compact files against their SHA-256 lists. The [archived paper exercises](../references/public_provenance.md) retain their original figures and code snapshots. The [current plotting code](../figures/teaching.py) redraws those exercises from the saved numerical results.

The [Quantum ESPRESSO input guide](occupations/inputs/README.md) describes a separate, computationally intensive route to new results. The repository omits the large save directories, raw logs and pseudopotentials. The recorded file hashes identify the original inputs and checkpoints.
