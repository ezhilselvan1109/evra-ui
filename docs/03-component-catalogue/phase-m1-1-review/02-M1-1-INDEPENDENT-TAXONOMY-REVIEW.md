# Phase 03 M1.1 — Independent Taxonomy, Provenance & Domain Review

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-134` |
| **Title** | Phase 03 M1.1 — Independent Taxonomy, Provenance & Domain Review |
| **Version** | `1.0.0` |
| **Status** | `APPROVED` |
| **Approved Date** | `2026-12-17` |
| **Approved By** | `Ezhil` *(Maintainer — `DEC-P3-M1-001`, `DEC-P3-M1-002`, `DEC-P3-M1-003`)* |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Software Architect & Independent Taxonomy Reviewer |
| **Reviewer** | Maintainer (`Ezhil` — Approved `2026-12-17`) |
| **Purpose** | Independently verify all 50 categories (`CAT-001`–`CAT-050`), eight domain allocations, boundaries, naming/slug hygiene, Web/Native splits, Master/Domain parity, and `SRC-003` source provenance accuracy. |
| **Scope** | All 50 entries in [02-50-CATEGORY-MASTER-CATALOGUE.md](../02-50-CATEGORY-MASTER-CATALOGUE.md) and domain sheets `EVRA-DOC-122`–`129`, cross-checked against [UI Component Categories.txt](../../resource/UI%20Component%20Categories.txt) (`SRC-003`). |
| **Related Documents** | [01-M1-1-REVIEW-OVERVIEW.md](./01-M1-1-REVIEW-OVERVIEW.md), [02-50-CATEGORY-MASTER-CATALOGUE.md](../02-50-CATEGORY-MASTER-CATALOGUE.md), [03-FOUNDATION-CATEGORIES.md](../03-FOUNDATION-CATEGORIES.md)–[10-INFRASTRUCTURE-CATEGORIES.md](../10-INFRASTRUCTURE-CATEGORIES.md), [50-CATEGORY-TAXONOMY-VALIDATION.md](../../00-overview/50-CATEGORY-TAXONOMY-VALIDATION.md) |
| **Source References** | `SRC-003` (`L87–113`, `L125–186`, `L317–352`, `L525–588`, `L650–679`, `L764`). |

---

## 1. Domain & Structural Parity Verification

| Domain | Expected Range | Expected Count | Verified M1 Count | Verified IDs & Document | Master == Domain Match | Domain Boundary Assessment |
|---|---|---:|---:|---|---|---|
| Foundation | `01–06` | `6` | `6` | `CAT-001`–`CAT-006` (`EVRA-DOC-122`) | Exact | Clean atomic separation (`Box`/`Typography`/`Buttons`/`Icons`/`Dividers`/`Surfaces`) |
| Forms | `07–14` | `8` | `8` | `CAT-007`–`CAT-014` (`EVRA-DOC-123`) | Exact | Clean input separation; form `DatePicker` (`012`) cleanly separated from embedded `Calendar` (`036`) |
| Navigation | `15–17` | `3` | `3` | `CAT-015`–`CAT-017` (`EVRA-DOC-124`) | Exact | Router-agnostic landmarks, tabs/breadcrumbs/steppers, and menus/pagination cleanly balanced in 3 slots |
| Data Display | `18–23` | `6` | `6` | `CAT-018`–`CAT-023` (`EVRA-DOC-125`) | Exact | Houses `Data Tables` & `Data Visualization` (`ChartTooltip`); keeps `ProductCard` excluded |
| Feedback | `24–29` | `6` | `6` | `CAT-024`–`CAT-029` (`EVRA-DOC-126`) | Exact | Separates inline alerts, transient toast queues, async progress, blocking modals, anchored popovers, and visual fallbacks |
| Advanced Layout | `30–35` | `6` | `6` | `CAT-030`–`CAT-035` (`EVRA-DOC-127`) | Exact | Separates full shells, grids, split panes, drawers/sheets, scroll virtualization, and safe-area/adaptive containers |
| Specialized | `36–43` | `8` | `8` | `CAT-036`–`CAT-043` (`EVRA-DOC-128`) | Exact | Houses `Date and Time`, `Scheduling`, palettes, editors, code blocks, sortable lists, query bars, and onboarding tours |
| Infrastructure | `44–50` | `7` | `7` | `CAT-044`–`CAT-050` (`EVRA-DOC-129`) | Exact | Exports component/headless primitives (`Providers`, `Portal`, `FocusScope`, a11y helpers, anchors, SSR/ErrorBoundary, observers) without mirroring internal packages |
| **Total** | **`01–50`** | **`50`** | **`50`** | **`CAT-001`–`CAT-050`** | **`50`/`50` (`0` diffs)** | Zero duplicate families, zero visual-only groupings, zero package mirrors |

---

## 2. Independent Category-by-Category Assessment (`CAT-001` – `CAT-050`)

| ID | Category Name & Provenance | Slug | Independent Review Verdict | Boundary / Platform Review Notes |
|---|---|---|---|---|
| `CAT-001` | `Layout Primitives` `[PROPOSED]` | `layout-primitives` | `PASS` | Atomic CSS/Yoga box spacing; excludes responsive `Grid` (`CAT-031`) and `Container` (`CAT-035`) |
| `CAT-002` | `Typography` `[PROPOSED]` | `typography` | `PASS` | Preserves Native `allowFontScaling` (`A11Y-018`) and bounded `tag` union (`ADR-007`) |
| `CAT-003` | `Buttons` `[SOURCE_DERIVED]` | `buttons` | `PASS` | Exact `SRC-003` L131/L319 name; Web `onClick` vs Native `onPress` (`ADR-007`) |
| `CAT-004` | `Icons` `[PROPOSED]` | `icons` | `PASS` | Maps cleanly to `@evra-ui/icons` dual-entry Web SVG / optional `react-native-svg` (`ADR-002`/`009`) without mirroring the package |
| `CAT-005` | `Dividers & Separators` `[PROPOSED]` | `dividers-and-separators` | `PASS` | Distinguishes static hairline divider from empty `Spacer` (`CAT-001`) and `ResizeHandle` (`CAT-032`) |
| `CAT-006` | `Surfaces & Elevation` `[PROPOSED]` | `surfaces-and-elevation` | `PASS` | Clean iOS `shadow*` vs Android `elevation` contract; distinct from multi-slot `Card` (`CAT-019`) |
| `CAT-007` | `Form Structure & Validation` `[PROPOSED]` | `form-structure-and-validation` | `PASS` | Owns `FormLabel`, `FormHelperText`, deterministic `useId()` wiring without bundling form-state libraries |
| `CAT-008` | `Text Inputs` `[PROPOSED]` | `text-inputs` | `PASS` | Clean `<input>`/`<textarea>` vs Native `<TextInput>` boundary |
| `CAT-009` | `Numeric & Range Controls` `[PROPOSED]` | `numeric-and-range-controls` | `PASS` | Enforces `SC 2.5.7` click/step alternatives alongside slider gestures |
| `CAT-010` | `Selection Controls` `[PROPOSED (Source-Adapted)]` | `selection-controls` | `PASS` | Faithfully adapts `SRC-003` L342 `"selection"` slug for `Checkbox`/`Radio`/`Switch`; excludes `ToggleButton` (`CAT-003`) |
| `CAT-011` | `Select & Combobox` `[PROPOSED]` | `select-and-combobox` | `PASS` | Cleanly co-locates `Select`, `Option`, `Autocomplete`, `Combobox` around shared `@evra-ui/core` option-collection logic |
| `CAT-012` | `Date & Time Pickers` `[PROPOSED]` | `date-and-time-pickers` | `PASS` | Cleanly houses form pickers (`DatePicker`) composing `CAT-036` `Calendar` + `CAT-028` `Popover` |
| `CAT-013` | `File Upload & Dropzones` `[PROPOSED]` | `file-upload-and-dropzones` | `PASS` | Honors `CON-008` Expo managed rule (`ADAPTED` callback picker vs Web HTML5 drag-drop) and excludes HTTP transport (`EVRA-DOC-009`) |
| `CAT-014` | `Token & Verification Inputs` `[PROPOSED]` | `token-and-verification-inputs` | `PASS` | Distinct multi-slot focus input (`PinInput`/`OtpInput`/`TagInput`) separated from display `Chip` (`CAT-018`) |
| `CAT-015` | `Navigation Bars & Links` `[PROPOSED]` | `navigation-bars-and-links` | `PASS` | Router-agnostic landmarks & links; preserves `SC 2.5.8` inline prose link exception note |
| `CAT-016` | `Tabs, Breadcrumbs & Steppers` `[PROPOSED]` | `tabs-breadcrumbs-and-steppers` | `PASS` | Houses `Tabs` (`SRC-003` L651) with sequential/hierarchy controls inside 3-slot Navigation allocation |
| `CAT-017` | `Menus & Pagination` `[PROPOSED]` | `menus-and-pagination` | `PASS` | Houses `Menu` (`SRC-003` L679) and `Pagination` (`SRC-003` L574) cleanly |
| `CAT-018` | `Avatars, Badges & Chips` `[PROPOSED]` | `avatars-badges-and-chips` | `PASS` | Display identity/status labels distinct from `TagInput` (`CAT-014`) |
| `CAT-019` | `Cards & Disclosure Content` `[PROPOSED]` | `cards-and-disclosure-content` | `PASS` | Houses generic `Card` + `Accordion`; explicitly excludes `ProductCard` (`EVRA-DOC-009`, `Q-021`) |
| `CAT-020` | `Lists & Trees` `[PROPOSED]` | `lists-and-trees` | `PASS` | Houses `List` (`SRC-003` L569) distinct from popup `Option` (`CAT-011`) and `VirtualList` (`CAT-034`) |
| `CAT-021` | `Data Tables` `[SOURCE_DERIVED]` | `data-tables` | `PASS` | Exact `SRC-003` L108 name; unifies `Table` + `DataTable` while citing `CAT-010`/`CAT-017` compositions (`Q-021` wave-scoped) |
| `CAT-022` | `Media & Galleries` `[PROPOSED]` | `media-and-galleries` | `PASS` | Houses `Image` (`SRC-003` L576) and carousels with `SC 2.5.7` swipe alternatives |
| `CAT-023` | `Data Visualization` `[SOURCE_DERIVED]` | `data-visualization` | `PASS` | Exact `SRC-003` L109 name; owns `ChartTooltip`; cleanly resolves Data Display domain ambiguity (`M1-FND-001`) |
| `CAT-024` | `Alerts & Banners` `[PROPOSED]` | `alerts-and-banners` | `PASS` | Persistent in-flow diagnostic banners cleanly split from ephemeral toasts |
| `CAT-025` | `Toasts & Notifications` `[PROPOSED]` | `toasts-and-notifications` | `PASS` | Managed async queues using `AccessibilityInfo.announceForAccessibility()` (`A11Y-020`) and zero focus theft |
| `CAT-026` | `Progress & Loading` `[PROPOSED]` | `progress-and-loading` | `PASS` | Houses `Spinner` (`SRC-003` L542) and `Progress` (`SRC-003` L575) with `prefers-reduced-motion` awareness |
| `CAT-027` | `Dialogs & Modals` `[PROPOSED]` | `dialogs-and-modals` | `PASS` | Houses `Dialog` & `AlertDialog` strictly separated from `Portal`/`FocusScope`/`Overlay` (`REC-013`) |
| `CAT-028` | `Tooltips & Popovers` `[PROPOSED]` | `tooltips-and-popovers` | `PASS` | Houses `Popover` (`SRC-003` L569–571); respects Native non-hover tap adaptation and excludes `ChartTooltip` |
| `CAT-029` | `Empty States & Error Fallbacks` `[PROPOSED]` | `empty-states-and-error-fallbacks` | `PASS` | Visual fallback slots clearly distinguished from React runtime `ErrorBoundary` (`CAT-049`) |
| `CAT-030` | `Application Shells` `[PROPOSED]` | `application-shells` | `PASS` | Includes `SC 2.4.11` sticky `scroll-padding` requirement and Native safe-area chrome |
| `CAT-031` | `Grid Systems` `[PROPOSED]` | `grid-systems` | `PASS` | Transparent CSS Grid vs Yoga flex-column/masonry adaptation |
| `CAT-032` | `Split & Resizable Panes` `[PROPOSED]` | `split-and-resizable-panes` | `PASS` | Explicit Web-Primary splitter (`SC 2.5.7` keyboard/step) + Native tablet/stacked fallback |
| `CAT-033` | `Drawers & Bottom Sheets` `[PROPOSED]` | `drawers-and-bottom-sheets` | `PASS` | Edge-docked transient sheets distinct from centered `Dialog` (`CAT-027`) |
| `CAT-034` | `Scroll Areas & Virtualization` `[PROPOSED]` | `scroll-areas-and-virtualization` | `PASS` | Isolates scroll windowing mechanics away from `List` and `DataTable` |
| `CAT-035` | `Responsive & Adaptive Containers` `[PROPOSED]` | `responsive-and-adaptive-containers` | `PASS` | Clean `Container` + `SafeAreaContainer` + `MasterDetailLayout` boundary |
| `CAT-036` | `Date and Time` `[SOURCE_DERIVED]` | `date-and-time` | `PASS` | Exact `SRC-003` L106 name; owns `Calendar` and internal `CalendarHeaderControls` (`M1-FND-003`) |
| `CAT-037` | `Scheduling` `[SOURCE_DERIVED]` | `scheduling` | `PASS` | Exact `SRC-003` L107 name; owns `EventCalendar`; Native day/agenda adaptation noted (`Q-021`) |
| `CAT-038` | `Command & Shortcut Palettes` `[PROPOSED]` | `command-and-shortcut-palettes` | `PASS` | Web-Primary `Cmd/Ctrl+K` palette with Native search sheet fallback |
| `CAT-039` | `Rich Text & Markdown` `[PROPOSED]` | `rich-text-and-markdown` | `PASS` | Enforces `EVRA-DOC-006` XSS-safe AST rendering without unsanitized `dangerouslySetInnerHTML` |
| `CAT-040` | `Code & Technical Content` `[PROPOSED]` | `code-and-technical-content` | `PASS` | Multi-line code/diff viewers separated from inline prose `InlineCode` (`CAT-002`) |
| `CAT-041` | `Sortable & Drag-Reorder` `[PROPOSED]` | `sortable-and-drag-reorder` | `PASS` | Enforces `WCAG 2.2 SC 2.5.7` keyboard/button move alternatives; excludes file `Dropzone` (`CAT-013`) |
| `CAT-042` | `Search, Filter & Query Builders` `[PROPOSED]` | `search-filter-and-query-builders` | `PASS` | Domain-agnostic predicate UI (`EVRA-DOC-009`) distinct from backend query engines |
| `CAT-043` | `Guided Tours & Onboarding` `[PROPOSED]` | `guided-tours-and-onboarding` | `PASS` | Sequenced spotlight overlay separated from single-trigger `Popover` (`CAT-028`) |
| `CAT-044` | `Providers` `[SOURCE_DERIVED]` | `providers` | `PASS` | Exact `SRC-003` L111 name; owns `ThemeProvider` (`ADR-005` `v1.5.0`) without duplicating `@evra-ui/theme` package |
| `CAT-045` | `Portals & Overlay Layers` `[PROPOSED (Source-Adapted)]` | `portals-and-overlay-layers` | `PASS` | Cleanly reconciles `SRC-003` L110 `DOM Utilities` across Web DOM Portal & Native Modal/PortalHost (`M1-FND-002`) |
| `CAT-046` | `Focus & Interaction Guards` `[PROPOSED]` | `focus-and-interaction-guards` | `PASS` | Owns `FocusScope` (`SRC-003` L572) with strict `REC-013` DOM vs RN split |
| `CAT-047` | `Accessibility Helpers` `[PROPOSED]` | `accessibility-helpers` | `PASS` | Owns `VisuallyHidden`, `LiveRegion`, `SkipLink`, `AccessibilityAnnouncer` (`ADR-008`) |
| `CAT-048` | `Positioning & Floating Anchors` `[PROPOSED]` | `positioning-and-floating-anchors` | `PASS` | Centralizes collision/flip math (`SC 2.4.11` aware) across `Popover`/`Select`/`Menu`/`ChartTooltip` |
| `CAT-049` | `SSR, Hydration & Error Boundaries` `[PROPOSED]` | `ssr-hydration-and-error-boundaries` | `PASS` | Houses `ClientOnly`/`NoSsr`/`ErrorBoundary`/`ThemeInitScript` (`ADR-005` & `EVRA-DOC-006`) |
| `CAT-050` | `Responsive & Capability Primitives` `[PROPOSED]` | `responsive-and-capability-primitives` | `PASS` | Declarative SSR-safe viewport/resize/press-outside observers (`PLR-004`, `PLR-014`) |

---

## 3. Source Provenance Audit (`SRC-003`)

Verified directly against [UI Component Categories.txt](../../resource/UI%20Component%20Categories.txt):

| Provenance Tier | Count | Verified Categories & Exact `SRC-003` Line Citations | Verification Result |
|---|---:|---|---|
| **`[SOURCE_DERIVED]`** | `6` | `CAT-003` (`Buttons` — L131, `buttons` — L319, L330), `CAT-021` (`Data Tables` — L108), `CAT-023` (`Data Visualization` — L109), `CAT-036` (`Date and Time` — L106), `CAT-037` (`Scheduling` — L107), `CAT-044` (`Providers` — L111) | `VERIFIED` (`0` false attributions) |
| **`[PROPOSED (Source-Adapted)]`** | `2` | `CAT-010` (`Selection Controls` adapting L342 `selection`), `CAT-045` (`Portals & Overlay Layers` adapting L110 `DOM Utilities` per `EVRA-DOC-013` Sec. 16.3) | `VERIFIED` (adaptation explicitly cited) |
| **`[PROPOSED]`** | `42` | All 42 remaining numbered slots (`CAT-001`–`002`, `004`–`009`, `011`–`020`, `022`, `024`–`035`, `038`–`043`, `046`–`050`) | `VERIFIED` (honestly labeled as new proposals) |
| **Total** | **`50`** | Complete 50-category accountability | **`PASS`** |

*(Cosmetic Finding `M11-FND-003` `INFORMATIONAL`: `26` Field 14 summary strings across `03-`–`10-` wrap nested inline backticks inside outer backtick spans; renders cleanly in GFM tables with `0` column errors, non-blocking.)*
