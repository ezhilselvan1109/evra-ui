#!/usr/bin/env python3
"""Deterministic domain design completeness validator (verify_component_domain.py / verify_domain_design.py)."""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

from _evra_common import (
    DOMAIN_SPECS,
    check_markdown_links,
    domain_expected_ids,
    find_workspace_root,
)


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate single domain design specifications")
    parser.add_argument("--workspace", default=".")
    parser.add_argument("--domain", required=True, choices=sorted(DOMAIN_SPECS.keys()))
    args = parser.parse_args()

    ws = find_workspace_root(Path(args.workspace))
    dom_dir = ws / "docs" / "06-figma-design" / "components" / args.domain
    readme = dom_dir / "README.md"
    errs = check_markdown_links(readme, ws)
    if not readme.is_file() or readme.stat().st_size == 0:
        print(f"[FAIL] Missing domain README: {readme}", file=sys.stderr)
        return 1

    txt = readme.read_text(encoding="utf-8")
    expected_ids = domain_expected_ids(args.domain)
    for cid in expected_ids:
        if cid not in txt:
            errs.append(f"{args.domain}/README.md missing canonical ID {cid}")
    if args.domain == "07-specialized" and "WEB_ONLY" not in txt:
        errs.append("07-specialized/README.md missing explicit WEB_ONLY flag for EVRA-COMP-120 Kbd")
    if args.domain == "08-infrastructure":
        for wid in ("146", "149", "151"):
            if wid not in txt:
                errs.append(f"08-infrastructure/README.md missing WEB_ONLY ID {wid}")

    if errs:
        for e in errs:
            print(f"[FAIL] {e}", file=sys.stderr)
        return 1
    print(f"[PASS] Domain {args.domain} verified ({len(expected_ids)} canonical components)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
