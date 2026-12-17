# Phase 03 M2.2.3 — Candidate Scope & Provenance Reconciliation

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-268` |
| **Title** | Phase 03 M2.2.3 — Candidate Scope & Provenance Reconciliation |
| **Version** | `1.0.0` |
| **Status** | `IN_REVIEW` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Software Architect & Provenance Auditor |
| **Reviewer** | Maintainer (`Ezhil` — Pending Independent Review & M2.2.3 Rulings) |
| **Purpose** | Contrast the verified M2.2.2 scope & provenance baseline (`207` candidates) against the exact computed post-adjudication projection (`PROJECTED_PENDING_MAINTAINER_RULING`), proving zero source-provenance loss (`ChartTooltip` / `CalendarHeaderControls`) and zero premature canonical IDs. |
| **Scope** | Covers all `207` records (`CAND-001`–`207`); approved M2.2.2 inventory remains untouched until Maintainer rulings confirm final outcomes. |
| **Related Documents** | [12-CANDIDATE-SCOPE-AND-PROVENANCE-ASSESSMENT.md](../02-candidate-identification/12-CANDIDATE-SCOPE-AND-PROVENANCE-ASSESSMENT.md), [05-COMPONENT-BOUNDARY-AND-OWNERSHIP-MATRIX.md](./05-COMPONENT-BOUNDARY-AND-OWNERSHIP-MATRIX.md), [13-UNRESOLVED-DECISIONS-AND-MAINTAINER-RULING-REGISTER.md](./13-UNRESOLVED-DECISIONS-AND-MAINTAINER-RULING-REGISTER.md) |

---

## 1. Baseline vs. Projected Scope Reconciliation (`207` Total Records)

| Scope Bucket | Ratified `M2.2.2` Baseline | Projected Post-Ruling (`PENDING_MAINTAINER_DECISION`) | Net Variance Explanation |
|---|---:|---:|---|
| **`IN_SCOPE`** | `85` | `89` | `+4` promoted (`CAND-021` `SplitButton`, `CAND-053` `Option`, `CAND-086` `Tag`, `CAND-087` `Chip`) |
| **`PROPOSED`** | `72` | `71` | `-1` (`CAND-021` `SplitButton` promoted to `IN_SCOPE`; `SplitPane`, `Tour`, `BreakpointShow`, `PinInput` stay `PROPOSED` for Maintainer release scoping) |
| **`NEEDS_DECISION`** | `49` | `0` | All `49` `NEEDS_DECISION` items resolve cleanly across `Q-M22-001`–`044` |
| **`DEFERRED`** | `0` | `0` | `0` deferred (note: `CAND-025`/`028`/`032` etc. move to retired alias bucket) |
| **`OUT_OF_SCOPE` (`ProductCard`)** | `1` | `1` | `CAND-092` `ProductCard` permanently excluded (`Component ID: NONE`) |
| **`MERGED_INTO_CANONICAL`** *(Projected `M2.2.3`)* | `0` | `26` | Variants/convenience wrappers merged (`EVRA-DOC-263` Sec. `2`) |
| **`OUT_OF_SCOPE_RETIRED_ALIAS`** *(Projected `M2.2.3`)* | `0` | `11` | Deprecated 1:1 synonym aliases (`EVRA-DOC-263` Sec. `1`) |
| **`COMPOUND_SUBCOMPONENT`** *(Parent-Owned)* | `0` | `9` | Parent-owned children ineligible for standalone `EVRA-COMP-NNN` IDs (`EVRA-DOC-264`) |
| **Total Accounted** | **`207`** | **`207`** | **`100%` conservation (`0` dropped records; `0` `EVRA-COMP-NNN` IDs allocated)** |

---

## 2. Provenance Preservation Audit (`41` / `41` `SRC-003` Tracked Entries)

* **`SOURCE_DERIVED` (`39` Baseline -> `38` Standalone/Excluded + `1` Parent-Owned Subcomponent):** `CAND-109` `ChartTooltip` (`SRC-003` L109) moves into `CAND-103` `ChartContainer` as a documented parent-owned `COMPOUND_SUBCOMPONENT` while preserving its `SRC-003` L109 source-line citation inside `ChartContainer`'s parent specification (`0` provenance erasure). All other `38` `SOURCE_DERIVED` symbols (`37` active/pending + `CAND-092` `ProductCard` `L576`) retain direct lineage.
* **`SOURCE_ADAPTED` (`2` Baseline -> `1` Standalone + `1` Parent-Owned Subcomponent):** `CAND-183` `Portal` (`SRC-003` L110/L572) stays `IN_SCOPE` standalone; `CAND-154` `CalendarHeaderControls` (`SRC-003` L571) moves inside `CAND-150` `Calendar` preserving exact `SRC-003` L571 provenance audit.
* **`PROPOSED` (`166` Baseline -> `122` Retained + `44` Folded/Retired/Subcomponents):** Only provenance-backed records remain; **`UNRESOLVED` = `0`**.
