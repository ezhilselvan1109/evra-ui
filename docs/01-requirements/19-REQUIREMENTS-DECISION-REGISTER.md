# Requirements Decision Register (Phase 01 / 01.1)

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-032` |
| **Title** | Requirements Decision Register (Phase 01 / 01.1) |
| **Version** | `1.3.0` |
| **Status** | `APPROVED` |
| **Approved Date** | `2026-12-16` |
| **Approved By** | `Ezhil` |
| **Owner** | Maintainer Governance & Senior Software Architect |
| **Created Date** | `2026-12-16` |
| **Updated Date** | `2026-12-16` |
| **Purpose** | Record decisions surfaced during Phase 01 / 01.1 requirements engineering and formally approved by the maintainer (`2026-12-16` — `Ezhil`), without duplicating Phase 00 open questions `Q-001`–`Q-021`. |
| **Scope** | Phase 01-originated maintainer decisions (`DEC-P1-001`–`DEC-P1-004`), cross-referenced in [20-MAINTAINER-DECISION-BRIEF.md](./20-MAINTAINER-DECISION-BRIEF.md), reconciled in [21-PHASE-01-3-RECONCILIATION-REPORT.md](./21-PHASE-01-3-RECONCILIATION-REPORT.md), and formally recorded in [22-PHASE-01-FORMAL-APPROVAL-RECORD.md](./22-PHASE-01-FORMAL-APPROVAL-RECORD.md); references Phase 00 `Q-001`–`Q-021` tracked in [05-ASSUMPTIONS-AND-CONSTRAINTS.md](../00-overview/05-ASSUMPTIONS-AND-CONSTRAINTS.md) (`EVRA-DOC-006`). |
| **Related Documents** | [05-ASSUMPTIONS-AND-CONSTRAINTS.md](../00-overview/05-ASSUMPTIONS-AND-CONSTRAINTS.md), [08-NON-FUNCTIONAL-REQUIREMENTS.md](./08-NON-FUNCTIONAL-REQUIREMENTS.md), [10-ACCESSIBILITY-REQUIREMENTS.md](./10-ACCESSIBILITY-REQUIREMENTS.md), [15-REQUIREMENTS-ACCEPTANCE-CRITERIA.md](./15-REQUIREMENTS-ACCEPTANCE-CRITERIA.md), [17-PHASE-01-COMPLETION-AND-REVIEW-REPORT.md](./17-PHASE-01-COMPLETION-AND-REVIEW-REPORT.md), [18-REQUIREMENTS-QUALITY-AUDIT.md](./18-REQUIREMENTS-QUALITY-AUDIT.md), [20-MAINTAINER-DECISION-BRIEF.md](./20-MAINTAINER-DECISION-BRIEF.md), [21-PHASE-01-3-RECONCILIATION-REPORT.md](./21-PHASE-01-3-RECONCILIATION-REPORT.md), [22-PHASE-01-FORMAL-APPROVAL-RECORD.md](./22-PHASE-01-FORMAL-APPROVAL-RECORD.md), [23-PHASE-01-4-APPROVAL-AND-HANDOVER-REPORT.md](./23-PHASE-01-4-APPROVAL-AND-HANDOVER-REPORT.md) |

---

## 1. Relationship to Phase 00 Open Questions (`Q-001`–`Q-021`)

This register **does not duplicate** `Q-001`–`Q-021` (`EVRA-DOC-006` Sec. 5), which remain open/deferred under Phase 00 governance (with `Q-005` `APPROVED` for Phase 03 M1 deferral):
* **Runtime & Ecosystem Floors (`Phase 01/02`):** `Q-001` (React/RN min versions), `Q-011` (Node.js min LTS), `Q-012` (Next.js/Expo version & router ranges) — referenced by `FR-037`, `FR-038`, `PLR-001`, `002`, `008`, `009`, `018`, `NFR-011`, `RCR-008`.
* **Architecture & Tooling ADRs (`Phase 02–06`):** `Q-002`–`Q-004`, `Q-006`–`Q-010`, `Q-013`–`Q-017`, `Q-019`–`Q-021` — remain open/deferred for Phase 02–07 ADRs.

---

## 2. Phase 01 Maintainer Decisions (`DEC-P1-001`–`DEC-P1-004` — All `APPROVED`)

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
| **Selected Option** | **Option B — `WCAG 2.2 Level AA`** |
| **Final Decision** | Adopt **W3C WCAG 2.2 Level AA** as EVRA UI's Web accessibility engineering target across Phase 02/04/06 specifications, acceptance criteria, and automated/manual testing (`NFR-019`, `A11Y-005`, `A11Y-016` web scope, `DTR-011`) without claiming legal certification or third-party conformance without supporting evidence. |
| **Decision Authority** | `Ezhil` |
| **Decision Date** | `2026-12-16` |
| **Impacted Artifacts** | `EVRA-DOC-021` (`NFR-019`), `EVRA-DOC-023` (`A11Y-005`, `A11Y-016`), `EVRA-DOC-025` (`DTR-011`), `EVRA-DOC-027`, `EVRA-DOC-028`, `EVRA-DOC-033`, `EVRA-DOC-035` |
| **Status** | `APPROVED` |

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
| **Selected Option** | **Option A — Retain `TARGET_PENDING`** |
| **Final Decision** | Retain all `8` quantitative benchmark metrics (`NFR-001`, `NFR-002`, `NFR-009`, `NFR-015`, `NFR-016`, `NFR-017`, `NFR-027`, `DTR-009`) as `TARGET_PENDING` with zero invented numeric thresholds. A metric becomes a blocking release criterion only after: (1) a baseline benchmark PR is submitted, (2) measurements are collected under documented conditions, (3) results are recorded, and (4) the Maintainer/Lead reviews and approves the proposed threshold. |
| **Decision Authority** | `Ezhil` |
| **Decision Date** | `2026-12-16` |
| **Impacted Artifacts** | `EVRA-DOC-021` (Sec. 1 & 3), `EVRA-DOC-025` (`DTR-009`), `EVRA-DOC-027`, `EVRA-DOC-028` (`AC-003`), `EVRA-DOC-033`, `EVRA-DOC-035` |
| **Status** | `APPROVED` |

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
| **Selected Option** | **Option A — Ratify the existing priority distribution** |
| **Final Decision** | Ratify `P0`: `108` \| `P1`: `66` \| `P2`: `12` \| `P3`: `0` (Total: `186` requirements; `0` dependency inversions). No individual requirement priorities are altered. |
| **Decision Authority** | `Ezhil` |
| **Decision Date** | `2026-12-16` |
| **Impacted Artifacts** | `EVRA-DOC-018`–`027`, `EVRA-DOC-028` (`AC-008`), `EVRA-DOC-029`, `EVRA-DOC-030`, `EVRA-DOC-033`, `EVRA-DOC-035` |
| **Status** | `APPROVED` |

### `DEC-P1-004` — Phase 01 Baseline Approval (`EVRA-DOC-014`–`034`) & Transition to Phase 02 (`docs/02-architecture/`)
| Field | Value |
|---|---|
| **Decision ID** | `DEC-P1-004` |
| **Question** | Based on Phase 01.1 quality audit (`EVRA-DOC-031`), Phase 01.2 maintainer review (`EVRA-DOC-033`), Phase 01.3 reconciliation (`EVRA-DOC-034`), and validation (`EVRA-DOC-029`), should the maintainer authorize promoting `EVRA-DOC-014` through `EVRA-DOC-034` from `IN_REVIEW` to `APPROVED` (and the `165` `UNDER_REVIEW` requirements to `APPROVED`, leaving `20` `PROPOSED` and `1` `DEFERRED`), authorizing Git commit/push on `dev/create-document` and opening Phase 02 (`docs/02-architecture/`)? |
| **Context** | Per `EVRA-DOC-008` Sec. 5 & 8.4, AI agents cannot self-approve documents or begin Phase 02 without explicit `MANUAL` maintainer authorization (`AC-011`). All rulings were submitted via [20-MAINTAINER-DECISION-BRIEF.md](./20-MAINTAINER-DECISION-BRIEF.md) (`EVRA-DOC-033`) and formally executed on `2026-12-16` by `Ezhil` (`EVRA-DOC-035`). |
| **Options** | **Option A:** Approve `EVRA-DOC-014` through `EVRA-DOC-034` (ratified alongside `EVRA-DOC-035` and `036`, and `DEC-P1-001`–`003`), promote `165` `UNDER_REVIEW` requirements to `APPROVED` (`20` `PROPOSED` and `1` `DEFERRED` preserved), authorize commit/push on `dev/create-document`, and unlock Phase 02 Architecture documentation under `docs/02-architecture/` (`Q-001`–`Q-003`, `Q-007`, `Q-009`–`Q-017`, `Q-019`).<br>**Option B:** Request further revisions on `docs/01-requirements/` before Phase 02 begins. |
| **Impact** | Approves the Phase 01 requirements baseline and authorizes Phase 02 architecture documentation as a subsequent controlled execution (`docs/02-architecture/`), while keeping `Q-005` 50-category enumeration deferred to Phase 03 `M1`. |
| **Recommendation** | **Option A** — approved by Maintainer (`Ezhil`, `2026-12-16`) upon final Phase 01 validation (`EVRA-DOC-029`–`031`, `033`, `034`). |
| **Dependencies** | `DEC-P1-001`–`DEC-P1-003`, `AC-001`–`AC-012`, `EVRA-DOC-029`, `EVRA-DOC-030`, `EVRA-DOC-031`, `EVRA-DOC-033`, `EVRA-DOC-034`, `EVRA-DOC-035` |
| **Required Approval** | **Maintainer (`MANUAL` only)** |
| **Selected Option** | **Option A — Approve Phase 01 and authorize Phase 02** |
| **Final Decision** | Approve `EVRA-DOC-014` through `EVRA-DOC-034` (`Status: APPROVED`); approve `165` `UNDER_REVIEW` requirements (`20` `PROPOSED` and `1` `DEFERRED` (`FR-021`) remain unapproved/deferred); authorize normal commit & push to `origin/dev/create-document`; and authorize `docs/02-architecture/` for separate subsequent Phase 02 execution. |
| **Decision Authority** | `Ezhil` |
| **Decision Date** | `2026-12-16` |
| **Status** | `APPROVED` |
