# Phase 03 M2.2.3.1 — Architecture Classification Reconciliation (`EVRA-ADR-003`)

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-280` |
| **Title** | Phase 03 M2.2.3.1 — Architecture Classification Reconciliation (`EVRA-ADR-003`) |
| **Version** | `1.0.0` |
| **Status** | `IN_REVIEW` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Software Architect & Component Tier Lead |
| **Reviewer** | Maintainer (`Ezhil` — Pending Independent Verification & Final Rulings) |
| **Purpose** | Reconcile projected `EVRA-ADR-003` architecture tier counts (`35` `STYLED_ONLY`, `33` `STYLED_WITH_BASIC_BEHAVIOR`, `93` `HEADLESS_AND_STYLED`, `1` `N/A` = `162` retained records) incorporating `CAND-207` `OutsidePressDetector` (`STYLED_WITH_BASIC_BEHAVIOR`), `CAND-021` `SplitButton` (`STYLED_WITH_BASIC_BEHAVIOR`), and `CAND-201` `ErrorBoundary` (`HEADLESS_AND_STYLED`). |
| **Scope** | Strictly preserves `EVRA-ADR-003` 3-tier per-component rule (`0` 4th-tier invention; `0` category-wide cloning). |
| **Related Documents** | [08-ARCHITECTURE-CLASSIFICATION-RECONCILIATION.md](../08-ARCHITECTURE-CLASSIFICATION-RECONCILIATION.md), [02-M2-2-3-1-SEVEN-FINDING-CLOSURE-MATRIX.md](./02-M2-2-3-1-SEVEN-FINDING-CLOSURE-MATRIX.md), [09-M2-2-3-1-PLATFORM-COVERAGE-RECONCILIATION.md](./09-M2-2-3-1-PLATFORM-COVERAGE-RECONCILIATION.md) |

---

## 1. Specific Tier Changes Documented (`PENDING_MAINTAINER_DECISION`)

| Candidate | Baseline Tier (`M2.2.2`) | Reconciled Tier Proposal (`M2.2.3.1`) | Per-Component Justification (`EVRA-ADR-003`) |
|---|---|---|---|
| `CAND-021` `SplitButton` (`CAT-003`) | `HEADLESS_AND_STYLED` | **`STYLED_WITH_BASIC_BEHAVIOR`** | Composes `Button` + `Menu` without duplicating `Menu`'s headless popup/roving state hook (`Q-M22-043`). |
| `CAND-207` `OutsidePressDetector` (`CAT-050`) | `HEADLESS_AND_STYLED` | **`STYLED_WITH_BASIC_BEHAVIOR`** | Reconciled (`M2231-FND-001`): declarative non-modal wrapper (`<OutsidePressDetector>`) consuming `@evra-ui/core`'s shared outside-pointer listener without modal Escape/focus stack ownership (`DismissableLayer` retains `HEADLESS_AND_STYLED`). |
| `CAND-201` `ErrorBoundary` (`CAT-049`) | `HEADLESS_AND_STYLED` | **`HEADLESS_AND_STYLED`** *(Unchanged)* | Strict 3-tier compliance with optional fallback slot (`Q-M22-044`). |

---

## 2. Exact Baseline vs. Reconciled Tier Counts (`compute_m2231_metrics.py`)

| Architecture Tier | `M2.2.2` Baseline (`207`) | Reconciled Retained Cohort (`162` = `90` `IN_SCOPE` + `71` `PROPOSED` + `1` `ProductCard`)* |
|---|---:|---:|
| `STYLED_ONLY` | `54` | `35` |
| `STYLED_WITH_BASIC_BEHAVIOR` | `39` | `33` *(Includes `+1` `SplitButton`, `+1` `OutsidePressDetector`)* |
| `HEADLESS_AND_STYLED` | `113` | `93` |
| `N/A` (`OUT_OF_SCOPE`) | `1` | `1` (`CAND-092` `ProductCard`) |

*\*Final M2.2.4 tier counts depend strictly on Maintainer scope rulings across `DEC-M223-Q01`–`Q44` & `71` `PROPOSED` candidates.*
