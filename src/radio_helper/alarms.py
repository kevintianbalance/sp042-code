"""FS-02.1: filter alarms by severity."""

SEVERITIES = ("warning", "minor", "major", "critical")


def filter_by_severity(alarms: list, minimum: str) -> list:
    if minimum not in SEVERITIES:
        raise ValueError(f"unknown severity {minimum!r}")
    floor = SEVERITIES.index(minimum)
    return [a for a in alarms if SEVERITIES.index(a["severity"]) >= floor]
