import unittest

from radio_helper.rotation import should_rotate


class RotationTest(unittest.TestCase):
    def test_rotates_at_the_limit(self):
        self.assertTrue(should_rotate(1000, 1000))

    def test_not_below_the_limit(self):
        self.assertFalse(should_rotate(999, 1000))

    def test_zero_limit_is_off(self):
        self.assertFalse(should_rotate(10**9, 0))

    def test_negative_refused(self):
        with self.assertRaises(ValueError):
            should_rotate(-1, 10)


if __name__ == "__main__":
    unittest.main()
