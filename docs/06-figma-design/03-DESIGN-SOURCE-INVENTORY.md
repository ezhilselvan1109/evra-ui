# EVRA UI — Figma Design Source Inventory (`TASK-1000`)

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-631` |
| **Title** | EVRA UI — Figma Design Source Inventory (`TASK-1000`) |
| **Version** | `0.1.0` |
| **Status** | `IN_REVIEW` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Design Systems Architect (`TASK-1000`) |
| **Reviewer** | `Ezhil` *(Maintainer Review Gate)* |
| **Purpose** | Establish the complete, traceable source inventory, SHA revision baseline, authority classification, and canonical `155`-component reconciliation for the EVRA UI Figma design programme (`TASK-1000`). |
| **Scope** | All authoritative, supporting, and informational repository inputs inside `ezhilselvan1109/evra-ui` (`dev/figma-design` @ `d9aa41174d601343040e16a17d277afd6446aade`) plus external orchestrator baseline `ezhilselvan1109/flowpilot` (`dev` @ `e88c2bb7f51d8ded0f85c170e2c51e3d0851a1b3`). Excludes creating `.flowpilot/` configs, editing approved/frozen baselines, or executing `M05.9`. |
| **Related Documents** | [03-EVRA-FIGMA-DESIGN-PLAN-AND-TASK-ROADMAP.md](./03-EVRA-FIGMA-DESIGN-PLAN-AND-TASK-ROADMAP.md), [04-DESIGN-GAP-REGISTER.md](./04-DESIGN-GAP-REGISTER.md), [00-EVRA-FIGMA-ANTIGRAVITY-ANALYSIS.md](./00-EVRA-FIGMA-ANTIGRAVITY-ANALYSIS.md), [00-PHASE-05-DESIGN-FOUNDATION-GOVERNANCE.md](../05-foundation/00-PHASE-05-DESIGN-FOUNDATION-GOVERNANCE.md), [18-M2-2-5-FORMAL-M2-2-5-APPROVAL-AND-FREEZE-RECORD.md](../03-component-catalogue/phase-m2-component-specifications/02-component-inventory/05-frozen-inventory-baseline/18-M2-2-5-FORMAL-M2-2-5-APPROVAL-AND-FREEZE-RECORD.md) |

## Change History

| Version | Date | Author | Summary of Change | Approval Status |
|---|---|---|---|---|
| `0.1.0` | `2026-12-17` | Principal Design Systems Architect | Authored `TASK-1000` design source inventory and full `155`-component canonical reconciliation across Phase 00–05 and Figma planning docs (`d9aa411`). | `IN_REVIEW` |

---

## 1. Repository & Baseline Verification (`d9aa4117`)

- **Target Repository & Branch:** `ezhilselvan1109/evra-ui`, branch `dev/figma-design` (HEAD == `origin/dev/figma-design` == `d9aa41174d601343040e16a17d277afd6446aade` prior to `TASK-1000` edits).
- **Frozen Phase 03 Baseline Ancestor:** `dbf283276b5b3946e3669a4f9c7f7313d4eff2f3` (`EVRA-DOC-382`, `PHASE_03_INVENTORY_STATUS: FROZEN`, `0` diffs across frozen inventory directory).
- **Phase 05 Closure Baseline:** `3702b7777ba3b934285260580f7fb882bb97eb1e` (`PHASE-05: CLOSED`, `EVRA-DOC-587`–`624` `APPROVED`, `M057-RUN-01`–`04` `NOT_TESTED`, **`M05.9` `NOT AUTHORIZED`**).
- **External Orchestrator Referenced:** `ezhilselvan1109/flowpilot`, branch `dev` @ `e88c2bb7f51d8ded0f85c170e2c51e3d0851a1b3` (`v1.0.1`, Java 21 LTS; untouched).

---

## 2. Authoritative Design Planning & Figma Workflow Sources (`docs/06-figma-design/`)

| ID | Repo-Relative File Path | Title | Version | Status | Last Commit SHA | Authority | Figma Workflow Purpose | Dependencies / Related |
|---|---|---|---|---|---|---|---|---|
| `EVRA-DOC-630` | [`docs/06-figma-design/03-EVRA-FIGMA-DESIGN-PLAN-AND-TASK-ROADMAP.md`](./03-EVRA-FIGMA-DESIGN-PLAN-AND-TASK-ROADMAP.md) | EVRA UI — Figma Design Phase Plan and Sequential Task Roadmap | `0.1.0` | `DRAFT` | `d9aa411` | **Authoritative *(Proposed Plan)*** | Master `TASK-1000`–`1026` sequential roadmap, pilot list (`8` comps), page structure, QA gates | `EVRA-DOC-627`–`629`, `EVRA-DOC-587`, `EVRA-DOC-623` |
| `EVRA-DOC-627` | [`docs/06-figma-design/00-EVRA-FIGMA-ANTIGRAVITY-ANALYSIS.md`](./00-EVRA-FIGMA-ANTIGRAVITY-ANALYSIS.md) | EVRA UI Design Workflow Feasibility Analysis — FLOWPILOT, Antigravity & Figma Free | `0.1.0` | `DRAFT` | `8441552` | **Supporting *(Technical Baseline)*** | Verified FLOWPILOT `v1.0.1` boundaries (`TaskId` regex, `CliEngineContext`, `CommandPolicy`, Antigravity `agy` CLI) & risks | `EVRA-DOC-628`–`629`, `EVRA-DOC-587`–`626`, `flowpilot@e88c2bb` |
| `EVRA-DOC-628` | [`docs/06-figma-design/01-EVRA-UI-PROJECT-BRIEF.md`](./01-EVRA-UI-PROJECT-BRIEF.md) | EVRA UI Documentation Foundation — FlowPilot Project Brief | `1.0.0` | `DRAFT` | `8441552` | **Informational *(Historical Input)*** | Original FLOWPILOT planning brief relocated from `flowpilot` (`9c0ed60`); visual/spec baselines superseded by `00`–`05` | `EVRA-DOC-627`, `EVRA-DOC-629` |
| `EVRA-DOC-629` | [`docs/06-figma-design/02-EVRA-FLOWPILOT-EXECUTION-PLAN.md`](./02-EVRA-FLOWPILOT-EXECUTION-PLAN.md) | EVRA UI Documentation Task Execution — FlowPilot Project Plan | `1.0.0` | `DRAFT` | `8441552` | **Informational *(Historical Input)*** | Original FLOWPILOT config template relocated from `flowpilot` (`e88c2bb`); task naming reconciled by `EVRA-DOC-630` | `EVRA-DOC-627`, `EVRA-DOC-628` |

---

## 3. Authoritative Phase 05 Visual Foundation & Token Mapping Sources (`docs/05-foundation/`)

| ID | Repo-Relative File Path | Title | Version | Status | Last Commit SHA | Authority | Figma Workflow Purpose | Dependencies / Related |
|---|---|---|---|---|---|---|---|---|
| `EVRA-DOC-587` | [`docs/05-foundation/00-PHASE-05-DESIGN-FOUNDATION-GOVERNANCE.md`](../05-foundation/00-PHASE-05-DESIGN-FOUNDATION-GOVERNANCE.md) | Phase 05 — Design Foundation Governance | `1.2.0` | `APPROVED` | `4408a50` | **Authoritative** | Token layer ownership rules (`EVRA-ADR-006`), `M05.8` closure ledger, `M05.9` exclusion | `EVRA-DOC-597`, `EVRA-DOC-625` |
| `EVRA-DOC-588` | [`docs/05-foundation/01-COLOR-PALETTE-AND-SEMANTIC-TOKENS.md`](../05-foundation/01-COLOR-PALETTE-AND-SEMANTIC-TOKENS.md) | EVRA UI Color Palette, Brand Identity & Semantic Tokens | `1.1.2` | `APPROVED` | `167d0ce` | **Authoritative** | Exact `145` Tailwind v4.x `#RRGGBB` primitives (`13 × 11 + White/Black`), `84` Light/Dark semantic tokens, `8` Chart colors | `EVRA-DOC-594`, `595`, `597`, `050` |
| `EVRA-DOC-589` | [`docs/05-foundation/02-TYPOGRAPHY-SPACING-AND-LAYOUT-SCALES.md`](../05-foundation/02-TYPOGRAPHY-SPACING-AND-LAYOUT-SCALES.md) | Phase 05 — Typography, Spacing and Layout Scales | `1.0.2` | `APPROVED` | `167d0ce` | **Authoritative** | Font stacks (`Inter` + system Native), spacing, radius, control geometry, breakpoints | `EVRA-DOC-050`, `597`, `614` |
| `EVRA-DOC-590` | [`docs/05-foundation/03-ELEVATION-MOTION-AND-ACCESSIBILITY-MATRIX.md`](../05-foundation/03-ELEVATION-MOTION-AND-ACCESSIBILITY-MATRIX.md) | Phase 05 — Elevation, Motion and Accessibility Matrix | `1.0.2` | `APPROVED` | `167d0ce` | **Authoritative** | Web shadows vs Dark `slate.950->900->800` stepped elevation, scrims, reduced motion, a11y rules | `EVRA-DOC-052`, `595`, `597` |
| `EVRA-DOC-591` | [`docs/05-foundation/04-LAYER-3-AND-COMPONENT-SUBSCALES.md`](../05-foundation/04-LAYER-3-AND-COMPONENT-SUBSCALES.md) | Phase 05 — Layer 3 and Component Sub-Scale Proposals | `1.1.2` | `APPROVED` | `167d0ce` | **Authoritative** | `DES-PROP-001`–`006` sub-scales (`icon.size.*`, `avatar.size.*`, `dialog.maxWidth.*`, `nav.indicator.*`, `overlay.arrowSize`, `chart.1`–`8`) | `EVRA-DOC-597`, `609` |
| `EVRA-DOC-592` | [`docs/05-foundation/05-THEME-SCHEMA-AND-PIPELINE-CONTRACT.md`](../05-foundation/05-THEME-SCHEMA-AND-PIPELINE-CONTRACT.md) | Phase 05 — Theme Schema and Token Pipeline Contract | `1.1.2` | `APPROVED` | `167d0ce` | **Authoritative** | Unified `colors.*` / `color.*` / `--evra-*` naming grammar & RN `rgba` overlay scrim contract | `EVRA-DOC-050`, `051`, `597` |
| `EVRA-DOC-593` | [`docs/05-foundation/06-PHASE-05-QA-AND-HANDOVER-REPORT.md`](../05-foundation/06-PHASE-05-QA-AND-HANDOVER-REPORT.md) | Phase 05 — QA and Handover Report | `1.2.1` | `APPROVED` | `167d0ce` | **Supporting** | Phase 05 historical QA verification & reconciliation addendum | `EVRA-DOC-588`–`597` |
| `EVRA-DOC-594` | [`docs/05-foundation/07-VISUAL-COLOR-SWATCH-REFERENCE.md`](../05-foundation/07-VISUAL-COLOR-SWATCH-REFERENCE.md) | EVRA UI Visual Color Reference & Swatch Grids | `1.0.1` | `APPROVED` | `167d0ce` | **Authoritative** | Visual swatch reference tables for Light/Dark showcase & SVG foundation swatch plates | `EVRA-DOC-588`, `595` |
| `EVRA-DOC-595` | [`docs/05-foundation/08-WCAG-CONTRAST-VALIDATION-MATRIX.md`](../05-foundation/08-WCAG-CONTRAST-VALIDATION-MATRIX.md) | EVRA UI WCAG 2.2 AA Contrast Validation Matrix | `1.0.1` | `APPROVED` | `167d0ce` | **Authoritative** | Mathematical WCAG 2.2 AA proofs, focus rings (`>= 5.13:1`), `DES-PROP-010` `4.35:1` subtle-surface guard | `EVRA-DOC-588`, `052`, `613` |
| `EVRA-DOC-596` | [`docs/05-foundation/09-PHASE-05-PROPOSAL-AND-TRACEABILITY-REGISTER.md`](../05-foundation/09-PHASE-05-PROPOSAL-AND-TRACEABILITY-REGISTER.md) | Phase 05 Design Proposals & Traceability Register | `1.0.0` | `APPROVED` | `9beb869` | **Authoritative** | Traceability across `DES-UNRES-001` & `DES-PROP-001`–`010` | `EVRA-DOC-584`, `597` |
| `EVRA-DOC-597` | [`docs/05-foundation/10-PHASE-05-MAINTAINER-APPROVAL-RECORD.md`](../05-foundation/10-PHASE-05-MAINTAINER-APPROVAL-RECORD.md) | Phase 05 — Maintainer Approval and Decision Record | `1.0.0` | `APPROVED` | `9beb869` | **Authoritative** | Formal Maintainer ratification of Phase 05 color/scale design decisions & pending requirements (`TSR-016`, `FR-041`, `A11Y-011/017/019`) | `EVRA-DOC-587`–`596` |
| `EVRA-DOC-598` | [`docs/05-foundation/component-token-mapping/00-COMPONENT-TOKEN-MAPPING-GOVERNANCE.md`](../05-foundation/component-token-mapping/00-COMPONENT-TOKEN-MAPPING-GOVERNANCE.md) | M05.6 Component Token Mapping Governance | `1.0.1` | `APPROVED` | `167d0ce` | **Authoritative** | Minimal-mapping discipline & non-visual/layout exemption rules | `EVRA-DOC-597`, `599` |
| `EVRA-DOC-599` | [`docs/05-foundation/component-token-mapping/01-MASTER-155-COMPONENT-TOKEN-MAPPING-MATRIX.md`](../05-foundation/component-token-mapping/01-MASTER-155-COMPONENT-TOKEN-MAPPING-MATRIX.md) | Master 155-Component Token Mapping Matrix | `1.0.1` | `APPROVED` | `167d0ce` | **Authoritative** | Single master lookup binding `EVRA-COMP-001`–`155` -> domain, category, ADR-003 tier, DOC-151 platform, validation status | `EVRA-DOC-600`–`615` |
| `EVRA-DOC-600`–`607` | [`docs/05-foundation/component-token-mapping/`](../05-foundation/component-token-mapping/02-DOMAIN-01-FOUNDATION-TOKEN-MAPPING.md) | M05.6 Token Mapping — Domains `01`–`08` (`18`, `34`, `11`, `24`, `14`, `13`, `18`, `23` comps) | `1.0.1` | `APPROVED` | `167d0ce` | **Authoritative** | `28`-dimension per-component token mapping blocks across all `8` EVRA domains (`EVRA-COMP-001`–`155`) | `EVRA-DOC-599`, `EVRA-COMP-001`–`155` |
| `EVRA-DOC-608`–`613` | [`docs/05-foundation/component-token-mapping/`](../05-foundation/component-token-mapping/10-LAYER-2-SEMANTIC-DEPENDENCY-MATRIX.md) | L2 Dependency (`182`), L3 Registry (`80`), Light/Dark, Web/RN, State, & A11y Contrast Matrices | `1.0.1` | `APPROVED` | `167d0ce` | **Authoritative** | Cross-cutting dependency matrices (`182` L2 roles, `80` unique L3 slots, `4` `WEB_ONLY` exclusions, `DES-PROP-010` guards) | `EVRA-DOC-588`–`607` |
| `EVRA-DOC-614` | [`docs/05-foundation/component-token-mapping/16-UNRESOLVED-MAPPING-REGISTER.md`](../05-foundation/component-token-mapping/16-UNRESOLVED-MAPPING-REGISTER.md) | M05.6 Unresolved Mapping Register | `1.0.1` | `APPROVED` | `167d0ce` | **Authoritative** | Open non-color scalar locks (`opacity.*`, `zIndex`, `space.0_5`, `BottomSheet` spring, `breakpoint.2xl`) & legacy shorthand warning | `EVRA-DOC-589`, `590`, `624` |
| `EVRA-DOC-615` | [`docs/05-foundation/component-token-mapping/17-MAPPING-VALIDATION-AND-M05-6-COMPLETION-REPORT.md`](../05-foundation/component-token-mapping/17-MAPPING-VALIDATION-AND-M05-6-COMPLETION-REPORT.md) | M05.6 Component Token Mapping Validation & Completion Report | `1.0.1` | `APPROVED` | `167d0ce` | **Supporting** | Status tallies (`50` `VALIDATED`, `78` carried notes, `7` layout, `1` geometry, `19` non-visual) | `EVRA-DOC-598`–`614` |
| `EVRA-DOC-616`–`619` | [`docs/05-foundation/qa-m05-7/`](../05-foundation/qa-m05-7/04-M05-7-INDEPENDENT-QA-FINAL-REPORT.md) | M05.7 Independent QA Strategy, Audit, Defect/Risk Register, & Final QA Report | `1.0.1` | `APPROVED` | `167d0ce` | **Supporting** | Documents `11 PASS`, `4 NOT_TESTED`, `M057-DEF-001` closure (`46` blocks), and carried risks `RISK-P5-001`–`005` | `EVRA-DOC-598`–`615`, `623`, `624` |
| `EVRA-DOC-620`–`624` | [`docs/05-foundation/`](../05-foundation/12-M05-8-FINAL-MAINTAINER-ACCEPTANCE-REPORT.md) | M05.8 Handover, Acceptance, Closure, Runtime Verification Gate (`M057-RUN-01`–`04`), & Final Risk Registers | `1.0.1` (`621`: `1.1.1`) | `APPROVED` | `167d0ce` | **Authoritative *(Closure)*** | Binding Phase 05 closure boundaries, `NOT_TESTED` runtime gates, carried risks, & `M05.9` non-authorization | `EVRA-DOC-625`, `587` |
| `EVRA-DOC-625` | [`docs/05-foundation/16-PHASE-05-MAINTAINER-FINAL-DECISION-RECORD.md`](../05-foundation/16-PHASE-05-MAINTAINER-FINAL-DECISION-RECORD.md) | Phase 05 — Maintainer Final Decision Record | `1.0.0` | `IN_REVIEW` | `4484350` | **Authoritative *(Decision)*** | Records `DEC-P5-M058-001` (`ACCEPT_M05_8_CLOSURE`) & holds `M05.9` unauthorized | `EVRA-DOC-621`–`624` |
| `EVRA-DOC-626` | [`docs/05-foundation/17-PHASE-05-FINAL-PROMOTION-VERIFICATION-REPORT.md`](../05-foundation/17-PHASE-05-FINAL-PROMOTION-VERIFICATION-REPORT.md) | Phase 05 — Final Promotion, Reconciliation & Closure Verification Report | `1.0.0` | `IN_REVIEW` | `3702b77` | **Supporting** | Independent verification evidence for Phase 05 promotion & closure | `EVRA-DOC-587`–`625`, `554` |

---

## 4. Frozen Phase 03 Canonical Inventory & Phase 04 `v0.3.0` Component Specifications

### 4.1 Frozen Phase 03 Inventory & Architecture/Governance Inputs (`APPROVED` / Immutable)
| ID | Repo-Relative File Path | Title | Version | Status | Last Commit SHA | Authority | Purpose |
|---|---|---|---|---|---|---|---|
| `EVRA-DOC-005` | [`docs/00-overview/04-ARCHITECTURE-BASELINE.md`](../00-overview/04-ARCHITECTURE-BASELINE.md) | Architecture Baseline | `1.2.1` | `APPROVED` | `cd4f829` | **Authoritative** | TypeScript, monorepo, Web CSS Modules + RN `StyleSheet` baseline |
| `EVRA-DOC-008` | [`docs/00-overview/07-DOCUMENTATION-GOVERNANCE.md`](../00-overview/07-DOCUMENTATION-GOVERNANCE.md) | Documentation Governance | `1.3.1` | `APPROVED` | `cd4f829` | **Authoritative** | Mandatory `9`-field metadata, SemVer, `MANUAL`-only `APPROVED` transitions |
| `EVRA-DOC-013` | [`docs/00-overview/50-CATEGORY-TAXONOMY-VALIDATION.md`](../00-overview/50-CATEGORY-TAXONOMY-VALIDATION.md) | EVRA UI 50-Category Taxonomy Validation | `1.4.0` | `APPROVED` | `7e549a2` | **Authoritative** | Links Phase 00 `8`-domain ranges cleanly to validated `CAT-001`–`050` |
| `EVRA-DOC-020` / `023` | [`07-THEMING-AND-STYLING-REQUIREMENTS.md`](../01-requirements/07-THEMING-AND-STYLING-REQUIREMENTS.md), [`10-ACCESSIBILITY-REQUIREMENTS.md`](../01-requirements/10-ACCESSIBILITY-REQUIREMENTS.md) | Theming & Styling Requirements; Accessibility Requirements (`WCAG 2.2 Level AA`) | `1.2.0` | `APPROVED` | `99a53ab` | **Authoritative** | Phase 01 functional/styling/WCAG 2.2 AA requirements |
| `EVRA-ADR-001`–`011` | [`docs/02-architecture/adr/`](../02-architecture/adr/ADR-003-selective-hybrid-component-architecture.md) | Eleven Accepted Architecture Decision Records (`ADR-001`–`011`, esp. `003`, `004`, `005`, `006`, `007`, `008`) | `1.1.0`–`1.5.0` | `ACCEPTED` | `ab50cb6` / `45da0ef` | **Authoritative** | Binding hybrid tiers, token layers, platform separation, contrast ownership, polymorphism, accessibility |
| `EVRA-DOC-049`–`052` | [`13-STYLING-ARCHITECTURE.md`](../02-architecture/13-STYLING-ARCHITECTURE.md), [`14-DESIGN-TOKEN-ARCHITECTURE.md`](../02-architecture/14-DESIGN-TOKEN-ARCHITECTURE.md), [`15-THEME-ARCHITECTURE.md`](../02-architecture/15-THEME-ARCHITECTURE.md), [`16-ACCESSIBILITY-ARCHITECTURE.md`](../02-architecture/16-ACCESSIBILITY-ARCHITECTURE.md) | Styling, Design-Token, Theme, & Accessibility Architectures | `1.1.1`–`1.6.0` | `APPROVED` | `45da0ef` / `db12c9f` | **Authoritative** | Technical architectural contracts underlying all design tokens & states |
| `EVRA-DOC-368` | [`04-M2-2-5-FINAL-CANONICAL-COMPONENT-REGISTRY.md`](../03-component-catalogue/phase-m2-component-specifications/02-component-inventory/05-frozen-inventory-baseline/04-M2-2-5-FINAL-CANONICAL-COMPONENT-REGISTRY.md) | Phase 03 M2.2.5 — Final Frozen Canonical Component Registry (`EVRA-COMP-001`–`155`) | `1.0.0` | `APPROVED` *(FROZEN)* | `dbf2832` | **Authoritative *(Immutable)*** | Authoritative canonical component IDs, names, categories, ownership (`v1.0.0` frozen) |
| `EVRA-DOC-372` / `373` | [`08-M2-2-5-FINAL-CATEGORY-AND-ARCHITECTURE-MATRIX.md`](../03-component-catalogue/phase-m2-component-specifications/02-component-inventory/05-frozen-inventory-baseline/08-M2-2-5-FINAL-CATEGORY-AND-ARCHITECTURE-MATRIX.md), [`09-M2-2-5-FINAL-PLATFORM-COVERAGE-MATRIX.md`](../03-component-catalogue/phase-m2-component-specifications/02-component-inventory/05-frozen-inventory-baseline/09-M2-2-5-FINAL-PLATFORM-COVERAGE-MATRIX.md) | Final Category/Architecture & Platform Coverage Matrices | `1.0.0` | `APPROVED` *(FROZEN)* | `dbf2832` | **Authoritative *(Immutable)*** | Immutable `35/33/87` ADR-003 and `136/15/4` DOC-151 distributions |
| `EVRA-DOC-382` / `383` | [`18-M2-2-5-FORMAL-M2-2-5-APPROVAL-AND-FREEZE-RECORD.md`](../03-component-catalogue/phase-m2-component-specifications/02-component-inventory/05-frozen-inventory-baseline/18-M2-2-5-FORMAL-M2-2-5-APPROVAL-AND-FREEZE-RECORD.md), [`19-M2-2-5-RISKS-LIMITATIONS-AND-NON-EXECUTED-GATES.md`](../03-component-catalogue/phase-m2-component-specifications/02-component-inventory/05-frozen-inventory-baseline/19-M2-2-5-RISKS-LIMITATIONS-AND-NON-EXECUTED-GATES.md) | Formal Approval & Freeze Record; Risks, Limitations & Non-Executed Gates | `1.0.0` | `APPROVED` *(FROZEN)* | `dbf2832` | **Authoritative *(Immutable)*** | Binds `PHASE_03_INVENTORY_STATUS: FROZEN` (`dbf28327`) |

### 4.2 Phase 04 M2.3-D Component Design Specifications (`EVRA-COMP-001`–`155`, `v0.3.0`) & Registers
| ID / Cohort | Repo-Relative Location | Count | Version | Status | Authority | Notes |
|---|---|---|---|---|---|---|
| `EVRA-COMP-001`–`155` | `docs/03-component-catalogue/phase-m2-component-specifications/03-component-specifications/01-foundation/` .. `08-infrastructure/` | `155` files | `0.3.0` (`155/155`) | `READY_FOR_REVIEW` (`155/155`) | **Supporting *(Component Anatomy & Contracts)*** | Every component has anatomy, props, variants, states, Web/RN notes, and Section 16 visual notes (legacy Section 16 shorthands superseded by `EVRA-DOC-598`–`615`) |
| `EVRA-DOC-554` | [`04-M2-3-UPDATED-DOCUMENT-REGISTRY.md`](../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/99-registers/04-M2-3-UPDATED-DOCUMENT-REGISTRY.md) | `1` file | `1.8.0` | `READY_FOR_REVIEW` | **Supporting *(Live Index)*** | Master repository document index covering `11` `EVRA-ADR` + `EVRA-DOC-001`–`632` (`643` total `.md` artifacts) |
| `EVRA-DOC-579`, `585`, `586` | `.../99-registers/{15,21,22}-M2-3D-*.md` | `3` files | `1.0.0` | `READY_FOR_REVIEW` | **Supporting** | M2.3-D global token matrix, QA, & completion handover (`DES-PROP-001`–`006` resolved later in `EVRA-DOC-597`) |
| `EVRA-DOC-584` | [`20-M2-3D-DESIGN-DECISIONS-AND-PROPOSALS-REGISTER.md`](../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/99-registers/20-M2-3D-DESIGN-DECISIONS-AND-PROPOSALS-REGISTER.md) | `1` file | `1.1.0` | `APPROVED` | **Authoritative** | Reconciled in `9beb869` alongside `EVRA-DOC-597` |

---

## 5. Canonical Component Reconciliation (`155 / 155` Components Verified)

Verified directly across frozen `EVRA-DOC-368`, all `155` `v0.3.0` files in `01-foundation`..`08-infrastructure`, `EVRA-DOC-599` (`01-MASTER-155-COMPONENT-TOKEN-MAPPING-MATRIX.md`), and `EVRA-DOC-611` (`13-WEB-AND-NATIVE-ADAPTATION-MATRIX.md`):

- **Unique ID Check:** `155` specs found, `155` unique sequential IDs `EVRA-COMP-001` through `EVRA-COMP-155` (`0` duplicates, `0` gaps, `0` cross-register mismatches).
- **Spec Coverage:** All `155 / 155` components have corresponding `v0.3.0` (`READY_FOR_REVIEW`) individual Markdown specifications.
- **`WEB_ONLY` Exclusions Confirmed (`4 / 4`):** `EVRA-COMP-120` (`Kbd`), `EVRA-COMP-146` (`SkipLink`), `EVRA-COMP-149` (`ClientOnly`), and `EVRA-COMP-151` (`ThemeInitScript`) are tagged `WEB_ONLY` in both `v0.3.0` specs and `EVRA-DOC-599`, and explicitly marked `N/A (WEB_ONLY)` in `EVRA-DOC-611` (excluded from Native Figma design).

| Domain | Directory | ID Range | Count | Expected | Reconciliation |
|---|---|---|---:|---:|---|
| Foundation (`DOM-01`) | `01-foundation/` | `EVRA-COMP-001`–`018` | `18` | `18` | **MATCH (`100%`)** |
| Forms (`DOM-02`) | `02-forms/` | `EVRA-COMP-019`–`052` | `34` | `34` | **MATCH (`100%`)** |
| Navigation (`DOM-03`) | `03-navigation/` | `EVRA-COMP-053`–`063` | `11` | `11` | **MATCH (`100%`)** |
| Data Display (`DOM-04`) | `04-data-display/` | `EVRA-COMP-064`–`087` | `24` | `24` | **MATCH (`100%`)** |
| Feedback (`DOM-05`) | `05-feedback/` | `EVRA-COMP-088`–`101` | `14` | `14` | **MATCH (`100%`)** |
| Advanced Layout (`DOM-06`) | `06-advanced-layout/` | `EVRA-COMP-102`–`114` | `13` | `13` | **MATCH (`100%`)** |
| Specialized (`DOM-07`) | `07-specialized/` | `EVRA-COMP-115`–`132` | `18` | `18` | **MATCH (`100%`)** |
| Infrastructure (`DOM-08`) | `08-infrastructure/` | `EVRA-COMP-133`–`155` | `23` | `23` | **MATCH (`100%`)** |
| **Total** | `8` domains | `EVRA-COMP-001`–`155` | **`155`** | **`155`** | **`100%` RECONCILED** |

- **Verified Architecture Classification Breakdown (`EVRA-ADR-003`):** `STYLED_ONLY = 35`, `STYLED_WITH_BASIC_BEHAVIOR = 33`, `HEADLESS_AND_STYLED = 87` (sum = `155`, `0` drift).
- **Verified Platform Classification Breakdown (`EVRA-DOC-151`):** `SHARED_CONTRACT_WEB_NATIVE = 136`, `WEB_PRIMARY_NATIVE_ADAPTED = 15`, `WEB_ONLY = 4` (sum = `155`, `0` drift).
