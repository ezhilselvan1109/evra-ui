# Phase 03 M2.2.2 — Candidate Identification Methodology & Evidence Register

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-206` |
| **Title** | Phase 03 M2.2.2 — Candidate Identification Methodology & Evidence Register |
| **Version** | `1.1.0` |
| **Status** | `APPROVED` |
| **Approved Date** | `2026-12-17` |
| **Approved By** | `Ezhil` *(Maintainer — `DEC-P3-M2-012` `APPROVE_M2_2_2`)* |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Software Architect & Verification Engineer |
| **Reviewer** | Maintainer (`Ezhil` — Approved `2026-12-17`) |
| **Purpose** | Document exact application of the 7-step methodology (`EVRA-DOC-180`), 26-field inventory dictionary (`EVRA-DOC-181`), scope/provenance honesty rules (`EVRA-DOC-182`), non-allocation rules (`EVRA-DOC-183`), and authoritative input evidence inspected during M2.2.2. |
| **Scope** | Applies across `EVRA-DOC-205`–`219`; documents M2.2.2 execution fidelity before `M2.2.3` boundary resolution and `M2.2.4` ID assignment. |
| **Related Documents** | [02-CANONICAL-COMPONENT-IDENTIFICATION-METHODOLOGY.md](../01-governance/02-CANONICAL-COMPONENT-IDENTIFICATION-METHODOLOGY.md), [03-COMPONENT-INVENTORY-DATA-DICTIONARY.md](../01-governance/03-COMPONENT-INVENTORY-DATA-DICTIONARY.md), [04-SCOPE-AND-PROVENANCE-RULES.md](../01-governance/04-SCOPE-AND-PROVENANCE-RULES.md), [11-COMPONENT-CATEGORY-OWNERSHIP-MATRIX.md](../../../11-COMPONENT-CATEGORY-OWNERSHIP-MATRIX.md), [14-REQUIREMENTS-TRACEABILITY-MATRIX.md](../../../../01-requirements/14-REQUIREMENTS-TRACEABILITY-MATRIX.md) |

---

## 1. Verified Authoritative Input Evidence

All candidate identifications in `EVRA-DOC-207`–`214` trace directly to verified files inspected in this workspace:

| Baseline Document ID | Inspected File Path | Key Verified Baseline Constraints Applied |
|---|---|---|
| `EVRA-DOC-008` `v1.3.1` | [07-DOCUMENTATION-GOVERNANCE.md](../../../../00-overview/07-DOCUMENTATION-GOVERNANCE.md) | Unique sequential `EVRA-DOC-NNN` (`EVRA-DOC-205`–`219`); authoritative `Status: IN_REVIEW` enumeration until Maintainer `APPROVED` (`M2.2.2.2` reconciled) |
| `EVRA-DOC-009` `v1.2.1` | [08-PROJECT-BOUNDARIES.md](../../../../00-overview/08-PROJECT-BOUNDARIES.md) | Domain-agnostic library boundary; `ProductCard` permanently excluded (`OUT_OF_SCOPE`); zero app logic/API fetchers |
| `EVRA-DOC-027` `v1.x` | [14-REQUIREMENTS-TRACEABILITY-MATRIX.md](../../../../01-requirements/14-REQUIREMENTS-TRACEABILITY-MATRIX.md) | `186` verified req IDs (`FR-001`–`048`, `CBR-001`–`016`, `TSR-001`–`016`, `NFR-001`–`030`, `PLR-001`–`018`, `A11Y-001`–`020`, `DXR-001`–`014`, `DTR-001`–`014`, `RCR-001`–`010`) with `[PROPOSED]`/`[DEFERRED]` markers intact |
| `EVRA-ADR-001`–`011` | `docs/02-architecture/adr/` | 7-pkg `@evra-ui/*` acyclic graph (`ADR-001`), compatibility floors `Verified = NONE` (`ADR-002` `v1.4.1`), 3-tier hybrid (`ADR-003`), Web CSS Modules + `--evra-*` + `@layer evra` vs. RN `StyleSheet` + LRU (`ADR-004`, `005` `v1.5.0`, `006`), `WCAG 2.2 AA` + `A11Y` (`ADR-008`), `./server` vs `'use client'` (`ADR-009` `v1.5.0`) |
| `EVRA-DOC-121`–`130` | `docs/03-component-catalogue/` | All `50` approved taxonomy categories (`CAT-001`–`CAT-050`), M1 domain provenance (`6` `SOURCE_DERIVED`, `2` `PROPOSED (Source-Adapted)`, `42` `PROPOSED`), `41` verbatim `SRC-003` symbols in `EVRA-DOC-130`, `DEC-P3-M1-001`–`003` (`Q-005`, `Q-020`, `Q-021`) |
| `EVRA-DOC-147`–`178` | `phase-m2-component-specifications/01-governance/` | M2.1 approved contracts (`EVRA-DOC-148` `v1.1.0`, `149` `v1.1.0`, `150`, `151`, `152`) |
| `EVRA-DOC-179`–`204` | `phase-m2-component-specifications/02-component-inventory/01-governance/` | M2.2.1 approved governance (`26`-field schema `EVRA-DOC-181`, crosswalk `EVRA-DOC-182`, zero allocation `EVRA-DOC-183`) |

---

## 2. How M2.2.2 Executes Methodology Steps 1–3 (`EVRA-DOC-180`)

| Step | Execution Practice Applied Across `EVRA-DOC-207`–`214` | Verification Outcome |
|---|---|---|
| **Step 1: Inspect Category Definition** | Every domain document opens each `CAT-NNN` section with its verbatim `Category ID`, `Category Name`, M1 Provenance badge (`EVRA-DOC-122`–`129`), core responsibility, and approved M1 representative scope. | `50` / `50` categories represented verbatim with `0` altered category names. |
| **Step 2: Entity Type Separation** | Every named symbol in `EVRA-DOC-122`–`130` was classified against the `10` entity types of `EVRA-DOC-180`. Standalone UI components, compound roots, providers, infrastructure primitives, and ambiguous boundary symbols received `CAND-NNN` 26-field records; parent-owned children (`DialogTitle`, `TabPanel`, `TableRow`, etc.), hooks (`useDisclosure`), pure server/core utilities (`getRootThemeProps`, `clamp`), and tokens live in each domain's **Compound Subcomponents & Non-Component Helpers Audit Table**. | Zero artificial component inflation; zero silently dropped M1 symbols. |
| **Step 3: 8 Boundary Criteria Evaluation** | Every `CAND-NNN` record explicitly states a concise boundary verdict covering responsibility cohesion, public TypeScript contract necessity, accessibility/focus ownership, interaction state, cross-widget reusability, and slot/variant distinction. | Duplicate synonyms (`Divider`/`Separator`, `Surface`/`Paper`, `Toast`/`Snackbar`, `NoSsr`/`ClientOnly`, etc.) explicitly flagged `NEEDS_DECISION`. |
| **Step 4 (Preliminary): Overlap Flagging** | Cross-domain collisions (`ButtonGroup` vs `SegmentedControl`, `SearchInput` vs `FilterBar`, `ToastProvider` vs `CAT-044` Providers, `Calendar` vs `DatePicker`, `ErrorFallback` vs `ErrorBoundary`, `DragHandle` vs `Dropzone`, `OutsidePressDetector` vs `DismissableLayer`) are recorded in Field `#6`, `#24`, and `EVRA-DOC-215`/`217` without preempting Maintainer decisions. | `0` unilateral ownership changes against `EVRA-DOC-130`. |

---

## 3. Strict Schema & Truthfulness Guardrails

1. **All 26 `EVRA-DOC-181` Fields + `Candidate Reference ID` (`CAND-NNN`):** Every candidate entry in `EVRA-DOC-207`–`214` records the complete 26-field schema (`#1 Component ID`..`#26 Specification Status`), placing `UNASSIGNED` in Field `#1` (`NONE` for `ProductCard`) and `NOT_STARTED` in Field `#26`, paired with `Wave Classification: PROPOSED (...)` or `NOT_ASSIGNED`.
2. **Non-Inheritance Provenance Rule (`EVRA-DOC-182` Sec. 2.2–2.3):** No component receives `SOURCE_DERIVED` merely because its category (`CAT-003`, `CAT-021`, `CAT-023`, `CAT-036`, `CAT-037`, `CAT-044`) is `SOURCE_DERIVED`. Only inspected `SRC-003` (`41` tracked symbols in `EVRA-DOC-130`) symbols receive `SOURCE_DERIVED`; disambiguated labels (`Portal`, `CalendarHeaderControls`) receive `SOURCE_ADAPTED`; category-authored extensions (`SplitButton`, `StatCard`, `TreeView`, `FocusScope`) receive `PROPOSED`.
3. **Neutrality on Ambiguities:** `M2.2.2` records **`IN_SCOPE`** only where a symbol already holds unambiguous M1/`EVRA-DOC-130`/`EVRA-DOC-151` architectural consensus (`Box`, `Button`, `Input`, `Dialog`, `ThemeProvider`, `Portal`, `SkipLink`, `ClientOnly`, etc.), **`PROPOSED`** for valid architectural additions awaiting `M2.2.3` boundary ratification, **`NEEDS_DECISION`** for duplicates, synonym collisions, or parent-vs-standalone child splits (all mapped cleanly to `Q-M22-001`–`044` in `EVRA-DOC-217`), and **`OUT_OF_SCOPE`** for `ProductCard`.
4. **Identifier Normalization Convention (`M2221-FND-003`):** Every cross-reference inside Field `#25` (`Decision Refs`) and `EVRA-DOC-207`–`214` metadata tables uses full machine-parseable prefixes (`EVRA-DOC-NNN`, `EVRA-ADR-NNN`, `DEC-*`, `REC-*`), eliminating ambiguous numeric shorthand.
