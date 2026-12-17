# EVRA UI 50-Category Taxonomy Validation

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-013` |
| **Title** | EVRA UI 50-Category Taxonomy Validation |
| **Version** | `1.4.0` |
| **Status** | `APPROVED` *(Phase 00.8 `APPROVED` history & `BLOCKED` `SRC-003` audit preserved; Formal Phase 03 M1.2 Ratification `APPROVED` `2026-12-17`)* |
| **Approved Date** | `2026-12-17` *(M1.2 Ratification; prior Phase 00.8 audit approved `2026-12-16`)* |
| **Approved By** | Maintainer (`Ezhil` — `MANUAL` approval: `DEC-P3-M1-001`, `DEC-P3-M1-002`, `DEC-P3-M1-003`) |
| **Phase** | `00` *(Reconciled in Phase 03 M1 & formally ratified in M1.2 — `2026-12-17`)* |
| **Created Date** | `2026-12-16` |
| **Updated Date** | `2026-12-17` |
| **Purpose** | Extract, audit, and validate EVRA UI's planned 50-category component taxonomy directly from `UI Component Categories.txt` (`SRC-003`), separating verified source facts from missing upstream specifications and proposed corrections. |
| **Scope** | Phase 00 source-evidence taxonomy validation for `SRC-003`; does not create a runtime component registry or invent missing categories. |
| **Related Documents** | [00-PROJECT-OVERVIEW.md](./00-PROJECT-OVERVIEW.md), [02-PRODUCT-SCOPE-AND-GOALS.md](./02-PRODUCT-SCOPE-AND-GOALS.md), [03-SOURCE-INPUT-REGISTER.md](./03-SOURCE-INPUT-REGISTER.md), [04-ARCHITECTURE-BASELINE.md](./04-ARCHITECTURE-BASELINE.md), [05-ASSUMPTIONS-AND-CONSTRAINTS.md](./05-ASSUMPTIONS-AND-CONSTRAINTS.md), [07-DOCUMENTATION-GOVERNANCE.md](./07-DOCUMENTATION-GOVERNANCE.md), [PHASE-00-COMPLETION-REPORT.md](./PHASE-00-COMPLETION-REPORT.md), [PHASE-00-REVIEW-REPORT.md](./PHASE-00-REVIEW-REPORT.md) |

---

## 1. Document Control

* **Authoring Role:** Senior Software Architect & Technical Documentation Auditor
* **Authoritative Baseline:** EVRA UI Phase 00 Approved Architecture (`EVRA-DOC-005`) and Documentation Governance (`EVRA-DOC-008`)
* **Document Status:** `APPROVED` (`2026-12-17` Formal Phase 03 M1.2 Ratification; Phase 00.8 `APPROVED` `2026-12-16` and M1 `IN_REVIEW` history preserved)
* **Taxonomy Validation Status:** **`APPROVED` / `VALIDATED` (Phase 03 M1.2 — `2026-12-17`)** *(Historical Phase 00 status was `BLOCKED` / Not Validated because `0` numbered categories existed in `SRC-003`; Phase 03 `M1` authored `CAT-001`–`CAT-050`, `M1.1` completed independent validation across `EVRA-DOC-133`–`139`, and Maintainer `Ezhil` formally accepted `DEC-P3-M1-001`–`003`, approving `EVRA-DOC-120`–`146`)*
* **Repository Context:** `dev/create-document` (`71b634dc7e16d8a353fa11004270dbd14d3e518b`)

---

## 2. Purpose and Scope

This document audits `UI Component Categories.txt` (`SRC-003`) to determine whether the repository has an authoritative, complete, non-overlapping 50-category component taxonomy ready for Phase 03 (`docs/03-component-catalogue/`) and Phase 04 (`docs/04-component-specifications/`). Per EVRA UI governance (`EVRA-DOC-008`), **no category names, descriptions, or component memberships are fabricated** to fill gaps in the source document.

---

## 3. Source References

* **Primary Source (`SRC-003`):** [UI Component Categories.txt](../resource/UI%20Component%20Categories.txt) (`# EVRA UI — Foundation Engineering Blueprint`)
* **Secondary Architecture Source (`SRC-002`):** [Creating a UI Library.txt](../resource/Creating%20a%20UI%20Library.txt) (`# Step 1: System design for your React UI library`)
* **Unresolved Upstream Citation Found Inside `SRC-003`:** `<FileCite ref_id="turn0file2"/>` (`SRC-003` line 24), described as *"The existing architecture documents"* establishing the cross-platform rule and presumably accompanying or preceding the 50-category planning baseline (`SRC-003` line 87: *"We will retain the 50-category catalogue as the planning baseline"*).

---

## 4. Source Inspection Evidence

| Attribute | Observed Evidence |
|---|---|
| **Exact File Path** | `D:\learning\evra-ui\docs\resource\UI Component Categories.txt` (committed at `98416e9`) |
| **Availability** | `AVAILABLE` (transferred into repo root by maintainer via conversation attachment) |
| **Inspection Status** | `INSPECTED` (complete line-by-line read of lines `1`–`800` and `801`–`877`) |
| **File Size** | `24,237` bytes |
| **Actual Line Count** | `877` lines |
| **Document Title** | `# EVRA UI — Foundation Engineering Blueprint` (line 1) |
| **Document Structure** | Intro architecture summary (lines 1–27) + Sections `1`–`13` (lines 28–877) |

### Critical Structural Finding
Although named `UI Component Categories.txt`, the file's actual content is **`EVRA UI — Foundation Engineering Blueprint`**, an architectural and planning blueprint that **references** a 50-category catalogue rather than enumerating all 50 numbered categories:
* Line 14: `Scope | Complete 50-category ecosystem`
* Line 87: `We will retain the 50-category catalogue as the planning baseline.`
* Lines 91–100: Eight-domain range summary table (`01–06` through `44–50`)
* Line 755 (Milestone M1): `M1 | Component taxonomy | 50-category catalogue`
* Line 838 (Checklist item 1): `"Define all 50 component categories"`
* Line 858: `The next engineering task should be M1 + M2: the complete EVRA UI Component Inventory and Specification Catalogue.`

---

## 5. Taxonomy Overview

`SRC-003` establishes:
1. A planning target of **50 component categories** organized across **8 engineering domains** (`SRC-003` lines 87–100).
2. A **single canonical category rule** (`SRC-003` line 102): *"each component gets one canonical category, even if it can be used elsewhere... This prevents duplicate implementations and inconsistent exports."*
3. A planned TypeScript `component-registry` concept (`SRC-003` Section 4, lines 240–375) segmented into 8 domain modules (`foundation.ts`, `forms.ts`, `navigation.ts`, `data-display.ts`, `feedback.ts`, `advanced-layout.ts`, `specialized.ts`, `infrastructure.ts`).

---

## 6. Domain Summary

Extracted verbatim from `SRC-003` Section 2 (`Establish the complete component taxonomy`, lines 89–100):

| Domain | Source Category Range | Expected Count from Range | Main Responsibility (`SRC-003` Verbatim) | Explicit Numbered Categories Found in `SRC-003` | Domain Validation Status |
|---|---:|---:|---|---:|---|
| `Foundation` | `01–06` | `6` | `Basic building blocks` | `0` numbered (`1` slug `buttons` in Sec. 4B) | `BLOCKED` (categories `01–06` `NOT_SPECIFIED_IN_SOURCE`) |
| `Forms` | `07–14` | `8` | `User input and validation` | `0` numbered (`1` slug `selection` in Sec. 4B) | `BLOCKED` (categories `07–14` `NOT_SPECIFIED_IN_SOURCE`) |
| `Navigation` | `15–17` | `3` | `Application navigation` | `0` | `BLOCKED` (categories `15–17` `NOT_SPECIFIED_IN_SOURCE`) |
| `Data display` | `18–23` | `6` | `Presenting information` | `0` numbered (`2` names `Data Tables`, `Data Visualization` in Sec. 2) | `BLOCKED` (categories `18–23` `NOT_SPECIFIED_IN_SOURCE`) |
| `Feedback` | `24–29` | `6` | `System feedback and interactions` | `0` | `BLOCKED` (categories `24–29` `NOT_SPECIFIED_IN_SOURCE`) |
| `Advanced layout` | `30–35` | `6` | `Complex application layouts` | `0` | `BLOCKED` (categories `30–35` `NOT_SPECIFIED_IN_SOURCE`) |
| `Specialized` | `36–43` | `8` | `Domain-specific functionality` | `0` numbered (`2` names `Date and Time`, `Scheduling` in Sec. 2) | `BLOCKED` (categories `36–43` `NOT_SPECIFIED_IN_SOURCE`) |
| `Infrastructure` | `44–50` | `7` | `Providers, accessibility and utilities` | `0` numbered (`2` names `DOM Utilities`, `Providers` in Sec. 2) | `BLOCKED` (categories `44–50` `NOT_SPECIFIED_IN_SOURCE`) |
| **Total** | **`01–50`** | **`50`** | `8` domains | **`0` numbered / `8` unnumbered example references** | **`BLOCKED`** |

---

## 7. Complete 50-Category Inventory

### 7.1 Numbered Slots `01`–`50` Audit

Every slot `01`–`50` is recorded strictly according to whether `SRC-003` supplies a numbered category definition:

| Category # | Expected Domain (`SRC-003` L91–100) | Source Category Name | Source Line Ref | Validation Status |
|---|---|---|---|---|
| `01`–`06` | `Foundation` | `NOT_SPECIFIED_IN_SOURCE` | `SRC-003` L93 (range only) | `BLOCKED` |
| `07`–`14` | `Forms` | `NOT_SPECIFIED_IN_SOURCE` | `SRC-003` L94 (range only) | `BLOCKED` |
| `15`–`17` | `Navigation` | `NOT_SPECIFIED_IN_SOURCE` | `SRC-003` L95 (range only) | `BLOCKED` |
| `18`–`23` | `Data display` | `NOT_SPECIFIED_IN_SOURCE` | `SRC-003` L96 (range only) | `BLOCKED` |
| `24`–`29` | `Feedback` | `NOT_SPECIFIED_IN_SOURCE` | `SRC-003` L97 (range only) | `BLOCKED` |
| `30`–`35` | `Advanced layout` | `NOT_SPECIFIED_IN_SOURCE` | `SRC-003` L98 (range only) | `BLOCKED` |
| `36`–`43` | `Specialized` | `NOT_SPECIFIED_IN_SOURCE` | `SRC-003` L99 (range only) | `BLOCKED` |
| `44`–`50` | `Infrastructure` | `NOT_SPECIFIED_IN_SOURCE` | `SRC-003` L100 (range only) | `BLOCKED` |

*(No individual slot `01` through `50` has an assigned category name or number in `SRC-003`.)*

### 7.2 Unnumbered Category Names & Slugs Incidentally Referenced in `SRC-003` Examples

Eight category names or slugs appear inside illustrative examples in `SRC-003`, without assigned category numbers `01`–`50`:

| Extracted Label | Form in `SRC-003` | Domain Indicated in Source | Example Component(s) Linked in Source | Source Line Ref | Status |
|---|---|---|---|---|---|
| `Buttons` / `buttons` | Display name (`Sec. 3`) & slug (`Sec. 4B`) | `foundation` (`Sec. 4B` L320, L331) | `Button`, `IconButton` | L131, L319, L330 | `REQUIRES_CLARIFICATION` (unnumbered) |
| `selection` | Registry slug (`Sec. 4B`) | `forms` (`Sec. 4B` L343) | `Checkbox` | L342 | `REQUIRES_CLARIFICATION` (unnumbered) |
| `Date and Time` | Category name (`Sec. 2`) | `NOT_SPECIFIED_IN_SOURCE` (likely `Specialized`) | `Calendar` | L106 | `REQUIRES_CLARIFICATION` (unnumbered) |
| `Scheduling` | Category name (`Sec. 2`) | `NOT_SPECIFIED_IN_SOURCE` (likely `Specialized`) | `EventCalendar` | L107 | `REQUIRES_CLARIFICATION` (unnumbered) |
| `Data Tables` | Category name (`Sec. 2`) | `NOT_SPECIFIED_IN_SOURCE` (likely `Data display`) | `DataTable` | L108 | `REQUIRES_CLARIFICATION` (unnumbered) |
| `Data Visualization` | Category name (`Sec. 2`) | `NOT_SPECIFIED_IN_SOURCE` (likely `Data display` or `Specialized`) | `ChartTooltip` | L109 | `REQUIRES_CLARIFICATION` (unnumbered) |
| `DOM Utilities` | Category name (`Sec. 2`) | `NOT_SPECIFIED_IN_SOURCE` (likely `Infrastructure`) | `Portal` | L110 | `REQUIRES_CLARIFICATION` (unnumbered) |
| `Providers` | Category name (`Sec. 2`) | `NOT_SPECIFIED_IN_SOURCE` (likely `Infrastructure`) | `ThemeProvider` | L111 | `REQUIRES_CLARIFICATION` (unnumbered) |

---

## 8. Exact Category Descriptions

* For the 50 numbered categories `01`–`50`: **`NOT_SPECIFIED_IN_SOURCE`**.
* Only domain-level descriptions exist (`Basic building blocks`, `User input and validation`, `Application navigation`, `Presenting information`, `System feedback and interactions`, `Complex application layouts`, `Domain-specific functionality`, `Providers, accessibility and utilities` — `SRC-003` lines 93–100).

---

## 9. Component Memberships

Every component explicitly named in `SRC-003` examples is recorded below without inventing missing members or canonical categories:

| Component Name (`SRC-003` Verbatim) | Category / Domain Mentioned in `SRC-003` | Description / Role in `SRC-003` | Source Line Ref |
|---|---|---|---|
| `Calendar` | `Date and Time` (domain `NOT_SPECIFIED_IN_SOURCE`) | Canonical category example; also listed as dependency of `DatePicker` | L106, L571 |
| `EventCalendar` | `Scheduling` (domain `NOT_SPECIFIED_IN_SOURCE`) | Canonical category example | L107 |
| `DataTable` | `Data Tables` (domain `NOT_SPECIFIED_IN_SOURCE`) | Canonical category example; composes `Table`, `Checkbox`, `Pagination` | L108, L574 |
| `ChartTooltip` | `Data Visualization` (domain `NOT_SPECIFIED_IN_SOURCE`) | Canonical category example | L109 |
| `Portal` | `DOM Utilities` (domain `NOT_SPECIFIED_IN_SOURCE`) | Canonical category example; also listed as dependency of `Dialog` | L110, L572 |
| `ThemeProvider` | `Providers` (domain `NOT_SPECIFIED_IN_SOURCE`) | Canonical category example | L111 |
| `Button` | `buttons` / `foundation` | `"Triggers an action."` (`styled`); M10 initial component | L125, L317–325, L529, L652, L764 |
| `IconButton` | `buttons` / `foundation` | `"A button containing an icon."` (`styled`); depends on `Icon`, `Button` | L328–337, L567, L652 |
| `Checkbox` | `selection` / `forms` | `"A binary selection control."` (`both`); M10 initial component | L340–350, L574, L651, L764 |
| `Icon` | `NOT_SPECIFIED_IN_SOURCE` | Dependency of `IconButton`, `Button` | L337, L537, L567 |
| `Spinner` | `NOT_SPECIFIED_IN_SOURCE` | Dependency example for `Button` | L542 |
| `TextField` | `NOT_SPECIFIED_IN_SOURCE` | Composes `Input`, `FormLabel`, `FormHelperText` | L568 |
| `Input` | `NOT_SPECIFIED_IN_SOURCE` | Dependency of `TextField`, `Autocomplete`; M10 initial component | L568, L570, L764 |
| `FormLabel` | `NOT_SPECIFIED_IN_SOURCE` | Dependency of `TextField` | L568 |
| `FormHelperText` | `NOT_SPECIFIED_IN_SOURCE` | Dependency of `TextField` | L568 |
| `Select` | `NOT_SPECIFIED_IN_SOURCE` | Composes `Popover`, `List`, `Option`; `Headless + Styled` example | L569, L651, L679 |
| `Popover` | `NOT_SPECIFIED_IN_SOURCE` | Dependency of `Select`, `Autocomplete`, `DatePicker` | L569–571 |
| `List` | `NOT_SPECIFIED_IN_SOURCE` | Dependency of `Select`, `Autocomplete` | L569–570 |
| `Option` | `NOT_SPECIFIED_IN_SOURCE` | Dependency of `Select` | L569 |
| `Autocomplete` | `NOT_SPECIFIED_IN_SOURCE` | Composes `Input`, `Popover`, `List` | L570 |
| `DatePicker` | `NOT_SPECIFIED_IN_SOURCE` | Composes `Popover`, `Calendar`, `Navigation` | L571 |
| `Navigation` | `NOT_SPECIFIED_IN_SOURCE` | Listed as dependency of `DatePicker` | L571 |
| `Dialog` | `NOT_SPECIFIED_IN_SOURCE` | Composes `Portal`, `FocusScope`, `Overlay`; `Headless + Styled` & folder example | L572, L612–640, L651, L657–675, L679 |
| `FocusScope` | `NOT_SPECIFIED_IN_SOURCE` | Dependency of `Dialog` | L572 |
| `Overlay` | `NOT_SPECIFIED_IN_SOURCE` | Dependency of `Dialog` | L572 |
| `AlertDialog` | `NOT_SPECIFIED_IN_SOURCE` | Composes `Dialog`, `Button` | L573 |
| `Table` | `NOT_SPECIFIED_IN_SOURCE` | Dependency of `DataTable` | L574 |
| `Pagination` | `NOT_SPECIFIED_IN_SOURCE` | Dependency of `DataTable` | L574 |
| `FileUpload` | `NOT_SPECIFIED_IN_SOURCE` | Composes `Button`, `Progress`, `Dropzone` | L575 |
| `Progress` | `NOT_SPECIFIED_IN_SOURCE` | Dependency of `FileUpload` | L575 |
| `Dropzone` | `NOT_SPECIFIED_IN_SOURCE` | Dependency of `FileUpload` | L575 |
| `ProductCard` | `NOT_SPECIFIED_IN_SOURCE` | Composes `Card`, `Image`, `Typography`, `Button` (domain-specific example!) | L576 |
| `Card` | `NOT_SPECIFIED_IN_SOURCE` | `Styled only` example; dependency of `ProductCard` | L576, L650 |
| `Image` | `NOT_SPECIFIED_IN_SOURCE` | Dependency of `ProductCard` | L576 |
| `Typography` | `NOT_SPECIFIED_IN_SOURCE` | `Styled only` example; dependency of `ProductCard`; M10 initial component | L576, L650, L764 |
| `Box` | `NOT_SPECIFIED_IN_SOURCE` | `Styled only` example; M10 initial component | L650, L764 |
| `Divider` | `NOT_SPECIFIED_IN_SOURCE` | `Styled only` example; static component test note | L650, L747 |
| `Tabs` | `NOT_SPECIFIED_IN_SOURCE` | `Headless + Styled` example | L651 |
| `ToggleButton` | `NOT_SPECIFIED_IN_SOURCE` | `Styled with optional behavior` example | L652 |
| `Combobox` | `NOT_SPECIFIED_IN_SOURCE` | Complex accessibility primitive example | L679 |
| `Menu` | `NOT_SPECIFIED_IN_SOURCE` | Complex accessibility primitive example | L679 |

*(41 component/primitive symbols appear across illustrative examples in `SRC-003`; complete per-category membership for all 50 categories is `NOT_SPECIFIED_IN_SOURCE`.)*

---

## 10. Platform Applicability

* `SRC-003` targets **Web (`React`, `Next.js`) + Native (`React Native`, `Expo`)** (`SRC-003` lines 15, 222–226, 269–271).
* Explicit per-example platform observations in `SRC-003`:
  * `Button`, `IconButton`, `Checkbox`: `["web", "native"]` (`SRC-003` lines 135, 322, 333, 345).
  * `Portal` -> `DOM Utilities` (`SRC-003` line 110): implies web-DOM-centric utility; native modal/portal equivalence is not defined in `SRC-003`.
  * `Dropzone` (`SRC-003` line 575): web drag-and-drop semantics vs. native file picker differences are `NOT_SPECIFIED_IN_SOURCE`.
  * Remaining categories (`01–50`): per-category platform applicability is `NOT_SPECIFIED_IN_SOURCE`.

---

## 11. Dependencies

* **Registry Dependency Rules (`SRC-003` lines 580–588):**
  1. Core cannot depend on components.
  2. Tokens cannot depend on components.
  3. Theme cannot depend on styled components.
  4. Primitives cannot depend on styled components.
  5. Components can compose lower-level components.
  6. Shared components must not import platform-specific implementations.
  7. Avoid circular dependencies.
* **Illustrative Component Composition Edges (`SRC-003` lines 337, 527–577):** `Button -> Icon, Spinner`; `IconButton -> Button, Icon`; `TextField -> Input, FormLabel, FormHelperText`; `Select -> Popover, List, Option`; `Autocomplete -> Input, Popover, List`; `DatePicker -> Popover, Calendar, Navigation`; `Dialog -> Portal, FocusScope, Overlay`; `AlertDialog -> Dialog, Button`; `DataTable -> Table, Checkbox, Pagination`; `FileUpload -> Button, Progress, Dropzone`; `ProductCard -> Card, Image, Typography, Button`.
* **Category-Level Dependency Matrix across `01–50`:** `NOT_SPECIFIED_IN_SOURCE`.

---

## 12. Duplicate and Overlap Analysis

1. **Duplicate Category Numbers / Duplicate Category Names across `01–50`:** `NOT_VERIFIED` — numbered category entries `01`–`50` are absent from `SRC-003`.
2. **Domain Overlap / Ambiguity in `SRC-003` Examples:**
   * `Data Visualization` (`ChartTooltip`, line 109) vs. `Data display` domain (`18–23`) vs. `Specialized` domain (`36–43`): `SRC-003` does not state which domain owns `Data Visualization`.
   * `DOM Utilities` (`Portal`, line 110): `DOM` naming biases an `Infrastructure` (`44–50`) category toward Web despite EVRA UI's cross-platform mandate.
   * `DatePicker` (`line 571`) depends on `Navigation` alongside `Calendar` (`Date and Time`, line 106): ambiguous whether `Navigation` refers to a sub-primitive or the Navigation domain (`15–17`).
   * `Button` vs. `IconButton` (`lines 317–338, 567`): both placed in `buttons`, with `IconButton` depending on `Button` in Section 6 but `IconButton` depending only on `Icon` in Section 4B (`line 337`) — internal source inconsistency!

---

## 13. Missing and Ambiguous Information

1. **Complete 50-Category List Missing (`CRITICAL`):** `SRC-003` does not enumerate categories `01` through `50`; it references an unattached upstream context (`<FileCite ref_id="turn0file2"/>`) and lists `"Define all 50 component categories"` as an uncompleted Milestone M1 task (`lines 755, 838`).
2. **Missing Upstream Document (`turn0file2`):** Cited at line 24 (`<FileCite ref_id="turn0file2"/>`), not present in repository or attachments.
3. **Internal Classification Schema Mismatch (`SRC-003` L273 vs. L648):** Section 4A uses `ComponentLayer = "styled" | "headless" | "both"`, whereas Section 8 uses `"Styled only"`, `"Headless + Styled"`, and `"Styled with optional behavior"`.
4. **Inconsistent Dependency Example (`IconButton`):** Section 4B lists `dependencies: ["Icon"]` (`line 337`), whereas Section 6 lists `Button, Icon` (`line 567`).
5. **Cross-Platform Action Event Ambiguity (`line 517`):** `SRC-003` proposes `onPress` as the common action callback across web and native without reconciling web `onClick` ergonomics.
6. **Domain Component Scope Leak (`line 576`):** `ProductCard` appears in Section 6 composition examples, conflicting with EVRA UI's domain-agnostic library boundary (`EVRA-DOC-009`).

---

## 14. Naming Consistency

* **Mixed Casing in Category References:** `SRC-003` uses Title Case display names in Section 2/3 (`Date and Time`, `Scheduling`, `Data Tables`, `Data Visualization`, `DOM Utilities`, `Providers`, `Buttons`) and lowercase slugs in Section 4B (`buttons`, `selection`).
* **Domain Naming:** `SRC-003` uses `Data display` / `Advanced layout` (sentence case) in Section 2 and kebab-case filenames (`data-display.ts`, `advanced-layout.ts`) in Section 4.
* **Documentation Folder Naming (`SRC-003` lines 817–820):** References `docs/architecture/`, `docs/specifications/`, `docs/component-catalogue/`, which differs from EVRA UI's governed `docs/00-overview/`..`08-audit/` numbering (`EVRA-DOC-008`).

---

## 15. Architecture Compatibility

| `SRC-003` Proposal | EVRA UI Baseline (`EVRA-DOC-005` / `008` / `009`) | Compatibility |
|---|---|---|
| 8-domain structural grouping (`01–50`) & single canonical category rule (L87–113) | Planned 50-category ecosystem (`EVRA-DOC-003`) | `ALIGNED` (8-domain structure; 50 categories pending M1/source) |
| Spec-first component specification template & `component-registry` concept (Sec. 3–4) | Specification-first workflow (`EVRA-DOC-008`) | `ALIGNED` (deferred to Phase 03–05) |
| Shared `core` contracts without `react-dom`/`react-native` imports + dependency rules (Sec. 5–6) | Shared foundations vs. Web/Native separation (`EVRA-DOC-005`) | `ALIGNED` |
| 3-tier classification in Sec. 8 (`Styled only`, `Headless + Styled`, `Styled with optional behavior`) | `STYLED_ONLY`, `HEADLESS_AND_STYLED`, `STYLED_WITH_BASIC_BEHAVIOR` | `ALIGNED` (Sec. 4A `"headless"` slug conflicts with Sec. 8) |
| `Dialog` diagram placing `Focus management` & `Keyboard handling` inside `Headless Primitive` above `Platform adapter` (L666–674) | DOM focus & keyboard handling belong in Web Platform Adapter (`EVRA-DOC-005` Sec. 3.1) | `CONFLICT` (must keep DOM focus/keyboard in platform adapters) |
| 13-package monorepo layout (`core`, `types`, `tokens`, `theme`, `theme-web`, `theme-native`, etc., L788–827) | Package naming & boundaries deferred to Phase 02 ADRs | `DEFERRED` |
| `onPress` universal web+native callback (L517) | Platform-specific event handling (`onClick` vs `onPress` undecided) | `REQUIRES_CLARIFICATION` / `DEFERRED` |
| `ProductCard` e-commerce component (L576) | Library excludes domain-specific business components (`EVRA-DOC-009`) | `CONFLICT` |
| `docs/architecture/` etc. folder layout (L817–820) | `docs/00-overview/`..`08-audit/` (`EVRA-DOC-008`) | `OUTDATED` / `SUPERSEDED` |

---

## 16. Proposed Corrections (Strictly Separated from Source Facts)

The following recommendations are **proposed** for Phase 01–04 governance and are **not** ratified decisions:
1. **Resolve the 50-Category List (`M1`):** Either recover `turn0file2` (if an upstream 50-category table exists externally) or formally author and approve the 50-category taxonomy in Phase 03 (`docs/03-component-catalogue/`) using `SRC-003`'s 8-domain ranges.
2. **Align `ComponentLayer` Type (`Sec. 4A`) to 3-Tier Baseline:** Map future registry types to `STYLED_ONLY`, `STYLED_WITH_BASIC_BEHAVIOR`, and `HEADLESS_AND_STYLED` rather than `"styled" | "headless" | "both"`.
3. **Rename `DOM Utilities` (`L110`) to Platform-Neutral Category (e.g., `Portals & Overlays` or `Runtime Utilities`):** Avoids web-only naming under `Infrastructure` when native equivalents exist.
4. **Remove `ProductCard` (`L576`) from Core Library Scope:** Keep domain-specific cards in consumer apps or demo playgrounds (`EVRA-DOC-009`).
5. **Preserve `EVRA-DOC-005` Boundary in `Dialog`:** Keep DOM focus-trapping and keyboard listeners in the Web adapter while sharing open/closed state models.

---

## 17. Unresolved Questions

* **`Q-005` (`APPROVED` Maintainer Decision — `2026-12-16`):** Option A approved in Phase 00.8 ([05-ASSUMPTIONS-AND-CONSTRAINTS.md](./05-ASSUMPTIONS-AND-CONSTRAINTS.md#6-maintainer-decision-record--q-005-approved)): defer authoring and validating all 50 individual component category names and descriptions to `Phase 03 -> Milestone M1 -> docs/03-component-catalogue/`, preserving the 8 verified domain ranges (`01–50`). Note: this approval is a deferral, **not** taxonomy validation.
* **`Q-019` (`onPress` vs. `onClick`):** Should cross-platform interactive components expose `onPress` on web alongside `onClick`, or use platform-idiomatic handlers (`onClick` on web, `onPress` on native)?
* **`Q-020` (`ComponentLayer` vs. 3-Tier Classification):** Confirm aligning future registry schemas to `STYLED_ONLY` / `STYLED_WITH_BASIC_BEHAVIOR` / `HEADLESS_AND_STYLED`.
* **`Q-021` (`ProductCard` & Complex Deferred Components):** Confirm `ProductCard` belongs only in demo apps and clarify Phase 03 inclusion/deferral for `DataTable`, `ChartTooltip`, `EventCalendar`, `FileUpload`, and `Dropzone`.

---

## 18. Validation Methodology

1. Read `UI Component Categories.txt` (`SRC-003`) completely (lines `1`–`877`, `24,237` bytes).
2. Checked whether explicit numbered category headings `01`–`50` exist anywhere in `SRC-003`.
3. Verified the 8-domain range table (`01–06`, `07–14`, `15–17`, `18–23`, `24–29`, `30–35`, `36–43`, `44–50`, sum = `50`).
4. Extracted all incidentally named categories/slugs (`8`) and illustrative component names (`41`) with exact line citations.
5. Cross-checked `SRC-003` architecture, layers, dependencies, and component examples against `EVRA-DOC-005`, `008`, and `009`.

---

## 19. Validation Results

| Validation Criterion | Result | Evidence |
|---|---|---|
| **Source File Inspected Completely** | `PASS` | `UI Component Categories.txt` (`877` lines, `24,237` bytes) read in full |
| **8-Domain Range Structure Extracted** | `PASS` | All 8 domains (`01–06` through `44–50`, total `50`) present in `SRC-003` lines 91–100 |
| **50 Numbered Categories Extracted** | **`FAIL / BLOCKED`** | `0` of `50` numbered categories are enumerated in `SRC-003`; `"Define all 50 component categories"` is listed as future M1 task (`line 755`, `line 838`) |
| **Category Numbering & Duplicate Check (`01`–`50`)** | **`BLOCKED`** | Cannot validate numbering or duplicates when numbered categories `01`–`50` are `NOT_SPECIFIED_IN_SOURCE` |
| **Zero Invented Categories / Members** | `PASS` | All 50 numbered slots marked `NOT_SPECIFIED_IN_SOURCE`; only verbatim examples from `SRC-003` extracted |
| **Overall Taxonomy Validation Status** | **`BLOCKED`** / **Not Validated** | **Taxonomy is NOT validated.** (1) Eight domain ranges verified (`01–50`); (2) Fifty category-number slots reserved; (3) Zero individually enumerated categories in `SRC-003` (`NOT_SPECIFIED_IN_SOURCE`); (4) Category enumeration deferred to Phase 03 `M1` under `APPROVED` `Q-005` (`2026-12-16`); (5) Numbering, overlap, duplication, and category-level validation remain pending in Phase 03 `M1`. |

---

## 20. Review and Approval Requirements

1. **Document Governance Status:** `APPROVED` (`2026-12-16` Phase 00.8 source audit history preserved; `v1.4.0` formally **`APPROVED`** `2026-12-17` under M1.2 Maintainer ratification `DEC-P3-M1-001`–`003`).
2. **Taxonomy Validation Status:** Historical Phase 00 `BLOCKED` record (`SRC-003` missing slots `01–50`), `Q-005` deferral history (`2026-12-16`), Phase 03 `M1` execution history (`EVRA-DOC-120`–`132`), and `M1.1` independent review (`EVRA-DOC-133`–`139`) are preserved intact. Authoritative status is now **`APPROVED` / `VALIDATED` (`2026-12-17`)** under `DEC-P3-M1-001`–`003`.

---

## 21. Phase 03 Milestone M1 Resolution & Authoritative 50-Category Inventory (`2026-12-17`)

Per `Q-005` (`APPROVED` Option A, `2026-12-16`), Phase 03 Milestone `M1` authored and validated the complete 50-category taxonomy (`CAT-001` through `CAT-050`) across the unchanged 8 domains (`EVRA-DOC-120` through `EVRA-DOC-132`) while preserving all Phase 00 `SRC-003` audit findings in Sections 4–19:

| Domain | Reserved Range | M1 Category IDs | Count | Provenance Split | Authoritative M1 Reference |
|---|---|---|---:|---|---|
| Foundation | `01–06` | `CAT-001`–`CAT-006` | `6` | `1` `SOURCE_DERIVED` (`Buttons`), `5` `PROPOSED` | [03-FOUNDATION-CATEGORIES.md](../03-component-catalogue/03-FOUNDATION-CATEGORIES.md) (`EVRA-DOC-122`) |
| Forms | `07–14` | `CAT-007`–`CAT-014` | `8` | `1` `PROPOSED (Source-Adapted)` (`Selection Controls`), `7` `PROPOSED` | [04-FORM-CATEGORIES.md](../03-component-catalogue/04-FORM-CATEGORIES.md) (`EVRA-DOC-123`) |
| Navigation | `15–17` | `CAT-015`–`CAT-017` | `3` | `3` `PROPOSED` | [05-NAVIGATION-CATEGORIES.md](../03-component-catalogue/05-NAVIGATION-CATEGORIES.md) (`EVRA-DOC-124`) |
| Data Display | `18–23` | `CAT-018`–`CAT-023` | `6` | `2` `SOURCE_DERIVED` (`Data Tables`, `Data Visualization`), `4` `PROPOSED` | [06-DATA-DISPLAY-CATEGORIES.md](../03-component-catalogue/06-DATA-DISPLAY-CATEGORIES.md) (`EVRA-DOC-125`) |
| Feedback | `24–29` | `CAT-024`–`CAT-029` | `6` | `6` `PROPOSED` | [07-FEEDBACK-CATEGORIES.md](../03-component-catalogue/07-FEEDBACK-CATEGORIES.md) (`EVRA-DOC-126`) |
| Advanced Layout | `30–35` | `CAT-030`–`CAT-035` | `6` | `6` `PROPOSED` | [08-ADVANCED-LAYOUT-CATEGORIES.md](../03-component-catalogue/08-ADVANCED-LAYOUT-CATEGORIES.md) (`EVRA-DOC-127`) |
| Specialized | `36–43` | `CAT-036`–`CAT-043` | `8` | `2` `SOURCE_DERIVED` (`Date and Time`, `Scheduling`), `6` `PROPOSED` | [09-SPECIALIZED-CATEGORIES.md](../03-component-catalogue/09-SPECIALIZED-CATEGORIES.md) (`EVRA-DOC-128`) |
| Infrastructure | `44–50` | `CAT-044`–`CAT-050` | `7` | `1` `SOURCE_DERIVED` (`Providers`), `1` `PROPOSED (Source-Adapted)` (`Portals & Overlay Layers`), `5` `PROPOSED` | [10-INFRASTRUCTURE-CATEGORIES.md](../03-component-catalogue/10-INFRASTRUCTURE-CATEGORIES.md) (`EVRA-DOC-129`) |
| **Total** | **`01–50`** | **`CAT-001`–`CAT-050`** | **`50`** | **`6` `SOURCE_DERIVED`, `2` `PROPOSED (Source-Adapted)`, `42` `PROPOSED`** | [02-50-CATEGORY-MASTER-CATALOGUE.md](../03-component-catalogue/02-50-CATEGORY-MASTER-CATALOGUE.md) (`EVRA-DOC-121`) |

* **Overview & Audit Package:** [01-M1-COMPONENT-TAXONOMY-OVERVIEW.md](../03-component-catalogue/01-M1-COMPONENT-TAXONOMY-OVERVIEW.md) (`EVRA-DOC-120`), [11-COMPONENT-CATEGORY-OWNERSHIP-MATRIX.md](../03-component-catalogue/11-COMPONENT-CATEGORY-OWNERSHIP-MATRIX.md) (`EVRA-DOC-130`), [12-TAXONOMY-VALIDATION-AND-QUALITY-REPORT.md](../03-component-catalogue/12-TAXONOMY-VALIDATION-AND-QUALITY-REPORT.md) (`EVRA-DOC-131`), [13-M1-COMPLETION-AND-MAINTAINER-REVIEW.md](../03-component-catalogue/13-M1-COMPLETION-AND-MAINTAINER-REVIEW.md) (`EVRA-DOC-132`).

---

## 22. Phase 03 M1.2 Formal Maintainer Ratification (`2026-12-17`)

Following completion of the M1.1 independent review (`EVRA-DOC-133`–`139`), Maintainer (`Ezhil`) issued explicit formal approval on `2026-12-17`:

1. **`DEC-P3-M1-001` (`ACCEPT` — `APPROVED`):** Formally ratifies all `50` component categories (`CAT-001` through `CAT-050`) across the `8` accepted domains (`Foundation: 6`, `Forms: 8`, `Navigation: 3`, `Data Display: 6`, `Feedback: 6`, `Advanced Layout: 6`, `Specialized: 8`, `Infrastructure: 7`), honoring `6` `SOURCE_DERIVED`, `2` `PROPOSED (Source-Adapted)`, and `42` `PROPOSED` entries.
2. **`DEC-P3-M1-002` (`ACCEPT` — `APPROVED`):** Resolves `Q-020` cleanly under `EVRA-ADR-003` (`STYLED_ONLY`, `STYLED_WITH_BASIC_BEHAVIOR`, `HEADLESS_AND_STYLED`), binding architecture classification **per individual component** rather than per category (`M11-FND-001` resolved).
3. **`DEC-P3-M1-003` (`ACCEPT` — `APPROVED`):** Resolves `Q-021`, establishing that canonical taxonomy inclusion does **not** imply Wave-1 implementation priority or release commitment and preserving permanent `OUT_OF_SCOPE` exclusion of `ProductCard` (`EVRA-DOC-009`, `M11-FND-002` resolved).
4. **Approved M1–M1.2 Corpus:** `EVRA-DOC-120`–`132` (`M1`), `EVRA-DOC-133`–`139` (`M1.1` review evidence), `EVRA-DOC-140`–`146` (`M1.2` ratification records), `Q-005` (`RESOLVED — M1 APPROVED` in [05-ASSUMPTIONS-AND-CONSTRAINTS.md](./05-ASSUMPTIONS-AND-CONSTRAINTS.md)), and `EVRA-DOC-013` (`v1.4.0` `APPROVED`). Phase 03 Milestone `M2` remains `NOT_STARTED` awaiting separate Maintainer authorization.
