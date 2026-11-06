import unittest

from radio_helper.reload import reload


class ReloadTest(unittest.TestCase):
    def test_valid(self):
        self.assertEqual(reload({"a": "1"}, "a = 2\n"), ({"a": "2"}, None))

    def test_broken_keeps_current(self):
        cfg, err = reload({"a": "1"}, "oops\n")
        self.assertEqual(cfg, {"a": "1"})
        self.assertIn("line 1", err)


if __name__ == "__main__":
    unittest.main()
