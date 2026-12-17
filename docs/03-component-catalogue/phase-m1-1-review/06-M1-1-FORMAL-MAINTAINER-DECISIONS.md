# Phase 03 M1.1 — Maintainer Decision Record (Recommendations & Pending Rulings)

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-138` |
| **Title** | Phase 03 M1.1 — Maintainer Decision Record (Recommendations & Pending Rulings) |
| **Version** | `1.0.0` |
| **Status** | `APPROVED` |
| **Approved Date** | `2026-12-17` |
| **Approved By** | `Ezhil` *(Maintainer — Formal M1.2 Ratification: `DEC-P3-M1-001`, `002`, `003`)* |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Software Architect & Governance Reviewer |
| **Reviewer** | Maintainer (`Ezhil` — Approved `2026-12-17`) |
| **Purpose** | Present decision-ready structured Maintainer decision records (`DEC-P3-M1-001` through `DEC-P3-M1-003`) for M1 Taxonomy (`CAT-001`–`050`), `Q-020`, and `Q-021` without fabricating Maintainer approval. |
| **Scope** | Covers M1 ratification, `Q-020`, `Q-021`, and conditional `Q-005` / `EVRA-DOC-013` promotion rules once explicit Maintainer rulings are issued. |
| **Related Documents** | [01-M1-1-REVIEW-OVERVIEW.md](./01-M1-1-REVIEW-OVERVIEW.md), [02-M1-1-INDEPENDENT-TAXONOMY-REVIEW.md](./02-M1-1-INDEPENDENT-TAXONOMY-REVIEW.md), [03-M1-1-Q020-THREE-TIER-CLASSIFICATION-REVIEW.md](./03-M1-1-Q020-THREE-TIER-CLASSIFICATION-REVIEW.md), [04-M1-1-Q021-HEAVY-WIDGET-SCOPE-REVIEW.md](./04-M1-1-Q021-HEAVY-WIDGET-SCOPE-REVIEW.md), [05-ASSUMPTIONS-AND-CONSTRAINTS.md](../../00-overview/05-ASSUMPTIONS-AND-CONSTRAINTS.md), [50-CATEGORY-TAXONOMY-VALIDATION.md](../../00-overview/50-CATEGORY-TAXONOMY-VALIDATION.md) |

---

## Governance Notice

At M1.1 submission (`2026-12-17`, commit `9ec86f2`), every decision below preserved `PENDING_MAINTAINER_DECISION` recommendation-only state. Subsequently in Phase 03 M1.2 (`2026-12-17`), Maintainer (`Ezhil`) explicitly ruled **`ACCEPT`** across `DEC-P3-M1-001`, `DEC-P3-M1-002`, and `DEC-P3-M1-003`. Both the historical M1.1 recommendation state and the current **`APPROVED`** decisions are recorded below (`M11-FND-001` & `M11-FND-002` resolved; `ADR-003` unmodified).

---

## 1. Decision `DEC-P3-M1-001` — 50-Category Taxonomy Ratification (`M1`)

| Field | Record |
|---|---|
| **Decision ID** | `DEC-P3-M1-001` |
| **Question ID** | `M1 Taxonomy` (`Q-005` Deliverable Validation — `CAT-001`–`CAT-050`) |
| **Reviewer Recommendation** | **`ACCEPT`** |
| **Maintainer Decision** | **`ACCEPT`** *(Prior M1.1 status: `PENDING_MAINTAINER_DECISION`)* |
| **Decision Status** | **`APPROVED`** |
| **Rationale** | Independent audit (`EVRA-DOC-134`, `137`) confirms all `50` categories match `SRC-003` eight-domain ranges `(6, 8, 3, 6, 6, 6, 8, 7)`, feature complete `15`-field schemas, `50`/`50` unique names and slugs, `1`-to-`1` Master/Domain parity, accurate `6`/`2`/`42` provenance tagging, unambiguous canonical ownership across all `41` `SRC-003` symbols, and `0` blocking architectural defects. |
| **Evidence** | [EVRA-DOC-120](../01-M1-COMPONENT-TAXONOMY-OVERVIEW.md)–[EVRA-DOC-132](../13-M1-COMPLETION-AND-MAINTAINER-REVIEW.md), [EVRA-DOC-134](./02-M1-1-INDEPENDENT-TAXONOMY-REVIEW.md), [EVRA-DOC-137](./05-M1-1-OWNERSHIP-AND-ARCHITECTURE-CONSISTENCY.md), and `SRC-003`. |
| **Affected Documents** | `EVRA-DOC-120`–`132`, `EVRA-DOC-006` (`05-ASSUMPTIONS-AND-CONSTRAINTS.md`), `EVRA-DOC-013` (`50-CATEGORY-TAXONOMY-VALIDATION.md`). |
| **Consequences** | **If `ACCEPT`ed:** Promotes `EVRA-DOC-120`–`132`, `EVRA-DOC-013` (`v1.3.0`), and M1.1 review deliverables (`EVRA-DOC-133`–`139`) to `APPROVED`, ratifies all `44` `PROPOSED` / source-adapted category names (`CAT-001`–`050` locked), marks `Q-005` `RESOLVED_VALIDATED` (preserving Phase 00 history), and satisfies the M1 prerequisite gate ahead of M2 authorization.<br>**If `REVISE`:** Retains `IN_REVIEW` pending targeted taxonomy adjustments. |
| **Follow-up Requirements** | Explicit Maintainer ruling (`ACCEPT`) recorded `2026-12-17`; use `EVRA-DOC-121` as master catalogue and `EVRA-DOC-122`–`129` as supporting domain records for `M2`; optional `M11-FND-003` cosmetic backtick cleanup deferred cleanly. |
| **Maintainer Authority** | `Ezhil` *(EVRA UI Maintainer — `MANUAL` approval)* |
| **Decision Date** | `2026-12-17` |

---

## 2. Decision `DEC-P3-M1-002` — `Q-020` Three-Tier Per-Component Classification

| Field | Record |
|---|---|
| **Decision ID** | `DEC-P3-M1-002` |
| **Question ID** | `Q-020` (`SRC-003` `ComponentLayer` vs. `EVRA-ADR-003` Three-Tier Architecture) |
| **Reviewer Recommendation** | **`ACCEPT`** *(with binding per-component tier rule — `M11-FND-001`)* |
| **Maintainer Decision** | **`ACCEPT`** *(Prior M1.1 status: `PENDING_MAINTAINER_DECISION`)* |
| **Decision Status** | **`APPROVED`** |
| **Rationale** | M1 uses EVRA UI's accepted `STYLED_ONLY`, `STYLED_WITH_BASIC_BEHAVIOR`, and `HEADLESS_AND_STYLED` tiers across all `50` category specs and `EVRA-DOC-130`, cleanly retiring `SRC-003` L273's legacy `"styled"`/`"headless"`/`"both"` `ComponentLayer` slug without changing `EVRA-ADR-003`. Clarifying per-component assignment (`M11-FND-001`) ensures mixed categories (`CAT-019`, `CAT-020`, `CAT-021`, `CAT-045`) do not force static controls into headless abstractions. |
| **Evidence** | [EVRA-DOC-135](./03-M1-1-Q020-THREE-TIER-CLASSIFICATION-REVIEW.md), [ADR-003](../../02-architecture/adr/ADR-003-selective-hybrid-component-architecture.md), `SRC-003` (`L273` vs `L648`). |
| **Affected Documents** | `EVRA-DOC-006` (`Q-020`), `EVRA-DOC-122`–`130`, future Phase 03 `M2` component specifications & `M3` `@evra-ui` registry schemas. |
| **Consequences** | **If `ACCEPT`ed:** Closes `Q-020`; establishes the binding rule that the three-tier classification is assigned **per individual component specification (`M2`/`Phase 04`)**, never locked per category grouping (`M1`). |
| **Follow-up Requirements** | Enforce individual component classification (`STYLED_ONLY` / `STYLED_WITH_BASIC_BEHAVIOR` / `HEADLESS_AND_STYLED`), classification rationale, shared vs. Web vs. Native behavior, and headless justification in every Phase 03 `M2` component specification (`EVRA-COMP-xxx`). Historical `M11-FND-001` (`LOW`) resolved by binding rule without editing `EVRA-ADR-003`. |
| **Maintainer Authority** | `Ezhil` *(EVRA UI Maintainer — `MANUAL` approval)* |
| **Decision Date** | `2026-12-17` |

---

## 3. Decision `DEC-P3-M1-003` — `Q-021` Specialized & Heavy-Widget Scope Boundary

| Field | Record |
|---|---|
| **Decision ID** | `DEC-P3-M1-003` |
| **Question ID** | `Q-021` (`ProductCard` exclusion & specialized/heavy component scope decoupling) |
| **Reviewer Recommendation** | **`ACCEPT`** *(with explicit taxonomy != implementation priority rule — `M11-FND-002`)* |
| **Maintainer Decision** | **`ACCEPT`** *(Prior M1.1 status: `PENDING_MAINTAINER_DECISION`)* |
| **Decision Status** | **`APPROVED`** |
| **Rationale** | M1 cleanly retains canonical ownership slots for complex components (`DataTable`, `ChartContainer`/`ChartTooltip`, `FileUpload`/`Dropzone`, `Calendar`, `EventCalendar`, `SplitPane`, `RichTextEditor`, `SortableList`, etc.) while keeping e-commerce `ProductCard` permanently `OUT_OF_SCOPE` per `EVRA-DOC-009` Sec. 4. Explicitly separating taxonomy inclusion from delivery wave commitment protects Wave-1 (`M10`) scope without removing valid categories. |
| **Evidence** | [EVRA-DOC-136](./04-M1-1-Q021-HEAVY-WIDGET-SCOPE-REVIEW.md), [08-PROJECT-BOUNDARIES.md](../../00-overview/08-PROJECT-BOUNDARIES.md), [11-COMPONENT-CATEGORY-OWNERSHIP-MATRIX.md](../11-COMPONENT-CATEGORY-OWNERSHIP-MATRIX.md). |
| **Affected Documents** | `EVRA-DOC-006` (`Q-021`), `EVRA-DOC-125`, `EVRA-DOC-128`, `EVRA-DOC-130`, future Phase 03 `M2` & Phase 07 planning documents. |
| **Consequences** | **If `ACCEPT`ed:** Closes `Q-021`; locks `ProductCard` exclusion and binds `M2`/Phase 07 planning to prioritize Wave-1 core primitives (`Button`, `Typography`, `Box`, `Input`, `Checkbox`, etc.) separately from post-initial specialized/heavy widget waves. |
| **Follow-up Requirements** | Document complexity dependencies, accessibility, platform differences, and performance constraints independently in `M2` / Phase 07 wave planning without inventing calendar commitments; preserve permanent `OUT_OF_SCOPE` exclusion for `ProductCard` (`EVRA-DOC-009`). Historical `M11-FND-002` (`LOW`) resolved by binding rule. |
| **Maintainer Authority** | `Ezhil` *(EVRA UI Maintainer — `MANUAL` approval)* |
| **Decision Date** | `2026-12-17` |
