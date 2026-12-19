# Orbital symmetry and spin density of SiV⁻ in diamond

**Can two electronic states split while the atoms stay in the same positions?** In a 63-atom, Γ-only calculation, changing how one minority-spin electron occupies two orbitals takes their separation from **0.085 meV** to **527.205 meV**. Both calculations start from the same density and wavefunctions.

[Read the illustrated study](https://shahpoll.github.io/defect_physics/) · [Inspect the inputs](research/occupations/inputs/README.md) · [Reproduce the calculations](#reproduce-the-calculations)

![The diamond environment of Si in gold and the six closest carbons in blue, viewed obliquely and along the threefold axis.](research/geometry/structure.png)

The six nearest carbons form two triangles on either side of silicon. A rotation through 120° about [111] cycles the sites within each triangle. We use that operation twice, first to identify orbital pairs and then to compare spin densities. The [geometry](research/geometry/README.md) and [six-bond construction](examples/six-bonds/README.md) give the starting point.

## One electron, two occupations

Starting from M. Shahnoor Rahman’s 63-atom cell, the [matched HSE calculations](research/occupations/README.md) use identical fixed ions, charge, spin and starting files. The two fixed inputs differ only in the occupations of minority-spin bands 126 and 127. With equal occupation, the site moments within each triangle become nearly equal. With integer occupation, the imbalance grows.

![The fixed equal levels overlap at this scale. The integer solution splits by 527.2 meV. The moment spread falls under equal occupation and grows for the other three preparations.](research/occupations/occupations.png)

| Occupations at Γ | Level separation (meV) | Largest spread within a carbon triangle (μB) |
|:---|---:|---:|
| Fixed ½, ½ | 0.085 | 0.000037 |
| Fixed 1, 0 | 527.205 | 0.09366 |
| Gaussian width 0.010 Ry | 523.801 | 0.09329 |
| Gaussian width 0.005 Ry | 527.273 | 0.09437 |

The total energy of the integer solution is **131.856 meV lower per cell** than that of the equal solution. This compares two constrained solutions. The larger 527.205 meV number measures the distance between two levels within one solution.

## Does the spin pattern rotate?

The [orientation test](research/occupations/orientation.md) starts with two different electronic preparations. Both use the ideal ionic positions during HSE. The pair of nearly zero moments moves from C1 and C26 to C3 and C44. Rotating A by the predicted +120° reduces its full spin-density mismatch with B by a factor of **318**. Rotating the other way barely changes it.

![Local moments on the six carbons in A and B. The relative spin-density mismatch is 1.042 without rotation and 0.00328 after the predicted rotation.](research/occupations/orientation.png)

## Which orbitals form a pair?

In M. Shahnoor Rahman’s [511-atom HSE calculation](research/orbitals/README.md), the odd bands 1017 and 1018 have $e_u$ character and the even bands 1022 and 1023 have $e_g$ character. Even the least well retained combination in either projected pair keeps over 99.5% of its weight after rotation. A [worked example](examples/rotation-pair/README.md) shows why this can happen even when the two energies differ.

![Six-carbon localization identifies two candidate pairs. The separations evolve at fixed band indices during exchange refinement.](research/orbitals/orbitals.png)

**The 511-atom outer exchange loop reached its iteration limit.** The final separations of 108 and 500 meV are diagnostics of that solution. Rahman’s separate [momentum mesh calculation](research/validation/README.md) places almost all of the minority electron away from Γ. The calculations leave size convergence, the relaxed ground state and [optical excitation energies](research/geometry/optical.md) open.

## Literature and exercises

The [reading notes](Rudimentary_Notes_Gali_n_Maze.md) follow [Gali and Maze](https://doi.org/10.1103/PhysRevB.88.235205) and the [later spectroscopy](reports/literature_followup.md). Three exercises use published values or a teaching model.

* [Charge states](reports/charge_states.md) shows why the crossing at 1.785 eV leaves the stable charge unchanged.
* [Parity mixing](reports/parity_mixing.md) derives the quadratic gain in dipole strength at weak coupling.
* [Hyperfine couplings](reports/hyperfine.md) compares the accuracy for ¹³C and ²⁹Si in neutral SiV⁰.

## Reproduce the calculations

Use Python 3.13 and Make from the repository root.

```sh
make setup
make replay
make site
```

Open `build/site/index.html` in a browser. The [build guide](publication/web-notes/README.md) covers editing and printing. The replay checks the stored data, runs the test suites and redraws the figures in `build/figures/`. Run `make calculations` for a fresh run of the three paper exercises.

The [research data guide](research/README.md) distinguishes the tests possible with these files from a new Quantum ESPRESSO calculation. The [input guide](research/occupations/inputs/README.md) covers the three preparations and four controls. The [original exercise run](runs/first_study/) retains its [recorded checksums](references/public_provenance.md).

## Research contributions

M. Shahnoor Rahman supervised the study, performed the original 511-atom and 63-atom mesh calculations, and provided the orbital projections. He asked which states form the $e_u$ and $e_g$ pairs. Shahriar Pollob investigated that question and the level splitting through symmetry analysis, Γ-only occupation controls and spin-density comparisons.
