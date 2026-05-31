"""
JSON stream reader for TermHUD.

Reads JSON objects from stdin line by line, supporting both
newline-delimited JSON (NDJSON) and single-line JSON input.
"""

import json
import sys
from typing import Any, Dict, Generator, Optional


def read_json_stream(
    source=None,
    skip_invalid: bool = True,
    verbose: bool = False,
) -> Generator[Dict[str, Any], None, None]:
    """Read JSON objects from a stream source.

    Args:
        source: File-like object to read from. Defaults to sys.stdin.
        skip_invalid: Whether to skip non-JSON lines silently.
        verbose: Whether to print error messages for invalid lines.

    Yields:
        Parsed JSON dictionaries from the input stream.
    """
    if source is None:
        source = sys.stdin

    for line in source:
        line = line.strip()
        if not line:
            continue

        # Skip comment lines
        if line.startswith("#") or line.startswith("//"):
            continue

        try:
            data = json.loads(line)
            if isinstance(data, dict):
                yield data
            elif skip_invalid:
                if verbose:
                    print(f"⚠️  Skipping non-dict JSON: {type(data).__name__}", file=sys.stderr)
        except json.JSONDecodeError as e:
            if skip_invalid:
                if verbose:
                    print(f"⚠️  Skipping invalid JSON line: {e}", file=sys.stderr)
            else:
                raise


def read_single_json(source=None) -> Optional[Dict[str, Any]]:
    """Read a single JSON object from source.

    Useful for one-shot rendering where the HUD displays once and exits.

    Args:
        source: File-like object to read from. Defaults to sys.stdin.

    Returns:
        Parsed JSON dictionary, or None if no valid JSON was found.
    """
    if source is None:
        source = sys.stdin

    content = ""
    for line in source:
        content += line.strip()

    if not content:
        return None

    try:
        data = json.loads(content)
        if isinstance(data, dict):
            return data
    except json.JSONDecodeError:
        pass

    return None


def validate_hud_json(data: Dict[str, Any]) -> bool:
    """Validate that a JSON object has the minimum required structure for HUD rendering.

    Args:
        data: JSON dictionary to validate.

    Returns:
        True if the data is valid for HUD rendering.
    """
    # At minimum, we need at least one section with items
    has_content = any(
        isinstance(data.get(section), list) and len(data.get(section, [])) > 0
        for section in ["left", "center", "right"]
    )

    # Or a title/message
    has_meta = bool(data.get("title")) or bool(data.get("message"))

    return has_content or has_meta
