# Identifying the SiV⁻ orbitals in a 511-atom cell

M. Shahnoor Rahman performed the 511-atom HSE calculation and provided the orbital projections. He asked which states form the $e_u$ and $e_g$ pairs. Shahriar Pollob tested the assignments using localization, inversion and rotation.

Four minority-spin states stand out by their weight on the six carbons closest to silicon. Inversion separates them into an odd pair and an even pair. A 120° rotation about the defect axis keeps more than 99.5% of each projected pair inside its original two-dimensional space, even for the least favorable mixture of the two states.

**The HSE calculation reached its outer exchange limit of 100 before convergence.** The values below describe the final recorded solution at fixed ionic positions.

![Four states have unusually high weight on the six neighboring carbons. The two energy separations grow during exchange refinement and level off near 108 and 500 meV.](orbitals.png)

| Minority-spin bands at Γ | Character | Six-carbon weights | Rotation phases | Minimum retained weight | Separation |
|:---|:---|:---|:---|---:|---:|
| 1017, 1018 | Odd, $e_u$-like | 30.65%, 32.51% | ±120.04° | 99.715% | 108.07 meV |
| 1022, 1023 | Even, $e_g$-like | 61.41%, 65.36% | ±120.07° | 99.540% | 499.90 meV |

## How the assignments were made

The split vacancy contains 510 C and one Si, with each of the six nearest carbons 1.944 Å from Si. The collinear calculation used Γ sampling and a 1 × 1 × 1 exchange grid with 1,023 spin-up and 1,022 spin-down electrons and omitted spin-orbit coupling. Quantum ESPRESSO's orthogonalized atomic projections capture 97.0% to 99.4% of the squared norm of these four states.

**Localization.** The left panel sums all projected orbital weights on the six carbons. A second check keeps two channels per carbon, $s$ and $p$ along the broken bond to the vacant site. In each channel we form the [six-bond symmetry combinations](../../examples/six-bonds/README.md) by selecting an inversion sign and subtracting the mean amplitude on each triangle. Summing squared amplitudes across both channels gives odd $E$ weights of 29.3% and 31.1% and even $E$ weights of 61.2% and 65.2%, respectively. The effective site count $(\sum_i w_i)^2/\sum_i w_i^2$ uses the weights on all atoms. It ranges from 9 to 23 for the four candidates, compared with 421 and 457 for bands 1019 and 1020.

**How much character lies outside the pair?** Within the recorded 10.50 to 16.60 eV window, the two odd states account for 70.3% of the local odd $E$ weight and the two even states for 84.6% of the local even $E$ weight. Across all saved spin-down bands these shares fall to 25.4% and 44.1%. The [channel rankings](rotation.json) show that the four states dominate locally in energy, while other bands also carry defect character. Rotation retention measures a different quantity.

**Inversion and rotation.** For a column of signed projections $c$, inversion through Si swaps opposite sites and reverses the $p$ components. The ratio $c^\dagger P c/(c^\dagger c)$ gives the parity. For each pair, QR factorization gives orthonormal columns $Q$. The rotation $R$ cycles $(x,y,z)$ to $(z,x,y)$ about [111], permuting like atoms with periodic boundaries and rotating the $p$ orbitals with them. In the Quantum ESPRESSO basis $(p_z,-p_x,-p_y)$, amplitudes $(u,v,w)$ map to $(-w,-u,v)$.

The saved block $M=Q^\dagger RQ$ gives a minimum retained weight of $\sigma_{\min}(M)^2$. Two individually invariant orbitals could retain all their weight but would have zero phases. The screen therefore requires at least 99% retention, a trace within 0.03 of −1 and eigenvalue phases within 2° of ±120°. These criteria test projected orbital character. Exact degeneracy would also require the electronic Hamiltonian to respect the symmetry. The two odd states are occupied, while the even states have occupations of 0.9953 and 0.0047.

## How the levels separate during exchange refinement

The right panel follows band indices through 99 spectra with a printed exchange error. At exchange record 20 the two separations are 3.1 and 31.7 meV. At record 30 they reach 106.7 and 496.4 meV. Only the final projections establish orbital character. The last 20 records span 0.2 and 0.4 meV in the odd and even separations. The inner self-consistency loop converged and the last reported exchange error was $10^{-7}$ Ry. The outer loop remained unfinished. The effect of a hybrid functional warning about core corrections remains unknown. The combined job log also reported invalid operations and division by zero without identifying the affected step. The level separations alone establish neither an optical transition energy nor a cause for the splitting.

The final atomic-sphere moments give an independent check of the broken threefold symmetry. The three opposite carbon pairs carry about 0.00488, 0.07203 and 0.12450 μB per site. Opposite sites remain nearly equivalent while sites related by a threefold rotation differ. This observation motivated the [occupation controls](../occupations/README.md) at fixed ions in the smaller cell. These three values are rounded observations from the full output, separate from the replay.

## Reproduce the analysis

Run from the repository root with NumPy and Matplotlib installed.

```sh
python3 -B research/orbitals/replay.py --output build/figures/orbitals.png
python3 -B -m unittest discover -s research/orbitals
```

The script verifies [checksums](SHA256SUMS), differences the final [state energies](states.tsv), checks the [local weights](local.tsv), diagonalizes the [rotation blocks](rotation.json) and rebuilds the [exchange series](exchange-series.tsv). Selected states retain full XML energy precision after conversion from Hartree to eV. Other state rows and parity values retain five decimal places. The printed spectra have 0.0001 eV resolution. Rebuilding the projections and rotation blocks would require the original wavefunctions and atomic projection data.

The ideal symmetry assignments follow [Gali and Maze, Sec. III A](https://doi.org/10.1103/PhysRevB.88.235205).
