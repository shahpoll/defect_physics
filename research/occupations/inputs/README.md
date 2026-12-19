# Preparing the 63-atom calculations

The Γ-only inputs use the 63-atom cell from M. Shahnoor Rahman’s [mesh calculation](../../validation/README.md). They describe three initial preparations and four subsequent [occupation controls](../README.md). The [analysis](../measure.py) runs on the supplied tables without Quantum ESPRESSO. A fresh electronic calculation requires the pseudopotentials and a new preparation of the starting states.

## Prepare the starting states

The calculations used Quantum ESPRESSO 7.5. Use independent working directories with `./upf` for the C and Si ONCVPSP v0.4.1 PBE files and `./tmp` for scratch data. Check the pseudopotential hashes against [seed.json](../data/seed.json). The inputs use the same `siv63` prefix. Preserve each completed calculation before starting another.

| PBE input | Initial carbon displacement | HSE input at ideal positions |
|---|---|---|
| [seedE.in](seedE.in) | None | [equal.in](equal.in), fixed equal occupation |
| [seedA.in](seedA.in) | Sites 1 and 26 outward by 0.020 Å | [A.in](A.in), Gaussian 0.010 Ry |
| [seedB.in](seedB.in) | Sites 3 and 44 outward by 0.020 Å | [B.in](B.in), Gaussian 0.010 Ry |

Run `pw.x -in seedA.in` for preparation A, for example. Use a fresh HSE directory containing the saved PBE density, wavefunctions and schema in `./tmp/siv63.save`. Run `pw.x -in A.in`. Check that the density and wavefunctions were read from file and that the final coordinates match the ideal cell. Use `projwfc.x -in proj.in` in the corresponding directory for [orbital projections](proj.in). Repeat for the other two rows to compare [orientations](../orientation.md).

## Start all four controls from HSE A

Copy the converged **HSE A** density, both spin wavefunction files and schema XML into a separate `./tmp/siv63.save` for each control. Use the same two pseudopotentials. Omit exchange caches and restart files. Run each as a new SCF with `pw.x -in` and the corresponding input.

* [equalA.in](equalA.in) and [integerA.in](integerA.in) differ only at spin-down bands 126 and 127. Both use `conv_thr_init=2d-2`.
* [freeA.in](freeA.in) and [narrowA.in](narrowA.in) use the default initial threshold and differ only in Gaussian width.

The cubic cell is 7.134 Å across, with 62 C and one Si, charge −1 and 127 spin-up and 126 spin-down electrons. HSE uses 25% exact exchange, screening 0.106 bohr⁻¹ and cutoffs of 80, 350 and 80 Ry for wavefunctions, charge density and exchange. Both momentum grids use Γ. Spatial symmetrization and spin-orbit coupling are off.

## Verify a rerun

Confirm inner and outer convergence, the actual exchange grid, spin totals and first-block moment pattern. The initial HSE runs target $10^{-8}$ Ry and the four controls target $10^{-9}$ Ry. The input time limits can stop a calculation early. Check [excluded attempts and the core-correction warning](../../validation/README.md) before accepting an endpoint.

[The seed record](../data/seed.json) identifies all six original files by SHA-256. The saved density and schema hashes also match the [A endpoint](../data/density-results.json). The public inputs use relative pseudopotential paths. For the initial preparations, the original run hashes in the [endpoint record](../data/audit-results.json) can therefore differ from the [public file checksums](../SHA256SUMS). The four common-start HSE input hashes match the run record exactly. The checkpoint files, pseudopotentials and raw output logs are absent. A regenerated seed may select a different orientation. Compare the site moments and spin densities before assigning it the same label.
