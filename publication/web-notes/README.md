# Building the illustrated notebook

The [section list](../content.json) controls order, titles and navigation. The introduction and [six-bond derivation](../../examples/six-bonds/README.md) use the same Markdown on GitHub and in the reader. For sections with separate drafts, `site_path` selects a shorter version for the reader and `path` selects the full text for print.

Write each link relative to the file containing it. Link to a section's full Markdown source to navigate to that section inside the reader. The builder resolves paths, checks local targets and copies the linked figures into the site. It renders mathematics as native MathML.

The print and web exercises share the [charge-state](../../figures/charge.png), [mixing](../../figures/mixing.png) and [hyperfine](../../figures/hyperfine.png) figures. The [plotting script](../../figures/teaching.py) checks its inputs against the [recorded hashes](../../references/public_provenance.json). The original figures and tables remain in the [reference run](../../runs/first_study/).

After [setup](../../README.md#reproduce-the-calculations), run `make test` and `make site`. Open `build/site/index.html` directly or run `make preview` and open [localhost:8000](http://localhost:8000). Rebuild after edits. The [template](../site.html) and [stylesheet](../study.css) control the layout.

## Redrawing the figures

Run `make replay` to redraw all figures in `build/figures/` and check the study. To redraw just the three paper exercises and the six-bond construction, run the following commands from the repository root. These commands leave the published images and the reference run intact.

```sh
.venv/bin/python -B figures/teaching.py --output-dir build/figures
.venv/bin/python -B examples/six-bonds/six_bonds.py --plot build/figures/combinations.png
```

## Publication and printing

Pushes to `main` trigger tests, reference checks and a GitHub Pages build. GitHub Pages serves the built site. Files excluded from the site remain visible if tracked in the repository.

The optional `make pdf` target requires Typst CLI 0.14.2. The two print collections focus on the original paper notes and exercises. The introduction and six-bond example are available in the HTML reader and repository. The website build has PDF downloads disabled.
