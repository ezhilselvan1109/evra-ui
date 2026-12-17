# Phase 03 M1.2 — Formal M1 Maintainer Decision Record (`DEC-P3-M1-001` – `DEC-P3-M1-003`)

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-141` |
| **Title** | Phase 03 M1.2 — Formal M1 Maintainer Decision Record (`DEC-P3-M1-001` – `DEC-P3-M1-003`) |
| **Version** | `1.0.0` |
| **Status** | `APPROVED` |
| **Approved Date** | `2026-12-17` |
| **Approved By** | `Ezhil` *(Maintainer — Formal M1.2 Ratification)* |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Software Architect & Governance Lead |
| **Reviewer** | Maintainer (`Ezhil` — Approved `2026-12-17`) |
| **Purpose** | Permanently record all three explicit Maintainer rulings (`ACCEPT` on `DEC-P3-M1-001`, `DEC-P3-M1-002`, and `DEC-P3-M1-003`) with complete rationale, evidence, consequences, follow-up obligations, and preserved historical audit context. |
| **Scope** | Formal decision authority closing Phase 03 Milestone M1 taxonomy ratification (`EVRA-DOC-120`–`146`, `EVRA-DOC-013`, `EVRA-DOC-006`). |
| **Related Documents** | [01-M1-2-RATIFICATION-OVERVIEW.md](./01-M1-2-RATIFICATION-OVERVIEW.md), [03-M1-2-Q020-RESOLUTION.md](./03-M1-2-Q020-RESOLUTION.md), [04-M1-2-Q021-RESOLUTION.md](./04-M1-2-Q021-RESOLUTION.md), [06-M1-1-FORMAL-MAINTAINER-DECISIONS.md](../phase-m1-1-review/06-M1-1-FORMAL-MAINTAINER-DECISIONS.md) |

---

## 1. `DEC-P3-M1-001` — 50-Category Component Taxonomy

| Field | Authoritative Record |
|---|---|
| **Decision ID** | `DEC-P3-M1-001` |
| **Decision Title** | Ratify EVRA UI 50-Category Component Taxonomy (`CAT-001` – `CAT-050`) |
| **Decision** | **`ACCEPT`** |
| **Decision Status** | **`APPROVED`** *(Historical M1.1 review status: `READY_FOR_MAINTAINER_RATIFICATION` / `PENDING_MAINTAINER_DECISION`)* |
| **Decision Date** | `2026-12-17` |
| **Decision Authority** | EVRA UI Maintainer (`Ezhil`) |
| **Affected Questions** | `Q-005` (`RESOLVED — M1 APPROVED`) |
| **Rationale** | 1. All `50` categories (`CAT-001`–`CAT-050`, `01`–`50`) are authored across the `8` verified domain ranges `(6, 8, 3, 6, 6, 6, 8, 7)`.<br>2. Every category includes all `15` required specification fields with clear scope, boundaries, exclusions, and platform notes.<br>3. All `50` stripped names and `50` kebab-case slugs are unique.<br>4. Master catalogue (`EVRA-DOC-121`) matches domain catalogues (`EVRA-DOC-122`–`129`) 1-to-1.<br>5. Provenance is strictly distinguished (`6` `SOURCE_DERIVED`, `2` `PROPOSED (Source-Adapted)`, `42` `PROPOSED`).<br>6. Canonical component ownership passes (`41`/`41` `SRC-003` symbols verified, `0` duplicates, `0` CRITICAL/HIGH/MEDIUM defects). |
| **Evidence References** | [EVRA-DOC-120](../01-M1-COMPONENT-TAXONOMY-OVERVIEW.md)–[EVRA-DOC-132](../13-M1-COMPLETION-AND-MAINTAINER-REVIEW.md), [EVRA-DOC-133](../phase-m1-1-review/01-M1-1-REVIEW-OVERVIEW.md)–[EVRA-DOC-139](../phase-m1-1-review/07-M1-1-COMPLETION-AND-HANDOVER.md), `SRC-003`. |
| **Affected Documents** | `EVRA-DOC-120`–`132`, `EVRA-DOC-133`–`139`, `EVRA-DOC-140`–`146`, `EVRA-DOC-013` (`v1.4.0`), `EVRA-DOC-006` (`Q-005`). |
| **Consequences** | Ratifies the 50-category taxonomy as EVRA UI's authoritative component taxonomy; establishes `EVRA-DOC-121` as master catalogue; retains `EVRA-DOC-122`–`129` as supporting authoritative domain records; anchors future `M2` component specifications on `CAT-001`–`CAT-050`. |
| **Follow-up Requirements** | Begin Phase 03 `M2` component specifications strictly after explicit separate `M2` authorization; optionally tidy `M11-FND-003` cosmetic backticks cleanly if touched later. |
| **Historical Finding References** | `M1-FND-001`–`003` (resolved via taxonomy placement/clarification); `M11-FND-003` (`INFORMATIONAL`, preserved non-blocking). |

---

## 2. `DEC-P3-M1-002` — `Q-020` Three-Tier Per-Component Classification

| Field | Authoritative Record |
|---|---|
| **Decision ID** | `DEC-P3-M1-002` |
| **Decision Title** | Resolve `Q-020` (`ADR-003` Three-Tier Per-Component Classification Rule) |
| **Decision** | **`ACCEPT`** |
| **Decision Status** | **`APPROVED`** *(Historical M1.1 recommendation: `RECOMMEND_ACCEPT`)* |
| **Decision Date** | `2026-12-17` |
| **Decision Authority** | EVRA UI Maintainer (`Ezhil`) |
| **Affected Questions** | `Q-020` (`RESOLVED — ACCEPTED`) |
| **Rationale** | Authoritative classifications remain `STYLED_ONLY`, `STYLED_WITH_BASIC_BEHAVIOR`, and `HEADLESS_AND_STYLED` per accepted `EVRA-ADR-003` (retiring `SRC-003` L273 `ComponentLayer`). Because categories legitimately group heterogeneous components (e.g., static `Card`/`Table` vs. stateful `Accordion`/`DataTable`, `Overlay` vs. `Portal`), **architecture classification belongs to an individual component, not its category**. |
| **Evidence References** | [EVRA-ADR-003](../../02-architecture/adr/ADR-003-selective-hybrid-component-architecture.md) (unmodified), [EVRA-DOC-135](../phase-m1-1-review/03-M1-1-Q020-THREE-TIER-CLASSIFICATION-REVIEW.md), [EVRA-DOC-130](../11-COMPONENT-CATEGORY-OWNERSHIP-MATRIX.md), `SRC-003` (`L273` vs `L648`). |
| **Affected Documents** | `EVRA-DOC-006` (`Q-020`), `EVRA-DOC-122`–`130`, [03-M1-2-Q020-RESOLUTION.md](./03-M1-2-Q020-RESOLUTION.md), future Phase 03 `M2` component specifications & `M3` registry. |
| **Consequences** | `EVRA-ADR-003` remains unchanged; categories never coerce static controls into headless abstractions; every `M2` and subsequent component spec must document individual classification, rationale, shared/Web/Native behavior, and whether headless extraction is justified. |
| **Follow-up Requirements** | Enforce all six `DEC-P3-M1-002` documentation requirements inside every Phase 03 `M2` component specification template (`EVRA-COMP-xxx`). |
| **Historical Finding References** | Resolves `M11-FND-001` (`LOW`, non-blocking finding closed through this binding rule). |

---

## 3. `DEC-P3-M1-003` — `Q-021` Heavy-Widget & Specialized Implementation Scope

| Field | Authoritative Record |
|---|---|
| **Decision ID** | `DEC-P3-M1-003` |
| **Decision Title** | Resolve `Q-021` (Decouple Taxonomy Ownership from Implementation Wave Scope & Exclude `ProductCard`) |
| **Decision** | **`ACCEPT`** |
| **Decision Status** | **`APPROVED`** *(Historical M1.1 recommendation: `RECOMMEND_ACCEPT`)* |
| **Decision Date** | `2026-12-17` |
| **Decision Authority** | EVRA UI Maintainer (`Ezhil`) |
| **Affected Questions** | `Q-021` (`RESOLVED — ACCEPTED`) |
| **Rationale** | Heavy and specialized categories (`CAT-013`, `CAT-021`, `CAT-023`, `CAT-032`, `CAT-036`–`043`) belong inside EVRA UI's canonical 50-category map, whereas e-commerce `ProductCard` (`SRC-003` L576) violates domain-agnostic library boundaries (`EVRA-DOC-009` Sec. 4). Decoupling taxonomy existence from Wave-1 priority protects core initial delivery (`Button`, `Typography`, `Box`, `Input`, `Checkbox`) without distorting the taxonomy. |
| **Evidence References** | [08-PROJECT-BOUNDARIES.md](../../00-overview/08-PROJECT-BOUNDARIES.md), [EVRA-DOC-136](../phase-m1-1-review/04-M1-1-Q021-HEAVY-WIDGET-SCOPE-REVIEW.md), [EVRA-DOC-130](../11-COMPONENT-CATEGORY-OWNERSHIP-MATRIX.md), `SRC-003` (`L576`, `L764`). |
| **Affected Documents** | `EVRA-DOC-006` (`Q-021`), `EVRA-DOC-125`, `EVRA-DOC-128`, `EVRA-DOC-130`, [04-M1-2-Q021-RESOLUTION.md](./04-M1-2-Q021-RESOLUTION.md), future Phase 03 `M2` & Phase 07 plans. |
| **Consequences** | Binds the rule that **taxonomy inclusion does not imply Wave-1 implementation priority, implementation authorization, or release commitment**; locks permanent `OUT_OF_SCOPE` status on `ProductCard`; requires independent complexity/dependency/accessibility/platform/performance wave planning for heavy components. |
| **Follow-up Requirements** | Sequence complex widget specification/implementation waves cleanly in `M2` and Phase 07 planning based on dependencies, accessibility (`SC 2.5.7`/`2.4.11`), platform splits, and `TARGET_PENDING` performance constraints. |
| **Historical Finding References** | Resolves `M11-FND-002` (`LOW`, non-blocking finding closed through this binding rule) & `M1-FND-004`. |
