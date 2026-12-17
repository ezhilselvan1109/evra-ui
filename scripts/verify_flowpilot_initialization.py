#!/usr/bin/env python3
"""Master FlowPilot initialization & protected-boundary validator (Scopes 1-4)."""
from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

from verify_flowpilot_project import validate_project
from verify_flowpilot_tasks import validate_tasks
from verify_flowpilot_workflow import validate_workflow

FROZEN_PHASE03_COMMIT = "dbf283276b5b3946e3669a4f9c7f7313d4eff2f3"


def run_git(repo: Path, *git_args: str) -> tuple[int, str]:
    proc = subprocess.run(
        ["git", "-C", str(repo), *git_args],
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=False,
    )
    return proc.returncode, proc.stdout.strip()


def validate_boundaries(workspace: Path, flowpilot_repo: Path | None) -> list[tuple[str, str, str]]:
    res: list[tuple[str, str, str]] = []

    rc, changed_head = run_git(workspace, "status", "--short")
    if rc != 0:
        res.append(("BND-001", "FAIL", "git status failed"))
        return res

    # Protected directory diff against HEAD and against frozen Phase 03
    protected_rel_paths = [
        "docs/03-component-catalogue/phase-m2-component-specifications/02-component-inventory",
        "docs/03-component-catalogue/phase-m2-component-specifications/03-component-specifications/01-foundation",
        "docs/03-component-catalogue/phase-m2-component-specifications/03-component-specifications/02-forms",
        "docs/03-component-catalogue/phase-m2-component-specifications/03-component-specifications/03-navigation",
        "docs/03-component-catalogue/phase-m2-component-specifications/03-component-specifications/04-data-display",
        "docs/03-component-catalogue/phase-m2-component-specifications/03-component-specifications/05-feedback",
        "docs/03-component-catalogue/phase-m2-component-specifications/03-component-specifications/06-advanced-layout",
        "docs/03-component-catalogue/phase-m2-component-specifications/03-component-specifications/07-specialized",
        "docs/03-component-catalogue/phase-m2-component-specifications/03-component-specifications/08-infrastructure",
        "docs/05-foundation",
        "docs/02-architecture/adr",
    ]
    _, head_prot_diff = run_git(workspace, "diff", "--name-only", "HEAD", "--", *protected_rel_paths)
    res.append(("BND-001", "FAIL" if head_prot_diff else "PASS", f"protected working-tree diff vs HEAD={head_prot_diff or 'empty'}"))

    _, frozen_inv_diff = run_git(workspace, "diff", "--name-only", FROZEN_PHASE03_COMMIT, "--", protected_rel_paths[0])
    res.append(("BND-002", "FAIL" if frozen_inv_diff else "PASS", f"frozen Phase 03 diff vs dbf28327={frozen_inv_diff or 'empty'}"))

    bad_extensions = [
        str(p.relative_to(workspace))
        for p in workspace.rglob("*")
        if p.is_file()
        and not any(part in {".git", ".flowpilot"} for part in p.parts)
        and p.suffix.lower() in {".fig", ".ts", ".tsx", ".js", ".jsx", ".css", ".scss"}
    ]
    res.append(("BND-003", "FAIL" if bad_extensions else "PASS", f"runtime/fig files in workspace={bad_extensions}"))

    state_db = workspace / ".flowpilot" / "state.db"
    res.append(("BND-004", "FAIL" if state_db.exists() else "PASS", f".flowpilot/state.db exists={state_db.exists()}"))

    if flowpilot_repo is not None and flowpilot_repo.is_dir():
        rc_fp, fp_status = run_git(flowpilot_repo, "status", "--short")
        res.append(("BND-005", "PASS" if (rc_fp == 0 and not fp_status) else "FAIL", f"external flowpilot status={fp_status or 'clean'}"))
    else:
        res.append(("BND-005", "NOT_RUN", "flowpilot repo path not supplied or missing"))

    # Markdown relative link integrity inside docs/06-figma-design/*.md
    broken: list[str] = []
    for md in sorted((workspace / "docs" / "06-figma-design").glob("*.md")):
        for link in re.findall(r"\[[^\]]+\]\(([^)]+)\)", md.read_text(encoding="utf-8")):
            if not link.startswith("http") and not (md.parent / link).exists():
                broken.append(f"{md.name}->{link}")
    res.append(("BND-006", "FAIL" if broken else "PASS", f"docs/06-figma-design broken links={broken}"))
    return res


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate complete EVRA UI FlowPilot initialization state")
    parser.add_argument("--workspace", default=".", help="Path to EVRA UI workspace root")
    parser.add_argument("--flowpilot-repo", default="", help="Optional path to external flowpilot repo for cleanliness check")
    args = parser.parse_args()
    ws = Path(args.workspace).resolve()
    if not ws.is_dir():
        print(f"[FAIL] Workspace not found: {ws}", file=sys.stderr)
        return 2
    fp = Path(args.flowpilot_repo).resolve() if args.flowpilot_repo else None

    all_results = (
        validate_project(ws)
        + validate_workflow(ws)
        + validate_tasks(ws)
        + validate_boundaries(ws, fp)
    )
    failed = 0
    for cid, status, msg in all_results:
        print(f"[{status}] {cid}: {msg}")
        if status == "FAIL":
            failed += 1
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
