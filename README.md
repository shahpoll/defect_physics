# The silicon-vacancy center in diamond

[Read the illustrated notebook](https://shahpoll.github.io/defect_physics/) · [Work through the derivation](examples/six-bonds/README.md) · [Reproduce the calculations](#reproduce-the-calculations)

**Why do six carbon dangling bonds give two individual orbitals and two pairs?** The six carbon neighbors of silicon form two triangles. Pairing opposite sites gives three even and three odd combinations. Within each group of three, one combination has equal amplitudes and the other two have amplitudes that sum to zero.

![Signed amplitudes on six carbon sites. In the upper row, opposite sites have equal coefficients. In the lower row their signs reverse.](examples/six-bonds/combinations.png)

The [worked example](examples/six-bonds/README.md) constructs all six orbitals from the ideal geometry in [Gali and Maze (2013), Fig. 2](https://arxiv.org/pdf/1310.2137v2#page=3). A separate count of the sites fixed by each of the 12 symmetry operations gives the same result, $A_{1g} \oplus E_g \oplus A_{2u} \oplus E_u$.

## Three numerical exercises

| Question | Approach | What the calculation shows |
|---|---|---|
| [Which charge state has the lowest energy?](reports/charge_states.md) | Reconstruct three lines from the published transition levels. | At 1.785 eV the neutral and doubly negative lines cross, but the singly negative state lies 0.355 eV lower. |
| [How does breaking inversion affect a transition?](reports/parity_mixing.md) | Diagonalize a dimensionless two-state model. | At weak coupling, the borrowed dipole strength grows quadratically. A physical strain coefficient would require more information. |
| [Does the newer hyperfine calculation improve agreement?](reports/hyperfine.md) | Compare the principal values in Table I for neutral SiV⁰ with experiment. | Mean absolute error falls from 17.20 to 2.07 MHz for ¹³C and rises from 2.63 to 17.30 MHz for ²⁹Si. |

The [reading notes](Rudimentary_Notes_Gali_n_Maze.md) and [follow-up papers](reports/literature_followup.md) trace how stress spectroscopy changed the assignment of the 946 nm line. The [source register](references/sources.md) distinguishes the preprint from the published article.

## Reproduce the calculations

Use Python 3.13 from the repository root. The six-bond script prints the coefficients, fixed-site counts and multiplicities.

```sh
python3.13 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt -r requirements-publication.txt
.venv/bin/python examples/six-bonds/six_bonds.py
make test
make site
```

Open `build/site/index.html` locally. [Build and editing notes](publication/web-notes/README.md) describe the HTML reader and optional print version.

- Run `make examples` to redraw the six-bond diagram. The [tests](tests/test_six_bonds.py) check the construction against Cartesian site coordinates and group characters.
- Run `.venv/bin/python run_study.py` for all three numerical exercises. Each run gets a fresh directory. The [reference results](runs/first_study/) contain inputs, code snapshots, CSVs, figures and checks. [Provenance](references/public_provenance.md) records their hashes.

## Scope

This study notebook uses published data, symmetry arguments and a two-state teaching model. It contains no new first-principles calculations or experimental measurements. Codex helped draft the explanations and generate the Python code, tests and figures.
