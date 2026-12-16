# Requirements Decision Register (Phase 01 / 01.1)

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-032` |
| **Title** | Requirements Decision Register (Phase 01 / 01.1) |
| **Version** | `1.2.0` |
| **Status** | `IN_REVIEW` |
| **Owner** | Maintainer Governance & Senior Software Architect |
| **Created Date** | `2026-12-16` |
| **Updated Date** | `2026-12-16` |
| **Purpose** | Record decisions surfaced during Phase 01 / 01.1 requirements engineering that genuinely require maintainer authorization without duplicating Phase 00 open questions `Q-001`–`Q-021`. |
| **Scope** | Phase 01-originated maintainer decisions (`DEC-P1-001`–`DEC-P1-004`), cross-referenced in [20-MAINTAINER-DECISION-BRIEF.md](./20-MAINTAINER-DECISION-BRIEF.md) and reconciled in [21-PHASE-01-3-RECONCILIATION-REPORT.md](./21-PHASE-01-3-RECONCILIATION-REPORT.md); references Phase 00 `Q-001`–`Q-021` tracked in [05-ASSUMPTIONS-AND-CONSTRAINTS.md](../00-overview/05-ASSUMPTIONS-AND-CONSTRAINTS.md) (`EVRA-DOC-006`). |
| **Related Documents** | [05-ASSUMPTIONS-AND-CONSTRAINTS.md](../00-overview/05-ASSUMPTIONS-AND-CONSTRAINTS.md), [08-NON-FUNCTIONAL-REQUIREMENTS.md](./08-NON-FUNCTIONAL-REQUIREMENTS.md), [10-ACCESSIBILITY-REQUIREMENTS.md](./10-ACCESSIBILITY-REQUIREMENTS.md), [15-REQUIREMENTS-ACCEPTANCE-CRITERIA.md](./15-REQUIREMENTS-ACCEPTANCE-CRITERIA.md), [17-PHASE-01-COMPLETION-AND-REVIEW-REPORT.md](./17-PHASE-01-COMPLETION-AND-REVIEW-REPORT.md), [18-REQUIREMENTS-QUALITY-AUDIT.md](./18-REQUIREMENTS-QUALITY-AUDIT.md), [20-MAINTAINER-DECISION-BRIEF.md](./20-MAINTAINER-DECISION-BRIEF.md), [21-PHASE-01-3-RECONCILIATION-REPORT.md](./21-PHASE-01-3-RECONCILIATION-REPORT.md) |

---

## 1. Relationship to Phase 00 Open Questions (`Q-001`–`Q-021`)

This register **does not duplicate** `Q-001`–`Q-021` (`EVRA-DOC-006` Sec. 5), which remain open/deferred under Phase 00 governance (with `Q-005` `APPROVED` for Phase 03 M1 deferral):
* **Runtime & Ecosystem Floors (`Phase 01/02`):** `Q-001` (React/RN min versions), `Q-011` (Node.js min LTS), `Q-012` (Next.js/Expo version & router ranges) — referenced by `FR-037`, `FR-038`, `PLR-001`, `002`, `008`, `009`, `018`, `NFR-011`, `RCR-008`.
* **Architecture & Tooling ADRs (`Phase 02–06`):** `Q-002`–`Q-004`, `Q-006`–`Q-010`, `Q-013`–`Q-017`, `Q-019`–`Q-021` — remain open/deferred for Phase 02–07 ADRs.

---

## 2. Phase 01 Decisions Requiring Maintainer Input (`DEC-P1-001`–`DEC-P1-004`)

### `DEC-P1-001` — Web WCAG Target Edition (WCAG 2.1 AA vs. WCAG 2.2 AA)
| Field | Value |
|---|---|
| **Decision ID** | `DEC-P1-001` |
| **Question** | Which official W3C WCAG edition and conformance level (`WCAG 2.1 Level AA` vs. `WCAG 2.2 Level AA`) should serve as EVRA UI's binding engineering baseline for Web accessibility specifications and component testing? |
| **Context** | `EVRA-DOC-006` Sec. 4.2 left WCAG 2.1/2.2 AA open for Phase 01+; `EVRA-DOC-023` (`A11Y-005`, `A11Y-016`) and `EVRA-DOC-021` (`NFR-019`) identify WCAG 2.2 additions (e.g., Focus Appearance / Target Size Minimum `2.5.8` at `24x24 CSS px` alongside HIG/Material mobile touch targets). |
| **Options** | **Option A:** Target `WCAG 2.1 Level AA` baseline across initial Phase 04/06 web specs, treating WCAG 2.2 AA criteria as `SHOULD` guidance.<br>**Option B:** Target `WCAG 2.2 Level AA` as the primary web engineering target (incorporating 2.2 focus visibility and target-size rules) for Phase 04–06 specifications. |
| **Impact** | Sets focus indicator geometry, target sizing checks, and automated/manual web accessibility audit criteria in Phase 02/04/06 without claiming third-party certification. |
| **Recommendation** | **Option B (`WCAG 2.2 Level AA` engineering target)** confirmed in Phase 02 Accessibility ADR (or Option A if legacy audit tooling constrains 2.2 rules). |
| **Dependencies** | `NFR-019`, `A11Y-005`, `A11Y-016`, `DTR-011`, `Q-017` |
| **Required Approval** | Maintainer + Accessibility Lead (`MANUAL`) |
| **Status** | `PROPOSED` |

### `DEC-P1-002` — Deferral of Quantitative NFR & Coverage Thresholds (`TARGET_PENDING`)
| Field | Value |
|---|---|
| **Decision ID** | `DEC-P1-002` |
| **Question** | Should the `8` quantitative benchmark placeholders (`NFR-001`, `NFR-002`, `NFR-009`, `NFR-015`, `NFR-016`, `NFR-017`, `NFR-027`, `DTR-009`) remain `TARGET_PENDING` until Phase 02/05/06 benchmarking infrastructure is selected, or be assigned provisional numeric floors now? |
| **Acceptance / Context** | Retain `TARGET_PENDING` in Phase 01 under `EVRA-DOC-021` Sec. 3; transitioning any placeholder into a blocking Phase 05–06 threshold requires a recorded benchmark baseline PR and Maintainer/Lead sign-off. Package topology (`Q-003`), CSS distribution (`Q-014`), native theme caching (`Q-015`), bundler choice (`Q-016`), and test runners (`Q-017`) remain unresolved Phase 02 ADRs. Inventing arbitrary ms/KB/% ceilings in Phase 01 violates governance (`EVRA-DOC-008`). |
| **Options** | **Option A:** Retain all `8` thresholds as `TARGET_PENDING` governed by `EVRA-DOC-021` Sec. 3 (owner role, measurement approach, target phase) and lock exact budgets in Phase 02/05/06.<br>**Option B:** Hold Phase 01 approval and mandate tentative numeric budgets prior to Phase 02 ADRs. |
| **Impact** | Prevents ungrounded numeric commitments while ensuring every pending metric has an explicit measurement plan and owner. |
| **Recommendation** | **Option A** — ratify `TARGET_PENDING` governance table and lock exact budgets when `Q-014`–`Q-017` resolve in Phase 02/05/06. |
| **Dependencies** | `NFR-001`, `NFR-002`, `NFR-009`, `NFR-015`, `NFR-016`, `NFR-017`, `NFR-027`, `DTR-009`, `Q-006`, `Q-014`–`Q-017` |
| **Required Approval** | Maintainer + QA Lead + Architect (`MANUAL`) |
| **Status** | `PROPOSED` |

### `DEC-P1-003` — Phase 01.1 Priority Rebalance (`P0` -> `P1` Adjustments)
| Field | Value |
|---|---|
| **Decision ID** | `DEC-P1-003` |
| **Question** | Does the maintainer ratify reclassifying `11` requirements from `P0` to `P1` (`A11Y-016`, `NFR-017`, `DXR-006`, `DXR-011`, `DXR-014`, `DTR-001`, `DTR-002`, `DTR-004`, `DTR-005`, `DTR-006`, `RCR-008`) to eliminate `27` priority inversions and reserve `P0` strictly for library viability, safety, runtime isolation, core accessibility, and governance gates? |
| **Context** | Initial `1.0.0` tables assigned `P0` to documentation guides and `SHOULD` touch targets (`A11Y-016`), creating `P0 -> P1` contradictions against `FR-044` (`P1`), `NFR-024` (`P1`), and `PLR-018` (`P1`). Rebalancing yielded `108` `P0`, `66` `P1`, and `12` `P2` requirements with `0` priority inversions (`EVRA-DOC-031` `REV-006`). |
| **Options** | **Option A:** Accept the Phase 01.1 `P0`/`P1`/`P2` balance (`108` `P0` / `66` `P1` / `12` `P2`).<br>**Option B:** Elevate selected consumer documentation items (`DTR-001`/`002`/`004`–`006` and upstream `FR-044`/`NFR-024`) back to `P0` prior to approval. |
| **Impact** | Governs release-blocker gating severity across Phases 02–07. |
| **Recommendation** | **Option A** — aligns all `DTR`/`DXR`/`NFR` doc tiers cleanly without inversions while keeping `FR-043` (spec-before-impl) and `DTR-008`–`011`/`013`/`014` (testing/verification gates) at `P0`. |
| **Dependencies** | `EVRA-DOC-031` (`REV-006`, `REV-010`), `EVRA-DOC-024`, `EVRA-DOC-025`, `EVRA-DOC-026`, `EVRA-DOC-027` |
| **Required Approval** | Maintainer + Requirements Engineering Lead (`MANUAL`) |
| **Status** | `PROPOSED` |

### `DEC-P1-004` — Phase 01 Baseline Approval (`EVRA-DOC-014`–`033`) & Transition to Phase 02 (`docs/02-architecture/`)
| Field | Value |
|---|---|
| **Decision ID** | `DEC-P1-004` |
| **Question** | Based on Phase 01.1 quality audit (`EVRA-DOC-031`), Phase 01.2 maintainer review (`EVRA-DOC-033`), Phase 01.3 reconciliation (`EVRA-DOC-034`), and validation (`EVRA-DOC-029`), should the maintainer authorize promoting `EVRA-DOC-014` through `EVRA-DOC-033` (and companion reconciliation record `EVRA-DOC-034`) from `IN_REVIEW` to `APPROVED` (and selected requirements from `UNDER_REVIEW` to `APPROVED`), authorizing Git commit/push on `dev/create-document` and opening Phase 02 (`docs/02-architecture/`)? |
| **Context** | Per `EVRA-DOC-008` Sec. 5 & 8.4, AI agents cannot self-approve documents or begin Phase 02 without explicit `MANUAL` maintainer authorization (`AC-011`). All actions remain `PENDING` maintainer approval. Authoritative sign-off matrix is in [20-MAINTAINER-DECISION-BRIEF.md](./20-MAINTAINER-DECISION-BRIEF.md) (`EVRA-DOC-033`). |
| **Options** | **Option A:** Approve `EVRA-DOC-014` through `EVRA-DOC-033` (plus `EVRA-DOC-034`, and `DEC-P1-001`–`003`), authorize commit/push on `dev/create-document`, and unlock Phase 02 Architecture ADRs (`Q-001`–`Q-003`, `Q-007`, `Q-009`–`Q-017`, `Q-019`).<br>**Option B:** Request further revisions on `docs/01-requirements/` before Phase 02 begins. |
| **Impact** | Gates Phase 02 Architecture & ADR execution while keeping `Q-005` 50-category enumeration deferred to Phase 03 `M1`. |
| **Recommendation** | **Option A (Pending Maintainer Ruling)** upon maintainer review of [17-PHASE-01-COMPLETION-AND-REVIEW-REPORT.md](./17-PHASE-01-COMPLETION-AND-REVIEW-REPORT.md), [18-REQUIREMENTS-QUALITY-AUDIT.md](./18-REQUIREMENTS-QUALITY-AUDIT.md), [20-MAINTAINER-DECISION-BRIEF.md](./20-MAINTAINER-DECISION-BRIEF.md), and [21-PHASE-01-3-RECONCILIATION-REPORT.md](./21-PHASE-01-3-RECONCILIATION-REPORT.md). |
| **Dependencies** | `DEC-P1-001`–`DEC-P1-003`, `AC-001`–`AC-012`, `EVRA-DOC-029`, `EVRA-DOC-030`, `EVRA-DOC-031`, `EVRA-DOC-033`, `EVRA-DOC-034` |
| **Required Approval** | **Maintainer (`MANUAL` only)** |
| **Status** | `PENDING` *(Proposed / awaiting maintainer ruling)* |
