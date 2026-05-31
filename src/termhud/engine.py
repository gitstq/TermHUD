"""
Core HUD rendering engine.

Handles JSON parsing, layout computation, and Rich-based terminal rendering
for the status bar display.
"""

import json
import sys
import time
from typing import Any, Dict, List, Optional, Tuple

from rich.console import Console, Group
from rich.layout import Layout
from rich.panel import Panel
from rich.progress import BarColumn, Progress
from rich.table import Table
from rich.text import Text
from rich.style import Style
from rich.columns import Columns
from rich.align import Align
from rich import box


# ─── Color Theme Definitions ───────────────────────────────────────────────────

THEMES = {
    "default": {
        "bg": "dark_blue",
        "fg": "white",
        "accent": "cyan",
        "warning": "yellow",
        "danger": "red",
        "success": "green",
        "info": "blue",
        "muted": "grey50",
        "border": "bright_blue",
    },
    "gruvbox": {
        "bg": "#282828",
        "fg": "#ebdbb2",
        "accent": "#fe8019",
        "warning": "#fabd2f",
        "danger": "#fb4934",
        "success": "#b8bb26",
        "info": "#83a598",
        "muted": "#665c54",
        "border": "#504945",
    },
    "dracula": {
        "bg": "#282a36",
        "fg": "#f8f8f2",
        "accent": "#bd93f9",
        "warning": "#f1fa8c",
        "danger": "#ff5555",
        "success": "#50fa7b",
        "info": "#8be9fd",
        "muted": "#6272a4",
        "border": "#44475a",
    },
    "nord": {
        "bg": "#2e3440",
        "fg": "#eceff4",
        "accent": "#88c0d0",
        "warning": "#ebcb8b",
        "danger": "#bf616a",
        "success": "#a3be8c",
        "info": "#81a1c1",
        "muted": "#4c566a",
        "border": "#434c5e",
    },
    "solarized": {
        "bg": "#002b36",
        "fg": "#839496",
        "accent": "#268bd2",
        "warning": "#b58900",
        "danger": "#dc322f",
        "success": "#859900",
        "info": "#2aa198",
        "muted": "#586e75",
        "border": "#073642",
    },
    "tokyo": {
        "bg": "#1a1b26",
        "fg": "#a9b1d6",
        "accent": "#7aa2f7",
        "warning": "#e0af68",
        "danger": "#f7768e",
        "success": "#9ece6a",
        "info": "#7dcfff",
        "muted": "#565f89",
        "border": "#3b4261",
    },
}


def get_theme(name: str) -> Dict[str, str]:
    """Get a color theme by name, falling back to default."""
    return THEMES.get(name.lower(), THEMES["default"])


# ─── Percentage Color Interpolation ────────────────────────────────────────────

def percentage_color(value: float, theme: Dict[str, str]) -> str:
    """Return a color name based on percentage value (0-100)."""
    if value >= 80:
        return theme["danger"]
    elif value >= 60:
        return theme["warning"]
    else:
        return theme["success"]


# ─── HUD Data Model ───────────────────────────────────────────────────────────

class HUDItem:
    """A single item to display in the HUD status bar."""

    def __init__(
        self,
        label: str = "",
        value: str = "",
        icon: str = "",
        color: Optional[str] = None,
        style: str = "text",  # text, progress, sparkline, badge
        progress_value: Optional[float] = None,
        progress_total: float = 100.0,
    ):
        self.label = label
        self.value = value
        self.icon = icon
        self.color = color
        self.style = style
        self.progress_value = progress_value
        self.progress_total = progress_total

    def render(self, theme: Dict[str, str]) -> Text:
        """Render this item as a Rich Text object."""
        parts: List[Tuple[str, Optional[str]]] = []
        color = self.color or theme["fg"]

        if self.icon:
            parts.append((f"{self.icon} ", color))

        if self.label:
            parts.append((f"{self.label}: ", theme["muted"]))

        parts.append((str(self.value), color))

        text = Text()
        for content, style in parts:
            text.append(content, style=Style(color=style) if style else None)

        return text


class HUDSection:
    """A section of the HUD (left, center, or right)."""

    def __init__(self, position: str = "left", items: Optional[List[HUDItem]] = None):
        self.position = position
        self.items = items or []

    def add_item(self, item: HUDItem):
        """Add an item to this section."""
        self.items.append(item)

    def clear(self):
        """Remove all items."""
        self.items.clear()


class HUDState:
    """Represents the complete state of the HUD at a point in time."""

    def __init__(self):
        self.left = HUDSection("left")
        self.center = HUDSection("center")
        self.right = HUDSection("right")
        self.title: str = ""
        self.message: str = ""
        self.timestamp: Optional[float] = None

    @classmethod
    def from_json(cls, data: Dict[str, Any]) -> "HUDState":
        """Parse HUDState from a JSON dictionary.

        Expected format:
        {
            "title": "optional title",
            "message": "optional message",
            "left": [{"label": "...", "value": "...", "icon": "...", "color": "...", "style": "text|progress", "progress": 75}],
            "center": [...],
            "right": [...]
        }
        """
        state = cls()
        state.title = data.get("title", "")
        state.message = data.get("message", "")
        state.timestamp = time.time()

        for section_name, section_obj in [
            ("left", state.left),
            ("center", state.center),
            ("right", state.right),
        ]:
            for item_data in data.get(section_name, []):
                item = HUDItem(
                    label=item_data.get("label", ""),
                    value=str(item_data.get("value", "")),
                    icon=item_data.get("icon", ""),
                    color=item_data.get("color"),
                    style=item_data.get("style", "text"),
                    progress_value=item_data.get("progress"),
                )
                section_obj.add_item(item)

        return state


# ─── HUD Renderer ────────────────────────────────────────────────────────────

class HUDRenderer:
    """Main rendering engine for the HUD status bar."""

    def __init__(
        self,
        theme_name: str = "default",
        refresh_rate: float = 0.5,
        compact: bool = False,
        show_timestamp: bool = False,
    ):
        self.console = Console()
        self.theme = get_theme(theme_name)
        self.refresh_rate = refresh_rate
        self.compact = compact
        self.show_timestamp = show_timestamp
        self._last_render: str = ""
        self._state: Optional[HUDState] = None

    def _render_section(self, section: HUDSection) -> Text:
        """Render a HUD section into a Rich Text object."""
        text = Text()
        for i, item in enumerate(section.items):
            if i > 0:
                text.append(" │ ", style=Style(color=self.theme["muted"]))

            if item.style == "progress" and item.progress_value is not None:
                pct = item.progress_value
                color = percentage_color(pct, self.theme)
                bar_width = 10 if self.compact else 15
                filled = int(bar_width * pct / 100)
                bar = "█" * filled + "░" * (bar_width - filled)

                if item.icon:
                    text.append(f"{item.icon} ", style=Style(color=color))
                if item.label:
                    text.append(f"{item.label}: ", style=Style(color=self.theme["muted"]))

                text.append(bar, style=Style(color=color))
                text.append(f" {pct:.0f}%", style=Style(color=color))
            elif item.style == "badge":
                badge_color = item.color or self.theme["accent"]
                if item.icon:
                    text.append(f"{item.icon} ", style=Style(color=badge_color))
                if item.label:
                    text.append(f"{item.label}: ", style=Style(color=self.theme["muted"]))
                text.append(f"[{item.value}]", style=Style(color=badge_color, bold=True))
            else:
                text.append_text(item.render(self.theme))

        return text

    def _format_timestamp(self) -> str:
        """Format current timestamp for display."""
        return time.strftime("%H:%M:%S")

    def render(self, state: HUDState) -> Optional[str]:
        """Render the full HUD and return the rendered string (or None if unchanged)."""
        self._state = state

        # Build the main status line
        left_text = self._render_section(state.left)
        center_text = self._render_section(state.center)
        right_text = self._render_section(state.right)

        # Build the full line
        parts = []

        # Title prefix
        if state.title:
            parts.append(Text(f" {state.title} ", style=Style(color=self.theme["bg"], bgcolor=self.theme["accent"], bold=True)))
            parts.append(Text(" "))

        parts.append(left_text)

        # Center section (padded)
        if center_text.plain:
            parts.append(Text("  "))
            parts.append(center_text)

        # Right section (pushed to end with flexible spacing)
        if right_text.plain:
            parts.append(Text())
            parts.append(right_text)

        # Timestamp suffix
        if self.show_timestamp:
            parts.append(Text(f"  🕐 {self._format_timestamp()} ", style=Style(color=self.theme["muted"])))

        # Combine all parts
        full_text = Text()
        for part in parts:
            full_text.append_text(part)

        # Wrap in a panel
        panel = Panel(
            Align.left(full_text),
            box=box.HEAVY if not self.compact else box.SQUARE,
            border_style=Style(color=self.theme["border"]),
            style=Style(bgcolor=self.theme["bg"]),
            padding=(0, 1),
            expand=True,
            height=None,
        )

        # Message line below the status bar
        message_text = None
        if state.message:
            message_text = Text(f"  💬 {state.message}", style=Style(color=self.theme["info"]))

        # Render to string for change detection
        with self.console.capture() as capture:
            self.console.print(panel)
            if message_text:
                self.console.print(message_text)

        rendered = capture.get()

        # Skip if unchanged
        if rendered == self._last_render:
            return None

        self._last_render = rendered
        return rendered

    def display(self, state: HUDState):
        """Render and display the HUD state to the terminal."""
        rendered = self.render(state)
        if rendered is not None:
            # Clear previous HUD lines and print new ones
            self.console.print("\r\033[A" * (2 if self._state and self._state.message else 1), end="")
            self.console.print(rendered, end="")

    def clear(self):
        """Clear the HUD display."""
        self.console.print("\r\033[A" * 2, end="")
        self._last_render = ""
        self._state = None
