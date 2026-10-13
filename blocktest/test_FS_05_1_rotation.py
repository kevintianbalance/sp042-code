import unittest

from radio_helper.rotation import should_rotate


class RotationBlocktest(unittest.TestCase):
    def test_FS_05_1_TP1_rotates_exactly_at_limit(self):
        self.assertEqual([should_rotate(s, 4) for s in (3, 4, 5)], [False, True, True])

    def test_FS_05_1_TP2_zero_limit_never_rotates(self):
        self.assertFalse(any(should_rotate(s, 0) for s in (0, 1, 10**6)))


if __name__ == "__main__":
    unittest.main()
