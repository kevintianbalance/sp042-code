import unittest

from radio_helper.heartbeat import DEFAULT_INTERVAL, Heartbeat


class HeartbeatTest(unittest.TestCase):
    def test_first_beat_is_due(self):
        self.assertTrue(Heartbeat().due(0.0))

    def test_due_after_interval(self):
        hb = Heartbeat(2.0)
        hb.beat(10.0)
        self.assertFalse(hb.due(11.0))
        self.assertTrue(hb.due(12.0))

    def test_default_interval(self):
        self.assertEqual(DEFAULT_INTERVAL, 5.0)

    def test_bad_interval(self):
        with self.assertRaises(ValueError):
            Heartbeat(0)


if __name__ == "__main__":
    unittest.main()
