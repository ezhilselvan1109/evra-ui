# EVRA UI — FlowPilot Governance Maintainer Decision Package (`DEC-FP-001`–`DEC-FP-005`)

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-634` |
| **Title** | EVRA UI — FlowPilot Governance Maintainer Decision Package (`DEC-FP-001`–`DEC-FP-005`) |
| **Version** | `0.3.0` |
| **Status** | `IN_REVIEW` *(Maintainer rulings `DEC-FP-001`–`005` recorded; **`DEC-FP-006`** Figma-Free Local Visual UI/UX Workbench transition recorded from `2026-12-18` Maintainer direction)* |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-18` |
| **Owner** | Principal Software Architect & FlowPilot Workflow Architect |
| **Reviewer** | `Ezhil` *(Maintainer Decision Gate)* |
| **Purpose** | Present complete evidence-backed analyses, alternatives, risks, FlowPilot v1.0.1 configuration schemas, verification script designs, and blank Maintainer completion fields for pending governance decisions `DEC-FP-001` through `DEC-FP-005`. |
| **Scope** | Branch `dev/figma-design` in `ezhilselvan1109/evra-ui` (`EVRA-DOC-627`–`633` + `TASK-1000`–`1026`), external orchestrator `ezhilselvan1109/flowpilot` (`dev`, `1.0.1`), and Antigravity CLI (`agy.exe 1.5.32`). Authorizes decision preparation only; creates `.flowpilot/` or scripts ONLY after explicit Maintainer rulings. |
| **Related Documents** | [00-EVRA-FIGMA-ANTIGRAVITY-ANALYSIS.md](./00-EVRA-FIGMA-ANTIGRAVITY-ANALYSIS.md), [03-EVRA-FIGMA-DESIGN-PLAN-AND-TASK-ROADMAP.md](./03-EVRA-FIGMA-DESIGN-PLAN-AND-TASK-ROADMAP.md), [03-DESIGN-SOURCE-INVENTORY.md](./03-DESIGN-SOURCE-INVENTORY.md), [04-DESIGN-GAP-REGISTER.md](./04-DESIGN-GAP-REGISTER.md), [TASK-DOCUMENT-GENERATION-REPORT.md](./TASK-DOCUMENT-GENERATION-REPORT.md), [FLOWPILOT-DECISION-READINESS-REPORT.md](./FLOWPILOT-DECISION-READINESS-REPORT.md) |

## Change History

| Version | Date | Author | Summary of Change | Approval Status |
|---|---|---|---|---|
| `0.1.0` | `2026-12-17` | Principal Software Architect & FlowPilot Workflow Architect | Authored decision-ready Maintainer package for `DEC-FP-001`–`DEC-FP-005` based on live inspection of `flowpilot 1.0.1`, `agy 1.5.32`, `EVRA-DOC-627`–`633`, and all `27` generated tasks (`TASK-1000`–`1026`); all rulings left `PENDING_MAINTAINER`. | `IN_REVIEW` |
| `0.2.0` | `2026-12-18` | Principal Software Architect *(Maintainer Instruction: Ezhil)* | Recorded explicit Maintainer rulings: `DEC-FP-001`–`004` `APPROVE OPTION A`, and `DEC-FP-005` `APPROVE SCOPES 1–4 ONLY` (Option 6A, `PHASE-05` explicit approval gate enforced; Scopes `5`–`6` `NOT AUTHORIZED`). | `IN_REVIEW` |
| `0.3.0` | `2026-12-18` | Principal Software Architect *(Maintainer Instruction: Ezhil)* | Recorded `DEC-FP-006` (*Figma-Free Local Visual UI/UX Design Workbench*): transitions `TASK-1002`–`1026` from manual Figma Free GUI authoring to local SVG artboards + interactive HTML/CSS/JS showcase & clickable prototypes + browser-rendered PNG evidence (`M05.9` runtime `packages/` remains `NOT AUTHORIZED`). | `IN_REVIEW` |

---

## 1. Executive Summary

This decision package equips Maintainer `Ezhil` to make explicit, verifiable rulings on the five open FlowPilot & Figma design governance decisions (**`DEC-FP-001` through `DEC-FP-005`**) recorded in [`EVRA-DOC-632`](./04-DESIGN-GAP-REGISTER.md) and [`EVRA-DOC-627`](./00-EVRA-FIGMA-ANTIGRAVITY-ANALYSIS.md).

- **Current Governance Gate:** All `27` sequential task specifications (`TASK-1000.md`–`TASK-1026.md`) exist under `docs/06-figma-design/tasks/` and pass `flowpilot 1.0.1` `TaskParser`, `CommandPolicy`, and `TaskGraph` validation (`27` nodes, `PHASE-00`–`PHASE-06`), while **Stage 5 (`.flowpilot/` initialization)**, **verification scripts (`scripts/verify_*.py`)**, and **`TASK-1001`+ execution** remain strictly **`BLOCKED`** pending explicit Maintainer rulings below.
- **Summary of Recommendations (Non-Binding Until Signed by Maintainer):**
  1. **`DEC-FP-001`:** Retain `TASK-1000`–`TASK-1026` and `PHASE-00`–`PHASE-06` (`EVRA-DOC-630` placement).
  2. **`DEC-FP-002`:** Approve current `13 MANUAL / 11 HYBRID / 3 AUTOMATIC` split with strict `RESPECT_TASK_EXECUTION_MODE` (`Priority.HIGH` gating noted per `ApprovalManager.java`).
  3. **`DEC-FP-003`:** Adopt **Option A** — commit lightweight `.png` evidence exports, SVG reference sheets, JSON manifests, and Markdown checklists in Git; keep heavy `.fig` master working backups outside Git.
  4. **`DEC-FP-004`:** Adopt the **`8`-component Pilot cohort** (`EVRA-DOC-630`: `001 Box`, `011 Button`, `025 Input`, `039 Select`, `077 Table`, `096 Dialog`, `115 Calendar`, `137 Portal`), preserving the historical `5`-component proposal (`EVRA-DOC-627`) untouched for provenance.
  5. **`DEC-FP-005`:** Authorize Scopes `1`–`4` (`.flowpilot/project.yaml`, sequential workflow, `phase-XX/` task layout / verified sync, and deterministic `scripts/verify_*.py` validators) **only after `DEC-FP-001`–`004` are resolved**, while keeping Scope `5` (`TASK-1001` execution) and Scope `6` (`TASK-1002`+) as separate authorization gates.

---

## 2. Current FlowPilot State & Inspected Runtime Facts

Direct inspection of `d:/learning/flowpilot` (`dev` branch) and `d:/learning/flowpilot/bin/flowpilot.cmd` on `2026-12-17` verified:

- **FlowPilot CLI Version:** `flowpilot 1.0.1` (`d:/learning/flowpilot/bin/flowpilot.cmd`). Supported subcommands: `init`, `validate`, `plan`, `status`, `run`, `approve`, `pause`, `resume`, `stop`, `verify`, `report`.
- **Workspace State in `d:/learning/evra-ui`:** `.flowpilot/` **DOES NOT EXIST**; `scripts/` **DOES NOT EXIST**; no `TASK-1001`+ execution has occurred; repository HEAD is `f6c30d92a60220c58866a82c5c4430e783e5a6e5` (`dev/figma-design`).
- **Task Discovery Constraint (`TaskManager.java:89-95, 201-265`):** `TaskManager.loadTaskGraph(ProjectConfig)` strictly scans `<paths.tasks_dir>/phase-*/TASK-*.md` (`phase-` directory prefix required) AND rejects symlinks whose canonical `toRealPath()` escapes `<paths.tasks_dir>`. Flat `docs/06-figma-design/tasks/TASK-*.md` cannot be loaded directly without `phase-XX/` directories (see Section 6).
- **Project Schema Strictness (`ProjectManager.java:53-55`, `ProjectConfig.java:447-550`):** `FAIL_ON_UNKNOWN_PROPERTIES = true` + `SNAKE_CASE`. All 7 `project.*` fields are mandatory non-blank strings (`id`, `name`, `version`, `language`, **`java_version`**, **`build_tool`**, `primary_doc_language`), even for non-Java TypeScript workspaces.
- **Task Parser Schema (`TaskParser.java:628-638`):** Strictly 9 allowed YAML keys; `# Expected Files` rejects directories (`FileExistsVerifier.java:135`); `# Technical Requirements` must stay non-empty to prevent Java 21/Maven prompt fallback (`PromptContextAssembler.java:61`).
- **Antigravity Adapter (`AntigravityCliAdapter.java:286-338, 544-555`):** Resolves `%USERPROFILE%\.gemini\bin\agy.exe` (`1.5.32` verified present). Runs headless `--output-format stream-json --disable-slash-commands [--sandbox] --add-dir <realWorkspace> --print-timeout <N>s --print=<prompt>`. Windows prompts > `8,192` chars or containing `"`/`\n`/`\r` stage cleanly via `<workspace>/.flowpilot/tmp-prompts/prompt-<id>.md`. Experimental `AntigravityIdeUiAdapter` stays disabled (`allow_experimental_adapters: false`).
- **Hybrid Approval Nuance (`ApprovalManager.java:266-297`):** Under `RESPECT_TASK_EXECUTION_MODE` or `HYBRID` without explicit `auto_approve_when` / `require_approval_when`, `evaluateHybridApprovalRequired` checks `task.priority() == Priority.HIGH || Priority.CRITICAL` (`L285`) — causing `HIGH`-priority `HYBRID` tasks (`TASK-1009`–`1016`, `1018`–`1019`) to pause for human approval cleanly unless configured otherwise.

---

## 3. Source Documents and Authority Hierarchy

| Document ID | Repo Path | Status | Authority Role |
|---|---|---|---|
| `EVRA-DOC-368`, `382` | `docs/03-component-catalogue/.../05-frozen-inventory-baseline/` | `APPROVED` *(Frozen `dbf28327`)* | Canonical `155` component IDs (`EVRA-COMP-001`–`155`) |
| `EVRA-DOC-587`–`624` | `docs/05-foundation/` | `APPROVED` *(Authoritative)* | Color palette, tokens, contrast, L2/L3 mappings, `M057-RUN-01`–`04` (`NOT_TESTED`) |
| `EVRA-ADR-001`–`011` | `docs/02-architecture/adr/` | `ACCEPTED` *(Authoritative)* | Cross-platform library architecture decisions |
| `EVRA-DOC-627` | `docs/06-figma-design/00-EVRA-FIGMA-ANTIGRAVITY-ANALYSIS.md` | `DRAFT` | External FlowPilot feasibility analysis & initial 5-decision framing |
| `EVRA-DOC-630` | `docs/06-figma-design/03-EVRA-FIGMA-DESIGN-PLAN-AND-TASK-ROADMAP.md` | `DRAFT` | Primary `27`-task roadmap (`PHASE-00`–`06`, `8`-Pilot cohort) |
| `EVRA-DOC-631` | `docs/06-figma-design/03-DESIGN-SOURCE-INVENTORY.md` | `IN_REVIEW` | `TASK-1000` verified baseline & 155-comp reconciliation |
| `EVRA-DOC-632` | `docs/06-figma-design/04-DESIGN-GAP-REGISTER.md` | `IN_REVIEW` | `GAP-DES-001`–`012` & open `DEC-FP-001`–`005` triggers |
| `EVRA-DOC-633` | `docs/06-figma-design/TASK-DOCUMENT-GENERATION-REPORT.md` | `IN_REVIEW` | `27`-task empirical parser & DAG validation summary |

---

## 4. Detailed Maintainer Decision Analyses (`DEC-FP-001`–`DEC-FP-005`)

### 4.1 `DEC-FP-001` — Task and Phase Naming Convention

- **Decision ID:** `DEC-FP-001`
- **Exact Decision Question:** Should EVRA UI retain the canonical `TASK-1000` through `TASK-1026` task identifiers and `PHASE-00` through `PHASE-06` phase convention (`EVRA-DOC-630`) across all 27 workflow tasks, without modifying FlowPilot `TaskId.java`?
- **Evidence:**
  - `flowpilot:TaskId.java:12` enforces strict regex `TASK-\d{3,4}` (`TASK-000`–`TASK-9999`), rejecting `TASK-EVRA-001` or `D00`.
  - `flowpilot:TaskGraph.java` sorts phases deterministically by `PHASE-(\d+)` ascending, then `TASK-(\d+)` ascending.
  - All 27 task files (`TASK-1000.md`–`TASK-1026.md`) pass `ValidateFlowpilotTask` (`tasks=27, topologicalOrder=27, phases=[PHASE-00..PHASE-06]`), preserving `TASK-1017` inside `PHASE-03` per authoritative `EVRA-DOC-630` (rather than Prompt Sec. 6's `PHASE-04` summary or `EVRA-DOC-627`'s earlier `PHASE-00`–`10` sketch).
- **Options Evaluated:**
  - **Option A — Retain `TASK-1000`–`TASK-1026` and `PHASE-00`–`PHASE-06`:** Zero FlowPilot Java code changes; 100% parser/DAG pass already verified; clean numeric namespace separation (`1000`+ series distinct from FlowPilot's own `001`–`104` framework tasks).
  - **Option B — Rename to custom prefix (e.g., `TASK-EVRA-001` / `STAGE-D00`) & patch FlowPilot Java regex:** Breaks strict boundary keeping `d:/learning/flowpilot` unmodified, invalidates all 27 validated `.md` specs, and creates upgrade drift.
  - **Option C — Revert to 11 phases (`PHASE-00`–`PHASE-10` from `EVRA-DOC-627`):** Requires regenerating all 27 task files and abandoning `EVRA-DOC-630`'s unified domain/audit phase grouping.
- **Advantages & Disadvantages:**
  - *Option A:* (+) Immediate out-of-box FlowPilot v1.0.1 compatibility; (+) 27 tasks already validated; (+) reversible only before `TASK-1001` run history accumulates in SQLite; (-) numeric IDs alone do not spell out EVRA domain name (mitigated by `title:` field).
  - *Option B:* (+) More expressive prefix strings; (-) explicitly violates "do not modify external FlowPilot repo" boundary and creates maintenance burden.
- **Recommended Option:** **Option A — Retain `TASK-1000`–`TASK-1026` and `PHASE-00`–`PHASE-06`.**
- **Consequences:** All downstream `.flowpilot/` configs, SQLite `task_executions` primary keys, git commit tags, and Figma evidence templates permanently key off `TASK-10XX` and `PHASE-00`–`06`.
- **Rejected Alternatives (if Option A selected):** Option B (FlowPilot regex modification), Option C (`PHASE-00`–`10` split).
- **Maintainer Ruling:** **APPROVE OPTION A** *(Supplied via Maintainer instruction `Ezhil`; retain `TASK-1000`–`1026`, `PHASE-00`–`06`, `EVRA-DOC-630` assignments, and existing `TaskId` / phase parsers without editing `flowpilot` Java code).*
- **Approval Date:** `2026-12-18`
- **Approval Status:** `APPROVED`

---

### 4.2 `DEC-FP-002` — Task Execution Modes

- **Decision ID:** `DEC-FP-002`
- **Exact Decision Question:** Should EVRA UI adopt the `13 MANUAL / 11 HYBRID / 3 AUTOMATIC` execution-mode assignment across `TASK-1000`–`TASK-1026` coupled with `approval_policy.mode: RESPECT_TASK_EXECUTION_MODE` in the sequential workflow?
- **Evidence:**
  - Direct audit of all 27 task frontmatters confirms `13` `MANUAL`, `11` `HYBRID`, and `3` `AUTOMATIC` tasks aligned to actual human-vs-deterministic boundaries:
    - `AUTOMATIC` (`3`): Only deterministic asset generation (`TASK-1004`), structured Pilot blueprint specs (`TASK-1006`), and SHA-256 evidence/manifest verification (`TASK-1023`). Zero subjective Figma design work.
    - `MANUAL` (`13`): Intake/governance/Figma Free live audit (`1000`–`1002`), foundation spec & native Figma construction (`1003`, `1005`), Pilot Figma construction & QA lock (`1007`, `1008`), 155-comp completeness gate (`1017`), interactive prototypes (`1021`), accessibility QA (`1022`), final reconciliation, approval, and closure (`1024`–`1026`).
    - `HYBRID` (`11`): Domain design batches (`1009`–`1016`), Web & Native adaptations (`1018`–`1019`), and Application Patterns (`1020`) — where Antigravity authors repo specs/SVGs (`--add-dir`), followed by human Figma construction/export and explicit `FileExistsVerifier` + Python validation gates.
  - Note: Under `ApprovalManager.java:285`, `HYBRID` tasks with `Priority.HIGH` (`1009`–`1016`, `1018`–`1019`) pause for human confirmation before dispatch, whereas `TASK-1020` (`MEDIUM`) runs auto-approved unless `require_approval_when` explicitly lists `PHASE-05`.

#### Complete `27`-Task Execution-Mode Matrix

| Task ID | Phase | Priority | Execution Mode | Runtime Approval Behavior (`ApprovalManager`) | Automated Scope (`agy`/Python) | Manual Human Scope (`Ezhil`/Figma) |
|---|---|---|---|---|---|---|
| `TASK-1000` | `PHASE-00` | `HIGH` | `MANUAL` | Pauses pre-dispatch (`WAITING_FOR_APPROVAL`) | Source cross-audit & gap register | Baseline review & sign-off |
| `TASK-1001` | `PHASE-00` | `CRITICAL` | `MANUAL` | Pauses pre-dispatch | Draft governance & evidence template | Governance rules confirmation |
| `TASK-1002` | `PHASE-00` | `HIGH` | `MANUAL` | Pauses pre-dispatch | Record audit report structure | Live Figma Starter quota test & PNGs |
| `TASK-1003` | `PHASE-01` | `CRITICAL` | `MANUAL` | Pauses pre-dispatch | Extract token CSV & spec doc | Verify 145/182/80 tokens & Dark fallback |
| `TASK-1004` | `PHASE-01` | `HIGH` | `AUTOMATIC` | Auto-approved; gated post-run by Verifiers | Programmatic SVG sheets + SHA-256 manifest | Review verification output before `1005` |
| `TASK-1005` | `PHASE-01` | `CRITICAL` | `MANUAL` | Pauses pre-dispatch | Verify PNG existence/manifests | Import SVGs, build Styles/Grids in Figma, export |
| `TASK-1006` | `PHASE-02` | `HIGH` | `AUTOMATIC` | Auto-approved; gated post-run by Verifiers | Emit 8 Pilot build specs + checklists | Inspect blueprints ahead of `1007` |
| `TASK-1007` | `PHASE-02` | `CRITICAL` | `MANUAL` | Pauses pre-dispatch | Index evidence checklist | Build 8 native Pilot Component Sets & export |
| `TASK-1008` | `PHASE-02` | `CRITICAL` | `MANUAL` | Pauses pre-dispatch | Emit QA report & governance diff | Audit Pilots & lock Phase 03 conventions |
| `TASK-1009` | `PHASE-03` | `HIGH` | `HYBRID` | Pauses (`HIGH` priority); verified post-run | Emit 18 Domain 01 specs (`001`–`018`) | Build Domain 01 Figma frames & `REVIEW.md` |
| `TASK-1010` | `PHASE-03` | `HIGH` | `HYBRID` | Pauses (`HIGH` priority); verified post-run | Emit 34 Domain 02 specs (`019`–`052`) | Build Domain 02 Figma frames & `REVIEW.md` |
| `TASK-1011` | `PHASE-03` | `HIGH` | `HYBRID` | Pauses (`HIGH` priority); verified post-run | Emit 11 Domain 03 specs (`053`–`063`) | Build Domain 03 Figma frames & `REVIEW.md` |
| `TASK-1012` | `PHASE-03` | `HIGH` | `HYBRID` | Pauses (`HIGH` priority); verified post-run | Emit 24 Domain 04 specs + SVG chart patterns | Build Domain 04 Figma frames & `REVIEW.md` |
| `TASK-1013` | `PHASE-03` | `HIGH` | `HYBRID` | Pauses (`HIGH` priority); verified post-run | Emit 14 Domain 05 specs (`088`–`101`) | Build Domain 05 Figma frames & `REVIEW.md` |
| `TASK-1014` | `PHASE-03` | `HIGH` | `HYBRID` | Pauses (`HIGH` priority); verified post-run | Emit 13 Domain 06 specs (`102`–`114`) | Build Domain 06 Figma frames & `REVIEW.md` |
| `TASK-1015` | `PHASE-03` | `HIGH` | `HYBRID` | Pauses (`HIGH` priority); verified post-run | Emit 18 Domain 07 specs (`Kbd 120 WEB_ONLY`) | Build Domain 07 Figma frames & `REVIEW.md` |
| `TASK-1016` | `PHASE-03` | `HIGH` | `HYBRID` | Pauses (`HIGH` priority); verified post-run | Emit 23 Domain 08 specs & schematic cards | Build Domain 08 schematics & `REVIEW.md` |
| `TASK-1017` | `PHASE-03` | `CRITICAL` | `MANUAL` | Pauses pre-dispatch | Aggregate 155-row CSV traceability | Audit 155/155 coverage completeness |
| `TASK-1018` | `PHASE-04` | `HIGH` | `HYBRID` | Pauses (`HIGH` priority); verified post-run | Emit Web adaptations matrix (`155` comps) | Build Web breakpoint/focus boards & export |
| `TASK-1019` | `PHASE-04` | `HIGH` | `HYBRID` | Pauses (`HIGH` priority); verified post-run | Emit RN adaptations (`151` + `4` `WEB_ONLY` N/A) | Build iOS/Android mobile boards & export |
| `TASK-1020` | `PHASE-05` | `MEDIUM` | `HYBRID` | Auto-approved under default `HYBRID` rule unless Phase 05 added to `require_approval_when` | Emit 5 pattern composition templates | Assemble composite screens in Figma & export |
| `TASK-1021` | `PHASE-05` | `HIGH` | `MANUAL` | Pauses pre-dispatch | Index prototype flow doc | Wire interactive Figma noodles & verify URLs |
| `TASK-1022` | `PHASE-06` | `CRITICAL` | `MANUAL` | Pauses pre-dispatch | Record defect register template | Visual WCAG 2.2 AA audit (`M057-RUN` `NOT_TESTED`) |
| `TASK-1023` | `PHASE-06` | `HIGH` | `AUTOMATIC` | Auto-approved; gated post-run by Verifiers | Hash assets, verify XML & Markdown links | Inspect verification report before reconciliation |
| `TASK-1024` | `PHASE-06` | `HIGH` | `MANUAL` | Pauses pre-dispatch | Compile deliverable register & sync registry | Confirm readiness bundle |
| `TASK-1025` | `PHASE-06` | `CRITICAL` | `MANUAL` | Pauses pre-dispatch | Prepare approval record template | Maintainer `Ezhil` signs formal approval |
| `TASK-1026` | `PHASE-06` | `CRITICAL` | `MANUAL` | Pauses pre-dispatch | Assemble final closure report (`M05.9` blocked) | Maintainer `Ezhil` accepts final handover |

- **Options Evaluated:**
  - **Option A — Retain `13 MANUAL / 11 HYBRID / 3 AUTOMATIC` split with `RESPECT_TASK_EXECUTION_MODE`.**
  - **Option B — Force `MANUAL` across all `27` tasks (`override_task_execution_mode: true`).**
  - **Option C — Expand `AUTOMATIC` to cover Domain specs & Pattern generation (`1009`–`1016`, `1018`–`1020`).**
- **Advantages & Disadvantages:**
  - *Option A:* (+) Matches work boundaries strictly (no Figma UI work automated; deterministic SVG/manifest tasks run cleanly; `HIGH` `HYBRID` tasks retain human review pause); (-) requires `flowpilot approve` on `MANUAL` + `HIGH` `HYBRID` gates.
  - *Option B:* (+) Maximum caution; (-) adds unnecessary friction to deterministic SHA-256 asset generation (`TASK-1004`, `1023`) and Pilot spec templating (`TASK-1006`).
  - *Option C:* (-) Risks unreviewed batch specs advancing before Figma checks catch domain ergonomics early.
- **Recommended Option:** **Option A — Approve the `13 MANUAL / 11 HYBRID / 3 AUTOMATIC` split (`RESPECT_TASK_EXECUTION_MODE`), and optionally gate `PHASE-05` (`TASK-1020`) via `require_approval_when` if Maintainer prefers pre-dispatch pause there too.**
- **Consequences:** Native Figma construction, subjective visual design, WCAG inspection, and final approvals remain strictly human-gated.
- **Rejected Alternatives:** Option B (unnecessary slowdown on deterministic generators), Option C (weakens Domain/Platform checkpoints).
- **Maintainer Ruling:** **APPROVE OPTION A** *(Supplied via Maintainer instruction `Ezhil`; retain `13 MANUAL / 11 HYBRID / 3 AUTOMATIC` split, `RESPECT_TASK_EXECUTION_MODE`, human approval on `HIGH`/`CRITICAL` hybrid & manual work, and explicit `PHASE-05` gate so `TASK-1020` cannot bypass approval).*
- **Approval Date:** `2026-12-18`
- **Approval Status:** `APPROVED`

---

### 4.3 `DEC-FP-003` — Visual Evidence Storage Policy

- **Decision ID:** `DEC-FP-003`
- **Exact Decision Question:** Which storage strategy should govern Figma `.png` screenshots, Markdown checklists, `.svg` reference sheets, and large `.fig` backup files across `evra-ui` (`dev/figma-design`)?
- **Evidence:** `EVRA-DOC-627` Sec. `7`, `8`, `15` (`RISK-FP-10`), `16` (`GAP-012`), `EVRA-DOC-630`, and `EVRA-DOC-632`.
- **Alternatives Evaluated:**
  - **Option A — Commit `.png` visual evidence exports, `.svg` inputs, JSON manifests, and Markdown checklists in Git; keep heavy `.fig` working backups outside Git** (local/cloud drive backup referenced by SHA/filename in `FOUNDATIONS-REVIEW.md` / `REVIEW.md`).
  - **Option B — Commit `.png` evidence & checklists in Git; track `.fig` backups via Git LFS (`.gitattributes`).**
  - **Option C — Keep all binary assets (both `.fig` and `.png` exports) outside Git; commit only URLs, manifests, and Markdown checklists.**
- **Comparative Matrix (`7` Evaluation Criteria):**

| Criterion | Option A (`.png` in Git, `.fig` External) | Option B (`.png` in Git, `.fig` via Git LFS) | Option C (All Binaries External) |
|---|---|---|---|
| **Repository Size** | **Moderate & bounded** (compressed PNG screenshots ~50–300 KB/board; `.fig` binaries 20–200+ MB stay out of `.git/objects`). | Low `.git` size, **but LFS bandwidth/storage quota hits GitHub Free 1 GB cap quickly** across frequent `.fig` binary commits. | Minimal Git footprint. |
| **Version History** | Clean line-diff history on `.md`/`.svg`/`.json`/`.csv` + immutable release PNG snapshots at phase gates. | Requires LFS pointer tracking across clones/CI. | **Zero visual diff history in PRs** if external URLs expire. |
| **Evidence Traceability** | **Strong:** every `REVIEW.md` relative PNG image reference renders directly on GitHub PR review without external login. | **Strong** if LFS healthy, broken thumbnails if LFS quota exhausted. | **Weak:** broken if local/Figma URL permissions change or Figma Free tier drops older versions. |
| **Backup & Recovery** | Rely on Maintainer's local `.fig` exports (`File -> Save local copy .fig`) on synced external drive + SHA logged in manifest. | Single Git/LFS remote hosts `.fig` — **convenient recovery**. | Highest risk if external store unindexed. |
| **Figma Export Reproducibility** | `.png`/`.svg` deterministic exports verifiable in `TASK-1023`; `.fig` manually exported on demand. | Same `.png` + versioned `.fig` snapshot. | Hardest to verify in CI/offline checkout. |
| **Git LFS Availability & Op Cost** | **Zero LFS setup, zero GitHub LFS billing risk**, zero `.gitattributes` dependency. | Requires `git lfs install`, collaborator LFS setup, and paid bandwidth/storage once 1 GB/month exceeded. | Zero LFS cost. |
| **Collaboration Workflow** | Standard `git clone` / GitHub PR image preview works universally for reviewers and Antigravity offline checks. | Contributors without LFS see pointer files (`version https://...`). | Reviewers cannot inspect screenshots inside PR diffs. |

- **Recommended Option:** **Option A — Commit `.png` visual evidence, `.svg` reference sheets, manifests, and checklists in Git; keep large `.fig` working backups outside Git** (preserving PNG size discipline — export clean review frames rather than uncompressed 8K dumps — and logging external `.fig` backup filenames/dates in phase evidence docs). Do not install Git LFS or modify `.gitattributes` without separate approval.
- **Consequences:** GitHub PRs display full visual PNG proof alongside Markdown specs with zero LFS lock-in; Maintainer retains responsibility for off-repo `.fig` cloud/disk backup retention (`RISK-FP-10`).
- **Rejected Alternatives:** Option B (operational & GitHub Free LFS quota overhead), Option C (loses self-contained PR visual traceability).
- **Maintainer Ruling:** **APPROVE OPTION A** *(Supplied via Maintainer instruction `Ezhil`; commit `.png` exports, `.svg` assets, JSON manifests, and Markdown checklists in Git; keep `.fig` backups external without Git LFS or fabricated placeholders).*
- **Approval Date:** `2026-12-18`
- **Approval Status:** `APPROVED`

---

### 4.4 `DEC-FP-004` — Pilot Component Scope

- **Decision ID:** `DEC-FP-004`
- **Exact Decision Question:** Should EVRA UI standardize Phase 02 Pilot execution (`TASK-1006`–`TASK-1008`) on `EVRA-DOC-630`'s **`8`-component Pilot cohort**, superseding `EVRA-DOC-627`'s historical `5`-component proposal without modifying historical documents?
- **Evidence & Scope Coverage Across 8 Library Dimensions:**

| Role Needed in Pilot Validation | Historical `5`-Comp Proposal (`EVRA-DOC-627`) | Current `8`-Comp Roadmap (`EVRA-DOC-630`) | Coverage Gain |
|---|---|---|---|
| **1. Foundation / Transparent Primitive** | *Missing* | **`EVRA-COMP-001` `Box`** (`01-foundation`, `STYLED_ONLY`) | Tests L2 spacing/surface tokens & container slots |
| **2. Basic Interactive Control** | `EVRA-COMP-011` `Button` | **`EVRA-COMP-011` `Button`** (`01-foundation`, `STYLED_WITH_BASIC_BEHAVIOR`) | Variant matrix (`solid/outline/ghost`, sizes, loading) |
| **3. Form Controls & Validation** | `EVRA-COMP-025` `Input` | **`EVRA-COMP-025` `Input`** (`02-forms`, `STYLED_WITH_BASIC_BEHAVIOR`) | Text field focus ring, error/helper composition |
| **4. Complex Selection / Overlay Popover** | *Missing* (`Tabs 057` covered navigation instead) | **`EVRA-COMP-039` `Select`** (`02-forms`, `HEADLESS_AND_STYLED`) | Tests trigger + dropdown popover list state pairing |
| **5. Data Display / Tabular Grid** | `EVRA-COMP-069` (`Card`) | **`EVRA-COMP-077` `Table`** (`04-data-display`, `HEADLESS_AND_STYLED`) | Exercises dense cells, header/row/sort states pre-Domain 04 |
| **6. Overlay / Focus-Trap Surface** | `EVRA-COMP-088` (`Alert`) | **`EVRA-COMP-096` `Dialog`** (`05-feedback`, `HEADLESS_AND_STYLED`) | Exercises backdrop scrim (`0.50`), `DES-PROP-003` widths, focus trap |
| **7. Composite Date / Complex Widget** | *Missing* | **`EVRA-COMP-115` `Calendar`** (`07-specialized`, `HEADLESS_AND_STYLED`) | De-risks multi-cell composite Auto Layout before `TASK-1015` |
| **8. Infrastructure / Non-Visual Schematic** | *Missing* | **`EVRA-COMP-137` `Portal`** (`08-infrastructure`, `HEADLESS_AND_STYLED`) | **Crucial:** establishes schematic-card convention for `20` Domain 08 non-visual entries (`GAP-DES-006`) |

- **Options Evaluated:**
  - **Option A — Adopt the `8`-component Pilot cohort (`EVRA-DOC-630`: `001, 011, 025, 039, 077, 096, 115, 137`) and preserve `EVRA-DOC-627`'s `5`-component list as historical context in `EVRA-DOC-632`.**
  - **Option B — Revert to the older `5`-component subset (`011, 025, 057, 069, 088`).**
- **Advantages & Disadvantages:**
  - *Option A:* (+) De-risks overlays (`Select`, `Dialog`), dense grids (`Table`), composite calendars (`Calendar`), and non-visual schematics (`Portal`) **before** scaling to 155 components; (+) already embedded in `TASK-1006`–`1008`; (-) adds 3 more components to Phase 02 Pilot effort.
  - *Option B:* (+) Slightly smaller Phase 02 effort; (-) fails to validate `Portal` non-visual schematics, `Select` popovers, `Table`, and `Calendar` before full Phase 03 Domain scaling, virtually guaranteeing rework later.
- **Recommended Option:** **Option A — Adopt the `8`-component Pilot cohort (`EVRA-DOC-630`).**
- **Consequences:** All `TASK-1006`–`1008` conventions locked ahead of `TASK-1009` apply uniformly to simple, complex, overlay, composite, and schematic components. Historical text in `EVRA-DOC-627` stays intact with cross-reference already recorded in `EVRA-DOC-632` (`GAP-DES-003`).
- **Rejected Alternative:** Option B (incomplete architectural coverage in Pilot).
- **Maintainer Ruling:** **APPROVE OPTION A** *(Supplied via Maintainer instruction `Ezhil`; adopt `8`-component Pilot cohort `001, 011, 025, 039, 077, 096, 115, 137` per `EVRA-DOC-630`, preserving historical `5`-comp record in `EVRA-DOC-627` untouched).*
- **Approval Date:** `2026-12-18`
- **Approval Status:** `APPROVED`

---

### 4.5 `DEC-FP-005` — FlowPilot Workspace & Downstream Task Authorization (Scoped)

- **Decision ID:** `DEC-FP-005`
- **Exact Decision Question:** Which specific FlowPilot workspace artifacts and execution stages should the Maintainer authorize now, preserving strict scope isolation so approving workspace configuration does NOT implicitly authorize task execution?
- **Mandatory Separated Authorization Scopes (`6` Independent Checkboxes):**

| Scope # | Proposed Action | Dependencies | Current Status | Notes |
|---|---|---|---|---|
| **Scope 1** | Create `.flowpilot/project.yaml` (plus `.flowpilot/rules/*.md` & `.flowpilot/templates/*.md` contained inside `evra-ui`) | Requires `DEC-FP-001`–`004` | `PENDING_MAINTAINER` | Strictly contained inside `evra-ui`; zero `flowpilot` repo edits |
| **Scope 2** | Create sequential workflow `workflows/evra-design-sequential.yaml` (or `.flowpilot/workflows/...` matched to `paths.workflows_dir`) | Scope 1 | `PENDING_MAINTAINER` | Uses ONLY validated `WorkflowParser.java` keys (`max_parallel_tasks: 1`) |
| **Scope 3** | Establish `phase-00/`–`phase-06/` task directory layout for FlowPilot `TaskManager` discovery | Scope 1 + Scope 2 | `PENDING_MAINTAINER` | Choose Option 6A (move canonical tasks into `phase-XX/` under `docs/06-figma-design/tasks/`) or Option 6B (deterministic copy sync into `.flowpilot/tasks/phase-XX/`) |
| **Scope 4** | Create deterministic `scripts/verify_*.py` verification suite | `DEC-FP-001`–`004` | `PENDING_MAINTAINER` | Read-only validators matching `CommandPolicy` allowlist (no shell metacharacters) |
| **Scope 5** | Execute `TASK-1001` (*Design Governance, Naming, and Evidence Contract*) | Scopes 1–4 + `TASK-1000` accepted | `PENDING_MAINTAINER` | **Separate authorization required**; never auto-starts upon `.flowpilot/` creation |
| **Scope 6** | Progress `TASK-1002`–`TASK-1026` sequentially through DAG & human gates | Scope 5 + per-gate `flowpilot approve` | `PENDING_MAINTAINER` | Never skips blocked dependencies or `MANUAL` gates |

- **Options Evaluated:**
  - **Option A — Staged Scoped Authorization:** Approve Scopes `1`–`4` only **after** `DEC-FP-001`–`004` have explicit Maintainer rulings, validate with `flowpilot validate` & `flowpilot plan`, and keep Scope `5` (`TASK-1001`) + Scope `6` (`TASK-1002`+) held for explicit per-gate trigger.
  - **Option B — Single Blanket Approval of Scopes `1`–`6` simultaneously:** High risk of unintended autonomous runs before workspace config and validators pass `flowpilot validate`.
  - **Option C — Defer all FlowPilot workspace setup (`Scope 1–6 = DEFERRED`) and run manual checklists without FlowPilot CLI.**
- **Recommended Option:** **Option A — Authorize Scopes `1`–`4` only after `DEC-FP-001`–`004` approval; keep Scope `5` (`TASK-1001`) and Scope `6` (`TASK-1002`+) strictly separated until `flowpilot validate` passes.**
- **Consequences:** Enables deterministic `flowpilot validate`, `flowpilot plan`, and `flowpilot verify` dry checks before invoking `agy.exe` on `TASK-1001`.
- **Rejected Alternatives:** Option B (uncontrolled blanket execution), Option C (abandons reproducible FlowPilot state/audit checkpoints).
- **Maintainer Ruling:** **APPROVE SCOPES 1–4 ONLY (Option 6A)** *(Supplied via Maintainer instruction `Ezhil`: Scopes `1`–`4` authorized for workspace setup and `phase-00/`–`06/` organization under `docs/06-figma-design/tasks/`; Scopes `5` (`TASK-1001`) and `6` (`TASK-1002`–`1026`) remain **`NOT AUTHORIZED`** pending separate approval).*
- **Approval Date:** `2026-12-18`
- **Approval Status:** `APPROVED_WITH_CONDITIONS` *(Scopes `1`–`4` Approved; Scopes `5`–`6` Withheld)*

---

## 5. Decision Dependencies & Sequencing Constraints

```mermaid
flowchart LR
    D1["DEC-FP-001: Task & Phase Naming"] --> D5S1["DEC-FP-005 Scope 1-3: .flowpilot Config & phase-XX/ Layout"]
    D2["DEC-FP-002: Execution Modes Matrix"] --> D5S2["DEC-FP-005 Scope 2: Sequential Workflow YAML"]
    D3["DEC-FP-003: Evidence Storage Policy"] --> D5S4["DEC-FP-005 Scope 4: Verify Scripts & Evidence Rules"]
    D4["DEC-FP-004: 8-Pilot Component Scope"] --> T1006Gate["Unblocks TASK-1006..1008 Pilot Design"]
    D5S1 --> VAL["flowpilot validate & plan (Dry Check)"]
    D5S2 --> VAL
    D5S4 --> VAL
    VAL -->|"Explicit Gate"| S5["Scope 5: Authorize TASK-1001"]
    S5 -->|"Per-Task Approvals"| S6["Scope 6: TASK-1002..1026"]
```

- `DEC-FP-001`–`004` are mutually compatible and must all carry explicit rulings before Scopes `1`–`4` of `DEC-FP-005` execute.
- `DEC-FP-005` Scope `3` (Task layout choice: Option 6A vs. 6B) directly controls `paths.tasks_dir` in Scope `1` (`project.yaml`) and `task_dependencies.source_dir` in Scope `2` (`evra-design-sequential.yaml`).

---

## 6. Proposed Workspace Initialization Architecture (Pre-Approval Design Only)

> [!IMPORTANT]
> **Not Created Yet:** Neither `.flowpilot/` nor `scripts/` exists in `d:/learning/evra-ui`. This design awaits Maintainer rulings on `DEC-FP-005`.

### 6.1 FlowPilot Task Discovery Constraint & Single-Source-of-Truth Trade-off

Empirical inspection of `TaskManager.java:89-95, 201-265` establishes two hard constraints:
1. FlowPilot **only** discovers task files matching `<paths.tasks_dir>/phase-*/TASK-*.md` (`phase-` subdirectory prefix is hardcoded in `PHASE_DIR_PREFIX`). It cannot load flat files under `docs/06-figma-design/tasks/TASK-10XX.md`.
2. `TaskManager.verifyContainedUnderDir` (`L251-265`) resolves `toRealPath()` on every `phase-*` subdirectory and `.md` file and throws `ConfigurationException("Path escapes tasks root via symlink")` if any symlink resolves outside `paths.tasks_dir`. **Cross-directory symlinks from `.flowpilot/tasks/phase-XX/TASK-*.md` to `docs/06-figma-design/tasks/TASK-*.md` are therefore technically unsupported by FlowPilot v1.0.1.**

Therefore, two clean implementation patterns exist under Scope `3`:

| Pattern | Config (`paths.tasks_dir`) | Canonical Source of Truth | Duplication? | Pros & Cons |
|---|---|---|---|---|
| **Option 6A *(Recommended Single-Source)*** | `docs/06-figma-design/tasks` | Organize canonical files directly inside `docs/06-figma-design/tasks/phase-00/TASK-1000.md` .. `phase-06/TASK-1026.md` *(reconciling links in `EVRA-DOC-633` once approved)* | **Zero duplication** | (+) Single authoritative set; (+) zero sync drift; (+) zero changes to FlowPilot Java; (-) moves 27 flat `.md` files 1 subfolder deeper (requires updating relative `../` links inside `TASK-*.md` once at initialization). |
| **Option 6B *(Preserves Flat `docs/06-figma-design/tasks/` URLs)*** | `.flowpilot/tasks` | Keep flat `docs/06-figma-design/tasks/TASK-1000.md`–`TASK-1026.md` untouched as doc spec; sync read-only copies into `.flowpilot/tasks/phase-00/`..`phase-06/` | **Controlled derived copies** | (+) Keeps existing `TASK-DOCUMENT-GENERATION-REPORT.md` links untouched; (-) requires mandatory pre-run & validator SHA-256 parity check (`verify_figma_plan.py --verify-task-sync`) halting execution on any mismatch. |

### 6.2 Candidate Directory Layout (Shown with Option 6A vs. 6B Highlighted)

```text
d:/learning/evra-ui/
├── .flowpilot/
│   ├── project.yaml                          # Scope 1 (paths.tasks_dir -> docs/06-figma-design/tasks or .flowpilot/tasks)
│   ├── workflows/
│   │   └── evra-design-sequential.yaml       # Scope 2 (STRICT_SEQUENTIAL_DAG, max_parallel_tasks: 1)
│   ├── skills/                               # Portable read-only methodology skills (task-planning, task-verification, etc.)
│   ├── rules/
│   │   ├── coding-standards.md               # Tailored to EVRA TypeScript/Figma doc standards
│   │   ├── verification-rules.md
│   │   └── security-policy.md
│   ├── templates/
│   │   ├── prompt-template.md
│   │   └── task-template.md
│   ├── state.db                              # Created at first `flowpilot run` (gitignored)
│   ├── logs/                                 # Execution logs (gitignored)
│   └── tasks/                                # Used ONLY if Option 6B chosen; omitted if Option 6A points tasks_dir directly
├── docs/
│   └── 06-figma-design/
│       └── tasks/                            # Canonical 27 tasks (flat under 6B, or phase-00/..phase-06/ under 6A)
└── scripts/                                  # Scope 4 deterministic Python validators
    └── verify_*.py
```

---

## 7. Proposed FlowPilot Configuration & Runner Designs (Schema-Verified)

Every configuration key below was verified against `ProjectConfig.java`, `ProjectManager.java`, `WorkflowParser.java`, `AntigravityCliAdapter.java`, and `CommandPolicy.java`.

### 7.1 `.flowpilot/project.yaml` Candidate (`ProjectConfig` Exact Keys Only)

```yaml
project:
  id: evra-ui-figma-design
  name: EVRA UI Figma Design
  version: 0.1.0
  language: TypeScript
  java_version: "21"        # Mandatory non-blank key in ProjectConfig.ProjectMetadata; runtime JVM requirement for external flowpilot-cli
  build_tool: pnpm
  primary_doc_language: English

paths:
  docs_dir: docs/06-figma-design
  tasks_dir: docs/06-figma-design/tasks     # Option 6A (or .flowpilot/tasks under Option 6B)
  workflows_dir: .flowpilot/workflows
  skills_dir: .flowpilot/skills
  rules_dir: .flowpilot/rules
  templates_dir: .flowpilot/templates
  database_file: .flowpilot/state.db
  logs_dir: .flowpilot/logs

defaults:
  workflow: .flowpilot/workflows/evra-design-sequential.yaml
  execution_mode: HYBRID
  preferred_adapter: antigravity-cli
  fallback_adapters:
    - python-sdk-bridge
  allow_experimental_adapters: false
  sandbox_enabled: true
  max_prompt_tokens: 16000
  task_timeout_seconds: 1200
  max_retries: 2

rules:
  active:
    - .flowpilot/rules/coding-standards.md
    - .flowpilot/rules/verification-rules.md
    - .flowpilot/rules/security-policy.md

verification:
  require_independent_verification: true
  command_allowlist_prefixes:
    - python
    - git status
    - git diff
  command_denylist_patterns:
    - "rm -rf /"
    - "git push --force"
    - "git push"
    - "git commit"
    - "format "
    - "curl * | sh"
```

*Schema Notes Verified:*
- `paths.workflows_dir`, `rules_dir`, `templates_dir`, `skills_dir`, `logs_dir`, `database_file`, and `defaults.workflow` all resolve safely inside `workspaceRoot`.
- Note `InitCommand.java` hardcodes starter `.flowpilot/rules/*` with `Java 21 LTS` prose unless edited after initialization — rules inside `.flowpilot/rules/` must be customized immediately for EVRA UI TypeScript/Figma boundaries (`M05.9` disabled) before running `TASK-1001`.

### 7.2 `.flowpilot/workflows/evra-design-sequential.yaml` Candidate (`WorkflowParser` Exact Keys Only)

```yaml
workflow_id: WF-EVRA-FIGMA-001
workflow_name: EVRA UI Sequential Figma Design Workflow
version: "1.0"
description: Strictly sequential topological execution for EVRA UI Figma design tasks TASK-1000..TASK-1026 with mandatory independent verification and Maintainer approval gates.

execution_strategy:
  type: STRICT_SEQUENTIAL_DAG
  max_parallel_tasks: 1
  stop_on_first_unrecovered_failure: true
  deterministic_ordering: PHASE_ASC_THEN_TASK_ID_ASC
  override_task_execution_mode: false

approval_policy:
  mode: RESPECT_TASK_EXECUTION_MODE
  default_if_unspecified: MANUAL
  allow_prompt_editing: true
  show_rendered_prompt_preview: true
  allow_skip_action: false
  approval_timeout_seconds: 0
  halt_on_security_denylist_match: true
  require_approval_when:
    execution_mode_is:
      - MANUAL
    priority_in:
      - CRITICAL
    phase_in:
      - PHASE-05

retry_policy:
  max_retries: 2
  backoff_strategy: LINEAR
  initial_delay_seconds: 5
  inject_verification_errors: true
  non_retryable_errors:
    - SECURITY_VIOLATION
    - INVALID_TASK_DEFINITION

timeout_policy:
  default_task_timeout_seconds: 1200
  verification_timeout_seconds: 300
  graceful_cancel_seconds: 5
  on_timeout: CANCEL_AND_RETRY

task_dependencies:
  source_dir: docs/06-figma-design/tasks   # Must match paths.tasks_dir
  include_phases:
    - PHASE-00
    - PHASE-01
    - PHASE-02
    - PHASE-03
    - PHASE-04
    - PHASE-05
    - PHASE-06
  validate_dag_before_start: true
  fail_on_circular_dependency: true
  fail_on_missing_dependency: true

completion_conditions:
  require_all_tasks_completed_or_skipped: true
  require_independent_verification_pass: true
  forbid_direct_running_to_completed: true
  require_audit_approval_record: true

failure_handling:
  on_approval_rejected: PAUSE_FOR_INTERVENTION
  on_verification_failure: TRANSITION_TO_RETRYING
  on_retries_exhausted: PAUSE_FOR_INTERVENTION
  on_adapter_unavailable: PAUSE_FOR_INTERVENTION
  on_security_violation: PAUSE_FOR_INTERVENTION
  preserve_checkpoint_on_failure: true
```

### 7.3 Antigravity CLI Runner Contract (`AntigravityCliAdapter.java`)

- **Executable:** `%USERPROFILE%\.gemini\bin\agy.exe` (verified local version `1.5.32`; fallback `agy.exe` / `agy` on `PATH`). Do NOT enable experimental `AntigravityIdeUiAdapter`.
- **Exact Subprocess Arguments Dispatched per Task (`AntigravityCliAdapter.buildCommand`):**
  `agy.exe --output-format stream-json --disable-slash-commands [--sandbox when defaults.sandbox_enabled=true] --add-dir <realWorkspace> [--conversation <id>] [--model <m>] --print-timeout <taskTimeoutSeconds>s --print=<promptOrTmpWrapper>`
- **Workspace & Windows Prompt Staging:** Working directory is set to `<realWorkspace>` (`d:\learning\evra-ui`). On Windows, any prompt `> 8,192` chars or containing `"`, `\n`, or `\r` is written cleanly to `.flowpilot/tmp-prompts/prompt-<id>.md` and removed in `finally`.
- **Environment & Auth Requirements:** Local authenticated Antigravity session (`agy.exe --version` checked by `checkHealth()` before execution).
- **Exit Code & Stream Completion Interpretation:** Requires BOTH OS `exitCode == 0` AND a terminal NDJSON `result` event with success status (`resolveOutcome`); exit `0` without terminal `result` fails as `MISSING_RESULT`; invalid JSON fails as `MALFORMED_OUTPUT`.
- **Timeout, Retry & Evidence Capture:** `awaitProcessWithCancelPolling` enforces per-task timeout (`900s`/`1200s`), runs `destroyProcessTree` (`2s` grace + `destroyForcibly`), feeds last redacted error context into retry (`max_retries: 2`), or pauses at `PAUSED_FOR_INTERVENTION`. Outputs persist to SQLite `.flowpilot/state.db` (`workflow_runs`, `task_executions`, `execution_attempts`, `verification_reports`, `approval_records`, `audit_events`) and `.flowpilot/logs/`.

### 7.4 Command Policy Proposal (`CommandPolicy.java`)

Retains `CommandPolicy.defaults()` narrow prefix matching (NO unrestricted `bash`, `powershell`, `cmd`, `git push`, `rm`, or shell metacharacters `[|;&`<>]`, all blocked automatically by `CommandPolicy.SHELL_METACHAR_PATTERN`):
- **`python`:** Scoped strictly to invoking read-only workspace validators (`python scripts/verify_*.py ...`).
- **`git status`** and **`git diff`:** Read-only repository hygiene checks (`git status --short`, `git diff --name-only <sha> -- <path>`).
- **No broad weakening:** Do NOT permit `git commit`, `git push`, `node`, `npm`, `pnpm`, or shell wrappers (`pwsh`, `cmd /c`) inside `verification.command_allowlist_prefixes`. Add `git commit`/`git push` explicitly into `command_denylist_patterns` so automated verification scripts can never trigger Git writes.

---

## 8. Verification Script Architecture & Implementation Plan (Not Created Yet)

### 8.1 Reconciling Roadmap Names vs. Generated Task CLI Calls

Inspection confirms a naming split between **Prompt Section 8 / `EVRA-DOC-630` Sec. 11** names and the granular command filenames already embedded inside **`TASK-1000`–`TASK-1026`**:
- Prompt Section 8 / `EVRA-DOC-630` Sec. 11 names: `verify_figma_plan.py`, `verify_design_assets.py`, `verify_design_evidence.py`, `verify_component_design_specs.py`, `verify_component_domain.py`, `verify_component_inventory.py`, `verify_platform_design.py`, `verify_design_patterns.py`.
- `# Verification Commands` inside `TASK-1000`–`TASK-1026`: `verify_figma_plan.py`, `verify_foundation_spec.py`, `verify_assets.py`, `verify_figma_evidence.py`, `verify_pilot_specs.py`, `verify_domain_design.py`, `verify_155_coverage.py`, `verify_platform_adaptations.py`.

**Recommended Design (Scope 4):** Implement one shared internal Python validation library (`scripts/_evra_common.py` using Python 3.12 stdlib ONLY: `pathlib`, `re`, `json`, `csv`, `hashlib`, `xml.etree.ElementTree`, `argparse`) backing both the canonical Prompt Sec. 8 entrypoints AND thin CLI compatibility wrappers matching the exact `TASK-1000`–`1026` invocations (or update task files under `DEC-FP-005` Scope 3 sync if unified names are preferred). **Exit code contract across ALL validators:** `0 = PASS`, `1 = VALIDATION_FAIL` (clear itemized stderr/stdout listing file, rule ID, line/component), `2 = BAD_ARGS_OR_MISSING_INPUT`. Zero network calls, zero file writes (`--dry-run` / read-only checks only).

### 8.2 Detailed Specification for Every Validator Module

| Script (Prompt Sec. 8 + Alias in Tasks) | Purpose | Primary Inputs | Deterministic Rules & Assertions | Minimum Test Cases | Failure Reporting Format |
|---|---|---|---|---|---|
| **`verify_figma_plan.py`** *(Used directly in `TASK-1000, 1001, 1002, 1008, 1022, 1024, 1025, 1026`)* | Validate FlowPilot task docs, governance metadata, Pilot QA closure, defect closure, approval capture, closure boundaries, & task sync. | Flags `--source-inventory`, `--check-governance`, `--check-audit`, `--check-pilot-qa`, `--check-qa`, `--check-readiness`, `--check-approval`, `--check-closure`, `--verify-task-sync` | Valid `EVRA-DOC-008` headers & `## Change History`; relative Markdown links resolve; `0` open `CRITICAL`/`HIGH` defects for QA gate; `M057-RUN-01`–`04` stays `NOT_TESTED`; `M05.9` marked `NOT AUTHORIZED`; task sync SHA parity if Option 6B chosen. | Pass valid inventory; Fail broken link; Fail falsified `M057-RUN-01` `PASS`; Fail missing Maintainer signature at `--check-approval`. | `[FAIL] <rule_id> \| <file>:<line> \| <detail>` + summary counts |
| **`verify_design_assets.py`** *(Compat entrypoint: `verify_assets.py` in `TASK-1004, 1023`)* | Validate XML structure, `viewBox`, SHA-256 manifest hashes, and strict Phase 05 hex compliance of `.svg` reference assets. | `--manifest <json>` (`03-FOUNDATION-ASSET-MANIFEST.json` / `ASSET-MANIFEST.json`), `EVRA-DOC-588` 145-hex baseline | `xml.etree.ElementTree.parse` passes; `viewBox` non-empty; `<script>`, `<foreignObject>`, and `var(--*)` forbidden; every `#RRGGBB` fill/stroke belongs to approved `EVRA-DOC-588` set; SHA-256 matches manifest 100%. | Pass valid SVG + hash; Fail rogue `#123456` hex; Fail `var(--evra-...)` or hash mismatch. | Per-file XML/hex/hash mismatch table + exit `1` |
| **`verify_design_evidence.py`** *(Compat entrypoint: `verify_figma_evidence.py` in `TASK-1005, 1007, 1009–1016, 1020, 1021`)* | Validate exported Figma `.png` visual proofs, Figma URL placeholders filled, and completed human review checklists. | `--phase <foundations\|pilot\|patterns\|prototypes>` or `--domain <01-foundation..>` | Review `.md` exists & contains zero unfilled `TBD`/`[TODO]` placeholders; referenced PNG paths exist, > 0 bytes, start with PNG magic bytes `89 50 4E 47`; Light/Dark export parity documented. | Pass valid PNG + URLs; Fail 0-byte or renamed JPG-as-PNG; Fail empty Light/Dark slot. | Lists missing/corrupt PNGs or incomplete checklist sections |
| **`verify_component_design_specs.py`** *(Compat entrypoint: `verify_pilot_specs.py` in `TASK-1006`; `verify_foundation_spec.py` in `TASK-1003`)* | Validate foundation CSV (`TASK-1003`), `8`-Pilot specs (`TASK-1006`), and component Markdown structure (anatomy, variants, states, tokens). | Target CSV / pilot dir / component spec directory | For `TASK-1003`: 145 L1 + 182 L2 + 80 L3 token rows traced; `CARRIED_NOTE_DO_NOT_INVENT` for open `EVRA-DOC-614` items. For `TASK-1006`: exact `8` Pilot IDs (`001, 011, 025, 039, 077, 096, 115, 137`); `DES-PROP-010` guard verified. | Pass 8 Pilots; Fail 5-comp subset; Fail pre-Phase-05 shorthand (`surface.*`) token usage. | Component ID + missing section / token violation |
| **`verify_component_domain.py`** *(Compat entrypoint: `verify_domain_design.py` in `TASK-1009–1016`)* | Verify domain completeness across individual domain design runs (`18/34/11/24/14/13/18/23`). | `--domain <01-foundation..08-infrastructure>` | Domain `README.md` indexes exact canonical count (`18`..`23`); individual spec `.md` files exist for every ID in domain range; Domain 07 `Kbd 120` & Domain 08 `146, 149, 151` carry `WEB_ONLY` markers; Domain 08 non-visual components use schematic contract rather than fabricated fills. | Pass all 8 domain sets; Fail omitted ID in domain range; Fail missing `WEB_ONLY` tag on `120`. | Expected vs. found `EVRA-COMP-XXX` diff list |
| **`verify_component_inventory.py`** *(Compat entrypoint: `verify_155_coverage.py` in `TASK-1017`)* | Master `155`-component design reconciliation audit (`EVRA-COMP-001`–`155`). | `--csv docs/06-figma-design/traceability/155-COMPONENT-DESIGN-TRACEABILITY.csv` | Exactly `155` unique IDs `EVRA-COMP-001`–`155`; domain totals `18/34/11/24/14/13/18/23`; zero blank dispositions (`VISUAL_EVIDENCE_VERIFIED` / `SCHEMATIC_VERIFIED` / `JUSTIFIED_NOT_APPLICABLE`); zero unlinked assets. | Pass complete 155-row CSV; Fail duplicate ID; Fail 154 rows or blank status. | Duplicate/missing ID summary + domain count table |
| **`verify_platform_design.py`** *(Compat entrypoint: `verify_platform_adaptations.py` in `TASK-1018, 1019`)* | Verify Web (`155`) vs. React Native (`151 + 4 N/A`) platform adaptation matrices. | `--platform <web\|native>` | Web covers `136 + 15 + 4 = 155` including `120, 146, 149, 151`; Native covers `136 + 15 = 151` AND asserts `120, 146, 149, 151` are strictly `NOT_APPLICABLE` (`WEB_ONLY`) with zero Native visual artboards. | Pass `155` Web / `151+4` Native; Fail Native visual frame added for `Kbd 120`. | Platform classification mismatch by `EVRA-COMP-XXX` |
| **`verify_design_patterns.py`** | Verify application composition patterns (`TASK-1020`) & prototypes reference only canonical `EVRA-COMP-XXX` components. | `docs/06-figma-design/patterns/`, `prototypes/PROTOTYPE-INDEX.md` | Pattern specs reference valid `EVRA-COMP-001`–`155` IDs (no invented rogue components); Light/Dark exports exist; zero relative link errors. *(Note: invoked stand-alone or wired under `verify_figma_evidence.py --phase patterns`.)* | Pass 5 pattern specs; Fail invented `EVRA-COMP-999` or missing template PNGs. | Pattern filename + invalid component ID / link |

---

## 9. Consolidated Risks & Governance Consequences

| Risk ID | Summary | Linked Decision | Impact if Unmitigated | Mitigation |
|---|---|---|---|---|
| `RISK-FP-GOV-01` | Executing `TASK-1001` before Maintainer resolves `DEC-FP-004` (`8` vs `5` Pilots) or `06-`/`05-` prefix collisions (`GAP-DES-001`, Note: `05-FLOWPILOT-MAINTAINER-DECISION-PACKAGE.md` shares `05-` prefix with planned `TASK-1001` `05-FIGMA-DESIGN-GOVERNANCE.md`) | `DEC-FP-004`, `005` | Rework across Pilot & documentation numbering | Hold `TASK-1001` behind `DEC-FP-005` Scope 5 gate; assign `TASK-1001` output clean unique filename or resolve prefix in `TASK-1001` |
| `RISK-FP-GOV-02` | Symlink rejection in `TaskManager.java:251-265` breaks naive `.flowpilot/tasks/` symlinks | `DEC-FP-005` (Scope 3) | `flowpilot validate` crashes with `Path escapes tasks root via symlink` | Adopt Option 6A (`paths.tasks_dir: docs/06-figma-design/tasks`) OR Option 6B with strict SHA-256 copy sync verifier |
| `RISK-FP-GOV-03` | `project.java_version` omitted on non-Java config | `DEC-FP-005` (Scope 1) | `ProjectManager` rejects `project.yaml` | Populate required 7 fields per verified `ProjectConfig.ProjectMetadata` contract |
| `RISK-FP-GOV-04` | Proposed `scripts/verify_*.py` vs `TASK-1003`+ filename variance | `DEC-FP-005` (Scope 4) | `CommandVerifier` hits missing script path | Provide shared core + exact CLI compatibility entrypoints per Section 8 |
| `RISK-FP-GOV-05` | Omitting `--non-interactive` or misreading `HYBRID` priority pause (`ApprovalManager.java:285`) | `DEC-FP-002`, `005` | Stalled CLI stdin or unexpected pauses on `HIGH` tasks | Document `flowpilot approve` / `resume` workflow and inspect exact `require_approval_when` rules before `TASK-1001` |

---

## 10. Maintainer Sign-Off & Explicit Authorization Sheet (`DEC-FP-001`–`DEC-FP-005`)

> [!NOTE]
> **Rulings Recorded from Explicit Maintainer Instruction (`2026-12-18`):** All rulings below reflect the explicit `EVRA UI FLOWPILOT WORKSPACE INITIALIZATION` instruction supplied by Maintainer `Ezhil` on `2026-12-18`. Scopes `5` and `6` remain explicitly **`NOT AUTHORIZED`**.

| Decision ID | Topic | Recommended Option | Maintainer Ruling (`Ezhil`) | Status | Decision Date |
|---|---|---|---|---|---|
| **`DEC-FP-001`** | Task & Phase Naming (`TASK-1000`–`1026`, `PHASE-00`–`06`) | Option A (Retain) | **APPROVE OPTION A** | `APPROVED` | `2026-12-18` |
| **`DEC-FP-002`** | Execution-Mode Matrix (`13 MANUAL / 11 HYBRID / 3 AUTOMATIC` + `PHASE-05` gate) | Option A (Approve split) | **APPROVE OPTION A** *(with explicit `PHASE-05` gate)* | `APPROVED` | `2026-12-18` |
| **`DEC-FP-003`** | Visual Evidence Storage Policy (`.png`/`.md` in Git, `.fig` external) | Option A (`.png` Git / `.fig` ext) | **APPROVE OPTION A** | `APPROVED` | `2026-12-18` |
| **`DEC-FP-004`** | Pilot Component Cohort (`8` comps per `EVRA-DOC-630` vs historical `5`) | Option A (`8` Pilot comps) | **APPROVE OPTION A** | `APPROVED` | `2026-12-18` |
| **`DEC-FP-005` Scope 1** | Authorize creating `.flowpilot/project.yaml` + rules/templates | Option A *(after `001`–`004`)* | **APPROVED** | `APPROVED` | `2026-12-18` |
| **`DEC-FP-005` Scope 2** | Authorize creating sequential workflow YAML | Option A *(after Scope 1)* | **APPROVED** | `APPROVED` | `2026-12-18` |
| **`DEC-FP-005` Scope 3** | Authorize `phase-00/`–`phase-06/` layout (`Option 6A`) | **Option 6A** | **APPROVED (`Option 6A`)** | `APPROVED` | `2026-12-18` |
| **`DEC-FP-005` Scope 4** | Authorize implementing deterministic `scripts/verify_*.py` suite | Option A *(after `001`–`004`)* | **APPROVED** | `APPROVED` | `2026-12-18` |
| **`DEC-FP-005` Scope 5** | Authorize executing **`TASK-1001`** *(separate gate after `validate` passes)* | **Withheld (`NOT AUTHORIZED`)** | **NOT AUTHORIZED** | `DEFERRED` | `2026-12-18` |
| **`DEC-FP-005` Scope 6** | Authorize downstream **`TASK-1002`–`TASK-1026`** progression | **Withheld (`NOT AUTHORIZED`)** | **NOT AUTHORIZED** | `DEFERRED` | `2026-12-18` |
| **`DEC-FP-006`** | Figma-Free Local Visual UI/UX Design Workbench (`TASK-1002`–`1026` documentation & local SVG/HTML/PNG visual pipeline) | Option A (Local SVG/HTML Studio + Rendered PNGs) | **APPROVED (`"without figma... first change full doc"`)** | `APPROVED` | `2026-12-18` |

### 10.1 `DEC-FP-006` — Figma-Free Local Visual UI/UX Design Workbench Binding
Following Maintainer `Ezhil` direction on `2026-12-18` to build EVRA UI's visual UI/UX designs **without requiring manual Figma Free clicks**:
1. **Primary Design Authoring Medium:** Standalone SVG visual artboards (`docs/06-figma-design/assets/`), W3C DTCG JSON token manifests, interactive browser-viewable HTML/CSS/JS showcase & clickable UX prototype flows (`docs/06-figma-design/showcase/`, `docs/06-figma-design/prototypes/`), and browser-rendered PNG visual evidence (`docs/06-figma-design/evidence/`).
2. **Figma Compatibility Preserved:** Generated SVG artboards and W3C token JSON remain cleanly importable if Figma is ever used later, while zero `figma.com` URLs or `.fig` binaries are required for `TASK-1002`–`1026` completion.
3. **Immutable Boundaries Preserved:** All `155` canonical IDs (`EVRA-COMP-001`–`155`), `8` domains, `8` Pilot anchors, `4` `WEB_ONLY` exclusions, `M057-RUN-01`–`04 = NOT_TESTED`, and **`M05.9` runtime `packages/` implementation = `NOT AUTHORIZED`** remain unchanged. Interactive HTML/CSS/JS showcase artifacts live strictly inside `docs/06-figma-design/` for visual design inspection only.

**Authorization Record:** Supplied via direct Maintainer instruction (`Ezhil`) for workspace initialization run on `2026-12-18` *(no handwritten/invented signature artifact claimed)*.

### Explicitly Excluded Authorizations (Remain Locked)
- **`M05.9` Runtime Implementation (React / React Native / CSS / Package Init):** **`NOT AUTHORIZED`** (requires dedicated Phase 06+ engineering authorization after Figma design closure).
- **Runtime Test Gates `M057-RUN-01`–`04`:** Strictly preserved **`NOT_TESTED`**.
- **Git Commit / Push Operations:** **`NOT AUTHORIZED`** during decision preparation.
