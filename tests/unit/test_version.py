import unittest

import radio_helper


class VersionTest(unittest.TestCase):
    def test_version_is_text(self):
        self.assertRegex(radio_helper.__version__, r"^\d+\.\d+\.\d+$")


if __name__ == "__main__":
    unittest.main()
