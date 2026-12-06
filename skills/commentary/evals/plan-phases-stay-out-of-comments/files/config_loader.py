import configparser
from dataclasses import dataclass
from pathlib import Path

DEFAULT_TIMEOUT_SECONDS = 10


@dataclass
class Config:
    api_url: str
    api_key: str
    timeout_seconds: int = DEFAULT_TIMEOUT_SECONDS
    debug: bool = False


def load_config(path: str | Path) -> Config:
    """Read service settings from the [service] section of an INI file."""
    parser = configparser.ConfigParser()
    with open(path, encoding="utf-8") as f:
        parser.read_file(f)
    section = parser["service"]
    return Config(
        api_url=section["api_url"],
        api_key=section["api_key"],
        timeout_seconds=section.getint("timeout_seconds", DEFAULT_TIMEOUT_SECONDS),
        debug=section.getboolean("debug", False),
    )
