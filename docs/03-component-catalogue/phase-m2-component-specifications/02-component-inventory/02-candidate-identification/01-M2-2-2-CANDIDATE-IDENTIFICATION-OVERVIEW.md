# Phase 03 M2.2.2 — Component Candidate Identification Overview

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-205` |
| **Title** | Phase 03 M2.2.2 — Component Candidate Identification Overview |
| **Version** | `1.1.0` |
| **Status** | `APPROVED` |
| **Approved Date** | `2026-12-17` |
| **Approved By** | `Ezhil` *(Maintainer — `DEC-P3-M2-012` `APPROVE_M2_2_2`)* |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Software Architect & Component Inventory Lead |
| **Reviewer** | Maintainer (`Ezhil` — Approved `2026-12-17`) |
| **Purpose** | Summarize the scope, governance compliance, category-to-candidate derivation outcomes, scope/provenance counts, open boundary questions, and strict non-allocation guarantees across all `50` taxonomy categories (`CAT-001`–`CAT-050`) in Phase 03 Milestone M2.2.2. |
| **Scope** | Covers all `15` M2.2.2 deliverables (`EVRA-DOC-205`–`219`) in `02-candidate-identification/`; allocates `0` canonical `EVRA-COMP-NNN` IDs and creates `0` runtime source files or `M2.3` specs. |
| **Related Documents** | [01-M2-2-INVENTORY-GOVERNANCE-OVERVIEW.md](../01-governance/01-M2-2-INVENTORY-GOVERNANCE-OVERVIEW.md), [02-CANONICAL-COMPONENT-IDENTIFICATION-METHODOLOGY.md](../01-governance/02-CANONICAL-COMPONENT-IDENTIFICATION-METHODOLOGY.md), [03-COMPONENT-INVENTORY-DATA-DICTIONARY.md](../01-governance/03-COMPONENT-INVENTORY-DATA-DICTIONARY.md), [04-SCOPE-AND-PROVENANCE-RULES.md](../01-governance/04-SCOPE-AND-PROVENANCE-RULES.md), [05-COMPONENT-ID-ALLOCATION-STANDARD.md](../01-governance/05-COMPONENT-ID-ALLOCATION-STANDARD.md) |

---

## 1. Purpose & Stage Boundaries

Milestone **M2.2.2 (Component Candidate Identification)** executes Steps 1–3 (plus preliminary cross-category overlap flagging from Step 4) of the approved methodology ([EVRA-DOC-180](../01-governance/02-CANONICAL-COMPONENT-IDENTIFICATION-METHODOLOGY.md)) across every single approved EVRA UI taxonomy category (`CAT-001` through `CAT-050`, `8` domains).

### Hard M2.2.2 Governance Invariants
1. **Zero Canonical ID Allocation:** All `207` candidate entries (`CAND-001`–`CAND-207`) hold temporary candidate reference IDs only. Canonical `Field #1 Component ID` stays strictly **`UNASSIGNED`** (or **`NONE`** for permanently excluded `OUT_OF_SCOPE` entries such as `ProductCard`), per [EVRA-DOC-183](../01-governance/05-COMPONENT-ID-ALLOCATION-STANDARD.md). Zero `EVRA-COMP-NNN` identifiers are assigned or reserved before `M2.2.4`.
2. **Categories != Components:** `50` taxonomy categories (`CAT-001`–`CAT-050`) yielded **`207`** distinct candidate records evaluated against the 26-field dictionary ([EVRA-DOC-181](../01-governance/03-COMPONENT-INVENTORY-DATA-DICTIONARY.md)), alongside explicit Compound Subcomponent, Variant, Hook, Utility, and Token Set audit tables separating non-component helpers and parent-owned parts from standalone component candidates.
3. **Neutrality Ahead of M2.2.3:** Genuine naming overlaps, alias pairs (`Divider` vs. `Separator`, `Surface` vs. `Paper`, `PinInput` vs. `OtpInput`, `Snackbar` vs. `Toast`, `Backdrop` vs. `Overlay`, `NoSsr` vs. `ClientOnly`), and compound export boundary questions are preserved verbatim as **`NEEDS_DECISION`** and routed to [13-UNRESOLVED-QUESTIONS-AND-OWNERSHIP-REGISTER.md](./13-UNRESOLVED-QUESTIONS-AND-OWNERSHIP-REGISTER.md) (`EVRA-DOC-217`) rather than silently resolved here.
4. **Immutability of Approved Baselines:** Phase 00 (`EVRA-DOC-001`–`013`), Phase 01 (`EVRA-DOC-014`–`036`), Phase 02 (`EVRA-ADR-001`–`011`), M1 (`EVRA-DOC-120`–`146`), M2.1 (`EVRA-DOC-147`–`178`), and M2.2.1 (`EVRA-DOC-179`–`204`) remain completely unmodified.

---

## 2. Deliverable Inventory (`EVRA-DOC-205`–`219`)

| Seq | Document ID | Filename | Coverage / Responsibility | Status |
|---:|---|---|---|---|
| 1 | `EVRA-DOC-205` | [01-M2-2-2-CANDIDATE-IDENTIFICATION-OVERVIEW.md](./01-M2-2-2-CANDIDATE-IDENTIFICATION-OVERVIEW.md) | Executive summary, counts, and hard M2.2.2 boundaries | `IN_REVIEW` |
| 2 | `EVRA-DOC-206` | [02-M2-2-2-METHODOLOGY-AND-EVIDENCE-REGISTER.md](./02-M2-2-2-METHODOLOGY-AND-EVIDENCE-REGISTER.md) | Execution trace of methodology Steps 1–3, source evidence, & audit criteria | `IN_REVIEW` |
| 3 | `EVRA-DOC-207` | [03-FOUNDATION-CANDIDATE-INVENTORY.md](./03-FOUNDATION-CANDIDATE-INVENTORY.md) | Domain 1 (`CAT-001`–`CAT-006`): `CAND-001`–`CAND-029` (`29` records) | `IN_REVIEW` |
| 4 | `EVRA-DOC-208` | [04-FORMS-CANDIDATE-INVENTORY.md](./04-FORMS-CANDIDATE-INVENTORY.md) | Domain 2 (`CAT-007`–`CAT-014`): `CAND-030`–`CAND-069` (`40` records) | `IN_REVIEW` |
| 5 | `EVRA-DOC-209` | [05-NAVIGATION-CANDIDATE-INVENTORY.md](./05-NAVIGATION-CANDIDATE-INVENTORY.md) | Domain 3 (`CAT-015`–`CAT-017`): `CAND-070`–`CAND-081` (`12` records) | `IN_REVIEW` |
| 6 | `EVRA-DOC-210` | [06-DATA-DISPLAY-CANDIDATE-INVENTORY.md](./06-DATA-DISPLAY-CANDIDATE-INVENTORY.md) | Domain 4 (`CAT-018`–`CAT-023`): `CAND-082`–`CAND-109` (`28` records incl. `ProductCard`) | `IN_REVIEW` |
| 7 | `EVRA-DOC-211` | [07-FEEDBACK-CANDIDATE-INVENTORY.md](./07-FEEDBACK-CANDIDATE-INVENTORY.md) | Domain 5 (`CAT-024`–`CAT-029`): `CAND-110`–`CAND-130` (`21` records) | `IN_REVIEW` |
| 8 | `EVRA-DOC-212` | [08-ADVANCED-LAYOUT-CANDIDATE-INVENTORY.md](./08-ADVANCED-LAYOUT-CANDIDATE-INVENTORY.md) | Domain 6 (`CAT-030`–`CAT-035`): `CAND-131`–`CAND-149` (`19` records) | `IN_REVIEW` |
| 9 | `EVRA-DOC-213` | [09-SPECIALIZED-CANDIDATE-INVENTORY.md](./09-SPECIALIZED-CANDIDATE-INVENTORY.md) | Domain 7 (`CAT-036`–`CAT-043`): `CAND-150`–`CAND-178` (`29` records) | `IN_REVIEW` |
| 10 | `EVRA-DOC-214` | [10-INFRASTRUCTURE-CANDIDATE-INVENTORY.md](./10-INFRASTRUCTURE-CANDIDATE-INVENTORY.md) | Domain 8 (`CAT-044`–`CAT-050`): `CAND-179`–`CAND-207` (`29` records) | `IN_REVIEW` |
| 11 | `EVRA-DOC-215` | [11-CROSS-DOMAIN-RELATIONSHIP-AND-DUPLICATE-ANALYSIS.md](./11-CROSS-DOMAIN-RELATIONSHIP-AND-DUPLICATE-ANALYSIS.md) | Duplicate clusters, composition dependencies, & cross-domain collisions | `IN_REVIEW` |
| 12 | `EVRA-DOC-216` | [12-CANDIDATE-SCOPE-AND-PROVENANCE-ASSESSMENT.md](./12-CANDIDATE-SCOPE-AND-PROVENANCE-ASSESSMENT.md) | Exact scope, provenance (`SOURCE_DERIVED` vs `SOURCE_ADAPTED` vs `PROPOSED`), tier, & platform rollups | `IN_REVIEW` |
| 13 | `EVRA-DOC-217` | [13-UNRESOLVED-QUESTIONS-AND-OWNERSHIP-REGISTER.md](./13-UNRESOLVED-QUESTIONS-AND-OWNERSHIP-REGISTER.md) | `M22-FND-NNN` findings, duplicate merges, & `44` open `M2.2.3` ownership questions (`Q-M22-001`–`044`) | `IN_REVIEW` |
| 14 | `EVRA-DOC-218` | [14-M2-2-2-VALIDATION-AND-QA-REPORT.md](./14-M2-2-2-VALIDATION-AND-QA-REPORT.md) | Automated + structural QA verification across all `15` M2.2.2 deliverables | `IN_REVIEW` |
| 15 | `EVRA-DOC-219` | [15-M2-2-2-COMPLETION-AND-HANDOVER-REPORT.md](./15-M2-2-2-COMPLETION-AND-HANDOVER-REPORT.md) | Handover checklist & `M2.2.3` Boundary & Ownership Review entry gate | `IN_REVIEW` |

---

## 3. Domain Coverage Summary (`50` / `50` Categories Covered)

| Domain | Categories Covered | Candidate ID Range | Total Candidate Records | Key Baseline Notes |
|---|---|---|---:|---|
| 1. Foundation | `CAT-001`–`CAT-006` (`6`) | `CAND-001`–`CAND-029` | `29` | `Box`, `Typography`, `Button`, `IconButton`, `ToggleButton`, `Icon`, `Divider`, `Surface` + boundary questions |
| 2. Forms | `CAT-007`–`CAT-014` (`8`) | `CAND-030`–`CAND-069` | `40` | Rich control cluster (`Input`/`TextField`, `Checkbox`, `Select`/`Combobox`, `DatePicker`, `FileUpload`) + merge candidates |
| 3. Navigation | `CAT-015`–`CAT-017` (`3`) | `CAND-070`–`CAND-081` | `12` | `Link`, `Tabs`, `Breadcrumbs`, `Menu`, `Pagination` + `DropdownMenu`/`Menu` merge check |
| 4. Data Display | `CAT-018`–`CAT-023` (`6`) | `CAND-082`–`CAND-109` | `28` | Includes permanently excluded `CAND-092` `ProductCard` (`OUT_OF_SCOPE` / `NONE`) |
| 5. Feedback | `CAT-024`–`CAT-029` (`6`) | `CAND-110`–`CAND-130` | `21` | `Alert`, `Toast`, `Spinner`, `Progress`, `Skeleton`, `Dialog`, `AlertDialog`, `Popover`, `Tooltip` + `Snackbar` check |
| 6. Advanced Layout | `CAT-030`–`CAT-035` (`6`) | `CAND-131`–`CAND-149` | `19` | `AppShell`, `Grid`, `SplitPane`, `Drawer`, `BottomSheet`, `ScrollArea`, `Container` + overlap questions |
| 7. Specialized | `CAT-036`–`CAT-043` (`8`) | `CAND-150`–`CAND-178` | `29` | `Calendar`, `EventCalendar`, `CommandPalette`, `RichTextEditor`, `SortableList`, `FilterBar`, `Tour` + `CalendarHeaderControls` (`SRC-003` L571) |
| 8. Infrastructure | `CAT-044`–`CAT-050` (`7`) | `CAND-179`–`CAND-207` | `29` | `ThemeProvider`, `Portal`, `Overlay`, `FocusScope`, `VisuallyHidden`, `LiveRegion`, `SkipLink`, `ClientOnly`, `ErrorBoundary`, `ThemeInitScript` |
| **Total** | **`50` / `50` (`100%`)** | **`CAND-001`–`CAND-207`** | **`207`** | **`0` `EVRA-COMP-NNN` IDs allocated** |
