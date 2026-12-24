import unittest

from pid import PID


class TestPID(unittest.TestCase):
    def test_proporsional(self):
        self.assertAlmostEqual(PID(2.0, 0.0, 0.0).update(10, 0, 0.1), 20.0)

    def test_batas_keluaran(self):
        self.assertEqual(PID(100.0, 0.0, 0.0).update(10, 0, 0.1), 100.0)


if __name__ == "__main__":
    unittest.main()
