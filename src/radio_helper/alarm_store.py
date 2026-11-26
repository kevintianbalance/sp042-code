"""FS-01.2: keep active alarms across a cell restart."""


class AlarmStore:
    def __init__(self):
        self._saved = {}

    def save(self, cell_id: str, alarms: list) -> None:
        self._saved[cell_id] = list(alarms)

    def restore(self, cell_id: str, cleared=()) -> list:
        gone = set(cleared)
        return [a for a in self._saved.pop(cell_id, []) if a not in gone]
