#!/usr/bin/env python3
"""Render every diagram in diagrams_src/ to images/*.png."""

import importlib
import pkgutil
import sys
import time

import diagrams_src


def main() -> int:
    failures = 0
    for module_info in pkgutil.iter_modules(diagrams_src.__path__):
        if module_info.name == "style":
            continue
        module = importlib.import_module(f"diagrams_src.{module_info.name}")
        if not hasattr(module, "render"):
            continue
        started = time.perf_counter()
        try:
            module.render()
            print(f"rendered {module_info.name:<22} {time.perf_counter() - started:5.2f}s")
        except Exception as exc:  # noqa: BLE001
            print(f"FAILED   {module_info.name}: {exc}", file=sys.stderr)
            failures += 1
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
