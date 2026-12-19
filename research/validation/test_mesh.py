"""Checks on the compressed occupation table and its interpretation."""
from decimal import Decimal as D
import unittest

import check_mesh


class MeshTests(unittest.TestCase):
    def setUp(self):
        self.rows = check_mesh.read_table()

    def test_weighted_count_is_independent_of_order(self):
        expected = (D("0"), D("1.0000125"), D("1.0000125"))
        self.assertEqual(check_mesh.count(self.rows), expected)
        self.assertEqual(check_mesh.count(reversed(self.rows)), expected)

    def test_microelectronvolts_converted_to_mev(self):
        gaps = [D(row["separation_meV"]) for row in self.rows]
        self.assertEqual(gaps[0] * 1000, D("0.60"))
        self.assertEqual(gaps[-1] * 1000, D("0.59"))
        self.assertEqual(gaps[1:3], [D("180.3"), D("576.9")])

    def test_missing_or_duplicate_point(self):
        for rows in (self.rows[:-1], self.rows + self.rows[:1]):
            with self.assertRaises(ValueError):
                check_mesh.count(rows)

    def test_wrong_multiplicities_even_if_normalized(self):
        for row in self.rows:
            row["multiplicity"] = "2"
        with self.assertRaisesRegex(ValueError, "multiplicity"):
            check_mesh.count(self.rows)

    def test_invalid_data(self):
        for field, value in (("f126_down", "1.01"), ("f127_down", "NaN"),
                             ("separation_meV", "-1"), ("f127_down", "0.3")):
            rows = [dict(row) for row in self.rows]
            rows[1][field] = value
            with self.assertRaises(ValueError):
                check_mesh.count(rows)


if __name__ == "__main__":
    unittest.main()
