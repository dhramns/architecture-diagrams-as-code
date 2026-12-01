"""Shared look and output location so every diagram is consistent."""

from pathlib import Path

OUTPUT_DIR = Path(__file__).resolve().parents[1] / "images"

GRAPH = {
    "fontsize": "22",
    "fontname": "Helvetica",
    "pad": "0.4",
    "splines": "spline",
    "nodesep": "0.7",
    "ranksep": "0.9",
    "bgcolor": "white",
}

NODE = {"fontsize": "12", "fontname": "Helvetica"}


def out(name: str) -> str:
    """Diagram() wants a path without extension."""
    OUTPUT_DIR.mkdir(exist_ok=True)
    return str(OUTPUT_DIR / name)
