import unittest

from radio_helper.config import ConfigError, parse


class ConfigBlocktest(unittest.TestCase):
    def test_FS_06_1_TP1_valid_file_read(self):
        self.assertEqual(parse("interval = 5\nlog = /var/log/helper.log\n"),
                         {"interval": "5", "log": "/var/log/helper.log"})

    def test_FS_06_1_TP2_broken_line_number(self):
        with self.assertRaisesRegex(ConfigError, "line 3"):
            parse("a = 1\n# ok\nno equals sign\n")


if __name__ == "__main__":
    unittest.main()
