"""
Tests for TermHUD config module.
"""

import json
import os
import tempfile
import pytest

from termhud.config import (
    load_config,
    save_config,
    validate_config,
    find_config_file,
    _deep_merge,
    DEFAULT_CONFIG,
)


class TestDeepMerge:
    """Tests for deep merge utility."""

    def test_simple_override(self):
        base = {"a": 1, "b": 2}
        override = {"b": 3, "c": 4}
        result = _deep_merge(base, override)
        assert result == {"a": 1, "b": 3, "c": 4}

    def test_nested_merge(self):
        base = {"a": {"x": 1, "y": 2}}
        override = {"a": {"y": 3, "z": 4}}
        result = _deep_merge(base, override)
        assert result == {"a": {"x": 1, "y": 3, "z": 4}}

    def test_empty_override(self):
        base = {"a": 1}
        result = _deep_merge(base, {})
        assert result == {"a": 1}

    def test_empty_base(self):
        result = _deep_merge({}, {"a": 1})
        assert result == {"a": 1}


class TestValidateConfig:
    """Tests for configuration validation."""

    def test_valid_config(self):
        config = dict(DEFAULT_CONFIG)
        warnings = validate_config(config)
        assert len(warnings) == 0

    def test_invalid_theme(self):
        config = dict(DEFAULT_CONFIG)
        config["theme"] = "nonexistent"
        warnings = validate_config(config)
        assert any("Unknown theme" in w for w in warnings)

    def test_invalid_refresh_rate_too_low(self):
        config = dict(DEFAULT_CONFIG)
        config["refresh_rate"] = 0.01
        warnings = validate_config(config)
        assert any("refresh_rate" in w for w in warnings)

    def test_invalid_refresh_rate_too_high(self):
        config = dict(DEFAULT_CONFIG)
        config["refresh_rate"] = 100
        warnings = validate_config(config)
        assert any("refresh_rate" in w for w in warnings)

    def test_invalid_refresh_rate_string(self):
        config = dict(DEFAULT_CONFIG)
        config["refresh_rate"] = "fast"
        warnings = validate_config(config)
        assert any("refresh_rate" in w for w in warnings)

    def test_missing_layout_section(self):
        config = {"theme": "default", "layout": {"left": []}}
        warnings = validate_config(config)
        # Should auto-fix missing sections
        assert "center" in config["layout"]
        assert "right" in config["layout"]

    def test_invalid_layout_section_type(self):
        config = dict(DEFAULT_CONFIG)
        config["layout"]["left"] = "not a list"
        warnings = validate_config(config)
        assert any("left" in w for w in warnings)


class TestSaveLoadConfig:
    """Tests for config file save/load."""

    def test_save_and_load(self):
        with tempfile.NamedTemporaryFile(mode="w", suffix=".json", delete=False) as f:
            path = f.name

        try:
            config = {"theme": "dracula", "refresh_rate": 1.0}
            assert save_config(config, path)
            loaded = load_config(path)
            # Note: load_config merges with defaults
            assert loaded["theme"] == "dracula"
            assert loaded["refresh_rate"] == 1.0
        finally:
            os.unlink(path)

    def test_save_invalid_path(self):
        assert not save_config({}, "/nonexistent/path/config.json")

    def test_load_nonexistent_file(self):
        config = load_config("/nonexistent/path/config.json")
        # Should return defaults
        assert config["theme"] == "default"

    def test_load_invalid_json(self):
        with tempfile.NamedTemporaryFile(mode="w", suffix=".json", delete=False) as f:
            f.write("not valid json{{{")
            path = f.name

        try:
            config = load_config(path)
            # Should return defaults on error
            assert config["theme"] == "default"
        finally:
            os.unlink(path)
