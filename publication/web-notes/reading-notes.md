# Reading notes

M. Shahnoor Rahman recommended [Gali and Maze, Phys. Rev. B 88, 235205 (2013)](https://doi.org/10.1103/PhysRevB.88.235205) as the starting point for this study. Page references follow the [eight-page preprint](https://arxiv.org/pdf/1310.2137v2).

DC - direct calculation, not experimental proof. IS - indirect support. PR - proposed mechanism/assignment. MU - understanding to check.

## 1. Questions behind the paper

- Which SiV electronic states explain the optical and magnetic signals?
  - Historical competing assignments of the Si-related optical center.
  - 1.68 eV line → negative SiV?
  - 1.31 eV line → neutral SiV?
  - KUL1 EPR signal → neutral SiV?
  - Origin of dark/shelving states?
  - [Sec. I, p. 1; Sec. III opening, p. 3.]
- Needed connection: atomic structure → electron count → spin/symmetry → measured transition. One optical line alone is insufficient.
- Keep two questions separate:
  1. Which assignment has support?
  2. Which microscopic mechanism was actually calculated?
- Evidence strength varies across the conclusions; neutral optical assignment needs particular care (§9).

## 2. Split-vacancy picture

- DC: substitutional Si beside a C vacancy → relaxed Si near the midpoint of two vacant C sites.
  - Six neighboring C atoms; axis along diamond ⟨111⟩.
  - Ideal symmetry: D3d, with inversion.
  - [Sec. III A, p. 3; Fig. 1, p. 2.]
- Sketch: remove two adjacent C atoms; put Si between their old sites.
  - Not a normal substitutional Si plus only one missing site in the final geometry.
  - **To learn:** sketch the structure and mark its inversion center.
- Six C dangling bonds → defect-molecule basis.
  - Symmetry selects combinations that can mix with Si orbitals.
  - eg combinations: C dangling-bond character; other symmetry channels can include Si.
  - A Si-related defect orbital need not be concentrated on Si.
  - [Sec. III A, p. 3; Figs. 2-3, pp. 3-4.]
  - The [six-bond construction](../../examples/six-bonds/README.md) groups the orbitals by symmetry before any electrons are added. The charge state determines how many electrons occupy them.

## 3. Electron counting

- Neutral reduced basis: 6 dangling-bond electrons + 4 from Si = 10 electrons.
- Low-energy occupation:

$$
a_{1g}^{2}a_{2u}^{2}e_u^{4}e_g^{2}.
$$

- Exponent = electron count, not number of orbital functions.
- An e level: 2 spatial functions × 2 spins → capacity 4 electrons.
- Neutral eg² ground configuration: triplet favored; added electrons fill the same manifold.
- [Sec. III A, p. 3; Secs. III C-D, pp. 4-6.]

| Charge state | Electrons in this defect basis | Active occupation | Spin in the paper's ground-state description |
|---|---:|---|---|
| SiV0 | 10 | eu4 eg2 | S = 1 |
| SiV− | 11 | eu4 eg3 | S = 1/2 |
| SiV2− | 12 | eu4 eg4 | S = 0, closed shell |

- Counts apply to this reduced basis, not all supercell electrons.
- Negative charge = added electron.
  - Hole picture: full e manifold → no holes; eg³ → one hole.
  - State which picture is being used.
- **To learn:** draw occupations. Counting alone gives no formation energy, stability proof, or optical wavelength.

## 4. Orbital labels vs many-electron terms

- Lowercase eg: 2-dimensional one-electron orbital representation; two orbital components.
- Term superscript, e.g. 2Eg: spin multiplicity 2S + 1; 2 → S = 1/2.
- Uppercase A/E: many-electron spatial symmetry.
  - A → orbital singlet; E → orbital doublet.
- g/u: even/odd inversion parity; not ground/upper.
- Examples in ideal D3d:
  - Neutral 3A2g: spin triplet, orbital singlet.
  - Negative 2Eg: spin doublet, orbitally degenerate.
  - Occupancy diagram ≠ many-electron term diagram.
  - [Sec. III A, p. 3; Sec. III C, pp. 4-5; Sec. III D, p. 6.]
- **To learn:** construct allowed terms from antisymmetrized electron states.
  - Hund's rule: first guide to spin ordering; full symmetry construction and energy calculation still needed.

## 5. Four different energies

| Quantity | What changes? | What it tells me |
|---|---|---|
| One-electron orbital energy | An eigenvalue in a specified electronic calculation | Energy relative to a stated reference. Orbital character requires the wavefunction or its projections. |
| Many-electron excitation energy | Electronic state, with the same overall charge | Cost of an excitation under specified geometric conditions |
| Optical ZPL energy | Ground and excited electronic states at their relaxed minima | An electronic transition energy, with vibrational qualifications |
| Thermal charge-transition level | Charge state and electron exchange with a reservoir | Fermi level where two relaxed formation energies are equal |

A stability boundary occurs where the charge state with the lowest formation energy changes. In the [three-state reconstruction](../../reports/charge_states.md), the neutral and doubly negative lines cross at 1.785 eV above the VBM. The singly negative state lies 0.355 eV below both at the crossing and remains the minimum from 1.43 to 2.14 eV.

- Optical excitation: electron rearrangement; total defect charge need not change.
- Charge conversion: charge exchange with a reservoir/host.
  - Photon-triggered conversion is possible; optical excitation energy ≠ thermal charge-transition level.
- Configuration-coordinate sketch:
  - Qg/Qe: ground-/excited-state equilibrium geometries.
  - Eg(Q)/Ee(Q): ground-/excited-state energy surfaces at geometry Q.
  - Vertical absorption: Ee(Qg) − Eg(Qg).
  - Vertical emission: Ee(Qe) − Eg(Qe).
  - Relaxed minima: Ee(Qe) − Eg(Qg), electronic approximation to ZPL.
  - **Missing input for a fuller ZPL:** zero-point vibrational corrections.
  - **To learn:** draw both surfaces and mark the relaxation energies.
- Paper method:
  - Constrained DFT → excited-state energies and nuclear relaxation.
  - Relaxed total energies + charged-cell corrections → charge-transition levels.
  - Not read from orbital eigenvalues.
  - [Sec. II, p. 2, Eqs. (3)-(4); Sec. III B, p. 4.]
- Neutral occupied eg: near VBM + 0.3 eV; eu: resonant below VBM.
  - Subtracting these orbital positions does not establish the observed ZPL.
  - [Sec. III A, p. 3.]
- Calculation/plot requirement: label energy type, units, charge state, and reference.

## 6. Valence-band resonance

- Defect character can survive energetic overlap with host bands.
  - “Resonant with valence band” ≠ irrelevant or fully delocalized.
- DC: eu defect resonance in valence band; localized eg gap state.
  - Defect also perturbs the valence-band edge → symmetry-resolved states involved in excitations.
  - [Sec. III A, p. 3; Figs. 2-3, pp. 3-4.]
- Check energies **and spatial character**:
  - DOS peak alone → insufficient evidence for localization.
  - Localized orbital alone → insufficient evidence for optical transition.
  - **Needed in future calculations:** orbital plots, projections, charge state, occupancy.

## 7. Bright SiV− transition

- DC: eu → eg promotion; bright 2Eu excited state above 2Eg ground state.
  - Relaxed optical energy: ≈1.72 eV.
  - Assigned experimental line: 1.68 eV.
  - Excitation-related relaxation energy: ≈0.03 eV.
  - [Sec. III C, p. 5; Fig. 5(a,c), p. 5.]
- Support: appropriate symmetry + total-energy difference + experimental comparison.
  - Stronger than matching an orbital eigenvalue to a line.
  - Agreement here supplies no universal error bar for other calculations.
- Author interpretation:
  - Similar charge distributions → small structural relaxation, weak vibrational sideband.
  - Different Si orbital contributions → qualitative explanation of ground-/excited-state fine-structure splitting differences.
  - **Paper limit:** no complete spin-orbit/vibronic spectrum.
  - [Sec. III C, p. 5.]

## 8. Shelving states and parity

- Shelving state: population outside the main bright optical cycle.
  - “Dark” need not mean different spin multiplicity.
- DC: excitations involving perturbed valence-band-edge states → additional same-spin states.
  - PR: shelving channels for SiV−.
  - Same parity as ground state in ideal inversion symmetry → electric-dipole emission to ground state forbidden.
  - [Sec. III C, pp. 5-6; Fig. 5(b,c), p. 5.]
- MU: electric-dipole operator is inversion-odd.
  - ⟨f|r|i⟩: two even states × odd operator → odd integrand → zero integral in inversion symmetry.
  - Opposite parity: necessary, not sufficient.
  - Full representation, polarization, spin, matrix element still matter.
  - Higher-order, phonon-assisted, and symmetry-breaking processes need separate treatment.
- In 2013 Gali and Maze proposed a weak near-infrared transition involving a distorted SiV⁻ shelving state (Sec. III C, p. 6).
  - [Neu et al. (2012), Secs. VI-VIII](https://arxiv.org/pdf/1204.4994) traced the 822.7 nm line and the main optical line to the same emitter. Photon correlations ruled out transitions into or out of the long-lived shelving level in the emitters they studied.
- Distortion caveat:
  - Homogeneous strain r → F r preserves r/−r pairing about the transformed center; F = deformation matrix.
  - Rotational symmetry can decrease while inversion survives.
  - Parity mixing requires inversion breaking; not every strain field qualifies.
  - Toy model tests this condition; **missing microscopic input** for a real SiV strain coefficient.
  - [Parity calculation](../../reports/parity_mixing.md).

## 9. How the 946 nm assignment changed for neutral SiV⁰

- [Optical and EPR measurements](https://doi.org/10.1103/PhysRevB.84.245208) linked the 946 nm line to neutral SiV⁰. Its ³A₂g ground state and calculated hyperfine pattern support the KUL1 comparison.
- [Gali and Maze (2013), Sec. III D](https://arxiv.org/pdf/1310.2137v2#page=6) indirectly favored a ³A₁ᵤ upper state. Their single-determinant treatment could not represent it. The ³Eᵤ excitation they could calculate came out at 1.63 eV, well above the measured 1.31 eV.
- [Green et al. (2019)](https://doi.org/10.1103/PhysRevB.99.161112) used stress spectroscopy to identify the bright upper level as ³Eᵤ and a dark ³A₂ᵤ partner about 6.8 meV below it. One calculated excitation cannot exclude a lower level of the same symmetry when vibrations couple to electronic motion.
- The 2013 paper also proposed a metastable state near 1.27 eV. [The isotope shift and stress response of the 976 nm feature](https://arxiv.org/pdf/1804.09141#page=4) support a vibrational origin for that feature.

## 10. Hyperfine coupling in neutral SiV⁰

- Hyperfine tensor: coupling of electronic and nuclear spins.
  - Isotropic part = trace/3; anisotropic part = traceless remainder.
  - Contact/dipolar contributions probe different aspects of spin density.
  - Appreciable contact coupling possible even if simple orbital picture places most unpaired density elsewhere.
  - [Sec. II, p. 2, Eqs. (1)-(2); Sec. III D, p. 6.]
- Table I, p. 6; pairs below = Aparallel/Aperpendicular, MHz:
  - 13C: experiment 66.2/30.2; LDA-nocp 51/12; HSE06-cp 68/28 → newer column closer.
  - 29Si: experiment 76.3/78.9; LDA-nocp 78/82; HSE06-cp 92/97 → newer column worse.
  - No uniform improvement.
- The introduction and methods of [arXiv v2](https://arxiv.org/pdf/1310.2137v2) name ²⁸Si. The corresponding passages in the [published article](https://doi.org/10.1103/PhysRevB.88.235205) use ²⁹Si, consistent with Table I.
  - [NIST](https://physics.nist.gov/PhysRefData/Handbook/Tables/silicontable1_a.htm) lists nuclear spin zero for ²⁸Si and one half for ²⁹Si. Only ²⁹Si can produce this spin hyperfine splitting.
- Core polarization emphasized for C; comparison also changes functional and supercell size.
  - **Missing matched comparison:** same settings, core contribution on/off.
  - Table does not isolate core polarization as sole cause.
- [Our hyperfine comparison](../../reports/hyperfine.md): table analysis, no new hyperfine DFT.

## 11. Method settings and limits

- The settings below describe the calculations in the paper. [Sec. II, pp. 2-3.]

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

- A change of code requires compatible pseudopotentials and fresh convergence checks for each observable.
- **Paper limit:** static distortions allowed; dynamic vibration-electronic coupling absent.
  - Lower-symmetry relaxed geometry does not establish full dynamic Jahn-Teller behavior or optical fine structure.
  - [Sec. III C, pp. 4-5.]
- Keep separate:
  - **To learn:** my concept gaps.
  - **Paper limit:** this 2013 method's boundary.
  - **Possible research question:** needs later-literature check.
  - Dynamic Jahn-Teller: limitation here; subsequent work exists. Check later work before any novelty claim.
- Further boundaries:
  - Formation-energy diagram → equilibrium thermodynamics; no optical pumping dynamics.
  - Proposed shelving pathway → no transition rates.
  - Large cell → reduced, not proven absent, finite-size error.
  - QE/PBE → different model from HSE06/VASP, not exact reproduction.

## 12. Worked examples

- The [six-bond derivation](../../examples/six-bonds/README.md) recovers the orbital labels in Fig. 2.
- The [charge-state exercise](../../reports/charge_states.md) reconstructs the reported crossings.
- [Parity mixing](../../reports/parity_mixing.md) explores a two-state model.
- [Hyperfine coupling in neutral SiV⁰](../../reports/hyperfine.md) compares both theoretical columns with experiment.
- The [question log](../../notes/questions.md) collects unresolved issues and checks against other papers.
