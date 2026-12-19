"""Count electrons in two minority band indices from a rounded mesh table."""
import csv
from decimal import Decimal as D
from pathlib import Path

TABLE = Path(__file__).with_name("mesh.csv")
# The four representatives describe orbits of 1, 3, 3 and 1 grid points.
EXPECTED = {(0, 0, 0): 1, (0, 0, -0.5): 3, (0, -0.5, -0.5): 3, (-0.5, -0.5, -0.5): 1}


def read_table():
    with TABLE.open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def count(rows):
    """Return Gamma, off-Gamma and total counts in electrons per cell."""
    contributions = {}
    for row in rows:
        k = tuple(D(row[key]) for key in ("kx", "ky", "kz"))
        n = int(row["multiplicity"])
        if k in contributions or EXPECTED.get(k) != n:
            raise ValueError("Unexpected or duplicate k point or incorrect multiplicity")
        occupations = [D(row[name]) for name in ("f126_down", "f127_down")]
        if not all(f.is_finite() and 0 <= f <= 1 for f in occupations):
            raise ValueError("Invalid single-spin occupation")
        gap = D(row["separation_meV"])
        if not gap.is_finite() or gap < 0:
            raise ValueError("Invalid level separation")
        contributions[k] = n * sum(occupations) / 8
    if contributions.keys() != EXPECTED.keys():
        raise ValueError("Incomplete mesh")
    total = sum(contributions.values())
    # Two occupations rounded to four decimals, with normalized weights.
    if abs(total - 1) > D("0.0001"):
        raise ValueError("Reported count inconsistent with one electron")
    gamma = contributions[(0, 0, 0)]
    return gamma, total - gamma, total


if __name__ == "__main__":
    at_gamma, away, total = count(read_table())
    print("Minority bands 126 and 127, rounded inputs, electrons per cell")
    print(f"At Gamma         {at_gamma:.7f}")
    print(f"Away from Gamma  {away:.7f}")
    print(f"Total            {total:.7f}")
