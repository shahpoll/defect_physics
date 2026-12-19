"""Numerical and plotting checks for the three illustrated exercises."""
from unittest import TestCase
from unittest.mock import patch

import numpy as np

import teaching as t


class TeachingFigures(TestCase):
    def setUp(self):
        t.st.apply()

    def tearDown(self):
        t.plt.close("all")

    def test_source_digest_is_required(self):
        name = (t.RUN / "charge_states/metrics.json").as_posix()
        with patch.dict(t.HASHES, {name: "0"*64}):
            with self.assertRaisesRegex(ValueError, "hash mismatch"):
                t.charge_data()

    def test_two_changes_on_the_lower_envelope(self):
        f, energies, first, second = t.charge_data()
        self.assertEqual(len(f), 1003)
        np.testing.assert_allclose([first, second], [1.43, 2.14])
        self.assertTrue(np.all(np.diff(f) > 0))
        for left, right, index in ((0, first, 0), (first, second, 1), (second, f[-1], 2)):
            interior = (f > left) & (f < right)
            self.assertTrue(np.all(np.argmin(energies[:, interior], axis=0) == index))
        for x, pair in [(first, [0, 1]), (second, [1, 2])]:
            point = energies[:, f == x].ravel()
            self.assertEqual(np.where(np.isclose(point, point.min()))[0].tolist(), pair)
        at_crossing = [np.interp(1.785, f, curve) for curve in energies]
        np.testing.assert_allclose(at_crossing, [0, -.355, 0], atol=1e-12)

    def test_bright_weight_limit(self):
        x, energies, numerical, formula, weak_x, weak_y = t.mixing_data()
        self.assertEqual(len(x), 401)
        np.testing.assert_allclose(energies[0] + energies[1], 1)
        np.testing.assert_allclose(numerical, numerical[::-1], atol=1e-14)
        self.assertEqual(numerical[x == 0].item(), 0)
        self.assertAlmostEqual(formula[-1], .5 * (1 - 1 / np.sqrt(2)), places=13)
        np.testing.assert_allclose(weak_y / weak_x**2, 1, atol=.000301, rtol=0)
        self.assertTrue(np.all(np.diff(abs(1 - weak_y / weak_x**2)) < 0))

    def test_isotopes_and_signed_residuals(self):
        values, errors = t.hyperfine_data()
        self.assertEqual(t.ISOTOPES, ("13C", "29Si"))
        np.testing.assert_allclose(values[:, 2::3], (values[:, ::3] + 2*values[:, 1::3]) / 3)
        np.testing.assert_allclose(errors[:, [0, 1, 3, 4]],
                                   [[-15.2, -18.2, 1.7, 3.1], [1.8, -2.2, 15.7, 18.1]])
        mae = (abs(errors[:, ::3]) + 2*abs(errors[:, 1::3])) / 3
        np.testing.assert_allclose(mae, [[17.2, 7.9/3], [6.2/3, 17.3]])

    def test_plotted_insets_and_marker_locations(self):
        main = t.charge().axes[0]
        inset, = main.child_axes
        np.testing.assert_allclose(inset.get_xticks(), [1.43, 1.785, 2.14])
        zoom, = t.mixing().axes[1].child_axes
        self.assertEqual((zoom.get_xscale(), zoom.get_yscale()), ("log", "log"))
        main, residual = t.hyperfine().axes
        values, errors = t.hyperfine_data()
        for i, expected in enumerate(values):
            np.testing.assert_allclose(main.lines[i].get_xdata(), expected)
        for i, expected in enumerate(errors):
            np.testing.assert_allclose(residual.lines[i].get_xdata(), expected)
