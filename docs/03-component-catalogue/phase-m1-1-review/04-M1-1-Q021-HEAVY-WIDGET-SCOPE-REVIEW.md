# Phase 03 M1.1 — Q-021 Review: Specialized & Heavy-Widget Scope Boundary

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-136` |
| **Title** | Phase 03 M1.1 — Q-021 Review: Specialized & Heavy-Widget Scope Boundary |
| **Version** | `1.0.0` |
| **Status** | `APPROVED` |
| **Approved Date** | `2026-12-17` |
| **Approved By** | `Ezhil` *(Maintainer — `DEC-P3-M1-003` `ACCEPT`)* |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Software Architect & Scope Governance Reviewer |
| **Reviewer** | Maintainer (`Ezhil` — Approved `2026-12-17`) |
| **Purpose** | Audit specialized and heavy component categories against `EVRA-DOC-009` (`ProductCard` exclusion) and separate canonical taxonomy ownership (`M1`) from specification effort, complexity, implementation wave, and release readiness (`Q-021`). |
| **Scope** | Evaluates `CAT-013`, `CAT-021`, `CAT-023`, `CAT-032`, `CAT-036`–`CAT-043`, plus `ProductCard` (`SRC-003` L576). |
| **Related Documents** | [08-PROJECT-BOUNDARIES.md](../../00-overview/08-PROJECT-BOUNDARIES.md), [06-DATA-DISPLAY-CATEGORIES.md](../06-DATA-DISPLAY-CATEGORIES.md), [09-SPECIALIZED-CATEGORIES.md](../09-SPECIALIZED-CATEGORIES.md), [11-COMPONENT-CATEGORY-OWNERSHIP-MATRIX.md](../11-COMPONENT-CATEGORY-OWNERSHIP-MATRIX.md), [06-M1-1-FORMAL-MAINTAINER-DECISIONS.md](./06-M1-1-FORMAL-MAINTAINER-DECISIONS.md) |

---

## 1. Governance Principle Evaluated

Taxonomy inclusion establishes **canonical category ownership and architectural boundaries**—it does **NOT** imply Wave-1 implementation priority, sprint inclusion, or immediate release readiness (`M10` baseline in `SRC-003` L764 covers only initial core primitives `Button`, `Typography`, `Box`, `Input`, `Checkbox`). Deleting valid specialized categories because their widgets are complex would break `SRC-003`'s 50-category baseline; treating every specialized widget as Wave-1 work would bloat initial delivery risk.

---

## 2. Heavy & Specialized Component Complexity Audit (`M11-FND-002`)

| Component(s) | Canonical Category | Foundation & Infrastructure Dependencies | Platform Differences | Accessibility & Performance Hazards | Independent Implementation Planning Assessment |
|---|---|---|---|---|---|
| `ProductCard` (`SRC-003` L576) | **`OUT_OF_SCOPE`** *(Consumer / Demo App Only)* | Would compose `Card`, `Image`, `Typography`, `Button` | E-commerce domain entity | Domain-coupled UI leak risk (`EVRA-DOC-009` Sec. 4) | **Permanently excluded** from core `@evra-ui/*` packages (`Q-021`) |
| `DataTable` (`SRC-003` L108, L574) | `CAT-021` (`Data Tables`) | `Table`, `Checkbox` (`CAT-010`), `Pagination` (`CAT-017`), `VirtualList` (`CAT-034`) | Web `<table>`/`aria-sort`; Native horizontal/stacked cards | Sticky focus `SC 2.4.11`; large-dataset row virtualization (`NFR-015` `TARGET_PENDING`) | Retain canonical slot; plan post-initial wave (`M2+`) after Foundation/Forms/Navigation settle |
| `ChartContainer`, `ChartTooltip` (`SRC-003` L109) | `CAT-023` (`Data Visualization`) | `FloatingAnchor` (`CAT-048`), SVG primitives | Web `<svg>`; Native optional `react-native-svg` (`CON-008`) | Non-visual tabular/summary data alternatives; SVG tree bundle overhead | Retain canonical slot; separate charting wave planning (`M2+`) |
| `FileUpload`, `Dropzone` (`SRC-003` L575) | `CAT-013` (`File Upload & Dropzones`) | `Button` (`CAT-003`), `Progress` (`CAT-026`) | Web HTML5 drag-drop; Native Expo callback adapter (`CON-008`) | Keyboard file-picker trigger + live queue updates; zero HTTP transport in EVRA | Retain canonical slot; plan explicit Native callback contract separately from Wave-1 inputs |
| `Calendar` (`SRC-003` L106) | `CAT-036` (`Date and Time`) | `Buttons` (`CAT-003`), `CalendarHeaderControls` | Web ARIA `role="grid"`; Native touch grid | Full keyboard grid traversal & locale edge cases | Plan before `CAT-012` `DatePicker` composition |
| `EventCalendar` (`SRC-003` L107) | `CAT-037` (`Scheduling`) | `Calendar` (`CAT-036`), `Popover` (`CAT-028`), `ScrollArea` (`CAT-034`) | Web multi-column timeline; Native day/agenda list | Overlapping interval layout performance & non-drag slot selection (`SC 2.5.7`) | High-complexity specialized wave after `Calendar` & `Popover` |
| `SplitPane` (`CAT-032`), `CommandPalette` (`CAT-038`), `RichTextEditor` (`CAT-039`), `CodeBlock`/`DiffViewer` (`CAT-040`), `SortableList` (`CAT-041`), `QueryBuilder` (`CAT-042`), `Tour` (`CAT-043`) | `CAT-032`, `CAT-038`–`CAT-043` | Infrastructure overlays (`CAT-045`–`048`), Foundation inputs/typography | Web-Primary DOM shortcuts/editing/resizing vs Native sheet/gesture adaptations | `SC 2.5.7` keyboard/button reorder & splitter controls; `SC 2.4.11` spotlight scroll; XSS-safe AST Markdown (`EVRA-DOC-006` Sec. 4.1) | Retain canonical owners in `CAT-001`–`050`; gate per-wave release scheduling cleanly behind Phase 04–07 planning (`Q-021`) |

---

## 3. Recommendation & Binding Decision (`Q-021` / `DEC-P3-M1-003`)

* **Reviewer Recommendation (M1.1 Historical):** **`ACCEPT`** *(decoupling canonical taxonomy from implementation wave priority)*
* **Formal Maintainer Ruling (M1.2 — `2026-12-17`):** **`ACCEPT` (`APPROVED` by `Ezhil`, `DEC-P3-M1-003` — resolves `M11-FND-002` and locks `ProductCard` `OUT_OF_SCOPE` exclusion)**
* **Proposed Binding Rule Once Accepted:**
  1. Permanently exclude `ProductCard` (`SRC-003` L576) and all business-entity components from `@evra-ui/*` packages per `EVRA-DOC-009` Sec. 4.
  2. Retain `CAT-013`, `CAT-021`, `CAT-023`, `CAT-032`, and `CAT-036`–`CAT-043` inside the authoritative 50-category taxonomy with explicit **`M1` Taxonomy Inclusion != Implementation Priority / Release Commitment** governance (`M11-FND-002`).
  3. Require heavy/specialized component specifications (`M2` / Phase 04) and planning phases (`Phase 07`) to sequence dependencies cleanly after core Wave-1 controls (`Button`, `Typography`, `Box`, `Input`, `Checkbox`) without inventing unsubstantiated delivery dates.
