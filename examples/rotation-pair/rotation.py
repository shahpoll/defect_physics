"""Check rotation closure and level splitting in a dimensionless six-site model."""
import argparse
from pathlib import Path
import sys

import numpy as np

# Site order A0, A1, A2, B0, B1, B2. Columns give the images of the sites.
R = np.eye(6)[:, [1, 2, 0, 4, 5, 3]]
P = np.eye(6)[:, [3, 4, 5, 0, 1, 2]]
S = np.ones(6) / np.sqrt(6)
X = np.array([2, -1, -1, 2, -1, -1]) / np.sqrt(12)
Y = np.array([0, 1, -1, 0, 1, -1]) / 2
ZERO_ANGLE = np.rad2deg(np.arcsin(np.sqrt(2 / 3)))


def candidate(angle_deg):
    """Tilt y toward the uniform orbital s while holding x fixed."""
    theta = np.deg2rad(angle_deg)
    return np.column_stack((X, Y * np.cos(theta) + S * np.sin(theta)))


def projected_rotation(q, operator=R):
    """Return the rotated columns in the original orthonormal basis."""
    if q.ndim != 2 or not q.shape[1] or not np.allclose(
        q.conj().T @ q, np.eye(q.shape[1]), atol=1e-12, rtol=0
    ):
        raise ValueError("Expected orthonormal columns")
    return q.conj().T @ operator @ q


def weakest_retention(q, operator=R):
    """Minimize the retained probability over all normalized combinations."""
    return np.linalg.svd(projected_rotation(q, operator), compute_uv=False)[-1] ** 2


def invariant_phases(q, operator=R):
    """Assign phases only if the rotated space closes in this exact model."""
    m = projected_rotation(q, operator)
    if not np.allclose(operator @ q, q @ m, atol=1e-12, rtol=0):
        raise ValueError("Candidate space is not invariant under rotation")
    return np.sort(np.angle(np.linalg.eigvals(m), deg=True))


def plane_formula(angle_deg):
    """Squared scalar product of the plane normals before and after rotation."""
    return (1 - 1.5 * np.sin(np.deg2rad(angle_deg)) ** 2) ** 2


def hamiltonian(delta=0.0, t=-1.0, v=0.25):
    """Add opposite diagonal shifts to the even x and y orbitals."""
    bias = np.outer(X, X) - np.outer(Y, Y)
    return t * (R + R.T) + v * P + delta * bias / 2


def split_pair(delta):
    """Recover the doublet from the six energies at the chosen parameters."""
    if not 0 <= delta <= 0.4:
        raise ValueError("This identification uses 0 <= delta <= 0.4")
    h = hamiltonian(delta)
    # At t = -1 and v = 0.25, the top odd level is 0.75.
    # The lower even partner stays at or above 1.05 throughout this scan.
    energies, orbitals = np.linalg.eigh(h)
    q = orbitals[:, -2:]
    return energies[-2:], weakest_retention(q), np.linalg.norm(h @ R - R @ h)


def summary():
    print("Tilt of the candidate pair in the even sector")
    print("Angle (deg)    Weight for x    Weight for u    Minimum weight")
    for theta in (0, 30, 45, ZERO_ANGLE, 90):
        q = candidate(theta)
        a, b = np.linalg.norm(projected_rotation(q), axis=0) ** 2
        print(f"{theta:11.4f}    {a:12.2%}    {b:12.2%}    {weakest_retention(q):14.2%}")
    print("\nClosed spaces                  Minimum weight    Phases (deg)")
    for label, basis, op in (
        ("Even doublet", candidate(0), R),
        ("Two invariant singlets", np.eye(2), np.eye(2)),
        ("Entire even sector", np.column_stack((S, X, Y)), R),
    ):
        phases = invariant_phases(basis, op)
        text = ", ".join(f"{p:.0f}" for p in phases)
        print(f"{label:28s}   {weakest_retention(basis, op):14.2%}    {text}")
    print("\nBias    Lower    Upper    Minimum weight    ||[H,R]||_F")
    for delta in (0.0, 0.2, 0.4):
        (lower, upper), retained, norm = split_pair(delta)
        print(f"{delta:.2f}    {lower:.2f}     {upper:.2f}     {retained:13.2%}    {norm:11.6f}")


def plot(path):
    """Check both exact curves before rendering the numerical results."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
    import plotstyle as style

    angles = np.sort(np.append(np.linspace(0, 90, 361), ZERO_ANGLE))
    minimum = np.array([weakest_retention(candidate(a)) for a in angles])
    columns = np.array([np.linalg.norm(projected_rotation(candidate(a)), axis=0) ** 2
                        for a in angles])
    np.testing.assert_allclose(minimum, plane_formula(angles), rtol=0, atol=1e-13)
    bias = np.linspace(0, 0.4, 81)
    energies, retained, comm = zip(*(split_pair(d) for d in bias))
    lower, upper = np.array(energies).T
    np.testing.assert_allclose([lower, upper], [1.25 - bias / 2, 1.25 + bias / 2],
                               rtol=0, atol=1e-13)
    np.testing.assert_allclose(retained, 1, rtol=0, atol=1e-13)
    np.testing.assert_allclose(comm, np.sqrt(1.5) * bias, rtol=0, atol=1e-13)

    style.apply()
    fig, (a, b) = plt.subplots(1, 2, figsize=(7.5, 3.25))
    fig.subplots_adjust(left=0.083, right=0.981, bottom=0.163, top=0.895, wspace=0.285)
    for ax, letter, title in ((a, "a", "Changing the candidate pair"),
                              (b, "b", "Splitting the doublet")):
        style.panel(ax, letter, x=0, y=1.105)
        ax.set_title(title, fontsize=11, pad=7)
        style.minor(ax)
    a.set(xlabel=r"Mixing angle $\theta$ (degrees)", ylabel="Retained weight (%)",
          xticks=range(0, 91, 15), yticks=range(0, 101, 25), xlim=(-2, 92), ylim=(-5, 105))
    a.plot(angles, 100 * columns[:, 0], "--", color=style.TEAL, lw=1.35)
    a.plot(angles, 100 * columns[:, 1], ":", color=style.RUST, lw=1.7)
    a.plot(angles, 100 * minimum, color=style.BLUE, lw=1.7)
    a.text(69, 44, r"$x$", color=style.TEAL, fontsize=12)
    a.text(65, 86, r"$u_\theta$", color=style.RUST, fontsize=12)
    a.text(21, 24, r"$W_{\min}$", color=style.BLUE, fontsize=11)
    a.plot([ZERO_ANGLE] * 2, [0, 50], color=style.GRAY, lw=0.8, ls="--",
           marker="o", mfc="white", mec=style.INK, ms=4)
    a.text(ZERO_ANGLE + 2.5, 18, f"{ZERO_ANGLE:.2f}°", fontsize=9.5)

    b.set(xlabel=r"Bias $\delta$ (model units)", ylabel="Energy (model units)",
          xticks=np.arange(5) / 10, yticks=np.arange(105, 146, 10) / 100,
          xlim=(-0.01, 0.41), ylim=(1.025, 1.475))
    b.plot(bias, upper, color=style.TEAL, lw=1.6)
    b.plot(bias, lower, "--", color=style.RUST, lw=1.6)
    b.text(0.305, 1.43, r"$E_x$", color=style.TEAL, fontsize=11)
    b.text(0.305, 1.052, r"$E_y$", color=style.RUST, fontsize=11)
    b.text(0.27, 1.25, r"$W_{\min}=100\%$", ha="center", va="center",
           fontsize=11, color=style.BLUE)
    for i, color in [(1, style.TEAL), (0, style.RUST)]:
        b.plot(0.20, split_pair(0.20)[0][i], "o", color=color, mec="white", ms=5)
    path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(path, dpi=style.DPI, metadata={"Title": "Rotation closure and level splitting"})
    plt.close(fig)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--plot", type=Path, metavar="PATH", help="also save both panels")
    args = parser.parse_args(argv)
    summary()
    if args.plot is not None:
        plot(args.plot)


if __name__ == "__main__":
    main()
