"""Check the identities, distances and orientation behind the two views."""
from unittest import TestCase
import numpy as np
from draw import crystal, frame, geometry, SITES


class GeometryTests(TestCase):
    def test_distances(self):
        xyz, shell, ids, links = crystal()
        self.assertEqual(len(ids), 18)
        self.assertEqual(len(links), 18)
        np.testing.assert_allclose(np.linalg.norm(xyz[shell], axis=1), 7.134*np.sqrt(19)/16)
        np.testing.assert_allclose([np.linalg.norm(xyz[i]-xyz[j]) for i, j in links],
                                   7.134*np.sqrt(3)/8)

    def test_right_handed_frame(self):
        xyz, _ = geometry()
        axes = frame(xyz)
        np.testing.assert_allclose(axes @ axes.T, np.eye(3), atol=1e-12)
        self.assertAlmostEqual(np.linalg.det(axes), 1)

    def test_opposite_sites(self):
        xyz, shell, *_ = crystal()
        np.testing.assert_allclose(xyz[shell[:3]], -xyz[shell[3:]], atol=1e-12)
        self.assertTrue((xyz[shell[:3], 2] > 0).all())

    def test_rotating_each_triangle(self):
        xyz, perm = geometry()
        self.assertEqual(perm, {1: 3, 3: 5, 5: 1, 26: 44, 44: 54, 54: 26})
        for site in SITES:
            np.testing.assert_allclose(np.roll(xyz[site-1], 1), xyz[perm[site]-1], atol=1e-12)
