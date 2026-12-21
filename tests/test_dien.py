import unittest
from src.dien import ohm_law, motor_current, voltage_drop, select_mccb, capacitor_kvar

class TestDien(unittest.TestCase):
    def test_ohm(self):
        self.assertEqual(ohm_law(voltage=220, resistance=44)["current_a"], 5.0)
        self.assertEqual(ohm_law(current=2, resistance=10)["voltage_v"], 20.0)
    def test_ohm_invalid(self):
        with self.assertRaises(ValueError): ohm_law(voltage=220)
        with self.assertRaises(ValueError): ohm_law(voltage=-1, resistance=10)
    def test_motor(self):
        # 15kW, 380V, 3 pha, pf .85, eff .9 -> ~29.8A
        self.assertAlmostEqual(motor_current(15), 29.8, delta=0.3)
    def test_drop(self):
        r = voltage_drop(32, 50, 10)
        self.assertTrue(r["dat_chuan_5pct"]); self.assertLess(r["drop_percent"], 5)
        self.assertFalse(voltage_drop(100, 200, 2.5)["dat_chuan_5pct"])
    def test_mccb(self):
        self.assertEqual(select_mccb(40)["mccb_a"], 50)
        with self.assertRaises(ValueError): select_mccb(1000)
    def test_capacitor(self):
        self.assertGreater(capacitor_kvar(100, 0.8, 0.95), 40)
        self.assertEqual(capacitor_kvar(100, 0.96, 0.95), 0.0)

if __name__ == "__main__": unittest.main()
