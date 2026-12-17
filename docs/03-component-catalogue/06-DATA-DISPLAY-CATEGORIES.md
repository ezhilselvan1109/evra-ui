# Data Display Categories (`CAT-018` – `CAT-023`)

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-125` |
| **Title** | Data Display Categories (`CAT-018` – `CAT-023`) |
| **Version** | `1.0.0` |
| **Status** | `APPROVED` |
| **Approved Date** | `2026-12-17` |
| **Approved By** | `Ezhil` *(Maintainer — `DEC-P3-M1-001`, `DEC-P3-M1-002`, `DEC-P3-M1-003`; M1.1 evidence `EVRA-DOC-133`–`139`)* |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Software Architect & Data Presentation Lead |
| **Reviewer** | Maintainer (`Ezhil` — Approved `2026-12-17`) |
| **Purpose** | Define, bound, and classify all six component categories in the `Data Display` domain (`18–23`) with complete 15-field taxonomy specifications. |
| **Scope** | `CAT-018` through `CAT-023` (`Data Display`, `18–23`): avatars/badges/chips, cards/disclosure, lists/trees, data tables, media/galleries, and data visualization. |
| **Related Documents** | [01-M1-COMPONENT-TAXONOMY-OVERVIEW.md](./01-M1-COMPONENT-TAXONOMY-OVERVIEW.md), [02-50-CATEGORY-MASTER-CATALOGUE.md](./02-50-CATEGORY-MASTER-CATALOGUE.md), [03-FOUNDATION-CATEGORIES.md](./03-FOUNDATION-CATEGORIES.md), [04-FORM-CATEGORIES.md](./04-FORM-CATEGORIES.md), [05-NAVIGATION-CATEGORIES.md](./05-NAVIGATION-CATEGORIES.md), [11-COMPONENT-CATEGORY-OWNERSHIP-MATRIX.md](./11-COMPONENT-CATEGORY-OWNERSHIP-MATRIX.md) |
| **Source References** | `SRC-003` Section 2 (`L96`, `18–23`: *"Presenting information"*; `L108` `Data Tables` -> `DataTable`; `L109` `Data Visualization` -> `ChartTooltip`), Section 6 (`DataTable` -> `Table, Checkbox, Pagination`; `Select` -> `List`; `ProductCard` exclusion; `Card`; `Image`), Section 8 (`Card`). |

---

## 1. Domain Purpose & Structural Rules

The **Data Display** domain (`CAT-018`–`CAT-023`) presents structured informational records, media, and quantitative visuals cleanly across light/dark themes and responsive Web/Native viewports. `Data Visualization` (`CAT-023`) is anchored explicitly here rather than `Specialized` (`36–43`), resolving the `EVRA-DOC-013` Section 12 domain-placement ambiguity while keeping domain-coupled business entities such as `ProductCard` (`SRC-003` L576, `EVRA-DOC-009` Sec. 4, `Q-021`) strictly excluded.

---

## 2. Category Specifications (`CAT-018` – `CAT-023`)

### `CAT-018` — Avatars, Badges & Chips `[PROPOSED]`

| Field | Specification |
|---|---|
| **1. Category ID** | `CAT-018` |
| **2. Category Number** | `18` |
| **3. Canonical Category Name** | `Avatars, Badges & Chips` `[PROPOSED]` |
| **4. Stable Kebab-Case Slug** | `avatars-badges-and-chips` |
| **5. Domain** | `Data Display` |
| **6. Concise Definition** | Compact identity portraits, numerical/dot status badges, category tags, and optionally dismissible metadata chips. |
| **7. Primary Responsibility** | Communicate compact entity identity, live counts, statuses, and taxonomy labels concisely without stealing large screen regions. |
| **8. Scope and Boundaries** | Includes `Avatar`, `AvatarGroup`, `Badge`, `StatusDot`, `Tag`, and `Chip`; excludes editable chip-entry form inputs (`TagInput`), generic user-action buttons (`Button`), and large alert banners (`Alert`). |
| **9. Representative Components** | `Avatar`, `AvatarGroup`, `Badge`, `StatusDot`, `Tag`, `Chip` |
| **10. Explicit Exclusions** | `TagInput` -> `CAT-014` (`Token & Verification Inputs`); `Button`, `IconButton` -> `CAT-003` (`Buttons`); `Alert`, `Banner` -> `CAT-024` (`Alerts & Banners`); `Image` -> `CAT-022` (`Media & Galleries`). |
| **11. Related Categories** | `CAT-004` (`Icons`), `CAT-014` (`Token & Verification Inputs`), `CAT-022` (`Media & Galleries`), `CAT-024` (`Alerts & Banners`). |
| **12. Web Applicability** | `YES` (`<span>`/`<img>` initials fallback, dismiss `<button>` inside removable `Chip` enforcing `SC 2.5.8` spacing/size, high-contrast status tokens). |
| **13. Native Applicability** | `YES` (`<View>`, `<Image>`, `<Text>` fallback, `<Pressable>` close action with `hitSlop` >= `44x44 pt` / `48x48 dp`). |
| **14. Classification** | `Shared Contract + Separate Web/Native Renderers` (`STYLED_ONLY` / `STYLED_WITH_BASIC_BEHAVIOR` when dismissible). |
| **15. Ownership Rationale** | Consolidates compact identity/status micro-presenters into one cohesive Data Display category without fragmenting `Badge`, `Tag`, and `Chip`. |

### `CAT-019` — Cards & Disclosure Content `[PROPOSED]`

| Field | Specification |
|---|---|
| **1. Category ID** | `CAT-019` |
| **2. Category Number** | `19` |
| **3. Canonical Category Name** | `Cards & Disclosure Content` `[PROPOSED]` |
| **4. Stable Kebab-Case Slug** | `cards-and-disclosure-content` |
| **5. Domain** | `Data Display` |
| **6. Concise Definition** | Multi-slot content cards, metric/KPI summary tiles, expandable accordions, and generic collapsible disclosure panels. |
| **7. Primary Responsibility** | Group structured informational regions (`CardHeader`/`Body`/`Footer`) and manage accessible expand/collapse state via `@evra-ui/core` `useDisclosure`. |
| **8. Scope and Boundaries** | Includes domain-agnostic structured cards, stat tiles, `Accordion`, and `Collapsible`; excludes low-level unopinionated surfaces (`Surface`/`Paper`), navigation `Tabs`, and business-coupled cards (`ProductCard` excluded per `EVRA-DOC-009` & `Q-021`). |
| **9. Representative Components** | `Card`, `CardHeader`, `CardBody`, `CardFooter`, `StatCard`, `Accordion`, `AccordionItem`, `Collapsible` |
| **10. Explicit Exclusions** | `Surface`, `Paper` -> `CAT-006` (`Surfaces & Elevation`); `Tabs` -> `CAT-016` (`Tabs, Breadcrumbs & Steppers`); `Dialog` -> `CAT-027` (`Dialogs & Modals`); `ProductCard` (`SRC-003` L576) -> **`OUT_OF_SCOPE`** (`EVRA-DOC-009` Sec. 4 / `Q-021`, demo app only). |
| **11. Related Categories** | `CAT-006` (`Surfaces & Elevation`), `CAT-016` (`Tabs, Breadcrumbs & Steppers`), `CAT-022` (`Media & Galleries`). |
| **12. Web Applicability** | `YES` (`<article>`/`<section>`, `<button aria-expanded aria-controls>` disclosure triggers, keyboard `Enter`/`Space`/optional `Arrow` accordion navigation). |
| **13. Native Applicability** | `YES` (`<View>` cards + `<Pressable>` headers with `accessibilityState={{ expanded }}` and smooth layout collapse). |
| **14. Classification** | `Shared Disclosure State (`@evra-ui/core`) + Separate Web/Native Layouts` (`STYLED_ONLY` for static `Card`; `HEADLESS_AND_STYLED` for `Accordion`). |
| **15. Ownership Rationale** | Preserves `Card` (`SRC-003` L650) inside Data Display cleanly while isolating domain-specific `ProductCard` outside `@evra-ui/*` core packages (`Q-021`). |

### `CAT-020` — Lists & Trees `[PROPOSED]`

| Field | Specification |
|---|---|
| **1. Category ID** | `CAT-020` |
| **2. Category Number** | `20` |
| **3. Canonical Category Name** | `Lists & Trees` `[PROPOSED]` |
| **4. Stable Kebab-Case Slug** | `lists-and-trees` |
| **5. Domain** | `Data Display` |
| **6. Concise Definition** | Vertical item lists, structured key-value description lists, expandable hierarchical tree views, and chronological timelines. |
| **7. Primary Responsibility** | Render structured sequences and nested node hierarchies cleanly with accessible tree-item expansion and optional selection semantics. |
| **8. Scope and Boundaries** | Includes general display `List`, `DescriptionList`, `TreeView`, and `Timeline`; excludes popup form `Option` lists (`CAT-011`), popup `Menu` (`CAT-017`), tabular grids (`CAT-021`), and virtualized scroll engines (`CAT-034`). |
| **9. Representative Components** | `List`, `ListItem`, `ListSubheader`, `DescriptionList`, `TreeView`, `TreeItem`, `Timeline`, `TimelineItem` |
| **10. Explicit Exclusions** | `Option` (`Select`) -> `CAT-011` (`Select & Combobox`); `MenuList`, `MenuItem` -> `CAT-017` (`Menus & Pagination`); `Table`, `DataTable` -> `CAT-021` (`Data Tables`); `VirtualList` -> `CAT-034` (`Scroll Areas & Virtualization`); `SortableList` -> `CAT-041` (`Sortable & Drag-Reorder`). |
| **11. Related Categories** | `CAT-005` (`Dividers & Separators`), `CAT-011` (`Select & Combobox`), `CAT-034` (`Scroll Areas & Virtualization`), `CAT-041` (`Sortable & Drag-Reorder`). |
| **12. Web Applicability** | `YES` (`<ul>`/`<ol>`/`<dl>`, WAI-ARIA `role="tree"`/`"treeitem"`/`aria-expanded` for interactive `TreeView` keyboard traversal). |
| **13. Native Applicability** | `YES` (`<View>` item rows, expandable tree nodes, chronological connectors, composable inside Native `VirtualList`/`FlatList`). |
| **14. Classification** | `Shared Collection/Tree Expansion Model (`@evra-ui/core`) + Platform Split` (`STYLED_ONLY` for static lists; `HEADLESS_AND_STYLED` for interactive `TreeView`). |
| **15. Ownership Rationale** | Resolves `SRC-003` L569–570 composition edge (`Select`/`Autocomplete` compose `List`) while clarifying that `Option` belongs to `CAT-011` and generic display `List` lives in `Data Display`. |

### `CAT-021` — Data Tables `[SOURCE_DERIVED]`

| Field | Specification |
|---|---|
| **1. Category ID** | `CAT-021` |
| **2. Category Number** | `21` |
| **3. Canonical Category Name** | `Data Tables` `[SOURCE_DERIVED]` *(Verbatim from `SRC-003` L108 `"Data Tables"`)* |
| **4. Stable Kebab-Case Slug** | `data-tables` |
| **5. Domain** | `Data Display` |
| **6. Concise Definition** | Semantic static tables and interactive structured data grids featuring column sorting, row selection, sticky headers, and composed pagination. |
| **7. Primary Responsibility** | Present structured multi-column tabular records clearly (`Table`) and coordinate sorting/selection/pagination composition (`DataTable` composing `Table`, `CAT-010 Checkbox`, `CAT-017 Pagination` per `SRC-003` L574). |
| **8. Scope and Boundaries** | Includes structural `Table` primitives and feature-complete `DataTable` composites; excludes external filtering query bars (`CAT-042`) and windowed virtual scroll wrappers (`CAT-034`). |
| **9. Representative Components** | `Table`, `TableHead`, `TableBody`, `TableRow`, `TableCell`, `DataTable` |
| **10. Explicit Exclusions** | `Checkbox` -> `CAT-010` (`Selection Controls`); `Pagination` -> `CAT-017` (`Menus & Pagination`); `FilterBar` -> `CAT-042` (`Search, Filter & Query Builders`); `VirtualGrid` -> `CAT-034` (`Scroll Areas & Virtualization`). |
| **11. Related Categories** | `CAT-010` (`Selection Controls`), `CAT-017` (`Menus & Pagination`), `CAT-034` (`Scroll Areas & Virtualization`), `CAT-042` (`Search, Filter & Query Builders`). |
| **12. Web Applicability** | `PRIMARY` (semantic `<table>`/`<thead>`/`<tbody>`/`<th scope="col" aria-sort>`, sticky headers respecting `SC 2.4.11`). |
| **13. Native Applicability** | `ADAPTED` (React Native lacks HTML `<table>`; renders horizontally scrollable synchronized column views or responsive stacked record cards). |
| **14. Classification** | `Web-Primary + Native-Adapted Layout Contract` (`STYLED_ONLY` for `Table`; `HEADLESS_AND_STYLED` for interactive `DataTable`). |
| **15. Ownership Rationale** | Explicitly required by `SRC-003` L108 (`"DataTable belongs to Data Tables"`) and L574 (`DataTable` composes `Table`, avoiding duplicate `Tables` vs. `Data Tables` categories). |

### `CAT-022` — Media & Galleries `[PROPOSED]`

| Field | Specification |
|---|---|
| **1. Category ID** | `CAT-022` |
| **2. Category Number** | `22` |
| **3. Canonical Category Name** | `Media & Galleries` `[PROPOSED]` |
| **4. Stable Kebab-Case Slug** | `media-and-galleries` |
| **5. Domain** | `Data Display` |
| **6. Concise Definition** | Responsive images, lazy-loading fallbacks, multi-item carousels, and grid/lightbox media galleries. |
| **7. Primary Responsibility** | Display visual media safely with aspect-ratio containment, loading skeletons/error fallbacks, alt-text enforcement, and keyboard/swipe carousel navigation. |
| **8. Scope and Boundaries** | Includes `Image`, `Carousel`, `ImageGallery`, and `MediaFrame`; excludes compact user `Avatar` circles, vector `Icon` glyphs, and quantitative charts. |
| **9. Representative Components** | `Image`, `Carousel`, `ImageGallery`, `MediaFrame` |
| **10. Explicit Exclusions** | `Icon` -> `CAT-004` (`Icons`); `Avatar` -> `CAT-018` (`Avatars, Badges & Chips`); `Skeleton` -> `CAT-026` (`Progress & Loading`); `FileUpload` -> `CAT-013` (`File Upload & Dropzones`). |
| **11. Related Categories** | `CAT-001` (`Layout Primitives` / `AspectRatio`), `CAT-018` (`Avatars, Badges & Chips`), `CAT-026` (`Progress & Loading`). |
| **12. Web Applicability** | `YES` (`<img alt>` / `<picture>`, lazy-loading fallbacks, WAI-ARIA carousel prev/next/pause controls satisfying `SC 2.5.7` swipe alternatives). |
| **13. Native Applicability** | `YES` (`<Image>` / Expo Image adapter option without mandatory native binary locks per `CON-008`, horizontal paged carousel with accessible pagination controls). |
| **14. Classification** | `Shared Media/Carousel State + Separate Web/Native Renderers` (`STYLED_WITH_BASIC_BEHAVIOR` for `Image`; `HEADLESS_AND_STYLED` for `Carousel`). |
| **15. Ownership Rationale** | Houses `Image` (`SRC-003` L576) and rich visual media viewers cleanly inside Data Display rather than overloading Foundation. |

### `CAT-023` — Data Visualization `[SOURCE_DERIVED]`

| Field | Specification |
|---|---|
| **1. Category ID** | `CAT-023` |
| **2. Category Number** | `23` |
| **3. Canonical Category Name** | `Data Visualization` `[SOURCE_DERIVED]` *(Verbatim from `SRC-003` L109 `"Data Visualization"`)* |
| **4. Stable Kebab-Case Slug** | `data-visualization` |
| **5. Domain** | `Data Display` |
| **6. Concise Definition** | Quantitative data charts, sparklines, coordinate axes, chart legends, and synchronized interactive `ChartTooltip` overlays. |
| **7. Primary Responsibility** | Render accessible statistical charts, accessible data-table/summary alternatives (`WCAG 2.2`), and synchronized chart hover/touch crosshair tooltips. |
| **8. Scope and Boundaries** | Includes charts, chart axes/legends, and `ChartTooltip`; excludes generic UI `Tooltip`/`Popover` (`CAT-028`) and tabular `DataTable` (`CAT-021`). *(Deferred vs. phased chart scope tracked in `Q-021`.)* |
| **9. Representative Components** | `ChartContainer`, `BarChart`, `LineChart`, `AreaChart`, `PieChart`, `Sparkline`, `ChartTooltip`, `ChartLegend`, `ChartAxis` |
| **10. Explicit Exclusions** | `Tooltip`, `Popover` -> `CAT-028` (`Tooltips & Popovers`); `DataTable`, `Table` -> `CAT-021` (`Data Tables`); `Progress` -> `CAT-026` (`Progress & Loading`). |
| **11. Related Categories** | `CAT-021` (`Data Tables`), `CAT-028` (`Tooltips & Popovers`), `CAT-048` (`Positioning & Floating Anchors`). |
| **12. Web Applicability** | `YES` (responsive `<svg>` / accessible `<figure>` + keyboard-inspectable data points + `ChartTooltip` positioning). |
| **13. Native Applicability** | `YES` (`react-native-svg` optional peer boundary matching `@evra-ui/icons/native` `CON-008` policy + touch-scrub `ChartTooltip` readout). |
| **14. Classification** | `Shared Scale/Series Formatting Math (`@evra-ui/core`) + Separate Web SVG/Native SVG Renderers` (`HEADLESS_AND_STYLED`, complex `Q-021` milestone scope). |
| **15. Ownership Rationale** | Directly enforces `SRC-003` L109 (`"ChartTooltip belongs to Data Visualization"`) and resolves `EVRA-DOC-013` Sec. 12 placement under `Data Display`. |
