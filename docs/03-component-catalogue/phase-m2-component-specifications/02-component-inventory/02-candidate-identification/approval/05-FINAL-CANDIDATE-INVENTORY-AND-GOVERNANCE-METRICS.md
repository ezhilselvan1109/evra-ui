# Phase 03 M2.2.2.4 — Final Candidate Inventory & Governance Metrics

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-252` |
| **Title** | Phase 03 M2.2.2.4 — Final Candidate Inventory & Governance Metrics |
| **Version** | `1.0.0` |
| **Status** | `APPROVED` |
| **Approved Date** | `2026-12-17` |
| **Approved By** | `Ezhil` *(Maintainer — `DEC-P3-M2-012` `APPROVE_M2_2_2`)* |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Software Architect & Independent Inventory Auditor |
| **Reviewer** | Maintainer (`Ezhil` — Approved `2026-12-17`) |
| **Purpose** | Provide independently recalculated candidate inventory and governance metrics computed directly from `EVRA-DOC-207`–`214` and `EVRA-DOC-217` at live `HEAD` `b0d0d1bb` for Maintainer approval verification. |
| **Scope** | Full programmatic recalculation across all `50` taxonomy categories (`CAT-001`–`050`), `207` candidate records (`CAND-001`–`207`), `44` questions (`Q-M22-001`–`044`), and `11` collision findings (`M22-FND-001`–`011`). |
| **Related Documents** | [12-CANDIDATE-SCOPE-AND-PROVENANCE-ASSESSMENT.md](../12-CANDIDATE-SCOPE-AND-PROVENANCE-ASSESSMENT.md), [13-UNRESOLVED-QUESTIONS-AND-OWNERSHIP-REGISTER.md](../13-UNRESOLVED-QUESTIONS-AND-OWNERSHIP-REGISTER.md), [06-CROSS-DOCUMENT-CONSISTENCY-AND-METADATA-AUDIT.md](../final-review/06-CROSS-DOCUMENT-CONSISTENCY-AND-METADATA-AUDIT.md) |

---

## 1. Live Recalculated Candidate Inventory & Governance Metrics

Verified directly against committed `EVRA-DOC-207`–`214` and `EVRA-DOC-217` at `b0d0d1bb` via `independent_m2223_verify.py` and `audit_m2224_qa.py`:

| Metric Category | Metric | Expected Baseline | Live Recalculated (`b0d0d1bb`) | Exact Match? |
|---|---|---:|---:|---|
| **Taxonomy** | Taxonomy categories covered (`CAT-001`–`050`) | `50` | `50` | Yes |
| **Candidates** | Candidate records (`CAND-001`–`CAND-207`) | `207` | `207` | Yes |
| **Scope** | `IN_SCOPE` | `85` | `85` | Yes |
| **Scope** | `PROPOSED` | `72` | `72` | Yes |
| **Scope** | `NEEDS_DECISION` | `49` | `49` | Yes |
| **Scope** | `DEFERRED` | `0` | `0` | Yes |
| **Scope** | `OUT_OF_SCOPE` (`CAND-092` `ProductCard`) | `1` | `1` | Yes |
| **Public Eligibility** | `Yes` / `Proposed` / `No` | `85` / `121` / `1` | `85` / `121` / `1` | Yes |
| **Provenance** | `SOURCE_DERIVED` | `39` | `39` | Yes |
| **Provenance** | `SOURCE_ADAPTED` (`Portal`, `CalendarHeaderControls`) | `2` | `2` | Yes |
| **Provenance** | `PROPOSED` | `166` | `166` | Yes |
| **Provenance** | `UNRESOLVED` | `0` | `0` | Yes |
| **Architecture (`ADR-003`)** | `STYLED_ONLY` | `54` | `54` | Yes |
| **Architecture (`ADR-003`)** | `STYLED_WITH_BASIC_BEHAVIOR` | `39` | `39` | Yes |
| **Architecture (`ADR-003`)** | `HEADLESS_AND_STYLED` | `113` | `113` | Yes |
| **Architecture (`ADR-003`)** | `N/A` (`CAND-092` `ProductCard`) | `1` | `1` | Yes |
| **Platform (`EVRA-DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` | `176` | `176` | Yes |
| **Platform (`EVRA-DOC-151`)** | `WEB_PRIMARY_NATIVE_ADAPTED` | `25` | `25` | Yes |
| **Platform (`EVRA-DOC-151`)** | `WEB_ONLY` | `5` | `5` | Yes |
| **Platform (`EVRA-DOC-151`)** | `NATIVE_ONLY` | `0` | `0` | Yes |
| **Platform (`EVRA-DOC-151`)** | `N/A` (`CAND-092` `ProductCard`) | `1` | `1` | Yes |
| **Open Workload** | Open questions (`Q-M22-001`–`044`) | `44` | `44` | Yes |
| **Open Workload** | Collision findings (`M22-FND-001`–`011`) | `11` | `11` | Yes |
| **ID Allocation** | Canonical `EVRA-COMP-NNN` IDs allocated | `0` | `0` | Yes |

---

## 2. Safeguard Confirmations

1. **`CAND-001`–`CAND-207` Identity Safeguard:** Sequential, unique names and slugs preserved (`0` silently merged, deleted, or renumbered).
2. **`CAND-092` `ProductCard` Exclusion:** Remains `Scope Status: OUT_OF_SCOPE`, `Component ID: NONE`, `Architecture Classification: N/A`, `Platform Coverage: N/A`, `Public Component: No`.
3. **Canonical Component ID Reservation:** All remaining `206` candidate records (`CAND-001`–`091`, `CAND-093`–`207`) retain `Component ID: UNASSIGNED`.
4. **M2.2.3 Queue Integrity:** All `44` questions (`Q-M22-001`–`044`) and all `11` collision findings (`M22-FND-001`–`011`) remain open and un-adjudicated for `M2.2.3`.
5. **Accepted ADR Immutability:** All `11` accepted ADRs (`EVRA-ADR-001`–`011`) retain `Status: ACCEPTED` with `0` edits.
6. **Non-Finding Planning Note (`CAND-097` `Table`):** `CAND-097` (`CAT-021`) retains its non-binding Field `#23` tag `PROPOSED (Wave 1)` (decoupled from heavy `DataTable` `CAND-098` `PROPOSED (Wave 3 - Q-021)`); Maintainer confirms release sequencing during later planning.
