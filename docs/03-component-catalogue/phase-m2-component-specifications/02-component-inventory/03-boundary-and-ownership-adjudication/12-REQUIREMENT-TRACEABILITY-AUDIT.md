# Phase 03 M2.2.3 — Requirement Traceability Audit (`EVRA-DOC-027`)

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-269` |
| **Title** | Phase 03 M2.2.3 — Requirement Traceability Audit (`EVRA-DOC-027`) |
| **Version** | `1.1.0` |
| **Status** | `IN_REVIEW` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Software Architect & Requirements Traceability Auditor |
| **Reviewer** | Maintainer (`Ezhil` — Pending M2.2.3.2 Verification & Formal M2.2.3 Rulings) |
| **Purpose** | Verify that all proposed `M2.2.3` / `M2.2.3.1` consolidations, pre-v1 retirements, subcomponent assignments, and tier/platform checks preserve `100%` traceability to `EVRA-DOC-027` (`186` requirement IDs) with zero silent status promotion (`M2231-FND-006`: `CBR-011 (PROPOSED)` and `A11Y-019 (PROPOSED)` preserved verbatim). |
| **Scope** | Audits Phase 01 baseline immutability (`EVRA-DOC-014`–`036`) and requirement inheritance across all `10` pre-v1 retirements, `26` merges, `9` compound subcomponents, and `161` active records. |
| **Related Documents** | [14-REQUIREMENTS-TRACEABILITY-MATRIX.md](../../../../01-requirements/14-REQUIREMENTS-TRACEABILITY-MATRIX.md), [04-REQUIREMENT-TRACEABILITY-AND-PROVENANCE-AUDIT.md](../02-candidate-identification/final-review/04-REQUIREMENT-TRACEABILITY-AND-PROVENANCE-AUDIT.md), [03-QUESTION-ADJUDICATION-MATRIX.md](./03-QUESTION-ADJUDICATION-MATRIX.md), [12-M2-2-3-1-REQUIREMENT-TRACEABILITY-AUDIT.md](./reconciliation/12-M2-2-3-1-REQUIREMENT-TRACEABILITY-AUDIT.md) |

---

## 1. Phase 01 Requirement Baseline Immutability Check

* `EVRA-DOC-027` retains exact approved counts (`186` total = `165` `APPROVED`, `20` `PROPOSED`, `1` `DEFERRED` [`FR-021` (`DEFERRED`)]) with `0` edits during `M2.2.3` or `M2.2.3.1`.
* **Zero Unmarked `PROPOSED`/`DEFERRED` Citations (`M2231-FND-006` Closed):** Every citation across `EVRA-DOC-258`–`287`—including `CBR-011` (`PROPOSED`) on `Q-M22-012`/`Q-M22-039`, `A11Y-019` (`PROPOSED`) on `Q-M22-020`/`Progress`/`Switch`/`Spinner`/`Skeleton`, `CBR-008` (`PROPOSED`), `TSR-016` (`PROPOSED`), and `FR-041` (`PROPOSED`)—carries its explicit `(PROPOSED)` marker.

---

## 2. Zero Orphaned Requirements Across Consolidated Candidates

| Candidate Action | Requirement Inheritance Guarantee | Critical Examples Audited |
|---|---|---|
| **`DEPRECATE_ALIAS` -> `RETIRED_PRE_V1_ALIAS` (`10` Pre-v1 Retired)** | Canonical survivor owns every `EVRA-DOC-027` req previously mapped to the synonym (`0` v1 runtime shims). | `FormControl` (`FR-009`, `PLR-006`, `A11Y-002`) -> `FormField`; `Snackbar` (`FR-008`, `A11Y-012`, `A11Y-020`) -> `Toast`; `NoSsr` (`FR-038`, `PLR-002`, `PLR-005`) -> `ClientOnly`. |
| **`MERGE_AS_ALIAS` (`26` Merged)** | Canonical parent absorbs every variant/behavioral req directly into its `1:1` spec section (`M2231-FND-002`). | `CircularProgress`/`ProgressBar` -> `Progress` (`A11Y-019 (PROPOSED)`); `AccessibilityAnnouncer` (`FR-024`, `A11Y-020`) -> `LiveRegion` + `useAnnounce()`; `RangeCalendar` -> `Calendar`; `RangeSlider` -> `Slider` (strict TS overloads, `NFR-025`). |
| **`COMPOUND_SUBCOMPONENT` (`9` Child-Owned)** | Deterministic single parent carries subcomponent traceability (`0` extra `EVRA-COMP-NNN` IDs). | `ChartTooltip` -> `ChartContainer`; `ToastViewport` -> `ToastProvider`; `OverlayLayer` -> `DismissableLayer`; `FloatingArrow` -> `Positioner`; `FileAttachmentItem` -> `FileUpload` (`CBR-011` (`PROPOSED`)). |
| **`KEEP_SEPARATE` (`OutsidePressDetector` `M2231-FND-001`)** | `CAND-207 OutsidePressDetector` retains direct ownership of `FR-008`, `PLR-001`, `A11Y-004` in `CAT-050`. | Shares `@evra-ui/core` listener stack cleanly without losing standalone wrapper semantics. |
