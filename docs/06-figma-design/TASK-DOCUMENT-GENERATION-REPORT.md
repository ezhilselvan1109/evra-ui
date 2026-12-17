# EVRA UI — FlowPilot Task Document Generation Report (`TASK-1000`–`TASK-1026`)

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-633` |
| **Title** | EVRA UI — FlowPilot Task Document Generation Report (`TASK-1000`–`TASK-1026`) |
| **Version** | `0.1.0` |
| **Status** | `IN_REVIEW` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Design Systems Architect & FlowPilot Workflow Engineer |
| **Reviewer** | `Ezhil` *(Maintainer Review Gate)* |
| **Purpose** | Document the generation, empirical FlowPilot Java schema/DAG validation, `155`-component coverage verification, structural reconciliations, and Stage 5 (`BLOCKED`) boundary of all `27` sequential FlowPilot task files (`TASK-1000.md`–`TASK-1026.md`) derived from `EVRA-DOC-630`. |
| **Scope** | `docs/06-figma-design/tasks/TASK-1000.md`–`TASK-1026.md`, `EVRA-DOC-554` registry index synchronization, and Stage 5 workspace initialization block (`DEC-FP-001`–`005` open) on branch `dev/figma-design`. |
| **Related Documents** | [03-EVRA-FIGMA-DESIGN-PLAN-AND-TASK-ROADMAP.md](./03-EVRA-FIGMA-DESIGN-PLAN-AND-TASK-ROADMAP.md), [00-EVRA-FIGMA-ANTIGRAVITY-ANALYSIS.md](./00-EVRA-FIGMA-ANTIGRAVITY-ANALYSIS.md), [03-DESIGN-SOURCE-INVENTORY.md](./03-DESIGN-SOURCE-INVENTORY.md), [04-DESIGN-GAP-REGISTER.md](./04-DESIGN-GAP-REGISTER.md), [04-M2-3-UPDATED-DOCUMENT-REGISTRY.md](../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/99-registers/04-M2-3-UPDATED-DOCUMENT-REGISTRY.md) |

## Change History

| Version | Date | Author | Summary of Change | Approval Status |
|---|---|---|---|---|
| `0.1.0` | `2026-12-17` | Principal Design Systems Architect & FlowPilot Workflow Engineer | Authored complete `27`-task FlowPilot generation, schema validation, and coverage verification report (`TASK-1000`–`TASK-1026`); Stage 5 workspace config recorded `BLOCKED` pending `DEC-FP-001`–`005`. | `IN_REVIEW` |

---

## 1. Executive Summary & Governance Boundaries

All `27` FlowPilot design task specifications (`TASK-1000` through `TASK-1026`) defined in [`EVRA-DOC-630`](./03-EVRA-FIGMA-DESIGN-PLAN-AND-TASK-ROADMAP.md) have been authored under `docs/06-figma-design/tasks/` and empirically verified against the compiled FlowPilot `v1.0.1` Java `TaskParser`, `CommandPolicy`, and `TaskGraph` classes in `d:/learning/flowpilot` (without modifying `flowpilot`).

- **Generated Task Documents:** `27` files (`TASK-1000.md`–`TASK-1026.md`), retaining task-level identifiers (`TASK-1000`–`TASK-1026`) rather than consuming `EVRA-DOC` IDs. Only this handover report (`EVRA-DOC-633`) receives an `EVRA-DOC` sequence identifier and `EVRA-DOC-554` index entry.
- **Stage 5 (FlowPilot Workspace Configuration):** **`BLOCKED`** — Maintained strictly absent (no `.flowpilot/` directory created in `d:/learning/evra-ui`) because `DEC-FP-001` through `DEC-FP-005` remain `PENDING_MAINTAINER` in [`EVRA-DOC-632`](./04-DESIGN-GAP-REGISTER.md).
- **Immutable Baselines Preserved:** `0` edits to frozen Phase 03 inventory (`dbf283276b5b3946e3669a4f9c7f7313d4eff2f3`), approved Phase 05 docs (`EVRA-DOC-587`–`624`), `EVRA-ADR-001`–`011`, `v0.3.0` component specs (`EVRA-COMP-001`–`155`), or `d:/learning/flowpilot`.
- **Implementation Boundary (`M05.9`):** **`NOT AUTHORIZED`** — zero runtime TypeScript, React, React Native, CSS, or workspace package code was generated, and `TASK-1026` explicitly locks `M05.9` behind separate Maintainer authorization while preserving `M057-RUN-01`–`04` as `NOT_TESTED`.
- **Git Publication Boundary:** `0` commits and `0` pushes executed; all deliverables remain local uncommitted files on `dev/figma-design`.

---

## 2. Complete `27`-Task Inventory & Dependency DAG

| Task ID | Title | Phase | Dependencies | Mode | Priority | Expected Regular-File Targets (`FileExistsVerifier`) | Link |
|---|---|---|---|---|---|---|---|
| `TASK-1000` | Design Phase Intake and Source Baseline | `PHASE-00` | `[]` | `MANUAL` | `HIGH` | `03-DESIGN-SOURCE-INVENTORY.md`, `04-DESIGN-GAP-REGISTER.md` | [TASK-1000.md](./tasks/phase-00/TASK-1000.md) |
| `TASK-1001` | Design Governance, Naming, and Evidence Contract | `PHASE-00` | `[TASK-1000]` | `MANUAL` | `CRITICAL` | `05-FIGMA-DESIGN-GOVERNANCE.md`, `templates/FIGMA-COMPONENT-EVIDENCE-TEMPLATE.md` | [TASK-1001.md](./tasks/phase-00/TASK-1001.md) |
| `TASK-1002` | Figma Free Account and Workspace Capability Audit | `PHASE-00` | `[TASK-1001]` | `MANUAL` | `HIGH` | `06-FIGMA-FREE-CAPABILITY-AUDIT.md`, `evidence/figma-free-capability-audit/README.md` | [TASK-1002.md](./tasks/phase-00/TASK-1002.md) |
| `TASK-1003` | Design Foundation Specification and Source Reconciliation | `PHASE-01` | `[TASK-1002]` | `MANUAL` | `CRITICAL` | `foundations/01-DESIGN-FOUNDATION-SPECIFICATION.md`, `foundations/02-DESIGN-FOUNDATION-TRACEABILITY.csv` | [TASK-1003.md](./tasks/phase-01/TASK-1003.md) |
| `TASK-1004` | Generate Foundation Reference Assets | `PHASE-01` | `[TASK-1003]` | `AUTOMATIC` | `HIGH` | `assets/foundations/README.md`, `foundations/03-FOUNDATION-ASSET-MANIFEST.json` | [TASK-1004.md](./tasks/phase-01/TASK-1004.md) |
| `TASK-1005` | Manual Figma Foundations Construction and Evidence | `PHASE-01` | `[TASK-1004]` | `MANUAL` | `CRITICAL` | `evidence/foundations/FOUNDATIONS-REVIEW.md` | [TASK-1005.md](./tasks/phase-01/TASK-1005.md) |
| `TASK-1006` | Pilot Component Design Specifications | `PHASE-02` | `[TASK-1005]` | `AUTOMATIC` | `HIGH` | `components/pilot/README.md`, `evidence/pilot/README.md` | [TASK-1006.md](./tasks/phase-02/TASK-1006.md) |
| `TASK-1007` | Pilot Figma Native Component Construction | `PHASE-02` | `[TASK-1006]` | `MANUAL` | `CRITICAL` | `evidence/pilot/PILOT-COMPONENT-REVIEW.md` | [TASK-1007.md](./tasks/phase-02/TASK-1007.md) |
| `TASK-1008` | Pilot Design QA and Reusable Conventions Lock | `PHASE-02` | `[TASK-1007]` | `MANUAL` | `CRITICAL` | `qa/01-PILOT-DESIGN-QA-REPORT.md`, `05-FIGMA-DESIGN-GOVERNANCE.md` | [TASK-1008.md](./tasks/phase-02/TASK-1008.md) |
| `TASK-1009` | Domain 01 — Foundation Component Design (`18` comps) | `PHASE-03` | `[TASK-1008]` | `HYBRID` | `HIGH` | `components/01-foundation/README.md`, `evidence/01-foundation/REVIEW.md` | [TASK-1009.md](./tasks/phase-03/TASK-1009.md) |
| `TASK-1010` | Domain 02 — Forms Component Design (`34` comps) | `PHASE-03` | `[TASK-1009]` | `HYBRID` | `HIGH` | `components/02-forms/README.md`, `evidence/02-forms/REVIEW.md` | [TASK-1010.md](./tasks/phase-03/TASK-1010.md) |
| `TASK-1011` | Domain 03 — Navigation Component Design (`11` comps) | `PHASE-03` | `[TASK-1010]` | `HYBRID` | `HIGH` | `components/03-navigation/README.md`, `evidence/03-navigation/REVIEW.md` | [TASK-1011.md](./tasks/phase-03/TASK-1011.md) |
| `TASK-1012` | Domain 04 — Data Display Component Design (`24` comps) | `PHASE-03` | `[TASK-1011]` | `HYBRID` | `HIGH` | `components/04-data-display/README.md`, `evidence/04-data-display/REVIEW.md` | [TASK-1012.md](./tasks/phase-03/TASK-1012.md) |
| `TASK-1013` | Domain 05 — Feedback Component Design (`14` comps) | `PHASE-03` | `[TASK-1012]` | `HYBRID` | `HIGH` | `components/05-feedback/README.md`, `evidence/05-feedback/REVIEW.md` | [TASK-1013.md](./tasks/phase-03/TASK-1013.md) |
| `TASK-1014` | Domain 06 — Advanced Layout Component Design (`13` comps) | `PHASE-03` | `[TASK-1013]` | `HYBRID` | `HIGH` | `components/06-advanced-layout/README.md`, `evidence/06-advanced-layout/REVIEW.md` | [TASK-1014.md](./tasks/phase-03/TASK-1014.md) |
| `TASK-1015` | Domain 07 — Specialized Component Design (`18` comps) | `PHASE-03` | `[TASK-1014]` | `HYBRID` | `HIGH` | `components/07-specialized/README.md`, `evidence/07-specialized/REVIEW.md` | [TASK-1015.md](./tasks/phase-03/TASK-1015.md) |
| `TASK-1016` | Domain 08 — Infrastructure Component Design (`23` comps) | `PHASE-03` | `[TASK-1015]` | `HYBRID` | `HIGH` | `components/08-infrastructure/README.md`, `evidence/08-infrastructure/REVIEW.md` | [TASK-1016.md](./tasks/phase-03/TASK-1016.md) |
| `TASK-1017` | 155-Component Completeness and Cross-Domain Audit | `PHASE-03` | `[TASK-1016]` | `MANUAL` | `CRITICAL` | `qa/02-155-COMPONENT-COVERAGE-REPORT.md`, `traceability/155-COMPONENT-DESIGN-TRACEABILITY.csv` | [TASK-1017.md](./tasks/phase-03/TASK-1017.md) |
| `TASK-1018` | Web Platform Adaptations (`155` Web-applicable) | `PHASE-04` | `[TASK-1017]` | `HYBRID` | `HIGH` | `platform/01-WEB-ADAPTATIONS.md`, `evidence/platform/web/REVIEW.md` | [TASK-1018.md](./tasks/phase-04/TASK-1018.md) |
| `TASK-1019` | React Native Platform Adaptations (`151` Native + `4` N/A) | `PHASE-04` | `[TASK-1018]` | `HYBRID` | `HIGH` | `platform/02-REACT-NATIVE-ADAPTATIONS.md`, `evidence/platform/native/REVIEW.md` | [TASK-1019.md](./tasks/phase-04/TASK-1019.md) |
| `TASK-1020` | Application Patterns and Composition Templates | `PHASE-05` | `[TASK-1019]` | `HYBRID` | `MEDIUM` | `patterns/README.md`, `evidence/patterns/REVIEW.md` | [TASK-1020.md](./tasks/phase-05/TASK-1020.md) |
| `TASK-1021` | Interactive Prototype Flows | `PHASE-05` | `[TASK-1020]` | `MANUAL` | `HIGH` | `prototypes/PROTOTYPE-INDEX.md`, `evidence/prototypes/REVIEW.md` | [TASK-1021.md](./tasks/phase-05/TASK-1021.md) |
| `TASK-1022` | Accessibility and Visual Consistency Audit | `PHASE-06` | `[TASK-1021]` | `MANUAL` | `CRITICAL` | `qa/03-ACCESSIBILITY-AND-VISUAL-CONSISTENCY-AUDIT.md`, `qa/04-DESIGN-DEFECT-REGISTER.md` | [TASK-1022.md](./tasks/phase-06/TASK-1022.md) |
| `TASK-1023` | Figma Evidence and Design Artifact Audit | `PHASE-06` | `[TASK-1022]` | `AUTOMATIC` | `HIGH` | `qa/05-DESIGN-EVIDENCE-VERIFICATION-REPORT.md`, `assets/ASSET-MANIFEST.json` | [TASK-1023.md](./tasks/phase-06/TASK-1023.md) |
| `TASK-1024` | Final Design Documentation Reconciliation | `PHASE-06` | `[TASK-1023]` | `MANUAL` | `HIGH` | `06-DESIGN-DELIVERABLE-REGISTER.md`, `qa/06-DESIGN-CLOSURE-READINESS-REPORT.md` | [TASK-1024.md](./tasks/phase-06/TASK-1024.md) |
| `TASK-1025` | Maintainer Design Review and Approval Gate | `PHASE-06` | `[TASK-1024]` | `MANUAL` | `CRITICAL` | `07-MAINTAINER-DESIGN-APPROVAL-RECORD.md` | [TASK-1025.md](./tasks/phase-06/TASK-1025.md) |
| `TASK-1026` | Design Phase Closure and Implementation Handover Boundary | `PHASE-06` | `[TASK-1025]` | `MANUAL` | `CRITICAL` | `08-DESIGN-PHASE-CLOSURE-REPORT.md` | [TASK-1026.md](./tasks/phase-06/TASK-1026.md) |

---

## 3. Structural Reconciliations & Recorded Discrepancies

1. **`TASK-1017` Phase Placement (`PHASE-03` vs. Prompt Summary):** The execution prompt summary grouped `TASK-1017` under `PHASE-04`, whereas [`EVRA-DOC-630`](./03-EVRA-FIGMA-DESIGN-PLAN-AND-TASK-ROADMAP.md) authoritatively defines `TASK-1017` (`155-Component Completeness and Cross-Domain Audit`) as the closing gate of **`PHASE-03`** ahead of `PHASE-04` (`TASK-1018` Web & `TASK-1019` React Native). Per prompt governance (*roadmap takes precedence*), `TASK-1017.md` carries `phase: PHASE-03`.
2. **Pilot Component Count (`8` vs. Historical `5`):** `TASK-1006`–`TASK-1008` standardize on all `8` Pilot components from `EVRA-DOC-630` (`EVRA-COMP-001 Box`, `011 Button`, `025 Input`, `039 Select`, `077 Table`, `096 Dialog`, `115 Calendar`, `137 Portal`), preserving `EVRA-DOC-627`'s historical `5`-component subset note inside `EVRA-DOC-632`.
3. **Directory Outputs Normalized to Regular Files (`FileExistsVerifier` Compatibility):** In `d:/learning/flowpilot`, `FileExistsVerifier.java` checks `Files.isRegularFile(...)` rather than directories ending in `/`. Whenever `EVRA-DOC-630` specified a directory target (e.g., `components/01-foundation/`, `evidence/pilot/`, `assets/foundations/`), each task document retains the directory context in `# Scope` and binds regular marker/review files (`README.md` / `REVIEW.md` / manifest `.json`) under `# Expected Files`.
4. **Domain `08` Infrastructure Non-Visual Tally (`EVRA-DOC-599` vs. `EVRA-DOC-630`):** In `EVRA-DOC-599` / `EVRA-DOC-607`, `20` of `23` Domain `08` entries map as `Non-visual / Logic` primary surface (`3` surface-bearing entries: `FocusTrap 139`, `SkipLink 146`, `ErrorBoundary 148`), while `EVRA-DOC-630` characterizes Domain `08` as `19` non-visual utilities + `4` mixed utilities. Both classifications are explicitly cross-referenced in [`TASK-1016.md`](./tasks/phase-03/TASK-1016.md), alongside `WEB_ONLY` exclusions (`SkipLink 146`, `ClientOnly 149`, `ThemeInitScript 151`).
5. **Prefix Collision (`06-`):** Both `TASK-1002` (`06-FIGMA-FREE-CAPABILITY-AUDIT.md`) and `TASK-1024` (`06-DESIGN-DELIVERABLE-REGISTER.md`) retain their `EVRA-DOC-630` filenames without silent renaming, matching open gap tracking in `EVRA-DOC-632`.
6. **Flat Authoring Path vs. FlowPilot Runtime `phase-XX/` Subdirectories:** Per Section 4/12 authoring rules, all `27` files live at `docs/06-figma-design/tasks/TASK-1000.md`–`TASK-1026.md`. Because `TaskManager.java` in `flowpilot` scans `<tasks_dir>/phase-XX/TASK-*.md` at runtime, activating FlowPilot after `DEC-FP-005` approval will require either copying/sym-linking into `phase-00/`..`phase-06/` folders or setting the approved FlowPilot task-loader path explicitly.

### Stage 5 Workspace Mapping Plan (`BLOCKED` until `DEC-FP-001`–`005` Approved)

| FlowPilot Subdir (post-`DEC-FP-005`) | Mapped Task Files |
|---|---|
| `phase-00/` | `TASK-1000.md`, `TASK-1001.md`, `TASK-1002.md` |
| `phase-01/` | `TASK-1003.md`, `TASK-1004.md`, `TASK-1005.md` |
| `phase-02/` | `TASK-1006.md`, `TASK-1007.md`, `TASK-1008.md` |
| `phase-03/` | `TASK-1009.md`, `TASK-1010.md`, `TASK-1011.md`, `TASK-1012.md`, `TASK-1013.md`, `TASK-1014.md`, `TASK-1015.md`, `TASK-1016.md`, `TASK-1017.md` |
| `phase-04/` | `TASK-1018.md`, `TASK-1019.md` |
| `phase-05/` | `TASK-1020.md`, `TASK-1021.md` |
| `phase-06/` | `TASK-1022.md`, `TASK-1023.md`, `TASK-1024.md`, `TASK-1025.md`, `TASK-1026.md` |

---

## 4. `20`-Check Empirical Validation Matrix

| Check # | Verification Criterion | Method / Command Executed | Measured Outcome | Status |
|---|---|---|---|---|
| `01` | Exactly `27` task files exist (`TASK-1000.md`–`TASK-1026.md`) | `Get-ChildItem ...` + `audit_27_tasks.py` | `27` unique sequential files (`TASK-1000`–`TASK-1026`) | `PASS` |
| `02` | Unique YAML `id` per file matching FlowPilot `TaskId` regex (`TASK-\d{3,4}`) | `ValidateFlowpilotTask` (`TaskParser.parseFile` on all `27`) | `27/27` parsed without exception | `PASS` |
| `03` | Exact `9`-key FlowPilot YAML frontmatter (`FAIL_ON_UNKNOWN_PROPERTIES`) | `TaskParser.parseFile` + Python YAML key check | `yaml_failures: []` (`27/27` exact `9` keys) | `PASS` |
| `04` | All mandatory Markdown headings present (`# Objective`..`# Next Task`) | `ValidateFlowpilotTask` metadata key check + Python check | `section_failures: []` (`0` blank/missing headings) | `PASS` |
| `05` | `# Technical Requirements` non-empty (overrides Java/Maven fallback) | `ValidateFlowpilotTask` `technical_requirements` guard | `27/27` non-empty TypeScript/React/RN/Figma rules | `PASS` |
| `06` | `TaskGraph` DAG valid, `0` cycles, `0` missing dependencies | `TaskGraph.of(tasks)` across all `27` files | `tasks=27, topologicalOrder=27` (`phases=[PHASE-00..PHASE-06]`) | `PASS` |
| `07` | Linear dependency & `# Next Task` chain integrity (`TASK-1000` -> `END`) | `audit_27_tasks.py` chain + YAML dependency verification | `TASK-1000` `[]` -> ... -> `TASK-1026` -> `END` | `PASS` |
| `08` | `# Expected Files` strict `- \`path\`` bullets, regular files (`0` trailing `/`) | `audit_27_tasks.py` + `TaskParser.parseFile` | `dir_expected_failures: []` | `PASS` |
| `09` | `# Verification Commands` compatible with `CommandPolicy.defaults()` (`0` banned metacharacters) | `CommandPolicy.validateAndTokenize` across all `27` tasks | `0` policy violations; `cmd_failures: []` | `PASS` |
| `10` | `155` unique canonical components covered across `TASK-1009`–`TASK-1016` | `audit_27_tasks.py` vs. `comp_155.json` (`EVRA-DOC-599`) | `18+34+11+24+14+13+18+23 = 155` (`100%` unique) | `PASS` |
| `11` | Authoritative `8` Pilot IDs (`001, 011, 025, 039, 077, 096, 115, 137`) covered | `audit_27_tasks.py` on `TASK-1006`, `1007`, `1008` | All `8` Pilot IDs verified in all `3` Pilot tasks | `PASS` |
| `12` | All `4` `WEB_ONLY` exclusions (`120, 146, 149, 151`) handled consistently | `audit_27_tasks.py` on `TASK-1015, 1016, 1018, 1019` | Web included (`155`); Native excluded (`151` + `4` N/A) | `PASS` |
| `13` | `TASK-1017` phase reconciled to `PHASE-03` per `EVRA-DOC-630` | `audit_27_tasks.py` + `TaskParser` check | `phase: PHASE-03` verified; discrepancy recorded | `PASS` |
| `14` | Zero broken existing repository source links across all `27` `Context` tables | `audit_27_tasks.py` filesystem existence check | `source_link_failures: []` | `PASS` |
| `15` | `.flowpilot/` workspace configuration NOT created (Stage 5 gate respected) | Filesystem check `Test-Path .flowpilot` | `flowpilot_dir_exists: False` (`Stage 5 = BLOCKED`) | `BLOCKED` |
| `16` | Runtime `M057-RUN-01`–`04` preserved `NOT_TESTED` & `M05.9` `NOT AUTHORIZED` | `audit_27_tasks.py` check on `TASK-1022` & `TASK-1026` | Both explicit guardrails verified present | `PASS` |
| `17` | Frozen Phase 03 (`dbf28327`) & `v0.3.0` / Phase 05 approved docs untouched | `git diff --name-only dbf28327...` & `git status --short` | Verified `0` unauthorized modifications | `PASS` |
| `18` | `flowpilot` Java repository (`d:/learning/flowpilot`) untouched | `git -C d:/learning/flowpilot status --short` | Clean (`0` modified or untracked files) | `PASS` |
| `19` | Zero runtime code or Figma task execution performed; zero Git commits/pushes | `git log -1 --oneline` + `git status --short` | Local HEAD unchanged (`ae2218a`); only local docs touched | `PASS` |
| `20` | Downstream proposed verification scripts inside `# Verification Commands` (`scripts/verify_*.py`) | Repository inspection | Referenced by task specifications for future execution; scripts not yet authored in `evra-ui` | `NOT_RUN` |

---

## 5. Pending Maintainer Decisions & Next Handover Boundary

The following prerequisite governance items from [`EVRA-DOC-632`](./04-DESIGN-GAP-REGISTER.md) must be ruled on explicitly by Maintainer `Ezhil` before initializing `.flowpilot/` (`Stage 5`) or executing [`TASK-1001.md`](./tasks/phase-00/TASK-1001.md):

- **`DEC-FP-001`–`DEC-FP-005` (`PENDING_MAINTAINER`):** FlowPilot project ID, Antigravity runner adapter & `--workspace` flags, sequential concurrency confirmation (`max_parallel_tasks: 1`), `CommandPolicy` verification command allowlist approval, and `.flowpilot/tasks/phase-XX/` layout activation.
- **Next Authorized Step Options:** Maintainer approval of this `27`-task specification set + `EVRA-DOC-633`, followed by explicit Stage 5 `.flowpilot/` authorization or `TASK-1001` kickoff.
