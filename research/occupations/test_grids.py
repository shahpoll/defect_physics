"""Small synthetic fields exercise the QE conventions with NumPy alone."""

import importlib.util
from pathlib import Path
import unittest
import xml.etree.ElementTree as ET

import numpy as np

spec = importlib.util.spec_from_file_location("density_grids", Path(__file__).with_name("grids.py"))
grids = importlib.util.module_from_spec(spec)
spec.loader.exec_module(grids)


def datasets(full=False):
    mill = [[0, 0, 0], [1, 0, 0]]
    spin = [[1., 0.], [0.5, -1.]]
    if full:
        mill.append([-1, 0, 0])
        spin.append([0.5, 1.])
    charge = np.zeros_like(spin)
    charge[0, 0] = 253.
    return dict(MillerIndices=np.array(mill), rhodiff_g=np.array(spin), rhotot_g=charge.ravel())


class GridTest(unittest.TestCase):
    def test_half_and_full_recovery(self):
        shape = (5, 5, 5)
        x = 2 * np.pi * np.indices(shape)[0] / shape[0]
        for full in (False, True):
            with self.subTest(full=full):
                fields, checks = grids.unpack(datasets(full), shape)
                self.assertEqual(checks["packing"], "full" if full else "half")
                np.testing.assert_allclose(fields["spin"], 1 + np.cos(x) + 2*np.sin(x))
                np.testing.assert_allclose(fields["charge"], 253.)

    def test_invalid_packing(self):
        for mill in ([[0, 0, 0], [0, 0, 0]], [[1, 0, 0], [0, 1, 0]],
                     [[0, 0, 0], [3, 0, 0]], [[0, 0, 0], [1, 0, 0], [-1, 0, 0], [0, 1, 0]]):
            with self.subTest(mill=mill), self.assertRaises(ValueError):
                grids.unpack(dict(MillerIndices=np.array(mill)), (5, 5, 5))

    def test_stored_partners_are_checked(self):
        for i in (0, 2):
            data = datasets(full=True)
            data["rhodiff_g"][i, 1] += 0.3
            with self.assertRaisesRegex(ValueError, "conjugate"):
                grids.unpack(data, (5, 5, 5))

    def test_phase_and_reference_norm(self):
        a = np.zeros((5, 5, 5))
        a[1, 2, 3] = 1
        b = np.zeros_like(a)
        b[3, 1, 2] = 1
        np.testing.assert_array_equal(grids.rotate(a), b)
        np.testing.assert_array_equal(grids.rotate(grids.rotate(b)), a)
        values = grids.compare(a, b)
        self.assertEqual(values["AB_predicted_C3"], 0)
        self.assertAlmostEqual(values["AB_reverse_C3"], np.sqrt(2))
        self.assertAlmostEqual(values["AB_same_axes"], np.sqrt(2))
        self.assertEqual(grids.compare(a, b*3)["AB_predicted_C3"], 2)

    def test_grid_compatibility(self):
        a = np.ones((5, 5, 5))
        for b in (np.ones((4, 4, 4)), np.ones((5, 1, 5)), a*np.nan):
            with self.assertRaises(ValueError):
                grids.compare(a, b)
        with self.assertRaises(ValueError):
            grids.compare(a*0, a)

    def test_gamma_schema(self):
        atoms = '<atom name="C">0 0 0</atom>' * 62 + '<atom name="Si">1 1 1</atom>'
        root = ET.fromstring(f"""<espresso><output><atomic_structure>
            <atomic_positions>{atoms}</atomic_positions><cell>
            <a1>16 0 0</a1><a2>0 16 0</a2><a3>0 0 16</a3></cell>
            </atomic_structure><basis_set><fft_grid nr1="5" nr2="5" nr3="5"/></basis_set>
            <band_structure><ks_energies><k_point>0 0 0</k_point></ks_energies>
            </band_structure></output></espresso>""")
        _, cell, pos, shape = grids.schema(root)
        self.assertEqual(shape, (5, 5, 5))
        np.testing.assert_array_equal(pos[-1]/cell[0, 0], np.full(3, 1/16))
        root.find(".//k_point").text = "0.5 0 0"
        with self.assertRaisesRegex(ValueError, "Γ"):
            grids.schema(root)

    def test_xml_integrals(self):
        doc = ET.fromstring("""<output><magnetization><absolute>2</absolute>
            <total>1</total></magnetization><band_structure>
            <nelec>253</nelec></band_structure></output>""")
        fields = {"spin": np.array([-0.5, 1.5]), "charge": np.array([126., 127.])}
        self.assertEqual(grids.integrals(fields, 2., doc)["absolute_spin_muB"], 2.)
        fields["spin"][:] = .5
        with self.assertRaisesRegex(ValueError, "Absolute"):
            grids.integrals(fields, 2., doc)


if __name__ == "__main__":
    unittest.main()
