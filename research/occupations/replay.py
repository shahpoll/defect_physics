"""Make the matched occupation and spin orientation figures from recorded data."""
import argparse
from pathlib import Path
import sys
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
from matplotlib.ticker import LogLocator, NullFormatter
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT/"tools"))
from plotstyle import apply, panel, minor, BLUE, RUST, TEAL, INK, PURPLE
from measure import calculate, CONTROLS, geometry, SITES


def levels(out, results):
    fig = plt.figure(figsize=(7.45, 3.25))
    left = fig.add_axes([.097, .171, .319, .728])
    right = fig.add_axes([.534, .171, .446, .728])
    left.set(xlim=(-.5, 1.63), ylim=(-350, 350), xticks=[0, 1],
             xticklabels=[r"$1/2,\,1/2$", r"$1,\,0$"], xlabel="Minority occupations",
             ylabel=r"$\varepsilon_i-\bar{\varepsilon}$ (meV)", yticks=np.arange(-300, 301, 100))
    left.tick_params(axis="x", top=False, length=0, pad=5)
    minor(left, x=0)
    left.axhline(0, ls=(0, (3, 3)), lw=.65, color="#abb4bd")
    left.set_title("Fixed occupations", fontsize=11, pad=7)
    for i, (key, col) in enumerate(zip(CONTROLS[:2], [BLUE, RUST])):
        gap = results["gaps"][key]
        for j, energy in enumerate([-.5*gap, .5*gap]):
            left.plot([i-.28, i+.28], [energy]*2, color=col, lw=1.6,
                      linestyle="--" if i == j == 1 else "-")
        if i:
            left.annotate("", (i+.18, gap/2), (i+.18, -gap/2),
                          arrowprops=dict(arrowstyle="<->", lw=.92, color=col, shrinkA=2, shrinkB=2))
            left.text(i+.04, 0, f"{gap:.1f} meV", rotation=90, ha="right", va="center",
                      color=col, bbox=dict(fc="white", ec="none", pad=.1))
        else:
            left.text(i, 27, f"{gap:.3f} meV", ha="center", color=col)
    right.set_title("Local moment imbalance", fontsize=11, pad=7)
    right.set(xlim=(-.55, 14.55), ylim=(-.006, .109), xticks=np.arange(0, 15, 2),
              yticks=np.linspace(0, .1, 6), xlabel="Electronic block index",
              ylabel=r"Moment spread ($\mu_{\rm B}$)")
    minor(right)
    for key, col, mark, line, title in zip(
            CONTROLS, [BLUE, RUST, TEAL, PURPLE], ["o", "s", "^", "D"],
            ["-", "-", "--", ":"], ["Fixed ½, ½", "Fixed 1, 0", "0.010 Ry", "0.005 Ry"]):
        data = results["audit"][key]["cycle_spreads"]
        right.plot(range(len(data)), data, color=col, marker=mark, lw=1.17, ms=4.7,
                   ls=line, mfc="white" if line != "-" else col, mew=.86, label=title)
    right.legend(loc="lower right", bbox_to_anchor=(.982, .048), fontsize=8.5)
    for ax, label in [(left, "a"), (right, "b")]:
        panel(ax, label, x=.005, y=1.1)
    fig.savefig(out/"occupations.png")
    plt.close(fig)


def angles():
    positions, _ = geometry()
    z = np.ones(3)/np.sqrt(3)
    y = positions[0] - positions[0].dot(z)*z
    y /= np.linalg.norm(y)
    x = np.cross(y, z)
    projected = positions @ np.stack([x, y]).T
    return {i: np.degrees(np.arctan2(*projected[i-1, ::-1])) % 360 for i in SITES}


def orientation(out, results):
    negative, identity, positive = results["mismatch"]
    angle = angles()
    moments = results["moments"]
    # Map and label coordinates are in typographic points.
    width, height = 476, 148
    fig = plt.figure(figsize=(width/72, height/72))
    canvas = fig.add_axes([0, 0, 1, 1])
    canvas.axis("off")
    canvas.set(xlim=(0, width), ylim=(0, height))

    def label(x, y, text, size=10.6, bold=False, align="center"):
        canvas.text(x, y, text, ha=align, va="center", fontsize=size,
                    fontweight="bold" if bold else "normal", color=INK)

    def point(x, y, low, radius=6):
        canvas.add_patch(Circle((x, y), radius, facecolor="white" if low else BLUE,
                                edgecolor=RUST if low else BLUE, lw=1.5 if low else 1, zorder=3))

    def map_sites(cx, cy, key, letter):
        label(cx-54, 140, f"({letter})", 11.4, True)
        label(cx, 140, "Orientation "+key, 11.4)
        for i, degrees in angle.items():
            low = abs(moments[key][i]) < .001
            theta = np.deg2rad(degrees)
            x, y = cx + 37.6*np.cos(theta), cy + 37.6*np.sin(theta)
            canvas.plot([cx, x], [cy, y], color=RUST if low else "#70777B",
                        lw=1.2 if low else 1, zorder=1)
            point(x, y, low)
            align = "center" if i in (1, 26) else ("right" if x < cx else "left")
            tx = x + {"center": 0, "left": 9.3, "right": -9.3}[align]
            ty = y + (12.5 if i == 1 else -12.5 if i == 26 else 0)
            label(tx, ty, f"C{i}", 10.4, align=align)
        canvas.add_patch(Circle((cx, cy), 9, facecolor="#f2f3f4",
                                edgecolor="#343a40", lw=.83, zorder=2))
        label(cx, cy, "Si", 10.3)

    map_sites(66, 76, "A", "a")
    map_sites(204, 76, "B", "b")
    point(15, 7.5, True, 4.2)
    label(25, 7.5, r"$|m_i| < 0.001\,\mu_{\rm B}$", 10.3, align="left")
    point(137, 7.5, False, 4.2)
    label(147, 7.5, r"$m_i \simeq +0.09\,\mu_{\rm B}$", 10.3, align="left")

    left, right, bottom, top = 317, 472, 34, 128
    label(left+7, 140, "(c)", 11.4, True)
    label(402, 140, "Full spin density", 11.4)
    ax = fig.add_axes([left/width, bottom/height, (right-left)/width, (top-bottom)/height])
    ax.set(yscale="log", ylim=(.001, 6.4), xlim=(-178, 178), yticks=[.001, .01, .1, 1])
    ax.set_xticks([-120, 0, 120], [r"$-120^\circ$", r"$0^\circ$", r"$+120^\circ$"])
    ax.yaxis.set_minor_locator(LogLocator(base=10, subs=range(2, 10), numticks=20))
    ax.yaxis.set_minor_formatter(NullFormatter())
    ax.set_ylabel(r"Relative $L^2$ mismatch", labelpad=2)
    ax.set_xlabel(r"Rotation of A about [111]", labelpad=2)
    for deg, val in [(-120, negative), (0, identity), (120, positive)]:
        expected = deg == 120
        color = BLUE if expected else INK
        ax.plot([deg], [val], marker="o" if expected else "s", markersize=5.7 if expected else 5,
                mfc=BLUE if expected else "white", mec=color, mew=1.05)
        ax.annotate(f"{val:.5f}" if expected else f"{val:.3f}", xy=(deg, val),
                    xytext=(0, 8.4), textcoords="offset points", ha="center", va="center",
                    fontsize=9.8, color=color)
    fig.savefig(out/"orientation.png", bbox_inches="tight", pad_inches=.04)
    plt.close(fig)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=ROOT/"build/figures")
    folder = parser.parse_args().output_dir
    folder.mkdir(parents=True, exist_ok=True)
    values = calculate()
    apply()
    levels(folder, values)
    orientation(folder, values)
