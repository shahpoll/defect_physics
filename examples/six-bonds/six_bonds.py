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
    """Plot the signed integer coefficients, without rescaling by column."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Circle, Polygon

    ink, teal, rust = "#122F40", "#006D69", "#B04423"
    fig, axes = plt.subplots(2, 3, figsize=(9, 5.95), facecolor="white")
    fig.subplots_adjust(left=.02, right=.98, top=.945, bottom=.082, wspace=.03, hspace=.12)
    # Orthographic schematic seen from the positive end of [111].
    a = np.pi/2 + 2*np.pi*np.arange(3)/3
    tri = np.column_stack((np.cos(a), np.sin(a)))
    pos = np.vstack((tri, -tri))
    labels = [r"$a_{1g}$", r"$e_{g,x}$", r"$e_{g,y}$",
              r"$a_{2u}$", r"$e_{u,x}$", r"$e_{u,y}$"]
    for i, (ax, vector) in enumerate(zip(axes.flat, coefficients().T)):
        ax.set_aspect("equal")
        ax.set_xlim(-1.49, 1.49)
        ax.set_ylim(-1.36, 1.54)
        ax.set_axis_off()
        for points, style in [(tri, "-"), (-tri, (0, (3, 2)))]:
            ax.add_patch(Polygon(points, closed=True, fill=False,
                                 edgecolor="#869DA5", lw=1.35, linestyle=style))
        ax.add_patch(Circle((0, 0), .126, facecolor="#E5EDF0", edgecolor="none"))
        ax.text(0, 0, "Si", ha="center", va="center", color=ink, size=9)
        for j, ((x, y), value) in enumerate(zip(pos, vector)):
            fill = teal if value > 0 else rust if value < 0 else "#FFFFFF"
            edge = fill if value else "#8DA3AA"
            ax.add_patch(Circle((x, y), .204, facecolor=fill, edgecolor=edge, lw=1.2))
            ax.text(x, y, f"{value:+d}".replace("-", "−") if value else "0",
                    ha="center", va="center", size=11.3, fontweight="bold",
                    color="white" if value else "#546873")
            if i % 3 == 0:
                side = 1 if x >= 0 else -1
                ax.text(x + side*.28, y, LABELS[j], ha="left" if side > 0 else "right",
                        va="center", color=ink, size=9.5)
        ax.text(0, 1.47, labels[i], ha="center", va="center", size=17, color=ink)
    fig.text(.5, .039, "Upper row   even under inversion     /     Lower row   odd under inversion",
             ha="center", color=ink, size=11)
    fig.savefig(path, dpi=180, facecolor="white", metadata={"Title": "Six dangling-bond combinations"})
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
