"""
Tests for TermHUD CLI module.
"""

import pytest
from termhud.cli import create_parser


class TestCLI:
    """Tests for CLI argument parsing."""

    def test_no_args(self):
        parser = create_parser()
        args = parser.parse_args([])
        assert args.theme is None
        assert args.compact is None
        assert args.demo is False
        assert args.single is False

    def test_theme_arg(self):
        parser = create_parser()
        args = parser.parse_args(["--theme", "dracula"])
        assert args.theme == "dracula"

    def test_compact_arg(self):
        parser = create_parser()
        args = parser.parse_args(["--compact"])
        assert args.compact is True

    def test_single_arg(self):
        parser = create_parser()
        args = parser.parse_args(["--single"])
        assert args.single is True

    def test_demo_arg(self):
        parser = create_parser()
        args = parser.parse_args(["--demo"])
        assert args.demo is True

    def test_list_themes_arg(self):
        parser = create_parser()
        args = parser.parse_args(["--list-themes"])
        assert args.list_themes is True

    def test_list_presets_arg(self):
        parser = create_parser()
        args = parser.parse_args(["--list-presets"])
        assert args.list_presets is True

    def test_init_config_arg(self):
        parser = create_parser()
        args = parser.parse_args(["--init-config"])
        assert args.init_config is True

    def test_preset_arg(self):
        parser = create_parser()
        args = parser.parse_args(["--preset", "ai-assistant"])
        assert args.preset == "ai-assistant"

    def test_refresh_rate_arg(self):
        parser = create_parser()
        args = parser.parse_args(["--refresh-rate", "1.0"])
        assert args.refresh_rate == 1.0

    def test_timestamp_arg(self):
        parser = create_parser()
        args = parser.parse_args(["--timestamp"])
        assert args.timestamp is True

    def test_config_path_arg(self):
        parser = create_parser()
        args = parser.parse_args(["--config", "/path/to/config.json"])
        assert args.config == "/path/to/config.json"

    def test_verbose_arg(self):
        parser = create_parser()
        args = parser.parse_args(["--verbose"])
        assert args.verbose is True

    def test_combined_args(self):
        parser = create_parser()
        args = parser.parse_args([
            "--theme", "nord",
            "--compact",
            "--timestamp",
            "--refresh-rate", "0.3",
            "--verbose",
        ])
        assert args.theme == "nord"
        assert args.compact is True
        assert args.timestamp is True
        assert args.refresh_rate == 0.3
        assert args.verbose is True
