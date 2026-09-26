import unittest

from radio_helper.missed import alarm, missed


class MissedTest(unittest.TestCase):
    def test_counts_whole_intervals(self):
        self.assertEqual(missed(0.0, 14.9, 5.0), 2)
        self.assertEqual(missed(0.0, 15.0, 5.0), 3)

    def test_alarm_at_limit(self):
        self.assertFalse(alarm(0.0, 14.0, 5.0))
        self.assertTrue(alarm(0.0, 15.0, 5.0))

    def test_clock_backwards(self):
        self.assertEqual(missed(10.0, 5.0, 5.0), 0)


if __name__ == "__main__":
    unittest.main()
