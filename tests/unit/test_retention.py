import unittest

from radio_helper.retention import rotated_names, to_delete


class RetentionTest(unittest.TestCase):
    def test_names(self):
        self.assertEqual(rotated_names("app.log", 2), ["app.log.1", "app.log.2"])

    def test_delete_older(self):
        names = ["app.log.3", "app.log.1", "app.log.2"]
        self.assertEqual(to_delete(names, 2), ["app.log.3"])

    def test_keep_zero_refused(self):
        with self.assertRaises(ValueError):
            rotated_names("app.log", 0)


if __name__ == "__main__":
    unittest.main()
