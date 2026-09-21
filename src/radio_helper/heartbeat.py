"""FS-04.1: send a heartbeat at a fixed interval."""

DEFAULT_INTERVAL = 5.0


class Heartbeat:
    def __init__(self, interval: float = DEFAULT_INTERVAL):
        if interval <= 0:
            raise ValueError("interval must be positive")
        self.interval = interval
        self.last = None

    def due(self, now: float) -> bool:
        return self.last is None or now - self.last >= self.interval

    def beat(self, now: float) -> None:
        self.last = now
