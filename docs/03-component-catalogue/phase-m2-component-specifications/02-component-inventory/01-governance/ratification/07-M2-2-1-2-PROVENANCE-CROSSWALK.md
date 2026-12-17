# Phase 03 M2.2.1.2 — Inventory-to-Specification Provenance Crosswalk

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-202` |
| **Title** | Phase 03 M2.2.1.2 — Inventory-to-Specification Provenance Crosswalk |
| **Version** | `1.0.0` |
| **Status** | `APPROVED` |
| **Approved Date** | `2026-12-17` |
| **Approved By** | `Ezhil` *(Maintainer — `DEC-P3-M2-010` & `M2211-FND-004` Ratified)* |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Software Architect & Governance Auditor |
| **Reviewer** | Maintainer (`Ezhil` — Approved `2026-12-17`) |
| **Purpose** | Provide the formal provenance crosswalk connecting M2.2 inventory provenance values (`EVRA-DOC-182` `v1.1.0`) cleanly to M2.1 component specification template values (`EVRA-DOC-148` `v1.1.0` `L70`) (`M2211-FND-004` / `DEC-P3-M2-010`). |
| **Scope** | Applies across `M2.2.2`–`M2.2.7` provenance checks and `M2.3`–`M2.10` component specification headers. |
| **Related Documents** | [04-SCOPE-AND-PROVENANCE-RULES.md](../04-SCOPE-AND-PROVENANCE-RULES.md), [02-COMPONENT-SPECIFICATION-TEMPLATE.md](../../../01-governance/02-COMPONENT-SPECIFICATION-TEMPLATE.md), [02-50-CATEGORY-MASTER-CATALOGUE.md](../../../../02-50-CATEGORY-MASTER-CATALOGUE.md) |

---

## 1. Verified `EVRA-DOC-148` Specification Provenance Enumeration

Direct inspection of `EVRA-DOC-148` (`v1.1.0` `L70`) confirms the authoritative component specification provenance set:
* `SOURCE_DERIVED`
* `SOURCE_ADAPTED`
* `NEW_CANONICAL` *(accompanied by explicit source/architecture/requirement citation)*

*(Zero M2.1 provenance values were renamed or added.)*

---

## 2. Formal Crosswalk Table (`EVRA-DOC-182` `v1.1.0` Sec. `2.3`)

| M2.2 Inventory Provenance (`EVRA-DOC-182`) | M2.1 Specification Provenance (`EVRA-DOC-148` `L70`) | Governing Evidence & Scope Rule |
|---|---|---|
| **`PROPOSED`** | **`NEW_CANONICAL`** *(where accepted as `IN_SCOPE`)* | Applies once candidate clears `M2.2.3` boundary review & Maintainer acceptance; spec carries M2.2 justification citation |
| **`UNRESOLVED`** | **No automatic mapping** | Retains `Scope Status: NEEDS_DECISION`; barred from `M2.2.4` ID allocation and `M2.3`+ specification creation until resolved |
| **`SOURCE_DERIVED`** | **`SOURCE_DERIVED`** | Permitted solely where the individual component symbol is backed directly by inspected `SRC-002` / `SRC-003` source evidence (`EVRA-DOC-130`) |
| **`SOURCE_ADAPTED`** | **`SOURCE_ADAPTED`** | Maps directly to `EVRA-DOC-148` `SOURCE_ADAPTED` for disambiguated source concepts with explicit source line references |

---

## 3. Non-Inheritance Invariant

Approved M1 category provenance (`6` `SOURCE_DERIVED`, `2` `PROPOSED (Source-Adapted)`, `42` `PROPOSED` across `CAT-001`–`050`) **is never automatically inherited** by components assigned inside that category. Every component entry must justify its provenance independently.
