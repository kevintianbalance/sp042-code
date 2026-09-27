import unittest

from radio_helper.missed import alarm


class MissedBlocktest(unittest.TestCase):
    def test_FS_04_2_TP1_three_missed_raise_alarm(self):
        self.assertTrue(alarm(100.0, 115.0, 5.0))

    def test_FS_04_2_TP2_clock_step_back_no_alarm(self):
        self.assertFalse(alarm(100.0, 40.0, 5.0))


if __name__ == "__main__":
    unittest.main()
