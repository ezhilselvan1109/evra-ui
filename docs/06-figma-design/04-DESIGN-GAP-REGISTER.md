# EVRA UI — Figma Design Gap Register (`TASK-1000`)

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-632` |
| **Title** | EVRA UI — Figma Design Gap Register (`TASK-1000`) |
| **Version** | `0.1.0` |
| **Status** | `IN_REVIEW` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Design Systems Architect (`TASK-1000`) |
| **Reviewer** | `Ezhil` *(Maintainer Review Gate)* |
| **Purpose** | Record all missing information, source conflicts, unresolved scalar values, platform/accessibility gaps, missing verification scripts, Figma Free unknowns, and pending Maintainer decisions identified during `TASK-1000`. |
| **Scope** | Complete baseline gap audit across `EVRA-DOC-001`–`631`, `EVRA-COMP-001`–`155` (`v0.3.0`), `EVRA-ADR-001`–`011`, and external `flowpilot` (`e88c2bb`). No gap is resolved silently or promoted without Maintainer action. |
| **Related Documents** | [03-DESIGN-SOURCE-INVENTORY.md](./03-DESIGN-SOURCE-INVENTORY.md), [03-EVRA-FIGMA-DESIGN-PLAN-AND-TASK-ROADMAP.md](./03-EVRA-FIGMA-DESIGN-PLAN-AND-TASK-ROADMAP.md), [00-EVRA-FIGMA-ANTIGRAVITY-ANALYSIS.md](./00-EVRA-FIGMA-ANTIGRAVITY-ANALYSIS.md), [16-UNRESOLVED-MAPPING-REGISTER.md](../05-foundation/component-token-mapping/16-UNRESOLVED-MAPPING-REGISTER.md), [15-PHASE-05-FINAL-RISK-REGISTER.md](../05-foundation/15-PHASE-05-FINAL-RISK-REGISTER.md) |

## Change History

| Version | Date | Author | Summary of Change | Approval Status |
|---|---|---|---|---|
| `0.1.0` | `2026-12-17` | Principal Design Systems Architect | Authored initial `TASK-1000` design gap register across `5` strict epistemic labels (`VERIFIED`, `UNVERIFIED`, `PROPOSED`, `BLOCKED`, `NOT_APPLICABLE`). | `IN_REVIEW` |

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
| **`GAP-DES-001`** | Naming & Prefix Conflict (`docs/06-figma-design/`) | `EVRA-DOC-630` (`03-EVRA-FIGMA-DESIGN-PLAN-AND-TASK-ROADMAP.md`) shares filename prefix `03-` with `TASK-1000`'s required deliverable (`03-DESIGN-SOURCE-INVENTORY.md`). `EVRA-DOC-630` also assigns colliding `06-` prefixes to `TASK-1002` (`06-FIGMA-FREE-CAPABILITY-AUDIT.md`) and `TASK-1024` (`06-DESIGN-DELIVERABLE-REGISTER.md`). | **`VERIFIED`** | Log exact filenames as authored; reconcile `06-` numbering collision in `TASK-1001` (`05-FIGMA-DESIGN-GOVERNANCE.md`) prior to `TASK-1024`. |
| **`GAP-DES-002`** | Missing Verification Scripts (`EVRA-DOC-630` Sec. `11`) | `EVRA-DOC-630` specifies `scripts/verify_figma_plan.py`, `scripts/verify_design_assets.py`, `scripts/verify_design_evidence.py`, and `scripts/verify_component_design_specs.py`, **but `scripts/` does not exist in `evra-ui`**. Automated CLI verification for `TASK-1000` (`python scripts/verify_figma_plan.py ...`) therefore cannot run yet (`NOT_RUN`). | **`BLOCKED`** *(for automated FLOWPILOT execution)* | Keep `scripts/verify_figma_plan.py` reported `NOT_RUN` in `TASK-1000`; author deterministic Python verification scripts once Maintainer approves workspace initialization (`DEC-FP-005`). |
| **`GAP-DES-003`** | Pilot Cohort Discrepancy (`EVRA-DOC-627` vs `EVRA-DOC-630`) | `EVRA-DOC-627` (`v0.1.0`, `DRAFT`) proposed `5` Pilot components (`011, 025, 057, 069, 088`), while `EVRA-DOC-630` (`v0.1.0`, `DRAFT`, `TASK-1006`–`1008`) specifies **`8` Pilot components (`Box 001, Button 011, Input 025, Select 039, Table 077, Dialog 096, Calendar 115, Portal 137`)**. | **`VERIFIED`** | Treat `EVRA-DOC-630`'s `8`-component set as the active candidate plan and obtain explicit Maintainer confirmation before `TASK-1006`. |
| **`GAP-DES-004`** | `v0.3.0` Component Spec Lifecycle & Shorthand Token Drift | All `155` `EVRA-COMP-001`–`155` `v0.3.0` specs (`EVRA-DOC-579`, `585`, `586`) remain `READY_FOR_REVIEW` (not `APPROVED`), and historical Section `16` blocks retain pre-Phase-05 shorthands (`surface.*`, `action.*.hover`, `--evra-button-bg`, `status.error`) logged in `EVRA-DOC-614` Sec. `2`. | **`VERIFIED`** | Preserve `v0.3.0` files untouched; Figma Variables, Styles, and build guides MUST use canonical `EVRA-DOC-588`–`615` full-word identifiers exclusively (`DES-PROP-008`). |
| **`GAP-DES-005`** | Unresolved Non-Color Scalar Constants (`EVRA-DOC-614`) | `78` mapped components carry unresolved scalar implementation notes from `EVRA-DOC-614`: `opacity.disabled`/`scrim` floats (`70` comps), numeric `zIndex` strata (`18` comps), `space.0_5` fractional key alignment (`6` comps), RN `BottomSheet` engine spring constants (`EVRA-COMP-107`), and `breakpoint.2xl` schema confirmation (`EVRA-COMP-112`, `152`). | **`VERIFIED`** | Represent candidate scales visually (`0.50` scrims, relative layering, detent ratios `0.25/0.50/0.90`) in Figma foundations (`TASK-1003`/`1005`) without prematurely claiming locked `M05.9` TS literals. |
| **`GAP-DES-006`** | Non-Visual & Layout Components Surface Scope (`EVRA-DOC-615`) | `19` Domain `08` Infrastructure behavioral components, `7` transparent layout containers (`Box`, `Stack`, `Flex`, `Spacer`, `AspectRatio`, `Grid`, `MasonryGrid`), and `BreakpointShow` (`152`) lack fill/surface color states (`VALIDATED_NON_VISUAL` / `VALIDATED_LAYOUT_ONLY` / `VALIDATED_GEOMETRY_ONLY`). | **`NOT_APPLICABLE`** *(for fabricated surface variants)* | Do not invent visual UI chrome for these `27` components in Figma; provide architectural/spacing schematic annotation frames per `EVRA-DOC-630` Sec. `4.6` & `TASK-1016`. |
| **`GAP-DES-007`** | `WEB_ONLY` Components Native Exclusion (`EVRA-DOC-611`) | `4` components (`EVRA-COMP-120` `Kbd`, `146` `SkipLink`, `149` `ClientOnly`, `151` `ThemeInitScript`) are `WEB_ONLY`. | **`NOT_APPLICABLE`** *(on React Native Figma artboards)* | Exclude from `TASK-1019` Native Figma adaptations; verify `4/4` exclusion in automated QA gates. |
| **`GAP-DES-008`** | Accessibility Visual vs Physical Runtime Constraints (`EVRA-DOC-595`, `624`) | `DES-PROP-010` prohibits `color.text.muted` on Light `color.surface.subtle` (`4.35:1 < 4.5:1`); `chart.1`–`8` require `1px–2px` separators + SVG patterns/markers (`DES-PROP-006`); Web `@media (forced-colors)` (`A11Y-011`), RN `allowFontScaling` (`A11Y-018`), and switch nav (`A11Y-017`) require dedicated visual/reflow artboards & physical tests. | **`VERIFIED`** *(design guard)* / **`UNVERIFIED`** *(physical screen reader & font reflow)* | Enforce `DES-PROP-010` and chart patterns visually in Figma (`TASK-1003`–`1022`), while keeping runtime `M057-RUN-01`–`04` strictly `NOT_TESTED`. |
| **`GAP-DES-009`** | Figma Free / Starter Plan Account Entitlements | Actual Figma Starter limits — pages per file, variable collections/modes, version history window, component-property depth, branching, Dev Mode availability, and multi-file sharing — are currently unknown. | **`UNVERIFIED`** | Maintainer executes live account inspection during `TASK-1002` before constructing Figma master pages or variable collections. |
| **`GAP-DES-010`** | EVRA `.flowpilot/` Config & `TASK-1001`–`1026` Not Yet Initialized | `evra-ui` currently contains design planning docs (`EVRA-DOC-627`–`632`), **not** `.flowpilot/project.yaml`, portable `skills/`, `workflows/evra-design-sequential.yaml`, or `tasks/phase-XX/TASK-*.md`. | **`PROPOSED`** | Strictly deferred until Maintainer reviews `TASK-1000` deliverables and rules on `DEC-FP-001`–`005` (`EVRA-DOC-627` Sec. `17`). |
| **`GAP-DES-011`** | `EVRA-DOC-554` Missing Indexing for `EVRA-DOC-630` *(Resolved Here)* | Prior to `TASK-1000`, commit `d9aa411` added `EVRA-DOC-630` without updating `EVRA-DOC-554`. | **`VERIFIED`** | Reconciled in `EVRA-DOC-554` (`v1.8.0`) alongside `EVRA-DOC-631` and `EVRA-DOC-632`. |
| **`GAP-DES-012`** | Runtime Code, Tailwind NPM Provenance & `M05.9` Boundary | `M057-RUN-01`–`04` (`tsc`, Playwright/`axe`, RN/VoiceOver/TalkBack, installed `tailwindcss` npm hex check) remain `NOT_TESTED`; `EVRA-ADR-002` runtime cells = `NONE`; `8` `DEC-P1-002` budgets = `TARGET_PENDING`; **`M05.9` runtime implementation is `NOT AUTHORIZED`**. | **`BLOCKED`** *(for runtime work / `NOT AUTHORIZED`)* | Strictly preserve zero runtime source files and zero `NOT_TESTED` status overrides throughout the Figma design phase. |

---

## 3. Pending Maintainer Decisions Required Before `TASK-1001`

| Decision ID | Decision Topic | Linked Source | Current Status |
|---|---|---|---|
| **`DEC-FP-001`** | Confirm `TASK-1000`–`1026` + `PHASE-00`–`06` convention (`flowpilot` `TaskId.java` `TASK-\d{3,4}` compatible) | `EVRA-DOC-627`, `630` | **`PENDING_MAINTAINER`** |
| **`DEC-FP-002`** | Confirm `MANUAL`/`HYBRID` mix across `TASK-1000`–`1026` (all foundation, pilot, Figma build, QA gates `MANUAL`; bounded `AUTOMATIC`/`HYBRID` asset batches) | `EVRA-DOC-627`, `630` | **`PENDING_MAINTAINER`** |
| **`DEC-FP-003`** | Confirm `.png` visual evidence & checklists committed in Git while heavy `.fig` local backups stay outside Git (or LFS) | `EVRA-DOC-627` | **`PENDING_MAINTAINER`** |
| **`DEC-FP-004`** | Confirm Pilot component scope (`EVRA-DOC-630` `8` anchors: `001, 011, 025, 039, 077, 096, 115, 137` vs `EVRA-DOC-627` `5` anchors) | `EVRA-DOC-630`, `GAP-DES-003` | **`PENDING_MAINTAINER`** |
| **`DEC-FP-005`** | Authorize creating EVRA `.flowpilot/` config, `scripts/verify_*.py`, and `TASK-1001`+ after accepting `TASK-1000` baseline | `EVRA-DOC-627`, `630`, `631` | **`PENDING_MAINTAINER`** |
