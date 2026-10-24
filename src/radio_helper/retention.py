"""FS-05.2: keep the newest N rotated files."""


def rotated_names(log: str, keep: int) -> list:
    if keep < 1:
        raise ValueError("keep must be at least 1")
    return [f"{log}.{n}" for n in range(1, keep + 1)]


def to_delete(names: list, keep: int) -> list:
    if keep < 1:
        raise ValueError("keep must be at least 1")
    numbered = sorted(names, key=lambda name: int(name.rsplit(".", 1)[1]))
    return numbered[keep:]
