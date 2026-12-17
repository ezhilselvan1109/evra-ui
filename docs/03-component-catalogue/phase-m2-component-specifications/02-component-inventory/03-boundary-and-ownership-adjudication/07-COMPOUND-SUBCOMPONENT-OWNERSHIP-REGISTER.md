# Phase 03 M2.2.3 — Compound Subcomponent Ownership Register

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-264` |
| **Title** | Phase 03 M2.2.3 — Compound Subcomponent Ownership Register |
| **Version** | `1.1.0` |
| **Status** | `IN_REVIEW` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Software Architect & Component Boundary Auditor |
| **Reviewer** | Maintainer (`Ezhil` — Pending M2.2.3.2 Verification & Formal M2.2.3 Rulings) |
| **Purpose** | Explicitly separate parent-owned `COMPOUND_SUBCOMPONENT` parts (strict `1:1` parent owners, ineligible for standalone `EVRA-COMP-NNN` IDs per `EVRA-DOC-180` Sec. `1` & `EVRA-DOC-183` Sec. `3`, closing `M2231-FND-001` & `002`) from shared multi-parent primitives (`PENDING_MAINTAINER_DECISION`). |
| **Scope** | Covers all `9` compound-subcomponent candidates across `EVRA-DOC-207`–`217` plus shared boundary cases (`Option`, `FormLabel`/`HelperText`/`ErrorMessage`, `NavBar`/`NavRail`). |
| **Related Documents** | [02-CANONICAL-COMPONENT-IDENTIFICATION-METHODOLOGY.md](../01-governance/02-CANONICAL-COMPONENT-IDENTIFICATION-METHODOLOGY.md), [05-COMPONENT-ID-ALLOCATION-STANDARD.md](../01-governance/05-COMPONENT-ID-ALLOCATION-STANDARD.md), [03-QUESTION-ADJUDICATION-MATRIX.md](./03-QUESTION-ADJUDICATION-MATRIX.md), [07-M2-2-3-1-COMPOUND-SUBCOMPONENT-REGISTER.md](./reconciliation/07-M2-2-3-1-COMPOUND-SUBCOMPONENT-REGISTER.md) |

---

## 1. Proposed Parent-Owned Subcomponents (`COMPOUND_SUBCOMPONENT` — `9` Records, Zero Standalone IDs)

| Subcomponent Candidate | Single Deterministic Parent Owner (`1:1`) | Primary `CAT-ID` | Question Ref | Rationale for Parent Ownership (`EVRA-DOC-180`) | Decision Status |
|---|---|---|---|---|---|
| `CAND-065` `FileAttachmentItem` | `CAND-062` `FileUpload` | `CAT-013` | `Q-M22-012` | Tightly bound to `FileUpload` upload state, progress bar, & retry/remove callbacks (`EVRA-DOC-260`). | `PENDING_MAINTAINER_DECISION` |
| `CAND-109` `ChartTooltip` | `CAND-103` `ChartContainer` | `CAT-023` | `Q-M22-036` | Zero utility without `ChartContainer` data-series scale/scrub coordinate Context; retains `SRC-003` L109 provenance trace inside parent spec (`M2221-FND-001` & `M2231-FND-004` note). | `PENDING_MAINTAINER_DECISION` |
| `CAND-116` `ToastViewport` | `CAND-115` `ToastProvider` | `CAT-025` | `Q-M22-037` | `ToastProvider` owns queue state & mount region (`M2221-FND-001` & `M2231-FND-002` strict `1:1`); `CAND-113 Toast` is item card inside it. | `PENDING_MAINTAINER_DECISION` |
| `CAND-152` `MonthYearGrid` | `CAND-150` `Calendar` | `CAT-036` | `Q-M22-027` | Pure view panel inside `Calendar` drill-down navigation (`date` / `month` / `year`). | `PENDING_MAINTAINER_DECISION` |
| `CAND-154` `CalendarHeaderControls` | `CAND-150` `Calendar` | `CAT-036` | `Q-M22-027` | Disambiguates `SRC-003` L571 `"Navigation"` as prev/next header buttons inside `Calendar`. | `PENDING_MAINTAINER_DECISION` |
| `CAND-156` `WeekScheduleGrid` | `CAND-155` `EventCalendar` | `CAT-037` | `Q-M22-028` | Consumes `EventCalendar` time-slot grid store (`Q-021` Wave 3). | `PENDING_MAINTAINER_DECISION` |
| `CAND-158` `AgendaView` | `CAND-155` `EventCalendar` | `CAT-037` | `Q-M22-028` | Chronological event-list subview controlled by `EventCalendar` store (`Q-021` Wave 3). | `PENDING_MAINTAINER_DECISION` |
| `CAND-187` `OverlayLayer` | `CAND-190` `DismissableLayer` | `CAT-045` / `CAT-046` | `Q-M22-030` | Overlay z-stack order & active-layer coordination belong strictly inside `DismissableLayer` / `@evra-ui/core` stack; `PortalHost` owns mount target only (`M2231-FND-001` & `002`). | `PENDING_MAINTAINER_DECISION` |
| `CAND-198` `FloatingArrow` | `CAND-197` `Positioner` | `CAT-048` | `Q-M22-032` | Reads middleware arrow coordinates directly from `Positioner` Context; `aria-hidden` pointer only. | `PENDING_MAINTAINER_DECISION` |

---

## 2. Shared Cross-Parent Primitives Retaining Standalone Eligibility (`KEEP_SEPARATE`)

| Candidate(s) | Consuming Parents | Primary Owner | Question Ref | Rationale for Standalone ID (`M2.2.4` Eligible Pending Approval) |
|---|---|---|---|---|
| `CAND-053` `Option` | `Select`, `Autocomplete`, `Combobox` (`CAT-011`) | `CAT-011` | `Q-M22-009` | Named explicitly in `SRC-003` L569; shared across 3 distinct root components rather than owned by one. |
| `CAND-033` `FormLabel`, `CAND-034` `FormHelperText`, `CAND-035` `FormErrorMessage` | All Form controls (`CAT-008`–`014`) + `FormField` (`CAT-007`) | `CAT-007` | `Q-M22-038` | `SRC-003` L568 explicitly names `FormLabel`/`FormHelperText`; directly usable standalone or auto-wired inside `FormField`. |
| `CAND-071` `NavBar`, `CAND-072` `NavRail` | Optional slot mounts inside `CAND-131` `AppShell` (`CAT-030`) | `CAT-015` | `Q-M22-040` | Owns navigation destinations/items cleanly outside layout grids; mounts inside `AppShell` slots cleanly. |
