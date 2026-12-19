"""Compare two native Quantum ESPRESSO density grids for the 63-atom Γ study."""

import argparse
from hashlib import sha256
import json
from pathlib import Path
import xml.etree.ElementTree as ET

import numpy as np


def require(ok, message):
    if not ok:
        raise ValueError(message)


def unpack(datasets, shape):
    """Recover both real fields from QE's interleaved real and imaginary parts."""
    mill = np.asarray(datasets["MillerIndices"])
    require(mill.ndim == 2 and mill.shape[1] == 3 and mill.dtype.kind == "i",
            "Expected signed integer Miller indices with shape (ng, 3)")
    mill = mill.astype(np.int64)
    limit = np.array(shape) // 2
    require(np.all((mill >= -limit) & (mill <= limit)), "Aliased Miller index")
    pos = np.ravel_multi_index(tuple(mill.T), shape, mode="wrap")
    neg = np.ravel_multi_index(tuple(-mill.T), shape, mode="wrap")
    require(0 in pos and np.unique(pos).size == pos.size, "Missing G=0 or duplicate G")
    paired = np.isin(neg, pos)
    if paired.all():
        packing = "full"
    elif np.array_equal(paired, pos == neg):
        packing = "half"
    else:
        raise ValueError("Mixed half and full reciprocal packing")

    fields, errors = {}, {}
    for key, name in (("spin", "rhodiff_g"), ("charge", "rhotot_g")):
        raw = np.asarray(datasets[name])
        require(raw.dtype.kind == "f" and raw.dtype.itemsize == 8 and
                raw.ndim in (1, 2) and raw.size == 2 * pos.size and np.isfinite(raw).all(),
                f"Invalid {name} coefficients")
        real, imag = raw.reshape(-1, 2).T
        values = real + 1j * imag
        coeff = np.zeros(shape, dtype=complex)
        coeff.flat[pos] = values
        # Verify stored partners, including G=0, before filling missing partners.
        err = np.max(np.abs(coeff.flat[neg[paired]] - values[paired].conj()))
        require(err < 1e-10, f"Broken conjugate symmetry in {name}")
        coeff.flat[neg[~paired]] = values[~paired].conj()
        density = np.fft.ifftn(coeff) * coeff.size
        residue = np.max(np.abs(density.imag))
        require(residue < 1e-10, f"Complex density in {name}")
        fields[key] = density.real.copy()
        errors[key] = dict(max_conjugate_error=float(err), max_imaginary=float(residue))
    return fields, dict(packing=packing, stored_G=int(pos.size), residuals=errors)


def schema(root):
    """Read QE XML in atomic units and check the geometry used by the rotation."""
    for node in root.iter():
        node.tag = node.tag.split("}")[-1]
    output = root.find("output")
    require(output is not None, "Missing QE output")
    atoms = output.findall("atomic_structure/atomic_positions/atom")
    require([a.get("name") for a in atoms] == ["C"] * 62 + ["Si"], "Unexpected site order")
    cell = np.array([a.text.split() for a in output.findall("atomic_structure/cell/*")], float)
    pos = np.array([a.text.split() for a in atoms], float)
    require(cell.shape == (3, 3) and cell[0, 0] > 0 and
            np.allclose(cell, np.eye(3) * cell[0, 0], rtol=0, atol=1e-10),
            "Expected an axis-aligned cubic cell")
    require(pos.shape == (63, 3) and np.isfinite(pos).all() and
            np.allclose(pos[-1] / cell[0, 0], 1/16, rtol=0, atol=1e-10),
            "Expected the Si site on the [111] axis at (1,1,1)/16")
    ks = output.findall("band_structure/ks_energies/k_point")
    require(len(ks) == 1 and len(ks[0].text.split()) == 3 and
            np.max(np.abs(np.array(ks[0].text.split(), float))) < 1e-9,
            "Expected only the Γ point")
    grid = output.find(".//fft_grid")
    require(grid is not None, "Missing FFT grid")
    shape = tuple(int(grid.attrib[f"nr{i}"]) for i in (1, 2, 3))
    require(len(set(shape)) == 1 and shape[0] > 0, "Expected a cubic FFT grid")
    return output, cell, pos, shape


def integrals(fields, volume, output):
    """Check real-space normalization against the XML and the expected spin sector."""
    m = fields["spin"]
    dv = volume / m.size
    spin = float(m.sum() * dv)
    charge = float(fields["charge"].sum() * dv)
    absolute = float(np.abs(m).sum() * dv)
    require(abs(spin - 1) < 1e-6 and abs(spin - float(output.findtext("magnetization/total"))) < 1e-6,
            "Spin integral disagrees with 1 Bohr magneton or XML")
    require(abs(charge - 253) < 1e-4 and abs(charge - float(output.findtext("band_structure/nelec"))) < 1e-4,
            "Charge integral disagrees with 253 electrons or XML")
    require(abs(absolute - float(output.findtext("magnetization/absolute"))) < 1e-5,
            "Absolute magnetization differs from XML")
    return dict(electrons=charge, spin_muB=spin, absolute_spin_muB=absolute)


def rotate(field):
    """Active +120° rotation about [111] sends the site (x,y,z) to (z,x,y)."""
    return field.transpose(2, 0, 1)


def compare(a, b):
    require(a.shape == b.shape and a.ndim == 3 and len(set(a.shape)) == 1,
            "Both native grids must be cubic and identical in shape")
    norm = np.linalg.norm
    scale = norm(a.ravel())
    require(np.isfinite(scale) and scale > 0 and np.isfinite(b).all(), "Invalid density")
    return {key: float(norm((b - field).ravel()) / scale)
            for key, field in (("AB_reverse_C3", rotate(rotate(a))),
                               ("AB_same_axes", a), ("AB_predicted_C3", rotate(a)))}


def compare_saves(save_a, save_b):
    import h5py

    fields, checks = {}, {}
    for tag, save in (("A", save_a), ("B", save_b)):
        xml = (save / "data-file-schema.xml").read_bytes()
        output, cell, pos, shape = schema(ET.fromstring(xml))
        if tag == "A":
            first_cell, first_pos, first_shape = cell, pos, shape
        else:
            require(shape == first_shape and np.allclose(cell, first_cell, rtol=0, atol=1e-10)
                    and np.allclose(pos, first_pos, rtol=0, atol=1e-10),
                    "Different FFT grid, cell or ordered ion positions")
        path = save / "charge-density.hdf5"
        with h5py.File(path, "r") as datasets:
            fields[tag], item = unpack(datasets, shape)
        item.update(integrals(fields[tag], np.linalg.det(cell), output))
        item.update(source_sha256=sha256(path.read_bytes()).hexdigest(),
                    xml_sha256=sha256(xml).hexdigest())
        checks[tag] = item
    return dict(grid=list(first_shape), source_checks=checks,
                relative_L2={k: compare(fields["A"][k], fields["B"][k]) for k in fields["A"]})


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("A", type=Path, help="First QE .save directory")
    parser.add_argument("B", type=Path, help="Second QE .save directory")
    args = parser.parse_args()
    try:
        result = compare_saves(args.A, args.B)
    except ImportError as exc:
        parser.error(f"The optional density comparison requires h5py ({exc})")
    except (OSError, ValueError, TypeError, KeyError, ET.ParseError) as exc:
        parser.error(str(exc))
    print(json.dumps(result, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
