"""
Command-line interface for TermHUD.

Provides the main entry point and argument parsing.
"""

import argparse
import json
import os
import signal
import sys
import time
from typing import Optional

from . import __version__
from .config import load_config, save_config, validate_config, DEFAULT_CONFIG
from .engine import HUDRenderer, HUDState, THEMES
from .presets import ALL_PRESETS, get_preset, list_presets
from .reader import read_json_stream, read_single_json, validate_hud_json


def create_parser() -> argparse.ArgumentParser:
    """Create and configure the argument parser."""
    parser = argparse.ArgumentParser(
        prog="termhud",
        description="🦐 TermHUD - Universal Terminal HUD Engine",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  echo '{"left":[{"label":"CPU","value":"45%","icon":"🖥️"}]}' | termhud
  cat metrics.json | termhud --theme dracula
  termhud --preset ai-assistant
  termhud --demo
  termhud --list-themes
  termhud --list-presets
  termhud --init-config

JSON Format:
  {
    "title": "My App",
    "message": "Status message",
    "left": [{"label": "Key", "value": "Val", "icon": "🔥"}],
    "center": [{"label": "Progress", "style": "progress", "progress": 75}],
    "right": [{"label": "Status", "value": "OK", "style": "badge"}]
  }
        """,
    )

    parser.add_argument(
        "-v", "--version",
        action="version",
        version=f"TermHUD v{__version__}",
    )

    parser.add_argument(
        "-t", "--theme",
        choices=list(THEMES.keys()),
        default=None,
        help="Color theme (default: auto from config or 'default')",
    )

    parser.add_argument(
        "-r", "--refresh-rate",
        type=float,
        default=None,
        help="Refresh rate in seconds (default: 0.5)",
    )

    parser.add_argument(
        "-c", "--compact",
        action="store_true",
        default=None,
        help="Use compact display mode",
    )

    parser.add_argument(
        "--timestamp",
        action="store_true",
        default=None,
        help="Show timestamp in the status bar",
    )

    parser.add_argument(
        "-p", "--preset",
        choices=list(ALL_PRESETS.keys()),
        default=None,
        help="Use a built-in preset template",
    )

    parser.add_argument(
        "--list-themes",
        action="store_true",
        help="List all available color themes",
    )

    parser.add_argument(
        "--list-presets",
        action="store_true",
        help="List all available presets",
    )

    parser.add_argument(
        "--init-config",
        action="store_true",
        help="Create a default configuration file in current directory",
    )

    parser.add_argument(
        "--demo",
        action="store_true",
        help="Run an interactive demo showcasing HUD features",
    )

    parser.add_argument(
        "--single",
        action="store_true",
        help="Read a single JSON object and render once (non-streaming mode)",
    )

    parser.add_argument(
        "--verbose",
        action="store_true",
        help="Enable verbose error output",
    )

    parser.add_argument(
        "--config",
        type=str,
        default=None,
        help="Path to configuration file",
    )

    return parser


def cmd_list_themes():
    """Display all available themes with color previews."""
    from rich.console import Console
    from rich.table import Table
    from rich.text import Text

    console = Console()
    table = Table(title="🎨 Available Themes", show_header=True, header_style="bold cyan")
    table.add_column("Theme Name", style="bold")
    table.add_column("Preview", ratio=3)

    for name, colors in THEMES.items():
        preview_parts = []
        for key in ["bg", "fg", "accent", "warning", "danger", "success"]:
            preview_parts.append((f" {key[:3]} ", colors[key]))
        preview = Text()
        for text, color in preview_parts:
            preview.append(text, style=f"on {color}" if key == "bg" else color)
        table.add_row(name, preview)

    console.print(table)


def cmd_list_presets():
    """Display all available presets."""
    from rich.console import Console
    from rich.table import Table

    console = Console()
    table = Table(title="📋 Available Presets", show_header=True, header_style="bold cyan")
    table.add_column("Preset Name", style="bold")
    table.add_column("Description")

    for name, desc in list_presets().items():
        table.add_row(name, desc)

    console.print(table)


def cmd_init_config():
    """Create a default configuration file."""
    config_path = ".termhud.json"
    if os.path.exists(config_path):
        print(f"⚠️  Configuration file '{config_path}' already exists.")
        return

    if save_config(DEFAULT_CONFIG, config_path):
        print(f"✅ Configuration file created: {config_path}")
        print("   Edit it to customize your HUD settings.")
    else:
        print(f"❌ Failed to create configuration file.")


def cmd_demo():
    """Run an interactive demo showcasing HUD features."""
    from rich.console import Console

    console = Console()
    console.print("\n🦐 [bold cyan]TermHUD Interactive Demo[/bold cyan]\n")

    # Demo 1: Basic text items
    console.print("[bold]Demo 1: Basic Text Items[/bold]\n")
    state = HUDState()
    state.title = "TermHUD"
    state.left.add_item(HUDItem(label="Status", value="Running", icon="✅", color="green"))
    state.left.add_item(HUDItem(label="Version", value="1.0.0", icon="🏷️"))
    state.center.add_item(HUDItem(label="Mode", value="Demo", icon="🎭"))
    state.right.add_item(HUDItem(label="Theme", value="Default", icon="🎨"))

    renderer = HUDRenderer()
    renderer.display(state)
    time.sleep(1.5)

    # Demo 2: Progress bars
    console.print("\n[bold]Demo 2: Progress Bars[/bold]\n")
    state = HUDState()
    state.title = "Build Pipeline"
    state.left.add_item(HUDItem(label="Compile", icon="🔧", style="progress", progress_value=85))
    state.left.add_item(HUDItem(label="Tests", icon="🧪", style="progress", progress_value=42))
    state.center.add_item(HUDItem(label="Stage", value="Testing", icon="⏳", style="badge"))
    state.right.add_item(HUDItem(label="Errors", value="2", icon="❌", color="red"))
    state.right.add_item(HUDItem(label="Warnings", value="5", icon="⚠️", color="yellow"))

    renderer.display(state)
    time.sleep(1.5)

    # Demo 3: All themes
    console.print("\n[bold]Demo 3: Theme Showcase[/bold]\n")
    for theme_name in THEMES:
        state = HUDState()
        state.title = theme_name.capitalize()
        state.left.add_item(HUDItem(label="CPU", icon="🖥️", style="progress", progress_value=67))
        state.left.add_item(HUDItem(label="RAM", icon="💾", style="progress", progress_value=45))
        state.center.add_item(HUDItem(label="Status", value="Active", icon="🟢", style="badge"))
        state.right.add_item(HUDItem(label="Uptime", value="3d 7h", icon="⏱️"))

        themed_renderer = HUDRenderer(theme_name=theme_name)
        themed_renderer.display(state)
        time.sleep(0.8)

    # Demo 4: Animated progress
    console.print("\n[bold]Demo 4: Animated Progress[/bold]\n")
    state = HUDState()
    state.title = "Download"
    state.left.add_item(HUDItem(label="File", value="termhud.tar.gz", icon="📦"))
    state.left.add_item(HUDItem(label="Progress", icon="⬇️", style="progress", progress_value=0))
    state.right.add_item(HUDItem(label="Speed", value="12.5 MB/s", icon="⚡"))
    state.right.add_item(HUDItem(label="ETA", value="45s", icon="⏱️"))

    for pct in range(0, 101, 5):
        state.left.items[1].progress_value = pct
        state.left.items[1].value = f"{pct}%"
        renderer.display(state)
        time.sleep(0.15)

    console.print("\n\n✅ [bold green]Demo complete![/bold green] TermHUD is ready to use.\n")


def run_streaming(renderer: HUDRenderer, verbose: bool = False):
    """Run TermHUD in streaming mode, reading JSON from stdin."""
    try:
        for data in read_json_stream(skip_invalid=True, verbose=verbose):
            if not validate_hud_json(data):
                if verbose:
                    print("⚠️  Skipping invalid HUD JSON (no renderable content)", file=sys.stderr)
                continue

            state = HUDState.from_json(data)
            renderer.display(state)
    except KeyboardInterrupt:
        renderer.clear()
        print("\n👋 TermHUD stopped.")


def run_single(renderer: HUDRenderer, verbose: bool = False):
    """Run TermHUD in single-shot mode."""
    data = read_single_json()
    if data is None:
        print("❌ No valid JSON input received.", file=sys.stderr)
        sys.exit(1)

    if not validate_hud_json(data):
        print("❌ Invalid HUD JSON structure.", file=sys.stderr)
        sys.exit(1)

    state = HUDState.from_json(data)
    rendered = renderer.render(state)
    if rendered:
        print(rendered)


def run_preset_demo(renderer: HUDRenderer, preset_name: str):
    """Run a preset with sample data to demonstrate the layout."""
    from .presets import get_preset

    preset = get_preset(preset_name)
    if not preset:
        print(f"❌ Unknown preset: {preset_name}", file=sys.stderr)
        sys.exit(1)

    layout = preset.get("layout", {})
    state = HUDState()
    state.title = preset.get("name", preset_name).replace("-", " ").title()

    for section_name in ["left", "center", "right"]:
        for item_data in layout.get(section_name, []):
            from .engine import HUDItem
            item = HUDItem(
                label=item_data.get("label", ""),
                value=item_data.get("value", "sample"),
                icon=item_data.get("icon", ""),
                color=item_data.get("color"),
                style=item_data.get("style", "text"),
                progress_value=item_data.get("progress"),
            )
            getattr(state, section_name).add_item(item)

    renderer.display(state)
    print()


def main(argv: Optional[list] = None):
    """Main entry point for TermHUD CLI."""
    parser = create_parser()
    args = parser.parse_args(argv)

    # Handle info commands
    if args.list_themes:
        cmd_list_themes()
        return

    if args.list_presets:
        cmd_list_presets()
        return

    if args.init_config:
        cmd_init_config()
        return

    if args.demo:
        cmd_demo()
        return

    # Load configuration
    config = load_config(args.config)

    # Apply CLI overrides
    theme = args.theme or config.get("theme", "default")
    refresh_rate = args.refresh_rate or config.get("refresh_rate", 0.5)
    compact = args.compact if args.compact is not None else config.get("compact", False)
    show_timestamp = args.timestamp if args.timestamp is not None else config.get("show_timestamp", False)

    # Validate config
    warnings = validate_config(config)
    for w in warnings:
        print(f"⚠️  {w}", file=sys.stderr)

    # Create renderer
    renderer = HUDRenderer(
        theme_name=theme,
        refresh_rate=refresh_rate,
        compact=compact,
        show_timestamp=show_timestamp,
    )

    # Handle preset mode
    if args.preset:
        run_preset_demo(renderer, args.preset)
        return

    # Handle streaming or single mode
    if args.single:
        run_single(renderer, verbose=args.verbose)
    else:
        run_streaming(renderer, verbose=args.verbose)


if __name__ == "__main__":
    main()
