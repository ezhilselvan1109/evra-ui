#!/usr/bin/env python3
"""Deterministic, read-only validator for .flowpilot/project.yaml (Scope 1)."""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

REQUIRED_SECTIONS = {
    "project": {
        "id", "name", "version", "language", "java_version", "build_tool", "primary_doc_language"
    },
    "paths": {
        "docs_dir", "tasks_dir", "workflows_dir", "skills_dir",
        "rules_dir", "templates_dir", "database_file", "logs_dir"
    },
    "defaults": {
        "workflow", "execution_mode", "preferred_adapter", "fallback_adapters",
        "allow_experimental_adapters", "sandbox_enabled",
        "max_prompt_tokens", "task_timeout_seconds", "max_retries"
    },
    "rules": {"active"},
    "verification": {
        "require_independent_verification", "command_allowlist_prefixes", "command_denylist_patterns"
    },
}


def parse_simple_yaml(text: str) -> dict[str, dict[str, object]]:
    """Parse FlowPilot's 2-level snake_case YAML subset using Python stdlib only."""
    data: dict[str, dict[str, object]] = {}
    current_section: str | None = None
    current_list_key: str | None = None

    for raw_line in text.splitlines():
        line = re.sub(r"\s+#.*$", "", raw_line) if not raw_line.strip().startswith("#") else ""
        if not line.strip():
            continue
        indent = len(line) - len(line.lstrip(" "))
        stripped = line.strip()

        if indent == 0 and stripped.endswith(":"):
            sec = stripped[:-1].strip()
            if sec in data:
                raise ValueError(f"Duplicate top-level section: {sec}")
            data[sec] = {}
            current_section = sec
            current_list_key = None
        elif indent == 2 and current_section is not None and not stripped.startswith("- "):
            if ":" not in stripped:
                raise ValueError(f"Malformed mapping entry: {raw_line}")
            k, v = stripped.split(":", 1)
            k = k.strip()
            v = v.strip()
            if k in data[current_section]:
                raise ValueError(f"Duplicate key '{current_section}.{k}'")
            if v == "":
                data[current_section][k] = []
                current_list_key = k
            else:
                current_list_key = None
                if v in ("true", "false"):
                    data[current_section][k] = (v == "true")
                elif re.fullmatch(r"\d+", v):
                    data[current_section][k] = int(v)
                else:
                    data[current_section][k] = v.strip('"').strip("'")
        elif indent >= 4 and current_section is not None and current_list_key is not None and stripped.startswith("- "):
            item = stripped[2:].strip().strip('"').strip("'")
            lst = data[current_section][current_list_key]
            assert isinstance(lst, list)
            lst.append(item)
        else:
            raise ValueError(f"Unsupported YAML structure at line: {raw_line}")
    return data


def validate_project(workspace: Path) -> list[tuple[str, str, str]]:
    results: list[tuple[str, str, str]] = []
    cfg_path = workspace / ".flowpilot" / "project.yaml"
    if not cfg_path.is_file():
        return [("PROJ-001", "FAIL", f"Missing {cfg_path}")]
    results.append(("PROJ-001", "PASS", f"Found {cfg_path.relative_to(workspace)}"))

    try:
        parsed = parse_simple_yaml(cfg_path.read_text(encoding="utf-8"))
    except ValueError as exc:
        results.append(("PROJ-002", "FAIL", f"YAML parse error: {exc}"))
        return results
    results.append(("PROJ-002", "PASS", "Strict YAML subset parsed cleanly"))

    unknown_sections = set(parsed.keys()) - set(REQUIRED_SECTIONS.keys())
    missing_sections = set(REQUIRED_SECTIONS.keys()) - set(parsed.keys())
    if unknown_sections or missing_sections:
        results.append(("PROJ-003", "FAIL", f"Sections mismatch unknown={unknown_sections} missing={missing_sections}"))
        return results

    schema_errs: list[str] = []
    for sec, expected_keys in REQUIRED_SECTIONS.items():
        actual = set(parsed[sec].keys())
        if actual != expected_keys:
            schema_errs.append(f"{sec}: extra={actual - expected_keys} missing={expected_keys - actual}")
        for k in expected_keys & actual:
            val = parsed[sec][k]
            if isinstance(val, str) and not val.strip():
                schema_errs.append(f"{sec}.{k} is blank")
            if isinstance(val, list) and len(val) == 0:
                schema_errs.append(f"{sec}.{k} list is empty")
    if schema_errs:
        results.append(("PROJ-003", "FAIL", "; ".join(schema_errs)))
    else:
        results.append(("PROJ-003", "PASS", "All required sections & fields present with zero unknown properties"))

    proj = parsed["project"]
    paths = parsed["paths"]
    defaults = parsed["defaults"]
    checks = [
        ("PROJ-004", proj.get("id") == "evra-ui-figma-design", f"project.id={proj.get('id')}"),
        ("PROJ-005", paths.get("tasks_dir") == "docs/06-figma-design/tasks", f"paths.tasks_dir={paths.get('tasks_dir')}"),
        ("PROJ-006", defaults.get("preferred_adapter") == "antigravity-cli", f"preferred_adapter={defaults.get('preferred_adapter')}"),
        ("PROJ-007", defaults.get("allow_experimental_adapters") is False, f"allow_experimental_adapters={defaults.get('allow_experimental_adapters')}"),
        ("PROJ-008", defaults.get("sandbox_enabled") is True, f"sandbox_enabled={defaults.get('sandbox_enabled')}"),
    ]
    for cid, ok, detail in checks:
        results.append((cid, "PASS" if ok else "FAIL", detail))

    # Containment and active rules existence checks
    rule_errs: list[str] = []
    for rel in parsed["rules"]["active"]:  # type: ignore[index]
        p = (workspace / rel).resolve()
        if not str(p).startswith(str(workspace.resolve())) or not p.is_file():
            rule_errs.append(str(rel))
    wf_path = (workspace / str(defaults["workflow"])).resolve()
    if not str(wf_path).startswith(str(workspace.resolve())) or not wf_path.is_file():
        rule_errs.append(f"default workflow missing: {defaults['workflow']}")
    results.append(("PROJ-009", "FAIL" if rule_errs else "PASS", f"missing/escaping={rule_errs}" if rule_errs else "All active rules & workflow contained and present"))

    allow = set(parsed["verification"]["command_allowlist_prefixes"])  # type: ignore[index]
    disallowed_shells = allow & {"bash", "sh", "cmd", "pwsh", "powershell", "rm", "git push", "git commit"}
    results.append(("PROJ-010", "FAIL" if disallowed_shells else "PASS", f"allowlist={sorted(allow)}"))
    return results


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate EVRA UI .flowpilot/project.yaml")
    parser.add_argument("--workspace", default=".", help="Path to EVRA UI workspace root")
    args = parser.parse_args()
    ws = Path(args.workspace).resolve()
    if not ws.is_dir():
        print(f"[FAIL] Workspace not found: {ws}", file=sys.stderr)
        return 2
    res = validate_project(ws)
    failed = 0
    for cid, status, msg in res:
        print(f"[{status}] {cid}: {msg}")
        if status == "FAIL":
            failed += 1
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
