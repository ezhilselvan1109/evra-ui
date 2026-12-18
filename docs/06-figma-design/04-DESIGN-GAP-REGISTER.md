# EVRA UI — Figma Design Gap Register (`TASK-1000`)

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-632` |
| **Title** | EVRA UI — Figma Design Gap Register (`TASK-1000`) |
| **Version** | `0.2.3` |
| **Status** | `IN_REVIEW` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-18` |
| **Owner** | Principal Design Systems Architect (`TASK-1000`) |
| **Reviewer** | `Ezhil` *(Maintainer Review Gate)* |
| **Purpose** | Record all missing information, source conflicts, unresolved scalar values, platform/accessibility gaps, missing verification scripts, Figma Free unknowns, and pending Maintainer decisions identified during `TASK-1000`. |
| **Scope** | Complete baseline gap audit across `EVRA-DOC-001`–`631`, `EVRA-COMP-001`–`155` (`v0.3.0`), `EVRA-ADR-001`–`011`, and external `flowpilot` (`e88c2bb`). No gap is resolved silently or promoted without Maintainer action. |
| **Related Documents** | [03-DESIGN-SOURCE-INVENTORY.md](./03-DESIGN-SOURCE-INVENTORY.md), [03-EVRA-FIGMA-DESIGN-PLAN-AND-TASK-ROADMAP.md](./03-EVRA-FIGMA-DESIGN-PLAN-AND-TASK-ROADMAP.md), [00-EVRA-FIGMA-ANTIGRAVITY-ANALYSIS.md](./00-EVRA-FIGMA-ANTIGRAVITY-ANALYSIS.md), [16-UNRESOLVED-MAPPING-REGISTER.md](../05-foundation/component-token-mapping/16-UNRESOLVED-MAPPING-REGISTER.md), [15-PHASE-05-FINAL-RISK-REGISTER.md](../05-foundation/15-PHASE-05-FINAL-RISK-REGISTER.md) |

## Change History

| Version | Date | Author | Summary of Change | Approval Status |
|---|---|---|---|---|
| `0.1.0` | `2026-12-17` | Principal Design Systems Architect | Authored initial `TASK-1000` design gap register across `5` strict epistemic labels (`VERIFIED`, `UNVERIFIED`, `PROPOSED`, `BLOCKED`, `NOT_APPLICABLE`). | `IN_REVIEW` |
| `0.2.0` | `2026-12-18` | FlowPilot Workflow Architect *(Maintainer Instruction: Ezhil)* | Reconciled `DEC-FP-001`–`004` (`APPROVED` Option A), `DEC-FP-005` (`APPROVED` Scopes `1`–`4` via Option 6A; Scopes `5`–`6` `NOT AUTHORIZED`), `GAP-DES-002`, `GAP-DES-003`, and `GAP-DES-010`. | `IN_REVIEW` |
| `0.2.1` | `2026-12-18` | Principal Design Systems Architect *(TASK-1000 FlowPilot Execution)* | Synchronized `e1b3720` baseline (`EVRA-DOC-554` `v1.8.4`), recorded `05-` prefix collision from `EVRA-DOC-634`, clarified `scripts/verify_figma_plan.py` `NOT_RUN` status, and isolated `PROPOSED` future items in `GAP-DES-013`. | `IN_REVIEW` |
| `0.2.2` | `2026-12-18` | Principal Design Systems Architect *(TASK-1000 FlowPilot Execution)* | Updated `GAP-DES-002` and `GAP-DES-013` to reflect untracked `scripts/verify_figma_plan.py` and companion task validators present on disk (`TASK-1000` `--source-inventory` passed; downstream `TASK-1001`–`1026` checks `NOT_RUN`), and corrected `GAP-DES-006`'s `7` `VALIDATED_LAYOUT_ONLY` components (`Stack, Flex, Spacer, AspectRatio, Grid, MasonryGrid, Container`) per `EVRA-DOC-599`/`615`. | `IN_REVIEW` |
| `0.2.3` | `2026-12-18` | Principal Design Systems Architect *(DEC-FP-006 Doc Transition)* | Recorded `DEC-FP-006` (Figma-Free Local Visual UI/UX Workbench transition): marked `GAP-DES-009` (`Figma Free Account Entitlements`) `NOT_APPLICABLE` for manual Figma Free blockers and updated `GAP-DES-002` & `GAP-DES-013` for local SVG/HTML/PNG workbench execution across `TASK-1002`–`1026`. | `IN_REVIEW` |

---

## 1. Classification Rules

Every finding below uses strictly one authoritative epistemic status matching repository inspection evidence:
- **`VERIFIED`**: Confirmed directly in inspected files on disk.
- **`UNVERIFIED`**: Not verified empirically (e.g., Figma Starter plan live account quotas or unexecuted runtime tools).
- **`PROPOSED`**: Recommended candidate resolution, workflow config, or script deliverable not yet approved or created.
- **`BLOCKED`**: Execution or gate currently blocked by a missing prerequisite, missing validator, or withheld authorization.
- **`NOT_APPLICABLE`**: Explicitly excluded from design/platform surface generation by approved architecture/platform rules.

---

## 2. Design Source, Conflict, & Specification Gap Register

| Gap ID | Category | Finding Description & Empirical Evidence | Status | Required Resolution / Next Gate |
|---|---|---|---|---|
| **`GAP-DES-001`** | Naming & Prefix Conflict (`docs/06-figma-design/`) | `EVRA-DOC-630` (`03-EVRA-FIGMA-DESIGN-PLAN-AND-TASK-ROADMAP.md`) shares `03-` with `TASK-1000`'s `03-DESIGN-SOURCE-INVENTORY.md`; `EVRA-DOC-634` (`05-FLOWPILOT-MAINTAINER-DECISION-PACKAGE.md`) shares `05-` with planned `TASK-1001` (`05-FIGMA-DESIGN-GOVERNANCE.md`); `EVRA-DOC-630` assigns `06-` to both `TASK-1002` (`06-FIGMA-FREE-CAPABILITY-AUDIT.md`) and `TASK-1024` (`06-DESIGN-DELIVERABLE-REGISTER.md`). | **`VERIFIED`** | Log exact filenames as authored; reconcile `05-` and `06-` numbering collisions in `TASK-1001` prior to `TASK-1002` / `TASK-1024`. |
| **`GAP-DES-002`** | Verification Scripts (`EVRA-DOC-630` & Scope 4 Initialization) | `DEC-FP-005` Scope `4` (`2026-12-18`) initialized `scripts/verify_flowpilot_*.py` and `scripts/verify_figma_plan.py` + `scripts/verify_*.py` validators (committed in `1407770`). `verify_figma_plan.py` passed for `TASK-1000` & `TASK-1001`, while downstream `TASK-1002`–`1026` checks remain `NOT_RUN` until those tasks execute under `DEC-FP-006`. | **`VERIFIED`** *(Ruling Recorded; `TASK-1002`–`1026` `NOT_RUN`)* | Run each task's `scripts/verify_*.py` validator as `TASK-1002`–`1026` execute in the Figma-Free Local Visual Workbench. |
| **`GAP-DES-003`** | Pilot Cohort Discrepancy (`EVRA-DOC-627` vs `EVRA-DOC-630`) | Resolved via **`DEC-FP-004` (`2026-12-18`, Option A `APPROVED`)**: standardizes on `EVRA-DOC-630`'s **`8` Pilot components (`001, 011, 025, 039, 077, 096, 115, 137`)**; historical `5`-component proposal in `EVRA-DOC-627` preserved untouched. | **`VERIFIED`** *(Ruling Recorded)* | Apply `8`-component Pilot cohort in `TASK-1006`–`1008` when authorized. |
| **`GAP-DES-004`** | `v0.3.0` Component Spec Lifecycle & Shorthand Token Drift | All `155` `EVRA-COMP-001`–`155` `v0.3.0` specs (`EVRA-DOC-579`, `585`, `586`) remain `READY_FOR_REVIEW` (not `APPROVED`), and historical Section `16` blocks retain pre-Phase-05 shorthands (`surface.*`, `action.*.hover`, `--evra-button-bg`, `status.error`) logged in `EVRA-DOC-614` Sec. `2`. | **`VERIFIED`** | Preserve `v0.3.0` files untouched; Figma Variables, Styles, and build guides MUST use canonical `EVRA-DOC-588`–`615` full-word identifiers exclusively (`DES-PROP-008`). |
| **`GAP-DES-005`** | Unresolved Non-Color Scalar Constants (`EVRA-DOC-614`) | `78` mapped components carry unresolved scalar implementation notes from `EVRA-DOC-614`: `opacity.disabled`/`scrim` floats (`70` comps), numeric `zIndex` strata (`18` comps), `space.0_5` fractional key alignment (`6` comps), RN `BottomSheet` engine spring constants (`EVRA-COMP-107`), and `breakpoint.2xl` schema confirmation (`EVRA-COMP-112`, `152`). | **`VERIFIED`** | Represent candidate scales visually (`0.50` scrims, relative layering, detent ratios `0.25/0.50/0.90`) in Figma foundations (`TASK-1003`/`1005`) without prematurely claiming locked `M05.9` TS literals. |
| **`GAP-DES-006`** | Non-Visual & Layout Components Surface Scope (`EVRA-DOC-615`) | `19` Domain `08` Infrastructure behavioral components, `7` transparent layout containers (`Stack`, `Flex`, `Spacer`, `AspectRatio`, `Grid`, `MasonryGrid`, `Container`), and `BreakpointShow` (`152`) lack fill/surface color states (`VALIDATED_NON_VISUAL` / `VALIDATED_LAYOUT_ONLY` / `VALIDATED_GEOMETRY_ONLY`). | **`NOT_APPLICABLE`** *(for fabricated surface variants)* | Do not invent visual UI chrome for these `27` components in Figma; provide architectural/spacing schematic annotation frames per `EVRA-DOC-630` Sec. `4.6` & `TASK-1016`. |
| **`GAP-DES-007`** | `WEB_ONLY` Components Native Exclusion (`EVRA-DOC-611`) | `4` components (`EVRA-COMP-120` `Kbd`, `146` `SkipLink`, `149` `ClientOnly`, `151` `ThemeInitScript`) are `WEB_ONLY`. | **`NOT_APPLICABLE`** *(on React Native Figma artboards)* | Exclude from `TASK-1019` Native Figma adaptations; verify `4/4` exclusion in automated QA gates. |
| **`GAP-DES-008`** | Accessibility Visual vs Physical Runtime Constraints (`EVRA-DOC-595`, `624`) | `DES-PROP-010` prohibits `color.text.muted` on Light `color.surface.subtle` (`4.35:1 < 4.5:1`) and `chart.1`–`8` require `1px–2px` separators + SVG patterns/markers (`DES-PROP-006`) (`VERIFIED` design guards); Web `@media (forced-colors)` (`A11Y-011`), RN `allowFontScaling` (`A11Y-018`), and switch nav (`A11Y-017`) require physical runtime testing (`M057-RUN-01`–`04` = `NOT_TESTED`). | **`UNVERIFIED`** *(physical screen reader, contrast DOM & font reflow)* | Enforce `DES-PROP-010` and chart patterns visually in Figma (`TASK-1003`–`1022`), while keeping runtime `M057-RUN-01`–`04` strictly `NOT_TESTED`. |
| **`GAP-DES-009`** | Figma Free / Starter Plan Account Entitlements | Superseded for execution blocking by **`DEC-FP-006` (`2026-12-18`)**: EVRA UI executes via the **Figma-Free Local Visual UI/UX Workbench** (SVG artboards, HTML/CSS/JS interactive showcase & prototypes, browser-rendered PNG proofs). Live Figma Starter limits are therefore non-blocking, while `TASK-1002` pivots to auditing local HTML/SVG/Chromium rendering capabilities into `06-FIGMA-FREE-CAPABILITY-AUDIT.md`. | **`NOT_APPLICABLE`** *(Superseded by `DEC-FP-006`)* | Execute `TASK-1002` local visual rendering & export audit to unblock `TASK-1003`–`1005`. |
| **`GAP-DES-010`** | EVRA `.flowpilot/` Workspace Initialization (`DEC-FP-005`) | Scopes `1`–`4` (`.flowpilot/project.yaml`, `evra-design-sequential.yaml`, `tasks/phase-00/`..`06/` Option 6A layout, and initialization `scripts/verify_flowpilot_*.py`) authorized `2026-12-18`; Scopes `5` (`TASK-1001`) and `6` (`TASK-1002`–`1026`) remain explicitly **`NOT AUTHORIZED`**. | **`VERIFIED`** *(Scopes `1`–`4` Approved; Scopes `5`–`6` `BLOCKED`)* | Execute Scopes `1`–`4` and validate; await separate Maintainer instruction before running `TASK-1001`. |
| **`GAP-DES-011`** | `EVRA-DOC-554` Missing Indexing for `EVRA-DOC-630` *(Resolved Here)* | Prior to `TASK-1000`, commit `d9aa411` added `EVRA-DOC-630` without updating `EVRA-DOC-554`. | **`VERIFIED`** | Reconciled in `EVRA-DOC-554` (`v1.8.0` -> `v1.8.4`, `648` `.md` artifacts covering `EVRA-DOC-001`–`637`, incl. `EVRA-DOC-631` and `632`). |
| **`GAP-DES-012`** | Runtime Code, Tailwind NPM Provenance & `M05.9` Boundary | `M057-RUN-01`–`04` (`tsc`, Playwright/`axe`, RN/VoiceOver/TalkBack, installed `tailwindcss` npm hex check) remain `NOT_TESTED`; `EVRA-ADR-002` runtime cells = `NONE`; `8` `DEC-P1-002` budgets = `TARGET_PENDING`; **`M05.9` runtime implementation is `NOT AUTHORIZED`**. | **`BLOCKED`** *(for runtime work / `NOT AUTHORIZED`)* | Strictly preserve zero runtime source files and zero `NOT_TESTED` status overrides throughout the Figma design phase. |
| **`GAP-DES-013`** | Proposed Page Layout, Downstream Validators & `flowpilot` Handoffs (`EVRA-DOC-627`, `630`) | Under `DEC-FP-006`, the `15` logical design sections (`00`–`14`) map to Local Visual UI/UX Workbench views (`showcase/`, `assets/`, `prototypes/`, `evidence/`) instead of manual Figma Starter files; optional `flowpilot` Java enhancements (`CliEngineContext` `List.of()` dependency summary handoff, `TaskId` regex) remain untouched proposals. | **`PROPOSED`** | Reconcile local `00`–`14` visual showcase navigation in `TASK-1002`–`1005`; cite upstream file paths explicitly in task `# Scope`/`# Instructions`; keep `flowpilot` repo unmodified. |

---

## 3. Maintainer Decision Register (`2026-12-18` Rulings Applied)

| Decision ID | Decision Topic | Linked Source | Recorded Ruling & Date | Current Status |
|---|---|---|---|---|
| **`DEC-FP-001`** | Confirm `TASK-1000`–`1026` + `PHASE-00`–`06` convention (`TaskId.java` `TASK-\d{3,4}` compatible) | `EVRA-DOC-627`, `630`, `634` | **APPROVE OPTION A** (`2026-12-18`, Maintainer: `Ezhil`) | **`APPROVED`** |
| **`DEC-FP-002`** | Confirm `13 MANUAL / 11 HYBRID / 3 AUTOMATIC` split + human gate on `HIGH`/`CRITICAL` + explicit `PHASE-05` gate | `EVRA-DOC-627`, `630`, `634` | **APPROVE OPTION A** *(with explicit `PHASE-05` gate; `2026-12-18`, Maintainer: `Ezhil`)* | **`APPROVED`** |
| **`DEC-FP-003`** | Confirm `.png`/`.svg`/JSON/checklists in Git; heavy `.fig` backups outside Git (no Git LFS) | `EVRA-DOC-627`, `634` | **APPROVE OPTION A** (`2026-12-18`, Maintainer: `Ezhil`) | **`APPROVED`** |
| **`DEC-FP-004`** | Confirm `8`-component Pilot scope (`EVRA-DOC-630`: `001, 011, 025, 039, 077, 096, 115, 137`; `627` preserved) | `EVRA-DOC-630`, `634`, `GAP-DES-003` | **APPROVE OPTION A** (`2026-12-18`, Maintainer: `Ezhil`) | **`APPROVED`** |
| **`DEC-FP-005`** | Scoped FlowPilot workspace initialization & downstream execution gating | `EVRA-DOC-627`, `630`, `631`, `633`, `634` | **APPROVE SCOPES 1–4 ONLY (Option 6A)** (`2026-12-18`, Maintainer: `Ezhil`); `TASK-1000` & `TASK-1001` completed (`1407770`); downstream execution updated under `DEC-FP-006` | **`APPROVED_WITH_CONDITIONS`** |
| **`DEC-FP-006`** | Transition design execution (`TASK-1002`–`1026`) from manual Figma Free GUI to Local Visual UI/UX Workbench (SVG + interactive HTML/CSS/JS showcase/prototypes + rendered PNGs) | `EVRA-DOC-630`, `634`, `638`, `639` | **APPROVED** (`2026-12-18`, Maintainer: `Ezhil` `"without figma... first change full doc"`) | **`APPROVED`** |
