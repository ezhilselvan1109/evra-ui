# Phase 03 M2.2.3.2 — 207-Candidate Reconciliation Verification

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-293` |
| **Title** | Phase 03 M2.2.3.2 — 207-Candidate Reconciliation Verification |
| **Version** | `1.0.0` |
| **Status** | `IN_REVIEW` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Independent Component Inventory Auditor |
| **Reviewer** | `Ezhil` *(Maintainer — Formal Approval Authority)* |
| **Approval Status** | `PENDING_MAINTAINER_REVIEW` |
| **Source References** | `EVRA-DOC-207`–`214`, `EVRA-DOC-262`, `EVRA-DOC-268`, `EVRA-DOC-277`, `EVRA-DOC-283` |
| **Scope** | Independently recompute all counts across `CAND-001`–`CAND-207`, contrasting authoritative M2.2.2 counts (`85`/`72`/`49`/`0`/`1`) against non-binding M2.2.3.1 proposals. |
| **Purpose** | Ensure zero arithmetic drift and strictly guard authoritative M2.2.2 baseline figures from premature projection overwrite. |

## Change History

| Version | Date | Author | Summary of Change | Approval Status |
|---|---|---|---|---|
| `1.0.0` | `2026-12-17` | Independent Component Inventory Auditor | Initial independent M2.2.3.2 technical verification & audit deliverable. | `IN_REVIEW` |

---

## 1. Independent Reconciliation Math (`207` / `207` Verified Against `EVRA-DOC-207`–`214`)

| Classification Category | **Authoritative `M2.2.2` Baseline (`APPROVED`)** | **Proposed Post-Adjudication Simulation (`NON_BINDING`, Pending Maintainer)** | Delta Driver Verified Against Primary Records |
|---|---:|---:|---|
| **`IN_SCOPE`** | **`85`** *(Authoritative)* | `90` *(Proposed)* | `+5` (`CAND-021` from `PROPOSED` via `Q-M22-043`; `CAND-053`, `086`, `087`, `207` from `NEEDS_DECISION`) |
| **`PROPOSED`** | **`72`** *(Authoritative)* | `71` *(Proposed Gate Open)* | `-1` (`CAND-021` moved into `Q-M22-043` promotion proposal; **all `71` others remain `PENDING_MAINTAINER_DECISION`**) |
| **`NEEDS_DECISION`** | **`49`** *(Authoritative)* | `0` *(Proposed)* | Resolved across `Q-M22-001`–`044` (`26` merged + `10` retired + `9` subcomponent + `4` `KEEP_SEPARATE` -> `IN_SCOPE` [`CAND-053`, `086`, `087`, `207`]) |
| **`DEFERRED`** | **`0`** *(Authoritative)* | `0` *(Proposed)* | Zero agent-initiated deferrals (`71` items await Maintainer `IN_SCOPE` vs `DEFERRED` choice) |
| **`OUT_OF_SCOPE`** | **`1`** *(Authoritative)* | `1` *(Locked)* | `CAND-092` `ProductCard` (`DEC-P3-M1-003`; canonical ID `NONE`) |
| **`MERGED_INTO_CANONICAL`** | `0` | `26` *(Proposed)* | Strictly `1:1` targets verified across all `26` records (`0` slash multi-targets) |
| **`RETIRED_PRE_V1_ALIAS`** | `0` | `10` *(Proposed)* | Zero v1 runtime shims exported (`M2231-FND-005`) |
| **`COMPOUND_SUBCOMPONENT`** | `0` | `9` *(Proposed)* | Zero standalone IDs; parent-owned (`EVRA-DOC-180`, `183`) |
| **Total Accounted** | **`207`** | **`207`** | **Sum `90+71+0+0+1+26+10+9 = 207` (`161` active / `162` retained)** |

> **Governance Reminder (Section 5):** The proposed `90`/`71` active cohort (`161`) is an **unratified projection**. Authoritative inventory counts remain `85` `IN_SCOPE` / `72` `PROPOSED` / `49` `NEEDS_DECISION` / `1` `OUT_OF_SCOPE` until Maintainer `Ezhil` approves explicit rulings.
