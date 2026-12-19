"""Draw three teaching figures from the unmodified reference tables."""
import argparse
import csv
import hashlib
import json
from pathlib import Path
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import plotstyle as st

RUN = Path("runs/first_study")
HASHES = json.loads((ROOT / "references/public_provenance.json").read_text())["published_files_sha256"]


def source(name):
    path = RUN / name
    raw = (ROOT / path).read_bytes()
    if hashlib.sha256(raw).hexdigest() != HASHES[path.as_posix()]:
        raise ValueError(f"Reference hash mismatch for {path.name}")
    return raw.decode("utf-8")


def table(name):
    return list(csv.DictReader(source(name).splitlines()))


def values(rows, column):
    return np.array([float(row[column]) for row in rows])


def charge_data():
    rows = table("charge_states/relative_formation_energies.csv")
    metrics = json.loads(source("charge_states/metrics.json"))
    f = values(rows, "fermi_above_vbm_eV")
    lines = np.array([values(rows, k) for k in
                      ("relative_q0_eV", "relative_qminus1_eV", "relative_qminus2_eV")])
    envelope = values(rows, "lower_envelope_relative_eV")
    a, b = metrics["reported_transition_levels_eV"]
    expected = np.array([np.zeros_like(f), a - f, a + b - 2*f])
    np.testing.assert_allclose(lines, expected, rtol=0, atol=1e-12)
    np.testing.assert_allclose(envelope, lines.min(axis=0), rtol=0, atol=1e-12)
    return f, lines, a, b


def charge():
    f, lines, a, b = charge_data()
    cross = (a + b) / 2
    delta = (b - a) / 2
    fig, ax = plt.subplots(figsize=(7.2, 4.05), layout="constrained")
    zoom = ax.inset_axes([.091, .126, .375, .34])
    colors = (st.BLUE, st.RUST, st.TEAL)
    for target in (ax, zoom):
        for energies, color, lo, hi in zip(lines, colors, (0, a, b), (a, b, f[-1])):
            target.plot(f, energies, color=color, ls=(0, (4, 2)), lw=.9)
            active = (f >= lo) & (f <= hi)
            target.plot(f[active], energies[active], color=color, lw=2.1)
        target.plot([a, b], [0, a-b], "o", ms=4.7, mec=st.INK, mew=.9, mfc="white")
    for x, y in [(a, 0), (b, a-b)]:
        ax.vlines(x, y+.17, 2.89, color=st.GRAY, lw=.65, ls=(0, (2, 2)))
        ax.text(x, 3.08, f"{x:.2f} eV", ha="center", va="bottom", fontsize=9.2)
    for i, (line, hue) in enumerate(zip(lines, colors)):
        x = .88*f[-1]
        ax.text(x, np.interp(x, f, line) + .32, rf"$q={-i}$", color=hue, fontsize=10.5)
    ax.set(xlim=(0, f[-1]), ylim=(-7.5, 3.91), ylabel="Relative formation energy (eV)",
           xlabel=r"$E_{\mathrm{F}}-E_{\mathrm{VBM}}$ (eV)")
    st.minor(ax)
    ax.legend(handles=[Line2D([], [], color=st.INK, lw=2.1, label="Lowest energy"),
                       Line2D([], [], color=st.INK, lw=.9, ls=(0, (4, 2)), label="Higher energy")],
              loc="upper right", fontsize=9.1, borderaxespad=.8)
    zoom.set(xlim=(1.31, 2.26), ylim=(-.98, .4), xticks=[a, cross, b],
             xticklabels=[f"{a:.2f}", f"{cross:.3f}", f"{b:.2f}"], yticks=[-.8, -.4, 0])
    zoom.tick_params(labelsize=8.3, pad=2.5, length=2.5)
    zoom.scatter([cross], [0], marker="x", color=st.INK, s=22, linewidth=1, zorder=5)
    zoom.annotate("", xy=(cross, 0), xytext=(cross, -delta),
                  arrowprops=dict(arrowstyle="<->", lw=.8, shrinkA=1.5, shrinkB=2.4,
                                  mutation_scale=7, color=st.INK))
    zoom.text(cross + .072, .198, f"{delta:.3f} eV", fontsize=8.8, ha="center", va="center")
    return fig


def mixing_data():
    scan = table("parity_mixing/dimensionless_mixing_sweep.csv")
    weak = table("parity_mixing/weak_mixing_limit.csv")
    x = values(scan, "lambda")
    y = values(scan, "lower_borrowed_intensity")
    energies = [values(scan, k + "_energy_over_Delta") for k in ("lower", "upper")]
    r = np.sqrt(1 + 4*x*x)
    analytic = 2*x*x / (r*(r+1))
    np.testing.assert_allclose(y, analytic, rtol=0, atol=1e-13)
    np.testing.assert_allclose(energies, [(1-r)/2, (1+r)/2], rtol=0, atol=1e-13)
    return x, energies, y, analytic, values(weak, "lambda"), values(weak, "lower_borrowed_intensity")


def mixing():
    x, energies, y, formula, weak, intensity = mixing_data()
    fig, (a, b) = plt.subplots(1, 2, figsize=(7.2, 3.23), layout="constrained")
    for i, ax in enumerate((a, b)):
        ax.set(xlabel=r"Coupling $\lambda=V/\Delta$", xlim=(-.53, .53),
               xticks=[-.5, -.25, 0, .25, .5], xticklabels=["−0.5", "−0.25", "0", "0.25", "0.5"])
        st.minor(ax)
        st.panel(ax, "ab"[i])
    for i, color in enumerate([st.BLUE, st.RUST]):
        a.axhline(i, ls=(0, (2, 2)), color=st.GRAY, lw=.7)
        a.plot(x, energies[i], lw=1.5, color=color)
        a.plot(0, i, "o", color=color, ms=3.4)
    a.set(ylim=(-.32, 1.47), ylabel=r"Eigenenergy $E/\Delta$",
          yticks=[-.25, 0, .25, .5, .75, 1, 1.25])
    a.text(0, .83, r"$E_+$   Bright at $\lambda=0$", color=st.RUST, ha="center")
    a.text(0, .12, r"$E_-$   Dark at $\lambda=0$", color=st.BLUE, ha="center")
    a.text(0, .48, r"$E_{\pm}/\Delta=(1\pm\sqrt{1+4\lambda^2})/2$", ha="center")
    b.plot(x, formula, lw=1.25, color=st.BLUE)
    b.plot(x[::20], y[::20], "o", ms=3.6, mew=.85, mec=st.BLUE, mfc="white")
    b.set(ylim=(-.007, .196), ylabel="Normalized borrowed dipole strength",
          yticks=[0, .04, .08, .12, .16])
    b.legend(["Analytic", "Numerical"], loc="upper center", bbox_to_anchor=(.57, .995),
             ncol=2, columnspacing=1.15, fontsize=8.5)
    inset = b.inset_axes([.33, .435, .435, .338])
    ref = np.geomspace(min(weak), max(weak), 60)
    inset.loglog(ref, ref**2, color=st.RUST, ls="--", lw=.95)
    inset.plot(weak, intensity, "o", ms=3.6, mew=.9, mfc="white", mec=st.BLUE)
    inset.set(xlim=(6e-5, 1.7e-2), ylim=(2.6e-9, 4e-4),
              xticks=[1e-4, 1e-3, 1e-2], yticks=[1e-8, 1e-6, 1e-4])
    inset.tick_params(which="major", labelsize=7.5, pad=2, length=2.5)
    inset.minorticks_off()
    inset.text(.16, .63, r"$\lambda^2$", fontsize=9, color=st.RUST, transform=inset.transAxes)
    return fig


ISOTOPES = ("13C", "29Si")
METHODS = ("experiment", "lda_no_core", "hse06_core")


def hyperfine_data():
    rows = table("hyperfine/hyperfine_derived_quantities.csv")
    data = {(r["isotope"], r["method"]): r for r in rows}
    keys = ("a_parallel_MHz", "a_perp_MHz", "a_iso_MHz")
    values_mhz = np.array([[float(data[atom, method][key]) for atom in ISOTOPES for key in keys]
                           for method in METHODS])
    residuals = values_mhz[1:] - values_mhz[0]
    for atom, start in zip(ISOTOPES, (0, 3)):
        for index, method in enumerate(METHODS[1:]):
            row = data[atom, method]
            recorded = [float(row[x + "_signed_error_MHz"]) for x in ("parallel", "perp", "iso")]
            np.testing.assert_allclose(residuals[index, start:start+3], recorded, rtol=0, atol=1e-11)
    return values_mhz, residuals


def hyperfine():
    values_mhz, residuals = hyperfine_data()
    fig, (a, b) = plt.subplots(1, 2, figsize=(7.2, 3.67), sharey=True)
    fig.subplots_adjust(left=.144, right=.974, wspace=.07, top=.846, bottom=.147)
    labels = ["Experiment", "LDA without core polarization", "HSE06 with core polarization"]
    y = np.array([5.5, 4.5, 3.5, 2, 1, 0])
    offsets = [0, .257, -.257]
    for i, (color, marker) in enumerate(zip((st.INK, st.BLUE, st.RUST), ("o", "s", "^"))):
        opts = dict(marker=marker, ls="none", ms=4.75, mew=.95,
                    mec=color, mfc="white" if i == 1 else color, label=labels[i])
        a.plot(values_mhz[i], y+offsets[i], **opts)
        if i:
            b.plot(residuals[i-1], y+offsets[i], **opts)
            for deviation, height in zip(residuals[i-1], y + offsets[i]):
                align_right = deviation > 8 or -8 < deviation < 0
                b.annotate(f"{deviation:+.1f}".replace("-", "−"), (deviation, height),
                           textcoords="offset points", xytext=(-5 if align_right else 5, 0),
                           color=color, fontsize=8.2, va="center",
                           ha="right" if align_right else "left")
    for x, ax in enumerate((a, b)):
        st.panel(ax, "ab"[x], y=.953)
        ax.axhline(2.75, color=st.GRAY, lw=.65, ls=(0, (2, 3)))
        st.minor(ax, y=None)
        ax.tick_params(axis="y", length=0)
    a.set_yticks(y, [r"$A_{\parallel}$", r"$A_{\perp}$", r"$A_{\mathrm{iso}}$"] * 2)
    for height, isotope in [(4.5, r"$^{13}\mathrm{C}$"), (1, r"$^{29}\mathrm{Si}$")]:
        a.text(-.201, height, isotope, ha="center", va="center",
               transform=a.get_yaxis_transform(), fontsize=11.2)
        a.plot([-.13]*2, [height-1.28, height+1.28], color="#A5B2C0", lw=.7,
               transform=a.get_yaxis_transform(), clip_on=False)
    a.set(xlim=(0, 105), ylim=(-.55, 6.42), xticks=np.arange(0,101,20),
          xlabel="Hyperfine coupling (MHz)")
    b.axvline(0, zorder=0, lw=.75, color=st.GRAY)
    b.set(xlim=(-22, 22), xticks=[-20, -10, 0, 10, 20], xlabel="Theory minus experiment (MHz)")
    fig.legend(*a.get_legend_handles_labels(), loc="upper center", bbox_to_anchor=(.545, .942),
               ncol=3, columnspacing=1.2, handlelength=1.15, fontsize=8.6)
    fig.suptitle(r"Hyperfine coupling in neutral $\mathrm{SiV}^{0}$", x=.55, y=.997, fontsize=11.2)
    return fig


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", required=True, type=Path)
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)
    st.apply()
    for name, render in (("charge", charge), ("mixing", mixing), ("hyperfine", hyperfine)):
        fig = render()
        try:
            fig.savefig(args.output_dir / (name + ".png"), dpi=st.DPI)
        finally:
            plt.close(fig)


if __name__ == "__main__":
    main()
