# Phase 04 M2.3 — Component Lifecycle and Status Governance

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-391` |
| **Title** | Phase 04 M2.3 — Component Lifecycle and Status Governance |
| **Version** | `1.0.0` |
| **Status** | `READY_FOR_REVIEW` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Documentation Governance Engineer |
| **Reviewer** | `Ezhil` *(Maintainer Review Gate)* |
| **Scope** | Governing rules for specification document lifecycle states, Maintainer approval ceiling, and post-approval amendment triggers. |
| **Purpose** | Guarantee strict separation between agent verification readiness (`READY_FOR_REVIEW` / `PASS`) and Maintainer-only formal acceptance (`APPROVED`). |
| **Source References** | [06-SPECIFICATION-ACCEPTANCE-CHECKLIST.md](../../01-governance/06-SPECIFICATION-ACCEPTANCE-CHECKLIST.md) (`EVRA-DOC-152`), [01-M2-1-SPECIFICATION-GOVERNANCE-OVERVIEW.md](../../01-governance/01-M2-1-SPECIFICATION-GOVERNANCE-OVERVIEW.md) (`EVRA-DOC-147`) |
| **Related Documents** | [07-M2-3-VERIFICATION-AND-QA-PROCEDURE.md](./07-M2-3-VERIFICATION-AND-QA-PROCEDURE.md), [08-M2-3-COMPLETION-CRITERIA-AND-PROGRESS-TRACKER.md](./08-M2-3-COMPLETION-CRITERIA-AND-PROGRESS-TRACKER.md) |

---

## 1. Approved Lifecycle Status Set (`EVRA-DOC-152`)

Only the six formal statuses defined by `EVRA-DOC-152` Section 1 may appear on M2.3 component specifications:

| Status | Semantic Meaning | Who May Assign |
|---|---|---|
| `DRAFT` | Initial structured drafting in progress; incomplete gates allowed | Specification Author |
| `IN_REVIEW` | Complete 15-section draft undergoing internal batch review or cross-component alignment | Author / Reviewer |
| `READY_FOR_REVIEW` | Passed all automated QA, structural `15`-section checks, and `M2-GATE-01`–`18` criteria; awaiting Maintainer (`Ezhil`) decision | QA / Independent Verifier *(Max Agent Status)* |
| `APPROVED` | Formally accepted by Maintainer `Ezhil` as baseline specification contract | **Maintainer (`Ezhil`) ONLY** |
| `BLOCKED` | Halted due to unresolved ADR contradiction, circular dependency, or missing governance ruling | Author / Auditor / Maintainer |
| `DEFERRED` | Explicitly postponed outside current milestone scope (`0` canonical `IN_SCOPE` M2.3 components use `DEFERRED`) | **Maintainer (`Ezhil`)** |

---

## 2. Three-Plane Identity & Version Isolation (`EVRA-DOC-149` Section 5)

1. **`Document Version` (`0.1.0`):** Draft/pre-approval M2.3 specification document maturity prior to Maintainer ratification (`1.0.0` occurs ONLY upon Maintainer approval).
2. **`EVRA-COMP-NNN` Identity:** Immutable canonical ID (`EVRA-COMP-001`–`155`) frozen in Phase 03 M2.2.5. Never reassigned or recycled.
3. **Runtime Package SemVer (`@evra-ui/*`):** Managed independently in implementation phases by Changesets (`EVRA-ADR-011`).

---

## 3. Post-Approval Modification Guard

Once Maintainer `Ezhil` promotes any specification to `APPROVED`, subsequent modifications follow the **15-step amendment workflow** defined in `EVRA-DOC-147` Section 5.2 (`IN_REVIEW` -> classification `PATCH`/`MINOR`/`MAJOR` -> impact verification -> Maintainer re-approval). No `APPROVED` specification may be silently edited.
