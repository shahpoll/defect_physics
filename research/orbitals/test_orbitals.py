"""Numerical checks of the projected pairs and exchange history."""

import importlib.util
import json
from pathlib import Path
import unittest
from unittest.mock import patch

import numpy as np

spec = importlib.util.spec_from_file_location("orbital_replay", Path(__file__).with_name("replay.py"))
orbitals = importlib.util.module_from_spec(spec)
spec.loader.exec_module(orbitals)


class OrbitalTest(unittest.TestCase):
    def setUp(self):
        self.files = orbitals.checked_files()

    def test_recovered_pairs(self):
        result, states, gaps = orbitals.calculate(self.files)
        for row, expected in zip(result["pairs"], [
            (-1, 108.066262, .997147342, 120.041868, .2),
            (1, 499.897913, .995397589, 120.074407, .4),
        ]):
            parity, split, weight, angle, span = expected
            self.assertEqual(row["parity"], parity)
            self.assertAlmostEqual(row["splitting_meV"], split, places=6)
            self.assertAlmostEqual(row["least_retained"], weight, places=9)
            np.testing.assert_allclose(row["phases_deg"], [-angle, angle], atol=1e-6, rtol=0)
            self.assertEqual(row["range_last_20_meV"], span)
        np.testing.assert_allclose([row["share_of_saved_channel"] for row in result["pairs"]],
                                   [.2535511554, .4412958864], atol=1e-9, rtol=0)
        self.assertFalse(result["exchange_converged"])
        self.assertEqual(result["exchange_cap"], 100)
        self.assertEqual(gaps.shape, (99, 2))
        np.testing.assert_allclose(gaps[24], [35.8, 249.2], atol=1e-8)
        self.assertAlmostEqual(states[1023]["occupation"], .004688, places=6)

    def test_ideal_pair_and_two_singlets(self):
        c, s = -.5, np.sqrt(3)/2
        metrics = orbitals.rotation_metrics([[c, -s], [s, c]])
        self.assertTrue(orbitals.resembles_pair(metrics))
        singles = orbitals.rotation_metrics(np.eye(2))
        self.assertAlmostEqual(singles["least_retained"], 1)
        self.assertFalse(orbitals.resembles_pair(singles))
        leaking = orbitals.rotation_metrics(.95 * np.array([[c, -s], [s, c]]))
        self.assertFalse(orbitals.resembles_pair(leaking))

    def test_unitary_change_of_basis(self):
        u = np.array([[1, 1j], [1j, 1]]) / np.sqrt(2)
        for block in json.loads(self.files["rotation.json"])["rotation_blocks"]:
            m = np.asarray(block["matrix"])
            a = orbitals.rotation_metrics(m)
            b = orbitals.rotation_metrics(u.conj().T @ m @ u)
            self.assertAlmostEqual(a["least_retained"], b["least_retained"], places=12)
            np.testing.assert_allclose(a["phases_deg"], b["phases_deg"], atol=1e-10, rtol=0)

    def test_impossible_matrix(self):
        for matrix in (np.eye(3), np.eye(2) * 1.1, np.full((2, 2), np.nan)):
            with self.assertRaises(ValueError):
                orbitals.rotation_metrics(matrix)

    def test_projection_bound(self):
        self.files["local.tsv"] = self.files["local.tsv"].replace("0.2930435503681379", "0.9")
        with self.assertRaisesRegex(ValueError, "Directional"):
            orbitals.calculate(self.files)

    def test_inversion_conflict(self):
        states = orbitals.read_states(self.files["states.tsv"])
        states[1017]["parity"] = 1
        pair = json.loads(self.files["rotation.json"])["rotation_blocks"][0]
        with self.assertRaisesRegex(ValueError, "inversion"):
            orbitals.pair_result(states, pair)

    def test_exchange_status_and_endpoint(self):
        for bad in (self.files["exchange-series.tsv"].splitlines()[:-1],
                    self.files["exchange-series.tsv"].splitlines()):
            bad[-1] = bad[-1].replace("14.5958", "14.55")
            with self.assertRaises(ValueError):
                orbitals.calculate(dict(self.files, **{"exchange-series.tsv": "\n".join(bad)}))
        record = json.loads(self.files["rotation.json"])
        record["outer_exchange_converged"] = True
        self.files["rotation.json"] = json.dumps(record)
        with self.assertRaisesRegex(ValueError, "exchange status"):
            orbitals.calculate(self.files)

    def test_checksum(self):
        with patch.object(Path, "read_bytes", return_value=b"bad"):
            with self.assertRaisesRegex(ValueError, "Changed file"):
                orbitals.checked_files()


if __name__ == "__main__":
    unittest.main()
