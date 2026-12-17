# Phase 03 M2.2.3.1 — Reconciled Compound Subcomponent Register

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-279` |
| **Title** | Phase 03 M2.2.3.1 — Reconciled Compound Subcomponent Register |
| **Version** | `1.0.0` |
| **Status** | `IN_REVIEW` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Software Architect & Boundary Auditor |
| **Reviewer** | Maintainer (`Ezhil` — Pending Independent Verification & Final Rulings) |
| **Purpose** | Enforce strictly deterministic `1:1` parent ownership across all `9` parent-owned `COMPOUND_SUBCOMPONENT` parts (`M2231-FND-001`, `M2231-FND-002` — resolving `CAND-116` -> `CAND-115 ToastProvider` & `CAND-187` -> `CAND-190 DismissableLayer`), zero standalone `EVRA-COMP-NNN` IDs. |
| **Scope** | Covers all `9` compound subcomponents plus `Option` (`Q-M22-009`) clarification note; leaves all decisions `PENDING_MAINTAINER_DECISION`. |
| **Related Documents** | [02-M2-2-3-1-SEVEN-FINDING-CLOSURE-MATRIX.md](./02-M2-2-3-1-SEVEN-FINDING-CLOSURE-MATRIX.md), [05-M2-2-3-1-RECONCILED-207-CANDIDATE-OWNERSHIP-MATRIX.md](./05-M2-2-3-1-RECONCILED-207-CANDIDATE-OWNERSHIP-MATRIX.md) |

---

## 1. Deterministic `1:1` Parent-Owned Subcomponents (`9` Records)

| Subcomponent Candidate | Single Deterministic Parent (`1:1`) | Primary `CAT-ID` | Question Ref | Reconciliation Rationale (`M2231-FND-001`, `002`) |
|---|---|---|---|---|
| `CAND-065` `FileAttachmentItem` | `CAND-062` `FileUpload` | `CAT-013` | `Q-M22-012` | Tightly bound to `FileUpload` queue & upload retry actions. |
| `CAND-109` `ChartTooltip` | `CAND-103` `ChartContainer` | `CAT-023` | `Q-M22-036` | Reads `ChartContainer` series coordinate Context; retains `SRC-003` L109 provenance trace *(note `CAND-103` `PROPOSED` scope gate)*. |
| `CAND-116` `ToastViewport` | `CAND-115` `ToastProvider` | `CAT-025` | `Q-M22-037` | **Fixed (`M2231-FND-002`):** Owned solely by `CAND-115` `ToastProvider` (NOT `Toast` item card). |
| `CAND-152` `MonthYearGrid` | `CAND-150` `Calendar` | `CAT-036` | `Q-M22-027` | Drill-down calendar panel bound to `Calendar` view state. |
| `CAND-154` `CalendarHeaderControls` | `CAND-150` `Calendar` | `CAT-036` | `Q-M22-027` | Preserves `SRC-003` L571 adapted provenance cleanly inside `Calendar`. |
| `CAND-156` `WeekScheduleGrid` | `CAND-155` `EventCalendar` | `CAT-037` | `Q-M22-028` | Consumes `EventCalendar` slot store (`Q-021` Wave 3). |
| `CAND-158` `AgendaView` | `CAND-155` `EventCalendar` | `CAT-037` | `Q-M22-028` | Consumes `EventCalendar` chronologically sorted store (`Q-021` Wave 3). |
| `CAND-187` `OverlayLayer` | `CAND-190` `DismissableLayer` | `CAT-046` | `Q-M22-030` | **Fixed (`M2231-FND-001`, `002`):** Owned by `DismissableLayer` / core stack manager, decoupled from `PortalHost` mount location (`CAT-045`). |
| `CAND-198` `FloatingArrow` | `CAND-197` `Positioner` | `CAT-048` | `Q-M22-032` | Reads middleware arrow coordinates solely from `Positioner`. |
