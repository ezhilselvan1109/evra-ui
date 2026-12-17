# EVRA UI — Component-to-Category Canonical Ownership Matrix

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-130` |
| **Title** | EVRA UI — Component-to-Category Canonical Ownership Matrix |
| **Version** | `1.0.0` |
| **Status** | `APPROVED` |
| **Approved Date** | `2026-12-17` |
| **Approved By** | `Ezhil` *(Maintainer — `DEC-P3-M1-001`, `DEC-P3-M1-002`, `DEC-P3-M1-003`; M1.1 evidence `EVRA-DOC-133`–`139`)* |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Software Architect & Taxonomy Auditor |
| **Reviewer** | Maintainer (`Ezhil` — Approved `2026-12-17`) |
| **Purpose** | Enforce the `SRC-003` Section 2 single-canonical-category ownership invariant across representative components, trace every `SRC-003` symbol (`41` symbols + key expanded primitives), and explicitly document ownership rationales, related categories, platform applicability, and boundary resolutions. |
| **Scope** | Canonical ownership mapping across `CAT-001`–`CAT-050`; does not finalize Phase 03 `M2` prop API contracts or Phase 04 `EVRA-COMP-xxx` specs. |
| **Related Documents** | [01-M1-COMPONENT-TAXONOMY-OVERVIEW.md](./01-M1-COMPONENT-TAXONOMY-OVERVIEW.md), [02-50-CATEGORY-MASTER-CATALOGUE.md](./02-50-CATEGORY-MASTER-CATALOGUE.md), [12-TAXONOMY-VALIDATION-AND-QUALITY-REPORT.md](./12-TAXONOMY-VALIDATION-AND-QUALITY-REPORT.md), [08-PROJECT-BOUNDARIES.md](../00-overview/08-PROJECT-BOUNDARIES.md), [11-SELECTIVE-HYBRID-COMPONENT-ARCHITECTURE.md](../02-architecture/11-SELECTIVE-HYBRID-COMPONENT-ARCHITECTURE.md) |
| **Source References** | `SRC-003` (`L102–113`, `L125–186`, `L315–352`, `L525–588`, `L612–679`, `L764`); `EVRA-DOC-013` Section 9 (`L141–185`) & Section 12 (`L215–223`). |

---

## 1. Ownership Invariants

1. **Single Canonical Owner (`SRC-003` L102):** Every component symbol belongs to **exactly one** canonical category (`CAT-001`–`CAT-050`), preventing duplicate implementations and split package exports.
2. **Related Categories Allowed:** Composite components compose lower-level primitives across category boundaries without co-owning them (`DataTable` in `CAT-021` composes `Checkbox` from `CAT-010` and `Pagination` from `CAT-017`).
3. **Domain-Agnostic Boundary (`EVRA-DOC-009`, `Q-021`):** Business-entity compositions (`ProductCard` in `SRC-003` L576) are explicitly flagged **`OUT_OF_SCOPE`** rather than assigned a library category.
4. **3-Tier Classification Readiness (`ADR-003`, `Q-020`):** Expected component tiers are recorded using EVRA UI's approved identifiers (`STYLED_ONLY`, `STYLED_WITH_BASIC_BEHAVIOR`, `HEADLESS_AND_STYLED`)—finalized per component in Phase 03 M2 / Phase 04.

---

## 2. Canonical Ownership Matrix — Verbatim `SRC-003` Symbols (`41` Symbols Reconciled)

| Component Symbol | Source Provenance (`SRC-003`) | Canonical Category | Domain | Proposed Hybrid Tier (`ADR-003`) | Platform Applicability | Related Categories / Compositions | Ownership Assignment Rationale |
|---|---|---|---|---|---|---|---|
| `Calendar` | `SRC-003` L106, L571 | `CAT-036` (`Date and Time`) | Specialized | `HEADLESS_AND_STYLED` | Web + Native | Composed by `CAT-012` `DatePicker` | Direct `SRC-003` L106 mandate; embedded grid widget stays distinct from Form pickers |
| `EventCalendar` | `SRC-003` L107 | `CAT-037` (`Scheduling`) | Specialized | `HEADLESS_AND_STYLED` | Web + Native (Agenda/Day adapted) | Relates to `CAT-036`, `CAT-028` | Direct `SRC-003` L107 mandate; heavy overlap/interval scheduling (`Q-021` phased scope) |
| `DataTable` | `SRC-003` L108, L574 | `CAT-021` (`Data Tables`) | Data Display | `HEADLESS_AND_STYLED` | Web-Primary / Native-Adapted | Composes `Table` (`CAT-021`), `Checkbox` (`CAT-010`), `Pagination` (`CAT-017`) | Direct `SRC-003` L108 mandate; sortable/selectable grid (`Q-021` phased scope) |
| `ChartTooltip` | `SRC-003` L109 | `CAT-023` (`Data Visualization`) | Data Display | `HEADLESS_AND_STYLED` | Web + Native (`svg`/touch scrub) | Relates to `CAT-028` (`Tooltip`), `CAT-048` (`FloatingAnchor`) | Direct `SRC-003` L109 mandate; synchronized chart crosshair readout differs from DOM UI `Tooltip` |
| `Portal` | `SRC-003` L110, L572 | `CAT-045` (`Portals & Overlay Layers`) | Infrastructure | `HEADLESS_AND_STYLED` (Primitive) | Web DOM + Native Modal/Host | Consumed by `CAT-025`, `CAT-027`, `CAT-028`, `CAT-033` | Reconciles `SRC-003` L110 `DOM Utilities` into cross-platform Infrastructure overlay category (`EVRA-DOC-013` Sec. 16.3) |
| `ThemeProvider` | `SRC-003` L111 | `CAT-044` (`Providers`) | Infrastructure | `HEADLESS_AND_STYLED` (Provider) | Web + Native (`ADR-005` `v1.5.0`) | Consumed by all styled categories | Direct `SRC-003` L111 mandate; root/subtree context provider distinct from `@evra-ui/theme` pure helpers |
| `Button` | `SRC-003` L125, L317, L652, L764 | `CAT-003` (`Buttons`) | Foundation | `STYLED_WITH_BASIC_BEHAVIOR` | Web + Native (`onClick`/`onPress`) | Composes `Icon` (`CAT-004`), `Spinner` (`CAT-026`) | Core Foundation action trigger (`M10`) |
| `IconButton` | `SRC-003` L328, L567, L652 | `CAT-003` (`Buttons`) | Foundation | `STYLED_WITH_BASIC_BEHAVIOR` | Web + Native | Composes `Button` (`CAT-003`), `Icon` (`CAT-004`) | Preserves `SRC-003` L330; resolves `EVRA-DOC-013` L222 conflict (`L337` vs `L567`: composes `Icon` and shares `Button` contracts) |
| `Checkbox` | `SRC-003` L340, L574, L651, L764 | `CAT-010` (`Selection Controls`) | Forms | `HEADLESS_AND_STYLED` | Web + Native (`M10`) | Composed by `CAT-021` `DataTable` | Direct `SRC-003` L342 `selection` / `forms` mapping (`M10`) |
| `Icon` | `SRC-003` L337, L537, L567 | `CAT-004` (`Icons`) | Foundation | `STYLED_ONLY` | Web SVG + Native `react-native-svg` | Consumed by `CAT-003`, `CAT-024`, `CAT-018` | Base vector glyph wrapper separated from `IconButton` action semantics |
| `Spinner` | `SRC-003` L542 | `CAT-026` (`Progress & Loading`) | Feedback | `STYLED_WITH_BASIC_BEHAVIOR` | Web + Native | Composed inside loading `Button` (`CAT-003`) | Represents async feedback status rather than Foundation actions |
| `TextField` | `SRC-003` L568 | `CAT-008` (`Text Inputs`) | Forms | `STYLED_WITH_BASIC_BEHAVIOR` | Web + Native | Composes `Input` (`CAT-008`), `FormLabel`/`FormHelperText` (`CAT-007`) | Composite text entry wrapper belongs canonically to `Text Inputs` |
| `Input` | `SRC-003` L568, L570, L764 | `CAT-008` (`Text Inputs`) | Forms | `STYLED_WITH_BASIC_BEHAVIOR` | Web + Native (`M10`) | Composed by `TextField` (`CAT-008`), `Autocomplete` (`CAT-011`) | Atomic character entry control (`M10`) |
| `FormLabel` | `SRC-003` L568 | `CAT-007` (`Form Structure & Validation`) | Forms | `STYLED_ONLY` | Web + Native | Consumed across `CAT-008`–`CAT-014` | Shared form field metadata slot, decoupled from specific input controls |
| `FormHelperText` | `SRC-003` L568 | `CAT-007` (`Form Structure & Validation`) | Forms | `STYLED_ONLY` | Web + Native | Consumed across `CAT-008`–`CAT-014` | Shared validation/hint slot paired with `FormField` (`CAT-007`) |
| `Select` | `SRC-003` L569, L651, L679 | `CAT-011` (`Select & Combobox`) | Forms | `HEADLESS_AND_STYLED` | Web + Native (Sheet/Modal adapted) | Composes `Option` (`CAT-011`), `Popover` (`CAT-028`), `List` (`CAT-020`) | Canonical option selector primitive in Forms (`ADR-003`) |
| `Popover` | `SRC-003` L569–571 | `CAT-028` (`Tooltips & Popovers`) | Feedback | `HEADLESS_AND_STYLED` | Web + Native | Composes `Portal` (`CAT-045`), `FloatingAnchor` (`CAT-048`); used by `Select`, `DatePicker` | Micro-overlay shell assigned to `Tooltips & Popovers` (`Feedback`) |
| `List` | `SRC-003` L569–570 | `CAT-020` (`Lists & Trees`) | Data Display | `STYLED_ONLY` | Web + Native | Composed inside `Select`/`Autocomplete` containers | Generic informational vertical item list (`Data Display`), distinct from `Option` |
| `Option` | `SRC-003` L569 | `CAT-011` (`Select & Combobox`) | Forms | `HEADLESS_AND_STYLED` (Sub-part) | Web + Native | Relates to `CAT-020` (`List`), `CAT-017` (`MenuItem`) | Carries listbox `role="option"` / selected state scoped strictly to selectors (`CAT-011`) |
| `Autocomplete` | `SRC-003` L570 | `CAT-011` (`Select & Combobox`) | Forms | `HEADLESS_AND_STYLED` | Web + Native | Composes `Input` (`CAT-008`), `Popover` (`CAT-028`), `List` (`CAT-020`) | Typeahead option filtering shares `Select & Combobox` state mechanics |
| `DatePicker` | `SRC-003` L571 | `CAT-012` (`Date & Time Pickers`) | Forms | `HEADLESS_AND_STYLED` | Web + Native | Composes `Popover` (`CAT-028`), `Calendar` (`CAT-036`) | Form input field wrapper for `Calendar` (`CAT-036`), keeping form fields in Forms |
| `Navigation` *(Sub-part ref)* | `SRC-003` L571 | **Flagged Sub-Control** *(Internal `CalendarHeaderControls` in `CAT-036`)* | Specialized (`CAT-036`) | `STYLED_WITH_BASIC_BEHAVIOR` (Sub-part) | Web + Native | Relates to `CAT-003` (`Buttons`), `CAT-015`–`CAT-017` (`Navigation`) | **Ambiguity Resolved:** `SRC-003` L571 listed generic `"Navigation"` as a `DatePicker` dependency—clarified as internal month/year header controls in `Calendar` (`CAT-036`), not the Navigation domain (`CAT-015`–`017`) |
| `Dialog` | `SRC-003` L572, L615–679 | `CAT-027` (`Dialogs & Modals`) | Feedback | `HEADLESS_AND_STYLED` | Web + Native | Composes `Portal`/`Overlay` (`CAT-045`), `FocusScope` (`CAT-046`) | Canonical blocking modal dialog in Feedback (`REC-013` boundary preserved) |
| `FocusScope` | `SRC-003` L572 | `CAT-046` (`Focus & Interaction Guards`) | Infrastructure | `HEADLESS_AND_STYLED` (Primitive) | Web DOM (`headless-web`) / Native Modal (`native/headless`) | Consumed by `CAT-027` `Dialog`, `CAT-033` `Drawer`, `CAT-038` `CommandPalette` | Low-level keyboard focus-trap/restore primitive (`REC-013`) |
| `Overlay` | `SRC-003` L572 | `CAT-045` (`Portals & Overlay Layers`) | Infrastructure | `STYLED_WITH_BASIC_BEHAVIOR` (Primitive) | Web + Native | Consumed by `CAT-027` `Dialog`, `CAT-033` `Drawer`, `CAT-043` `Tour` | Shared backdrop/overlay layer primitive distinct from `Dialog` modal semantics |
| `AlertDialog` | `SRC-003` L573 | `CAT-027` (`Dialogs & Modals`) | Feedback | `HEADLESS_AND_STYLED` | Web + Native | Composes `Dialog` (`CAT-027`), `Button` (`CAT-003`) | Destructive confirmation specialization of `Dialog` within `Dialogs & Modals` |
| `Table` | `SRC-003` L574 | `CAT-021` (`Data Tables`) | Data Display | `STYLED_ONLY` | Web-Primary (`<table>`) / Native-Adapted | Composed by `DataTable` (`CAT-021`) | Structural table primitives unified with `DataTable` in `Data Tables` to prevent duplicate table categories |
| `Pagination` | `SRC-003` L574 | `CAT-017` (`Menus & Pagination`) | Navigation | `HEADLESS_AND_STYLED` / `STYLED_WITH_BASIC_BEHAVIOR` | Web + Native | Composed by `DataTable` (`CAT-021`) | Dataset page navigation control canonically owned by `Navigation` (`CAT-017`) |
| `FileUpload` | `SRC-003` L575 | `CAT-013` (`File Upload & Dropzones`) | Forms | `HEADLESS_AND_STYLED` | Web-Primary / Native-Adapted (`CON-008`) | Composes `Button` (`CAT-003`), `Progress` (`CAT-026`), `Dropzone` (`CAT-013`) | Orchestrated form file upload wrapper (`Q-021` phased scope) |
| `Progress` | `SRC-003` L575 | `CAT-026` (`Progress & Loading`) | Feedback | `STYLED_WITH_BASIC_BEHAVIOR` | Web + Native | Composed inside `FileUpload` (`CAT-013`) | Asynchronous progress meter canonically owned by `Progress & Loading` |
| `Dropzone` | `SRC-003` L575 | `CAT-013` (`File Upload & Dropzones`) | Forms | `HEADLESS_AND_STYLED` | Web-Primary drag-drop / Native press picker (`CON-008`) | Consumed by `FileUpload` (`CAT-013`) | File selection drop region distinct from `CAT-041` item reordering |
| `ProductCard` | `SRC-003` L576 | **`OUT_OF_SCOPE` (EXCLUDED)** | None (Consumer App / Demo) | N/A (`Excluded`) | Demo App Only | Would compose `Card`, `Image`, `Typography`, `Button` | **Excluded per `EVRA-DOC-009` Sec. 4 & `Q-021`:** Domain-coupled e-commerce entity prohibited from `@evra-ui/*` packages |
| `Card` | `SRC-003` L576, L650 | `CAT-019` (`Cards & Disclosure Content`) | Data Display | `STYLED_ONLY` | Web + Native | Relates to `CAT-006` (`Surface`), `CAT-022` (`Image`) | Generic multi-slot informational card container in `Data Display` |
| `Image` | `SRC-003` L576 | `CAT-022` (`Media & Galleries`) | Data Display | `STYLED_WITH_BASIC_BEHAVIOR` | Web `<img>` / Native `<Image>` | Composes `CAT-026` `Skeleton` fallback | Standardized media display control with loading/fallback hooks |
| `Typography` | `SRC-003` L650, L764 | `CAT-002` (`Typography`) | Foundation | `STYLED_ONLY` | Web + Native (`M10`) | Consumed globally across UI categories | Core Foundation typographic renderer (`M10`) |
| `Box` | `SRC-003` L650, L764 | `CAT-001` (`Layout Primitives`) | Foundation | `STYLED_ONLY` | Web + Native (`M10`) | Foundational primitive beneath higher categories | Atomic box-model spacing wrapper (`M10`) |
| `Divider` | `SRC-003` L650, L747 | `CAT-005` (`Dividers & Separators`) | Foundation | `STYLED_ONLY` | Web + Native | Relates to `CAT-020` (`List`) | Static hairline visual/semantic divider (`SRC-003` L747) |
| `Tabs` | `SRC-003` L651 | `CAT-016` (`Tabs, Breadcrumbs & Steppers`) | Navigation | `HEADLESS_AND_STYLED` | Web + Native | Relates to `CAT-010` (`Segmented` vs `Tabs`), `CAT-046` (`RovingFocus`) | Complex multi-panel view-switching control in `Navigation` |
| `ToggleButton` | `SRC-003` L652 | `CAT-003` (`Buttons`) | Foundation | `STYLED_WITH_BASIC_BEHAVIOR` | Web + Native (`aria-pressed`) | Relates to `CAT-010` (`Switch`) | Instant action/pressed toolbar button, distinct from form boolean `Switch` (`CAT-010`) |
| `Combobox` | `SRC-003` L679 | `CAT-011` (`Select & Combobox`) | Forms | `HEADLESS_AND_STYLED` | Web + Native | Composes `Input` (`CAT-008`), `Popover` (`CAT-028`), `FloatingAnchor` (`CAT-048`) | Searchable text-plus-listbox input in Forms |
| `Menu` | `SRC-003` L679 | `CAT-017` (`Menus & Pagination`) | Navigation | `HEADLESS_AND_STYLED` | Web + Native (Sheet/Modal adapted) | Composes `Portal` (`CAT-045`), `FocusScope` (`CAT-046`), `FloatingAnchor` (`CAT-048`) | Action/command menu distinct from form field `Select` (`CAT-011`) |

---

## 3. Extended Canonical Component Coverage Across Newly Authored Categories

Every newly authored category (`CAT-001`–`CAT-050`) outside the `41` `SRC-003` symbols above holds unambiguous canonical representative ownership in its domain document (`EVRA-DOC-122`–`129`), summarized across boundary-sensitive pairs below:

| Boundary-Sensitive Component | Canonical Owner | Conflicting Candidate Excluded | Boundary Resolution Rule |
|---|---|---|---|
| `Surface`, `Paper` | `CAT-006` (`Surfaces & Elevation`) | `CAT-019` (`Card`) | Unopinionated elevation surfaces belong to Foundation; multi-slot cards belong to Data Display |
| `Switch` | `CAT-010` (`Selection Controls`) | `CAT-003` (`ToggleButton`) | Boolean setting/form controls belong to Forms (`role="switch"`); pressed action toggles belong to Buttons |
| `Chip`, `Badge`, `Tag` | `CAT-018` (`Avatars, Badges & Chips`) | `CAT-014` (`TagInput`) | Display metadata/status pills stay in Data Display; editable multi-tag input fields stay in Forms |
| `Accordion`, `Collapsible` | `CAT-019` (`Cards & Disclosure Content`) | `CAT-016` (`Tabs`) | Vertical expand/collapse disclosure panels stay in Data Display; mutually exclusive view switchers stay in Navigation |
| `Drawer`, `BottomSheet` | `CAT-033` (`Drawers & Bottom Sheets`) | `CAT-027` (`Dialog`), `CAT-030` (`AppSidebar`) | Edge-anchored transient sheets stay in Advanced Layout; centered modals stay in Feedback; permanent chrome frames stay in `AppShell` |
| `SortableList`, `DragHandle` | `CAT-041` (`Sortable & Drag-Reorder`) | `CAT-013` (`Dropzone`), `CAT-020` (`List`) | Reorderable collections with `SC 2.5.7` controls live in Specialized; OS file drops live in Forms; static lists live in Data Display |
| `ErrorBoundary` | `CAT-049` (`SSR, Hydration & Error Boundaries`) | `CAT-029` (`ErrorFallback`) | React lifecycle failure-catching primitive stays in Infrastructure; fallback UI presentation stays in Feedback |
| `VisuallyHidden`, `LiveRegion`, `SkipLink` | `CAT-047` (`Accessibility Helpers`) | `CAT-002` (`Typography`), `CAT-015` (`Link`), `CAT-025` (`Toast`) | Cross-cutting assistive-only helpers live canonically in Infrastructure |
| `BreakpointShow`, `OutsidePressDetector` | `CAT-050` (`Responsive & Capability Primitives`) | `CAT-035` (`Container`), `CAT-046` (`DismissableLayer`) | Declarative environment observers stay separate from layout wrappers (`CAT-035`) and modal traps (`CAT-046`) |
