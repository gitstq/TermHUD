"""
Configuration management for TermHUD.

Handles loading, validating, and managing user configuration files.
"""

import json
import os
from typing import Any, Dict, List, Optional

# Default configuration
DEFAULT_CONFIG = {
    "theme": "default",
    "refresh_rate": 0.5,
    "compact": False,
    "show_timestamp": False,
    "layout": {
        "left": [],
        "center": [],
        "right": [],
    },
    "presets": {},
}

# Configuration file paths to search (in order)
CONFIG_SEARCH_PATHS = [
    ".termhud.json",
    ".termhudrc",
    "termhud.config.json",
]


def find_config_file() -> Optional[str]:
    """Search for a configuration file in common locations."""
    cwd = os.getcwd()
    for filename in CONFIG_SEARCH_PATHS:
        path = os.path.join(cwd, filename)
        if os.path.isfile(path):
            return path

    # Also check home directory
    home = os.path.expanduser("~")
    for filename in [".termhud.json", ".termhudrc"]:
        path = os.path.join(home, filename)
        if os.path.isfile(path):
            return path

    return None


def load_config(config_path: Optional[str] = None) -> Dict[str, Any]:
    """Load configuration from file, merging with defaults."""
    config = dict(DEFAULT_CONFIG)

    if config_path is None:
        config_path = find_config_file()

    if config_path and os.path.isfile(config_path):
        try:
            with open(config_path, "r", encoding="utf-8") as f:
                user_config = json.load(f)
            config = _deep_merge(config, user_config)
        except (json.JSONDecodeError, IOError) as e:
            print(f"⚠️  Warning: Failed to load config from {config_path}: {e}")

    return config


def _deep_merge(base: Dict, override: Dict) -> Dict:
    """Deep merge two dictionaries, with override taking precedence."""
    result = dict(base)
    for key, value in override.items():
        if key in result and isinstance(result[key], dict) and isinstance(value, dict):
            result[key] = _deep_merge(result[key], value)
        else:
            result[key] = value
    return result


def validate_config(config: Dict[str, Any]) -> List[str]:
    """Validate configuration and return a list of warning messages."""
    warnings = []

    # Validate theme
    valid_themes = ["default", "gruvbox", "dracula", "nord", "solarized", "tokyo"]
    if config.get("theme") not in valid_themes:
        warnings.append(f"Unknown theme '{config.get('theme')}'. Using 'default'.")

    # Validate refresh_rate
    rate = config.get("refresh_rate", 0.5)
    if not isinstance(rate, (int, float)) or rate < 0.1 or rate > 10:
        warnings.append(f"Invalid refresh_rate {rate}. Must be between 0.1 and 10. Using 0.5.")
        config["refresh_rate"] = 0.5

    # Validate layout sections
    layout = config.get("layout", {})
    for section in ["left", "center", "right"]:
        if section not in layout:
            layout[section] = []
        elif not isinstance(layout[section], list):
            warnings.append(f"layout.{section} must be a list. Resetting to empty.")
            layout[section] = []

    return warnings


def save_config(config: Dict[str, Any], path: str) -> bool:
    """Save configuration to a JSON file."""
    try:
        with open(path, "w", encoding="utf-8") as f:
            json.dump(config, f, indent=2, ensure_ascii=False)
        return True
    except IOError:
        return False
