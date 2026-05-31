"""
Tests for TermHUD engine module.
"""

import json
import pytest
from unittest.mock import patch, MagicMock

from termhud.engine import (
    HUDItem,
    HUDSection,
    HUDState,
    HUDRenderer,
    THEMES,
    get_theme,
    percentage_color,
)


class TestHUDItem:
    """Tests for HUDItem class."""

    def test_create_basic_item(self):
        item = HUDItem(label="CPU", value="45%", icon="🖥️")
        assert item.label == "CPU"
        assert item.value == "45%"
        assert item.icon == "🖥️"
        assert item.style == "text"
        assert item.progress_value is None

    def test_create_progress_item(self):
        item = HUDItem(label="Progress", style="progress", progress_value=75)
        assert item.style == "progress"
        assert item.progress_value == 75
        assert item.progress_total == 100.0

    def test_render_text_item(self):
        item = HUDItem(label="Status", value="OK", icon="✅")
        theme = get_theme("default")
        text = item.render(theme)
        assert "Status" in text.plain
        assert "OK" in text.plain

    def test_render_empty_item(self):
        item = HUDItem()
        theme = get_theme("default")
        text = item.render(theme)
        assert text.plain == ""


class TestHUDSection:
    """Tests for HUDSection class."""

    def test_create_section(self):
        section = HUDSection(position="left")
        assert section.position == "left"
        assert len(section.items) == 0

    def test_add_item(self):
        section = HUDSection(position="right")
        item = HUDItem(label="Test", value="123")
        section.add_item(item)
        assert len(section.items) == 1

    def test_clear_items(self):
        section = HUDSection()
        section.add_item(HUDItem(label="A", value="1"))
        section.add_item(HUDItem(label="B", value="2"))
        section.clear()
        assert len(section.items) == 0


class TestHUDState:
    """Tests for HUDState class."""

    def test_create_empty_state(self):
        state = HUDState()
        assert len(state.left.items) == 0
        assert len(state.center.items) == 0
        assert len(state.right.items) == 0
        assert state.title == ""
        assert state.message == ""

    def test_from_json_basic(self):
        data = {
            "title": "Test",
            "left": [
                {"label": "CPU", "value": "50%", "icon": "🖥️"},
            ],
            "right": [
                {"label": "Mem", "value": "2GB", "icon": "💾"},
            ],
        }
        state = HUDState.from_json(data)
        assert state.title == "Test"
        assert len(state.left.items) == 1
        assert len(state.right.items) == 1
        assert state.left.items[0].label == "CPU"

    def test_from_json_with_progress(self):
        data = {
            "left": [
                {"label": "Progress", "style": "progress", "progress": 75},
            ],
        }
        state = HUDState.from_json(data)
        assert state.left.items[0].style == "progress"
        assert state.left.items[0].progress_value == 75

    def test_from_json_empty(self):
        data = {}
        state = HUDState.from_json(data)
        assert len(state.left.items) == 0
        assert state.title == ""

    def test_from_json_with_message(self):
        data = {"message": "Building project...", "title": "Build"}
        state = HUDState.from_json(data)
        assert state.message == "Building project..."
        assert state.title == "Build"


class TestThemes:
    """Tests for theme system."""

    def test_get_default_theme(self):
        theme = get_theme("default")
        assert "bg" in theme
        assert "fg" in theme
        assert "accent" in theme
        assert "danger" in theme
        assert "success" in theme

    def test_get_all_themes(self):
        for name in THEMES:
            theme = get_theme(name)
            assert "bg" in theme
            assert "fg" in theme

    def test_get_unknown_theme_returns_default(self):
        theme = get_theme("nonexistent")
        assert theme == THEMES["default"]

    def test_percentage_color_low(self):
        theme = get_theme("default")
        assert percentage_color(30, theme) == theme["success"]

    def test_percentage_color_medium(self):
        theme = get_theme("default")
        assert percentage_color(65, theme) == theme["warning"]

    def test_percentage_color_high(self):
        theme = get_theme("default")
        assert percentage_color(85, theme) == theme["danger"]

    def test_percentage_color_boundary(self):
        theme = get_theme("default")
        assert percentage_color(59, theme) == theme["success"]
        assert percentage_color(60, theme) == theme["warning"]
        assert percentage_color(79, theme) == theme["warning"]
        assert percentage_color(80, theme) == theme["danger"]


class TestHUDRenderer:
    """Tests for HUDRenderer class."""

    def test_create_renderer(self):
        renderer = HUDRenderer(theme_name="dracula")
        assert renderer.theme == THEMES["dracula"]

    def test_render_basic_state(self):
        renderer = HUDRenderer()
        state = HUDState()
        state.title = "Test"
        state.left.add_item(HUDItem(label="Status", value="OK", icon="✅"))
        result = renderer.render(state)
        assert result is not None

    def test_render_progress_state(self):
        renderer = HUDRenderer()
        state = HUDState()
        state.left.add_item(HUDItem(label="Progress", style="progress", progress_value=50))
        result = renderer.render(state)
        assert result is not None

    def test_render_unchanged_returns_none(self):
        renderer = HUDRenderer()
        state = HUDState()
        state.left.add_item(HUDItem(label="Key", value="Val"))
        renderer.render(state)
        # Second render with same state should return None
        result = renderer.render(state)
        assert result is None

    def test_render_badge_style(self):
        renderer = HUDRenderer()
        state = HUDState()
        state.left.add_item(HUDItem(label="Status", value="Active", style="badge", icon="🟢"))
        result = renderer.render(state)
        assert result is not None

    def test_compact_mode(self):
        renderer = HUDRenderer(compact=True)
        state = HUDState()
        state.left.add_item(HUDItem(label="CPU", style="progress", progress_value=75))
        result = renderer.render(state)
        assert result is not None

    def test_all_themes_render(self):
        for theme_name in THEMES:
            renderer = HUDRenderer(theme_name=theme_name)
            state = HUDState()
            state.title = theme_name
            state.left.add_item(HUDItem(label="Test", value="OK", icon="✅"))
            result = renderer.render(state)
            assert result is not None, f"Theme {theme_name} failed to render"
