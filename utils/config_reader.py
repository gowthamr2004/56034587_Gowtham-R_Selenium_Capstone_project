"""Centralized configuration reader."""
from configparser import ConfigParser
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
CONFIG_PATH = PROJECT_ROOT / "config" / "config.ini"

_config = ConfigParser()
if not CONFIG_PATH.exists():
    raise FileNotFoundError(f"Configuration file not found: {CONFIG_PATH}")
_config.read(CONFIG_PATH, encoding="utf-8")


def get_config(section: str, key: str) -> str:
    """Return a required configuration value."""
    if not _config.has_option(section, key):
        raise KeyError(f"Missing configuration setting [{section}] {key}")
    value = _config.get(section, key).strip()
    if not value:
        raise ValueError(f"Configuration setting [{section}] {key} is empty")
    return value


def get_int_config(section: str, key: str) -> int:
    return _config.getint(section, key)
