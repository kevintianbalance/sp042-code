"""FS-06.2: reload the configuration without a restart."""
from radio_helper.config import ConfigError, parse


def reload(current: dict, text: str):
    try:
        return parse(text), None
    except ConfigError as e:
        return current, str(e)
