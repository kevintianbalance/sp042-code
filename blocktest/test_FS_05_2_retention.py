import unittest

from radio_helper.retention import rotated_names, to_delete


class RetentionBlocktest(unittest.TestCase):
    def test_FS_05_2_TP1_only_newest_n_kept(self):
        names = [f"x.log.{n}" for n in range(1, 8)]
        self.assertEqual(to_delete(names, 5), ["x.log.6", "x.log.7"])

    def test_FS_05_2_TP2_keep_zero_refused(self):
        with self.assertRaises(ValueError):
            to_delete(rotated_names("x.log", 1), 0)


if __name__ == "__main__":
    unittest.main()
