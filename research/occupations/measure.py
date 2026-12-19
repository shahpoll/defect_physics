"""Recompute the 63-atom contrasts from compact QE endpoint records."""
from __future__ import annotations

import csv
import hashlib
import json
import math
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
HA_EV = 27.211386245988
CONTROLS = ("equalA", "integerA", "freeA", "narrowA")
CASES = ("equal", "A", "B", *CONTROLS)
SITES = (1, 3, 5, 26, 44, 54)


def require(ok, message):
    if not ok:
        raise ValueError(message)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def verify(root=HERE):
    files = set()
    for row in (root/"SHA256SUMS").read_text().splitlines():
        expected, relative = row.split()
        path = root/relative
        require(path not in files and digest(path) == expected, f"Changed file {relative}")
        files.add(path)
    require(files == set((root/"inputs").glob("*.in")) | set((root/"data").glob("*")),
            "Unexpected input or missing checksum")


def coordinates(deck):
    text = deck.read_text()
    cell = np.array([s.split() for s in text.split("CELL_PARAMETERS angstrom\n")[1].splitlines()[:3]], float)
    rows = [s.split() for s in text.split("ATOMIC_POSITIONS crystal\n")[1].splitlines()[:63]]
    require([r[0] for r in rows] == ["C"]*62 + ["Si"], "Unexpected composition or site order")
    return cell, np.array([r[1:] for r in rows], float)


def geometry(root=HERE):
    """Minimum-image displacements from Si and the active rotation about [111]."""
    cell, frac = coordinates(root/"inputs/equalA.in")
    require(np.array_equal(cell, 7.134*np.eye(3)), "Unexpected cell")
    x = frac - frac[-1]
    cart = (x-np.round(x)) @ cell
    ids = tuple(np.flatnonzero(np.linalg.norm(cart[:-1], axis=1) < 2.1)+1)
    require(ids == SITES, "Unexpected first shell")
    mapping = {}
    for i in SITES:
        target = np.roll(cart[i-1], 1)
        j, = np.flatnonzero(np.linalg.norm(cart-target, axis=1) < 1e-8)+1
        mapping[i] = int(j)
    return cart, mapping


def check_decks(root, audit):
    inputs = root/"inputs"
    cell, ref = coordinates(inputs/"equalA.in")
    for k in CASES:
        path = inputs/(k+".in")
        c, positions = coordinates(path)
        require(np.array_equal(c, cell) and np.array_equal(positions, ref), "HSE ions differ")
        if k in CONTROLS:
            require(digest(path) == audit[k]["sha256"]["scf.in"], "Matched input digest mismatch")
    fixed = []
    for name, target in (("equalA", [.5, .5]), ("integerA", [1., 0.])):
        settings, occ = (inputs/(name+".in")).read_text().split("\nOCCUPATIONS\n")
        values = np.array(occ.split(), float).reshape(2, 152)
        require(np.array_equal(values.sum(axis=1), [127, 126]), "Spin count changed")
        require(np.array_equal(values[1, 125:127], target), "Missing specified occupations")
        fixed.append((settings, values))
    require(fixed[0][0] == fixed[1][0] and
            np.array_equal(np.argwhere(fixed[0][1] != fixed[1][1]), [[1, 125], [1, 126]]),
            "Uncontrolled fixed comparison")
    free, narrow = ((inputs/(k+".in")).read_text() for k in CONTROLS[2:])
    require(free.replace("degauss=0.01,", "degauss=0.005,") == narrow, "Width control changed")
    _, perm = geometry(root)
    seed = json.loads((root/"data/geometry-map.json").read_text())
    require({str(k): v for k, v in perm.items()} == seed["C3_neighbor_map_1based"], "Wrong rotation")
    for tag in "EAB":
        c, pos = coordinates(inputs/f"seed{tag}.in")
        shift = np.linalg.norm((pos-ref)@c, axis=1)
        ids = np.flatnonzero(shift > 1e-8)
        require(np.array_equal(c, cell) and list(ids+1) == seed["seed_pairs_1based"].get(tag, []),
                "Unexpected seed displacement")
        for i in ids:
            reference = ref[i] - ref[-1]
            outward = (reference - np.round(reference)) @ c
            displacement = (pos[i] - ref[i]) @ c
            require(np.allclose(displacement, outward * shift[i]/np.linalg.norm(outward),
                                atol=1e-9, rtol=0), "Nonradial initial perturbation")
        require(np.allclose(shift[ids], seed["seed_displacement_angstrom"], atol=1e-9, rtol=0),
                "Displacement magnitude changed")
    return perm


def gamma_table(path):
    spectra = {name: {} for name in CASES}
    with path.open(encoding="utf-8") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            name, rank = row["case"], int(row["band_down"])
            energy, occ = float(row["eigenvalue_Ha"]), float(row["occupation"])
            require(name in spectra and rank not in spectra[name] and
                    math.isfinite(energy) and 0 <= occ <= 1+1e-7, "Invalid gamma export")
            spectra[name][rank] = (energy, occ)
    gaps = {}
    for tag, table in spectra.items():
        require(set(table) == set(range(120, 133)), "Incomplete gamma export")
        require(all(table[i][0] <= table[i+1][0] for i in range(120, 132)), "Unordered energies")
        gaps[tag] = (table[127][0]-table[126][0])*HA_EV*1000
    return spectra, gaps


def spread(values):
    return max(np.ptp(values[:3]), np.ptp(values[3:]))


def calculate(root=HERE):
    verify(root)
    def load(name):
        return json.loads((root/"data"/(name+".json")).read_text())
    log, spin = load("audit-results"), load("density-results")
    seed, pilot = load("seed"), load("density-check")
    require(set(log) == set(spin) == set(CASES), "Wrong endpoint set")
    perm = check_decks(root, log)
    spectra, gaps = gamma_table(root/"data/gamma.tsv")
    require(seed["charge-density.hdf5"] == spin["A"]["source_sha256"] and
            seed["data-file-schema.xml"] == spin["A"]["xml_sha256"], "Incorrect common seed")
    for name in CASES:
        r, d = log[name], spin[name]
        require(d["xml_sha256"] == r["sha256"]["data-file-schema.xml"], "Mismatched runs")
        require(d["grid"] == [81]*3 and abs(d["spin_muB"] - 1) < 1e-7 and
                abs(d["electrons"]-253) < 1e-7 and r["q"] == [1]*3, "Grid or charge discrepancy")
        require(0 < r["final_error_Ry"] <= (1e-9 if name in CONTROLS else 1e-8),
                "Exchange error exceeds the endpoint threshold")
        require(len(r["cycle_spreads"]) == 1+r["exx_steps"], "Cycle history incomplete")
        require(abs(spread(r["final_six"])-r["final_spread"]) < 1e-9, "Site spread mismatch")
        require(abs(r["cycle_spreads"][-1] - r["final_spread"]) <= .00010001,
                "Moment spread disagrees beyond print precision")
        require(abs(gaps[name]-1000*r["gamma_gap_eV"]) < 1e-8, "Energy mismatch")
        occ = [spectra[name][b][1] for b in (126, 127)]
        require(np.allclose(occ, r["occupations"], rtol=0, atol=1e-9)
                and abs(sum(occ)-1) < 1e-5, "Frontier occupation mismatch")
        require(math.isfinite(d["self_C3"]) and d["self_C3"] >= 0, "Invalid spin residual")
    # Both exports use the same underlying fields. Their agreement tests transcription.
    comparison = spin["B"]["comparisons"]["A"]
    mismatch = [comparison[k] for k in ("reverse_C3", "same_axes", "predicted_C3")]
    for value, key in zip(mismatch, ("AB_reverse_C3", "AB_same_axes", "AB_predicted_C3")):
        require(abs(value - pilot["relative_L2"]["spin"][key]) < 1e-10, "Grid mismatch")
    for tag in ("equal", "A", "B"):
        require(pilot["source_checks"][tag]["source_sha256"] == spin[tag]["source_sha256"],
                "Different source for the original spin grid")
        require(abs(pilot["relative_L2"]["spin"]["self_C3"][tag] - spin[tag]["self_C3"]) < 1e-10,
                "Self-rotation results disagree")
    moments = {k: dict(zip(SITES, log[k]["final_six"], strict=True)) for k in ("A", "B")}
    errors = [abs(moments["A"][i]-moments["B"][perm[i]]) for i in SITES]
    fixed_energy = 1000*HA_EV*(log["equalA"]["total_Ha"]-log["integerA"]["total_Ha"])
    return dict(gaps=gaps, mismatch=mismatch, site_error=max(errors), energy_meV=fixed_energy,
                audit=log, density=spin, moments=moments)


if __name__ == "__main__":
    x = calculate()
    print("case       splitting (meV)    self-rotation mismatch")
    for k in CASES:
        print(f"{k:10s} {x['gaps'][k]:16.7f} {x['density'][k]['self_C3']:20.8f}")
    print("Equal minus integer per cell (meV)", x["energy_meV"])
    print("Mismatch reduction factor", x["mismatch"][1]/x["mismatch"][2])
    print("Maximum rotated site difference (Bohr magnetons)", x["site_error"])
