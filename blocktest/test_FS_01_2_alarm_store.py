import unittest

from radio_helper.alarm_store import AlarmStore


class AlarmStoreBlocktest(unittest.TestCase):
    def test_FS_01_2_TP1_saved_alarms_back_in_order(self):
        s = AlarmStore()
        s.save("cell-7", ["link down", "high temperature", "fan"])
        self.assertEqual(s.restore("cell-7"), ["link down", "high temperature", "fan"])

    def test_FS_01_2_TP2_cleared_alarm_not_restored(self):
        s = AlarmStore()
        s.save("cell-7", ["link down", "fan"])
        self.assertEqual(s.restore("cell-7", cleared=["fan"]), ["link down"])


if __name__ == "__main__":
    unittest.main()
