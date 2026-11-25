import unittest

from radio_helper.cell import Cell


class CellBlocktest(unittest.TestCase):
    def test_FS_01_1_TP1_restart_brings_cell_back(self):
        c = Cell("cell-7")
        self.assertTrue(c.restart())
        self.assertEqual(c.state, "in service")

    def test_FS_01_1_TP2_locked_cell_not_restarted(self):
        c = Cell("cell-7", locked=True)
        self.assertFalse(c.restart())
        self.assertEqual(c.state, "locked")


if __name__ == "__main__":
    unittest.main()
