# Phase 03 M2.2.4 — Compound Subcomponent to Canonical Parent Mapping

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-358` |
| **Title** | Phase 03 M2.2.4 — Compound Subcomponent to Canonical Parent Mapping |
| **Version** | `1.0.0` |
| **Status** | `APPROVED` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Approved Date** | `2026-12-17` |
| **Approved By** | `Ezhil` *(Maintainer — `DEC-P3-M2-016` `AUTHORIZE_M2_2_4`)* |
| **Owner** | React & RN Component Architect |
| **Reviewer** | `Ezhil` *(Maintainer)* |
| **Approval Status** | `APPROVED` |
| **Source References** | `EVRA-DOC-322`, `EVRA-DOC-355` |
| **Related Documents** | [04-M2-2-4-CANONICAL-COMPONENT-REGISTRY.md](./04-M2-2-4-CANONICAL-COMPONENT-REGISTRY.md) |
| **Scope** | Maps all `9` `COMPOUND_SUBCOMPONENT` parts deterministically to their parent canonical `EVRA-COMP-NNN` (`0` independent IDs). |
| **Purpose** | Preserve strict parent ownership. |

## Change History

| Version | Date | Author | Summary of Change | Approval Status |
|---|---|---|---|---|
| `1.0.0` | `2026-12-17` | React & RN Component Architect | Executed M2.2.4 canonical component ID allocation (`EVRA-COMP-001`–`EVRA-COMP-155`) atop approved baseline `d0d0914ec7943daf1a26cc1faffd7a33599d4230`. | `APPROVED` |

---

## 1. Subcomponent Parent Ownership Map (`9` / `9`)

| Source `CAND-ID` | Subcomponent Name | Owner Category | Parent Canonical Component (`EVRA-COMP-NNN`) | Decision Ref |
|---|---|---|---|---|
| `CAND-065` | `FileAttachmentItem` | `CAT-013` | **`EVRA-COMP-048`** (`CAND-062` `FileUpload`) | `DEC-M223-Q12` |
| `CAND-109` | `ChartTooltip` | `CAT-023` | **`EVRA-COMP-082`** (`CAND-103` `ChartContainer`) | `DEC-M223-Q36` |
| `CAND-116` | `ToastViewport` | `CAT-025` | **`EVRA-COMP-091`** (`CAND-115` `ToastProvider`) | `DEC-M223-Q37` |
| `CAND-152` | `MonthYearGrid` | `CAT-036` | **`EVRA-COMP-115`** (`CAND-150` `Calendar`) | `DEC-M223-Q27` |
| `CAND-154` | `CalendarHeaderControls` | `CAT-036` | **`EVRA-COMP-115`** (`CAND-150` `Calendar`) | `DEC-M223-Q27` |
| `CAND-156` | `WeekScheduleGrid` | `CAT-037` | **`EVRA-COMP-117`** (`CAND-155` `EventCalendar`) | `DEC-M223-Q28` |
| `CAND-158` | `AgendaView` | `CAT-037` | **`EVRA-COMP-117`** (`CAND-155` `EventCalendar`) | `DEC-M223-Q28` |
| `CAND-187` | `OverlayLayer` | `CAT-046` | **`EVRA-COMP-142`** (`CAND-190` `DismissableLayer`) | `DEC-M223-Q30` |
| `CAND-198` | `FloatingArrow` | `CAT-048` | **`EVRA-COMP-148`** (`CAND-197` `Positioner`) | `DEC-M223-Q32` |
