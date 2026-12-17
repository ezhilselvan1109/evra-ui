# Phase 03 M2.2.3 — Architecture Classification Reconciliation (`EVRA-ADR-003`)

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-265` |
| **Title** | Phase 03 M2.2.3 — Architecture Classification Reconciliation (`EVRA-ADR-003`) |
| **Version** | `1.1.0` |
| **Status** | `IN_REVIEW` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Software Architect & Component Tier Lead |
| **Reviewer** | Maintainer (`Ezhil` — Pending M2.2.3.2 Verification & Formal M2.2.3 Rulings) |
| **Purpose** | Audit every candidate's per-component `EVRA-ADR-003` architecture tier (`STYLED_ONLY`, `STYLED_WITH_BASIC_BEHAVIOR`, `HEADLESS_AND_STYLED`), document tier adjudications (`Q-M22-043`, `Q-M22-044`, and `OutsidePressDetector` `M2231-FND-001`), and confirm zero fourth-tier invention or category-wide tier cloning. |
| **Scope** | Covers all `207` candidates (`M2.2.2` verified counts + reconciled projected post-adjudication effect = `161` active + `1` `ProductCard` = `162` retained); leaves approved `M2.2.2` records untouched until Maintainer rulings. |
| **Related Documents** | [03-ARCHITECTURE-CLASSIFICATION-STANDARD.md](../../01-governance/04-ARCHITECTURE-CLASSIFICATION-STANDARD.md), [03-QUESTION-ADJUDICATION-MATRIX.md](./03-QUESTION-ADJUDICATION-MATRIX.md), [09-PLATFORM-COVERAGE-RECONCILIATION.md](./09-PLATFORM-COVERAGE-RECONCILIATION.md), [08-M2-2-3-1-ARCHITECTURE-CLASSIFICATION-RECONCILIATION.md](./reconciliation/08-M2-2-3-1-ARCHITECTURE-CLASSIFICATION-RECONCILIATION.md) |

---

## 1. Strict `EVRA-ADR-003` Governance Invariants

1. **Three Tiers Only (`DEC-P3-M1-002`):** `STYLED_ONLY` \| `STYLED_WITH_BASIC_BEHAVIOR` \| `HEADLESS_AND_STYLED` (+ `N/A` strictly for permanently `OUT_OF_SCOPE` `CAND-092 ProductCard`). Zero 4th `HEADLESS_ONLY` tier exists.
2. **Strict Separation from Platform Coverage:** Architecture tier reflects state/ARIA/keyboard behavioral complexity vs. pure presentation, completely independent of `EVRA-DOC-151` platform support.
3. **Per-Component Assessment:** No `CAT-001`–`050` category enforces a single homogeneous tier across its children.

---

## 2. Specific M2.2.3 / M2.2.3.1 Tier Adjudications (`Q-M22-035`, `043`, `044`)

| Question ID | Affected Candidate(s) | Current Tier (`M2.2.2`) | Recommended Tier (`PENDING_MAINTAINER_DECISION`) | Architectural Rationale |
|---|---|---|---|---|
| **`Q-M22-035`** | `CAND-207` `OutsidePressDetector` (`CAT-050`) | `HEADLESS_AND_STYLED` (`NEEDS_DECISION`) | **`STYLED_WITH_BASIC_BEHAVIOR` (`IN_SCOPE`)** | Reconciles `M2231-FND-001`: lightweight non-modal pointer-outside wrapper consuming shared `@evra-ui/core` listener stack cleanly without owning modal Escape/focus restoration (`DismissableLayer`). |
| **`Q-M22-043`** | `CAND-021` `SplitButton` (`CAT-003`) | `HEADLESS_AND_STYLED` (`PROPOSED`) | **`STYLED_WITH_BASIC_BEHAVIOR` (`IN_SCOPE`)** | Re-using `CAND-017` `Button` + `CAND-078` `Menu` (which already owns headless popup/roving behavior) keeps `SplitButton` a focused composite wrapper rather than duplicating a menu state machine in `CAT-003`. |
| **`Q-M22-044`** | `CAND-201` `ErrorBoundary` + headless infra primitives (`CAND-183` `Portal`, `CAND-188` `FocusScope`, `CAND-193` `LiveRegion`, `CAND-196` `FloatingAnchor`) | `HEADLESS_AND_STYLED` | **`HEADLESS_AND_STYLED` (`KEEP_TIER`)** | `EVRA-ADR-003` bans adding a 4th `HEADLESS_ONLY` tier; infrastructure guards carrying non-trivial React/DOM/RN lifecycle & focus behavior belong in `HEADLESS_AND_STYLED` with `0` required visual CSS (optional `ErrorFallback` / UI slot). |

---

## 3. Baseline vs. Projected Tier Counts *(Post-Adjudication Simulation — Pending Maintainer)*

| Architecture Tier | Approved M2.2.2 Count (`207`) | Projected Retained Records (`162` = `161` Active + `1` `ProductCard`)* | Change Driver |
|---|---:|---:|---|
| `STYLED_ONLY` | `54` | `35` | `19` folded/retired (`HStack`/`VStack`, `Center`, `Text`/`Paragraph`/`Caption`, `SvgIcon`, `Separator`/`LabeledDivider`, `Paper`/`ElevationFrame`, `StatusDot`, `MediaFrame`, `Callout`, `StatusResult`, `SimpleGrid`/`BentoGrid`, `ResponsiveStack`, `FloatingArrow`) |
| `STYLED_WITH_BASIC_BEHAVIOR` | `39` | `33` | `8` folded/retired/subcomponent (`FileInput`, `FileAttachmentItem`, `ProgressBar`/`CircularProgress`, `CalendarHeaderControls`, `Backdrop`, `NoSsr`, `BreakpointHide`); **`+2`** (`CAND-021` `SplitButton` `Q-M22-043` + `CAND-207` `OutsidePressDetector` `Q-M22-035` / `M2231-FND-001`) |
| `HEADLESS_AND_STYLED` | `113` | `93` | `18` folded/retired/subcomponent (`FormControl`, `RangeSlider`, `MultiSelect`, `OtpInput`, `DropdownMenu`, `Snackbar`, `HoverCard`, `ResizablePanelGroup`, `RangeCalendar`, `Coachmark`, `ChartTooltip`, `ToastViewport`, `MonthYearGrid`, `WeekScheduleGrid`, `AgendaView`, `OverlayLayer`, `AccessibilityAnnouncer`, `BreakpointShow` remains); **`-2`** moved to `STYLED_WITH_BASIC_BEHAVIOR` (`CAND-021`, `CAND-207`) |
| `N/A` (`OUT_OF_SCOPE`) | `1` (`ProductCard`) | `1` (`ProductCard`) | Permanent exclusion (`DEC-P3-M1-003`) |

*\*Exact final tier totals remain deterministically derived during `M2.2.4` strictly from Maintainer-ratified rulings (`Q-M22-001`–`044` and all `71` active `PROPOSED` candidates).*
