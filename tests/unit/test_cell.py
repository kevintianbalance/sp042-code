import unittest

from radio_helper.cell import Cell


class CellTest(unittest.TestCase):
    def test_restart(self):
        c = Cell("c1")
        self.assertTrue(c.restart())
        self.assertEqual(c.state, "in service")

    def test_locked(self):
        c = Cell("c1", locked=True)
        self.assertFalse(c.restart())
        self.assertEqual(c.state, "locked")


if __name__ == "__main__":
    unittest.main()
