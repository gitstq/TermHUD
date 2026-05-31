"""
Built-in preset templates for TermHUD.

Provides ready-to-use HUD configurations for common use cases.
"""

from typing import Dict, Any


# ─── AI Coding Assistant Preset ────────────────────────────────────────────────

AI_ASSISTANT_PRESET: Dict[str, Any] = {
    "name": "ai-assistant",
    "description": "HUD layout for AI coding assistants (Claude Code, Cursor, etc.)",
    "layout": {
        "left": [
            {"label": "Context", "icon": "🧠", "style": "progress", "progress": 0},
            {"label": "Model", "icon": "🤖", "value": "loading..."},
        ],
        "center": [
            {"label": "Task", "icon": "⚡", "value": "idle"},
        ],
        "right": [
            {"label": "Tokens", "icon": "📊", "value": "0"},
            {"label": "Cost", "icon": "💰", "value": "$0.00"},
        ],
    },
}

# ─── System Monitor Preset ──────────────────────────────────────────────────────

SYSTEM_MONITOR_PRESET: Dict[str, Any] = {
    "name": "system-monitor",
    "description": "HUD layout for system resource monitoring",
    "layout": {
        "left": [
            {"label": "CPU", "icon": "🖥️", "style": "progress", "progress": 0},
            {"label": "Memory", "icon": "💾", "style": "progress", "progress": 0},
        ],
        "center": [
            {"label": "Processes", "icon": "📋", "value": "0"},
        ],
        "right": [
            {"label": "Disk", "icon": "💿", "style": "progress", "progress": 0},
            {"label": "Network", "icon": "🌐", "value": "0 KB/s"},
        ],
    },
}

# ─── Build/CI Pipeline Preset ──────────────────────────────────────────────────

BUILD_PIPELINE_PRESET: Dict[str, Any] = {
    "name": "build-pipeline",
    "description": "HUD layout for build and CI/CD pipeline monitoring",
    "layout": {
        "left": [
            {"label": "Stage", "icon": "🔧", "value": "init", "style": "badge"},
            {"label": "Step", "icon": "📦", "value": "0/0"},
        ],
        "center": [
            {"label": "Progress", "icon": "⏳", "style": "progress", "progress": 0},
        ],
        "right": [
            {"label": "Errors", "icon": "❌", "value": "0", "color": "red"},
            {"label": "Warnings", "icon": "⚠️", "value": "0", "color": "yellow"},
            {"label": "Time", "icon": "⏱️", "value": "0s"},
        ],
    },
}

# ─── Data Processing Preset ─────────────────────────────────────────────────────

DATA_PROCESSING_PRESET: Dict[str, Any] = {
    "name": "data-processing",
    "description": "HUD layout for data processing and ETL tasks",
    "layout": {
        "left": [
            {"label": "Rows", "icon": "📊", "value": "0"},
            {"label": "Speed", "icon": "⚡", "value": "0 rows/s"},
        ],
        "center": [
            {"label": "Table", "icon": "📋", "value": "-"},
            {"label": "Progress", "icon": "⏳", "style": "progress", "progress": 0},
        ],
        "right": [
            {"label": "Errors", "icon": "❌", "value": "0", "color": "red"},
            {"label": "Output", "icon": "📤", "value": "-"},
        ],
    },
}

# ─── Download Manager Preset ──────────────────────────────────────────────────

DOWNLOAD_MANAGER_PRESET: Dict[str, Any] = {
    "name": "download-manager",
    "description": "HUD layout for download/file transfer monitoring",
    "layout": {
        "left": [
            {"label": "File", "icon": "📄", "value": "-"},
            {"label": "Size", "icon": "📦", "value": "0 MB"},
        ],
        "center": [
            {"label": "Progress", "icon": "⬇️", "style": "progress", "progress": 0},
        ],
        "right": [
            {"label": "Speed", "icon": "⚡", "value": "0 KB/s"},
            {"label": "ETA", "icon": "⏱️", "value": "-"},
        ],
    },
}

# ─── Git Operations Preset ──────────────────────────────────────────────────────

GIT_OPS_PRESET: Dict[str, Any] = {
    "name": "git-ops",
    "description": "HUD layout for Git operation monitoring",
    "layout": {
        "left": [
            {"label": "Branch", "icon": "🌿", "value": "-"},
            {"label": "Operation", "icon": "🔄", "value": "idle"},
        ],
        "center": [
            {"label": "Files", "icon": "📁", "value": "0"},
        ],
        "right": [
            {"label": "Added", "icon": "✅", "value": "0", "color": "green"},
            {"label": "Modified", "icon": "✏️", "value": "0", "color": "yellow"},
            {"label": "Deleted", "icon": "🗑️", "value": "0", "color": "red"},
        ],
    },
}

# ─── All Presets Registry ──────────────────────────────────────────────────────

ALL_PRESETS = {
    "ai-assistant": AI_ASSISTANT_PRESET,
    "system-monitor": SYSTEM_MONITOR_PRESET,
    "build-pipeline": BUILD_PIPELINE_PRESET,
    "data-processing": DATA_PROCESSING_PRESET,
    "download-manager": DOWNLOAD_MANAGER_PRESET,
    "git-ops": GIT_OPS_PRESET,
}


def get_preset(name: str) -> Dict[str, Any]:
    """Get a preset by name, returning an empty dict if not found."""
    return ALL_PRESETS.get(name, {})


def list_presets() -> Dict[str, str]:
    """List all available presets with their descriptions."""
    return {name: preset["description"] for name, preset in ALL_PRESETS.items()}
