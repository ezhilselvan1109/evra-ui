# Phase 03 M2.2.3.3 — Final Compound Subcomponent Register

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-322` |
| **Title** | Phase 03 M2.2.3.3 — Final Compound Subcomponent Register |
| **Version** | `1.0.0` |
| **Status** | `IN_REVIEW` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | React & React Native Component Architect |
| **Reviewer** | `Ezhil` *(Maintainer — `APPROVED — ALL REMAINING PHASE 03 MILESTONES`, `2026-12-17`)* |
| **Approval Status** | `DECISIONS_CAPTURED_AWAITING_M2234_VERIFICATION` |
| **Source References** | `EVRA-DOC-264` (`v1.2.0`), `EVRA-DOC-279`, `EVRA-DOC-183` Sec. 3 |
| **Related Documents** | [13-M2-2-3-3-FINAL-OWNERSHIP-MATRIX.md](./13-M2-2-3-3-FINAL-OWNERSHIP-MATRIX.md) |
| **Scope** | All `9` parent-owned subcomponents (`CAND-187 -> CAND-190 DismissableLayer` `CAT-046` aligned); zero standalone canonical IDs eligible. |
| **Purpose** | Enforce strict compound subpart boundaries prior to M2.2.4 allocation. |

## Change History

| Version | Date | Author | Summary of Change | Approval Status |
|---|---|---|---|---|
| `1.0.0` | `2026-12-17` | React & React Native Component Architect | Captured Maintainer-authorized M2.2.3.3 decisions & reconciled `207` candidates atop `eb0f3a9` (`0` canonical IDs allocated). | `IN_REVIEW` |

---

## 1. Approved Parent-Owned Subcomponents (`9` Records)

| Cand ID | Subcomponent Name | Canonical Parent (`1:1`) | Owner `CAT-ID` | Public Compound Export / Internal Role | Decision Ref | Status |
|---|---|---|---|---|---|---|
| `CAND-065` | `FileAttachmentItem` | `CAND-062` `FileUpload` | `CAT-013` | <FileUpload.Item> | `DEC-M223-Q12` | `DECIDED (No standalone ID)` |
| `CAND-109` | `ChartTooltip` | `CAND-103` `ChartContainer` | `CAT-023` | <ChartContainer.Tooltip> | `DEC-M223-Q36` | `DECIDED (No standalone ID)` |
| `CAND-116` | `ToastViewport` | `CAND-115` `ToastProvider` | `CAT-025` | <ToastProvider.Viewport> | `DEC-M223-Q37` | `DECIDED (No standalone ID)` |
| `CAND-152` | `MonthYearGrid` | `CAND-150` `Calendar` | `CAT-036` | <Calendar.MonthYearGrid> | `DEC-M223-Q27` | `DECIDED (No standalone ID)` |
| `CAND-154` | `CalendarHeaderControls` | `CAND-150` `Calendar` | `CAT-036` | <Calendar.HeaderControls> | `DEC-M223-Q27` | `DECIDED (No standalone ID)` |
| `CAND-156` | `WeekScheduleGrid` | `CAND-155` `EventCalendar` | `CAT-037` | <EventCalendar.WeekGrid> | `DEC-M223-Q28` | `DECIDED (No standalone ID)` |
| `CAND-158` | `AgendaView` | `CAND-155` `EventCalendar` | `CAT-037` | <EventCalendar.AgendaView> | `DEC-M223-Q28` | `DECIDED (No standalone ID)` |
| `CAND-187` | `OverlayLayer` | `CAND-190` `DismissableLayer` | `CAT-046` | <DismissableLayer> internal stack (`OverlayLayer`, M2232-FND-001 fixed) | `DEC-M223-Q30` | `DECIDED (No standalone ID)` |
| `CAND-198` | `FloatingArrow` | `CAND-197` `Positioner` | `CAT-048` | <Positioner.Arrow> | `DEC-M223-Q32` | `DECIDED (No standalone ID)` |
