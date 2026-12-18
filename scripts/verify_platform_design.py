#!/usr/bin/env python3
"""Deterministic Web/Native adaptation validator (verify_platform_design.py / verify_platform_adaptations.py)."""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

from _evra_common import WEB_ONLY_IDS, check_evra_doc_metadata, check_evidence_dir, find_workspace_root


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate Web or React Native platform adaptation docs")
    parser.add_argument("--workspace", default=".")
    parser.add_argument("--platform", required=True, choices=("web", "native"))
    args = parser.parse_args()

    ws = find_workspace_root(Path(args.workspace))
    if args.platform == "web":
        doc = ws / "docs" / "06-figma-design" / "platform" / "01-WEB-ADAPTATIONS.md"
        ev_dir = ws / "docs" / "06-figma-design" / "evidence" / "platform" / "web"
    else:
        doc = ws / "docs" / "06-figma-design" / "platform" / "02-REACT-NATIVE-ADAPTATIONS.md"
        ev_dir = ws / "docs" / "06-figma-design" / "evidence" / "platform" / "native"

    errs = check_evra_doc_metadata(doc, ws) + check_evidence_dir(ev_dir, ws, require_pngs=True)
    if doc.is_file():
        txt = doc.read_text(encoding="utf-8")
        for wid in WEB_ONLY_IDS:
            if wid not in txt:
                errs.append(f"{doc.name} missing WEB_ONLY reference {wid}")
        if args.platform == "native" and "NOT_APPLICABLE" not in txt:
            errs.append(f"{doc.name} must explicitly exclude WEB_ONLY items as NOT_APPLICABLE")

    if errs:
        for e in errs:
            print(f"[FAIL] {e}", file=sys.stderr)
        return 1
    print(f"[PASS] Platform adaptation ({args.platform}) verified")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
