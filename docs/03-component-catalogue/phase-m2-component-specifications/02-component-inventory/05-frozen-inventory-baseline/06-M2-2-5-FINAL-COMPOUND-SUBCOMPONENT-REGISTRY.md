# Phase 03 M2.2.5 — Final Compound Subcomponent Registry

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-370` |
| **Title** | Phase 03 M2.2.5 — Final Compound Subcomponent Registry |
| **Version** | `1.0.0` |
| **Status** | `APPROVED` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Approved Date** | `2026-12-17` |
| **Approved By** | `Ezhil` *(Maintainer — `APPROVE_M2_2_5` / `APPROVED — ALL REMAINING PHASE 03 MILESTONES`)* |
| **Owner** | React & RN Component Architect |
| **Reviewer** | `Ezhil` *(Maintainer)* |
| **Approval Status** | `APPROVED` |
| **Baseline State** | `FROZEN` *(v1.0.0 Canonical Inventory Baseline)* |
| **Source References** | `EVRA-DOC-358` |
| **Related Documents** | [04-M2-2-5-FINAL-CANONICAL-COMPONENT-REGISTRY.md](./04-M2-2-5-FINAL-CANONICAL-COMPONENT-REGISTRY.md) |
| **Scope** | Frozen register of all `9` parent-owned subcomponents (`0` standalone canonical IDs). |
| **Purpose** | Lock compound parent-child boundaries. |

## Change History

| Version | Date | Author | Summary of Change | Approval Status |
|---|---|---|---|---|
| `1.0.0` | `2026-12-17` | React & RN Component Architect | Established frozen v1.0.0 canonical component inventory baseline atop M2.2.4 SHA `3c1a7673fc0c2f6b4e92733adf2f178d52f9601e`. | `APPROVED` |

---

## 1. Frozen Parent-Owned Subcomponents (`9`)

| Source `CAND-ID` | Subcomponent | `CAT-ID` | Canonical Parent (`EVRA-COMP-NNN`) | Decision Ref |
|---|---|---|---|---|
| `CAND-065` | `FileAttachmentItem` | `CAT-013` | **`EVRA-COMP-048`** (`FileUpload`) | `DEC-M223-Q12` |
| `CAND-109` | `ChartTooltip` | `CAT-023` | **`EVRA-COMP-082`** (`ChartContainer`) | `DEC-M223-Q36` |
| `CAND-116` | `ToastViewport` | `CAT-025` | **`EVRA-COMP-091`** (`ToastProvider`) | `DEC-M223-Q37` |
| `CAND-152` | `MonthYearGrid` | `CAT-036` | **`EVRA-COMP-115`** (`Calendar`) | `DEC-M223-Q27` |
| `CAND-154` | `CalendarHeaderControls` | `CAT-036` | **`EVRA-COMP-115`** (`Calendar`) | `DEC-M223-Q27` |
| `CAND-156` | `WeekScheduleGrid` | `CAT-037` | **`EVRA-COMP-117`** (`EventCalendar`) | `DEC-M223-Q28` |
| `CAND-158` | `AgendaView` | `CAT-037` | **`EVRA-COMP-117`** (`EventCalendar`) | `DEC-M223-Q28` |
| `CAND-187` | `OverlayLayer` | `CAT-046` | **`EVRA-COMP-142`** (`DismissableLayer`) | `DEC-M223-Q30` |
| `CAND-198` | `FloatingArrow` | `CAT-048` | **`EVRA-COMP-148`** (`Positioner`) | `DEC-M223-Q32` |
