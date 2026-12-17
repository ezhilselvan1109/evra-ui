# Phase 03 M2.2.1.1 — Scope & Provenance Rules Review (Dimension D)

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-190` |
| **Title** | Phase 03 M2.2.1.1 — Scope & Provenance Rules Review (Dimension D) |
| **Version** | `1.0.0` |
| **Status** | `APPROVED` |
| **Approved Date** | `2026-12-17` |
| **Approved By** | `Ezhil` *(Maintainer — Historical M2.2.1.1 Review Record Ratified `M2.2.1.2`)* |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Independent Technical & Governance Reviewer |
| **Reviewer** | Maintainer (`Ezhil` — Formally Reviewed & Ratified `2026-12-17`) |
| **Purpose** | Independently verify Dimension D (Scope Statuses, Provenance Preservation, Exclusions & Review Finding Rules) on `EVRA-DOC-182` (`04-SCOPE-AND-PROVENANCE-RULES.md`, `L1`–`73`). |
| **Scope** | Validate the 5 scope statuses, M1 `6`/`2`/`42` preservation, component provenance vocabulary, evidence guards, `ProductCard` exclusion, `Q-021` priority decoupling, cross-document provenance parity with `EVRA-DOC-148`/`149`, and Section 11 finding schema. |
| **Related Documents** | [04-SCOPE-AND-PROVENANCE-RULES.md](../04-SCOPE-AND-PROVENANCE-RULES.md), [02-COMPONENT-SPECIFICATION-TEMPLATE.md](../../../01-governance/02-COMPONENT-SPECIFICATION-TEMPLATE.md), [03-COMPONENT-IDENTITY-AND-NAMING-STANDARD.md](../../../01-governance/03-COMPONENT-IDENTITY-AND-NAMING-STANDARD.md), [04-M1-2-Q021-RESOLUTION.md](../../../../phase-m1-2-ratification/04-M1-2-Q021-RESOLUTION.md) |

---

## 1. Dimension D Verification Matrix (`EVRA-DOC-182`)

| Verification Check | Verified Evidence (`EVRA-DOC-182` Lines) | Verdict |
|---|---|---|
| **Five Inventory Scope Statuses** | `L21`–`27`: Defines `IN_SCOPE`, `PROPOSED`, `DEFERRED`, `OUT_OF_SCOPE`, `NEEDS_DECISION`; bars premature IDs for `PROPOSED`/`DEFERRED`/`NEEDS_DECISION` | `PASS` |
| **Preserved M1 Provenance Baseline** | `L33`–`37`: Preserves `6` `SOURCE_DERIVED`, `2` `PROPOSED (Source-Adapted)`, `42` `PROPOSED` categories verbatim (`EVRA-DOC-121`) | `PASS` |
| **Component Provenance Evidence Discipline** | `L42`–`47`: Defines `SOURCE_DERIVED`, `SOURCE_ADAPTED`, `PROPOSED`, `UNRESOLVED`; forbids marking proposed/uninspected items as `SOURCE_DERIVED` and escalates unsupported items to `NEEDS_DECISION` | `PASS` |
| **`ProductCard` Exclusion & `Q-021` Decoupling** | `L51`–`55`: Preserves `ProductCard` (`SRC-003` L576) permanently `OUT_OF_SCOPE`, excludes app business/bridge logic, enforces `DEC-P3-M1-003` (inventory != Wave-1 priority) | `PASS` |
| **Cross-Document Provenance Alignment (`M2.1` vs. `M2.2`)** | `EVRA-DOC-182` (`L42`–`47`) uses `PROPOSED` \| `UNRESOLVED`, whereas approved `EVRA-DOC-148` (`v1.1.0` `L70`) and `EVRA-DOC-149` (`L43`) use `NEW_CANONICAL` without an explicit mapping bridge | **`GAP_FOUND` (`M2211-FND-004`)** |
| **M2.2 Review Finding Schema** | `L59`–`73`: Captures all `9` required fields (`Finding ID`, `Severity` across 5 levels, `Category ID`, `Component ID`, `Description`, `Evidence`, `Impact`, `Recommended resolution`, `Blocking status`) | `PASS` |

---

## 2. Dimension D Finding Record

### `M2211-FND-004` — Missing Inventory-to-Specification Provenance Crosswalk (`PROPOSED` / `UNRESOLVED` vs. `NEW_CANONICAL`)

| Field | Detail |
|---|---|
| **Finding ID** | `M2211-FND-004` |
| **Severity** | `LOW` |
| **Target document** | `EVRA-DOC-182` (`04-SCOPE-AND-PROVENANCE-RULES.md`) |
| **Section reference** | Section `2.2` (`L39`–`48`) |
| **Description** | `EVRA-DOC-182` defines component inventory provenance using `{SOURCE_DERIVED, SOURCE_ADAPTED, PROPOSED, UNRESOLVED}`, whereas approved M2.1 governance (`EVRA-DOC-148` `v1.1.0` `L70` and `EVRA-DOC-149` `L43`) defines component specification provenance using `{SOURCE_DERIVED, SOURCE_ADAPTED, NEW_CANONICAL}`. Neither document states the exact crosswalk rule translating M2.2 inventory provenance into M2.3+ component specification provenance. |
| **Evidence** | `EVRA-DOC-182` `L42`–`47` (`SOURCE_DERIVED`, `SOURCE_ADAPTED`, `PROPOSED`, `UNRESOLVED`) vs. `EVRA-DOC-148` `v1.1.0` `L70` & `EVRA-DOC-149` `L43` (`SOURCE_DERIVED`, `SOURCE_ADAPTED`, `NEW_CANONICAL`). |
| **Impact** | Downstream `M2.2.6`–`M2.3` specification authors and QA validators checking provenance equality between M2.2 inventory records and `EVRA-COMP-NNN` specs may flag `PROPOSED` vs. `NEW_CANONICAL` as a mismatch unless mapped explicitly. |
| **Recommendation** | Add a concise Section `2.3` ("Crosswalk to M2.1 Component Specification Provenance") in `EVRA-DOC-182` establishing: (1) `SOURCE_DERIVED` -> `SOURCE_DERIVED`; (2) `SOURCE_ADAPTED` -> `SOURCE_ADAPTED`; (3) Inventory `PROPOSED` accepted into `IN_SCOPE` -> maps to `NEW_CANONICAL` (with its M2.2 evidence citation) when generating an M2.3+ specification under `EVRA-DOC-148`; and (4) `UNRESOLVED` -> stays `NEEDS_DECISION` and is barred from entering any M2.3+ spec. |
| **Blocking status** | `NON_BLOCKING` *(Condition for `DEC-P3-M2-010` — `ACCEPT_WITH_CONDITIONS`)* |

---

## 3. Dimension D Recommendation

* **Dimension D Assessment:** `PASS_WITH_CONDITIONS` (`0` `CRITICAL`, `0` `HIGH`, `0` `MEDIUM`, `1` `LOW`).
* **Recommendation for `DEC-P3-M2-010`:** **`ACCEPT_WITH_CONDITIONS`** — resolve `M2211-FND-004` cleanly ahead of `M2.2.4` / `M2.2.6` ratification.
