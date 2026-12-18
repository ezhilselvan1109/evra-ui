#!/usr/bin/env python3
"""Deterministic validator for foundation spec CSV (TASK-1003) & 8-Pilot specs (TASK-1006)."""
from __future__ import annotations

import argparse
import csv
import sys
from pathlib import Path

from _evra_common import (
    PILOT_SHORT_IDS,
    check_evra_doc_metadata,
    check_markdown_links,
    find_workspace_root,
)


def check_foundations(ws: Path) -> list[str]:
    spec = ws / "docs" / "06-figma-design" / "foundations" / "01-DESIGN-FOUNDATION-SPECIFICATION.md"
    trace = ws / "docs" / "06-figma-design" / "foundations" / "02-DESIGN-FOUNDATION-TRACEABILITY.csv"
    errs = check_evra_doc_metadata(spec, ws)
    if not trace.is_file() or trace.stat().st_size == 0:
        errs.append(f"Missing or empty traceability CSV: {trace}")
    else:
        with trace.open("r", encoding="utf-8", newline="") as f:
            rows = list(csv.DictReader(f))
        if len(rows) < 145:
            errs.append(f"{trace.name}: expected >= 145 primitive+semantic rows, found {len(rows)}")
    return errs


def check_pilot(ws: Path) -> list[str]:
    pilot_dir = ws / "docs" / "06-figma-design" / "components" / "pilot"
    readme = pilot_dir / "README.md"
    errs = check_markdown_links(readme, ws)
    if not readme.is_file() or readme.stat().st_size == 0:
        return [f"Missing or empty Pilot index: {readme}"]
    rtxt = readme.read_text(encoding="utf-8")
    for pid in PILOT_SHORT_IDS:
        if pid not in rtxt:
            errs.append(f"{readme.name}: missing Pilot ID EVRA-COMP-{pid}")
    return errs


def main(default_mode: str = "pilot") -> int:
    parser = argparse.ArgumentParser(description="Validate Foundation or Pilot design specifications")
    parser.add_argument("--workspace", default=".")
    parser.add_argument("--mode", choices=("foundation", "pilot"), default=default_mode)
    args = parser.parse_args()
    ws = find_workspace_root(Path(args.workspace))
    errs = check_foundations(ws) if args.mode == "foundation" else check_pilot(ws)
    if errs:
        for e in errs:
            print(f"[FAIL] {e}", file=sys.stderr)
        return 1
    print(f"[PASS] Component design spec verification ({args.mode}) succeeded")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
