PYTHON ?= .venv/bin/python

.PHONY: setup test replay pdf site all preview figures examples calculations

setup:
	python3.13 -m venv .venv
	"$(PYTHON)" -m pip install -r requirements.txt -r requirements-publication.txt

test:
	"$(PYTHON)" -B tools/check_study.py

replay:
	"$(PYTHON)" -B tools/check_study.py --replay

figures: replay

examples:
	mkdir -p build/figures
	"$(PYTHON)" -B examples/six-bonds/six_bonds.py --plot build/figures/combinations.png
	"$(PYTHON)" -B examples/rotation-pair/rotation.py --plot build/figures/rotation.png

calculations:
	"$(PYTHON)" -B run_study.py

pdf:
	"$(PYTHON)" -B tools/build_publication.py --format pdf

site:
	"$(PYTHON)" -B tools/build_publication.py --format site

all: replay
	"$(PYTHON)" -B tools/build_publication.py --format all

preview: site
	"$(PYTHON)" -m http.server 8000 --directory build/site
