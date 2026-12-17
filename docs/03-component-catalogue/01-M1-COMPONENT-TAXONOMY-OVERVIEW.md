# Phase 03 M1 Overview — EVRA UI Component Taxonomy

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-120` |
| **Title** | Phase 03 M1 Overview — EVRA UI Component Taxonomy |
| **Version** | `1.0.0` |
| **Status** | `APPROVED` |
| **Approved Date** | `2026-12-17` |
| **Approved By** | `Ezhil` *(Maintainer — `DEC-P3-M1-001`, `DEC-P3-M1-002`, `DEC-P3-M1-003`; M1.1 evidence `EVRA-DOC-133`–`139`)* |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Software Architect & Component System Lead |
| **Reviewer** | Maintainer (`Ezhil` — Approved `2026-12-17`) |
| **Purpose** | Establish the scope, governance boundaries, source provenance rules, eight-domain structure, architectural constraints, and acceptance criteria for Phase 03 Milestone M1 (50-Category Component Taxonomy). |
| **Scope** | Authoring and validation of `CAT-001` through `CAT-050` across all eight domains under `docs/03-component-catalogue/` (`EVRA-DOC-120`–`132`); excludes Phase 03 M2 component specs, M3 TypeScript registry code, manifests, and component implementation. |
| **Related Documents** | [02-50-CATEGORY-MASTER-CATALOGUE.md](./02-50-CATEGORY-MASTER-CATALOGUE.md), [11-COMPONENT-CATEGORY-OWNERSHIP-MATRIX.md](./11-COMPONENT-CATEGORY-OWNERSHIP-MATRIX.md), [12-TAXONOMY-VALIDATION-AND-QUALITY-REPORT.md](./12-TAXONOMY-VALIDATION-AND-QUALITY-REPORT.md), [13-M1-COMPLETION-AND-MAINTAINER-REVIEW.md](./13-M1-COMPLETION-AND-MAINTAINER-REVIEW.md), [50-CATEGORY-TAXONOMY-VALIDATION.md](../00-overview/50-CATEGORY-TAXONOMY-VALIDATION.md), [05-ASSUMPTIONS-AND-CONSTRAINTS.md](../00-overview/05-ASSUMPTIONS-AND-CONSTRAINTS.md), [08-PROJECT-BOUNDARIES.md](../00-overview/08-PROJECT-BOUNDARIES.md), [06-PACKAGE-ARCHITECTURE.md](../02-architecture/06-PACKAGE-ARCHITECTURE.md), [11-SELECTIVE-HYBRID-COMPONENT-ARCHITECTURE.md](../02-architecture/11-SELECTIVE-HYBRID-COMPONENT-ARCHITECTURE.md) |
| **Source References** | [UI Component Categories.txt](../resource/UI%20Component%20Categories.txt) (`SRC-003`), [Creating a UI Library.txt](../resource/Creating%20a%20UI%20Library.txt) (`SRC-002`), [PHASE-02-8-COMPLETION-AND-HANDOVER-REPORT.md](../02-architecture/phase-02-8/PHASE-02-8-COMPLETION-AND-HANDOVER-REPORT.md) (`EVRA-DOC-119`), `HEAD` `45da0ef879a3c29cf001a93337f9313a4636c51c` (`dev/create-document`). |
| **Related ADRs** | `EVRA-ADR-001` (`ACCEPTED`), `EVRA-ADR-003` (`ACCEPTED`), `EVRA-ADR-005` (`ACCEPTED`), `EVRA-ADR-007` (`ACCEPTED`), `EVRA-ADR-008` (`ACCEPTED`). |

---

## 1. Purpose and Scope

Phase 03 Milestone `M1` (**Component Taxonomy**) defines, classifies, documents, and validates all **50 component categories** (`CAT-001` through `CAT-050`) for the EVRA UI ecosystem before Phase 03 `M2` component specifications or `M3` TypeScript component registry implementation begin.

### Deliverable Boundaries

- **Included in M1:** All 50 category IDs (`CAT-001`–`CAT-050`), canonical names, kebab-case slugs, domain assignments, 15-field category specifications, representative component ownership mappings, cross-platform applicability, architecture consistency checks, and reconciliation of `Q-005` and `EVRA-DOC-013`.
- **Excluded from M1:** Component API props tables (`M2` / Phase 04), `@evra-ui/*` TypeScript registry source code (`M3`), `package.json`/lockfile edits, React/React Native UI code, and any Git commits or pushes.

---

## 2. Authorization and Provenance Basis

- **Prerequisite Baseline Approved:** Phase 00 (`EVRA-DOC-001`–`013`), Phase 01 (`EVRA-DOC-014`–`036`), and Phase 02 (`EVRA-DOC-037`–`062`, `EVRA-DOC-073`, `EVRA-DOC-113`–`119`, plus `11`/`11` `ACCEPTED` ADRs) committed at `45da0ef879a3c29cf001a93337f9313a4636c51c` on `dev/create-document`.
- **Q-005 Deferral Mandate:** Approved Option A (`2026-12-16`) assigned authoring and validating all 50 individual categories `01`–`50` explicitly to `Phase 03 -> Milestone M1 -> docs/03-component-catalogue/`, preserving the eight domain ranges verified in `SRC-003`.
- **Source Provenance Honesty (`SRC-003`):**
  - Verbatim **source-derived** category names in `SRC-003` are preserved (`Buttons`, `Data Tables`, `Data Visualization`, `Date and Time`, `Scheduling`, `Providers`).
  - **Source-adapted** names refine source labels to eliminate ambiguity (`Selection Controls` adapting `SRC-003` L342 `"selection"` slug; `Portals & Overlay Layers` reconciling `SRC-003` L110 `"DOM Utilities"` per `EVRA-DOC-013` Sec. 16).
  - All remaining newly authored category names (`42` new + `2` source-adapted = `44` total) are explicitly tagged **`PROPOSED`** pending Maintainer M1 approval; none are falsely attributed to `SRC-003`.

---

## 3. Eight-Domain Structural Allocation (`SRC-003` Sec. 2)

| Domain | Document | Category Range | Category IDs | Count | Primary Responsibility |
|---|---|---|---|---:|---|
| Foundation | [03-FOUNDATION-CATEGORIES.md](./03-FOUNDATION-CATEGORIES.md) | `01–06` | `CAT-001`–`CAT-006` | `6` | Basic visual, layout, typographic, icon, surface, and divider building blocks |
| Forms | [04-FORM-CATEGORIES.md](./04-FORM-CATEGORIES.md) | `07–14` | `CAT-007`–`CAT-014` | `8` | User input controls, structured form wrappers, validation slots, pickers, and uploads |
| Navigation | [05-NAVIGATION-CATEGORIES.md](./05-NAVIGATION-CATEGORIES.md) | `15–17` | `CAT-015`–`CAT-017` | `3` | Application navigation bars, links, tabs, steppers, menus, and pagination |
| Data Display | [06-DATA-DISPLAY-CATEGORIES.md](./06-DATA-DISPLAY-CATEGORIES.md) | `18–23` | `CAT-018`–`CAT-023` | `6` | Structured data presentation, cards, lists, tables, badges, media, and visualization |
| Feedback | [07-FEEDBACK-CATEGORIES.md](./07-FEEDBACK-CATEGORIES.md) | `24–29` | `CAT-024`–`CAT-029` | `6` | System status feedback, alerts, toasts, progress/loading, dialogs, tooltips, and fallbacks |
| Advanced Layout | [08-ADVANCED-LAYOUT-CATEGORIES.md](./08-ADVANCED-LAYOUT-CATEGORIES.md) | `30–35` | `CAT-030`–`CAT-035` | `6` | Application shells, responsive grids, split panes, drawers/sheets, and virtualized containers |
| Specialized | [09-SPECIALIZED-CATEGORIES.md](./09-SPECIALIZED-CATEGORIES.md) | `36–43` | `CAT-036`–`CAT-043` | `8` | Domain-agnostic specialized UI widgets (date/time, scheduling, commands, editors, tours) |
| Infrastructure | [10-INFRASTRUCTURE-CATEGORIES.md](./10-INFRASTRUCTURE-CATEGORIES.md) | `44–50` | `CAT-044`–`CAT-050` | `7` | Theme providers, portals/overlays, focus/interaction guards, a11y helpers, positioning, SSR/responsive primitives |
| **Total** | **`EVRA-DOC-122`–`129`** | **`01–50`** | **`CAT-001`–`CAT-050`** | **`50`** | Complete 8-domain EVRA UI component taxonomy |

---

## 4. Approved Architecture Constraints Applied to Taxonomy Design

1. **Package Topology (`EVRA-ADR-001`, `EVRA-DOC-042`–`043`):** Categories represent functional component families—never one-to-one mirrors of packages (`@evra-ui/tokens`, `@evra-ui/theme`, `@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/react`, `@evra-ui/native`, `@evra-ui/icons`).
2. **Selective Hybrid Model (`EVRA-ADR-003`, `EVRA-DOC-047`, `Q-020`):** Categories classify platform scope honestly without forcing Web/Native runtime symmetry or forcing headless primitives onto `STYLED_ONLY` components.
3. **Platform Separation (`EVRA-DOC-045`, `EVRA-DOC-046`):** Shared contracts/state live in `@evra-ui/core`, styling contracts/themes in `@evra-ui/tokens`/`@evra-ui/theme`, DOM/ARIA/keyboard focus in `@evra-ui/headless-web` + `@evra-ui/react`, and Native `Pressable`/VoiceOver/TalkBack/`StyleSheet` in `@evra-ui/native/headless` + `@evra-ui/native`.
4. **API, Composition & Events (`EVRA-ADR-007`, `EVRA-DOC-048`):** Excludes runtime `sx` prop; distinguishes Web `onClick`/`className` vs. Native `onPress`/`style` boundaries; normalizes future registry tiers (`Q-020`) to `STYLED_ONLY | STYLED_WITH_BASIC_BEHAVIOR | HEADLESS_AND_STYLED`.
5. **Accessibility Baseline (`EVRA-ADR-008`, `EVRA-DOC-052`, `DEC-P1-001`):** Web targets `WCAG 2.2 Level AA` (`SC 2.4.11` Focus Not Obscured, `SC 2.5.7` Dragging Movements alternatives, `SC 2.5.8` `24x24 CSS px` target/spacing); Native targets VoiceOver/TalkBack, `>= 44x44 pt` iOS / `>= 48x48 dp` Android `hitSlop`, and `allowFontScaling`.
6. **Domain-Agnostic Library Scope (`EVRA-DOC-009`, `Q-021`):** Business-specific compositions such as `ProductCard` (`SRC-003` L576) remain strictly excluded from all core `@evra-ui/*` categories.

---

## 5. Deliverable Inventory (`EVRA-DOC-120` – `EVRA-DOC-132`)

| Doc ID | File | Scope | Status |
|---|---|---|---|
| `EVRA-DOC-120` | [01-M1-COMPONENT-TAXONOMY-OVERVIEW.md](./01-M1-COMPONENT-TAXONOMY-OVERVIEW.md) | M1 overview, scope, source provenance, and architecture constraints | `APPROVED` |
| `EVRA-DOC-121` | [02-50-CATEGORY-MASTER-CATALOGUE.md](./02-50-CATEGORY-MASTER-CATALOGUE.md) | Consolidated 50-category master reference table (`CAT-001`–`CAT-050`) | `APPROVED` |
| `EVRA-DOC-122` | [03-FOUNDATION-CATEGORIES.md](./03-FOUNDATION-CATEGORIES.md) | Foundation domain (`CAT-001`–`CAT-006`) | `APPROVED` |
| `EVRA-DOC-123` | [04-FORM-CATEGORIES.md](./04-FORM-CATEGORIES.md) | Forms domain (`CAT-007`–`CAT-014`) | `APPROVED` |
| `EVRA-DOC-124` | [05-NAVIGATION-CATEGORIES.md](./05-NAVIGATION-CATEGORIES.md) | Navigation domain (`CAT-015`–`CAT-017`) | `APPROVED` |
| `EVRA-DOC-125` | [06-DATA-DISPLAY-CATEGORIES.md](./06-DATA-DISPLAY-CATEGORIES.md) | Data Display domain (`CAT-018`–`CAT-023`) | `APPROVED` |
| `EVRA-DOC-126` | [07-FEEDBACK-CATEGORIES.md](./07-FEEDBACK-CATEGORIES.md) | Feedback domain (`CAT-024`–`CAT-029`) | `APPROVED` |
| `EVRA-DOC-127` | [08-ADVANCED-LAYOUT-CATEGORIES.md](./08-ADVANCED-LAYOUT-CATEGORIES.md) | Advanced Layout domain (`CAT-030`–`CAT-035`) | `APPROVED` |
| `EVRA-DOC-128` | [09-SPECIALIZED-CATEGORIES.md](./09-SPECIALIZED-CATEGORIES.md) | Specialized domain (`CAT-036`–`CAT-043`) | `APPROVED` |
| `EVRA-DOC-129` | [10-INFRASTRUCTURE-CATEGORIES.md](./10-INFRASTRUCTURE-CATEGORIES.md) | Infrastructure domain (`CAT-044`–`CAT-050`) | `APPROVED` |
| `EVRA-DOC-130` | [11-COMPONENT-CATEGORY-OWNERSHIP-MATRIX.md](./11-COMPONENT-CATEGORY-OWNERSHIP-MATRIX.md) | Representative component canonical ownership matrix & boundary resolutions | `APPROVED` |
| `EVRA-DOC-131` | [12-TAXONOMY-VALIDATION-AND-QUALITY-REPORT.md](./12-TAXONOMY-VALIDATION-AND-QUALITY-REPORT.md) | Completeness, domain, slug, ownership, platform & ADR consistency audit | `APPROVED` |
| `EVRA-DOC-132` | [13-M1-COMPLETION-AND-MAINTAINER-REVIEW.md](./13-M1-COMPLETION-AND-MAINTAINER-REVIEW.md) | M1 completion summary, QA results, maintainer decisions & M2 handover gate | `APPROVED` |

---

## 6. M1 Acceptance Criteria Summary

M1 reaches `READY_FOR_MAINTAINER_REVIEW` only when: all 50 categories (`CAT-001`–`CAT-050`) and 8 domain counts match exactly; every ID, name, and slug is unique; representative components hold one unambiguous canonical owner; Web/Native applicability and ADR alignment are verified; `02-50-CATEGORY-MASTER-CATALOGUE.md` matches all eight domain documents `03-`–`10-`; automated validation checks pass with zero unresolved `CRITICAL` or `HIGH` defects; and `Q-005` / `EVRA-DOC-013` are accurately reconciled without self-approving M1.
