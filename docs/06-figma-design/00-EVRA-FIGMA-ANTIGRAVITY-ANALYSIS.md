# EVRA UI Design Workflow Feasibility Analysis — FLOWPILOT, Antigravity & Figma Free

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-627` |
| **Title** | EVRA UI Design Workflow Feasibility Analysis — FLOWPILOT, Antigravity & Figma Free |
| **Version** | `0.1.0` |
| **Status** | `DRAFT` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Software Architect, AI Agent Orchestration Engineer & Design Systems Analyst |
| **Reviewer** | `Ezhil` *(Maintainer Gate)* |
| **Purpose** | Evaluate technical feasibility, automation boundaries, and sequential task orchestration for executing EVRA UI's full Figma Free design system (`155` components) inside `ezhilselvan1109/evra-ui` using external orchestrator `ezhilselvan1109/flowpilot` (`v1.0.1`) and Google Antigravity IDE / CLI (`agy`). |
| **Scope** | Pre-implementation EVRA UI design workflow architecture on `dev/figma-design` orchestrated via external FLOWPILOT `--workspace`; strictly excludes modifying FLOWPILOT core code, editing live Figma files, using Figma MCP, or authorizing `M05.9` runtime code. |
| **Related Documents** | [00-PHASE-05-DESIGN-FOUNDATION-GOVERNANCE.md](../05-foundation/00-PHASE-05-DESIGN-FOUNDATION-GOVERNANCE.md), [01-COLOR-PALETTE-AND-SEMANTIC-TOKENS.md](../05-foundation/01-COLOR-PALETTE-AND-SEMANTIC-TOKENS.md), [01-MASTER-155-COMPONENT-TOKEN-MAPPING-MATRIX.md](../05-foundation/component-token-mapping/01-MASTER-155-COMPONENT-TOKEN-MAPPING-MATRIX.md), [17-PHASE-05-FINAL-PROMOTION-VERIFICATION-REPORT.md](../05-foundation/17-PHASE-05-FINAL-PROMOTION-VERIFICATION-REPORT.md), [04-M2-3-UPDATED-DOCUMENT-REGISTRY.md](../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/99-registers/04-M2-3-UPDATED-DOCUMENT-REGISTRY.md) |

## Change History

| Version | Date | Author | Summary of Change | Approval Status |
|---|---|---|---|---|
| `0.1.0` | `2026-12-17` | Principal Software Architect & Design Systems Analyst | Authored EVRA UI design workflow feasibility analysis (`EVRA-DOC-627`) inside `evra-ui` (`dev/figma-design`) preserving strict external orchestrator separation from `flowpilot` (`e88c2bb`). | `DRAFT` |

---

> [!NOTE]
> **Historical Feasibility Record (`DEC-FP-006` Update, `2026-12-18`):** This analysis originally evaluated manual Figma Free authoring (`TASK-1000`–`1026`). Per Maintainer decision **`DEC-FP-006`** ([05-FLOWPILOT-MAINTAINER-DECISION-PACKAGE.md](./05-FLOWPILOT-MAINTAINER-DECISION-PACKAGE.md)), active design execution (`TASK-1002`–`1026`) now uses the **Figma-Free Local Visual UI/UX Workbench** (SVG artboards, interactive HTML/CSS/JS showcase & prototypes, W3C token JSON, and browser-rendered PNG evidence) inside `docs/06-figma-design/`, while preserving this document intact for provenance.

## 1. Executive Summary

EVRA UI's design-system orchestration lives **entirely inside the `evra-ui` repository** (`d:\learning\evra-ui`, branch `dev/figma-design`), while **`flowpilot` (`d:\learning\flowpilot`, `v1.0.1` @ `e88c2bb`) serves solely as the external orchestrator tool** invoked with `--workspace d:\learning\evra-ui`. Zero EVRA design tasks, design assets, or project configs belong inside the `flowpilot` framework repository.

Inspection of both repositories confirms FLOWPILOT (`v1.0.1`, Java 21 LTS) **can reliably orchestrate EVRA UI's sequential Figma Free design workflow** within verified code boundaries:

1. **What FLOWPILOT Orchestrates Externally Today (`VERIFIED`):** Strict single-task sequential DAG execution (`TaskGraph`, `max_parallel_tasks: 1`), deterministic secret-redacted prompt assembly (`DefaultPromptEngine`), workspace-contained Antigravity CLI dispatch (`AntigravityCliAdapter` targeting `agy.exe 1.5.30` with `--add-dir d:\learning\evra-ui`), independent file-existence + allowlisted Python verification (`FileExistsVerifier` + `CommandVerifier`), human-in-the-loop `MANUAL`/`HYBRID` approval gates (`ApprovalManager`, exit code `3`), SQLite WAL checkpoints (`CheckpointRecoveryService` inside `<workspace>/.flowpilot/state.db`), and append-only audit logs.
2. **Critical Implementation Constraints Discovered by FLOWPILOT Source Inspection (`VERIFIED`):**
   - `TaskId.java:12` enforces regex `TASK-\d{3,4}` (`TASK-000`–`TASK-9999`), rejecting non-numeric IDs (`D00`, `TASK-EVRA-001`, `TASK-EVRA-COMP-*`). Mapping Design Stages `D00`–`D10` to numeric IDs `TASK-1000`–`TASK-1026` under `tasks/phase-00/`..`phase-10/` works cleanly with `flowpilot` `v1.0.1` with zero core Java edits.
   - `ProjectConfig.java:56-67` requires all paths in `.flowpilot/project.yaml` (`docs_dir`, `tasks_dir`, `workflows_dir`, `skills_dir`, `rules_dir`, `templates_dir`, `database_file`, `logs_dir`) to stay strictly contained inside `evra-ui` — meaning portable `skills/` (`flowpilot-skills-v1.0.1`) and EVRA `.flowpilot/` configuration live inside `evra-ui`, while `flowpilot-cli-1.0.1.jar` runs cleanly from `d:\learning\flowpilot\bin\flowpilot.cmd --workspace d:\learning\evra-ui`.
   - `CliEngineContext.java:106` currently passes `List.of()` for `completedDependencies` into `PromptContextRequest`, and `optionalSessionId` is not chained across distinct `TASK-XXX` nodes. Upstream handoffs must explicitly reference workspace file paths inside `# Instructions` / `# Scope`.
   - `PromptContextAssembler.java:61` defaults omitted `# Technical Requirements` to Java 21/Maven prose, requiring explicit design-system technical requirements in every EVRA task file.
   - `FileExistsVerifier` verifies file existence and non-zero size (`> 0` bytes), not SVG XML, JSON contrast, CSV `155`-row completeness, or Markdown links; standalone allowlisted `python` scripts under `# Verification Commands` (zero shell pipes/`&&`/`>`) close this gap cleanly without changing FLOWPILOT Java code.
3. **Antigravity & Figma Free Boundary (`VERIFIED` / `UNVERIFIED`):**
   - Antigravity (`agy` CLI / IDE) **cannot directly edit `.fig` files** (Figma MCP excluded; `AntigravityIdeUiAdapter` is disabled `experimental: true` per `DOC-403`).
   - Antigravity produces Markdown component blueprints, standalone hex-resolved SVGs, W3C/EVRA JSON token specs, and CSV trackers in `evra-ui`; FLOWPILOT pauses at `MANUAL` gates while the Maintainer manually imports SVGs into Figma Free, builds native Auto Layout Components/Variants/Variables/Prototypes, stores signed evidence checklists + PNG exports in Git, and approves progression (`flowpilot approve`). Current Figma Starter numeric quota limits remain **`UNVERIFIED`**.

**Conclusion:** Orchestrating `27` sequential tasks (`D00`–`D10` mapped to `TASK-1000`–`TASK-1026`) inside `evra-ui` (`dev/figma-design`) using external `d:\learning\flowpilot\bin\flowpilot.cmd --workspace d:\learning\evra-ui` is **feasible today without modifying `flowpilot`**, keeping visual authority cleanly in Figma Free.

---

## 2. Purpose and Scope

### 2.1 Purpose
Assess technical feasibility, two-repo workspace separation, Antigravity + FLOWPILOT boundaries, Figma Free manual workflows, asset verification, domain batching (`155` components), risks, and pending Maintainer decisions for EVRA UI's Figma design phase.

### 2.2 Scope
- **In Scope:** External FLOWPILOT CLI orchestration (`flowpilot` @ `e88c2bb`) pointed via `--workspace` at `evra-ui` (`dev/figma-design` branched from `dev/create-document` @ `3702b77`), Antigravity CLI capabilities (`DOC-402`), Figma Free manual workflow assessment, `D00`–`D10` roadmap, and verification architecture.
- **Out of Scope:** Modifying FLOWPILOT Java/Maven/adapter/workflow source, creating actual `TASK-*.md` or `.flowpilot/project.yaml` files before Maintainer decision approval, editing Figma files, invoking Figma MCP, or authorizing EVRA UI `M05.9` runtime code.

---

## 3. Repository Baseline and Source Inventory

### 3.1 EVRA UI Target Repository (`evra-ui` — Design & Docs Home)
- **Active Branch:** `dev/figma-design` (created from `dev/create-document` @ `3702b7777ba3b934285260580f7fb882bb97eb1e`, Phase 05 formally **`CLOSED`** via `EVRA-DOC-625` / `EVRA-DOC-626`).
- **Frozen Inventory (`dbf28327`):** `155` canonical components (`EVRA-COMP-001`–`155`), `50` categories (`CAT-001`–`050`), `8` domains (`01-foundation`: `18` `001–018`; `02-forms`: `34` `019–052`; `03-navigation`: `11` `053–063`; `04-data-display`: `24` `064–087`; `05-feedback`: `14` `088–101`; `06-advanced-layout`: `13` `102–114`; `07-specialized`: `18` `115–132`; `08-infrastructure`: `23` `133–155`).
- **Approved Architecture & Platform Splits:** `35` `STYLED_ONLY`, `33` `STYLED_WITH_BASIC_BEHAVIOR`, `87` `HEADLESS_AND_STYLED` (`EVRA-ADR-003`); `136` `SHARED_CONTRACT_WEB_NATIVE`, `15` `WEB_PRIMARY_NATIVE_ADAPTED`, `4` `WEB_ONLY` (`Kbd` `120`, `SkipLink` `146`, `ClientOnly` `149`, `ThemeInitScript` `151` per `EVRA-DOC-151`).
- **Approved Phase 05 Token System (`EVRA-DOC-588`–`624`):** `145` Layer 1 hex primitives (`13` families × `11` shades + `White`/`Black`), `182` Layer 2 semantic roles (`84` Light/Dark colors + `98` non-color roles), `80` unique Layer 3 component slots, `DES-PROP-010` subtle-surface `text.muted` restriction (`4.35:1` -> use `text.secondary`).

### 3.2 External Orchestrator Inspected (`flowpilot` — Tool Only)
- **Inspected Repo & SHA:** [`ezhilselvan1109/flowpilot`](https://github.com/ezhilselvan1109/flowpilot) branch `dev` @ `e88c2bb7f51d8ded0f85c170e2c51e3d0851a1b3` (`v1.0.1`, packaged executable `flowpilot-cli/target/flowpilot-cli-1.0.1.jar` + `bin/flowpilot.cmd` verified present).
- **Inspected FLOWPILOT Files:**
  - Config & Specs: `flowpilot:.flowpilot/project.yaml`, `pom.xml`, `README.md`, `CONTRIBUTING.md`, `docs/02-architecture/01-SYSTEM-ARCHITECTURE.md`, `06-SECURITY-ARCHITECTURE.md`, `docs/03-workflow/01-WORKFLOW-ENGINE-SPEC.md`, `02-TASK-LIFECYCLE-SPEC.md`, `03-VERIFICATION-AND-RECOVERY-SPEC.md`, `docs/04-agent-integration/02-ANTIGRAVITY-CLI-SDK-INTEGRATION.md`, `03-ANTIGRAVITY-IDE-UI-AUTOMATION.md`, `docs/05-prompt-engineering/01-PROMPT-ENGINEERING-ARCHITECTURE.md`, `ADR-007`, `ADR-008`, `ADR-009`.
  - EVRA Planning Context Relocated into `evra-ui`: [`01-EVRA-UI-PROJECT-BRIEF.md`](./01-EVRA-UI-PROJECT-BRIEF.md) (`EVRA-DOC-628`, originally `flowpilot` `9c0ed60`), [`02-EVRA-FLOWPILOT-EXECUTION-PLAN.md`](./02-EVRA-FLOWPILOT-EXECUTION-PLAN.md) (`EVRA-DOC-629`, originally `flowpilot` `e88c2bb`).
  - Workflows, Templates & Skills: `workflows/sequential.yaml`, `manual.yaml`, `hybrid.yaml`, `.flowpilot/templates/task-template.md`, `prompt-template.md`, `.flowpilot/rules/verification-rules.md`, `security-policy.md`, `skills/project-planning/SKILL.md`, `task-planning/SKILL.md`, `task-verification/SKILL.md`.
  - Inspected Implementation Source: `AntigravityCliAdapter.java`, `StreamJsonParser.java`, `PythonSdkBridgeAdapter.java`, `AntigravityIdeUiAdapter.java`, `worker.py`, `TaskId.java`, `TaskParser.java`, `TaskGraph.java`, `TaskManager.java`, `ProjectManager.java`, `ProjectConfig.java`, `DefaultPromptEngine.java`, `PromptContextAssembler.java`, `DefaultWorkflowEngine.java`, `WorkflowParser.java`, `WorkflowValidator.java`, `CheckpointRecoveryService.java`, `DefaultVerificationEngine.java`, `FileExistsVerifier.java`, `CommandVerifier.java`, `CommandPolicy.java`, `SecurityPolicyEnforcer.java`, `ExecutionStateManager.java`, `V001__initial_schema.sql`, `CliEngineContext.java`.

---

## 4. Verified FLOWPILOT Capabilities (Question Group A)

| # | Question | Verdict | Inspected Code / Spec Evidence | Notes for External `evra-ui` Usage |
|---|---|---|---|---|
| **A.1** | Orchestrate a documentation-only project? | **YES (`VERIFIED`)** | `ProjectConfig.java`, `TaskManager.java`, `FileExistsVerifier.java` | Language-agnostic workspace (`language: typescript`, `primary_doc_language: en`). `FileExistsVerifier` restricts `.java` in `PHASE-00` (`L44`). Must populate `# Technical Requirements` explicitly in every task to override `PromptContextAssembler.java:61`'s Java/Maven default prose. |
| **A.2** | Maintain a sequential design-task DAG? | **YES (`VERIFIED`)** | `TaskGraph.java:82–155,341–363`, `WorkflowValidator.java` | Validates missing deps, cycles, duplicates via Kahn sort (`PHASE-(\d+)` asc, then `TASK-(\d+)` asc). **Constraint:** `TaskId.java:12` strictly accepts `TASK-\d{3,4}` and `TaskManager.java` scans `tasks/phase-*/TASK-*.md`. |
| **A.3** | Enforce single active task at a time? | **YES (`VERIFIED`)** | `DefaultWorkflowEngine.java:511–639`, `workflows/sequential.yaml` (`max_parallel_tasks: 1`) | Single-threaded sequential loop protected by SQLite run leases (`workflow_runs.lease_owner`) and unique attempt `idempotency_key`. |
| **A.4** | Generate task-specific Antigravity prompts? | **YES (`VERIFIED`)** | `DefaultPromptEngine.java`, `PromptContextAssembler.java`, `TokenBudgeter`, `SecretRedactor` | Renders LF-normalized SHA-256-hashed prompts with P0–P3 token budgeting, rule checksums, constraints, expected files, and verification commands. |
| **A.5** | Preserve previous task outputs as later task context? | **PARTIAL (`VERIFIED GAP`)** | `PromptContextAssembler.java:133–150` vs **`CliEngineContext.java:106`** | `CliEngineContext` passes `List.of()` for `completedDependencies` at CLI runtime and does not chain `agy` `conversationId` across tasks. **Workaround:** Cite exact `evra-ui` workspace file paths in `# Scope` / `# Instructions` (`--add-dir d:\learning\evra-ui`). |
| **A.6** | Independently verify expected Markdown & SVG artifacts? | **PARTIAL (`VERIFIED` via Python scripts)** | `FileExistsVerifier.java:131–144`, `CommandVerifier.java:81–150`, `CommandPolicy.java:17–32` | Built-in `FileExistsVerifier` checks canonical containment, regular-file status, and size `> 0` bytes — not XML/SVG or Markdown syntax. `CommandVerifier` requires `>= 1` allowlisted command (`L82–86`) and runs tokenized `python <script.py>` commands cleanly (shell pipes/`&&`/`>` blocked). |
| **A.7** | Pause for Maintainer review? | **YES (`VERIFIED`)** | `DefaultWorkflowEngine.java:711–763`, `ApprovalManager`, `ExitCode.PAUSED_FOR_INPUT` (`3`) | `MANUAL` (or `HYBRID` gated) tasks pause in `WAITING_FOR_APPROVAL`, returning exit code `3` in `--non-interactive` CLI until `flowpilot approve --workspace d:\learning\evra-ui --run ... --task ...`. |
| **A.8** | Resume safely? | **YES (`VERIFIED`)** | `CheckpointRecoveryService.java:97–133+`, `DefaultWorkflowEngine.java:426–467` | Loads SQLite checkpoint, skips `COMPLETED`/`SKIPPED`, reconciles interrupted `RUNNING`/`SUBMITTED` states cleanly, and resumes from `READY` / `PAUSED_FOR_INTERVENTION`. |
| **A.9** | Maintain auditable design-task history? | **YES (`VERIFIED`)** | `V001__initial_schema.sql`, `ExecutionStateManager.java`, `ReportGenerator.java` | Persists `workflow_runs`, `task_executions`, `execution_attempts` (`prompt_hash`, `token_total`), `verification_reports`, `approval_records`, and `audit_events` inside `evra-ui/.flowpilot/state.db`. |
| **A.10** | Extensions or config changes required? | **IDENTIFIED (`6` items)** | `ProjectConfig.java:56–67`, `TaskId.java`, `CliEngineContext.java`, `workflows/sequential.yaml` | **Config-only inside `evra-ui`:** initialize `.flowpilot/`, `workflows/evra-design-sequential.yaml`, portable `skills/`, `scripts/verify_design_assets.py`, and numeric `TASK-1000`–`1026`. **`PROPOSED` future `flowpilot` Java edits:** wire `DependencySummary` in `CliEngineContext`, extend `TaskId` regex, remove Java fallback prose in `PromptContextAssembler`. |

---

## 5. Verified Antigravity Integration Capabilities (Question Group B)

Based on `flowpilot:docs/04-agent-integration/02-ANTIGRAVITY-CLI-SDK-INTEGRATION.md` (`DOC-402`), `03-ANTIGRAVITY-IDE-UI-AUTOMATION.md` (`DOC-403`), and inspected Java/Python adapters:

1. **Prompt Delivery (`VERIFIED`):** `AntigravityCliAdapter` invokes `agy.exe` (`1.5.30` resolved at `%USERPROFILE%\.gemini\bin\agy.exe`) with `--output-format stream-json --disable-slash-commands --sandbox --add-dir <realWorkspace> --print-timeout <N>s --print=<prompt>`. On Windows or for prompts `> 8,192` chars (or containing `"`, `\n`, `\r`), prompts stage safely to `<workspace>/.flowpilot/tmp-prompts/prompt-<id>.md` (`preparePromptArgument` `L312–338`), deleted in `finally`. `PythonSdkBridgeAdapter` requires `google-antigravity` (`ModuleNotFoundError` unverified locally); `AntigravityIdeUiAdapter` stays disabled (`allow_experimental_adapters: false`).
2. **Completion Identification (`VERIFIED`):** Virtual threads drain `stdout` NDJSON (`StreamJsonParser`: `init`, `step_update`, terminal `result`) and bounded `stderr` (`32 KB`). Completion requires `result.isSuccess()` AND `exitCode == 0`.
3. **Post-Execution Output Inspection (`VERIFIED`):** Files written inside `d:\learning\evra-ui` (`--add-dir`) persist directly for immediate `FileExistsVerifier` and `CommandVerifier` checks.
4. **Task-Specific Verification (`VERIFIED`):** Every task checks explicit `# Expected Files` and allowlisted Python validation scripts under `# Verification Commands`.
5. **Failure & Timeout Behavior (`VERIFIED`):** Timeouts/cancels run `destroyProcessTree()` (`2s` grace + `destroyForcibly()`), emit retryable failures into `RetryAndRecoveryEngine` (injecting last `80` lines of redacted errors on retry), and escalate exhausted/policy failures to `PAUSED_FOR_INTERVENTION`.
6. **Authenticated Local Tools (`VERIFIED`):** Live inference requires an authenticated local `agy` binary (`agy.exe 1.5.30`).
7. **Sufficiency for Design Artifacts (`VERIFIED`):** Sufficient for generating Markdown specs, hex-resolved SVGs, JSON token packs, CSV matrices, and Python validators inside `evra-ui`. (Raster PNG generation depends on optional headless Chromium/Pillow tooling if installed.)
8. **Human-Required Operations (`VERIFIED BOUNDARY`):** Neither Antigravity nor FLOWPILOT can manipulate Figma Free directly (`DOC-403` rejects UI automation/CDP hacks; Figma MCP excluded). Maintainer must manually import SVGs, build native Auto Layout Components/Variants/Variables/Prototypes in Figma, export PNG snapshots + checklists, and run `flowpilot approve`.

---

## 6. Figma Free Capability Assessment (Question Group C)

> [!IMPORTANT]
> Exact Figma Starter/Free plan ceilings and UI entitlements not verified against current official Figma documentation or live Maintainer account checks are labeled **`UNVERIFIED`**.

| Category | Capability / Action | Status | Implication for EVRA UI (`evra-ui`) |
|---|---|---|---|
| **Manual Native Figma Operations** | Frames, Auto Layout, Styles/Variables, Component Sets, Variants, Component Properties, Prototypes, SVG paste/drop, PNG/SVG/PDF manual export | `UNVERIFIED` exact plan quotas / Standard manual Figma editor UI | Maintainer performs `.fig` authoring manually during `MANUAL` gates; exact page caps, variable mode caps, version history retention, branching, and Dev Mode limits remain **`UNVERIFIED`** until checked in `TASK-1002`. |
| **Antigravity-Generated Repo Assets** | Markdown Figma build specs, hex-resolved `.svg` vectors/diagrams, `.json` tokens, `.csv` `155`-comp tracker, Python validators | **`VERIFIED` (`antigravity-cli`)** | Stored cleanly under `d:\learning\evra-ui\docs\06-figma-design\` and verified prior to manual Figma work. |
| **Importable into Figma UI** | Drag-and-drop / Place `.svg` vector paths and `.png` backdrops | Manual import (`UNVERIFIED` complex SVG filter edge cases) | Speeds up icon and layout stencil creation using exact `145` EVRA hexes. |
| **Requires Manual Native Conversion** | Rebuilding flat imported `<svg>` frames into Auto Layout stacks, Variable-bound fills/spacing, parameterized Component Sets/Variants, Text Styles | **100% Manual Human Activity** | Imported SVGs remain flat vector groups/frames until manually reconstructed into native Figma Components. |
| **Team Libraries / Publishing / Branching** | Cross-file Team Library publishing, Org Variables API, Branching | **`UNVERIFIED`** *(typically gated beyond Starter)* | Design workflow targets a **single consolidated `evra-ui.fig` master file** unless `TASK-1002` confirms broader multi-file entitlements. |

---

## 7. Manual Figma Workflow

1. **Automated Generation & Verification:** `flowpilot.cmd run --workspace d:\learning\evra-ui` dispatches Antigravity to emit Markdown Figma build guides, SVGs, JSON tokens, and CSV updates, verified deterministically by `FileExistsVerifier` + Python `CommandVerifier`.
2. **Pause Gate:** The dependent manual Figma gate (`execution_mode: MANUAL`) pauses at `WAITING_FOR_APPROVAL` (`ExitCode.PAUSED_FOR_INPUT = 3`).
3. **Human Figma Build Session:** Maintainer opens Figma Starter, imports verified SVGs, constructs native Figma Styles, Variables (`Light`/`Dark`), Auto Layout Component Sets, Variants, and Prototypes matching [`EVRA-DOC-588`](../05-foundation/01-COLOR-PALETTE-AND-SEMANTIC-TOKENS.md)–[`615`](../05-foundation/component-token-mapping/17-MAPPING-VALIDATION-AND-M05-6-COMPLETION-REPORT.md), exports verification PNG snapshots into `docs/06-figma-design/exports/`, and signs `docs/06-figma-design/manual-checkpoints/<TASK-ID>-EVIDENCE.md`.
4. **Resumption:** Maintainer runs `flowpilot approve --workspace d:\learning\evra-ui --run <runId> --task <taskId>` and `flowpilot resume --workspace d:\learning\evra-ui --run <runId>`.

---

## 8. Asset Generation and Import Assessment (Question Group D)

| Format | Generation Method | Figma Free Import | Post-Import Editability | Limitations | Verification (`VerificationEngine`) |
|---|---|---|---|---|---|
| **SVG (`.svg`)** | Generated directly by Antigravity (`#RRGGBB` resolved from `EVRA-DOC-588`) | Drag-and-drop / Paste SVG | **High vector editability** | **No Auto Layout, Variants, or Variable bindings** on import; CSS `var(--*)` & `<foreignObject>` fail/drop cleanly | Python `xml.etree.ElementTree` syntax, `viewBox`, forbid `<script>`/`var(--*)`, check hexes against `145` EVRA primitives |
| **PNG (`.png`)** | **Manual Figma frame export** (or optional local Playwright renderer if available) | Place Image backdrop / Git evidence | **Non-editable bitmap** | Rasterized; unsuitable as component source | Python PNG magic bytes (`89 50 4E 47`) & non-zero dimensions check |
| **PDF (`.pdf`)** | **Manual Figma export** for review packets | Limited static placement | Static only | Unsuitable for native component authoring | Non-empty `%PDF-` header check when exported |
| **Markdown Specs (`.md`)** | Generated by Antigravity (`EVRA-COMP-001`–`155`) | Side-by-side manual authoring guide | Full Git text diff | Not directly imported into Figma | Python check for `EVRA-COMP-NNN`, `8` states, Web/Native parity, `DES-PROP-010`, links |
| **JSON Tokens (`.json`)** | Generated from `EVRA-DOC-588`, `589`, `591`, `608`–`615` | Manual Variable entry reference | Structured JSON | No free Figma REST Variables API write access | Python JSON Schema + WCAG contrast math check (`>= 4.5:1`, `4.35:1` guard) |
| **CSV Tracker (`.csv`)** | Generated from canonical `155` inventory | Spreadsheet / tracking dashboard | Tabular CSV | Does not read `.fig` directly | Python `csv.DictReader` check for `155` unique IDs & `CAT-001`–`050` |
| **Component Reference Bundles** | `.md` + `.light.svg` + `.dark.svg` + `.json` + checklist | Import SVGs -> manually build native Component Set | Manually promoted to native Figma Components | Imported SVG vectors are **stencils only**, never native Variants | Automated repo bundle QA + mandatory human-signed evidence checklist |

---

## 9. EVRA UI Design Architecture & Sequencing Strategy (Question Group E)

1. **Workspace Isolation Rule:** `d:\learning\evra-ui` houses `.flowpilot/project.yaml`, `.flowpilot/rules/`, `.flowpilot/templates/`, `workflows/evra-design-sequential.yaml`, `skills/` (copied from `flowpilot` release skills), `tasks/phase-00/`..`phase-10/`, `scripts/verify_design_assets.py`, and `docs/06-figma-design/`. `d:\learning\flowpilot` stays clean and unmodified as the Java CLI tool (`bin\flowpilot.cmd --workspace d:\learning\evra-ui`).
2. **Triage of All `155` Canonical Components (`EVRA-COMP-001`–`155`):**
   - Visual/Interactive components follow `8`-state Light/Dark + Web/Native specs (`EVRA-DOC-599`–`615`).
   - `19` non-visual Domain `08` behavioral wrappers (`ThemeProvider`, `Portal`, `FocusScope`, `ClientOnly`, etc.) and `7` transparent layout containers + `BreakpointShow` receive **architecture/spacing schematic frames** in Figma rather than synthetic fills.
   - Strict platform fidelity (`EVRA-DOC-151`): `136` `SHARED_CONTRACT_WEB_NATIVE`, `15` `WEB_PRIMARY_NATIVE_ADAPTED`, `4` `WEB_ONLY` (`120`, `146`, `149`, `151` explicitly excluded from Native Figma frames).
3. **11-Stage Flow (`D00`–`D10`):** Baseline Inspection (`D00`) -> Governance & Live Figma Starter Audit (`D01`) -> Foundations (`D02`) -> Semantic Variables (`D03`) -> `5`-Component Pilot (`D04`) -> `10` Domain Batches (`D05`, max `20` comps/task) -> Web Adaptations (`D06`) -> React Native Adaptations (`D07`) -> Patterns & Templates (`D08`) -> Prototypes (`D09`) -> Design QA & Final Sign-off (`D10`).

---

## 10. Sequential Design Workflow Proposal

When initialized inside `d:\learning\evra-ui` (separate from FLOWPILOT's own `.flowpilot/project.yaml`), the proposed configuration uses:
- **`.flowpilot/project.yaml` (inside `evra-ui`):** `project.id: evra-ui-design`, `language: typescript`, `defaults.workflow: workflows/evra-design-sequential.yaml`, `defaults.execution_mode: MANUAL`, `defaults.preferred_adapter: antigravity-cli`, `defaults.allow_experimental_adapters: false`, `defaults.sandbox_enabled: true`, `verification.command_allowlist_prefixes: [python, git status, git diff]`.
- **`workflows/evra-design-sequential.yaml` (inside `evra-ui`):** `execution_strategy.type: STRICT_SEQUENTIAL_DAG`, `max_parallel_tasks: 1`, `deterministic_ordering: PHASE_ASC_THEN_TASK_ID_ASC`, `approval_policy.mode: HYBRID` (default `MANUAL`, only explicitly marked `D05` non-chart spec batches run `AUTOMATIC` with mandatory Python verification, and every manual Figma gate halts in `WAITING_FOR_APPROVAL`), `require_independent_verification: true`.

---

## 11. Proposed Phase and Task Roadmap (`D00`–`D10`)

Mapped cleanly onto `TASK-1000`–`TASK-1026` (`TaskId.java` `TASK-\d{3,4}`) and `PHASE-00`–`PHASE-10` (`TaskManager.java`):

| Stage | Task ID | Phase | Objective & Canonical Scope | Dependencies | Mode | Expected Artifacts (inside `evra-ui`) | Verification Method | Human Gate |
|---|---|---|---|---|---|---|---|---|
| `D00` | `TASK-1000` | `phase-00` | Audit Phase 05 baseline (`EVRA-DOC-587`–`626`) & lock `155`-comp design tracker CSV | `[]` | `MANUAL` | `docs/06-figma-design/01-BASELINE-AUDIT.md`, `155-COMPONENT-TRACKER.csv` | Python CSV `155`-row check | **Mandatory gate before D01** |
| `D01` | `TASK-1001` | `phase-01` | Design governance, Figma layer naming (`EVRA/<Dom>/<Comp>`), SVG rules & Python validator | `[TASK-1000]` | `MANUAL` | `docs/06-figma-design/02-FIGMA-GOVERNANCE.md`, `scripts/verify_design_assets.py` | Python validator self-check | Maintainer approves naming rules |
| `D01b` | `TASK-1002` | `phase-01` | **Manual Gate:** Audit Figma Starter account quotas & initialize master `.fig` pages | `[TASK-1001]` | `MANUAL` | `docs/06-figma-design/manual-checkpoints/D01-FIGMA-PLAN-AUDIT.md` | Python checks audit table filled | **Resolves Figma Starter `UNVERIFIED` caps** |
| `D02` | `TASK-1003` | `phase-02` | Generate Foundation Swatch Plates (`145` hexes, Type, Spacing, Radius, Elevation SVGs & JSON) | `[TASK-1002]` | `MANUAL` | `docs/06-figma-design/03-FOUNDATIONS.md`, `assets/foundations/*.svg`, `tokens/l1.json` | Python SVG/XML + `145` hex match | Reviewed before Figma build |
| `D02b` | `TASK-1004` | `phase-02` | **Manual Figma Gate:** Build native Color/Text/Effect Styles & Layout Grids | `[TASK-1003]` | `MANUAL` | `manual-checkpoints/D02-FOUNDATIONS-EVIDENCE.md`, `exports/D02/*.png` | Python PNG header + signed check | **Blocks D03 until Styles ready** |
| `D03` | `TASK-1005` | `phase-03` | Generate Light/Dark Semantic & Layer 3 Variable Spec (`182` L2 + `80` L3 + `4.35:1` guard) | `[TASK-1004]` | `MANUAL` | `docs/06-figma-design/04-VARIABLES-SPEC.md`, `tokens/l2.json`, `tokens/l3.json` | Python JSON + WCAG contrast math | **Blocks Pilot until Variables approved** |
| `D03b` | `TASK-1006` | `phase-03` | **Manual Figma Gate:** Configure native Figma Variable collections & Light/Dark frames | `[TASK-1005]` | `MANUAL` | `manual-checkpoints/D03-VARIABLES-EVIDENCE.md`, `exports/D03/*.png` | Python PNG header + signed audit | **Locks Variables across 155 comps** |
| `D04` | `TASK-1007` | `phase-04` | Pilot `5` Anchor Specs & SVGs (`Button` `011`, `Input` `025`, `Tabs` `057`, `Card` `069`, `Alert` `088`) | `[TASK-1006]` | `MANUAL` | `components/pilot/*.md`, `assets/pilot/*.svg` | Python SVG + `8`-state table check | Maintainer reviews pilot output |
| `D04b` | `TASK-1008` | `phase-04` | **Manual Figma Gate:** Build `5` native Pilot Component Sets in Figma & validate workflow | `[TASK-1007]` | `MANUAL` | `manual-checkpoints/D04-PILOT-EVIDENCE.md`, `exports/D04/*.png` | Python checks `5/5` PNG proofs | **Pilot Sign-off before 150-comp batches** |
| `D05.1` | `TASK-1009` | `phase-05` | Domain 01 Foundation (`17` remaining comps of `001`–`018` excl. `011` + Domain 01 icons SVG) | `[TASK-1008]` | `AUTOMATIC` | `components/domain-01/*.md`, `assets/domain-01/*.svg` | Python SVG + `001–018` check | Gated at D05b (`HYBRID`) |
| `D05.2` | `TASK-1010` | `phase-05` | Domain 02 Forms Batch A (`19` comps of `019`–`038` excl. `025`) | `[TASK-1009]` | `AUTOMATIC` | `components/domain-02a/*.md`, `assets/domain-02a/*.svg` | Python SVG + `4.35:1` guard | Gated at D05b (`HYBRID`) |
| `D05.3` | `TASK-1011` | `phase-05` | Domain 02 Forms Batch B (`14` comps: `039`–`052` pickers/uploads/rich inputs) | `[TASK-1010]` | `AUTOMATIC` | `components/domain-02b/*.md`, `assets/domain-02b/*.svg` | Python SVG + spec check `039–052` | Gated at D05b (`HYBRID`) |
| `D05.4` | `TASK-1012` | `phase-05` | Domain 03 Navigation (`10` remaining comps of `053`–`063` excl. `057`) | `[TASK-1011]` | `AUTOMATIC` | `components/domain-03/*.md`, `assets/domain-03/*.svg` | Python SVG + `DES-PROP-004` check | Gated at D05b (`HYBRID`) |
| `D05.5` | `TASK-1013` | `phase-05` | Domain 04 Data Display Batch A (`17` comps of `064`–`081` excl. `069`) | `[TASK-1012]` | `AUTOMATIC` | `components/domain-04a/*.md`, `assets/domain-04a/*.svg` | Python SVG + subtle-surface check | Gated at D05b (`HYBRID`) |
| `D05.6` | `TASK-1014` | `phase-05` | Domain 04 Charts & Visualizations (`6` chart families `EVRA-COMP-082`–`087`) | `[TASK-1013]` | `MANUAL` | `components/domain-04b/*.md`, `assets/domain-04b/*.svg` | Python checks `chart.1–8` + SVG patterns | **CRITICAL/MANUAL**: colorblind gaps |
| `D05.7` | `TASK-1015` | `phase-05` | Domain 05 Feedback (`13` remaining comps of `088`–`101` excl. `088`) | `[TASK-1014]` | `AUTOMATIC` | `components/domain-05/*.md`, `assets/domain-05/*.svg` | Python SVG + scrim/elevation check | Gated at D05b (`HYBRID`) |
| `D05.8` | `TASK-1016` | `phase-05` | Domain 06 Advanced Layout (`13` comps `EVRA-COMP-102`–`114`) | `[TASK-1015]` | `AUTOMATIC` | `components/domain-06/*.md`, `assets/domain-06/*.svg` | Python checks `DES-PROP-003` detents | Gated at D05b (`HYBRID`) |
| `D05.9` | `TASK-1017` | `phase-05` | Domain 07 Specialized (`18` comps `EVRA-COMP-115`–`132`, incl. `Kbd` `120`) | `[TASK-1016]` | `AUTOMATIC` | `components/domain-07/*.md`, `assets/domain-07/*.svg` | Python checks `WEB_ONLY` `120` flag | Gated at D05b (`HYBRID`) |
| `D05.10` | `TASK-1018` | `phase-05` | Domain 08 Infrastructure (`23` comps `EVRA-COMP-133`–`155`, `19` non-visual schematics) | `[TASK-1017]` | `AUTOMATIC` | `components/domain-08/*.md`, `assets/domain-08/*.svg` | Python checks `19` schematic markers | Feeds into D05b Gate |
| `D05b` | `TASK-1019` | `phase-05` | **Manual Figma Gate:** Construct remaining `150` native Component Sets & export proofs | `[TASK-1018]` | `MANUAL` | `manual-checkpoints/D05-155-EVIDENCE.md`, `exports/D05/*.png` | Python verifies `155/155` CSV + PNGs | **Mandatory `155`-Comp Figma Gate** |
| `D06` | `TASK-1020` | `phase-06` | Web Platform Adaptations (`focus-visible`, `forced-colors` `A11Y-011`, `4` `WEB_ONLY`) | `[TASK-1019]` | `MANUAL` | `docs/06-figma-design/06-WEB-ADAPTATIONS.md`, `assets/web/*.svg` | Python validates `155` Web matrix | Maintainer reviews Web frames |
| `D07` | `TASK-1021` | `phase-07` | React Native Adaptations (`44pt`/`48dp` targets, SafeArea, `allowFontScaling`, `4` exclusions) | `[TASK-1020]` | `MANUAL` | `docs/06-figma-design/07-NATIVE-ADAPTATIONS.md`, `assets/native/*.svg` | Python checks `151` RN + `4` `N/A` | Maintainer reviews Mobile frames |
| `D08` | `TASK-1022` | `phase-08` | Page Patterns & Responsive Templates Specs + SVG Wireframes | `[TASK-1021]` | `MANUAL` | `docs/06-figma-design/08-PATTERNS.md`, `assets/patterns/*.svg` | Python validates canonical IDs + SVG | Reviewed before Figma Templates |
| `D08b` | `TASK-1023` | `phase-08` | **Manual Figma Gate:** Assemble Page Patterns using native Figma Component instances | `[TASK-1022]` | `MANUAL` | `manual-checkpoints/D08-PATTERNS-EVIDENCE.md`, `exports/D08/*.png` | Python PNG + checklist validation | Human layout & theme review |
| `D09` | `TASK-1024` | `phase-09` | Interactive Prototype Flow Spec & Manual Figma Prototype Wiring Gate | `[TASK-1023]` | `MANUAL` | `docs/06-figma-design/09-PROTOTYPES.md`, `manual-checkpoints/D09-EVIDENCE.md` | Python validates flow spec + evidence | Maintainer tests Figma prototypes |
| `D10a` | `TASK-1025` | `phase-10` | Comprehensive Design QA Audit (`155/155` tracker, WCAG audit, link/SVG/PNG verification) | `[TASK-1024]` | `MANUAL` | `docs/06-figma-design/10-DESIGN-QA-REPORT.md` | Python `--all` full audit exit `0` | Independent QA pass before sign-off |
| `D10b` | `TASK-1026` | `phase-10` | Final Figma Design Sign-Off & Handover *(Does NOT unlock `M05.9` code)* | `[TASK-1025]` | `MANUAL` | `docs/06-figma-design/11-FIGMA-SIGN-OFF-REPORT.md` | Python checks zero Critical gaps | **Final Maintainer `approve` gate** |

---

## 12. Mermaid Architecture Diagram & Execution Boundaries

```mermaid
flowchart TB
    M["Maintainer (Human Decision & Figma Author)"]
    FP["External FLOWPILOT CLI (d:/learning/flowpilot --workspace d:/learning/evra-ui)"]
    DAG["TaskGraph (Kahn Sequential DAG, TASK-1000..1026)"]
    PE["PromptEngine & TokenBudgeter (LF UTF-8 + SecretRedactor)"]
    AGY_AD["AntigravityCliAdapter (agy --print= --output-format stream-json --sandbox)"]
    AGY["Google Antigravity Agent (--add-dir d:/learning/evra-ui)"]
    WS["evra-ui Workspace (docs/06-figma-design/, SVGs, JSON tokens, CSV tracker)"]
    VER["Independent Verifier (FileExistsVerifier + CommandVerifier -> Python QA)"]
    DB[("SQLite WAL (evra-ui/.flowpilot/state.db) + JSONL Logs")]
    FIGMA["Manual Figma Free Session (Place SVG, Build Auto Layout, Variants, Variables, Prototypes)"]
    EVID["Signed Figma Checklists & Exported PNG Proofs (evra-ui)"]

    M -->|"flowpilot run / approve / resume"| FP
    FP --> DAG
    DAG -->|"1 READY task"| PE
    FP -->|"ApprovalManager (MANUAL pause -> Exit 3)"| M
    PE -->|"RenderedPrompt (redacted)"| AGY_AD
    AGY_AD -->|"Subprocess + stream-json"| AGY
    AGY -->|"Writes files inside evra-ui"| WS
    AGY -->|"AgentOutcome"| FP
    FP -->|"Mandatory VERIFYING gate"| VER
    WS --> VER
    VER -->|"VerificationReport (PASS / FAIL)"| FP
    FP <-->|"Checkpoints, Leases, Idempotency, Audit"| DB
    VER -->|"PASS unlocks MANUAL Figma gate"| FIGMA
    WS -->|"Specs, SVGs & JSON imported manually"| FIGMA
    FIGMA -->|"Human exports PNGs & logs checklist"| EVID
    EVID -->|"Python evidence check + flowpilot approve"| M
```

- **Two-Repo Boundary:** `flowpilot` executes CLI commands solely as an external binary (`bin\flowpilot.cmd --workspace d:\learning\evra-ui`); all project state (`state.db`), tasks, workflows, rules, design docs, SVGs, and Figma evidence remain inside `evra-ui`.
- **Automation vs Manual Figma Boundary:** Automated AI tasks never claim Figma completion; human Maintainer reconstructs native Auto Layout Components, Variants, Variables, and Prototypes inside Figma Free so Figma remains the visual source of truth.
- **Recovery Boundary:** Failures retry (`max_retries: 2`) with last `80` redacted diagnostic lines or halt safely in `PAUSED_FOR_INTERVENTION` for deterministic SQLite `flowpilot resume`.

---

## 13. Automation and Human Responsibility Matrix

| Activity | Primary Owner | Verifier | Automated? |
|---|---|---|---|
| Sequential DAG, run lease, prompt hashing, SQLite checkpoint/audit | External FLOWPILOT CLI | SQLite WAL + `WorkflowValidator` | **Yes (`100%`)** |
| Author component Figma blueprints (`.md`), `<svg>` stencils, `.json` tokens, `.csv` tracker | Antigravity (`agy` CLI) | `FileExistsVerifier` + Python QA | **Yes (`Antigravity CLI`)** |
| Validate SVG XML, `145` hex compliance, `DES-PROP-010`, `155`-row CSV, PNG headers | FLOWPILOT `CommandVerifier` | `python scripts/verify_design_assets.py` | **Yes (`Deterministic`)** |
| Import `.svg` -> construct native Figma Component Sets, Variants, Auto Layout, Variable modes | **Maintainer (Human)** | Manual Figma inspection + PNG proofs | **No (Strictly Manual)** |
| Wire interactive Figma Prototypes & execute final Design Sign-Off (`TASK-1026`) | **Maintainer (Human)** | Signed evidence + `flowpilot approve` | **No (Explicit CLI `approve`)** |

---

## 14. Design Artifact Verification Strategy

Every task `TASK-1000`–`TASK-1026` executes allowlisted `python scripts/verify_design_assets.py ...` commands under `# Verification Commands` (zero shell metacharacters `|`, `&`, `;`, `>`, `$(`):
1. **Markdown Spec Validator:** Checks `EVRA-COMP-NNN`, all `8` visual states, Web vs Native delta, `DES-PROP-010` subtle-surface guard, and relative links.
2. **SVG Structural & Hex Validator:** Checks `xml.etree.ElementTree`, valid `viewBox`, zero `<script>` / `<foreignObject>` / `var(--*)`, and `100%` `#RRGGBB` membership in `EVRA-DOC-588`'s `145` primitives.
3. **JSON Token & Contrast Verifier:** Confirms Light/Dark `84`-key parity and WCAG 2.2 AA contrast ratios.
4. **CSV `155`-Row Tracker Audit:** Confirms `155` unique IDs (`EVRA-COMP-001`–`155`), domains `01`–`08`, categories `CAT-001`–`050`, and `4` `WEB_ONLY` exclusions (`120`, `146`, `149`, `151`).
5. **Manual Figma Evidence Audit:** Verifies completed checkboxes and valid `PNG` magic bytes (`89 50 4E 47`) on exported Figma visual proofs before unlocking dependent phases.

---

## 15. Risk Register

| Risk ID | Risk Description | Likelihood | Impact | Mitigation | Evidence Status |
|---|---|---|---|---|---|
| **`RISK-FP-01`** | **Figma Starter Quota Exhaustion** (page/variable-mode caps) | Medium | High | Audit live account quotas upfront in `TASK-1002`; design single master `evra-ui.fig` unless multi-file verified. | **`UNVERIFIED`** |
| **`RISK-FP-02`** | **No Figma MCP / Live `.fig` Inspection** | Certain | Medium | Mandatory manual Figma checkpoints (`D02b`, `D03b`, `D04b`, `D05b`, `D08b`, `D09`) with PNG proofs. | **`VERIFIED`** |
| **`RISK-FP-03`** | **Manual Effort Across `155` Components** | High | High | `5`-comp Pilot (`D04`) + `10` domain batches (`D05`) reusing native base Variants. | **`PROPOSED`** |
| **`RISK-FP-04`** | **SVG CSS Var / Filter Drop on Import** | High | Medium | Require resolved hexes & ban `var(--*)`/`<foreignObject>` via Python SVG validator. | **`VERIFIED`** |
| **`RISK-FP-05`** | **Inconsistent Native Figma Components** | Medium | High | Strict layer/property naming contract (`TASK-1001`) checked at `D04b`/`D05b`. | **`PROPOSED`** |
| **`RISK-FP-06`** | **Token Drift vs `EVRA-DOC-588`–`615`** | Medium | High | Generate JSON/SVG fills directly from `EVRA-DOC-588`–`615` + CSS/TS token names in checklists. | **`VERIFIED`** |
| **`RISK-FP-07`** | **Engineering Spec vs Visual Mismatch** | Medium | Medium | Automated `DES-PROP-010` (`4.35:1`) & `WEB_ONLY` Python assertions pre-Figma import. | **`VERIFIED`** |
| **`RISK-FP-08`** | **Inter-Task Context Loss (`CliEngineContext.java:106`)** | High | Medium | Cite exact workspace paths in `# Instructions` (`--add-dir d:\learning\evra-ui`). | **`VERIFIED`** |
| **`RISK-FP-09`** | **Human Approval Bottleneck** | High | Medium | `MANUAL` on foundations/Figma gates; `AUTOMATIC` inside `HYBRID` for `D05` non-chart batches. | **`VERIFIED`** |
| **`RISK-FP-10`** | **Lost Unversioned Figma Free Work** | Medium | High | Periodic local `.fig` backups recorded alongside Git PNG proofs in manual checkpoints. | **`UNVERIFIED`** |
| **`RISK-FP-11`** | **False Completion Claims Before Figma Build** | Medium | High | Split AI asset tasks from mandatory human Figma build gates requiring PNG evidence. | **`VERIFIED`** |
| **`RISK-FP-12`** | **Web vs React Native Adaptation Gaps** | Medium | Medium | Dedicated `D06` (Web) & `D07` (Native `44pt/48dp`, SafeArea, `allowFontScaling`) stages. | **`VERIFIED`** |

---

## 16. Gap Register

| Gap ID | Category | Finding / Description | Evidence Source |
|---|---|---|---|
| **`GAP-001`** | **`VERIFIED`** | `TaskId.java:12` enforces `TASK-\d{3,4}`; non-numeric IDs (`D00`, `TASK-EVRA-*`) fail `TaskParser`. | `flowpilot:TaskId.java:12` |
| **`GAP-002`** | **`VERIFIED`** | `CliEngineContext.java:106` passes `List.of()` for `completedDependencies`; must reference workspace paths explicitly. | `flowpilot:CliEngineContext.java:106` |
| **`GAP-003`** | **`VERIFIED`** | `PromptContextAssembler.java:61` defaults missing `# Technical Requirements` to Java 21 / Maven prose. | `flowpilot:PromptContextAssembler.java:61` |
| **`GAP-004`** | **`VERIFIED`** | Built-in `FileExistsVerifier` checks file existence/size `> 0` only; SVG/JSON/CSV/MD checks require Python scripts. | `flowpilot:FileExistsVerifier.java` |
| **`GAP-005`** | **`VERIFIED`** | `workflows/sequential.yaml` filters `PHASE-00`..`PHASE-10`; EVRA maps `D00`–`D10` onto `PHASE-00`–`PHASE-10` or defines its own YAML. | `flowpilot:workflows/sequential.yaml` |
| **`GAP-006`** | **`DOCUMENTED_BUT_NOT_EXECUTED`** | `PythonSdkBridgeAdapter` live SDK `google-antigravity` absent locally (`ModuleNotFoundError`); `--mock` worker unit-tested. | `flowpilot:DOC-402`, `worker.py` |
| **`GAP-007`** | **`PROPOSED`** | Separate EVRA `.flowpilot/` workspace, `workflows/evra-design-sequential.yaml`, `skills/` copy, `TASK-1000`–`1026`, Python validator. | Proposed Sections 10–11 |
| **`GAP-008`** | **`PROPOSED`** | Future `flowpilot` Java enhancements (`CliEngineContext` dep wiring, extensible `TaskId`, language-neutral fallback). | Optional future `flowpilot` PR |
| **`GAP-009`** | **`UNVERIFIED`** | Live Figma Starter exact quotas (pages, variable modes, retention, publishing) and headless PNG export availability. | Requires `TASK-1002` inspection |
| **`GAP-010`** | **`UNVERIFIED`** | Live `agy.exe` execution specifically on an `evra-ui` design prompt (adapter verified on `agy 1.5.30` in `DOC-402`). | Pending first EVRA run |
| **`GAP-011`** | **`OPEN_QUESTION`** | Adopt `TASK-1000`–`1026` immediately (`DEC-FP-001` Option A) or modify `flowpilot` `TaskId.java` first? | Requires Maintainer ruling |
| **`GAP-012`** | **`OPEN_QUESTION`** | Store `.png` proofs in Git + `.fig` backups externally, or commit `.fig` directly (`DEC-FP-003`)? | Requires Maintainer ruling |

---

## 17. Maintainer Decision Register

| Decision ID | Topic | Options | Recommended Option | Status |
|---|---|---|---|---|
| **`DEC-FP-001`** | Task ID convention (`TASK-\d{3,4}` vs `TASK-EVRA-*`) | **A:** Use `TASK-1000`–`1026` on `PHASE-00`–`10` inside `evra-ui`. **B:** Modify `flowpilot` `TaskId.java`. | **Option A** *(Zero `flowpilot` code changes)* | **`PENDING_MAINTAINER`** |
| **`DEC-FP-002`** | Execution mode for `D05` domain batches | **A:** `MANUAL` for all `27` tasks. **B:** `HYBRID` (`AUTOMATIC` + Python verify for `D05` non-chart batches, `MANUAL` on all gates). | **Option B** | **`PENDING_MAINTAINER`** |
| **`DEC-FP-003`** | Figma `.fig` & PNG storage policy | **A:** Commit `.png` proofs & checklists in `evra-ui`, keep `.fig` external. **B:** Commit `.fig` in Git. | **Option A** | **`PENDING_MAINTAINER`** |
| **`DEC-FP-004`** | Upfront Figma Starter quota audit (`TASK-1002`) | Confirm actual page/variable-mode limits before `D02`–`D03`. | Mandatory check in `D01b` | **`PENDING_MAINTAINER`** |
| **`DEC-FP-005`** | Workspace scaffold authorization (`evra-ui` `dev/figma-design`) | Authorize initializing `.flowpilot/` & `TASK-1000`–`1026` inside `evra-ui`. | Hold pending `EVRA-DOC-627` review | **`PENDING_MAINTAINER`** |

---

## 18. Recommendations

1. Keep `d:\learning\flowpilot` completely clean as the external CLI runner (`d:\learning\flowpilot\bin\flowpilot.cmd --workspace d:\learning\evra-ui`) and host all EVRA design config, workflows, skills, tasks, validators, specs, and Figma evidence inside `d:\learning\evra-ui` on `dev/figma-design`.
2. Adopt **Option A (`TASK-1000`–`1026` + `PHASE-00`–`PHASE-10`)** for immediate compatibility with `flowpilot` `v1.0.1`.
3. Always declare explicit `# Technical Requirements` and `python scripts/verify_design_assets.py` commands in every EVRA task file.
4. Execute `TASK-1002` (Figma Starter audit) and `D04` (`5`-component Pilot) end-to-end before batching the remaining `150` components.
5. Keep `AntigravityCliAdapter` (`agy`) as the sole agent adapter (`allow_experimental_adapters: false`).

---

## 19. Acceptance Criteria

- [x] Document relocated cleanly out of `flowpilot` into `d:\learning\evra-ui\docs\06-figma-design\00-EVRA-FIGMA-ANTIGRAVITY-ANALYSIS.md` (`EVRA-DOC-627`, branch `dev/figma-design`).
- [x] All `9` mandatory `EVRA-DOC-008` metadata fields and `## Change History` table included; all `20` analysis sections complete.
- [x] Every `flowpilot` capability, code limit, and EVRA baseline metric verified directly from disk (`flowpilot` @ `e88c2bb`, `evra-ui` @ `3702b77`).
- [x] Unverified Figma Starter limits explicitly tagged `UNVERIFIED`; zero core `flowpilot` edits, zero runtime EVRA code, and zero unauthorized commits/pushes performed.
- [ ] Maintainer review completed and `DEC-FP-001`–`005` rulings recorded before initializing `.flowpilot/` or `tasks/` inside `evra-ui`.

---

## 20. Related Documents and Source References

- **EVRA UI Phase 05 Baseline:** [`00-PHASE-05-DESIGN-FOUNDATION-GOVERNANCE.md`](../05-foundation/00-PHASE-05-DESIGN-FOUNDATION-GOVERNANCE.md), [`01-COLOR-PALETTE-AND-SEMANTIC-TOKENS.md`](../05-foundation/01-COLOR-PALETTE-AND-SEMANTIC-TOKENS.md), [`01-MASTER-155-COMPONENT-TOKEN-MAPPING-MATRIX.md`](../05-foundation/component-token-mapping/01-MASTER-155-COMPONENT-TOKEN-MAPPING-MATRIX.md), [`17-PHASE-05-FINAL-PROMOTION-VERIFICATION-REPORT.md`](../05-foundation/17-PHASE-05-FINAL-PROMOTION-VERIFICATION-REPORT.md)
- **EVRA UI Planning Context & Registry:** [`01-EVRA-UI-PROJECT-BRIEF.md`](./01-EVRA-UI-PROJECT-BRIEF.md) (`EVRA-DOC-628`), [`02-EVRA-FLOWPILOT-EXECUTION-PLAN.md`](./02-EVRA-FLOWPILOT-EXECUTION-PLAN.md) (`EVRA-DOC-629`), [`04-M2-3-UPDATED-DOCUMENT-REGISTRY.md`](../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/99-registers/04-M2-3-UPDATED-DOCUMENT-REGISTRY.md)
- **External Orchestrator (`ezhilselvan1109/flowpilot` @ `e88c2bb7f51d8ded0f85c170e2c51e3d0851a1b3`):** `README.md`, `.flowpilot/project.yaml`, `workflows/sequential.yaml`, `workflows/manual.yaml`, `workflows/hybrid.yaml`, `docs/04-agent-integration/02-ANTIGRAVITY-CLI-SDK-INTEGRATION.md`, `03-ANTIGRAVITY-IDE-UI-AUTOMATION.md`, `AntigravityCliAdapter.java`, `DefaultWorkflowEngine.java`, `TaskId.java`, `TaskGraph.java`, `PromptContextAssembler.java`, `CliEngineContext.java`, `FileExistsVerifier.java`, `CommandVerifier.java`, `CommandPolicy.java`
