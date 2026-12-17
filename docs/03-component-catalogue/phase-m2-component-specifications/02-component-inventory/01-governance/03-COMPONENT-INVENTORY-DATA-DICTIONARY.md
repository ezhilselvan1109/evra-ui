# Phase 03 M2.2.1 — Component Inventory Data Dictionary (`26` Mandatory Fields)

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-181` |
| **Title** | Phase 03 M2.2.1 — Component Inventory Data Dictionary (`26` Mandatory Fields) |
| **Version** | `1.0.0` |
| **Status** | `READY_FOR_REVIEW` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Software Architect & Data Schema Lead |
| **Reviewer** | Maintainer (`Ezhil` — Pending M2.2.1 Review) |
| **Purpose** | Define the exact 26-field schema, allowed enumerations, nullability rules, cross-field constraints, and baseline preservation guards required for every component inventory record in M2.2. |
| **Scope** | All master, domain, and validation inventory tables created during `M2.2.2`–`M2.2.7`; creates no live component records during `M2.2.1`. |
| **Related Documents** | [01-M2-2-INVENTORY-GOVERNANCE-OVERVIEW.md](./01-M2-2-INVENTORY-GOVERNANCE-OVERVIEW.md), [02-COMPONENT-SPECIFICATION-TEMPLATE.md](../../01-governance/02-COMPONENT-SPECIFICATION-TEMPLATE.md), [04-ARCHITECTURE-CLASSIFICATION-STANDARD.md](../../01-governance/04-ARCHITECTURE-CLASSIFICATION-STANDARD.md), [05-PLATFORM-COVERAGE-STANDARD.md](../../01-governance/05-PLATFORM-COVERAGE-STANDARD.md) |

---

## 1. Mandatory 26-Field Inventory Schema

Every canonical component entry in M2.2 (`02-master-inventory/` and `03-domain-inventories/`) **must** supply all `26` fields with zero conflation between scope status, specification workflow status, and implementation waves:

| # | Field Name | Format / Allowed Values | Nullability & Invariant Rules |
|---:|---|---|---|
| **1** | `Component ID` | `EVRA-COMP-NNN` (`UNASSIGNED` until `M2.2.4`; `NONE` if `OUT_OF_SCOPE`) | Globally unique for all `IN_SCOPE` components; never `CAT-NNN` or `EVRA-DOC-NNN`; never reused |
| **2** | `Component Name` | Canonical `PascalCase` identifier (`Button`, `DatePicker`, etc.) | Unique public symbol name |
| **3** | `Canonical Slug` | Unique lowercase `kebab-case` (`button`, `date-picker`) | Globally unique machine-readable export/doc slug (`0` duplicates) |
| **4** | `Primary Category ID` | Exactly one of `CAT-001`–`CAT-050` | Must match approved `EVRA-DOC-121`; `1`-to-`1` primary owner per `IN_SCOPE` item |
| **5** | `Primary Category Name` | Verbatim category name from `EVRA-DOC-121` | Must match `Primary Category ID` identically (`0` invented names) |
| **6** | `Secondary Category Relationships` | `CAT-NNN` list + relation role, or `None` | Relationship only; never establishes dual canonical ownership |
| **7** | `Purpose` | Concise single-sentence primary engineering responsibility | Required for every record (`IN_SCOPE`–`OUT_OF_SCOPE`) |
| **8** | `Scope Status` | `IN_SCOPE` \| `PROPOSED` \| `DEFERRED` \| `OUT_OF_SCOPE` \| `NEEDS_DECISION` | Inventory scope decision only — never substituted for `Specification Status` or wave priority |
| **9** | `Architecture Classification` | `STYLED_ONLY` \| `STYLED_WITH_BASIC_BEHAVIOR` \| `HEADLESS_AND_STYLED` *(or `N/A` if `OUT_OF_SCOPE`)* | Individual component rule per `EVRA-ADR-003` & `DEC-P3-M1-002` (`0` 4th tier; no category-level cloning) |
| **10** | `Classification Rationale` | Concrete state/keyboard/focus/a11y justification matching `EVRA-DOC-150` | Mandatory for every classified component |
| **11** | `Platform Coverage` | `SHARED_CONTRACT_WEB_NATIVE` \| `WEB_PRIMARY_NATIVE_ADAPTED` \| `WEB_ONLY` \| `NATIVE_ONLY` *(or `N/A` if `OUT_OF_SCOPE`)* | Orthogonal to Field `9` per `EVRA-DOC-151`; `WEB_ONLY`/`NATIVE_ONLY` require explicit justification |
| **12** | `Public Component` | `Yes` \| `No` \| `Proposed` | Distinguishes exported public APIs from internal/proposed entries |
| **13** | `Composition Role` | `Standalone` \| `Compound Root` \| `Subcomponent` \| `Provider` \| `Primitive` \| `Utility` *(with justification)* | Aligned with Entity Matrix (`EVRA-DOC-180` Sec. `1`) |
| **14** | `Dependencies` | Existing `EVRA-COMP-NNN` IDs, `@evra-ui/*` workspace layers, or approved optional peers (`react-native-svg`) | Acyclic downward only (`EVRA-ADR-001`); external deps must obey `EVRA-ADR-011`; `0` circular deps |
| **15** | `Composition Relationships` | Parent / child compound members, named slots, & consumed infrastructure primitives | Cross-checked in `M2.2.6` Composition Matrix |
| **16** | `Shared Responsibilities` | Pure types, state models/reducers, semantic token roles (`@evra-ui/core`, `tokens`, `theme`) | Strict zero DOM, zero CSS, zero React Native imports (`EVRA-DOC-009`, `ADR-001`) |
| **17** | `Web Responsibilities` | HTML tag semantics, DOM events (`onClick`), WAI-ARIA, `FocusScope`/`Portal`, `@evra-ui/react/server` vs `'use client'` | Separate runtime surface (`EVRA-DOC-045`, `ADR-004`, `ADR-007`–`009`) |
| **18** | `Native Responsibilities` | RN host primitives (`Pressable`, `View`, `Text`, `Modal`), `onPress`, `hitSlop`, `onRequestClose` | Strict zero DOM/CSS leaks (`EVRA-DOC-046`, `ADR-002`, `ADR-005`) |
| **19** | `Accessibility Ownership` | Web `WCAG 2.2 AA` (`DEC-P1-001`, `SC 2.4.11`/`2.5.7`/`2.5.8`) + RN `accessibilityRole`/`State`/`Label`/`AccessibilityInfo` | Reflects `EVRA-ADR-008` Web/Native parity cleanly |
| **20** | `Styling Ownership` | Web CSS Modules + `--evra-<comp>-*` `@layer evra` vs. RN `StyleSheet.create` + `themeCacheKey` LRU (`EVRA-ADR-004`, `005`, `006`) | Rejects Tailwind, runtime CSS-in-JS, and `sx` prop |
| **21** | `Related Requirements` | Verbatim Phase 01 req IDs from `EVRA-DOC-027` (`186` IDs), or `None` | Never invent req IDs; retain `PROPOSED`/`DEFERRED`/`TARGET_PENDING` markers intact |
| **22** | `Provenance` | `SOURCE_DERIVED` \| `SOURCE_ADAPTED` \| `PROPOSED` \| `UNRESOLVED` *(with citation)* | Traceable to `SRC-003`/`EVRA-DOC-121`/`130`, ADRs, Phase 01 reqs, or justified proposal |
| **23** | `Wave Classification` | **`PROPOSED` Planning Metadata Only** *(or `NOT_ASSIGNED` until approved planning framework exists)* | Must carry explicit `PROPOSED` label (`DEC-P3-M1-003` forbids conflating taxonomy/inventory with release commitment) |
| **24** | `Open Questions` | Specific unresolved boundary/API question references (or `None`) | Pairs cleanly with `NEEDS_DECISION` when unresolved |
| **25** | `Decision References` | Existing governance decisions (`DEC-P1-001`, `DEC-P3-M1-001`–`003`, `EVRA-ADR-xxx`, `DEC-P3-M2-xxx`) | Must cite real ratified/accepted decisions only |
| **26** | `Specification Status` | `NOT_STARTED` *(default across M2.2)* \| `DRAFT` \| `IN_REVIEW` \| `READY_FOR_REVIEW` \| `APPROVED` \| `BLOCKED` \| `DEFERRED` | Tracks M2.3–M2.12 specification lifecycle independently of `Scope Status` (`#8`) |

---

## 2. Schema Integrity Guardrails

1. **Master-to-Domain Consistency:** Master inventory (`02-master-inventory/`) and the 8 domain inventories (`03-domain-inventories/`) must share identical values across all `26` fields for every shared component (`100%` parity validated in `M2.2.7`).
2. **Non-Duplication Rule:** `ProductCard` (`SRC-003` L576) appears strictly as `Scope Status: OUT_OF_SCOPE` in audit/exclusion tables without consuming an `IN_SCOPE` `EVRA-COMP-NNN` ID.
