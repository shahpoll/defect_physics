"""Tests for the energy, geometry and orientation contrasts."""
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
import shutil
from measure import HERE, CONTROLS, calculate, check_decks, gamma_table, geometry, verify
from replay import angles


class ControlTests(TestCase):
    @classmethod
    def setUpClass(cls):
        cls.x = calculate()

    def test_fixed(self):
        self.assertAlmostEqual(self.x["gaps"]["integerA"], 527.205, places=3)
        self.assertAlmostEqual(self.x["gaps"]["equalA"], .085, places=3)
        self.assertAlmostEqual(self.x["energy_meV"], 131.856, places=3)
        self.assertLess(self.x["density"]["equalA"]["self_C3"], .001)
        self.assertGreater(self.x["density"]["integerA"]["self_C3"], 1)

    def test_smearing(self):
        gap = self.x["gaps"]
        self.assertAlmostEqual(gap["narrowA"]-gap["freeA"], 3.472, places=3)
        count = self.x["audit"]["narrowA"]["occupations"][1]
        self.assertTrue(0 < count < 3e-8)

    def test_independent_starts(self):
        gap = self.x["gaps"]
        self.assertAlmostEqual(1000*gap["equal"], .626, places=3)
        self.assertLess(abs(gap["A"]-gap["B"]), .005)
        for name, expected in [("A", {1, 26}), ("B", {3, 44})]:
            m = self.x["moments"][name]
            self.assertEqual({i for i, v in m.items() if abs(v) < .001}, expected)
            self.assertTrue(all(.089 < v < .093 for i, v in m.items() if i not in expected))

    def test_rotation(self):
        projected = angles()
        for i, j in geometry()[1].items():
            self.assertAlmostEqual((projected[j]-projected[i]) % 360, 120)
        rev, same, rotated = self.x["mismatch"]
        self.assertGreater(min(rev, same), 1.)
        self.assertEqual(round(same/rotated), 318)
        self.assertLess(self.x["site_error"], .000293)

    def test_cycle_precision(self):
        for k in CONTROLS:
            row = self.x["audit"][k]
            self.assertAlmostEqual(row["cycle_spreads"][-1], row["final_spread"], delta=.0001)

    def test_changed_parameter(self):
        with TemporaryDirectory() as d:
            copy = Path(d)/"study"
            shutil.copytree(HERE, copy)
            path = copy/"inputs/freeA.in"
            path.write_text(path.read_text().replace("0.01,", "0.02,"))
            with self.assertRaisesRegex(ValueError, "Changed file"):
                verify(copy)
            with self.assertRaisesRegex(ValueError, "input digest"):
                check_decks(copy, self.x["audit"])

    def test_missing_row(self):
        with TemporaryDirectory() as d:
            table = Path(d)/"gamma.tsv"
            table.write_text("\n".join((HERE/"data/gamma.tsv").read_text().splitlines()[:-1])+"\n")
            with self.assertRaisesRegex(ValueError, "Incomplete"):
                gamma_table(table)
