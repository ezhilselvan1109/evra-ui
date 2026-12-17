# EVRA UI — Component Identity, Naming & Ownership Standard

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-149` |
| **Title** | EVRA UI — Component Identity, Naming & Ownership Standard |
| **Version** | `1.0.0` |
| **Status** | `READY_FOR_REVIEW` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Software Architect & API Naming Lead |
| **Reviewer** | Maintainer (`Ezhil` — Pending M2.1 Review) |
| **Purpose** | Define immutable `EVRA-COMP-NNN` component identifiers, naming conventions, file paths, canonical ownership rules, provenance tracking, and package/subpath ownership rules for M2.2–M2.12. |
| **Scope** | Component identity assignment, file layout under `03-component-specifications/`, and package boundary mapping (`EVRA-ADR-001`, `EVRA-ADR-007`). |
| **Related Documents** | [01-M2-1-SPECIFICATION-GOVERNANCE-OVERVIEW.md](./01-M2-1-SPECIFICATION-GOVERNANCE-OVERVIEW.md), [02-COMPONENT-SPECIFICATION-TEMPLATE.md](./02-COMPONENT-SPECIFICATION-TEMPLATE.md), [11-COMPONENT-CATEGORY-OWNERSHIP-MATRIX.md](../../11-COMPONENT-CATEGORY-OWNERSHIP-MATRIX.md), [07-DOCUMENTATION-GOVERNANCE.md](../../../00-overview/07-DOCUMENTATION-GOVERNANCE.md) |
| **Source References** | `EVRA-DOC-008` (`EVRA-COMP-NNN` reserved format), `EVRA-ADR-001`, `EVRA-ADR-007`, `EVRA-DOC-130`. |

---

## 1. Identifier Separation Rules

EVRA UI strictly separates four distinct identifier namespaces—**never reuse or conflate them**:

| Identifier Pattern | Entity Identified | Example | Governance Scope |
|---|---|---|---|
| `EVRA-DOC-NNN` | Controlled Markdown document | `EVRA-DOC-149` | Sequential across all `docs/` (`EVRA-DOC-008`) |
| `CAT-NNN` | Ratified taxonomy category (`01–50`) | `CAT-003` (`Buttons`) | M1 Taxonomy (`CAT-001`–`CAT-050`, `EVRA-DOC-121`) |
| `EVRA-COMP-NNN` | Canonical UI component or primitive specification | `EVRA-COMP-001` (`Button`) | M2 Component Specifications (`001`–`999`, never reused even if deprecated) |
| `<domain>/<component>` | Specification filename & code directory slug | `01-foundation/EVRA-COMP-001-button.md` | Kebab-case matching component slug (`CBR-001`) |

---

## 2. Canonical Ownership & Scope Rules

1. **One Canonical Category (`EVRA-DOC-130`):** Every `EVRA-COMP-NNN` belongs to **one and only one** canonical category (`CAT-001`–`CAT-050`). Related categories and composition edges are listed separately (`Sec. 10`) without sharing ownership.
2. **Component vs. Sub-Component:**
   * Compound sub-parts sharing implicit context with a root parent (e.g., `DialogTrigger`, `DialogContent`, `DialogTitle`, `DialogActions`) are documented **inside their parent's specification** (`Dialog` -> `EVRA-COMP-xxx`) rather than minting separate standalone `EVRA-COMP-NNN` IDs unless independently reusable across unrelated widgets (e.g., `Portal` and `FocusScope` have standalone Infrastructure specs; `Table`/`DataTable` vs `Option`/`Select` resolved cleanly in M2.2).
   * Standalone named variants with distinct responsibilities and contracts (`Button` vs `IconButton` vs `ToggleButton`, `Input` vs `Textarea`, `Dialog` vs `AlertDialog`, `Calendar` vs `EventCalendar`) receive separate canonical `EVRA-COMP-NNN` IDs in M2.2 under their approved category.
3. **Permanent `OUT_OF_SCOPE` Guard (`EVRA-DOC-009`, `DEC-P3-M1-003`):** Business-domain entities (including `ProductCard` from `SRC-003` L576) are **never** assigned an `EVRA-COMP-NNN` ID.
4. **Provenance Discipline (`Section 5` & `SRC-003`):** Every component specification records exact provenance:
   * `SOURCE_DERIVED` — Symbol explicitly named in `SRC-003` (`41` tracked symbols) or `SRC-002`.
   * `SOURCE_ADAPTED` — Refined or disambiguated from a `SRC-003` concept (e.g., `CalendarHeaderControls` clarifying L571 `Navigation`).
   * `NEW_CANONICAL` — Representative or derived component authored in M1/M2 to complete an approved category family, accompanied by explicit inclusion rationale.

---

## 3. Naming & File-Path Conventions (`CBR-001`, `ADR-007`)

* **Component Export Identifier:** `PascalCase` (`Button`, `IconButton`, `AlertDialog`, `DataTable`).
* **Compound Exports:** Support both parent-prefixed exports (`DialogRoot`, `DialogContent`) and namespace dot access (`Dialog.Content`) (`EVRA-DOC-048` Sec. 3).
* **Subpath & Directory Slug:** Lowercase `kebab-case` (`button`, `icon-button`, `alert-dialog`).
* **Shared Prop Names (`CBR-002`, `FR-004`):** Standardized vocabulary (`variant`, `color`, `size`, `disabled`, `loading`, `value`, `defaultValue`, `onChange`, `open`, `defaultOpen`, `onOpenChange`, `children`) — **prohibits** component-prefixed duplicates (`buttonSize`, `isDialogOpen`).
* **Specification File Naming (`03-component-specifications/`):**
  `docs/03-component-catalogue/phase-m2-component-specifications/03-component-specifications/<domain-dir>/EVRA-COMP-<NNN>-<slug>.md`
  *(Example path format only: `01-foundation/EVRA-COMP-001-button.md`.)*

---

## 4. Package & Subpath Ownership Mapping (`EVRA-ADR-001`, `EVRA-ADR-009`)

| Layer in Component Spec | Allowed Public Package Proposal | Notes / Constraints |
|---|---|---|
| Platform-agnostic contracts & state models | `@evra-ui/core` | Zero DOM, CSS, RN, `@evra-ui/tokens`, or `@evra-ui/theme` dependencies |
| Design token dictionaries | `@evra-ui/tokens` | Layer 1 + Layer 2 only (`ADR-006`) |
| Theme schema, `createTheme`, `calculateContrastRatio` | `@evra-ui/theme` | Pure TS + `themeCacheKey` serializer (`ADR-005`, `006`) |
| Web headless primitives (`HEADLESS_AND_STYLED` Tier 3) | `@evra-ui/headless-web` | DOM, keyboard, `FocusScope`, `Portal`, WAI-ARIA |
| Native headless primitives (`HEADLESS_AND_STYLED` Tier 3) | `@evra-ui/native/headless` *(7-pkg subpath per `ADR-001`)* | Zero-style RN `Pressable`, `Modal`/`onRequestClose`, `hitSlop`, `AccessibilityInfo` |
| Web styled components (`@evra-ui/react`) | `@evra-ui/react`, `./<comp>`, `./server` *(if stateless RSC)* | CSS Modules + `--evra-<comp>-*` vars inside `@layer evra` |
| Native styled components (`@evra-ui/native`) | `@evra-ui/native`, `./<comp>` | `StyleSheet` + LRU cache |
| Vector iconography (`CAT-004`) | `@evra-ui/icons`, `@evra-ui/icons/native` | `0` Foundation runtime deps; optional `react-native-svg` peer |
