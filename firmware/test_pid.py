import unittest

from pid import PID


class TestPID(unittest.TestCase):
    def test_proporsional(self):
        self.assertAlmostEqual(PID(2.0, 0.0, 0.0).update(10, 0, 0.1), 20.0)

    def test_batas_keluaran(self):
        self.assertEqual(PID(100.0, 0.0, 0.0).update(10, 0, 0.1), 100.0)

    def test_anti_windup(self):
        pid = PID(1.0, 1.0, 0.0, out_min=-10, out_max=10)
        for _ in range(100):
            pid.update(100, 0, 0.1)
        self.assertEqual(pid.integral, 0.0)


if __name__ == "__main__":
    unittest.main()
