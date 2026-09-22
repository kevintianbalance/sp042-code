import unittest

from radio_helper.heartbeat import Heartbeat


class HeartbeatBlocktest(unittest.TestCase):
    def test_FS_04_1_TP1_one_beat_per_interval(self):
        hb = Heartbeat()
        sent = []
        for second in range(0, 21):
            if hb.due(float(second)):
                hb.beat(float(second))
                sent.append(second)
        self.assertEqual(sent, [0, 5, 10, 15, 20])

    def test_FS_04_1_TP2_zero_interval_refused(self):
        with self.assertRaises(ValueError):
            Heartbeat(0.0)


if __name__ == "__main__":
    unittest.main()
