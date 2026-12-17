# Phase 03 M2.2.1 — Component Inventory Data Dictionary (`26` Mandatory Fields)

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-181` |
| **Title** | Phase 03 M2.2.1 — Component Inventory Data Dictionary (`26` Mandatory Fields) |
| **Version** | `1.1.0` |
| **Status** | `APPROVED` |
| **Approved Date** | `2026-12-17` |
| **Approved By** | `Ezhil` *(Maintainer — `DEC-P3-M2-009` `ACCEPT_WITH_CONDITIONS` -> Conditions Verified Closed `M2.2.1.2`)* |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Software Architect & Data Schema Lead |
| **Reviewer** | Maintainer (`Ezhil` — Approved `2026-12-17`) |
| **Purpose** | Define the exact 26-field schema—including explicit data types, requiredness rules, allowed enumerations, field `#13`/`#26` precision boundaries, cross-field constraints, and baseline guards—required for every component inventory record in M2.2. |
| **Scope** | All master, domain, and validation inventory tables created during `M2.2.2`–`M2.2.7`; creates no live component records during `M2.2.1`. |
| **Related Documents** | [01-M2-2-INVENTORY-GOVERNANCE-OVERVIEW.md](./01-M2-2-INVENTORY-GOVERNANCE-OVERVIEW.md), [02-COMPONENT-SPECIFICATION-TEMPLATE.md](../../01-governance/02-COMPONENT-SPECIFICATION-TEMPLATE.md), [04-ARCHITECTURE-CLASSIFICATION-STANDARD.md](../../01-governance/04-ARCHITECTURE-CLASSIFICATION-STANDARD.md), [05-PLATFORM-COVERAGE-STANDARD.md](../../01-governance/05-PLATFORM-COVERAGE-STANDARD.md), [05-M2-2-1-2-DATA-DICTIONARY-PRECISION-ADDENDUM.md](./ratification/05-M2-2-1-2-DATA-DICTIONARY-PRECISION-ADDENDUM.md) |

---

## 1. Mandatory 26-Field Inventory Schema (`M2211-FND-002` Reconciled)

Every canonical component entry in M2.2 (`02-master-inventory/` and `03-domain-inventories/`) **must** supply all `26` fields with explicit data types, requiredness constraints, and zero conflation between scope status, specification workflow status, and implementation waves:

| # | Field Name | Data Type | Required / Optional | Allowed Values & Format | Invariant & Cross-Field Validation Rules |
|---:|---|---|---|---|---|
| **1** | `Component ID` | `string` (`EVRA-COMP-NNN` pattern / `enum`) | `Required` *(Conditional value pre-`M2.2.4`)* | `EVRA-COMP-NNN` \| `UNASSIGNED` *(until `M2.2.4`)* \| `NONE` *(if `OUT_OF_SCOPE`)* | Globally unique for all `IN_SCOPE` components; never `CAT-NNN` or `EVRA-DOC-NNN`; never reused |
| **2** | `Component Name` | `string` (`PascalCase`) | `Required` | Canonical `PascalCase` identifier (`Button`, `DatePicker`, etc.) | Unique public symbol name across inventory |
| **3** | `Canonical Slug` | `string` (`kebab-case`) | `Required` | Unique lowercase `kebab-case` (`button`, `date-picker`) | Globally unique machine-readable export/doc slug (`0` duplicates) |
| **4** | `Primary Category ID` | `string` (`CAT-NNN` enum) | `Required` | Strictly one of `CAT-001`–`CAT-050` | Must match approved `EVRA-DOC-121`; `1`-to-`1` primary owner per `IN_SCOPE` item |
| **5** | `Primary Category Name` | `string` | `Required` | Verbatim category name from `EVRA-DOC-121` | Must match `Primary Category ID` identically (`0` invented names) |
| **6** | `Secondary Category Relationships` | `string[]` \| `"None"` | `Optional` *(Must record `"None"` if empty)* | List of `CAT-NNN` + relation role, or `"None"` | Relationship metadata only; never establishes dual canonical ownership |
| **7** | `Purpose` | `string` | `Required` | Concise single-sentence primary engineering responsibility | Required for every record (`IN_SCOPE`–`OUT_OF_SCOPE`) |
| **8** | `Scope Status` | `enum` (`5` values) | `Required` | `IN_SCOPE` \| `PROPOSED` \| `DEFERRED` \| `OUT_OF_SCOPE` \| `NEEDS_DECISION` | Inventory scope decision only — never substituted for `#26 Specification Status` or `#23 Wave` |
| **9** | `Architecture Classification` | `enum` (`3` tiers + `N/A`) | `Required` *(`N/A` strictly if `OUT_OF_SCOPE`)* | `STYLED_ONLY` \| `STYLED_WITH_BASIC_BEHAVIOR` \| `HEADLESS_AND_STYLED` \| `N/A` | Individual component rule per `EVRA-ADR-003` & `DEC-P3-M1-002` (`0` 4th tier; no category-level cloning) |
| **10** | `Classification Rationale` | `string` | `Required` *(if `#9 != N/A`; else `"OUT_OF_SCOPE"`)* | Concrete state/keyboard/focus/a11y justification matching `EVRA-DOC-150` | Mandatory for every classified component |
| **11** | `Platform Coverage` | `enum` (`4` labels + `N/A`) | `Required` *(`N/A` strictly if `OUT_OF_SCOPE`)* | `SHARED_CONTRACT_WEB_NATIVE` \| `WEB_PRIMARY_NATIVE_ADAPTED` \| `WEB_ONLY` \| `NATIVE_ONLY` \| `N/A` | Orthogonal to Field `#9` per `EVRA-DOC-151`; `WEB_ONLY`/`NATIVE_ONLY` require explicit justification |
| **12** | `Public Component` | `enum` (`3` values) | `Required` | `Yes` \| `No` \| `Proposed` | Distinguishes exported public APIs from non-component helpers/subcomponents (`No`) and `PROPOSED` candidates |
| **13** | `Composition Role` | `enum` (`6` structural roles) | `Required` | `Standalone Component` \| `Compound Root` \| `Compound Subcomponent` \| `Provider` \| `Infrastructure Primitive` \| `Non-Component Helper` | Structural role aligned strictly with `EVRA-DOC-180` Sec. `1` *(see Sec. `2.1` below regarding pure utility functions vs. canonical components)* |
| **14** | `Dependencies` | `string[]` \| `"None"` | `Optional` *(Must record `"None"` if empty)* | Existing `EVRA-COMP-NNN` IDs, `@evra-ui/*` workspace layers, or approved optional peers (`react-native-svg`) | Acyclic downward only (`EVRA-ADR-001`); external deps must obey `EVRA-ADR-011`; `0` circular deps |
| **15** | `Composition Relationships` | `string[]` \| `"None"` | `Optional` *(Must record `"None"` if empty)* | Parent / child compound members, named slots, & consumed infrastructure primitives | Cross-checked in `M2.2.6` Composition Matrix |
| **16** | `Shared Responsibilities` | `string` | `Required` *(or `"None"` if platform-only `N/A`)* | Pure types, state models/reducers, semantic token roles (`@evra-ui/core`, `tokens`, `theme`) | Strict zero DOM, zero CSS, zero React Native imports (`EVRA-DOC-009`, `ADR-001`) |
| **17** | `Web Responsibilities` | `string` | `Required` *(`"N/A"` strictly if `NATIVE_ONLY`)* | HTML tag semantics, DOM events (`onClick`), WAI-ARIA, `FocusScope`/`Portal`, `@evra-ui/react/server` vs `'use client'` | Separate runtime surface (`EVRA-DOC-045`, `ADR-004`, `ADR-007`–`009`) |
| **18** | `Native Responsibilities` | `string` | `Required` *(`"N/A"` strictly if `WEB_ONLY`)* | RN host primitives (`Pressable`, `View`, `Text`, `Modal`), `onPress`, `hitSlop`, `onRequestClose` | Strict zero DOM/CSS leaks (`EVRA-DOC-046`, `ADR-002`, `ADR-005`) |
| **19** | `Accessibility Ownership` | `string` | `Required` | Web `WCAG 2.2 AA` (`DEC-P1-001`, `SC 2.4.11`/`2.5.7`/`2.5.8`) + RN `accessibilityRole`/`State`/`Label`/`AccessibilityInfo` | Reflects `EVRA-ADR-008` Web/Native parity cleanly |
| **20** | `Styling Ownership` | `string` | `Required` | Web CSS Modules + `--evra-<comp>-*` `@layer evra` vs. RN `StyleSheet.create` + `themeCacheKey` LRU (`EVRA-ADR-004`, `005`, `006`) | Rejects Tailwind, runtime CSS-in-JS, and `sx` prop |
| **21** | `Related Requirements` | `string[]` \| `"None"` | `Optional` *(Must record `"None"` if none applicable)* | Verbatim Phase 01 req IDs from `EVRA-DOC-027` (`186` IDs), or `"None"` | Never invent req IDs; retain `PROPOSED`/`DEFERRED`/`TARGET_PENDING` markers intact |
| **22** | `Provenance` | `enum` (`4` values + citation) | `Required` | `SOURCE_DERIVED` \| `SOURCE_ADAPTED` \| `PROPOSED` \| `UNRESOLVED` *(with citation)* | Mapped to `EVRA-DOC-148` per `EVRA-DOC-182` Sec. `2.3` crosswalk |
| **23** | `Wave Classification` | `enum` (`PROPOSED` metadata) \| `"NOT_ASSIGNED"` | `Optional` *(Planning-only)* | **`PROPOSED` Planning Metadata Only** *(or `"NOT_ASSIGNED"` until approved planning framework exists)* | Must carry explicit `PROPOSED` label (`DEC-P3-M1-003` forbids conflating inventory with release commitment) |
| **24** | `Open Questions` | `string[]` \| `"None"` | `Optional` *(Must record `"None"` if none)* | Specific unresolved boundary/API question references (or `"None"`) | Pairs cleanly with `Scope Status: NEEDS_DECISION` when unresolved |
| **25** | `Decision References` | `string[]` | `Required` | Existing governance decisions (`DEC-P1-001`, `DEC-P3-M1-001`–`003`, `EVRA-ADR-xxx`, `DEC-P3-M2-xxx`) | Must cite real ratified/accepted decisions only |
| **26** | `Specification Status` | `enum` (`7` states; `NOT_STARTED` pre-`M2.3`) | `Required` | `NOT_STARTED` \| `DRAFT` \| `IN_REVIEW` \| `READY_FOR_REVIEW` \| `APPROVED` \| `BLOCKED` \| `DEFERRED` | Tracks specification document status independently of `#8 Scope Status` *(see Sec. `2.2` below)* |

---

## 2. Field Precision Clarifications & Integrity Guardrails

### 2.1 Field `#13` (`Composition Role`) — Handling Pure Utilities vs. Canonical Components
* Pure utility functions (non-UI helpers in `@evra-ui/core` / `@evra-ui/theme` / `@evra-ui/react/server` such as formatting helpers, math utilities, or pure token serializers) are classified as entity type **`Non-Component Helper`** (`Public Component: No`), **never receive an `IN_SCOPE` `EVRA-COMP-NNN` ID**, and appear solely inside boundary/exclusion audit rows (`EVRA-DOC-180` Sec. `1` & `EVRA-DOC-183` Sec. `3`).
* Any wrapper carrying rendered visual markup, accessibility attributes, or interaction handlers receives one of the five canonical component roles (`Standalone Component`, `Compound Root`, `Compound Subcomponent` [parent-owned unless elevated in `M2.2.3`], `Provider`, or `Infrastructure Primitive`).

### 2.2 Field `#26` (`Specification Status`) — Inventory Time vs. Specification Authoring Time
All seven states of Field `#26` are strictly bounded to prevent conflation with `#8 Scope Status` or `EVRA-DOC-148`/`152`:

| Field `#26` Value | Valid Milestone Phase | Exact Governance Meaning |
|---|---|---|
| **`NOT_STARTED`** | **Valid at Inventory Time (`M2.2`)** | Default status for `IN_SCOPE` / candidate entries inside `02-component-inventory/` before an `EVRA-COMP-NNN` specification file is initiated in `M2.3`–`M2.10` |
| **`DRAFT`** | Specification Authoring (`M2.3`–`M2.10`) | Spec file opened using `EVRA-DOC-148`; authoring underway |
| **`IN_REVIEW`** | Specification Authoring (`M2.3`–`M2.12`) | Independent review or Maintainer correction cycle underway |
| **`READY_FOR_REVIEW`** | Specification Authoring (`M2.3`–`M2.12`) | Passed all `18` `M2-GATE-01`–`18` checks; awaiting Maintainer approval |
| **`APPROVED`** | Specification Approval (`M2.3`–`M2.12`) | Maintainer (`Ezhil`) signed off on the component spec |
| **`BLOCKED`** | Any Spec Stage (`M2.3`–`M2.12`) | Halted per 7-step ADR conflict protocol (`EVRA-DOC-152` Sec. `3`) |
| **`DEFERRED`** | Any Spec Stage (`M2.3`–`M2.12`) | Spec creation explicitly postponed by Maintainer ruling (`DEC-P3-M1-003`) |

### 2.3 Master-to-Domain & Exclusion Guardrails
1. **Master-to-Domain Consistency:** Master inventory (`02-master-inventory/`) and the 8 domain inventories (`03-domain-inventories/`) must share identical values across all `26` fields for every shared component (`100%` parity validated in `M2.2.7`).
2. **Non-Duplication Rule:** `ProductCard` (`SRC-003` L576) appears strictly as `Scope Status: OUT_OF_SCOPE` in audit/exclusion tables without consuming an `IN_SCOPE` `EVRA-COMP-NNN` ID. *(Precision profile codified in `EVRA-DOC-200`.)*
