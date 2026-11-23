"""FS-01.1: restart a cell."""


class Cell:
    def __init__(self, cell_id: str, locked: bool = False):
        self.cell_id = cell_id
        self.state = "locked" if locked else "in service"

    def restart(self) -> bool:
        if self.state == "locked":
            return False
        self.state = "stopped"
        self.state = "in service"
        return True
