#!/usr/bin/env python3
"""Deterministic 155-component CSV & cross-domain audit (verify_component_inventory.py / verify_155_coverage.py)."""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

from _evra_common import check_evra_doc_metadata, find_workspace_root, validate_155_csv


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate 155-component Figma traceability inventory")
    parser.add_argument("--workspace", default=".")
    parser.add_argument("--csv", default="docs/06-figma-design/traceability/155-COMPONENT-DESIGN-TRACEABILITY.csv")
    args = parser.parse_args()

    ws = find_workspace_root(Path(args.workspace))
    cov_rpt = ws / "docs" / "06-figma-design" / "qa" / "02-155-COMPONENT-COVERAGE-REPORT.md"
    errs = validate_155_csv((ws / args.csv).resolve()) + check_evra_doc_metadata(cov_rpt, ws)
    if errs:
        for e in errs:
            print(f"[FAIL] {e}", file=sys.stderr)
        return 1
    print("[PASS] 155-component traceability CSV and coverage report verified")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
