# EVRA UI — M1 Taxonomy Validation and Quality Report

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-131` |
| **Title** | EVRA UI — M1 Taxonomy Validation and Quality Report |
| **Version** | `1.0.0` |
| **Status** | `APPROVED` |
| **Approved Date** | `2026-12-17` |
| **Approved By** | `Ezhil` *(Maintainer — `DEC-P3-M1-001`, `DEC-P3-M1-002`, `DEC-P3-M1-003`; M1.1 evidence `EVRA-DOC-133`–`139`)* |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Software Architect & Taxonomy Quality Auditor |
| **Reviewer** | Maintainer (`Ezhil` — Approved `2026-12-17`) |
| **Purpose** | Audit the complete 50-category EVRA UI component taxonomy across completeness, domain allocation, naming/slug uniqueness, ownership clarity, Web/Native separation, ADR alignment, source provenance, and QA automation. |
| **Scope** | Validation of `EVRA-DOC-120` through `EVRA-DOC-130` (`CAT-001`–`CAT-050`), reconciliation with `Q-005` & `EVRA-DOC-013`, and identification of open naming/scope decisions for Maintainer review. |
| **Related Documents** | [01-M1-COMPONENT-TAXONOMY-OVERVIEW.md](./01-M1-COMPONENT-TAXONOMY-OVERVIEW.md), [02-50-CATEGORY-MASTER-CATALOGUE.md](./02-50-CATEGORY-MASTER-CATALOGUE.md), [11-COMPONENT-CATEGORY-OWNERSHIP-MATRIX.md](./11-COMPONENT-CATEGORY-OWNERSHIP-MATRIX.md), [13-M1-COMPLETION-AND-MAINTAINER-REVIEW.md](./13-M1-COMPLETION-AND-MAINTAINER-REVIEW.md), [50-CATEGORY-TAXONOMY-VALIDATION.md](../00-overview/50-CATEGORY-TAXONOMY-VALIDATION.md) |
| **Source References** | `SRC-003` (`UI Component Categories.txt`), `SRC-002` (`Creating a UI Library.txt`), `EVRA-ADR-001`, `EVRA-ADR-003`, `EVRA-ADR-005`, `EVRA-ADR-007`, `EVRA-ADR-008`. |

---

## 1. Structural & Semantic Validation Results

### A. Completeness (`CAT-001` – `CAT-050`)
* **Total Categories Defined:** `50` (`CAT-001` through `CAT-050`, numbers `01` through `50`).
* **15 Mandatory Fields Checked Per Category:** Every category across `EVRA-DOC-122`–`129` includes all `15` required specification fields (ID, number, canonical name, kebab-case slug, domain, definition, responsibility, scope/boundaries, representative components, explicit exclusions, related categories, Web applicability, Native applicability, platform classification, and ownership rationale).

### B. Domain Integrity (`SRC-003` Range Alignment)
* **8 Domains Exact Match:** Foundation (`01–06`, `6`), Forms (`07–14`, `8`), Navigation (`15–17`, `3`), Data Display (`18–23`, `6`), Feedback (`24–29`, `6`), Advanced Layout (`30–35`, `6`), Specialized (`36–43`, `8`), Infrastructure (`44–50`, `7`); total = `50`.

### C. Naming Quality & Source Provenance Honesty
* **Provenance Breakdown:**
  * `6` **`[SOURCE_DERIVED]`** verbatim category names from `SRC-003`: `Buttons` (`CAT-003`), `Data Tables` (`CAT-021`), `Data Visualization` (`CAT-023`), `Date and Time` (`CAT-036`), `Scheduling` (`CAT-037`), `Providers` (`CAT-044`).
  * `2` **`[PROPOSED (Source-Adapted)]`** refined names normalizing `SRC-003` labels: `Selection Controls` (`CAT-010`, adapting `SRC-003` L342 `"selection"`) and `Portals & Overlay Layers` (`CAT-045`, adapting `SRC-003` L110 `"DOM Utilities"` per `EVRA-DOC-013` Sec. 16.3).
  * `42` **`[PROPOSED]`** newly authored family names filling unenumerated `SRC-003` domain slots cleanly without false source attribution.
* **Anti-Pattern Avoidance:** Zero categories mirror internal packages (`tokens`, `core`, `theme`, `headless-web`), zero are defined solely by visual style, and `0` duplicate names or duplicate kebab-case slugs occur.

### D. Ownership Quality
* Every one of `SRC-003`'s `41` cited symbols plus expanded canonical primitives has **exactly one** canonical category or explicit `OUT_OF_SCOPE` exclusion (`ProductCard`), with bidirectional exclusion links across boundaries (`Checkbox`/`Switch` vs. `ToggleButton`, `Calendar` vs. `DatePicker`, `Popover` vs. `ChartTooltip`, `Dropzone` vs. `SortableList`, `ErrorBoundary` vs. `ErrorFallback`, `Navigation` in `DatePicker` clarified).

### E. Platform Separation Quality
* Web-first vs. Native-adapted asymmetric controls (`FileUpload`/`Dropzone`, `DataTable`, `SplitPane`, `EventCalendar`, `RichTextEditor`, `Tooltip`/`HoverCard`, `ClientOnly`) are documented explicitly without inventing fake 1-to-1 DOM/RN runtime symmetry (`EVRA-DOC-045`, `EVRA-DOC-046`).

### F. Architecture & ADR Consistency

| Accepted ADR / Baseline | Consistency Check Result | Evidence |
|---|---|---|
| `EVRA-ADR-001` (`ACCEPTED`) | `CONSISTENT` | Categories represent UI component families (`01–50`), never internal `@evra-ui/*` packages; `@evra-ui/icons` dual-entry separation aligns cleanly with `CAT-004` (`Icons`). |
| `EVRA-ADR-003` (`ACCEPTED`) | `CONSISTENT` | All categories support selective 3-tier classification (`STYLED_ONLY`, `STYLED_WITH_BASIC_BEHAVIOR`, `HEADLESS_AND_STYLED`); Infrastructure `CAT-046` honors `REC-013` DOM/Native separation. |
| `EVRA-ADR-005` (`ACCEPTED`) | `CONSISTENT` | `CAT-044` (`Providers` / `ThemeProvider`) and `CAT-049` (`ThemeInitScript` / SSR helpers) match Web root/`display: contents` + Native LRU cache split cleanly. |
| `EVRA-ADR-007` (`ACCEPTED`) | `CONSISTENT` | Zero categories assume runtime `sx` styling; Web `onClick`/`className` vs. Native `onPress`/`style` distinctions preserved (`Q-019`). |
| `EVRA-ADR-008` (`ACCEPTED`) | `CONSISTENT` | `CAT-009` (`Slider`), `CAT-032` (`SplitPane`), `CAT-041` (`SortableList`), `CAT-030` (`AppShell`), and `CAT-047` (`Accessibility Helpers`) embed `WCAG 2.2` `2.4.11`/`2.5.7`/`2.5.8` and VoiceOver/TalkBack/`allowFontScaling` boundaries cleanly. |

---

## 2. Key Findings, Resolutions & Remaining Decisions

| Finding / Question | Classification | Resolution / Status in M1 | Maintainer Action Needed |
|---|---|---|---|
| `M1-FND-001` (`Data Visualization` domain) | `RESOLVED_PROPOSED` | Assigned `CAT-023` (`Data Visualization`) to `Data Display` (`18–23`) because `Data Display` is literally *"Presenting information"* (`SRC-003` L96), resolving `EVRA-DOC-013` Sec. 12 ambiguity. | Confirm placement under `Data Display` (`CAT-023`) vs. `Specialized`. |
| `M1-FND-002` (`DOM Utilities` renaming) | `RESOLVED_PROPOSED` | Adapted `SRC-003` L110 `DOM Utilities` to cross-platform **`CAT-045` `Portals & Overlay Layers`** (`EVRA-DOC-013` Sec. 16.3), preserving `Portal` & `Overlay` canonical ownership cleanly across Web DOM and RN Modal hosts. | Confirm `Portals & Overlay Layers` (`CAT-045`) canonical name. |
| `M1-FND-003` (`DatePicker -> Navigation`) | `RESOLVED` | Clarified that `SRC-003` L571 `Navigation` denotes internal month/year stepper controls owned within `CAT-036` (`Calendar`), avoiding collision with `Navigation` domain (`CAT-015`–`017`). | Acknowledge clarification. |
| `M1-FND-004` (`ProductCard` & Complex Scope — `Q-021`) | `PROPOSED_SPLIT` | Retained explicit **`OUT_OF_SCOPE`** exclusion for `ProductCard` (`EVRA-DOC-009`); categorized `DataTable` (`CAT-021`), `Data Visualization`/`ChartTooltip` (`CAT-023`), `EventCalendar` (`CAT-037`), and `FileUpload`/`Dropzone` (`CAT-013`) in canonical taxonomy while flagging phased implementation wave scoping in `Q-021`. | Ratify `ProductCard` exclusion and release-wave phasing for heavy widgets in `Q-021` (`M2`). |
| `M1-FND-005` (`ComponentLayer` Enum — `Q-020`) | `ALIGNED_OPEN` | Preserved normalized 3-tier classification strings (`STYLED_ONLY`, `STYLED_WITH_BASIC_BEHAVIOR`, `HEADLESS_AND_STYLED`) throughout M1 metadata; registry TypeScript schema confirmation stays queued for M1/M3 (`Q-020`). | Confirm formal `Q-020` closure under `ADR-003`. |

---

## 3. Automated QA Verification Table

| QA Check ID | Verification Scope | Observed Result | Status |
|---|---|---|---|
| `M1-QA-01` | Exactly 50 categories (`CAT-001`–`CAT-050`, `01`–`50`) with `0` missing/duplicate IDs | `50` master categories, `0` missing IDs, `0` `15`-field table omissions | `PASS` |
| `M1-QA-02` | Eight domain counts match `(6, 8, 3, 6, 6, 6, 8, 7)` totaling `50` | Foundation `6/6`, Forms `8/8`, Navigation `3/3`, Data Display `6/6`, Feedback `6/6`, Advanced Layout `6/6`, Specialized `8/8`, Infrastructure `7/7` (`= 50`) | `PASS` |
| `M1-QA-03` | `50` unique canonical names (stripped tags) and `50` unique kebab-case slugs | `50/50` unique names, `50/50` unique valid kebab-case slugs, `0` invalid slugs | `PASS` |
| `M1-QA-04` | Master catalogue (`EVRA-DOC-121`) matches domain docs (`EVRA-DOC-122`–`129`) 1-to-1 (`ID`, `Number`, `Name`, `Slug`, `Domain`) | `0` 1-to-1 mismatches across all `50` entries (`Master == Domain` verified) | `PASS` |
| `M1-QA-05` | Single canonical ownership across `11-COMPONENT-CATEGORY-OWNERSHIP-MATRIX.md` (`0` conflicting duplicate assignments) | All `41` `SRC-003` symbols verified (`0` duplicates, `0` bad category refs; `ProductCard` explicitly `OUT_OF_SCOPE`; `Navigation` ambiguity documented) | `PASS` |
| `M1-QA-06` | All new `EVRA-DOC` IDs sequential & unique (`EVRA-DOC-120`–`132`, total `132` unique `EVRA-DOC` + `11` `EVRA-ADR`) | `144` `.md` files (`143` in `docs/` + `README.md`), `132` unique `EVRA-DOC` (`0` missing `1..132`, `0` duplicates), `11` unique `EVRA-ADR` (`11/11` `ACCEPTED`) | `PASS` |
| `M1-QA-07` | Zero broken relative links, zero table column mismatches, zero unclosed code fences across `docs/03-component-catalogue/` and updated Phase 00 docs | `0` broken relative links, `0` fence errors, `0` table column mismatches across `EVRA-DOC-120`–`132` and `05-` / `50-` | `PASS` |
| `M1-QA-08` | Zero changes to accepted ADRs, Phase 01, Phase 02, source code, manifests, lockfiles, or M2/M3 files; `git diff --check` exit `0`; `0` commits/pushes | `0` Phase 01/02/`resource` diffs, `0` staged files, `git status --short` shows only `05-`, `50-`, `docs/03-component-catalogue/`, `git diff --check` exit `0`, `0` commits/pushes | `PASS` |
| `M1-QA-09` | External `markdownlint` / `markdownlint-cli2` check | Neither CLI installed (`shutil.which` returned `None`); not installed by agent | `NOT_RUN` |
