#!/usr/bin/env python3
"""Check public text for long dashes and dated work/status notes."""
from pathlib import Path
import re
import os

ROOT = Path(__file__).resolve().parents[1]
TIMESTAMP = re.compile(r"\b\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}")
MONTH = r"(?:January|February|March|April|May|June|July|August|September|October|November|December)"
CALENDAR = re.compile(r"\b(?:\d{1,2}\s+" + MONTH + r"|" + MONTH + r"\s+\d{1,2})(?:st|nd|rd|th)?\b", re.I)
WORK_LABEL = re.compile(r"\b(?:draft log|prepared|draft expanded|accessed|access check(?:ed)?|check date|checked on)\b", re.I)


def audit(root, paths):
    failures = []
    inspected = 0
    for relative in paths:
        path = root / relative
        if not path.is_file():
            continue
        try:
            source = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        inspected += 1
        for number, line in enumerate(source.splitlines(), 1):
            if any(chr(code) in line for code in (0x2013, 0x2014)):
                failures.append(f"{relative}:{number}: use a hyphen or colon")
            if TIMESTAMP.search(line) or (WORK_LABEL.search(line) and CALENDAR.search(line)):
                failures.append(f"{relative}:{number}: keep exact work dates/times in local evidence")
    return inspected, failures


# The same audit works in a checkout, an extracted archive or a nested preview.
SKIP_DIRS = {
    ".git", ".hg", ".svn", ".venv", "venv", "__pycache__", ".pytest_cache",
    ".cache", ".matplotlib", ".mypy_cache", ".ruff_cache", ".tox", ".nox",
    "build", "dist", "_site", "tmp", "scratch", "node_modules",
}
LOCAL_REPORTS = {
    "references/local_environment.json", "references/installation.json",
    "references/package_manifest.json", "references/publication_installation.json",
    "reports/package_checks.json", "runs/first_study/study_manifest.json",
}


def public_paths(root):
    """Walk only the distributed study and the selected original run."""
    for directory, names, files in os.walk(root):
        folder = Path(directory)
        rel = folder.relative_to(root)
        names[:] = sorted(name for name in names if name not in SKIP_DIRS
                          and not name.startswith(".provenance_test_")
                          and not name.endswith(".save")
                          and not (folder / name / "pyvenv.cfg").is_file())
        if rel == Path("runs"):
            names[:] = [name for name in names if name == "first_study"]
        for name in sorted(files):
            path = rel / name
            if name == ".DS_Store" or (folder / name).is_symlink():
                continue
            if path.as_posix() in LOCAL_REPORTS:
                continue
            if path.parts[:2] == ("runs", "first_study") and name in {"manifest.json", "execution.log"}:
                continue
            if path.suffix.lower() in {".png", ".pdf", ".pyc", ".pyo", ".h5", ".hdf5", ".npy", ".npz"}:
                continue
            yield path


def main():
    inspected, failures = audit(ROOT, public_paths(ROOT))
    if failures:
        raise SystemExit("\n".join(failures))
    print(f"Checked {inspected} public text files. Punctuation and date checks passed.")


if __name__ == "__main__":
    main()
