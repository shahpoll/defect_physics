"""Independent checks of the exact rotation and energy examples."""
import contextlib
import importlib.util
import io
from pathlib import Path
import unittest
from unittest.mock import patch

import numpy as np


spec = importlib.util.spec_from_file_location("rotation", Path(__file__).with_name("rotation.py"))
model = importlib.util.module_from_spec(spec)
spec.loader.exec_module(model)


class RotationTests(unittest.TestCase):
    def test_even_basis_and_rotation(self):
        q = np.column_stack((model.X, model.Y, model.S))
        np.testing.assert_allclose(q.T @ q, np.eye(3), atol=1e-14)
        np.testing.assert_allclose(model.P @ q, q)
        s = np.sqrt(3) / 2
        expected = [[-0.5, -s, 0], [s, -0.5, 0], [0, 0, 1]]
        np.testing.assert_allclose(model.R @ q, q @ expected, atol=1e-14)
        np.testing.assert_allclose(model.invariant_phases(q), [-120, 0, 120], atol=1e-12)

    def test_wrong_pair_passes_inversion(self):
        q = model.candidate(90)
        np.testing.assert_allclose(model.P @ q, q)
        self.assertAlmostEqual(model.weakest_retention(q), 0.25)
        with self.assertRaisesRegex(ValueError, "not invariant"):
            model.invariant_phases(q)

    def test_minimum_retention_matches_plane_formula(self):
        angles = np.linspace(0, 90, 181)
        actual = [model.weakest_retention(model.candidate(a)) for a in angles]
        np.testing.assert_allclose(actual, model.plane_formula(angles), rtol=0, atol=1e-13)
        np.testing.assert_allclose(model.plane_formula([0, 30, 45, 90]),
                                   [1, 0.390625, 0.0625, 0.25])

    def test_half_retained_per_column_but_complete_loss_for_difference(self):
        q = model.candidate(model.ZERO_ANGLE)
        m = model.projected_rotation(q)
        np.testing.assert_allclose(np.linalg.norm(m, axis=0)**2, [0.5, 0.5])
        np.testing.assert_allclose(m @ (np.array([1, -1]) / np.sqrt(2)), 0, atol=1e-14)
        self.assertLess(model.weakest_retention(q), 1e-28)
        with self.assertRaisesRegex(ValueError, "not invariant"):
            model.invariant_phases(q)

    def test_unity_also_for_two_invariant_singlets(self):
        for q, op, expected in ((model.candidate(0), model.R, [-120, 120]),
                                (np.eye(2), np.eye(2), [0, 0])):
            self.assertAlmostEqual(model.weakest_retention(q, op), 1)
            np.testing.assert_allclose(model.invariant_phases(q, op), expected, atol=1e-12)

    def test_complex_basis_change_and_invalid_basis(self):
        q = model.candidate(30)
        u = np.array([[1, 1j], [1j, 1]]) / np.sqrt(2)
        self.assertAlmostEqual(model.weakest_retention(q @ u), model.weakest_retention(q))
        with self.assertRaisesRegex(ValueError, "orthonormal"):
            model.weakest_retention(2 * q)


class DoubletTests(unittest.TestCase):
    def test_unbiased_spectrum_in_both_parity_sectors(self):
        for t, v in [(-1, 0.25), (0.7, -0.3), (0.33, 0.11)]:
            h = model.hamiltonian(t=t, v=v)
            expected = [2*t+v, -t+v, -t+v, 2*t-v, -t-v, -t-v]
            np.testing.assert_allclose(np.linalg.eigvalsh(h), sorted(expected))
            np.testing.assert_allclose(h @ model.R, model.R @ h)

    def test_split_eigenvalues_and_unchanged_projector(self):
        q = model.candidate(0)
        for delta in (0, 0.05, 0.2, 0.4):
            h = model.hamiltonian(delta)
            energies, retained, norm = model.split_pair(delta)
            np.testing.assert_allclose(energies, [1.25 - delta / 2, 1.25 + delta / 2])
            self.assertAlmostEqual(retained, 1)
            self.assertAlmostEqual(norm, np.sqrt(1.5) * delta)
            np.testing.assert_allclose(h @ model.P, model.P @ h, atol=1e-14)
            np.testing.assert_allclose(h @ model.X, energies[1] * model.X, atol=1e-14)
            np.testing.assert_allclose(h @ model.Y, energies[0] * model.Y, atol=1e-14)
            _, vectors = np.linalg.eigh(h)
            recovered = vectors[:, -2:]
            np.testing.assert_allclose(recovered @ recovered.T, q @ q.T, atol=1e-14)

    def test_outside_scan(self):
        with self.assertRaises(ValueError):
            model.split_pair(1.2)

    def test_cli_plot_is_optional(self):
        output = io.StringIO()
        with contextlib.redirect_stdout(output), patch.object(model, "plot") as plot:
            model.main([])
            plot.assert_not_called()
            self.assertIn("39.06%", output.getvalue())
            self.assertIn("-120, 120", output.getvalue())
            self.assertIn("1.15     1.35", output.getvalue())
            model.main(["--plot", "build/figures/rotation.png"])
            plot.assert_called_once_with(Path("build/figures/rotation.png"))


if __name__ == "__main__":
    unittest.main()
