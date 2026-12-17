# Phase 03 M2.2.1 — Component Scope, Provenance & Finding Rules

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-182` |
| **Title** | Phase 03 M2.2.1 — Component Scope, Provenance & Finding Rules |
| **Version** | `1.1.0` |
| **Status** | `APPROVED` |
| **Approved Date** | `2026-12-17` |
| **Approved By** | `Ezhil` *(Maintainer — `DEC-P3-M2-010` `ACCEPT_WITH_CONDITIONS` -> Conditions Verified Closed `M2.2.1.2`)* |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Software Architect & Governance Auditor |
| **Reviewer** | Maintainer (`Ezhil` — Approved `2026-12-17`) |
| **Purpose** | Define authoritative `Scope Status` definitions, component provenance rules preserving M1 history (`6`/`2`/`42`), formal inventory-to-specification provenance crosswalk (`EVRA-DOC-148`), permanent exclusions (`ProductCard`), heavy-widget priority decoupling (`Q-021`), and the M2.2 review-finding schema. |
| **Scope** | Applies across all candidate evaluations, ownership reviews, domain inventories, and validation reports during `M2.2.2`–`M2.2.7`. |
| **Related Documents** | [02-CANONICAL-COMPONENT-IDENTIFICATION-METHODOLOGY.md](./02-CANONICAL-COMPONENT-IDENTIFICATION-METHODOLOGY.md), [03-COMPONENT-INVENTORY-DATA-DICTIONARY.md](./03-COMPONENT-INVENTORY-DATA-DICTIONARY.md), [04-M1-2-Q021-RESOLUTION.md](../../../phase-m1-2-ratification/04-M1-2-Q021-RESOLUTION.md), [08-PROJECT-BOUNDARIES.md](../../../../00-overview/08-PROJECT-BOUNDARIES.md), [07-M2-2-1-2-PROVENANCE-CROSSWALK.md](./ratification/07-M2-2-1-2-PROVENANCE-CROSSWALK.md) |

---

## 1. Inventory Scope Status Rules (`Field #8`)

| Scope Status | Meaning & Criteria | `EVRA-COMP-NNN` ID & Spec Eligibility |
|---|---|---|
| **`IN_SCOPE`** | Boundary-verified canonical library component belonging unambiguously to EVRA UI's domain-agnostic component system | Receives canonical ID at `M2.2.4`; eligible for `M2.3`–`M2.10` specs |
| **`PROPOSED`** | Plausible component candidate supported by architecture/requirements needing Maintainer inventory confirmation before becoming `IN_SCOPE` | Listed separately in candidate/domain review tables; **never counted in `IN_SCOPE` total or assigned `EVRA-COMP-NNN` prematurely** |
| **`DEFERRED`** | Valid library concept intentionally postponed beyond current initial specification scope by Maintainer ruling (`DEC-P3-M1-003` / future scoping) | Retains category ownership note without inflating `IN_SCOPE` count |
| **`OUT_OF_SCOPE`** | Violates library boundaries (`EVRA-DOC-009`), duplicates an app concern, or explicitly excluded by Maintainer decision (`ProductCard` `SRC-003` L576) | **Permanent exclusion (`NONE` ID); never eligible for `EVRA-COMP-NNN`** |
| **`NEEDS_DECISION`** | Insufficient source evidence, multi-category ownership collision, or architectural ambiguity unresolved without Maintainer adjudication | **Halts ID assignment** for that candidate until Maintainer rules |

---

## 2. Provenance Classification & Truthfulness Rules (`Field #22`)

### 2.1 Preserved M1 Taxonomy Provenance Baseline
The ratified 50-category M1 baseline remains immutable (`EVRA-DOC-121`, `DEC-P3-M1-001`):
* **`6`** `SOURCE_DERIVED` categories (`CAT-003`, `CAT-021`, `CAT-023`, `CAT-036`, `CAT-037`, `CAT-044`).
* **`2`** `PROPOSED (Source-Adapted)` categories (`CAT-010`, `CAT-045`).
* **`42`** `PROPOSED` categories.

### 2.2 Per-Component Provenance Labels
Every component entry receives strictly one provenance tag backed by cited evidence:

| Provenance Tag | Exact Qualification Criteria | Prohibited Usage |
|---|---|---|
| **`SOURCE_DERIVED`** | Directly named in inspected `SRC-003` (`41` tracked symbols in `EVRA-DOC-130`) or verbatim `SRC-002` text | **Never** apply to inferred companions (`SplitButton`, `StatCard`) or uninspected source files |
| **`SOURCE_ADAPTED`** | Normalized/disambiguated from an ambiguous `SRC-003` label (e.g., `L571` `Navigation` -> `CalendarHeaderControls`, `L110` `DOM Utilities` -> `Portal`) | **Never** rewrite history to conceal source adaptation |
| **`PROPOSED`** | Justified from approved M1 category definitions, Phase 01 requirements (`EVRA-DOC-027`), or Phase 02 architecture (`EVRA-ADR-001`–`011`) | Must cite concrete Phase 01/02/M1 evidence, not bare invention |
| **`UNRESOLVED`** | Provenance claim lacks verified source/architecture trace | Must escalate via `Scope Status: NEEDS_DECISION` |

### 2.3 Formal Inventory-to-Specification Provenance Crosswalk (`M2211-FND-004`, `EVRA-DOC-148` `v1.1.0`)

Verified exact provenance enumeration in `EVRA-DOC-148` (`v1.1.0` `L70`): `SOURCE_DERIVED` \| `SOURCE_ADAPTED` \| `NEW_CANONICAL` *(with citation)*.

* **Non-Inheritance Rule:** Approved M1 category provenance (`6` / `2` / `42`) is **never** automatically inherited by individual candidate components. Every component's provenance must be independently justified from source symbols, architecture contracts, or requirements.
* **Crosswalk Rules:**

| M2.2 Inventory Provenance | Mapped M2.1 Specification Provenance (`EVRA-DOC-148` `L70`) | Binding Transition & Evidence Conditions |
|---|---|---|
| **`PROPOSED`** | **`NEW_CANONICAL`** *(where accepted as `IN_SCOPE`)* | Applies once the proposed candidate passes `M2.2.3` boundary review and Maintainer acceptance into `M2.3`+ specifications; must preserve M2.2 rationale citation |
| **`UNRESOLVED`** | **No automatic mapping** | Retains `Scope Status: NEEDS_DECISION`; strictly barred from `M2.2.4` ID allocation and `M2.3`+ specs until inspected evidence and Maintainer decision resolve provenance |
| **`SOURCE_DERIVED`** | **`SOURCE_DERIVED`** | Maps solely where the individual component symbol is directly supported by inspected `SRC-002` / `SRC-003` source evidence (`EVRA-DOC-130`) |
| **`SOURCE_ADAPTED`** | **`SOURCE_ADAPTED`** | Maps directly to `EVRA-DOC-148`'s verified `SOURCE_ADAPTED` value where disambiguated from an inspected source concept (preserving original source line citations) |

---

## 3. Binding Exclusions & Decoupling (`Q-021` / `DEC-P3-M1-003`)

1. **`ProductCard` (`SRC-003` L576):** Permanently **`OUT_OF_SCOPE`** (`EVRA-DOC-009`, `EVRA-DOC-143`). Must never receive an `EVRA-COMP-NNN` ID.
2. **Domain-Agnostic Library Boundary:** App business logic, API fetchers, auth flows, e-commerce carts, routing engines, and proprietary OS native bridges (`CON-008`) stay **`OUT_OF_SCOPE`**.
3. **Heavy-Widget Priority Decoupling (`DEC-P3-M1-003`):** Inventory inclusion of complex categories (`DataTable`, `Data Visualization`, `EventCalendar`, `FileUpload`, `RichText`, `SplitPane`, `CommandPalette`, `SortableList`, `QueryBuilder`, `Tour`) establishes architectural cataloging only — **never** implies Wave-1 implementation priority or release commitment. Any optional `Wave Classification` column must carry **`PROPOSED`**.

---

## 4. M2.2 Review Finding Schema (Prompt Section 11)

Any boundary discrepancy, ownership conflict, ADR mismatch, or evidence gap uncovered during `M2.2.2`–`M2.2.7` **must** be logged cleanly using all `9` required fields (never silently resolved):

| Field | Format / Allowed Values |
|---|---|
| `Finding ID` | `M22-FND-NNN` |
| `Severity` | `CRITICAL` \| `HIGH` \| `MEDIUM` \| `LOW` \| `INFORMATIONAL` |
| `Category ID` | Affected `CAT-001`–`CAT-050` |
| `Component ID` | Assigned `EVRA-COMP-NNN` *(or `CANDIDATE / UNASSIGNED` prior to `M2.2.4`)* |
| `Description` | Clear technical statement of conflict or gap |
| `Evidence` | Exact `EVRA-DOC-XXX` / line references inspected |
| `Impact` | Effect on ownership, packaging (`ADR-001`), API, or traceability |
| `Recommended resolution` | Actionable Maintainer-reviewable fix (`NEEDS_DECISION` if boundary unclear) |
| `Blocking status` | `BLOCKING` *(blocks M2.2 approval if `CRITICAL`/`HIGH`/`MEDIUM`)* \| `NON_BLOCKING` |
