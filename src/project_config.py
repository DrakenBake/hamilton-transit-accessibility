"""Load shared configuration using portable project paths."""

import json
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]
CONFIG_PATH = PROJECT_ROOT / "config" / "project_config.json"


def load_config():
    """Return the shared project configuration."""
    with CONFIG_PATH.open(encoding="utf-8") as file:
        return json.load(file)


def get_project_root():
    """Return the project root independently of the working directory."""
    return PROJECT_ROOT


def get_path(name):
    """Resolve a configured path within the project directory."""
    config = load_config()
    relative = Path(config["paths"][name])

    if relative.is_absolute():
        raise ValueError("Configured paths must be relative.")

    resolved = (PROJECT_ROOT / relative).resolve()

    if not resolved.is_relative_to(PROJECT_ROOT):
        raise ValueError("Configured path escapes the project root.")

    return resolved
