# Phase 04 M2.3 — Dependency and Requirement Traceability Rules

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-392` |
| **Title** | Phase 04 M2.3 — Dependency and Requirement Traceability Rules |
| **Version** | `1.0.0` |
| **Status** | `READY_FOR_REVIEW` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Package & Monorepo Architect & Requirements Engineer |
| **Reviewer** | `Ezhil` *(Maintainer Review Gate)* |
| **Scope** | Binding dependency DAG invariants (`EVRA-COMP` -> `EVRA-COMP` and `@evra-ui/*` packages) plus Phase 01 `EVRA-DOC-027` requirement traceability accuracy rules across M2.3. |
| **Purpose** | Prevent circular component dependencies, package-boundary violations, fabricated requirements, and false status promotion of `PROPOSED` / `DEFERRED` items. |
| **Source References** | [12-M2-2-5-FINAL-DEPENDENCY-AND-PACKAGE-OWNERSHIP-MATRIX.md](../../02-component-inventory/05-frozen-inventory-baseline/12-M2-2-5-FINAL-DEPENDENCY-AND-PACKAGE-OWNERSHIP-MATRIX.md) (`EVRA-DOC-376`), [14-REQUIREMENTS-TRACEABILITY-MATRIX.md](../../../../01-requirements/14-REQUIREMENTS-TRACEABILITY-MATRIX.md) (`EVRA-DOC-027`) |
| **Related Documents** | [01-SPECIFICATION-DEPENDENCY-REGISTER.md](../99-registers/01-SPECIFICATION-DEPENDENCY-REGISTER.md), [02-M2-3-REQUIREMENTS-TRACEABILITY-MATRIX.md](../99-registers/02-M2-3-REQUIREMENTS-TRACEABILITY-MATRIX.md) |

---

## 1. Component-to-Component & Package-Layer DAG Rules

1. **Acyclic Directed Graph (`0` Cycles):** Component dependency edges (`EVRA-COMP-A` -> `EVRA-COMP-B`) MUST form a strict Directed Acyclic Graph (DAG). Circular composition or runtime import dependencies between public components are forbidden.
2. **Infrastructure & Foundation Grounding:**
   * Domain `01-foundation` (`Box`, `Stack`, `Flex`, `Spacer`, `AspectRatio`, `Typography`, `Icon`, `Divider`, `Surface`, `Button` primitives) and domain `08-infrastructure` (`ThemeProvider`, `Portal`, `FocusScope`, `RovingFocusGroup`, `DismissableLayer`, `FloatingAnchor`, `Positioner`, `LiveRegion`) form the shared lower substrate consumed by higher domains (`02-forms`, `03-navigation`, `04-data-display`, `05-feedback`, `06-advanced-layout`, `07-specialized`).
   * Neither `01-foundation` primitives nor `08-infrastructure` primitives may depend upward on domain widgets (`Select`, `Dialog`, `DataGrid`, `ChartContainer`).
3. **Consolidated Package Topology (`EVRA-ADR-001`):**
   * `@evra-ui/core`: Zero DOM, CSS, React Native, `@evra-ui/tokens`, or `@evra-ui/theme` dependencies.
   * `@evra-ui/tokens`: Layer 1 & Layer 2 primitive/semantic dictionaries (`0` React dependencies).
   * `@evra-ui/theme`: Schema, `createTheme`, `calculateContrastRatio` (contrast math single owner `ADR-006`), `themeCacheKey` (`ADR-005`).
   * `@evra-ui/headless-web` / `@evra-ui/native/headless`: Headless tier behavior hooks/primitives without styled CSS/StyleSheet.
   * `@evra-ui/react` / `@evra-ui/native`: Public styled components; `@evra-ui/icons` has `0` Foundation runtime deps and optional `react-native-svg` peer (`ADR-002`).

---

## 2. Verbatim Phase 01 Requirement Traceability Rules (`EVRA-DOC-027` / `EVRA-DOC-035`)

1. **Exact ID & Verbatim Title:** Section 15 of every spec may cite **ONLY** verified Phase 01 IDs from `EVRA-DOC-027` (`186` total across `FR`, `CBR`, `TSR`, `NFR`, `PLR`, `A11Y`, `DXR`, `DTR`, `RCR`) with verbatim titles. Invented requirement IDs are strictly forbidden.
2. **Preserve `PROPOSED` and `DEFERRED` Markers:**
   * `165` requirements are `APPROVED`.
   * **`20` requirements remain `PROPOSED`** (`A11Y-011`, `A11Y-017`, `A11Y-019`, `CBR-008`, `CBR-011`, `CBR-016`, `DTR-012`, `DXR-010`, `FR-002`, `FR-020`, `FR-026`, `FR-041`, `FR-042`, `FR-045`, `NFR-010`, `NFR-015`, `NFR-016`, `RCR-004`, `RCR-010`, `TSR-016`) and MUST always carry explicit `PROPOSED` governance markers in Section 15 and Deliverable E.
   * **`FR-021` (`Form State Adapter Compatibility Contract`) remains `DEFERRED`** and MUST never be cited as approved (`DEFERRED — post-v1 form adapter integration only`).
3. **Full Bidirectional Coverage (`186` / `186`):** Deliverable E accounts for every single `EVRA-DOC-027` requirement: component-bound requirements trace to exact `EVRA-COMP-NNN` files, while repository/release/toolchain requirements (`DTR-*`, `RCR-*`, `DXR-*`, `NFR-*`) trace accurately to their supporting M2.3 infrastructure/provider specs and architectural ADRs.
