# EVRA UI — FlowPilot Decision Readiness Report

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-635` |
| **Title** | EVRA UI — FlowPilot Decision Readiness Report |
| **Version** | `0.1.0` |
| **Status** | `IN_REVIEW` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Software Architect & Senior Repository Automation Engineer |
| **Reviewer** | `Ezhil` *(Maintainer Decision Gate)* |
| **Purpose** | Consolidate verified FlowPilot v1.0.1 CLI inspection, workspace/runner/command-policy/validator designs, Section 11 decision-package validation results, unresolved questions, and exact next Maintainer actions ahead of `DEC-FP-001`–`005` rulings. |
| **Scope** | Branch `dev/figma-design` in `ezhilselvan1109/evra-ui`; external orchestrator `ezhilselvan1109/flowpilot` (`dev`, unmodified); pre-initialization decision preparation only. |
| **Related Documents** | [05-FLOWPILOT-MAINTAINER-DECISION-PACKAGE.md](./05-FLOWPILOT-MAINTAINER-DECISION-PACKAGE.md), [TASK-DOCUMENT-GENERATION-REPORT.md](./TASK-DOCUMENT-GENERATION-REPORT.md), [04-DESIGN-GAP-REGISTER.md](./04-DESIGN-GAP-REGISTER.md), [03-EVRA-FIGMA-DESIGN-PLAN-AND-TASK-ROADMAP.md](./03-EVRA-FIGMA-DESIGN-PLAN-AND-TASK-ROADMAP.md), [00-EVRA-FIGMA-ANTIGRAVITY-ANALYSIS.md](./00-EVRA-FIGMA-ANTIGRAVITY-ANALYSIS.md), [04-M2-3-UPDATED-DOCUMENT-REGISTRY.md](../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/99-registers/04-M2-3-UPDATED-DOCUMENT-REGISTRY.md) |

## Change History

| Version | Date | Author | Summary of Change | Approval Status |
|---|---|---|---|---|
| `0.1.0` | `2026-12-17` | Principal Software Architect & Senior Repository Automation Engineer | Authored FlowPilot Decision Readiness Report pairing with `EVRA-DOC-634`; verified zero protected-baseline edits, zero `.flowpilot/` or script creation, and zero unauthorized executions. | `IN_REVIEW` |

---

## 1. Repository & Working-Tree Summary

- **Repository:** `ezhilselvan1109/evra-ui` (`d:/learning/evra-ui`)
- **Branch:** `dev/figma-design`
- **Starting `HEAD` / Ending `HEAD`:** Unchanged at commit `f6c30d92a60220c58866a82c5c4430e783e5a6e5` (*`feat: add figma design task documentation and workflow specifications`*).
- **External Orchestrator Repository:** `ezhilselvan1109/flowpilot` (`d:/learning/flowpilot`, branch `dev`) — completely untouched (`0` modified or untracked files).
- **Working-Tree State in `evra-ui` (Local & Uncommitted):**
  - Modified: `docs/03-component-catalogue/phase-m2-component-specifications/03-component-specifications/99-registers/04-M2-3-UPDATED-DOCUMENT-REGISTRY.md` (`EVRA-DOC-554`, `v1.8.2` indexing `EVRA-DOC-634` and `EVRA-DOC-635`)
  - Untracked: `docs/06-figma-design/05-FLOWPILOT-MAINTAINER-DECISION-PACKAGE.md` (`EVRA-DOC-634`) and `docs/06-figma-design/FLOWPILOT-DECISION-READINESS-REPORT.md` (`EVRA-DOC-635`). (`docs/06-figma-design/tasks/TASK-1000.md`–`TASK-1026.md`, `EVRA-DOC-633`, and `EVRA-DOC-554` `v1.8.1` are already committed at `HEAD` `f6c30d9`.)
- **Decision Package Path:** [05-FLOWPILOT-MAINTAINER-DECISION-PACKAGE.md](./05-FLOWPILOT-MAINTAINER-DECISION-PACKAGE.md) (`EVRA-DOC-634`).

---

## 2. Five Decision Summaries & Recommended Rulings

| Decision ID | Summary | Recommended Option | Current Status |
|---|---|---|---|
| **`DEC-FP-001`** | Retain `TASK-1000`–`TASK-1026` and `PHASE-00`–`PHASE-06` (`EVRA-DOC-630` roadmap & `TaskId.java` `TASK-\d{3,4}` compliant) | **Option A — Retain** | `PENDING_MAINTAINER` |
| **`DEC-FP-002`** | Approve `13 MANUAL / 11 HYBRID / 3 AUTOMATIC` execution-mode distribution across `TASK-1000`–`1026` under `RESPECT_TASK_EXECUTION_MODE` | **Option A — Approve Matrix** *(optionally add `PHASE-05` to `require_approval_when` if desired)* | `PENDING_MAINTAINER` |
| **`DEC-FP-003`** | Visual evidence storage policy: Git-tracked `.png`/`.svg`/manifests/checklists vs. Git LFS vs. all external | **Option A — Commit `.png`/`.svg`/`.md`, keep `.fig` external** | `PENDING_MAINTAINER` |
| **`DEC-FP-004`** | Pilot component cohort (`8` anchors `001, 011, 025, 039, 077, 096, 115, 137` per `EVRA-DOC-630` vs. historical `5` in `EVRA-DOC-627`) | **Option A — `8`-Component Pilot** *(historical `5` preserved untouched)* | `PENDING_MAINTAINER` |
| **`DEC-FP-005`** | Scoped authorization: Scopes `1`–`4` (`.flowpilot/`, workflow YAML, `phase-XX/` layout, `scripts/verify_*.py`), Scope `5` (`TASK-1001`), Scope `6` (`TASK-1002`+) | **Staged Scopes `1`–`4` post-`001`–`004`; keep Scope `5` (`TASK-1001`) & `6` gated** | `PENDING_MAINTAINER` |

---

## 3. FlowPilot CLI Version & Verified Runtime Capabilities

Inspected directly against `d:/learning/flowpilot/bin/flowpilot.cmd` and Java source modules in `flowpilot-*`:
- **Installed CLI Version:** `flowpilot 1.0.1` (`--version`, `--help`, `init`, `validate`, `plan`, `status`, `run`, `approve`, `pause`, `resume`, `stop`, `verify`, `report`).
- **Task & Phase Parsing (`TaskId.java:12`, `TaskParser.java`, `TaskGraph.java`):** Enforces `TASK-\d{3,4}`, `PHASE-\d+` sorting, strict 9-key YAML frontmatter (`FAIL_ON_UNKNOWN_PROPERTIES`), and non-empty `# Technical Requirements` (avoids Java 21/Maven prompt fallback in `PromptContextAssembler.java:61`).
- **Configuration Strictness (`ProjectConfig.java:447-550`, `ProjectManager.java:53-55`):** Strict `SNAKE_CASE` + `FAIL_ON_UNKNOWN_PROPERTIES = true`; ALL `7` `project.*` keys (`id`, `name`, `version`, `language`, `java_version`, `build_tool`, `primary_doc_language`) are non-blank required; all `paths.*` and `rules.active[]` must pass segment-by-segment containment inside `workspaceRoot`.
- **Sequential Workflow Schema (`WorkflowParser.java`, `WorkflowValidator.java`):** Supports `STRICT_SEQUENTIAL_DAG` with `max_parallel_tasks: 1`, `RESPECT_TASK_EXECUTION_MODE`, `validate_dag_before_start: true`, retry & timeout policies, and `PAUSE_FOR_INTERVENTION` escalation. Note `ApprovalManager.java:285` pauses `HYBRID` tasks of priority `HIGH`/`CRITICAL` for approval unless overridden via `auto_approve_when`.
- **Verifier Constraints (`FileExistsVerifier.java:135`, `CommandPolicy.java:17-32`):** Rejects trailing-slash directories in `# Expected Files`; enforces allowlist prefix matching + forbids `[|;&`<>]` and `$(` in `# Verification Commands`; `PHASE-00` forbids `.java` expected files (`L44`).

---

## 4. Proposed Configurations, Task Mapping, Runner & Validators (Pre-Approval Summary)

Full YAML/schema blocks and design tables reside in [`EVRA-DOC-634`](./05-FLOWPILOT-MAINTAINER-DECISION-PACKAGE.md) (Sections `6`–`8`):
- **Proposed Workspace Config (`Scope 1 & 2`):** `.flowpilot/project.yaml` (`project.id: evra-ui-figma-design`, `language: typescript`, `java_version: "21"`, `build_tool: pnpm-turborepo`, `preferred_adapter: antigravity-cli`, `allow_experimental_adapters: false`, `sandbox_enabled: true`) + `.flowpilot/workflows/evra-design-sequential.yaml` (`WF-EVRA-FIGMA-001`, `STRICT_SEQUENTIAL_DAG`, `max_parallel_tasks: 1`, `RESPECT_TASK_EXECUTION_MODE`).
- **Proposed Task Loader Mapping (`Scope 3` — Blocking Discovery Constraint):** `TaskManager.java:201-265` **requires** `<paths.tasks_dir>/phase-XX/TASK-*.md` and **rejects cross-root symlinks** (`Path escapes tasks root via symlink`). Maintainer must select during `DEC-FP-005` Scope 3 approval:
  - **Option 6A *(Recommended Single Source of Truth)*:** Point `paths.tasks_dir: docs/06-figma-design/tasks` and organize the 27 canonical files into `phase-00/`..`phase-06/` subdirectories directly inside `docs/06-figma-design/tasks/`.
  - **Option 6B *(Flat Canonical + Derived Copies)*:** Keep flat `docs/06-figma-design/tasks/TASK-1000.md`–`1026.md` intact, set `paths.tasks_dir: .flowpilot/tasks`, copy into `.flowpilot/tasks/phase-00/`..`phase-06/`, and enforce SHA-256 sync parity before execution.
- **Proposed Runner Config:** `AntigravityCliAdapter` invoking local `agy.exe 1.5.32` with `--output-format stream-json --disable-slash-commands --sandbox --add-dir d:\learning\evra-ui --print-timeout <N>s --print=...`, staging multiline/`>8192`-char prompts automatically via `.flowpilot/tmp-prompts/prompt-<id>.md`. Experimental UI automation remains disabled.
- **Proposed Command Policy:** Narrow prefix allowlist (`python`, `git status`, `git diff`) + explicit `git commit` / `git push` additions to `command_denylist_patterns` + `CommandPolicy` metacharacter guards.
- **Verification Script Plan (`Scope 4`):** Covers all 8 validators in Section 8 (`verify_figma_plan.py`, `verify_design_assets.py`, `verify_design_evidence.py`, `verify_component_design_specs.py`, `verify_component_domain.py`, `verify_component_inventory.py`, `verify_platform_design.py`, `verify_design_patterns.py`) plus compatibility entrypoints (`verify_foundation_spec.py`, `verify_assets.py`, `verify_figma_evidence.py`, `verify_pilot_specs.py`, `verify_domain_design.py`, `verify_155_coverage.py`, `verify_platform_adaptations.py`) backed by one shared stdlib core (`_evra_common.py`). **Zero scripts created yet.**

---

## 5. Section 11 Decision-Package Validation Results

| # | Validation Criterion | Evidence / Check Run | Result |
|---|---|---|---|
| `01` | All 5 decision IDs (`DEC-FP-001`–`005`) present in `EVRA-DOC-634` | Section 4 & Section 10 check | `PASS` |
| `02` | Decision topics match `EVRA-DOC-632` verbatim | Cross-checked against `04-DESIGN-GAP-REGISTER.md` Sec. 3 | `PASS` |
| `03` | Every recommendation backed by inspected code/doc evidence | Direct references to `TaskId`, `ProjectConfig`, `WorkflowParser`, `TaskManager`, `ApprovalManager`, `CommandPolicy`, `AntigravityCliAdapter` | `PASS` |
| `04` | No decision marked `APPROVED` without Maintainer ruling | All 5 decisions + 6 Scopes strictly `PENDING_MAINTAINER` | `PASS` |
| `05` | Every proposed YAML key supported by FlowPilot v1.0.1 Java parsers | Verified key-by-key against `ProjectConfig.java` & `WorkflowParser.java` | `PASS` |
| `06` | All cited source paths & task links exist on disk | Verified programmatically via Python check across `EVRA-DOC-634` & `635` | `PASS` |
| `07` | All `TASK-1000`–`1026` references & execution-mode matrix (`13/11/3`) match disk | Python cross-check against `docs/06-figma-design/tasks/TASK-*.md` | `PASS` |
| `08` | Protected baselines untouched (`dbf28327`, Phase 05, `v0.3.0` specs, `ADR-001`–`011`, `M057-RUN-01`–`04`, `flowpilot`) | `git status --short` & diff check across both repos | `PASS` |
| `09` | `.flowpilot/` directory NOT created | `Test-Path d:/learning/evra-ui/.flowpilot == False` | `PASS` |
| `10` | Verification scripts (`scripts/verify_*.py`) NOT created | `Test-Path d:/learning/evra-ui/scripts == False` | `PASS` |
| `11` | `TASK-1001`+ NOT executed; FlowPilot not invoked (`run`) | `.flowpilot/state.db` absent; `flowpilot --version`/`--help` only | `PASS` |
| `12` | Zero Git commits or pushes performed | Local `HEAD` unchanged; all artifacts remain local uncommitted | `PASS` |
| `13` | `scripts/verify_*.py` runtime execution | Deferred behind `DEC-FP-005` Scope 4 authorization | `NOT_RUN` |
| `14` | `.flowpilot/` workspace initialization & `flowpilot validate` dry run | Withheld pending `DEC-FP-001`–`005` Maintainer rulings | `BLOCKED` |

---

## 6. Unresolved Questions & Exact Next Maintainer Actions

### Unresolved Questions Preserved Open
1. **Task Directory Layout Choice (`DEC-FP-005` Scope 3):** Confirm **Option 6A** (single source inside `docs/06-figma-design/tasks/phase-00/`..`phase-06/`, updating `EVRA-DOC-633` links once) vs. **Option 6B** (flat `docs/06-figma-design/tasks/` + SHA-synced copies in `.flowpilot/tasks/phase-XX/`).
2. **`TASK-1020` Approval Pause Preference (`DEC-FP-002`):** Because `TASK-1020` has `priority: MEDIUM` and `execution_mode: HYBRID`, default `ApprovalManager` auto-approves start unless `PHASE-05` is added to `require_approval_when`. Confirm whether `TASK-1020` start should also require manual approval.
3. **Filename Numbering Collisions (`05-` and `06-`):** Confirm whether `TASK-1001`'s planned governance doc (`05-FIGMA-DESIGN-GOVERNANCE.md`) should use `09-FIGMA-DESIGN-GOVERNANCE.md` to avoid sharing `05-` with `EVRA-DOC-634`.
4. **Live Figma Starter Limits (`GAP-DES-009`):** Remains **`UNVERIFIED`** until Maintainer executes live Starter audit during `TASK-1002`.

### Exact Next Maintainer Actions
1. Review [`EVRA-DOC-634`](./05-FLOWPILOT-MAINTAINER-DECISION-PACKAGE.md) and [`EVRA-DOC-633`](./TASK-DOCUMENT-GENERATION-REPORT.md).
2. Issue explicit Maintainer rulings on **`DEC-FP-001`**, **`DEC-FP-002`**, **`DEC-FP-003`**, **`DEC-FP-004`**, and **`DEC-FP-005`** (specifying Scopes `1`–`4` vs. `5`/`6`, plus Option `6A` vs. `6B`).
3. Separately authorize:
   - Git commit/push when ready to snapshot the decision-ready package on `dev/figma-design`, AND
   - FlowPilot workspace initialization + `scripts/verify_*.py` creation (`Scopes 1–4`), followed by `flowpilot validate` / `flowpilot plan` inspection before starting `TASK-1001`.
