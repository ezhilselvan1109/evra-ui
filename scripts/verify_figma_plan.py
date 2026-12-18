#!/usr/bin/env python3
"""Deterministic validator for Figma Design Plan gates (TASK-1000..1002, 1008, 1022, 1024..1026)."""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

from _evra_common import (
    DOMAIN_SPECS,
    PILOT_SHORT_IDS,
    WEB_ONLY_IDS,
    check_evra_doc_metadata,
    check_markdown_links,
    find_workspace_root,
)


def check_source_inventory(ws: Path, rel_path: str) -> list[str]:
    target = (ws / rel_path).resolve()
    errs = check_evra_doc_metadata(target, ws)
    if errs:
        return errs

    txt = target.read_text(encoding="utf-8")
    for token in ["155", "18", "34", "11", "24", "14", "13", "23", "35", "33", "87", "136", "15", "4"]:
        if token not in txt:
            errs.append(f"Source inventory missing reconciliation figure '{token}'")

    # Verify all 155 canonical v0.3.0 spec files exist across 8 domains
    spec_root = ws / "docs" / "03-component-catalogue" / "phase-m2-component-specifications" / "03-component-specifications"
    spec_count = 0
    for dom, (_, _, expected) in DOMAIN_SPECS.items():
        dom_dir = spec_root / dom
        found = list(dom_dir.glob("*.md")) if dom_dir.is_dir() else []
        comp_files = [f for f in found if re.match(r"^EVRA-COMP-\d{3}-", f.name)]
        if len(comp_files) != expected:
            errs.append(f"Domain {dom} expected {expected} spec files, found {len(comp_files)}")
        spec_count += len(comp_files)
    if spec_count != 155:
        errs.append(f"Total v0.3.0 spec files expected 155, found {spec_count}")

    # Check companion gap register
    gap_reg = ws / "docs" / "06-figma-design" / "04-DESIGN-GAP-REGISTER.md"
    errs.extend(check_evra_doc_metadata(gap_reg, ws))
    if gap_reg.is_file():
        gtxt = gap_reg.read_text(encoding="utf-8")
        for did in ("DEC-FP-001", "DEC-FP-002", "DEC-FP-003", "DEC-FP-004", "DEC-FP-005"):
            if did not in gtxt:
                errs.append(f"Gap register missing {did}")
    for wid in WEB_ONLY_IDS:
        if wid not in txt:
            errs.append(f"Source inventory missing WEB_ONLY ID {wid}")
    return errs


def check_governance(ws: Path) -> list[str]:
    gov = ws / "docs" / "06-figma-design" / "05-FIGMA-DESIGN-GOVERNANCE.md"
    tpl = ws / "docs" / "06-figma-design" / "templates" / "FIGMA-COMPONENT-EVIDENCE-TEMPLATE.md"
    return check_evra_doc_metadata(gov, ws) + check_evra_doc_metadata(tpl, ws)


def check_audit(ws: Path) -> list[str]:
    audit = ws / "docs" / "06-figma-design" / "06-FIGMA-FREE-CAPABILITY-AUDIT.md"
    ev = ws / "docs" / "06-figma-design" / "evidence" / "figma-free-capability-audit" / "README.md"
    errs = check_evra_doc_metadata(audit, ws) + check_markdown_links(ev, ws)
    if not ev.is_file():
        errs.append(f"Missing Figma Free audit evidence index: {ev}")
    return errs


def check_pilot_qa(ws: Path) -> list[str]:
    qa = ws / "docs" / "06-figma-design" / "qa" / "01-PILOT-DESIGN-QA-REPORT.md"
    gov = ws / "docs" / "06-figma-design" / "05-FIGMA-DESIGN-GOVERNANCE.md"
    errs = check_evra_doc_metadata(qa, ws) + check_evra_doc_metadata(gov, ws)
    if qa.is_file():
        txt = qa.read_text(encoding="utf-8")
        for pid in PILOT_SHORT_IDS:
            if pid not in txt:
                errs.append(f"Pilot QA report missing Pilot ID {pid}")
    return errs


def check_qa(ws: Path) -> list[str]:
    audit = ws / "docs" / "06-figma-design" / "qa" / "03-ACCESSIBILITY-AND-VISUAL-CONSISTENCY-AUDIT.md"
    defects = ws / "docs" / "06-figma-design" / "qa" / "04-DESIGN-DEFECT-REGISTER.md"
    errs = check_evra_doc_metadata(audit, ws) + check_evra_doc_metadata(defects, ws)
    if audit.is_file() and "NOT_TESTED" not in audit.read_text(encoding="utf-8"):
        errs.append("Accessibility audit must preserve M057-RUN-01..04 as NOT_TESTED")
    return errs


def check_readiness(ws: Path) -> list[str]:
    reg = ws / "docs" / "06-figma-design" / "06-DESIGN-DELIVERABLE-REGISTER.md"
    rdy = ws / "docs" / "06-figma-design" / "qa" / "06-DESIGN-CLOSURE-READINESS-REPORT.md"
    return check_evra_doc_metadata(reg, ws) + check_evra_doc_metadata(rdy, ws)


def check_approval(ws: Path) -> list[str]:
    rec = ws / "docs" / "06-figma-design" / "07-MAINTAINER-DESIGN-APPROVAL-RECORD.md"
    errs = check_evra_doc_metadata(rec, ws)
    if rec.is_file():
        txt = rec.read_text(encoding="utf-8")
        if "Ezhil" not in txt:
            errs.append("Approval record missing Maintainer identity (Ezhil)")
    return errs


def check_closure(ws: Path) -> list[str]:
    cls = ws / "docs" / "06-figma-design" / "08-DESIGN-PHASE-CLOSURE-REPORT.md"
    errs = check_evra_doc_metadata(cls, ws)
    if cls.is_file():
        txt = cls.read_text(encoding="utf-8")
        if "NOT AUTHORIZED" not in txt or "NOT_TESTED" not in txt:
            errs.append("Closure report must explicitly record M05.9 NOT AUTHORIZED and M057-RUN NOT_TESTED")
    return errs


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate EVRA UI Figma design plan checkpoints")
    parser.add_argument("--workspace", default=".", help="EVRA UI workspace root")
    parser.add_argument("--source-inventory", default="", help="Validate TASK-1000 source inventory")
    parser.add_argument("--check-governance", action="store_true")
    parser.add_argument("--check-audit", action="store_true")
    parser.add_argument("--check-pilot-qa", action="store_true")
    parser.add_argument("--check-qa", action="store_true")
    parser.add_argument("--check-readiness", action="store_true")
    parser.add_argument("--check-approval", action="store_true")
    parser.add_argument("--check-closure", action="store_true")
    args = parser.parse_args()

    ws = find_workspace_root(Path(args.workspace))
    errs: list[str] = []
    matched = False
    if args.source_inventory:
        matched = True
        errs.extend(check_source_inventory(ws, args.source_inventory))
    if args.check_governance:
        matched = True
        errs.extend(check_governance(ws))
    if args.check_audit:
        matched = True
        errs.extend(check_audit(ws))
    if args.check_pilot_qa:
        matched = True
        errs.extend(check_pilot_qa(ws))
    if args.check_qa:
        matched = True
        errs.extend(check_qa(ws))
    if args.check_readiness:
        matched = True
        errs.extend(check_readiness(ws))
    if args.check_approval:
        matched = True
        errs.extend(check_approval(ws))
    if args.check_closure:
        matched = True
        errs.extend(check_closure(ws))

    if not matched:
        print("[FAIL] Specify at least one validation flag", file=sys.stderr)
        return 2
    if errs:
        for e in errs:
            print(f"[FAIL] {e}", file=sys.stderr)
        return 1
    print("[PASS] verify_figma_plan validation succeeded")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
