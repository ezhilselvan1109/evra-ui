# Specialized Categories (`CAT-036` – `CAT-043`)

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-128` |
| **Title** | Specialized Categories (`CAT-036` – `CAT-043`) |
| **Version** | `1.0.0` |
| **Status** | `APPROVED` |
| **Approved Date** | `2026-12-17` |
| **Approved By** | `Ezhil` *(Maintainer — `DEC-P3-M1-001`, `DEC-P3-M1-002`, `DEC-P3-M1-003`; M1.1 evidence `EVRA-DOC-133`–`139`)* |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Software Architect & Specialized Systems Lead |
| **Reviewer** | Maintainer (`Ezhil` — Approved `2026-12-17`) |
| **Purpose** | Define, bound, and classify all eight component categories in the `Specialized` domain (`36–43`) with complete 15-field taxonomy specifications. |
| **Scope** | `CAT-036` through `CAT-043` (`Specialized`, `36–43`): date/time calendars, scheduling, command palettes, rich text/markdown, code/technical display, sortable drag-reorder, filter/query builders, and guided onboarding tours. |
| **Related Documents** | [01-M1-COMPONENT-TAXONOMY-OVERVIEW.md](./01-M1-COMPONENT-TAXONOMY-OVERVIEW.md), [02-50-CATEGORY-MASTER-CATALOGUE.md](./02-50-CATEGORY-MASTER-CATALOGUE.md), [04-FORM-CATEGORIES.md](./04-FORM-CATEGORIES.md), [06-DATA-DISPLAY-CATEGORIES.md](./06-DATA-DISPLAY-CATEGORIES.md), [11-COMPONENT-CATEGORY-OWNERSHIP-MATRIX.md](./11-COMPONENT-CATEGORY-OWNERSHIP-MATRIX.md) |
| **Source References** | `SRC-003` Section 2 (`L99`, `36–43`: *"Domain-specific functionality"*; `L106` `Date and Time` -> `Calendar`; `L107` `Scheduling` -> `EventCalendar`; `L571` `DatePicker` -> `Calendar`). |

---

## 1. Domain Purpose & Structural Rules

The **Specialized** domain (`CAT-036`–`CAT-043`) houses advanced functional UI subsystems that solve rich domain workflows (calendars, scheduling, editors, command search, reordering, filtering, onboarding) while remaining strictly **business-entity agnostic** (`EVRA-DOC-009` Sec. 4 — prohibiting e-commerce or industry-specific components such as `ProductCard`).

---

## 2. Category Specifications (`CAT-036` – `CAT-043`)

### `CAT-036` — Date and Time `[SOURCE_DERIVED]`

| Field | Specification |
|---|---|
| **1. Category ID** | `CAT-036` |
| **2. Category Number** | `36` |
| **3. Canonical Category Name** | `Date and Time` `[SOURCE_DERIVED]` *(Verbatim from `SRC-003` L106 `"Date and Time"`)* |
| **4. Stable Kebab-Case Slug** | `date-and-time` |
| **5. Domain** | `Specialized` |
| **6. Concise Definition** | Embedded interactive calendar grids, range-selection calendars, analog/digital clock faces, and month/year matrix controls. |
| **7. Primary Responsibility** | Manage locale-aware calendar grid calculation, disabled-date bounds, and keyboard/touch date cell navigation (`owns Calendar`). |
| **8. Scope and Boundaries** | Includes standalone embedded `Calendar`, `RangeCalendar`, `TimeClock`, and `CalendarHeaderControls` *(reconciling the month/year header `"Navigation"` dependency referenced by `DatePicker` in `SRC-003` L571)*; excludes form-field `DatePicker` triggers (`CAT-012`) and event-slot schedulers (`CAT-037`). |
| **9. Representative Components** | `Calendar`, `RangeCalendar`, `MonthYearGrid`, `TimeClock` |
| **10. Explicit Exclusions** | `DatePicker`, `DateRangePicker`, `TimePicker` -> `CAT-012` (`Date & Time Pickers`); `EventCalendar` -> `CAT-037` (`Scheduling`); `Popover` -> `CAT-028` (`Tooltips & Popovers`). |
| **11. Related Categories** | `CAT-012` (`Date & Time Pickers`), `CAT-037` (`Scheduling`), `CAT-028` (`Tooltips & Popovers`). |
| **12. Web Applicability** | `YES` (WAI-ARIA `role="grid"` calendar matrix, ArrowUp/Down/Left/Right/PageUp/PageDown traversal, `aria-selected`, screen-reader date labels). |
| **13. Native Applicability** | `YES` (touch grid / week-row month matrix, `accessibilityRole` grid/button semantics, Expo-safe pure TypeScript date math). |
| **14. Classification** | `Shared Date Matrix State (`@evra-ui/core`) + Separate Web Grid/Native Touch Adapters` (`HEADLESS_AND_STYLED`). |
| **15. Ownership Rationale** | Explicitly mandated by `SRC-003` L106 (`"Calendar belongs to Date and Time"`), serving cleanly as a reusable dependency for `CAT-012` `DatePicker`. |

### `CAT-037` — Scheduling `[SOURCE_DERIVED]`

| Field | Specification |
|---|---|
| **1. Category ID** | `CAT-037` |
| **2. Category Number** | `37` |
| **3. Canonical Category Name** | `Scheduling` `[SOURCE_DERIVED]` *(Verbatim from `SRC-003` L107 `"Scheduling"`)* |
| **4. Stable Kebab-Case Slug** | `scheduling` |
| **5. Domain** | `Specialized` |
| **6. Concise Definition** | Multi-day/week/month event calendars, resource timeline planners, agenda lists, and time-slot booking grids. |
| **7. Primary Responsibility** | Render overlapping timed event blocks, resource rows, day/week/agenda view switching, and accessible slot selection (`owns EventCalendar`). |
| **8. Scope and Boundaries** | Includes full schedule views and event slot surfaces; excludes date-selection-only `Calendar` grids (`CAT-036`) and generic chronological `Timeline` items (`CAT-020`). *(Deferred vs. phased implementation tracked in `Q-021`.)* |
| **9. Representative Components** | `EventCalendar`, `WeekScheduleGrid`, `ResourceTimeline`, `AgendaView`, `TimeSlotPicker` |
| **10. Explicit Exclusions** | `Calendar` -> `CAT-036` (`Date and Time`); `DatePicker` -> `CAT-012` (`Date & Time Pickers`); `Timeline` -> `CAT-020` (`Lists & Trees`). |
| **11. Related Categories** | `CAT-036` (`Date and Time`), `CAT-028` (`Tooltips & Popovers`), `CAT-034` (`Scroll Areas & Virtualization`). |
| **12. Web Applicability** | `YES` (keyboard/mouse time-slot grid, accessible event summaries, click/keyboard slot selection without drag-only constraints per `SC 2.5.7`). |
| **13. Native Applicability** | `ADAPTED` (handsets default gracefully to compact day/agenda view alongside horizontal scroll or tablet week columns). |
| **14. Classification** | `Shared Event Layout & Overlap Intervals (`@evra-ui/core`) + Platform Schedule Adapters` (`HEADLESS_AND_STYLED`, complex `Q-021` scope). |
| **15. Ownership Rationale** | Explicitly mandated by `SRC-003` L107 (`"EventCalendar belongs to Scheduling"`), keeping heavy scheduling logic out of `Calendar` (`CAT-036`). |

### `CAT-038` — Command & Shortcut Palettes `[PROPOSED]`

| Field | Specification |
|---|---|
| **1. Category ID** | `CAT-038` |
| **2. Category Number** | `38` |
| **3. Canonical Category Name** | `Command & Shortcut Palettes` `[PROPOSED]` |
| **4. Stable Kebab-Case Slug** | `command-and-shortcut-palettes` |
| **5. Domain** | `Specialized` |
| **6. Concise Definition** | Global keyboard-invoked command search palettes, grouped action lists, and visual keycap shortcut indicators (`Kbd`). |
| **7. Primary Responsibility** | Provide rapid fuzzy/prefix filtering over application commands (`Cmd/Ctrl+K`) using modal focus scoping (`CAT-046`) and combobox listbox semantics. |
| **8. Scope and Boundaries** | Includes `CommandPalette`, `CommandInput`, `CommandList`, `CommandGroup`, and `Kbd`; excludes contextual trigger `Menu` (`CAT-017`) and form field `Combobox` (`CAT-011`). |
| **9. Representative Components** | `CommandPalette`, `CommandDialog`, `CommandList`, `CommandItem`, `Kbd` |
| **10. Explicit Exclusions** | `Menu`, `ContextMenu` -> `CAT-017` (`Menus & Pagination`); `Combobox`, `Autocomplete` -> `CAT-011` (`Select & Combobox`); `Dialog` -> `CAT-027` (`Dialogs & Modals`). |
| **11. Related Categories** | `CAT-011` (`Select & Combobox`), `CAT-017` (`Menus & Pagination`), `CAT-027` (`Dialogs & Modals`), `CAT-046` (`Focus & Interaction Guards`). |
| **12. Web Applicability** | `PRIMARY` (global `keydown` shortcut registration, modal combobox ARIA pattern, visible `<kbd>` cap tags). |
| **13. Native Applicability** | `ADAPTED` (search modal launched via UI button or iPad/external-keyboard shortcut adapter without requiring desktop `Cmd+K` dependency). |
| **14. Classification** | `Web-Primary Keyboard Command Palette + Native Search-Sheet Adaptation` (`HEADLESS_AND_STYLED` / `STYLED_ONLY` for `Kbd`). |
| **15. Ownership Rationale** | Distinct command-launcher pattern combining modal search + keyboard shortcuts, avoiding overloading form `Combobox` or navigation `Menu`. |

### `CAT-039` — Rich Text & Markdown `[PROPOSED]`

| Field | Specification |
|---|---|
| **1. Category ID** | `CAT-039` |
| **2. Category Number** | `39` |
| **3. Canonical Category Name** | `Rich Text & Markdown` `[PROPOSED]` |
| **4. Stable Kebab-Case Slug** | `rich-text-and-markdown` |
| **5. Domain** | `Specialized` |
| **6. Concise Definition** | Structured rich-text/Markdown editors, formatting toolbars, mention popups, and XSS-safe formatted content renderers. |
| **7. Primary Responsibility** | Compose formatted document editing and safe structured Markdown rendering without unsanitized `dangerouslySetInnerHTML` (`EVRA-DOC-006` Sec. 4.1). |
| **8. Scope and Boundaries** | Includes `RichTextEditor`, `MarkdownEditor`, `MarkdownRenderer`, and `EditorToolbar`; excludes plain single/multi-line `Textarea` (`CAT-008`) and syntax-highlighted source blocks (`CAT-040`). |
| **9. Representative Components** | `RichTextEditor`, `MarkdownEditor`, `MarkdownRenderer`, `EditorToolbar`, `MentionList` |
| **10. Explicit Exclusions** | `Textarea`, `Input` -> `CAT-008` (`Text Inputs`); `CodeBlock`, `DiffViewer` -> `CAT-040` (`Code & Technical Content`); `Typography` -> `CAT-002` (`Typography`). |
| **11. Related Categories** | `CAT-002` (`Typography`), `CAT-008` (`Text Inputs`), `CAT-040` (`Code & Technical Content`). |
| **12. Web Applicability** | `PRIMARY` (DOM `contentEditable`/selection toolbar + React AST Markdown rendering avoiding raw HTML injection). |
| **13. Native Applicability** | `ADAPTED` (`MarkdownRenderer` renders native nested `<Text>` trees; rich WYSIWYG editing uses Markdown toolbar + `TextInput` or optional `WebView` adapter). |
| **14. Classification** | `Web-Primary Rich Editor + Cross-Platform AST Markdown Renderer` (`HEADLESS_AND_STYLED`). |
| **15. Ownership Rationale** | Isolates complex text-selection/AST rendering capabilities cleanly in `Specialized`, keeping `CAT-008` (`Text Inputs`) lightweight. |

### `CAT-040` — Code & Technical Content `[PROPOSED]`

| Field | Specification |
|---|---|
| **1. Category ID** | `CAT-040` |
| **2. Category Number** | `40` |
| **3. Canonical Category Name** | `Code & Technical Content` `[PROPOSED]` |
| **4. Stable Kebab-Case Slug** | `code-and-technical-content` |
| **5. Domain** | `Specialized` |
| **6. Concise Definition** | Multi-line syntax-highlighted code blocks, unified/split textual diff viewers, collapsible JSON inspectors, and terminal log outputs. |
| **7. Primary Responsibility** | Render technical code and structured JSON/diff payloads legibly with line numbers, copy-to-clipboard actions, and horizontal overflow handling. |
| **8. Scope and Boundaries** | Includes technical block viewers; excludes single-line prose `InlineCode` (`CAT-002`) and full interactive rich-text editors (`CAT-039`). |
| **9. Representative Components** | `CodeBlock`, `DiffViewer`, `JsonInspector`, `TerminalLogViewer` |
| **10. Explicit Exclusions** | `InlineCode`, `Typography` -> `CAT-002` (`Typography`); `RichTextEditor` -> `CAT-039` (`Rich Text & Markdown`); `TreeView` -> `CAT-020` (`Lists & Trees`). |
| **11. Related Categories** | `CAT-002` (`Typography`), `CAT-003` (`Buttons` copy action), `CAT-039` (`Rich Text & Markdown`). |
| **12. Web Applicability** | `YES` (`<pre><code>`, keyboard-scrollable regions, copy button with screen-reader confirmation via `CAT-047`). |
| **13. Native Applicability** | `YES` (monospace `<ScrollView horizontal>` + `<Text selectable>` + native clipboard button callback). |
| **14. Classification** | `Shared Line/Diff Tokenization (`@evra-ui/core`) + Separate Web/Native Preformatted Renderers` (`STYLED_WITH_BASIC_BEHAVIOR`). |
| **15. Ownership Rationale** | Essential for developer dashboards and documentation portals (`apps/docs`), separated cleanly from basic `Typography` (`CAT-002`). |

### `CAT-041` — Sortable & Drag-Reorder `[PROPOSED]`

| Field | Specification |
|---|---|
| **1. Category ID** | `CAT-041` |
| **2. Category Number** | `41` |
| **3. Canonical Category Name** | `Sortable & Drag-Reorder` `[PROPOSED]` |
| **4. Stable Kebab-Case Slug** | `sortable-and-drag-reorder` |
| **5. Domain** | `Specialized` |
| **6. Concise Definition** | Interactive drag-and-drop list/grid reordering containers with built-in keyboard and single-click reorder alternatives (`WCAG 2.2 SC 2.5.7`). |
| **7. Primary Responsibility** | Coordinate item index reordering, drag handles, insertion drop indicators, screen-reader live move announcements (`CAT-047`), and mandatory non-drag controls. |
| **8. Scope and Boundaries** | Includes reorderable collections and drag handles; excludes OS file upload dropzones (`CAT-013`) and generic non-reorderable `List` (`CAT-020`). |
| **9. Representative Components** | `SortableList`, `SortableItem`, `SortableGrid`, `DragHandle`, `ReorderControls` |
| **10. Explicit Exclusions** | `FileUpload`, `Dropzone` -> `CAT-013` (`File Upload & Dropzones`); `List` -> `CAT-020` (`Lists & Trees`); `ResizeHandle` -> `CAT-032` (`Split & Resizable Panes`). |
| **11. Related Categories** | `CAT-020` (`Lists & Trees`), `CAT-031` (`Grid Systems`), `CAT-047` (`Accessibility Helpers`). |
| **12. Web Applicability** | `YES` (Pointer + keyboard Space/Enter lift -> Arrow move -> drop + explicit move-up/down controls per `WCAG 2.2 SC 2.5.7 Dragging Movements`, ARIA live region announcements). |
| **13. Native Applicability** | `YES` (Long-press/gesture drag or explicit reorder stepper buttons with VoiceOver/TalkBack accessibility actions per `A11Y-012`–`020`). |
| **14. Classification** | `Shared Reorder Array Algorithms (`@evra-ui/core`) + Platform Pointer/Gesture Adapters` (`HEADLESS_AND_STYLED`). |
| **15. Ownership Rationale** | Centralizes complex accessible reordering mechanics (`SC 2.5.7` compliance) cleanly without polluting `FileUpload` `Dropzone` (`CAT-013`) or plain `List` (`CAT-020`). |

### `CAT-042` — Search, Filter & Query Builders `[PROPOSED]`

| Field | Specification |
|---|---|
| **1. Category ID** | `CAT-042` |
| **2. Category Number** | `42` |
| **3. Canonical Category Name** | `Search, Filter & Query Builders` `[PROPOSED]` |
| **4. Stable Kebab-Case Slug** | `search-filter-and-query-builders` |
| **5. Domain** | `Specialized` |
| **6. Concise Definition** | Structured UI filter bars, multi-facet filter panels, rule-group query builders, and active filter summaries. |
| **7. Primary Responsibility** | Compose `Select`, `Input`, `DatePicker`, and `Chip` controls into domain-agnostic structured predicate/sort UI expressions without executing API queries (`EVRA-DOC-009`). |
| **8. Scope and Boundaries** | Includes UI filter bars and rule expression groups; excludes bare `SearchInput` (`CAT-008`), `Chip` (`CAT-018`), and `DataTable` (`CAT-021`). |
| **9. Representative Components** | `FilterBar`, `FacetedFilterGroup`, `QueryBuilder`, `QueryRuleRow`, `SortSelector` |
| **10. Explicit Exclusions** | `SearchInput` -> `CAT-008` (`Text Inputs`); `Chip` -> `CAT-018` (`Avatars, Badges & Chips`); `DataTable` -> `CAT-021` (`Data Tables`); Backend query execution -> Consumer app (`EVRA-DOC-009`). |
| **11. Related Categories** | `CAT-008` (`Text Inputs`), `CAT-011` (`Select & Combobox`), `CAT-018` (`Avatars, Badges & Chips`), `CAT-021` (`Data Tables`). |
| **12. Web Applicability** | `YES` (responsive filter strip with popover facet pickers and active filter removal chips). |
| **13. Native Applicability** | `YES` (horizontal filter pill strip opening bottom-sheet facet selectors). |
| **14. Classification** | `Shared Filter-AST State (`@evra-ui/core`) + Separate Web Popover / Native Sheet Composers` (`HEADLESS_AND_STYLED`). |
| **15. Ownership Rationale** | Resolves reusable data-exploration composition cleanly in `Specialized` while preserving strict separation from `DataTable` (`CAT-021`) and backend business state. |

### `CAT-043` — Guided Tours & Onboarding `[PROPOSED]`

| Field | Specification |
|---|---|
| **1. Category ID** | `CAT-043` |
| **2. Category Number** | `43` |
| **3. Canonical Category Name** | `Guided Tours & Onboarding` `[PROPOSED]` |
| **4. Stable Kebab-Case Slug** | `guided-tours-and-onboarding` |
| **5. Domain** | `Specialized` |
| **6. Concise Definition** | Multi-step spotlight overlays, anchored feature coachmarks, notification beacons, and onboarding progress checklists. |
| **7. Primary Responsibility** | Sequence non-destructive instructional highlights over existing UI targets using `CAT-045` (`Overlay`), `CAT-046` (`FocusScope`), and `CAT-048` (`FloatingAnchor`). |
| **8. Scope and Boundaries** | Includes step-guided onboarding highlights and coachmarks; excludes generic `Popover`/`Tooltip` (`CAT-028`), navigation `Stepper` (`CAT-016`), and empty dataset cards (`CAT-029`). |
| **9. Representative Components** | `Tour`, `TourStep`, `SpotlightOverlay`, `Coachmark`, `OnboardingChecklist`, `FeatureBeacon` |
| **10. Explicit Exclusions** | `Tooltip`, `Popover` -> `CAT-028` (`Tooltips & Popovers`); `Stepper` -> `CAT-016` (`Tabs, Breadcrumbs & Steppers`); `EmptyState` -> `CAT-029` (`Empty States & Error Fallbacks`). |
| **11. Related Categories** | `CAT-028` (`Tooltips & Popovers`), `CAT-045` (`Portals & Overlay Layers`), `CAT-046` (`Focus & Interaction Guards`), `CAT-048` (`Positioning & Floating Anchors`). |
| **12. Web Applicability** | `YES` (spotlight SVG/backdrop cutout + anchored popover dialog, focus restoration on skip/finish, `SC 2.4.11` non-obscured step scrolling). |
| **13. Native Applicability** | `YES` (measured host window rect highlight overlay + accessible next/skip coachmark card via `measureInWindow`). |
| **14. Classification** | `Shared Tour Step State Machine (`@evra-ui/core`) + Platform Measurement & Overlay Split` (`HEADLESS_AND_STYLED`). |
| **15. Ownership Rationale** | Orchestrates sequenced target-tracking overlays across screens, distinct from single-trigger `Popover` (`CAT-028`). |
