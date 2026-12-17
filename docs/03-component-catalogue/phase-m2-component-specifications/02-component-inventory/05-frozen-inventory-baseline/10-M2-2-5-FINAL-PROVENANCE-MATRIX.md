# Phase 03 M2.2.5 — Final Provenance Matrix

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-374` |
| **Title** | Phase 03 M2.2.5 — Final Provenance Matrix |
| **Version** | `1.0.0` |
| **Status** | `APPROVED` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Approved Date** | `2026-12-17` |
| **Approved By** | `Ezhil` *(Maintainer — `APPROVE_M2_2_5` / `APPROVED — ALL REMAINING PHASE 03 MILESTONES`)* |
| **Owner** | Independent Provenance Auditor |
| **Reviewer** | `Ezhil` *(Maintainer)* |
| **Approval Status** | `APPROVED` |
| **Baseline State** | `FROZEN` *(v1.0.0 Canonical Inventory Baseline)* |
| **Source References** | `EVRA-DOC-216`, `EVRA-DOC-339` |
| **Related Documents** | [03-M2-2-5-FINAL-CANDIDATE-RECONCILIATION.md](./03-M2-2-5-FINAL-CANDIDATE-RECONCILIATION.md) |
| **Scope** | Preserves exact M2.2.2 provenance ledger (`39` `SOURCE_DERIVED`, `2` `SOURCE_ADAPTED`, `166` `PROPOSED`) across the frozen inventory. |
| **Purpose** | Maintain auditable provenance lineage. |

## Change History

| Version | Date | Author | Summary of Change | Approval Status |
|---|---|---|---|---|
| `1.0.0` | `2026-12-17` | Independent Provenance Auditor | Established frozen v1.0.0 canonical component inventory baseline atop M2.2.4 SHA `3c1a7673fc0c2f6b4e92733adf2f178d52f9601e`. | `APPROVED` |

---

## 1. Frozen Provenance Summary (`207` Candidate Lineage -> `155` Canonical)

* **`M2.2.2` Verbatim Provenance (`EVRA-DOC-216`):** `SOURCE_DERIVED`: `39` | `SOURCE_ADAPTED`: `2` | `PROPOSED`: `166` | `UNRESOLVED`: `0`.
* **`155` Frozen Canonical Components:** `36` `SOURCE_DERIVED` (`39` minus `CAND-010`/`025`/`092`), `1` `SOURCE_ADAPTED` (`CAND-183` `Portal`; `CAND-154` is subcomponent of `Calendar`), `118` `PROPOSED` *(mapping to `NEW_CANONICAL` in M2.3+ component specs per `EVRA-DOC-182` Sec. 2.3)*.
