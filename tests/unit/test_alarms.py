import unittest

from radio_helper.alarms import filter_by_severity


class AlarmsTest(unittest.TestCase):
    def test_filter(self):
        alarms = [{"severity": "minor"}, {"severity": "critical"}, {"severity": "warning"}]
        self.assertEqual(filter_by_severity(alarms, "major"), [{"severity": "critical"}])

    def test_unknown(self):
        with self.assertRaises(ValueError):
            filter_by_severity([], "loud")


if __name__ == "__main__":
    unittest.main()
