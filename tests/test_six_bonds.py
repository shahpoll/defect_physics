"""Independent checks of the six-site basis and D3d character count."""
import importlib.util
from pathlib import Path
import unittest

import numpy as np

SCRIPT = Path(__file__).resolve().parents[1] / "examples/six-bonds/six_bonds.py"
spec = importlib.util.spec_from_file_location("six_bonds", SCRIPT)
six = importlib.util.module_from_spec(spec)
spec.loader.exec_module(six)


class SixBondTests(unittest.TestCase):
    def test_generators_follow_the_site_labels(self):
        # Build the permutations geometrically using two triangles at z = ±1.
        a = np.array([[0, 1, 1], [-np.sqrt(3)/2, -0.5, 1], [np.sqrt(3)/2, -0.5, 1]])
        sites = np.vstack((a, -a))
        rotation = np.array([[-0.5, -np.sqrt(3)/2, 0],
                             [np.sqrt(3)/2, -0.5, 0], [0, 0, 1]])
        for geometric, perm in [(rotation, six.C3), (-np.eye(3), six.INVERSION),
                                (np.diag([1, -1, -1]), six.C2)]:
            np.testing.assert_allclose(sites @ geometric.T, perm.T @ sites, atol=1e-14)

    def test_twelve_distinct_operations_form_a_group(self):
        matrices = six.operations()
        elements = {tuple(op.argmax(axis=0)) for op in matrices}
        self.assertEqual(len(elements), 12)
        self.assertEqual(len(six.OPERATIONS), 12)
        for left in matrices:
            np.testing.assert_array_equal(left.T @ left, np.eye(6))
            for right in matrices:
                self.assertIn(tuple((left @ right).argmax(axis=0)), elements)

    def test_basis_is_orthonormal_and_complete(self):
        u = six.basis()
        np.testing.assert_allclose(u.T @ u, np.eye(6), atol=1e-14)
        np.testing.assert_allclose(u @ u.T, np.eye(6), atol=1e-14)
        np.testing.assert_array_equal((six.coefficients()**2).sum(axis=0),
                                      [6, 12, 4, 6, 12, 4])

    def test_parity_and_triangle_sums(self):
        u = six.basis()
        for offset, sign in [(0, 1), (3, -1)]:
            block = u[:, offset:offset+3]
            np.testing.assert_allclose(six.INVERSION @ block, sign * block)
            np.testing.assert_allclose(block[:3, 0], 1 / np.sqrt(6))
            np.testing.assert_allclose(block[:3, 1:].sum(axis=0), 0, atol=1e-14)
            np.testing.assert_allclose(six.C2 @ block[:, 0], sign * block[:, 0])

    def test_character_rows_are_orthogonal_and_complete(self):
        rows = np.array(list(six.characters().values()))
        np.testing.assert_array_equal(rows @ rows.T, 12 * np.eye(6))
        self.assertEqual(sum(rows[:, 0]**2), 12)

    def test_fixed_site_count_and_multiplicities(self):
        fixed, counts = six.decompose()
        np.testing.assert_array_equal(fixed, [6, 0, 0, 0, 0, 0, 0, 0, 0, 2, 2, 2])
        self.assertEqual(counts, {"A1g": 1, "A2g": 0, "Eg": 1, "A1u": 0, "A2u": 1, "Eu": 1})
        reconstructed = sum(n * six.characters()[name] for name, n in counts.items())
        np.testing.assert_array_equal(reconstructed, fixed)

    def test_constructed_basis_reproduces_all_characters(self):
        u = six.basis()
        for name, columns in (("A1g", [0]), ("Eg", [1, 2]), ("A2u", [3]), ("Eu", [4, 5])):
            orbitals = u[:, columns]
            traces = [np.trace(orbitals.T @ op @ orbitals) for op in six.operations()]
            np.testing.assert_allclose(traces, six.characters()[name], atol=1e-14)


if __name__ == "__main__":
    unittest.main()
