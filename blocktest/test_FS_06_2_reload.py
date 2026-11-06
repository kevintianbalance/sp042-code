import unittest

from radio_helper.reload import reload


class ReloadBlocktest(unittest.TestCase):
    def test_FS_06_2_TP1_valid_reload_replaces(self):
        cfg, err = reload({"interval": "5"}, "interval = 10\n")
        self.assertEqual((cfg, err), ({"interval": "10"}, None))

    def test_FS_06_2_TP2_broken_reload_keeps_running(self):
        running = {"interval": "5"}
        cfg, err = reload(running, "interval = 10\nbroken\n")
        self.assertIs(cfg, running)
        self.assertIn("line 2", err)


if __name__ == "__main__":
    unittest.main()
