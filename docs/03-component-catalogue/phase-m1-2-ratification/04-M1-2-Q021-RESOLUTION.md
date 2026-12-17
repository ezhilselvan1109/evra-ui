# Phase 03 M1.2 — `Q-021` Binding Resolution: Specialized & Heavy-Widget Scope Boundary

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-143` |
| **Title** | Phase 03 M1.2 — `Q-021` Binding Resolution: Specialized & Heavy-Widget Scope Boundary |
| **Version** | `1.0.0` |
| **Status** | `APPROVED` |
| **Approved Date** | `2026-12-17` |
| **Approved By** | `Ezhil` *(Maintainer — `DEC-P3-M1-003` `ACCEPT`)* |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Software Architect & Scope Governance Lead |
| **Reviewer** | Maintainer (`Ezhil` — Approved `2026-12-17`) |
| **Purpose** | Codify the approved `Q-021` / `DEC-P3-M1-003` boundary separating canonical taxonomy ownership (`M1`) from implementation wave priority/release commitments and preserving permanent `OUT_OF_SCOPE` exclusion of `ProductCard`. |
| **Scope** | Heavy/specialized categories (`CAT-013`, `CAT-021`, `CAT-023`, `CAT-032`, `CAT-036`–`043`) and business-domain exclusion (`EVRA-DOC-009` Sec. 4). |
| **Related Documents** | [08-PROJECT-BOUNDARIES.md](../../00-overview/08-PROJECT-BOUNDARIES.md), [04-M1-1-Q021-HEAVY-WIDGET-SCOPE-REVIEW.md](../phase-m1-1-review/04-M1-1-Q021-HEAVY-WIDGET-SCOPE-REVIEW.md), [02-M1-2-FORMAL-M1-DECISION-RECORD.md](./02-M1-2-FORMAL-M1-DECISION-RECORD.md) |

---

## 1. Approved Resolution (`DEC-P3-M1-003` — `ACCEPT`, `2026-12-17`)

`Q-021` is formally **`RESOLVED — ACCEPTED`**:

1. **Mandatory Scope Separation Rule (`M11-FND-002` Resolved):**
   > **Taxonomy inclusion does not imply Wave-1 implementation priority, implementation authorization, or release commitment.**
2. **Permanent Domain-Agnostic Exclusion Preserved (`EVRA-DOC-009` Sec. 4):**
   * `ProductCard` (`SRC-003` L576) and all business-entity compositions remain permanently **`OUT_OF_SCOPE`** for `@evra-ui/*` core library packages (permitted only in consumer applications or demo apps).
3. **Retained Complex Canonical Categories:**
   * `CAT-013` (`File Upload & Dropzones`), `CAT-021` (`Data Tables`), `CAT-023` (`Data Visualization`), `CAT-032` (`Split & Resizable Panes`), and `CAT-036`–`CAT-043` (`Date and Time`, `Scheduling`, `Command & Shortcut Palettes`, `Rich Text & Markdown`, `Code & Technical Content`, `Sortable & Drag-Reorder`, `Search, Filter & Query Builders`, `Guided Tours & Onboarding`) remain valid canonical taxonomy entries in `EVRA-DOC-121` and `EVRA-DOC-123`–`128`.

---

## 2. Mandatory Independent Wave-Planning Dimensions

When scoping `M2` specifications and Phase 07+ implementation plans for heavy or specialized components (`DataTable`, `ChartContainer`/`ChartTooltip`, `EventCalendar`, `FileUpload`/`Dropzone`, `SplitPane`, `CommandPalette`, `RichTextEditor`, `SortableList`, `QueryBuilder`, `Tour`), each component wave must be planned independently based on:
1. **Dependencies** (requiring Foundation `Button`/`Icon`/`Surface`, Forms `Input`/`Checkbox`, and Infrastructure `Portal`/`FocusScope`/`FloatingAnchor` baselines first).
2. **Complexity** (state machines, layout algorithms, interval collisions, SVG geometry, virtualization).
3. **Accessibility Requirements** (`WCAG 2.2` `SC 2.4.11` / `SC 2.5.7` / `SC 2.5.8`, keyboard navigation, tabular/screen-reader fallbacks).
4. **Platform Differences** (Web HTML `<table>`/drag-drop/CSS Grid vs. Native `Modal`/day-agenda/callback picker/`react-native-svg` optional peer).
5. **Performance Constraints** (virtualization, memoization, `NFR-015` bundle budgets — subject to `DEC-P1-002` `TARGET_PENDING` gates).
6. **Implementation Priority & Release Planning** (decided explicitly per phase without inventing ungrounded schedules in M1).
