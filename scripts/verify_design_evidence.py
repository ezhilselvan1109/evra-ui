#!/usr/bin/env python3
"""Deterministic Figma evidence & PNG proof validator (verify_design_evidence.py / verify_figma_evidence.py)."""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

from _evra_common import check_evidence_dir, find_workspace_root


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate Figma visual evidence directory")
    parser.add_argument("--workspace", default=".")
    parser.add_argument("--phase", default="")
    parser.add_argument("--domain", default="")
    args = parser.parse_args()

    ws = find_workspace_root(Path(args.workspace))
    ev_root = ws / "docs" / "06-figma-design" / "evidence"
    if args.phase:
        target = ev_root / ("platform" if args.phase in {"web", "native"} else "") / args.phase if args.phase in {"web", "native"} else ev_root / args.phase
        req_png = args.phase not in {"prototypes"}
    elif args.domain:
        target = ev_root / args.domain
        req_png = args.domain != "08-infrastructure"
    else:
        print("[FAIL] --phase or --domain required", file=sys.stderr)
        return 2

    errs = check_evidence_dir(target, ws, require_pngs=req_png)
    if errs:
        for e in errs:
            print(f"[FAIL] {e}", file=sys.stderr)
        return 1
    print(f"[PASS] Evidence directory verified: {target.relative_to(ws)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
