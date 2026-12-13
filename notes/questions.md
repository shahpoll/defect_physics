# Questions from the paper and model checks

I keep the original questions here and update each entry when a calculation or a measurement changes the answer.

Types: **my gap** = something I need to derive or understand; **paper limitation** = a boundary of the 2013 calculation; **potential question** = possible follow-up to assess against later literature, not an established research gap. Page numbers refer to the [8-page arXiv v2](https://arxiv.org/pdf/1310.2137v2).

| ID | Type | Question in my own words | Where it comes from | Next useful action / current status |
|---|---|---|---|---|
| Q01 | Worked example | How do six carbon dangling bonds give a1g + a2u + eu + eg? | Sec. III A, p. 3 and Fig. 2 | The [six-bond construction](../examples/six-bonds/README.md) gives the combinations. Can I reconstruct them after relabeling the bonds? |
| Q02 | My gap | Why does eg2 allow a spin triplet and singlets, and why is 3A2g the ground term in this description? | Secs. III A and III D, pp. 3, 6 | Build antisymmetric two-electron states; distinguish allowed terms from computed energy ordering. |
| Q03 | My gap | What is the electron count in the reduced defect basis, versus the entire supercell? | Sec. III A, p. 3 | Draw neutral/negative/doubly-negative occupancies and state the hole convention. |
| Q04 | My gap | Why cannot I subtract orbital energies and call the result a ZPL? | Sec. II, p. 2; Sec. III C, p. 5 | Draw configuration-coordinate surfaces; identify total energies and geometry. |
| Q05 | My gap | How can eu be in the valence band and still contribute a localized optical excitation? | Sec. III A, p. 3; Fig. 3, p. 4 | Separate energy overlap, hybridization, and spatial localization. |
| Q06 | My gap | How do formation-energy slopes favor each charge as EF changes? | Eqs. (3)-(4), p. 2; Fig. 4, p. 4 | Read the charge-state model report; derive crossings before discussing populations. |
| Q07 | Paper limitation | Why did the 2013 calculation favor ³A₁ᵤ for the neutral 946 nm line? | Sec. III D, p. 6 | The authors inferred ³A₁ᵤ because their ³Eᵤ excitation lay too high. [Stress spectroscopy](https://doi.org/10.1103/PhysRevB.99.161112) later assigned the bright upper state to ³Eᵤ. |
| Q08 | Paper limitation | Which conclusions require dynamic vibronic coupling beyond a static relaxed structure? | Sec. III C, pp. 4-5 | Compare the selective follow-up literature; dynamic JT has later treatments. This is not a claim that it remains unstudied. |
| Q09 | My gap | Which perturbations break inversion, and which only lower some other symmetry? | Sec. III C and Fig. 5, pp. 5-6 | Derive inversion preservation under a homogeneous affine strain; compare with parity-mixing model. |
| Q10 | Paper limitation | Are proposed shelving channels supported by energies only, or are rates and branching ratios calculated? | Sec. III C, pp. 5-6 | Mark the distinction: the paper proposes channels; a quantitative kinetic model is a separate task. |
| Q11 | My gap | Why is the Si contact coupling nonzero if the simple eg picture has no Si orbital contribution? | Sec. III D, p. 6 | Review spin-density overlap and polarization; do not reduce the tensor to atomic-orbital labels. |
| Q12 | Paper limitation | How do the principal-value errors change for neutral SiV⁰? | Table I, p. 6 | The [mean absolute error](../reports/hyperfine.md) falls from 17.20 to 2.07 MHz for ¹³C and rises from 2.63 to 17.30 MHz for ²⁹Si. Q13 asks what would isolate the cause. |
| Q13 | Paper limitation | How much improvement is due specifically to core polarization? | Sec. II, p. 2; Table I, p. 6 | Need matched functional/cell/settings with and without the core term; existing LDA/HSE comparison is confounded. |
| Q14 | Source discrepancy | Which isotope gives the silicon hyperfine splitting? | Secs. I and II, pp. 1-2 and Table I, p. 6 | The arXiv v2 introduction and methods mention ²⁸Si. The [journal article](https://doi.org/10.1103/PhysRevB.88.235205) uses ²⁹Si in both passages, matching Table I. |
| Q15 | Paper limitation | Which parts of the 2013 calculation need separate convergence checks? | Sec. II, pp. 2-3 | Compare the settings for total energies and hyperfine couplings. A bulk energy test alone cannot establish the accuracy of a local spin density. |
| Q16 | Potential question | How do timing measurements constrain the proposed SiV⁻ shelving transition? | Sec. III C, pp. 5-6 | [Neu et al.](https://doi.org/10.1103/PhysRevB.85.245207) ruled out a transition into or out of the long-lived shelving state for the 822.7 nm line in their emitters. |
| Q17 | Potential question | How does a real inversion-breaking environment mix parity and modify measurable oscillator strength? | Symmetry reasoning motivated by Sec. III C | Toy mixing can teach the trend; microscopic parameters and actual perturbations require new evidence. |
| Q18 | Potential question | What controls charge-conversion rates under a stated laser and sample environment? | Secs. III C-D and IV, pp. 6-7 | Separate equilibrium crossing reconstruction from optical kinetics; literature and rate inputs are not supplied by the first model. |

## Questions to work through

1. How do an orbital energy, a many-electron term, an optical transition and a charge transition differ?
2. Which measurement changed the assignment of the upper state of the 946 nm line?
3. How would a matched calculation isolate the contribution of core polarization to the carbon hyperfine error?
