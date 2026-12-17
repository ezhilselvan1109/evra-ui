# Phase 04 M2.3 — Deep-Engineering Specification Enhancement Governance & Methodology

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-557` |
| **Title** | Phase 04 M2.3 — Deep-Engineering Specification Enhancement Governance & Methodology |
| **Version** | `1.0.0` |
| **Status** | `READY_FOR_REVIEW` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal UI Library Architect & API Governance Lead |
| **Reviewer** | `Ezhil` *(Maintainer Review Gate)* |
| **Purpose** | Establish the 8-stage methodology, C1–C5 engineering complexity scale, quantitative quality scoring model (0–5 scale), cross-component API conventions, and governance boundaries for enhancing all `155` EVRA UI component specifications (`0.1.0` -> `0.2.0`). |
| **Scope** | All `155` canonical specifications (`EVRA-COMP-001`–`155`, `EVRA-DOC-395`–`549`) plus reconciled indexes/registers atop `e2a51e59` and frozen Phase 03 baseline `dbf28327`. Documentation engineering only (`0` code/package files). |
| **Related Documents** | [10-M2-3-INITIAL-DISCOVERY-AND-GAP-REPORT.md](./10-M2-3-INITIAL-DISCOVERY-AND-GAP-REPORT.md), [03-M2-3-VALIDATED-SPECIFICATION-TEMPLATE.md](./03-M2-3-VALIDATED-SPECIFICATION-TEMPLATE.md), [01-M2-3-SPECIFICATION-GOVERNANCE-OVERVIEW.md](./01-M2-3-SPECIFICATION-GOVERNANCE-OVERVIEW.md) |

---

## 1. Authoritative Baseline & Preservation Rules

1. **Frozen Phase 03 Inventory (`dbf28327`):** `155` canonical IDs (`EVRA-COMP-001`–`155`), `50` taxonomy categories (`CAT-001`–`050`), `35`/`33`/`87` `EVRA-ADR-003` architecture tiers, `136`/`15`/`4`/`0` `EVRA-DOC-151` platform splits, `35` RSC-eligible vs `120` client-only classifications, `26` aliases, `10` zero-shim retired synonyms, `9` parent-owned subcomponents across `7` parents, `6` deferred suites, and `ProductCard` (`OUT_OF_SCOPE`) remain untouched.
2. **Pre-Maintainer Lifecycle Ceiling (`EVRA-DOC-152`):** Enhanced component specifications bump cleanly from `Version: 0.1.0` -> `0.2.0` while remaining strictly **`Status: READY_FOR_REVIEW`** (`0` unauthorized `APPROVED` tags).
3. **15-Section Governance Continuity (`EVRA-DOC-148`, `M2-GATE-02`):** Every component specification preserves all `15` mandatory top-level headings (`## 1.`–`## 15.`) while expanding technical depth through standardized engineering subsections (`Section 8.1`–`8.18` mapping).
4. **Proposed API Decisions Explicitly Labeled:** Every prop or behavioral clarification beyond frozen baseline defaults is tagged `FROZEN_CONTRACT` vs `PROPOSED` in Section 4 & Section 14 until Maintainer `Ezhil` ratifies it.

---

## 2. Engineering Complexity Classification Scale (`C1`–`C5` — Proposed Metadata)

*(Recorded as non-invasive engineering complexity metadata alongside immutable `EVRA-ADR-003` architecture classification.)*

| Complexity Tier | Definition & Technical Scope | Canonical Count | Deeper Engineering Focus Areas |
|---|---|---:|---|
| **`C1`** — Simple Presentation | Pure token/layout/typography rendering with zero controllable hooks or overlay traps (`Box`, `Stack`, `Typography`, `Surface`, `Kbd`) | `35` | Bounded `as`, typography contrast, RSC `./server` export, RN `Text` containment |
| **`C2`** — Presentation + Basic Behavior | Compact local interactive visual states, suppression gates (`FR-010`), without compound state machines (`Button`, `IconButton`, `ToggleButton`, `Input`, `Link`) | `31` | `onClick` vs `onPress` parity, `FR-010` suppression, form DOM vs RN handlers, `A11Y-016` target bounds |
| **`C3`** — Stateful Interactive | Controlled/uncontrolled `useControllableState` controls, single-widget state invariants (`Checkbox`, `Radio`, `Switch`, `Form`, `Spinner`, `ScrollArea`) | `15` | Controlled <-> uncontrolled mode-switch guards, tri-state `indeterminate`, `ReducedMotionProvider` fallback |
| **`C4`** — Composite / Advanced Interaction | Multi-part context coupling, roving focus, floating positioning, charting series, or responsive layout adaptation (`Accordion`, `Tabs`, `Slider`, `Drawer`, `Tooltip`, `Popover`, `BarChart`–`PieChart`) | `49` | Compound TS subpart interfaces, `CBR-012` throws, `WAI-ARIA` APG keyboard matrices, `SC 2.4.11`/`2.5.7` |
| **`C5`** — Complex System / Data / Overlay Primitive | Multi-layer overlay orchestration, async queues, generic data grids, virtualization, drag reorder, or global theme/focus infrastructure (`Select`, `Combobox`, `DatePicker`, `FileUpload`, `DataTable`, `Dialog`, `Calendar`, `EventCalendar`, `FocusScope`, `ThemeProvider`) | `25` | Formal state machines, async race cancellation, `O(N)` algorithms, generic `<TData>` inference, stacked LIFO overlay containment |

---

## 3. Quantitative Quality Scoring Model (`0`–`5` Scale)

Each of the `155` specifications is evaluated against `18` technical dimensions (`0` Missing, `1` Stub heading, `2` Ambiguous partial spec, `3` Adequate initial spec, `4` Detailed testable spec, `5` Thorough engineering-ready spec with edge cases & runnable TS examples):

* `0.0–1.9`: `INSUFFICIENT`
* `2.0–2.9`: `NEEDS_MAJOR_REVISION`
* `3.0–3.4`: `NEEDS_REFINEMENT`
* `3.5–4.2`: `IMPLEMENTATION_READY_WITH_FINDINGS`
* `4.3–5.0`: **`ENGINEERING_READY`** *(Mandatory condition: **`0` critical TypeScript/API/platform/a11y blockers**, regardless of numeric average!)*

---

## 4. Library-Wide Cross-Component API Conventions (`EVRA-DOC-562` Synchronization)

| Convention Area | Standardized Rule Across EVRA UI `0.2.0` Specs |
|---|---|
| **Size Scale** | `size?: 'xs' \| 'sm' \| 'md' \| 'lg' \| 'xl'` *(subset strictly justified per component family; `md` default where applicable)* |
| **Visual Variants & Intent** | `variant` governs chrome treatment (`solid`, `outline`, `soft`, `ghost`, `subtle`, `filled`, `plain`), `color` / `status` separates semantic intent (`primary`/`accent`, `neutral`, `success`, `warning`, `danger`, `info`) — never concatenated into `primaryOutline` |
| **Inert Suppression (`FR-010`)** | Interactive triggers share identical `disabled` & `loading` boolean semantics canceling all events (`onClick`, `onPress`, `onChange`, `onSelect`) symmetrically |
| **Controlled / Uncontrolled Trio** | Value controls expose `(value, defaultValue, onChange / onValueChange)`; boolean toggles expose `(checked, defaultChecked, onCheckedChange)` or `(pressed, defaultPressed, onPressedChange)`; overlays expose `(open, defaultOpen, onOpenChange)` with explicit mode-switch dev warnings |
| **Platform Events (`ADR-007`, `CBR-005`)** | Web uses `onClick` / `React.ChangeEvent` (`Input` also pairs `onChangeText`), Native uses `onPress` / `onChangeText` / `onRequestClose`; universal `onPress` on Web or `sx` props anywhere are rejected |
| **Compound Subparts (`EVRA-DOC-149`)** | Dual exports (`Parent.Subpart` dot access + `ParentSubpart` top-level named export), typed props interfaces for every public sub-part, and `CBR-012` fail-fast context Error when detached |
