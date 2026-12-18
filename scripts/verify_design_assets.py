#!/usr/bin/env python3
"""Deterministic SVG & manifest validator (alias entrypoints: verify_design_assets.py / verify_assets.py)."""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

from _evra_common import find_workspace_root, validate_manifest_json


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate EVRA Figma SVG/asset manifest")
    parser.add_argument("--workspace", default=".")
    parser.add_argument("--manifest", default="")
    parser.add_argument("--full-manifest", default="")
    args = parser.parse_args()

    target = args.full_manifest or args.manifest
    if not target:
        print("[FAIL] --manifest or --full-manifest required", file=sys.stderr)
        return 2
    ws = find_workspace_root(Path(args.workspace))
    errs = validate_manifest_json((ws / target).resolve(), ws)
    if errs:
        for e in errs:
            print(f"[FAIL] {e}", file=sys.stderr)
        return 1
    print(f"[PASS] Asset manifest verified: {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
