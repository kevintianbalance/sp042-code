"""FS-06.1: parse the configuration file."""


class ConfigError(ValueError):
    pass


def parse(text: str) -> dict:
    out = {}
    for number, line in enumerate(text.splitlines(), 1):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        key, sep, value = line.partition("=")
        if not sep or not key.strip():
            raise ConfigError(f"line {number}: expected key = value")
        out[key.strip()] = value.strip()
    return out
