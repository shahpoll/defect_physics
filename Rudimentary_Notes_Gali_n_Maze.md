# Reading Gali and Maze on the silicon-vacancy center in diamond

Which electronic states explain the optical and magnetic signals of a silicon-vacancy defect? M. Shahnoor Rahman recommended [Gali and Maze (2013)](https://doi.org/10.1103/PhysRevB.88.235205) as the starting point for this study. Page numbers refer to the [eight-page arXiv v2 manuscript](https://arxiv.org/pdf/1310.2137v2).

A **direct calculation** gives a quantity the authors computed. **Indirect support** combines their results with other evidence. A **proposal** is a mechanism suggested by the authors. The [follow-up notes](reports/literature_followup.md) compare these assignments with independent measurements and later calculations.

## 1. What question are they actually trying to answer?

My starting point is that an optical line is a clue, not a complete electronic-state diagram. I need to connect the atomic arrangement, electron count, spin, symmetry, and measured transition without treating any one clue as sufficient.

The introduction describes competing historical interpretations of the Si-related optical center. The paper seeks a more convincing connection between the 1.68 eV center and negative SiV, between the 1.31 eV center and neutral SiV, and between the neutral defect and the KUL1 EPR signal. It also asks where dark or shelving states could come from. This is a combined identification problem, not just a calculation of one band gap. [Paper: Sec. I, p. 1; Sec. III opening, p. 3.]

I should keep two questions separate: “Which assignment is supported?” and “Which microscopic mechanism has actually been calculated?” The authors' conclusion can be stronger in wording than the direct numerical evidence for a particular part. The neutral optical assignment below is the clearest place where I need to read the reasoning carefully.

## 2. First picture: what is a split vacancy?

**Direct calculation:** starting from a substitutional Si next to a carbon vacancy, their relaxation moves Si toward the midpoint between the two vacant carbon sites. This is the split-vacancy structure. Si has six neighboring carbons, with the defect axis along a diamond ⟨111⟩ direction. The ideal structure has inversion symmetry and point group D3d. [Paper: Sec. III A, p. 3; Fig. 1, p. 2.]

My mental drawing is: take out two adjacent carbons, then put one silicon between their old sites. The word “vacancy” in the name should not make me imagine only one missing site with Si sitting normally on the other. Before doing an electronic calculation, I should be able to sketch the actual structure and identify its inversion center.

The six carbon dangling bonds form a small basis for a defect-molecule picture. Symmetry tells me which combinations can mix with silicon orbitals. In the paper's model the eg combinations have carbon dangling-bond character, whereas other symmetry channels can mix with Si contributions. This helps explain why an orbital associated with a Si defect need not be concentrated on the Si atom. [Paper: Sec. III A, p. 3; Figs. 2-3, pp. 3-4.]

The [six-bond construction](examples/six-bonds/README.md) groups the orbitals by symmetry before any electrons are added. The charge state determines how many electrons occupy them.

## 3. Electron counting before sophisticated calculations

**My understanding of the paper's bookkeeping:** six dangling-bond electrons plus four supplied by Si give ten electrons in the neutral defect-molecule basis. The low-energy occupation is written

$$
a_{1g}^{2}a_{2u}^{2}e_u^{4}e_g^{2}.
$$

The exponents count electrons, not distinct orbital functions. An e level contains two spatial orbital functions; with two spin choices each, its capacity is four electrons. In the neutral ground configuration the two eg electrons favor a triplet arrangement. Adding electrons fills that same manifold. [Paper: Sec. III A, p. 3; Secs. III C-D, pp. 4-6.]

| Charge state | Electrons in this defect basis | Active occupation | Spin in the paper's ground-state description |
|---|---:|---|---|
| SiV0 | 10 | eu4 eg2 | S = 1 |
| SiV− | 11 | eu4 eg3 | S = 1/2 |
| SiV2− | 12 | eu4 eg4 | S = 0, closed shell |

These counts refer to the reduced orbital basis. Most electrons in the diamond supercell lie outside it. Each negative charge adds one electron. In the hole picture a filled e manifold has no holes, while an e manifold with three electrons has one hole.

The occupancy diagram alone cannot predict formation energies, equilibrium populations or optical wavelengths.

## 4. The symbols are doing several different jobs

The word “doublet” can describe spin multiplicity or orbital symmetry. The distinction matters when counting states.

- Lowercase **eg** is a two-dimensional one-electron orbital representation. Its two components are orbital degeneracy.
- A superscript in a term such as **2Eg** is **2S + 1**. Here 2 means S = 1/2, a spin doublet.
- Uppercase **A** or **E** labels the spatial symmetry of a many-electron state. An A state is orbital singlet; an E state is orbital doublet.
- **g/u** describes even/odd inversion parity. It does not mean ground/upper.

For example, the neutral **3A2g** ground state is spin triplet but orbital singlet. The negative **2Eg** state is spin doublet and orbitally degenerate in the ideal D3d description. An orbital occupancy diagram and a many-electron term diagram therefore answer different questions. [Paper examples: Sec. III A, p. 3; Sec. III C, pp. 4-5; Sec. III D, p. 6.]

My learning task is to derive the allowed terms from antisymmetrized electron states, rather than merely memorize the labels. Hund's rule is a useful first guide to spin ordering, but it is not a substitute for the full symmetry construction or an energy calculation.

## 5. Four energies I must not confuse

This seems central enough to keep as a separate checkpoint.

| Quantity | What changes? | What it tells me |
|---|---|---|
| One-electron orbital energy | An eigenvalue in a specified electronic calculation | Energy relative to a stated reference. Orbital character requires the wavefunction or its projections. |
| Many-electron excitation energy | Electronic state, with the same overall charge | Cost of an excitation under specified geometric conditions |
| Optical ZPL energy | Ground and excited electronic states at their relaxed minima | An electronic transition energy, with vibrational qualifications |
| Thermal charge-transition level | Charge state and electron exchange with a reservoir | Fermi level where two relaxed formation energies are equal |

A stability boundary occurs where the charge state with the lowest formation energy changes. In the [three-state reconstruction](reports/charge_states.md), the neutral and doubly negative lines cross at 1.785 eV above the VBM. The singly negative state lies 0.355 eV below both at the crossing and remains the minimum from 1.43 to 2.14 eV.

**My understanding:** optical excitation rearranges electrons without necessarily changing total defect charge. Charge conversion exchanges charge with a reservoir or the host. A photon can trigger conversion, but the optical excitation energy and thermal charge-transition level are still different quantities.

In a configuration-coordinate sketch, let Qg and Qe denote ground- and excited-state equilibrium geometries. Vertical absorption compares Ee(Qg) with Eg(Qg); vertical emission compares Ee(Qe) with Eg(Qe). The relaxed-minimum difference is the electronic approximation to the ZPL; zero-point vibrational corrections require additional care. Drawing both surfaces makes relaxation energy less mysterious.

The paper uses constrained DFT to obtain excited-state energies and nuclear relaxation. It defines charge-transition levels from **relaxed total energies with charged-cell corrections**, rather than reading them from an orbital plot. [Paper: Sec. II, p. 2, Eqs. (3)-(4); Sec. III B, p. 4.]

As a useful warning, its neutral occupied eg orbital lies near VBM + 0.3 eV, while eu is resonant below the VBM. Those orbital positions should not be subtracted and announced as the observed ZPL. [Paper: Sec. III A, p. 3.] My first program should make the labels and references explicit before it makes an attractive plot.

## 6. Why a state inside the valence band can still matter

My first cartoon of a color center would put every important orbital neatly inside the gap. This paper forces a better picture: an orbital can retain defect character while overlapping energetically with host-band states. “Resonant with the valence band” does not mean “irrelevant” or “completely delocalized.”

**Direct calculation:** the paper identifies an eu defect resonance in the valence band and a localized eg gap state. It also finds that the defect perturbs the valence-band edge, producing symmetry-resolved states that can enter excitations. [Paper: Sec. III A, p. 3; Figs. 2-3, pp. 3-4.]

My takeaway is to inspect both energies **and spatial character**. A density-of-states peak alone cannot establish localization; a localized-looking orbital alone cannot establish an optical transition. In future calculations I would want orbital plots, projections, and a clear statement of the charge and occupancy used.

## 7. The bright negative center: a fairly direct part of the argument

**Direct calculation and comparison:** for SiV−, promoting an electron from eu to eg produces the bright 2Eu excited-state description above the 2Eg ground state. The calculated relaxed optical energy is about 1.72 eV, compared with the experimentally assigned 1.68 eV line. Their excitation-related relaxation energy is about 0.03 eV. [Paper: Sec. III C, p. 5; Fig. 5(a,c), p. 5.]

This is stronger evidence than “a gap orbital happened to have a similar eigenvalue.” It combines a transition with appropriate symmetry, a computed total-energy difference, and comparison with observation. Still, the quoted agreement is evidence for this modeling approach on this case; it is not a universal error bar that I can transfer to every new calculation.

**Author interpretation:** similar charge distributions in the two electronic states help explain the small structural relaxation and weak vibrational sideband. The paper also offers a qualitative explanation for the difference in ground- and excited-state fine-structure splittings using differing Si orbital contributions. It does not calculate a complete spin-orbit/vibronic spectrum here. [Paper: Sec. III C, p. 5.]

## 8. What parity tells us about shelving states

I think of a shelving state as a place where population can pause outside the main bright optical cycle. “Dark” does not automatically mean a different spin multiplicity.

**Direct calculation plus proposed interpretation:** excitations involving perturbed valence-band-edge states yield additional same-spin states. The paper proposes these as shelving channels for SiV−. In the ideal inversion-symmetric description, their parity matches the ground state's, so electric-dipole emission to it is forbidden. [Paper: Sec. III C, pp. 5-6; Fig. 5(b,c), p. 5.]

**My derivation:** the electric-dipole operator is odd under inversion. In an integral ⟨f|r|i⟩, two even states with an odd operator make an odd integrand, whose integral vanishes in the symmetric system. Opposite parity is necessary here, but not sufficient for every transition: the full representation, polarization, spin, and matrix element still matter. Higher-order, phonon-assisted, and symmetry-breaking processes require separate treatment.

Gali and Maze proposed that a distortion could allow a weak near-infrared transition involving a shelving state of SiV⁻ (Sec. III C, p. 6). The timing data constrain that proposal. [Neu et al. (2012), Secs. VI-VIII](https://arxiv.org/pdf/1204.4994) traced the 822.7 nm line and the main optical line to the same emitter. Their photon correlations ruled out a transition into or out of the long-lived shelving level in the emitters they studied.

I also need to qualify its broad wording about distortion. A homogeneous strain transformation r → F r preserves the pairing of r and −r about the transformed center. Strain can lower rotational symmetry **while retaining inversion**. Parity mixing needs an inversion-breaking perturbation; not every strain field supplies one. A small parity-mixing model can illustrate this logical condition, but cannot predict a real SiV strain coefficient without microscopic input. See [the parity calculation report](reports/parity_mixing.md).

## 9. How the 946 nm assignment changed for neutral SiV⁰

The charge state and the symmetry of the emitting level are separate questions. [Optical and EPR measurements](https://doi.org/10.1103/PhysRevB.84.245208) linked the 946 nm line to neutral SiV⁰. The calculated ³A₂g ground state and hyperfine pattern support the comparison with KUL1.

[Gali and Maze (2013), Sec. III D](https://arxiv.org/pdf/1310.2137v2#page=6) favored a ³A₁ᵤ upper state indirectly. Their single-determinant method could not represent that state. They calculated a ³Eᵤ excitation at about 1.63 eV, well above the measured 1.31 eV, and used this difference together with the polarization evidence available to them.

Stress spectroscopy changed the upper-state assignment. [Green et al. (2019)](https://doi.org/10.1103/PhysRevB.99.161112) identified the bright upper level as ³Eᵤ and found a dark ³A₂ᵤ partner about 6.8 meV below it. A single calculated excitation at the wrong energy cannot rule out a lower state of the same symmetry when electronic motion couples to lattice vibrations.

The 2013 paper also proposed a metastable state near 1.27 eV. The observed 976 nm feature near that energy has a silicon isotope shift and stress response characteristic of a vibration. [Green et al., Fig. 3](https://arxiv.org/pdf/1804.09141#page=4)

## 10. Hyperfine coupling in neutral SiV⁰

**My understanding:** a hyperfine tensor connects electronic spin and nuclear spin. Its isotropic part is one third of the trace; its traceless part describes anisotropy. The contact and dipolar contributions probe different aspects of spin density. A nucleus can have appreciable contact coupling even when the simplest orbital picture places most unpaired density elsewhere. [Paper framework: Sec. II, p. 2, Eqs. (1)-(2); application: Sec. III D, p. 6.]

Table I is worth reading row by row. For 13C, experiment gives Aparallel/Aperpendicular = 66.2/30.2 MHz; their HSE06-cp result gives 68/28 MHz, closer than the older LDA-nocp pair 51/12 MHz. For 29Si, however, experiment gives 76.3/78.9 MHz, older LDA-nocp gives 78/82 MHz, and HSE06-cp gives 92/97 MHz. The newer column is **not uniformly better**. [Paper: Table I, p. 6.]

The introduction and methods of [arXiv v2](https://arxiv.org/pdf/1310.2137v2) name ²⁸Si. The corresponding passages in the [published article](https://doi.org/10.1103/PhysRevB.88.235205) use ²⁹Si, consistent with Table I. The [NIST isotope table](https://physics.nist.gov/PhysRefData/Handbook/Tables/silicontable1_a.htm) gives nuclear spin zero for ²⁸Si and one half for ²⁹Si. Only the latter can give the spin hyperfine splitting in this comparison.

The [hyperfine comparison](reports/hyperfine.md) shows why the metric matters. The mean absolute error for the three principal values falls for carbon and rises for silicon. For carbon, the error in the span of those values increases by 1 MHz. The functional, supercell size and treatment of core polarization all change together. Isolating the role of core polarization would require a matched comparison.

## 11. What did their method leave outside its reach?

The settings below come from Sec. II, pp. 2-3. The authors chose different numerical settings for some observables.

| Method ingredient | What the paper uses | What I should remember |
|---|---|---|
| Code and core treatment | VASP 5.3.2 for general calculations, PAW with projectors supplied with version 5.2 | The published methods specify VASP 5.3.3 for hyperfine calculations. |
| Main functional | HSE06, 25% mixing, screening 0.2 Å−1 | PBE is also used in establishing bulk settings; it is a different approximation. |
| Defect-cell sampling | The paper's “512-atom supercell” scale, Γ only | Treat this as the nominal host-supercell scale, not a claim that every defect configuration literally has 512 nuclei after removal/insertion. |
| Bulk primitive-cell sampling | 8 × 8 × 8; PBE total-energy check at 12 × 12 × 12 | The bulk check is separate from defect Γ sampling and is not a convergence proof for every defect observable. |
| Standard cutoffs | 370 / 740 eV for wavefunctions / charge density | VASP dataset/code-dependent choices; not transferable QE cutoffs. |
| Hyperfine cutoffs | 500 / 1000 eV | The hyperfine observable uses a stricter basis setting. |
| Geometry relaxation | Constant volume; forces below 0.01 eV/Å | Geometry convergence is distinct from electronic, cell-size, and excitation convergence. |
| Charged cells | Potential alignment and Lany-Zunger charge-correction scheme, paper Ref. 33 | Keep the correction convention with the total energies and reference. |
| Excitations | Constrained DFT | Check whether the desired term can be represented by the chosen determinant. |

Changing the electronic-structure code requires compatible pseudopotentials and fresh convergence checks. The paper permits static distortions but omits the dynamic coupling of vibrations and electronic states. A relaxed structure alone cannot determine the full dynamic Jahn-Teller behavior or its optical fine structure. [Paper, Sec. III C, pp. 4-5.]

The [follow-up papers](reports/literature_followup.md) describe how later models treated dynamic Jahn-Teller coupling and how to check those models against polarization measurements.

The formation-energy diagram describes equilibrium. Predicting optical pumping or shelving rates would require additional information. Finite-size errors can persist even in a large supercell.

## 12. Worked examples

The [six-bond construction](examples/six-bonds/README.md) derives the orbital labels in Fig. 2. The three numerical exercises cover [charge-state crossings](reports/charge_states.md), [parity mixing](reports/parity_mixing.md) and [hyperfine couplings in neutral SiV⁰](reports/hyperfine.md).

Use the [reading map](notes/reading_map.md), [glossary](notes/glossary.md) and [questions](notes/questions.md) to check which conclusions follow directly from the paper.
