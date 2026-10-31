import unittest

from radio_helper.config import ConfigError, parse


class ConfigTest(unittest.TestCase):
    def test_parse(self):
        self.assertEqual(parse("# c\n\na = 1\n b=two \n"), {"a": "1", "b": "two"})

    def test_broken_line(self):
        with self.assertRaisesRegex(ConfigError, "line 2"):
            parse("a = 1\nbroken\n")


if __name__ == "__main__":
    unittest.main()
