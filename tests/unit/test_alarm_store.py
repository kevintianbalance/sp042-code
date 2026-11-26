import unittest

from radio_helper.alarm_store import AlarmStore


class AlarmStoreTest(unittest.TestCase):
    def test_round_trip(self):
        s = AlarmStore()
        s.save("c1", ["a", "b"])
        self.assertEqual(s.restore("c1"), ["a", "b"])

    def test_nothing_saved(self):
        self.assertEqual(AlarmStore().restore("c1"), [])


if __name__ == "__main__":
    unittest.main()
