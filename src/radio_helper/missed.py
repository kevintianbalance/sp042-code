"""FS-04.2: alarm on missed heartbeats."""


def missed(last: float, now: float, interval: float) -> int:
    if now <= last:
        return 0
    return int((now - last) // interval)


def alarm(last: float, now: float, interval: float, limit: int = 3) -> bool:
    return missed(last, now, interval) >= limit
