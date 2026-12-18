#!/usr/bin/env python3
"""Deterministic validator for application patterns & interactive prototypes (TASK-1020/1021)."""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

from _evra_common import check_evidence_dir, check_markdown_links, find_workspace_root


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate EVRA Figma patterns and prototypes")
    parser.add_argument("--workspace", default=".")
    args = parser.parse_args()
    ws = find_workspace_root(Path(args.workspace))

    pat_readme = ws / "docs" / "06-figma-design" / "patterns" / "README.md"
    proto_idx = ws / "docs" / "06-figma-design" / "prototypes" / "PROTOTYPE-INDEX.md"
    errs: list[str] = []
    for p in (pat_readme, proto_idx):
        if not p.is_file():
            errs.append(f"Missing pattern/prototype file: {p}")
        else:
            errs.extend(check_markdown_links(p, ws))
            bad_ids = [
                cid for cid in re.findall(r"\bEVRA-COMP-(\d{3})\b", p.read_text(encoding="utf-8"))
                if not (1 <= int(cid) <= 155)
            ]
            if bad_ids:
                errs.append(f"{p.name}: out-of-range component IDs {bad_ids}")
    errs.extend(check_evidence_dir(ws / "docs" / "06-figma-design" / "evidence" / "patterns", ws, require_pngs=True))
    if errs:
        for e in errs:
            print(f"[FAIL] {e}", file=sys.stderr)
        return 1
    print("[PASS] Patterns and prototypes verified")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
