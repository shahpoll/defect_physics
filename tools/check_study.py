#!/usr/bin/env python3
"""Run the study tests and verify the published evidence. Optionally regenerate figures."""
import argparse
import os
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
SUITES = (
    "tests",
    "examples/rotation-pair",
    "figures",
    "research/orbitals",
    "research/occupations",
    "research/geometry",
    "research/validation",
)
OUTPUT = Path("build/figures")


def run(*args):
    """Use the current interpreter and the same source tree in every subprocess."""
    print(f"\n> python -B {' '.join(map(str, args))}", flush=True)
    env = dict(os.environ, PYTHONPATH=os.pathsep.join([str(ROOT / "src"), str(ROOT)]),
               PYTHONDONTWRITEBYTECODE="1", MPLBACKEND="Agg")
    subprocess.run([sys.executable, "-B", *args], cwd=ROOT, env=env, check=True)


def check():
    run("tools/check_reference.py")
    run("tools/check_public_text.py")
    # Separate discovery roots keep the two replay modules independent.
    for folder in SUITES:
        if not any((ROOT / folder).glob("test*.py")):
            raise SystemExit(f"No test files found in {folder}")
        run("-m", "unittest", "discover", "-s", folder, "-v")
    print(f"\nAll {len(SUITES)} test suites and both integrity checks passed.", flush=True)


def replay():
    """Use the numerical checks in each renderer without comparing image hashes."""
    (ROOT / OUTPUT).mkdir(parents=True, exist_ok=True)
    run("examples/six-bonds/six_bonds.py", "--plot", OUTPUT / "combinations.png")
    run("examples/rotation-pair/rotation.py", "--plot", OUTPUT / "rotation.png")
    run("figures/teaching.py", "--output-dir", OUTPUT)
    run("research/orbitals/replay.py", "--output", OUTPUT / "orbitals.png")
    run("research/occupations/replay.py", "--output-dir", OUTPUT)
    run("research/geometry/draw.py", "--output-dir", OUTPUT)
    run("research/validation/check_mesh.py")
    print(f"\nRegenerated study figures in {OUTPUT}.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--replay", action="store_true",
                        help="also rerun the figure scripts in build/figures and count occupations")
    args = parser.parse_args()
    try:
        check()
        if args.replay:
            replay()
    except subprocess.CalledProcessError as exc:
        return exc.returncode
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
