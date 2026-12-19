# What would an optical calculation require?

The 527 meV separation is between two minority-spin levels in a single electronic solution. An optical transition involves two many-electron states. Their equilibrium atomic positions can differ.

![Schematic energy surfaces. Vertical absorption and emission keep the geometry fixed. The difference between the minima uses a separate relaxed geometry for each state.](optical.png)

The curves illustrate the distinction in arbitrary units. They contain no fitted SiV energies. Let $E_g$ and $E_e$ be the ground and excited total-energy surfaces and let $Q_g$ and $Q_e$ denote their respective minima.

| Quantity | Energy difference | Geometry |
|---|---|---|
| Vertical absorption | $E_e(Q_g)-E_g(Q_g)$ | Ground-state positions |
| Vertical emission | $E_e(Q_e)-E_g(Q_e)$ | Excited-state positions |
| Electronic difference between minima | $E_e(Q_e)-E_g(Q_g)$ | Each state relaxed separately |

A zero-phonon line estimate also needs a treatment of the difference in vibrational zero-point energies. The [paper notes](../../Rudimentary_Notes_Gali_n_Maze.md) discuss the optical assignments.

For a follow-up calculation, first identify the orbitals and the intended excitation. Track their character throughout self-consistency, check that the promoted electron stays in the intended state, then compare total energies at matched settings. Relaxation in each state is a further step. The [ground-state occupation test](../occupations/README.md) redistributes an electron within a pair. It supplies none of these excited-state energies.
