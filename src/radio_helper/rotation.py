"""FS-05.1: rotate the log by size."""


def should_rotate(size: int, limit: int) -> bool:
    if size < 0 or limit < 0:
        raise ValueError("size and limit must not be negative")
    if limit == 0:
        return False
    return size >= limit
