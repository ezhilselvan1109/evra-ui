#!/usr/bin/env python3
"""Deterministic, read-only validator for FlowPilot tasks under docs/06-figma-design/tasks/phase-XX/ (Scope 3)."""
from __future__ import annotations

import argparse
import re
import sys
from collections import Counter, deque
from pathlib import Path

ALLOWED_FRONTMATTER_KEYS = {
    "id", "title", "phase", "priority", "status",
    "dependencies", "execution_mode", "max_retries", "timeout_seconds",
}
REQUIRED_HEADINGS = [
    "# Objective", "# Scope", "# Instructions", "# Technical Requirements",
    "# Constraints", "# Expected Files", "# Acceptance Criteria",
    "# Verification Commands", "# Failure Conditions",
    "# Completion Requirements", "# Next Task",
]
PILOT_SHORT_IDS = ["001", "011", "025", "039", "077", "096", "115", "137"]
METACHAR_RE = re.compile(r"[|;&`<>]|\$\(")


def parse_frontmatter(text: str) -> dict[str, object]:
    m = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n", text, re.S)
    if not m:
        raise ValueError("Missing YAML frontmatter")
    fm: dict[str, object] = {}
    for line in m.group(1).splitlines():
        if ":" not in line:
            raise ValueError(f"Malformed frontmatter line: {line}")
        k, v = line.split(":", 1)
        k, v = k.strip(), v.strip()
        if k in fm:
            raise ValueError(f"Duplicate frontmatter key: {k}")
        if v.startswith("[") and v.endswith("]"):
            inner = v[1:-1].strip()
            fm[k] = [x.strip() for x in inner.split(",") if x.strip()] if inner else []
        elif re.fullmatch(r"\d+", v):
            fm[k] = int(v)
        else:
            fm[k] = v
    return fm


def validate_tasks(workspace: Path) -> list[tuple[str, str, str]]:
    res: list[tuple[str, str, str]] = []
    tasks_root = workspace / "docs" / "06-figma-design" / "tasks"
    if not tasks_root.is_dir():
        return [("TASK-VAL-001", "FAIL", f"Missing tasks root: {tasks_root}")]

    flat_stray = list(tasks_root.glob("TASK-*.md"))
    if flat_stray:
        res.append(("TASK-VAL-001", "FAIL", f"Unexpected flat TASK files remain: {[p.name for p in flat_stray]}"))
        return res

    task_files = sorted(tasks_root.glob("phase-*/TASK-*.md"))
    res.append(("TASK-VAL-001", "PASS" if len(task_files) == 27 else "FAIL", f"Discovered {len(task_files)} phase task files"))

    symlinks = [str(p.relative_to(workspace)) for p in tasks_root.rglob("*") if p.is_symlink()]
    res.append(("TASK-VAL-002", "FAIL" if symlinks else "PASS", f"symlinks={symlinks}"))

    dup_copy_dir = workspace / ".flowpilot" / "tasks"
    res.append(("TASK-VAL-003", "FAIL" if dup_copy_dir.exists() else "PASS", f"duplicate .flowpilot/tasks exists={dup_copy_dir.exists()}"))

    parsed: dict[str, dict[str, object]] = {}
    dir_mismatches: list[str] = []
    fm_errs: list[str] = []
    sec_errs: list[str] = []
    cmd_errs: list[str] = []
    mode_counter: Counter[str] = Counter()

    for p in task_files:
        txt = p.read_text(encoding="utf-8")
        try:
            fm = parse_frontmatter(txt)
        except ValueError as exc:
            fm_errs.append(f"{p.name}: {exc}")
            continue
        if set(fm.keys()) != ALLOWED_FRONTMATTER_KEYS:
            fm_errs.append(f"{p.name}: keys={set(fm.keys())}")
        tid = str(fm.get("id", ""))
        if not re.fullmatch(r"TASK-\d{3,4}", tid) or tid in parsed:
            fm_errs.append(f"{p.name}: invalid or duplicate id={tid}")
        phase = str(fm.get("phase", ""))
        if p.parent.name != phase.lower():
            dir_mismatches.append(f"{tid}: in {p.parent.name}, YAML phase={phase}")

        for h in REQUIRED_HEADINGS:
            if h not in txt:
                sec_errs.append(f"{tid}: missing {h}")
        tech_m = re.search(r"# Technical Requirements\r?\n(.*?)\r?\n# Constraints", txt, re.S)
        if not tech_m or not tech_m.group(1).strip():
            sec_errs.append(f"{tid}: empty # Technical Requirements")

        ver_m = re.search(r"# Verification Commands\r?\n(.*?)\r?\n# Failure Conditions", txt, re.S)
        if ver_m:
            for cmd in re.findall(r"^- `([^`]+)`", ver_m.group(1), re.M):
                if METACHAR_RE.search(cmd):
                    cmd_errs.append(f"{tid}: metacharacter in {cmd}")

        mode_counter[str(fm.get("execution_mode", ""))] += 1
        parsed[tid] = fm

    res.append(("TASK-VAL-004", "FAIL" if dir_mismatches else "PASS", f"phase dir mismatches={dir_mismatches}"))
    res.append(("TASK-VAL-005", "FAIL" if fm_errs else "PASS", f"frontmatter errs={fm_errs}"))
    res.append(("TASK-VAL-006", "FAIL" if sec_errs else "PASS", f"section errs={sec_errs}"))
    res.append(("TASK-VAL-007", "FAIL" if cmd_errs else "PASS", f"cmd errs={cmd_errs}"))

    # Topological sort & DAG check
    in_deg = {tid: 0 for tid in parsed}
    adj: dict[str, list[str]] = {tid: [] for tid in parsed}
    missing_deps: list[str] = []
    for tid, fm in parsed.items():
        for d in fm["dependencies"]:  # type: ignore[index]
            if d not in parsed:
                missing_deps.append(f"{tid}->{d}")
            else:
                adj[d].append(tid)
                in_deg[tid] += 1
    q = deque(sorted(tid for tid, deg in in_deg.items() if deg == 0))
    topo: list[str] = []
    while q:
        u = q.popleft()
        topo.append(u)
        for v in sorted(adj[u]):
            in_deg[v] -= 1
            if in_deg[v] == 0:
                q.append(v)

    res.append(("TASK-VAL-008", "PASS" if (not missing_deps and len(topo) == 27) else "FAIL", f"topo_len={len(topo)} missing_deps={missing_deps}"))
    res.append(("TASK-VAL-009", "PASS" if dict(mode_counter) == {"MANUAL": 13, "HYBRID": 11, "AUTOMATIC": 3} else "FAIL", f"modes={dict(mode_counter)}"))
    t1017 = parsed.get("TASK-1017", {}).get("phase")
    t1020 = parsed.get("TASK-1020", {}).get("phase")
    res.append(("TASK-VAL-010", "PASS" if (t1017 == "PHASE-03" and t1020 == "PHASE-05") else "FAIL", f"TASK-1017={t1017}, TASK-1020={t1020}"))

    pilot_errs: list[str] = []
    for pid_task in ["TASK-1006", "TASK-1007", "TASK-1008"]:
        pfile = next(tasks_root.glob(f"phase-*/{pid_task}.md"), None)
        if pfile is None:
            pilot_errs.append(f"missing {pid_task}")
            continue
        ptxt = pfile.read_text(encoding="utf-8")
        for short_id in PILOT_SHORT_IDS:
            if short_id not in ptxt:
                pilot_errs.append(f"{pid_task} missing Pilot {short_id}")
    res.append(("TASK-VAL-011", "FAIL" if pilot_errs else "PASS", f"pilot checks errs={pilot_errs}"))

    all_comp_ids: set[str] = set()
    for tid in [f"TASK-10{i:02d}" for i in range(9, 17)]:
        dfile = next(tasks_root.glob(f"phase-*/{tid}.md"), None)
        if dfile is not None:
            all_comp_ids.update(re.findall(r"\bEVRA-COMP-\d{3}\b", dfile.read_text(encoding="utf-8")))
    res.append(("TASK-VAL-012", "PASS" if len(all_comp_ids) == 155 else "FAIL", f"unique domain EVRA-COMP count={len(all_comp_ids)}"))

    state_db = workspace / ".flowpilot" / "state.db"
    res.append(("TASK-VAL-013", "FAIL" if state_db.exists() else "PASS", f"state.db exists={state_db.exists()}"))
    return res


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate EVRA UI phase-organized FlowPilot task DAG")
    parser.add_argument("--workspace", default=".", help="Path to EVRA UI workspace root")
    args = parser.parse_args()
    ws = Path(args.workspace).resolve()
    if not ws.is_dir():
        print(f"[FAIL] Workspace not found: {ws}", file=sys.stderr)
        return 2
    res = validate_tasks(ws)
    failed = 0
    for cid, status, msg in res:
        print(f"[{status}] {cid}: {msg}")
        if status == "FAIL":
            failed += 1
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
