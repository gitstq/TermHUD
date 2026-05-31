"""
Tests for TermHUD presets module.
"""

import pytest
from termhud.presets import (
    ALL_PRESETS,
    get_preset,
    list_presets,
    AI_ASSISTANT_PRESET,
    SYSTEM_MONITOR_PRESET,
    BUILD_PIPELINE_PRESET,
)


class TestPresets:
    """Tests for preset system."""

    def test_all_presets_exist(self):
        expected = ["ai-assistant", "system-monitor", "build-pipeline",
                     "data-processing", "download-manager", "git-ops"]
        for name in expected:
            assert name in ALL_PRESETS, f"Missing preset: {name}"

    def test_get_existing_preset(self):
        preset = get_preset("ai-assistant")
        assert preset is not None
        assert preset["name"] == "ai-assistant"
        assert "layout" in preset

    def test_get_nonexistent_preset(self):
        preset = get_preset("nonexistent")
        assert preset == {}

    def test_list_presets(self):
        presets = list_presets()
        assert len(presets) == len(ALL_PRESETS)
        for name, desc in presets.items():
            assert isinstance(desc, str)
            assert len(desc) > 0

    def test_preset_layout_structure(self):
        for name, preset in ALL_PRESETS.items():
            layout = preset.get("layout", {})
            assert "left" in layout
            assert "center" in layout
            assert "right" in layout

    def test_ai_assistant_preset(self):
        assert AI_ASSISTANT_PRESET["name"] == "ai-assistant"
        left = AI_ASSISTANT_PRESET["layout"]["left"]
        assert any(item.get("label") == "Context" for item in left)

    def test_system_monitor_preset(self):
        assert SYSTEM_MONITOR_PRESET["name"] == "system-monitor"
        left = SYSTEM_MONITOR_PRESET["layout"]["left"]
        assert any(item.get("label") == "CPU" for item in left)

    def test_build_pipeline_preset(self):
        assert BUILD_PIPELINE_PRESET["name"] == "build-pipeline"
        right = BUILD_PIPELINE_PRESET["layout"]["right"]
        assert any(item.get("label") == "Errors" for item in right)
