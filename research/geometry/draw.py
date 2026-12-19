"""Orthographic views of the fixed-ion input and a separate optical schematic."""
from dataclasses import dataclass
import argparse
from pathlib import Path
import sys

import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT/"tools"), str(ROOT/"research/occupations")]
from plotstyle import apply, BLUE, RUST, INK, GRAY
from measure import geometry, SITES

LINK = np.array([170, 184, 195])
CARBON = np.array([47, 112, 167])
SILICON = np.array([229, 142, 47])
HOST = np.array([192, 208, 220])


@dataclass
class View:
    """Orthographic sphere and cylinder surfaces with a common depth buffer."""
    width: float
    height: float
    sampling: int = 78

    def __post_init__(self):
        nx, ny = (max(2, round(span*self.sampling)) for span in (self.width, self.height))
        self.x = ((np.arange(nx)+.5)/nx-.5)*self.width
        self.y = ((np.arange(ny)+.5)/ny-.5)*self.height
        self.z = np.full((ny, nx), -np.inf)
        self.rgb = np.full((ny, nx, 3), 255, dtype=np.uint8)

    def bounds(self, p, q, radius):
        def span(axis, lo, hi):
            return slice(*np.searchsorted(axis, [lo-radius, hi+radius]))
        return (span(self.y, min(p[1], q[1]), max(p[1], q[1])),
                span(self.x, min(p[0], q[0]), max(p[0], q[0])))

    def surface(self, block, mask, depth, normals, color, gloss):
        mask = mask & (depth > self.z[block])
        if not np.any(mask):
            return
        self.z[block][mask] = depth[mask]
        x, y, z = (np.broadcast_to(value, mask.shape)[mask] for value in normals)
        light = np.clip(-.45*x+.56*y+.695*z, 0., 1.)
        specular = np.clip(-.245*x+.304*y+.921*z, 0., 1.)**29
        rim = np.clip(.55*x-.8*y, 0., 1.)**4
        shade = (.43 + .72*light + .16*rim)*(.72+.28*z)
        col = color * shade[:, None] + (gloss*specular + 15*rim)[:, None]
        self.rgb[block][mask] = np.clip(col, 0, 255).astype(np.uint8)

    def ball(self, center, radius, color):
        area = self.bounds(center, center, radius)
        x = (self.x[area[1]][None, :]-center[0])/radius
        y = (self.y[area[0]][:, None]-center[1])/radius
        h = 1-x*x-y*y
        z = np.sqrt(np.maximum(0, h))
        self.surface(area, h >= 0, center[2]+radius*z, (x, y, z), color, 92)

    def stick(self, p, q, radius=.108):
        delta = q - p
        length = np.hypot(*delta[:2])
        if length < 1e-6:
            return
        dx, dy = delta[:2]/length
        slope = delta[2]/length
        scale = np.hypot(1, slope)
        area = self.bounds(p, q, radius)
        x = self.x[area[1]][None, :]-p[0]
        y = self.y[area[0]][:, None]-p[1]
        u, v = dx*x + dy*y, (-dy*x + dx*y)/radius
        front = np.sqrt(np.maximum(0, 1-v*v))
        t = u + radius*slope*front/scale
        z = p[2] + u*slope + radius*front*scale
        normals = (-dy*v - dx*slope*front/scale, dx*v - dy*slope*front/scale, front/scale)
        self.surface(area, (abs(v) <= 1) & (t >= 0) & (t <= length), z, normals, LINK, 34)

    def plot(self, ax):
        ax.imshow(self.rgb, origin="lower", interpolation="lanczos", aspect="equal",
                  extent=(-self.width/2, self.width/2, -self.height/2, self.height/2))
        ax.set_axis_off()


def frame(p):
    z = np.ones(3)/np.sqrt(3)
    y = p[0] - p[0].dot(z)*z
    y /= np.linalg.norm(y)
    return np.stack([np.cross(y, z), y, z])


def crystal():
    xyz, _ = geometry()
    local = xyz @ frame(xyz).T
    shell = [i-1 for i in SITES]
    ids = np.flatnonzero(np.linalg.norm(xyz[:-1], axis=1) < 2.65)
    links = [(i, j) for i in ids for j in ids if i < j and np.linalg.norm(xyz[i]-xyz[j]) < 1.65]
    return local, shell, ids, links


def lattice(ax, turn, tilt, sampling=150, minimal=False):
    xyz, shell, ids, bonds = crystal()
    a, t = np.deg2rad([turn, tilt])
    c, s = np.cos(a), np.sin(a)
    u, v = np.cos(t), np.sin(t)
    basis = np.array([[c, -s, 0], [s*u, c*u, v], [-s*v, -c*v, u]])
    p = xyz @ basis.T
    if minimal:
        view = View(4.35, 4.35, sampling)
    else:
        ex, ey = np.abs(p[ids, :2]).max(axis=0)
        view = View(2*ex+.57, 2*ey+.57, sampling)
        for i, j in bonds:
            view.stick(p[i], p[j], .067)
        for i in ids:
            if i not in shell:
                view.ball(p[i], .218, HOST)
    for i in shell:
        view.stick(p[i], p[-1], .093)
        view.ball(p[i], .314, CARBON)
    view.ball(p[-1], .487, SILICON)
    view.plot(ax)
    return p


def structure(out):
    fig = plt.figure(figsize=(7.12, 3.25))
    ax = fig.add_axes([.005, .035, .49, .855])
    lattice(ax, 82, 20)
    ax = fig.add_axes([.53, .035, .45, .855])
    p = lattice(ax, 0, 0, 210, True)
    for j in SITES:
        x, y = p[j-1, :2]*1.39
        ax.text(x, y, f"C{j}", ha="center", va="center", fontsize=10)
    for x, tag, txt in [(.025, "(a)", "Diamond environment"), (.535, "(b)", "View along [111]")]:
        fig.text(x, .934, tag, weight="bold", size=11)
        fig.text(x+.217, .934, txt, ha="center", size=11)
    fig.savefig(out/"structure.png")
    plt.close(fig)
    fig = plt.figure(figsize=(5.6, 4.7))
    ax = fig.add_axes([0, 0, 1, 1])
    lattice(ax, 82, 20, 185)
    fig.savefig(out/"lattice.png", bbox_inches="tight", pad_inches=.015)
    plt.close(fig)


def optical(out):
    # Arbitrary units for two equal-curvature surfaces with displaced minima.
    fig, ax = plt.subplots(figsize=(6.6, 3.38))
    fig.subplots_adjust(left=.092, right=.986, top=.97, bottom=.154)
    ax.spines[["top", "right"]].set_visible(False)
    ax.set(xlim=(-1.12, 2.12), ylim=(-.1, 3.94), yticks=[], xticks=[0, 1],
           xticklabels=[r"$Q_g$", r"$Q_e$"], xlabel=r"Configuration coordinate, $Q$",
           ylabel="Electronic energy (schematic)")
    ax.tick_params(axis="x", top=False, pad=5)
    for q0, e0, col, tag in [(0, .2, BLUE, "Ground state"), (1, 2.46, RUST, "Excited state")]:
        q = np.linspace(q0-1.07, q0+1.07, 125)
        ax.plot(q, e0+1.1*(q-q0)**2, color=col, lw=1.65)
        ax.plot(q0, e0, "o", color=col, zorder=6)
        ax.text(q0+.13 if q0 else q0-.15, e0+.67, tag, ha="left" if q0 else "right", color=col)
        ax.vlines(q0, -.1, e0, color=GRAY, lw=.65, ls=(0, (3, 3)))
        ax.plot([q0, .5], [e0, e0], color=GRAY, ls="--", lw=.8)
    for x, y1, y2, col, tag, offset, align in [
            (0, .2, 3.56, BLUE, "Absorption", -.07, "right"),
            (.5, .2, 2.46, INK, r"$\Delta E_{\rm min}$", .055, "left"),
            (1, 2.46, 1.3, RUST, "Emission", .07, "left")]:
        ax.annotate("", xy=(x, y2), xytext=(x, y1),
                    arrowprops=dict(arrowstyle="<->" if x == .5 else "->", color=col,
                                    lw=1.15, mutation_scale=11, shrinkA=0, shrinkB=0))
        ax.text(x+offset, (y1+y2)/2, tag, va="center", ha=align, color=col)
    for x, y in [(0, 3.56), (1, 1.3)]:
        ax.plot(x, y, "o", mfc="white", mec=INK, ms=4.2)
    fig.savefig(out/"optical.png")
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=ROOT/"build/figures")
    out = parser.parse_args().output_dir
    out.mkdir(parents=True, exist_ok=True)
    apply()
    structure(out)
    optical(out)


if __name__ == "__main__":
    main()
