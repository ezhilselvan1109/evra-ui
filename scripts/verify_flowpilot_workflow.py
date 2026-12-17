#!/usr/bin/env python3
"""Deterministic, read-only validator for .flowpilot/workflows/evra-design-sequential.yaml (Scope 2)."""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ALLOWED_SECTIONS = {
    "execution_strategy": {"type", "max_parallel_tasks", "stop_on_first_unrecovered_failure", "deterministic_ordering", "override_task_execution_mode"},
    "approval_policy": {"mode", "default_if_unspecified", "allow_prompt_editing", "show_rendered_prompt_preview", "allow_skip_action", "approval_timeout_seconds", "halt_on_security_denylist_match", "require_approval_when"},
    "retry_policy": {"max_retries", "backoff_strategy", "initial_delay_seconds", "inject_verification_errors", "non_retryable_errors"},
    "timeout_policy": {"default_task_timeout_seconds", "verification_timeout_seconds", "graceful_cancel_seconds", "on_timeout"},
    "task_dependencies": {"source_dir", "include_phases", "validate_dag_before_start", "fail_on_circular_dependency", "fail_on_missing_dependency"},
    "completion_conditions": {"require_all_tasks_completed_or_skipped", "require_independent_verification_pass", "forbid_direct_running_to_completed", "require_audit_approval_record"},
    "failure_handling": {"on_approval_rejected", "on_verification_failure", "on_retries_exhausted", "on_adapter_unavailable", "on_security_violation", "preserve_checkpoint_on_failure"},
}
TOP_SCALARS = {"workflow_id", "workflow_name", "version", "description"}


def parse_workflow_yaml(text: str) -> dict[str, object]:
    """Parse FlowPilot's 3-level snake_case workflow YAML subset via Python stdlib."""
    out: dict[str, object] = {}
    sec: str | None = None
    sub_key: str | None = None
    nested_key: str | None = None

    for raw in text.splitlines():
        line = re.sub(r"\s+#.*$", "", raw) if not raw.strip().startswith("#") else ""
        if not line.strip():
            continue
        indent = len(line) - len(line.lstrip(" "))
        s = line.strip()

        if indent == 0:
            k, v = s.split(":", 1)
            k, v = k.strip(), v.strip().strip('"').strip("'")
            if k in out:
                raise ValueError(f"Duplicate top-level key: {k}")
            if v == "":
                out[k] = {}
                sec = k
                sub_key = None
                nested_key = None
            else:
                out[k] = v
                sec = None
        elif indent == 2 and sec is not None:
            k, v = s.split(":", 1)
            k, v = k.strip(), v.strip()
            sec_dict = out[sec]
            assert isinstance(sec_dict, dict)
            if k in sec_dict:
                raise ValueError(f"Duplicate key: {sec}.{k}")
            if v == "":
                sec_dict[k] = {} if (sec == "approval_policy" and k == "require_approval_when") else []
                sub_key = k
                nested_key = None
            else:
                sub_key = None
                nested_key = None
                sec_dict[k] = (v == "true") if v in ("true", "false") else (int(v) if re.fullmatch(r"\d+", v) else v.strip('"').strip("'"))
        elif indent == 4 and sec is not None and sub_key is not None:
            sec_dict = out[sec]
            assert isinstance(sec_dict, dict)
            target = sec_dict[sub_key]
            if isinstance(target, list) and s.startswith("- "):
                target.append(s[2:].strip().strip('"').strip("'"))
            elif isinstance(target, dict) and ":" in s:
                k, v = s.split(":", 1)
                k, v = k.strip(), v.strip()
                if v != "":
                    raise ValueError(f"Unexpected scalar inside {sec}.{sub_key}: {raw}")
                target[k] = []
                nested_key = k
            else:
                raise ValueError(f"Malformed indent=4 line: {raw}")
        elif indent == 6 and sec is not None and sub_key is not None and nested_key is not None and s.startswith("- "):
            sec_dict = out[sec]
            assert isinstance(sec_dict, dict)
            nested_dict = sec_dict[sub_key]
            assert isinstance(nested_dict, dict)
            nested_dict[nested_key].append(s[2:].strip().strip('"').strip("'"))
        else:
            raise ValueError(f"Unsupported indent/line: {raw}")
    return out


def validate_workflow(workspace: Path) -> list[tuple[str, str, str]]:
    res: list[tuple[str, str, str]] = []
    wf_path = workspace / ".flowpilot" / "workflows" / "evra-design-sequential.yaml"
    if not wf_path.is_file():
        return [("WF-001", "FAIL", f"Missing {wf_path}")]
    res.append(("WF-001", "PASS", f"Found {wf_path.relative_to(workspace)}"))

    try:
        doc = parse_workflow_yaml(wf_path.read_text(encoding="utf-8"))
    except ValueError as exc:
        res.append(("WF-002", "FAIL", f"YAML parse error: {exc}"))
        return res
    res.append(("WF-002", "PASS", "Strict workflow YAML parsed cleanly"))

    expected_top = TOP_SCALARS | set(ALLOWED_SECTIONS.keys())
    if set(doc.keys()) != expected_top:
        res.append(("WF-003", "FAIL", f"Top keys mismatch extra={set(doc.keys()) - expected_top} missing={expected_top - set(doc.keys())}"))
        return res

    es = doc["execution_strategy"]
    ap = doc["approval_policy"]
    td = doc["task_dependencies"]
    fh = doc["failure_handling"]
    assert isinstance(es, dict) and isinstance(ap, dict) and isinstance(td, dict) and isinstance(fh, dict)

    checks = [
        ("WF-004", doc.get("workflow_id") == "WF-EVRA-FIGMA-001", f"workflow_id={doc.get('workflow_id')}"),
        ("WF-005", es.get("type") == "STRICT_SEQUENTIAL_DAG", f"strategy={es.get('type')}"),
        ("WF-006", es.get("max_parallel_tasks") == 1, f"max_parallel_tasks={es.get('max_parallel_tasks')}"),
        ("WF-007", es.get("stop_on_first_unrecovered_failure") is True, f"stop_on_first_unrecovered_failure={es.get('stop_on_first_unrecovered_failure')}"),
        ("WF-008", ap.get("mode") == "RESPECT_TASK_EXECUTION_MODE", f"approval_policy.mode={ap.get('mode')}"),
        ("WF-009", td.get("include_phases") == [f"PHASE-0{i}" for i in range(7)], f"include_phases={td.get('include_phases')}"),
        ("WF-010", "PHASE-05" in ap.get("require_approval_when", {}).get("phase_in", []), f"PHASE-05 approval gate present in require_approval_when"),
        ("WF-011", "CRITICAL" in ap.get("require_approval_when", {}).get("priority_in", []), f"CRITICAL approval gate present"),
        ("WF-012", fh.get("on_retries_exhausted") == "PAUSE_FOR_INTERVENTION" and fh.get("on_approval_rejected") == "PAUSE_FOR_INTERVENTION", f"failure_handling={fh}"),
    ]
    for cid, ok, msg in checks:
        res.append((cid, "PASS" if ok else "FAIL", msg))
    return res


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate EVRA UI sequential workflow YAML")
    parser.add_argument("--workspace", default=".", help="Path to EVRA UI workspace root")
    args = parser.parse_args()
    ws = Path(args.workspace).resolve()
    if not ws.is_dir():
        print(f"[FAIL] Workspace not found: {ws}", file=sys.stderr)
        return 2
    res = validate_workflow(ws)
    failed = 0
    for cid, status, msg in res:
        print(f"[{status}] {cid}: {msg}")
        if status == "FAIL":
            failed += 1
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
