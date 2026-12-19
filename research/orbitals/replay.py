"""Identify minority-spin orbital candidates in the fixed 511-atom SiV cell."""

import argparse
import csv
from hashlib import sha256
import io
import json
import math
from pathlib import Path
import sys

import numpy as np

HERE = Path(__file__).resolve().parent
PAIRS = ((1017, 1018), (1022, 1023))


def require(condition, message):
    if not condition:
        raise ValueError(message)


def checked_files():
    expected = {"states.tsv", "rotation.json", "local.tsv", "exchange-series.tsv"}
    files = {}
    for line in (HERE / "SHA256SUMS").read_text(encoding="ascii").splitlines():
        digest, filename = line.split()
        require(filename in expected, f"Duplicate or unknown file: {filename}")
        expected.remove(filename)
        raw = (HERE / filename).read_bytes()
        require(sha256(raw).hexdigest() == digest, f"Changed file: {filename}")
        files[filename] = raw.decode("utf-8")
    require(not expected, "Incomplete checksums")
    return files


def read_states(text):
    rows = csv.DictReader(io.StringIO(text), delimiter="\t")
    states = {}
    for row in rows:
        n = int(row.pop("band"))
        r = {k: float(v) for k, v in row.items()}
        require(n not in states and all(map(math.isfinite, r.values())),
                f"Duplicate or nonfinite state {n}")
        require(0 <= r["occupation"] <= 1 and min(r["six_C"], r["Si"]) >= 0 and
                r["six_C"] + r["Si"] <= r["basis_weight"] <= 1.00001 and
                0 < r["basis_weight"] and abs(r["parity"]) <= 1.00001,
                f"Invalid weight, parity or occupation for state {n}")
        states[n] = r
    require(list(states) == list(range(1004, 1025)), "Incomplete spin-down spectrum")
    energies = [r["energy_eV"] for r in states.values()]
    require(energies == sorted(energies), "Band energies out of order")
    return states


def rotation_metrics(matrix):
    """Measure the least retained weight over all mixtures of a projected pair."""
    a = np.asarray(matrix, dtype=complex)
    require(a.shape == (2, 2) and np.isfinite(a).all(), "Invalid rotation matrix")
    singular = np.linalg.svd(a, compute_uv=False)
    require(singular[0] <= 1 + 1e-9, "A projected rotation cannot amplify the norm")
    phases = sorted(np.angle(np.linalg.eigvals(a), deg=True).tolist())
    return {"trace": float(np.trace(a).real), "phases_deg": phases,
            "least_retained": float(singular[-1] ** 2)}


def resembles_pair(metrics):
    return (metrics["least_retained"] >= 0.99 and abs(metrics["trace"] + 1) <= 0.03
            and len(metrics["phases_deg"]) == 2 and
            all(abs(actual - ideal) <= 2 for actual, ideal in
                zip(metrics["phases_deg"], (-120, 120))))


def pair_result(states, evidence):
    bands = tuple(evidence["bands"])
    lower, upper = [states[n] for n in bands]
    expected = -1 if bands == PAIRS[0] else 1
    require(all(abs(states[n]["parity"] - expected) <= 1e-5 for n in bands),
            "Unexpected inversion sector")
    require(all(states[n]["basis_weight"] > .95 for n in bands),
            "Low projection coverage for the selected states")
    require(abs(sum(states[n]["occupation"] for n in bands) -
                (2 if expected < 0 else 1)) < 1e-4, "Unexpected pair occupation")
    metrics = rotation_metrics(evidence["matrix"])
    require(resembles_pair(metrics), "Projected rotation fails the E screen")
    return dict(bands=bands, parity=expected, character="eu" if expected < 0 else "eg",
                splitting_meV=1000 * (upper["energy_eV"] - lower["energy_eV"]),
                six_C=[states[n]["six_C"] for n in bands],
                basis_weight=[states[n]["basis_weight"] for n in bands],
                occupations=[states[n]["occupation"] for n in bands], **metrics)


def read_local(text, states):
    """Check directional weights against the sum over all six carbons."""
    local = {}
    for row in csv.DictReader(io.StringIO(text), delimiter="\t"):
        n = int(row["band"])
        w = float(row["odd_E"]), float(row["even_E"])
        count = float(row["effective_sites"])
        require(n in states and n not in local and 1 <= count <= 511,
                "Invalid participation record")
        require(all(0 <= v <= 1 for v in w) and sum(w) <= states[n]["six_C"] + 1e-8,
                "Directional weights exceed the six-site projection")
        local[n] = (w, count)
    require(sorted(local) == [1007, 1008, *range(1017, 1025)], "Incomplete local table")
    return local


def exchange_series(text, states):
    """Difference the same band indices in each printed spin-down spectrum."""
    rows = list(csv.DictReader(io.StringIO(text), delimiter="\t"))
    require([int(row["exchange_record"]) for row in rows] == list(range(1, 100)),
            "Need all 99 exchange records in order")
    require(all(math.isfinite(float(x)) for row in rows for x in row.values()) and
            all(float(row["dexx_Ry"]) > 0 for row in rows), "Invalid exchange record")
    bands = [k for pair in PAIRS for k in pair]
    for spin in ("up", "down"):
        values = np.array([[float(row[f"{spin}_{k}_eV"]) for k in bands] for row in rows])
        require(np.all(np.diff(values, axis=1) >= 0), "Unordered energy levels")
        if spin == "down":
            endpoint = [states[k]["energy_eV"] for k in bands]
            require(np.all(np.abs(values[-1] - endpoint) < 0.00006),
                    "Final spin-down energies disagree with the XML export")
            gaps = 1000 * (values[:, 1::2] - values[:, 0::2])
    return gaps, float(rows[-1]["dexx_Ry"])


def calculate(files):
    states = read_states(files["states.tsv"])
    local = read_local(files["local.tsv"], states)
    record = json.loads(files["rotation.json"])
    require(record["atom_count"] == 511 and record["spin_channel"] == "down"
            and record["k_fractional"] == [0, 0, 0] and record["spin_orbit"] is False,
            "Different cell, spin or k point")
    require(record["inner_scf_converged"] is True and record["outer_exchange_converged"] is False
            and record["outer_exchange_limit"] == 100 and record["exchange_records"] == 99,
            "Unexpected exchange status")
    rotations = record["rotation_blocks"]
    require([tuple(row["bands"]) for row in rotations] == list(PAIRS),
            "Expected the two selected pairs in band order")
    gaps, error = exchange_series(files["exchange-series.tsv"], states)
    results = []
    for j, block in enumerate(rotations):
        pair = pair_result(states, block)
        bands = pair["bands"]
        pair["local_E"] = [local[n][0][j] for n in bands]
        pair["effective_sites"] = [local[n][1] for n in bands]
        pair["range_last_20_meV"] = round(float(np.ptp(gaps[-20:, j])), 5)
        ranking = record["local_rankings"][("Eu", "Eg")[j]]
        leaders = dict(ranking["top"])
        require(set(list(leaders)[:2]) == set(bands) and
                all(abs(leaders[b] - local[b][0][j]) < 1e-12 for b in bands),
                "Local channel leaders disagree with projections")
        share = sum(pair["local_E"]) / ranking["total_saved_trace"]
        require(abs(share - ranking["pair_share_all_saved"]) < 1e-12 and
                0 < share <= ranking["pair_share_window"] <= 1, "Invalid local share")
        pair["share_of_saved_channel"] = share
        results.append(pair)
    return {"pairs": results, "last_exchange_error_Ry": error,
            "exchange_converged": record["outer_exchange_converged"],
            "exchange_cap": record["outer_exchange_limit"]}, states, gaps


def plot(states, gaps, output):
    from matplotlib.backends.backend_agg import FigureCanvasAgg
    from matplotlib.figure import Figure
    sys.path.insert(0, str(HERE.parents[1] / "tools"))
    import plotstyle as style

    style.apply()
    fig = Figure(figsize=(7.2, 3.07), layout="constrained")
    FigureCanvasAgg(fig)
    a, b = fig.subplots(1, 2)
    a.set(xlim=(1012.35, 1024.65), ylim=(-3, 75), xticks=range(1013, 1025, 2),
          yticks=range(0, 71, 10), xlabel="Minority-spin band index",
          ylabel="Weight on six nearest carbons (%)")
    style.minor(a)
    colors = (style.BLUE, style.RUST, style.GRAY)
    groups = [*PAIRS, [n for n in range(1013, 1025) if all(n not in p for p in PAIRS)]]
    labels = [r"Odd ($e_u$-like)", r"Even ($e_g$-like)", "Other states"]
    for ns, label, color, marker in zip(groups, labels, colors, ("o", "s", "^")):
        w = [states[n]["six_C"] * 100 for n in ns]
        a.vlines(ns, 0, w, color=color, lw=.9)
        a.plot(ns, w, ls="none", marker=marker, ms=4.2, color=color, label=label)
    a.legend(loc="upper left", bbox_to_anchor=(.01, .995))

    b.set(xlim=(0, 101), ylim=(-25, 590), xticks=range(0, 101, 20),
          yticks=range(0, 551, 100), xlabel="Exchange record",
          ylabel="Level separation (meV)")
    x = np.arange(1, len(gaps) + 1)
    for j, (lo, hi) in enumerate(PAIRS):
        b.plot(x, gaps[:, j], color=colors[j], lw=1.2,
               ls="-" if j else (0, (4, 2)), marker=("o", "s")[j],
               markevery=(3, 5), ms=2.65, mew=0)
        split = 1000 * (states[hi]["energy_eV"] - states[lo]["energy_eV"])
        b.text(66, split + 23, f"{lo}, {hi}   ({split:.0f} meV)",
               color=colors[j], va="bottom", ha="center", fontsize=9)
    style.minor(b, x=4)
    for ax, letter, heading in zip((a, b), ("a", "b"),
                                   (r"SiV$^-$ at Γ, 511 atoms", "HSE exchange refinement")):
        style.panel(ax, letter, x=0, y=1.072)
        ax.set_title(heading, fontsize=10.5, pad=5)
    output.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(output, dpi=style.DPI, format="png")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, help="Write the two-panel PNG")
    args = parser.parse_args()
    result, states, gaps = calculate(checked_files())
    if args.output:
        require(args.output.suffix.lower() == ".png", "Choose a PNG file")
        plot(states, gaps, args.output)
    print(json.dumps(result, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
