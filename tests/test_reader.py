"""
Tests for TermHUD reader module.
"""

import json
import io
import pytest

from termhud.reader import (
    read_json_stream,
    read_single_json,
    validate_hud_json,
)


class TestReadJsonStream:
    """Tests for JSON stream reader."""

    def test_read_single_object(self):
        source = io.StringIO('{"left": [{"label": "CPU", "value": "50%"}]}')
        results = list(read_json_stream(source))
        assert len(results) == 1
        assert results[0]["left"][0]["label"] == "CPU"

    def test_read_multiple_objects(self):
        data = [
            '{"left": [{"label": "A", "value": "1"}]}',
            '{"left": [{"label": "B", "value": "2"}]}',
            '{"left": [{"label": "C", "value": "3"}]}',
        ]
        source = io.StringIO("\n".join(data))
        results = list(read_json_stream(source))
        assert len(results) == 3

    def test_skip_empty_lines(self):
        source = io.StringIO('\n\n{"left": [{"label": "X", "value": "Y"}]}\n\n')
        results = list(read_json_stream(source))
        assert len(results) == 1

    def test_skip_comment_lines(self):
        source = io.StringIO('# comment\n{"left": []}\n// another comment')
        results = list(read_json_stream(source))
        assert len(results) == 1

    def test_skip_invalid_json(self):
        source = io.StringIO('not json\n{"left": []}')
        results = list(read_json_stream(source, skip_invalid=True))
        assert len(results) == 1

    def test_fail_on_invalid_json(self):
        source = io.StringIO('not json')
        with pytest.raises(json.JSONDecodeError):
            list(read_json_stream(source, skip_invalid=False))

    def test_skip_non_dict_json(self):
        source = io.StringIO('[1, 2, 3]\n{"left": []}')
        results = list(read_json_stream(source, skip_invalid=True))
        assert len(results) == 1

    def test_empty_input(self):
        source = io.StringIO("")
        results = list(read_json_stream(source))
        assert len(results) == 0


class TestReadSingleJson:
    """Tests for single JSON reader."""

    def test_read_valid_json(self):
        source = io.StringIO('{"title": "Test", "left": []}')
        result = read_single_json(source)
        assert result is not None
        assert result["title"] == "Test"

    def test_read_empty_input(self):
        source = io.StringIO("")
        result = read_single_json(source)
        assert result is None

    def test_read_invalid_json(self):
        source = io.StringIO("not json at all")
        result = read_single_json(source)
        assert result is None

    def test_read_non_dict(self):
        source = io.StringIO("[1, 2, 3]")
        result = read_single_json(source)
        assert result is None


class TestValidateHudJson:
    """Tests for HUD JSON validation."""

    def test_valid_left_section(self):
        assert validate_hud_json({"left": [{"label": "X", "value": "Y"}]})

    def test_valid_center_section(self):
        assert validate_hud_json({"center": [{"label": "X", "value": "Y"}]})

    def test_valid_right_section(self):
        assert validate_hud_json({"right": [{"label": "X", "value": "Y"}]})

    def test_valid_title_only(self):
        assert validate_hud_json({"title": "Hello"})

    def test_valid_message_only(self):
        assert validate_hud_json({"message": "Status"})

    def test_invalid_empty(self):
        assert not validate_hud_json({})

    def test_invalid_empty_sections(self):
        assert not validate_hud_json({"left": [], "center": [], "right": []})
