# Phase 02.8 Decision Register Reconciliation & Historical Status Separation

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-115` |
| **Title** | Phase 02.8 Decision Register Reconciliation & Historical Status Separation |
| **Version** | `1.0.0` |
| **Status** | `APPROVED` |
| **Approved Date** | `2026-12-17` |
| **Approved By** | `Ezhil` *(Maintainer)* |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Documentation Governance & Audit Lead |
| **Reviewer** | Maintainer (`Ezhil` — Approved `2026-12-17`) |
| **Purpose** | Document exact reconciliation of [37-ADR-MAINTAINER-DECISION-REGISTER.md](../37-ADR-MAINTAINER-DECISION-REGISTER.md) and authoritative Phase 02 architecture documents (`EVRA-DOC-037`–`062`) to `ACCEPTED` / `APPROVED`, while preserving historical review/audit snapshots intact. |
| **Scope** | Separates live authoritative specifications (`01-`–`26-`, `37-`, `adr/ADR-001`–`011`) from immutable historical audit/review packages (`27-`–`36-` excluding live `30-` `ARSK` summary row, plus `38-`–`76-`) and downstream execution gates. |
| **Source References** | [37-ADR-MAINTAINER-DECISION-REGISTER.md](../37-ADR-MAINTAINER-DECISION-REGISTER.md) (`v1.5.0`, `APPROVED`); Phase 02.5.7 findings [EVRA-DOC-111](../phase-02-5-7/75-PHASE-02-5-7-FINDINGS-AND-DECISION-RECOMMENDATIONS.md). |
| **Related ADRs** | `EVRA-ADR-001` through `EVRA-ADR-011` (`11`/`11` `ACCEPTED`). |
| **Related Documents** | [PHASE-02-8-FORMAL-ADR-DECISION-RECORD.md](./PHASE-02-8-FORMAL-ADR-DECISION-RECORD.md), [PHASE-02-8-PHASE-02-APPROVAL-ASSESSMENT.md](./PHASE-02-8-PHASE-02-APPROVAL-ASSESSMENT.md), [25-PHASE-02-COMPLETION-AND-REVIEW-REPORT.md](../25-PHASE-02-COMPLETION-AND-REVIEW-REPORT.md). |
| **Related Requirements** | `Q-001`–`Q-021` open-question reconciliation (`EVRA-DOC-073` Sec. 4). |
| **Decisions and Unresolved Assumptions** | Zero historical review findings or pre-acceptance `PROPOSED` snapshots inside Phases 02.1–02.5.7 reports were rewritten; Phase 01 `20` `PROPOSED` requirements stay `PROPOSED`. |
| **Traceability** | Authoritative doc status sweep (`01-`–`26-`, `30-` live row, `37-`, `ADR-002/005/009/011`) verified with zero stray active ADR `PROPOSED` references. |
| **Review Requirements** | Confirmed in [PHASE-02-8-QUALITY-ASSURANCE-REPORT.md](./PHASE-02-8-QUALITY-ASSURANCE-REPORT.md). |

---

## 1. Status Separation Governance Matrix (`4` Distinct States)

| Layer / Scope | Meaning | Modified in Phase 02.8? | Authoritative Examples |
|---|---|---|---|
| **1. Current Authoritative ADR Status** | Live technical architecture rulings | Updated `ADR-002/005/009/011` -> **`ACCEPTED`** (versions `1.4.1`/`1.5.0` untouched) | `EVRA-ADR-001`–`011` (`11` `ACCEPTED`) |
| **2. Authoritative Phase 02 Spec Suite** | Baseline technical design docs | Updated `01-`–`26-` & `37-` -> **`APPROVED`** (`2026-12-17`, `Ezhil`); stale ADR `PROPOSED` labels cleared | `EVRA-DOC-037`–`062`, `EVRA-DOC-073`, `EVRA-DOC-113`–`119` |
| **3. Historical Audit / Review Records** | Point-in-time evidence snapshots | **Preserved** at historical `IN_REVIEW` & point-in-time `PROPOSED` history | `27-`–`36-` (excl. live `30-` `ARSK` row), `38-`–`76-` (`Phase 02.4`–`02.5.7`) |
| **4. Runtime & Requirement Verification** | Executable CI / benchmark proof | **Preserved** untouched (`NONE`, `UNVERIFIED`, `TEST_PENDING`, `TARGET_PENDING`, Phase 01 `PROPOSED`/`DEFERRED`) | `SMK-01`–`12`, `DVG-001`–`008`, `8` `TARGET_PENDING` metrics, `20` Phase 01 `PROPOSED` reqs |

## 2. Decision Register Reconciliation Summary (`EVRA-DOC-073`)
* Updated [37-ADR-MAINTAINER-DECISION-REGISTER.md](../37-ADR-MAINTAINER-DECISION-REGISTER.md) to `v1.5.0` (`Status: APPROVED`, `Updated Date: 2026-12-17`).
* Replaced `REVISE` / `PROPOSED` rulings on `EVRA-ADR-002` (`1.4.1`), `005` (`1.5.0`), `009` (`1.5.0`), and `011` (`1.5.0`) in Section 2 & Briefs `02`/`05`/`09`/`11` with explicit **`ACCEPT`** (`2026-12-17`, `Ezhil`), recording `EVRA-DOC-105`–`112`, `P257-FND-001`–`004` (`LOW`), and retained verification gates while appending `2026-12-17 (Phase 02.8)` to Section 3 Decision History Log without erasing prior history rows.
* Reconciled `Q-001`, `Q-004`, `Q-009`, `Q-010`–`Q-016` in Section 4 to `DESIGN_ACCEPTED_PENDING_EXECUTION` (`Q-005`/`008`/`018`/`021` deferred untouched).
