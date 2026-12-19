"""Construct the six carbon bond combinations and count their D3d symmetries.

The basis contains one orthonormal inward-facing orbital per carbon.
"""
import argparse
from pathlib import Path

import numpy as np

LABELS = ("A0", "A1", "A2", "B0", "B1", "B2")
NAMES = ("a1g", "eg_x", "eg_y", "a2u", "eu_x", "eu_y")


def permutation(destinations):
    """Matrix acting on column vectors, with |j> sent to |destinations[j]>."""
    if sorted(destinations) != list(range(6)):
        raise ValueError("Expected a permutation of six sites.")
    return np.eye(6, dtype=int)[:, destinations]


# Subscripts cycle together. The transverse twofold axis interchanges
# triangles and reverses the cycle, fixing the subscript 0.
C3 = permutation([1, 2, 0, 4, 5, 3])
INVERSION = permutation([3, 4, 5, 0, 1, 2])
C2 = permutation([3, 5, 4, 0, 2, 1])


def coefficients():
    """Rows follow LABELS and columns follow NAMES, before normalization."""
    triangle = np.array([[1, 1, 1], [2, -1, -1], [0, 1, -1]]).T
    return np.block([[triangle, triangle], [triangle, -triangle]])


def basis():
    raw = coefficients()
    return raw / np.linalg.norm(raw, axis=0)


# The last six operations are the first six followed by inversion.
OPERATIONS = ("E", "R", "R^2", "S", "RS", "R^2S",
              "P", "PR", "PR^2", "PS", "PRS", "PR^2S")


def operations():
    """All 12 site permutations in the order above."""
    r, s = C3, C2
    proper = np.array([np.eye(6, dtype=int), r, r @ r, s, r @ s, r @ r @ s])
    return np.concatenate((proper, INVERSION @ proper))


def characters():
    """Extend the three D3 character rows to even and odd parity."""
    proper = {"A1": [1, 1, 1, 1, 1, 1],
              "A2": [1, 1, 1, -1, -1, -1],
              "E": [2, -1, -1, 0, 0, 0]}
    return {name + suffix: np.concatenate((row, sign * np.array(row)))
            for suffix, sign in (("g", 1), ("u", -1))
            for name, row in proper.items()}


def decompose():
    """Count fixed sites without using the constructed basis coefficients."""
    fixed = np.trace(operations(), axis1=1, axis2=2)
    counts = {}
    for name, row in characters().items():
        copies, remainder = divmod(int(row @ fixed), len(fixed))
        if remainder or copies < 0:
            raise ValueError(f"Invalid multiplicity for {name}")
        counts[name] = copies
    return fixed, counts


def plot(path):
    """Show the unnormalized carbon amplitudes viewed from the positive [111] end."""
    import sys
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Circle, Polygon

    sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
    import plotstyle as st
    st.apply()
    fig, axes = plt.subplots(2, 3, figsize=(7.2, 4.63))
    fig.subplots_adjust(left=.086, right=.982, top=.983, bottom=.083, wspace=.02, hspace=.085)
    angles = np.pi/2 + 2*np.pi*np.arange(3)/3
    triangle = np.column_stack((np.cos(angles), np.sin(angles)))
    sites = np.vstack((triangle, -triangle))
    labels = [r"$a_{1g}$", r"$e_{g,x}$", r"$e_{g,y}$",
              r"$a_{2u}$", r"$e_{u,x}$", r"$e_{u,y}$"]
    for i, (ax, vector) in enumerate(zip(axes.flat, coefficients().T)):
        ax.set_aspect("equal")
        ax.set(xlim=(-1.58, 1.58), ylim=(-1.34, 1.68))
        ax.set_axis_off()
        for points, line in [(triangle, "-"), (-triangle, (0, (3.5, 2.5)))]:
            ax.add_patch(Polygon(points, closed=True, fill=False, edgecolor="#75818D",
                                 lw=1.0, linestyle=line))
        ax.add_patch(Circle((0, 0), .17, facecolor="#EFF2F5", edgecolor="#9CA8B4", lw=.55))
        ax.text(0, 0, "Si", va="center", ha="center", fontsize=8.6)
        for j, ((x, y), value) in enumerate(zip(sites, vector)):
            color = st.BLUE if value > 0 else st.RUST if value < 0 else "white"
            ax.add_patch(Circle((x, y), .212, facecolor=color, lw=.85,
                                edgecolor=color if value else "#8595A3"))
            sign = f"{value:+d}".replace("-", "−") if value else "0"
            ax.text(x, y, sign, va="center", ha="center", size=10.4, weight="bold",
                    color="white" if value else st.GRAY)
            if i % 3 == 0:
                side = 1 if x >= 0 else -1
                ax.text(x + side*.28, y, rf"${LABELS[j][0]}_{{{LABELS[j][1]}}}$",
                        ha="left" if side > 0 else "right", va="center", fontsize=9.5)
        ax.text(0, 1.49, labels[i], fontsize=13.5, ha="center", va="center")
    for i, label in enumerate((r"Even $(g)$", r"Odd $(u)$")):
        box = axes[i, 0].get_position()
        fig.text(.045, box.y0 + .445 * box.height, label, rotation=90, size=10.6,
                 ha="center", va="center")
    fig.text(.525, .035, r"Signed amplitudes before normalization     $\cdot$     View along $[111]$",
             fontsize=9.4, ha="center", va="center")
    fig.savefig(path, dpi=st.DPI, facecolor="white", metadata={"Title": "Six carbon orbitals"})
    plt.close(fig)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--plot", type=Path, metavar="PATH", help="write the coefficient diagram")
    args = parser.parse_args(argv)

    print("Relative amplitudes of the six carbon orbitals")
    print("Site", *(f"{name:>6}" for name in NAMES))
    for site, values in zip(LABELS, coefficients()):
        print(f"{site:<4}", *(f"{i:6d}" for i in values))
    print("Divide each column by the square root of", (coefficients()**2).sum(axis=0))

    fixed, counts = decompose()
    print()
    print("Operation", *(f"{op:>4}" for op in OPERATIONS))
    print("Fixed    ", *(f"{n:4d}" for n in fixed))
    print("Multiplicity", "  ".join(f"{key}={n}" for key, n in counts.items()))
    print("Total dimension", sum(counts[key] * row[0] for key, row in characters().items()))
    if args.plot is not None:
        plot(args.plot)


if __name__ == "__main__":
    main()
