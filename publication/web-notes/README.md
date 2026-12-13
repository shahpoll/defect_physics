# Building the illustrated notebook

The [section list](../content.json) controls order, titles and navigation. The introduction and [six-bond derivation](../../examples/six-bonds/README.md) use the same Markdown on GitHub and in the reader. For six longer sections, `site_path` selects a shorter version for the reader and `path` selects the full text for print.

Write each link relative to the file containing it. Link to a section's full Markdown source to navigate to that section inside the reader. The builder resolves paths, checks local targets and copies the four figures into the site. It renders mathematics as native MathML.

After [setup](../../README.md#reproduce-the-calculations), run `make test` and `make site`. Open `build/site/index.html` directly or run `make preview` and open [localhost:8000](http://localhost:8000). Rebuild after edits. The [template](../site.html) and [stylesheet](../study.css) control the layout.

## Publication and printing

Pushes to `main` trigger tests, reference checks and a GitHub Pages build. GitHub Pages serves the built site. Files excluded from the site remain visible if tracked in the repository.

The optional `make pdf` target requires Typst CLI 0.14.2. The two print collections focus on the original paper notes and exercises. The introduction and six-bond example are available in the HTML reader and repository. The website build has PDF downloads disabled.
