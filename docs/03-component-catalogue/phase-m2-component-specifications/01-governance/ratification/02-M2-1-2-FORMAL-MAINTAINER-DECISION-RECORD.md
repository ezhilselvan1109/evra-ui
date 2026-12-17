# Phase 03 M2.1.2 — Formal Maintainer Decision Record (`DEC-P3-M2-001` – `DEC-P3-M2-006`)

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-166` |
| **Title** | Phase 03 M2.1.2 — Formal Maintainer Decision Record (`DEC-P3-M2-001` – `DEC-P3-M2-006`) |
| **Version** | `1.0.0` |
| **Status** | `APPROVED` |
| **Approved Date** | `2026-12-17` |
| **Approved By** | `Ezhil` *(Maintainer — Decision Authority, `DEC-P3-M2-001`–`006`)* |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Governance Reconciliation Lead |
| **Reviewer** | Maintainer (`Ezhil` — Approved `2026-12-17`) |
| **Purpose** | Authoritatively record the Maintainer's formal rulings on `DEC-P3-M2-001` through `DEC-P3-M2-006` verbatim (`ACCEPT_WITH_CONDITIONS` for `001`–`003`; `APPROVED` for `004`–`006`), together with conditions, review evidence, affected documents, and downstream M2.2+ consequences. |
| **Scope** | Binding Maintainer decisions governing Phase 03 Milestone M2.1 and downstream specification milestones (`M2.2`–`M2.12`). |
| **Related Documents** | [09-M2-1-1-FORMAL-DECISION-RECOMMENDATIONS.md](../review/09-M2-1-1-FORMAL-DECISION-RECOMMENDATIONS.md), [03-M2-1-2-FINDING-RECONCILIATION-REPORT.md](./03-M2-1-2-FINDING-RECONCILIATION-REPORT.md), [07-M2-1-2-FORMAL-M2-1-APPROVAL-ASSESSMENT.md](./07-M2-1-2-FORMAL-M2-1-APPROVAL-ASSESSMENT.md) |

---

## 1. Summary Decision Ledger (`2026-12-17`)

| Decision ID | Decision Subject | Maintainer Ruling | Condition Verification |
|---|---|---|---|
| `DEC-P3-M2-001` | M2.1 Specification Governance | **`ACCEPT_WITH_CONDITIONS`** | `M211-FND-003` reconciled & verified closed in `EVRA-DOC-147` (`v1.1.0`) |
| `DEC-P3-M2-002` | Component Specification Template | **`ACCEPT_WITH_CONDITIONS`** | `M211-FND-002`, `M211-FND-004`, & `M211-FND-005` reconciled & verified closed in `EVRA-DOC-148` (`v1.1.0`) |
| `DEC-P3-M2-003` | Component Identity and Naming | **`ACCEPT_WITH_CONDITIONS`** | `M211-FND-001` reconciled & verified closed in `EVRA-DOC-149` (`v1.1.0`) |
| `DEC-P3-M2-004` | Architecture Classification Standard | **`APPROVED`** | No conditions (`EVRA-DOC-150` `v1.0.0`) |
| `DEC-P3-M2-005` | Platform Coverage Standard | **`APPROVED`** | No conditions (`EVRA-DOC-151` `v1.0.0`) |
| `DEC-P3-M2-006` | Specification Acceptance Checklist | **`APPROVED`** | No conditions (`EVRA-DOC-152` `v1.0.0`) |

---

## 2. Detailed Authoritative Decision Records

### `DEC-P3-M2-001` — M2.1 Specification Governance

| Field | Authoritative Record |
|---|---|
| **Decision ID** | `DEC-P3-M2-001` |
| **Title** | M2.1 Specification Governance Framework & Change Control Workflow |
| **Maintainer ruling** | **`ACCEPT_WITH_CONDITIONS`** *(Explicit Maintainer ruling preserved — condition satisfied only upon verified closure of `M211-FND-003` in `EVRA-DOC-167` / `EVRA-DOC-171`)* |
| **Date** | `2026-12-17` |
| **Decision authority** | `Ezhil` *(EVRA UI Maintainer)* |
| **Rationale** | `EVRA-DOC-147` cleanly establishes Milestone M2 objectives, `M2.1`–`M2.12` incremental roadmap, approved Phase 00–02 & M1 baseline locks, and non-implementation boundaries, subject to adding explicit post-approval specification change control so `APPROVED` specs are never overwritten silently. |
| **Review evidence** | [02-M2-1-1-INDEPENDENT-GOVERNANCE-REVIEW.md](../review/02-M2-1-1-INDEPENDENT-GOVERNANCE-REVIEW.md) (`EVRA-DOC-156`), [09-M2-1-1-FORMAL-DECISION-RECOMMENDATIONS.md](../review/09-M2-1-1-FORMAL-DECISION-RECOMMENDATIONS.md) (`EVRA-DOC-163`), [03-M2-1-2-FINDING-RECONCILIATION-REPORT.md](./03-M2-1-2-FINDING-RECONCILIATION-REPORT.md) (`EVRA-DOC-167`). |
| **Conditions** | Resolve `M211-FND-003`: add a dedicated Post-Approval Specification Change Control & Amendment Workflow covering change initiation, 5-class change taxonomy, 15-step workflow, impact analysis, revalidation, Maintainer approval, and prohibition on silent overwrites. *(Applied in `EVRA-DOC-147` `v1.1.0` Sec. `5` and codified in `EVRA-DOC-169`.)* |
| **Finding references** | `M211-FND-003` (`LOW`) |
| **Affected documents** | `EVRA-DOC-147` (`01-M2-1-SPECIFICATION-GOVERNANCE-OVERVIEW.md` `v1.1.0`), `EVRA-DOC-169` |
| **Downstream consequences** | Establishes a mandatory Maintainer-gated 15-step amendment workflow for all revisions to `APPROVED` component specs across `M2.2`–`M2.12`, M3 registry integration, and Phase 04–07 development. |

### `DEC-P3-M2-002` — Component Specification Template

| Field | Authoritative Record |
|---|---|
| **Decision ID** | `DEC-P3-M2-002` |
| **Title** | Authoritative `EVRA-COMP-NNN` Component Specification Template & Dual-Layer Metadata Profile |
| **Maintainer ruling** | **`ACCEPT_WITH_CONDITIONS`** *(Explicit Maintainer ruling preserved — condition satisfied only upon verified closure of `M211-FND-002` & `M211-FND-004` in `EVRA-DOC-167` / `EVRA-DOC-171`)* |
| **Date** | `2026-12-17` |
| **Decision authority** | `Ezhil` *(EVRA UI Maintainer)* |
| **Rationale** | `EVRA-DOC-148` provides all 15 mandatory template sections (`1`–`15`), valid outer 4-backtick Markdown fencing, 6-row Shared vs. Web vs. Native boundary matrix, and strict ADR/a11y/testing bindings, conditioned on reconciling `Status` vocabulary (`IN_REVIEW`) and cleanly separating `EVRA-DOC-008` Document Governance Metadata from `EVRA-COMP-NNN` Identity Metadata. |
| **Review evidence** | [03-M2-1-1-SPECIFICATION-TEMPLATE-REVIEW.md](../review/03-M2-1-1-SPECIFICATION-TEMPLATE-REVIEW.md) (`EVRA-DOC-157`), [09-M2-1-1-FORMAL-DECISION-RECOMMENDATIONS.md](../review/09-M2-1-1-FORMAL-DECISION-RECOMMENDATIONS.md) (`EVRA-DOC-163`), [03-M2-1-2-FINDING-RECONCILIATION-REPORT.md](./03-M2-1-2-FINDING-RECONCILIATION-REPORT.md) (`EVRA-DOC-167`). |
| **Conditions** | (1) Close `M211-FND-002`: restore full 6-status enumeration (`DRAFT`, `IN_REVIEW`, `READY_FOR_REVIEW`, `APPROVED`, `BLOCKED`, `DEFERRED`); (2) Close `M211-FND-004`: split Layer A Document Governance Metadata (`EVRA-DOC-008`) cleanly from Layer B Component Specification Identity Metadata (`EVRA-COMP-NNN`) without unnecessary duplication; (3) Optional polish `M211-FND-005` cleanly resolved alongside. *(Applied in `EVRA-DOC-148` `v1.1.0` & `EVRA-DOC-170`.)* |
| **Finding references** | `M211-FND-002` (`LOW`), `M211-FND-004` (`LOW`), `M211-FND-005` (`INFORMATIONAL`) |
| **Affected documents** | `EVRA-DOC-148` (`02-COMPONENT-SPECIFICATION-TEMPLATE.md` `v1.1.0`), `EVRA-DOC-170` |
| **Downstream consequences** | Ensures every component specification authored across `M2.3`–`M2.10` complies cleanly with both `EVRA-DOC-008` document registry checks and `EVRA-COMP-NNN` engineering checks without duplicated metadata or missing `IN_REVIEW` states. |

### `DEC-P3-M2-003` — Component Identity and Naming

| Field | Authoritative Record |
|---|---|
| **Decision ID** | `DEC-P3-M2-003` |
| **Title** | Component Identity, Naming, Ownership & Specification Lifecycle Versioning Standard |
| **Maintainer ruling** | **`ACCEPT_WITH_CONDITIONS`** *(Explicit Maintainer ruling preserved — condition satisfied only upon verified closure of `M211-FND-001` in `EVRA-DOC-167` / `EVRA-DOC-171`)* |
| **Date** | `2026-12-17` |
| **Decision authority** | `Ezhil` *(EVRA UI Maintainer)* |
| **Rationale** | `EVRA-DOC-149` locks separate identifier namespaces (`EVRA-DOC-NNN`, `CAT-NNN`, `EVRA-COMP-NNN`, `<domain>/<component>`), strict 1-to-1 canonical category ownership (`EVRA-DOC-130`), permanent `ProductCard` exclusion, provenance tracking, `PascalCase`/`kebab-case` naming, and `ADR-001`/`009` package mapping, conditioned on defining specification versioning and lifecycle transitions (`SemVer`, rename, split, merge, deprecation, retirement). |
| **Review evidence** | [04-M2-1-1-IDENTITY-AND-NAMING-REVIEW.md](../review/04-M2-1-1-IDENTITY-AND-NAMING-REVIEW.md) (`EVRA-DOC-158`), [09-M2-1-1-FORMAL-DECISION-RECOMMENDATIONS.md](../review/09-M2-1-1-FORMAL-DECISION-RECOMMENDATIONS.md) (`EVRA-DOC-163`), [03-M2-1-2-FINDING-RECONCILIATION-REPORT.md](./03-M2-1-2-FINDING-RECONCILIATION-REPORT.md) (`EVRA-DOC-167`). |
| **Conditions** | Close `M211-FND-001`: add specification versioning and lifecycle governance distinguishing Specification Document Version / Component Specification Version vs. canonical Component Identity vs. future Runtime Package Version (`EVRA-ADR-011`), locking immutable `EVRA-COMP-NNN` IDs across renaming, splitting, merging, deprecation, and retirement. *(Applied in `EVRA-DOC-149` `v1.1.0` Sec. `5` & `EVRA-DOC-168`.)* |
| **Finding references** | `M211-FND-001` (`MEDIUM`) |
| **Affected documents** | `EVRA-DOC-149` (`03-COMPONENT-IDENTITY-AND-NAMING-STANDARD.md` `v1.1.0`), `EVRA-DOC-168` |
| **Downstream consequences** | Protects canonical ID continuity inside `M2.2` inventory (`02-component-inventory/`) and prevents spec edits from falsely implying automated `@evra-ui/*` npm package releases. |

### `DEC-P3-M2-004` — Architecture Classification Standard

| Field | Authoritative Record |
|---|---|
| **Decision ID** | `DEC-P3-M2-004` |
| **Title** | Selective Hybrid Architecture Classification Standard (`ADR-003` & `Q-020`) |
| **Maintainer ruling** | **`APPROVED`** *(Unconditional acceptance)* |
| **Date** | `2026-12-17` |
| **Decision authority** | `Ezhil` *(EVRA UI Maintainer)* |
| **Rationale** | `EVRA-DOC-150` strictly preserves the three approved `EVRA-ADR-003` classifications (`STYLED_ONLY`, `STYLED_WITH_BASIC_BEHAVIOR`, `HEADLESS_AND_STYLED`), enforces `DEC-P3-M1-002` per-component classification, prohibits creating a fourth tier, and codifies 6-part justification & React Server Components (`./server`) eligibility rules. |
| **Review evidence** | [05-M2-1-1-ARCHITECTURE-CLASSIFICATION-REVIEW.md](../review/05-M2-1-1-ARCHITECTURE-CLASSIFICATION-REVIEW.md) (`EVRA-DOC-159`), [09-M2-1-1-FORMAL-DECISION-RECOMMENDATIONS.md](../review/09-M2-1-1-FORMAL-DECISION-RECOMMENDATIONS.md) (`EVRA-DOC-163`). |
| **Conditions** | `NONE` |
| **Finding references** | `NONE` (`0` findings) |
| **Affected documents** | `EVRA-DOC-150` (`04-ARCHITECTURE-CLASSIFICATION-STANDARD.md` `v1.0.0`, technically unchanged) |
| **Downstream consequences** | Binding immediately for every `EVRA-COMP-NNN` specification in `M2.2`–`M2.12`. |

### `DEC-P3-M2-005` — Platform Coverage Standard

| Field | Authoritative Record |
|---|---|
| **Decision ID** | `DEC-P3-M2-005` |
| **Title** | Platform Coverage & Web/Native/Shared Separation Standard |
| **Maintainer ruling** | **`APPROVED`** *(Unconditional acceptance)* |
| **Date** | `2026-12-17` |
| **Decision authority** | `Ezhil` *(EVRA UI Maintainer)* |
| **Rationale** | `EVRA-DOC-151` cleanly separates orthogonal platform coverage labels (`SHARED_CONTRACT_WEB_NATIVE`, `WEB_PRIMARY_NATIVE_ADAPTED`, `WEB_ONLY`, `NATIVE_ONLY`) from `ADR-003` tiers, enforces Web CSS Modules vs. Native `StyleSheet` + LRU separation, keeps `Officially Supported = NONE` and `Strict-ESM Edge = UNVERIFIED` (`ADR-002`, `ADR-009`), and preserves `DEC-P3-M1-003` heavy-widget wave independence. |
| **Review evidence** | [06-M2-1-1-PLATFORM-COVERAGE-REVIEW.md](../review/06-M2-1-1-PLATFORM-COVERAGE-REVIEW.md) (`EVRA-DOC-160`), [09-M2-1-1-FORMAL-DECISION-RECOMMENDATIONS.md](../review/09-M2-1-1-FORMAL-DECISION-RECOMMENDATIONS.md) (`EVRA-DOC-163`). |
| **Conditions** | `NONE` |
| **Finding references** | `NONE` (`0` findings) |
| **Affected documents** | `EVRA-DOC-151` (`05-PLATFORM-COVERAGE-STANDARD.md` `v1.0.0`, technically unchanged) |
| **Downstream consequences** | Binding immediately for all component platform separation matrices across `M2.2`–`M2.12`. |

### `DEC-P3-M2-006` — Specification Acceptance Checklist

| Field | Authoritative Record |
|---|---|
| **Decision ID** | `DEC-P3-M2-006` |
| **Title** | Component Specification Acceptance Checklist (`18` Gates & ADR Conflict Protocol) |
| **Maintainer ruling** | **`APPROVED`** *(Unconditional acceptance)* |
| **Date** | `2026-12-17` |
| **Decision authority** | `Ezhil` *(EVRA UI Maintainer)* |
| **Rationale** | `EVRA-DOC-152` enforces six canonical lifecycle statuses, 18 concrete objective acceptance gates (`M2-GATE-01`–`18`), strict `WCAG 2.2 AA`, `TARGET_PENDING` (`DEC-P1-002`), and zero-unverified-claim discipline alongside a 7-step ADR conflict escalation protocol preventing silent baseline overrides. |
| **Review evidence** | [07-M2-1-1-ACCEPTANCE-CHECKLIST-AND-TRACEABILITY-REVIEW.md](../review/07-M2-1-1-ACCEPTANCE-CHECKLIST-AND-TRACEABILITY-REVIEW.md) (`EVRA-DOC-161`), [09-M2-1-1-FORMAL-DECISION-RECOMMENDATIONS.md](../review/09-M2-1-1-FORMAL-DECISION-RECOMMENDATIONS.md) (`EVRA-DOC-163`). |
| **Conditions** | `NONE` *(template status parity reconciled cleanly under `DEC-P3-M2-002`)* |
| **Finding references** | `NONE` (`0` defects on `EVRA-DOC-152`) |
| **Affected documents** | `EVRA-DOC-152` (`06-SPECIFICATION-ACCEPTANCE-CHECKLIST.md` `v1.0.0`, technically unchanged) |
| **Downstream consequences** | Binding acceptance gate list required before any `M2.3`–`M2.12` specification may transition to `READY_FOR_REVIEW`. |
