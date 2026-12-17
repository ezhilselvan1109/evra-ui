# Phase 03 M2.1.1 — Component Identity, Naming & Versioning Review (Dimension C)

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-158` |
| **Title** | Phase 03 M2.1.1 — Component Identity, Naming & Versioning Review (Dimension C) |
| **Version** | `1.0.0` |
| **Status** | `APPROVED` |
| **Approved Date** | `2026-12-17` |
| **Approved By** | `Ezhil` *(Maintainer — Historical Independent Review Record Ratified `M2.1.2`)* |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Independent Technical & Governance Reviewer |
| **Reviewer** | Maintainer (`Ezhil` — Formally Reviewed & Ratified `2026-12-17`) |
| **Purpose** | Independently verify Dimension C (Component Identity and Naming Standard) on `EVRA-DOC-149` (`03-COMPONENT-IDENTITY-AND-NAMING-STANDARD.md`, lines `1`–`70`). |
| **Scope** | Validate `EVRA-COMP-NNN` ID format, `EVRA-DOC-XXX` pairing, canonical category ownership rules, provenance tracking (`SOURCE_DERIVED`, `PROPOSED (Source-Adapted)`, `PROPOSED`), public PascalCase / kebab-case naming rules, package placement rules, and **specification versioning & component renaming governance**. |
| **Related Documents** | [03-COMPONENT-IDENTITY-AND-NAMING-STANDARD.md](../03-COMPONENT-IDENTITY-AND-NAMING-STANDARD.md), [11-COMPONENT-CATEGORY-OWNERSHIP-MATRIX.md](../../../11-COMPONENT-CATEGORY-OWNERSHIP-MATRIX.md), [ADR-001-monorepo-package-naming-and-topology.md](../../../../02-architecture/adr/ADR-001-monorepo-package-naming-and-topology.md), [ADR-009-build-distribution-esm-cjs-and-package-exports.md](../../../../02-architecture/adr/ADR-009-build-distribution-esm-cjs-and-package-exports.md) |

---

## 1. Dimension C Verification Matrix

| Rule Area | Expected Standard | Verified Evidence in `EVRA-DOC-149` (`L20`–`70`) | Verdict |
|---|---|---|---|
| **`EVRA-COMP-NNN` ID Format** | Unique 3-digit zero-padded immutable ID paired with `EVRA-DOC-XXX` | Sec. 1 (`L22`–`29`): mandates `EVRA-COMP-NNN` (`001`+) immutable assignment in M2.2, zero reuse, and paired `EVRA-DOC-XXX`. | `PASS` |
| **Single Canonical Ownership** | One primary `CAT-001`–`050` owner per component; composition cross-referenced | Sec. 1 (`L26`–`29`) and `EVRA-DOC-130` alignment (`Calendar -> CAT-036`, `DatePicker -> CAT-012`, `Table -> CAT-021`, `Popover -> CAT-028`, `ThemeProvider -> CAT-044`, `FocusScope -> CAT-046`). | `PASS` |
| **Provenance Tracking** | Preserve M1 provenance labels (`6`/`2`/`42`) & forbid invention | Sec. 2 (`L32`–`38`): enforces preserving `[SOURCE_DERIVED]`, `[PROPOSED (Source-Adapted)]`, `[PROPOSED]` and forbids unverified runtime claims. | `PASS` |
| **Public Component Naming** | `PascalCase` JSX (`Button`), dot subcomponents (`Dialog.Title`), `use*` hooks | Sec. 3 (`L42`–`49`): covers `PascalCase` JSX, dot-notation subcomponents, `use<ComponentName>` hooks, `kebab-case` `<component>.md` / CSS Modules / subpath exports, and explicit platform disambiguation (`Native` suffix forbidden on shared imports). | `PASS` |
| **Package Export Mapping** | Exact alignment with `EVRA-ADR-001` & `EVRA-ADR-009` | Sec. 4 (`L53`–`61`): maps `@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/react`, `@evra-ui/react/server`, `@evra-ui/native`, `@evra-ui/native/headless`, and `@evra-ui/icons` (`./native`) faithfully to `ADR-001` / `ADR-009`. | `PASS` |
| **Spec Versioning & Renaming Rules** | Explicit specification SemVer rules & post-assignment renaming / deprecation / split-merge governance | **Not defined anywhere in `EVRA-DOC-149` (`L1`–`70`)!** See `M211-FND-001` below. | **`GAP_FOUND` (`M211-FND-001`)** |

---

## 2. Detailed Finding Analysis (`M211-FND-001`)

### `M211-FND-001` — Missing Specification Versioning (`SemVer`) and Component Renaming / Deprecation Governance

| Field | Detail |
|---|---|
| **Finding ID** | `M211-FND-001` |
| **Severity** | `MEDIUM` |
| **Document ID** | `EVRA-DOC-149` (`03-COMPONENT-IDENTITY-AND-NAMING-STANDARD.md`) |
| **Section reference** | `EVRA-DOC-149` (`L1`–`70`, specifically missing after Section 4 `L53`–`70`) |
| **Description** | `EVRA-DOC-149` defines `EVRA-COMP-NNN` immutability (`L24`–`25`), canonical category ownership, provenance preservation, and naming conventions (`PascalCase` / `kebab-case`), and `EVRA-DOC-148` includes a `Specification Version` field (`L45`). However, `EVRA-DOC-149` omits rules governing: (1) **specification SemVer increments** (`MAJOR` breaking prop/state contract changes, `MINOR` backward-compatible additions, `PATCH` editorial/test-clarification fixes); and (2) **post-assignment component renaming, split/merge, or deprecation** once an `EVRA-COMP-NNN` identifier is assigned in M2.2 (e.g., whether renaming updates the existing `EVRA-COMP-NNN` display name with a deprecation/alias trail vs. deprecating and issuing a new `EVRA-COMP-NNN`, how `kebab-case` subpath exports deprecate, and how `RETIRED`/`DEPRECATED` specs are archived without ID reuse). |
| **Evidence** | Full inspection of `EVRA-DOC-149` (`L1`–`70`): Document contains `1. Component Identity Schema` (`L21`), `2. Taxonomy Provenance Rules` (`L31`), `3. Naming Conventions` (`L41`), and `4. Package Placement Mapping` (`L51`), ending at `L70` with **zero rules** for spec `SemVer` semantics, component rename handling, spec splitting/merging across waves, or deprecation/alias traceability. |
| **Impact** | During `M2.2`–`M2.12` (when ~100+ components are inventoried and authored across eight waves), naming refinements (e.g., splitting a compound widget or normalizing `SnackBar` vs. `Toast` / `Drawer` vs. `Sheet`) or post-wave contract revisions will lack uniform versioning and rename governance, creating traceability ambiguity between M2.2 inventory (`EVRA-COMP-NNN`), later wave specs, and M2.10/M2.11 audits. |
| **Required correction or recommendation** | Add **Section 5 ("Specification Versioning, Renaming & Deprecation Governance")** to `EVRA-DOC-149` defining: (a) Spec SemVer policy (`0.1.0` draft -> `1.0.0` at Maintainer approval; `PATCH`/`MINOR`/`MAJOR` triggers aligned with `EVRA-DOC-008`); (b) Component rename / split / merge rules preserving `EVRA-COMP-NNN` ID permanence (`EVRA-COMP-NNN` is never reassigned if deprecated; split components receive fresh `EVRA-COMP-NNN` IDs referencing parent provenance); and (c) Mandatory `Replaced By` / `Deprecated Alias` metadata note and M2.10/M2.11 traceability sync requirement. |
| **Blocking status** | `NON_BLOCKING` *(Condition for `DEC-P3-M2-003` — `ACCEPT_WITH_CONDITIONS`)* |

---

## 3. Dimension C Recommendation

* **Overall Dimension C Assessment:** `CONDITIONAL_PASS` (`0` `CRITICAL`, `0` `HIGH`, `1` `MEDIUM`, `0` `LOW`).
* **Recommendation for `DEC-P3-M2-003`:** Recommend **`ACCEPT_WITH_CONDITIONS`** — accept `EVRA-DOC-149`'s identity, ownership, naming, and package placement standards, conditioned on adding Section 5 (Spec Versioning, Renaming & Deprecation Governance per `M211-FND-001`) prior to or alongside M2.2 inventory publication.
