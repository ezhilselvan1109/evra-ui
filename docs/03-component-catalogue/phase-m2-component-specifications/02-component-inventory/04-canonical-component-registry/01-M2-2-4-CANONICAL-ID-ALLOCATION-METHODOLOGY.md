# Phase 03 M2.2.4 — Canonical ID Allocation Methodology

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-353` |
| **Title** | Phase 03 M2.2.4 — Canonical ID Allocation Methodology |
| **Version** | `1.0.0` |
| **Status** | `APPROVED` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Approved Date** | `2026-12-17` |
| **Approved By** | `Ezhil` *(Maintainer — `DEC-P3-M2-016` `AUTHORIZE_M2_2_4`)* |
| **Owner** | Principal Software Architect & API Naming Lead |
| **Reviewer** | `Ezhil` *(Maintainer)* |
| **Approval Status** | `APPROVED` |
| **Source References** | `EVRA-DOC-183`, `EVRA-DOC-349` (`d0d0914ec7943daf1a26cc1faffd7a33599d4230`) |
| **Related Documents** | [03-M2-2-4-CANONICAL-ALLOCATION-REGISTER.md](./03-M2-2-4-CANONICAL-ALLOCATION-REGISTER.md), [04-M2-2-4-CANONICAL-COMPONENT-REGISTRY.md](./04-M2-2-4-CANONICAL-COMPONENT-REGISTRY.md) |
| **Scope** | Establishes deterministic ordering and immutability rules governing `EVRA-COMP-001`–`EVRA-COMP-155`. |
| **Purpose** | Satisfy EVRA-DOC-183 and Section 8.1–8.3. |

## Change History

| Version | Date | Author | Summary of Change | Approval Status |
|---|---|---|---|---|
| `1.0.0` | `2026-12-17` | Principal Software Architect & API Naming Lead | Executed M2.2.4 canonical component ID allocation (`EVRA-COMP-001`–`EVRA-COMP-155`) atop approved baseline `d0d0914ec7943daf1a26cc1faffd7a33599d4230`. | `APPROVED` |

---

## 1. Deterministic Allocation Order & Exclusions (`EVRA-DOC-183`)

1. **Sequential Order:** `EVRA-COMP-001` through `EVRA-COMP-155` allocated deterministically across `CAT-001` -> `CAT-050`, ordered by candidate order within each category. Never derived mechanically from `CAND-NNN` or `CAT-NNN`.
2. **Strict Exclusions (`0` IDs Allocated):** `26` `MERGED_INTO_CANONICAL` aliases, `10` `RETIRED_PRE_V1_ALIAS` synonyms, `9` `COMPOUND_SUBCOMPONENT` parts, `6` `DEFERRED` post-v1 suites, and `1` `OUT_OF_SCOPE` (`CAND-092 ProductCard`) receive **zero** canonical IDs (`NONE`).
3. **Immutability & Non-Reuse:** Published IDs are permanently bound to their canonical component identity (`EVRA-DOC-183` Sec. 4).
