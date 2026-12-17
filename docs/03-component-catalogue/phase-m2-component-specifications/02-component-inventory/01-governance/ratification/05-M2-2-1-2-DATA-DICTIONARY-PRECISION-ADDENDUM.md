# Phase 03 M2.2.1.2 — Data Dictionary Precision & Validation Addendum

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-200` |
| **Title** | Phase 03 M2.2.1.2 — Data Dictionary Precision & Validation Addendum |
| **Version** | `1.0.0` |
| **Status** | `APPROVED` |
| **Approved Date** | `2026-12-17` |
| **Approved By** | `Ezhil` *(Maintainer — `DEC-P3-M2-009` & `M2211-FND-002` Ratified)* |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Software Architect & Data Schema Lead |
| **Reviewer** | Maintainer (`Ezhil` — Approved `2026-12-17`) |
| **Purpose** | Summarize resolved data-type, requiredness, Field `#13` non-component helper separation, and Field `#26` specification-status precision rules codified in `EVRA-DOC-181` (`v1.1.0`) (`M2211-FND-002` / `DEC-P3-M2-009`). |
| **Scope** | All 26 schema columns in `M2.2.2`–`M2.2.7` master and domain inventory deliverables. |
| **Related Documents** | [03-COMPONENT-INVENTORY-DATA-DICTIONARY.md](../03-COMPONENT-INVENTORY-DATA-DICTIONARY.md), [02-CANONICAL-COMPONENT-IDENTIFICATION-METHODOLOGY.md](../02-CANONICAL-COMPONENT-IDENTIFICATION-METHODOLOGY.md), [02-COMPONENT-SPECIFICATION-TEMPLATE.md](../../../01-governance/02-COMPONENT-SPECIFICATION-TEMPLATE.md) |

---

## 1. Schema Completeness & Type Summary (`26`/`26` Fields)

* **Every Field Typed & Scoped (`EVRA-DOC-181` `v1.1.0`):** `20` strictly `Required` fields (conditional rules explicitly bound for pre-`M2.2.4` IDs, `OUT_OF_SCOPE` N/A values, and single-platform exclusions) + `6` explicitly `Optional` fields (`#6`, `#14`, `#15`, `#21`, `#23` [planning-only `PROPOSED`], `#24`) with explicit canonical sentinel defaults (`"None"` / `"NOT_ASSIGNED"`).

---

## 2. Resolved Field-Specific Ambiguities (`M2211-FND-002`)

### 2.1 Field `#13` (`Composition Role`) — Eliminating `Utility` Ambiguity
* Replaced unqualified `"Utility"` with **`Non-Component Helper`** alongside the five structural component roles (`Standalone Component`, `Compound Root`, `Compound Subcomponent`, `Provider`, `Infrastructure Primitive`).
* Pure functions and non-UI helpers in `@evra-ui/core` / `@evra-ui/theme` / `@evra-ui/react/server` carry `Public Component: No`, never receive an `IN_SCOPE` `EVRA-COMP-NNN` ID, and are recorded purely for boundary/exclusion transparency (`EVRA-DOC-181` Sec. `2.1`).

### 2.2 Field `#26` (`Specification Status`) — Inventory Time vs. Authoring Time
* Defined all seven values clearly:
  * **Inventory Time (`M2.2` default):** `NOT_STARTED` — valid solely inside inventory tables prior to creating a component specification file under `EVRA-DOC-148`.
  * **Specification Authoring (`M2.3`–`M2.12`):** `DRAFT`, `IN_REVIEW`, `READY_FOR_REVIEW`, `APPROVED`, `BLOCKED`, `DEFERRED` — strictly aligned with `EVRA-DOC-148` (`v1.1.0`) & `EVRA-DOC-152` and never conflated with Field `#8` (`Scope Status`).
