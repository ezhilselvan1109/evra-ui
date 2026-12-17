# Advanced Layout Categories (`CAT-030` – `CAT-035`)

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-127` |
| **Title** | Advanced Layout Categories (`CAT-030` – `CAT-035`) |
| **Version** | `1.0.0` |
| **Status** | `APPROVED` |
| **Approved Date** | `2026-12-17` |
| **Approved By** | `Ezhil` *(Maintainer — `DEC-P3-M1-001`, `DEC-P3-M1-002`, `DEC-P3-M1-003`; M1.1 evidence `EVRA-DOC-133`–`139`)* |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Software Architect & Layout Systems Lead |
| **Reviewer** | Maintainer (`Ezhil` — Approved `2026-12-17`) |
| **Purpose** | Define, bound, and classify all six component categories in the `Advanced Layout` domain (`30–35`) with complete 15-field taxonomy specifications. |
| **Scope** | `CAT-030` through `CAT-035` (`Advanced Layout`, `30–35`): app shells, grid systems, split/resizable panes, drawers/sheets, scroll/virtualized views, and responsive/adaptive containers. |
| **Related Documents** | [01-M1-COMPONENT-TAXONOMY-OVERVIEW.md](./01-M1-COMPONENT-TAXONOMY-OVERVIEW.md), [02-50-CATEGORY-MASTER-CATALOGUE.md](./02-50-CATEGORY-MASTER-CATALOGUE.md), [03-FOUNDATION-CATEGORIES.md](./03-FOUNDATION-CATEGORIES.md), [05-NAVIGATION-CATEGORIES.md](./05-NAVIGATION-CATEGORIES.md), [07-FEEDBACK-CATEGORIES.md](./07-FEEDBACK-CATEGORIES.md), [11-COMPONENT-CATEGORY-OWNERSHIP-MATRIX.md](./11-COMPONENT-CATEGORY-OWNERSHIP-MATRIX.md) |
| **Source References** | `SRC-003` Section 2 (`L98`, `30–35`: *"Complex application layouts"*). *(Note: `0` numbered categories enumerated in `SRC-003`; all 6 category names are authored `PROPOSED` for M1 review.)* |

---

## 1. Domain Purpose & Structural Rules

The **Advanced Layout** domain (`CAT-030`–`CAT-035`) captures complex multi-region, stateful, virtualized, and viewport-adaptive structural components that go beyond atomic Foundation spacing (`CAT-001` `Box`/`Stack`). On Web, sticky chrome inside shells/scroll areas must enforce `scroll-margin` / `scroll-padding` offsets per `WCAG 2.2 SC 2.4.11 Focus Not Obscured` (`EVRA-ADR-008`, `EVRA-DOC-052`).

---

## 2. Category Specifications (`CAT-030` – `CAT-035`)

### `CAT-030` — Application Shells `[PROPOSED]`

| Field | Specification |
|---|---|
| **1. Category ID** | `CAT-030` |
| **2. Category Number** | `30` |
| **3. Canonical Category Name** | `Application Shells` `[PROPOSED]` |
| **4. Stable Kebab-Case Slug** | `application-shells` |
| **5. Domain** | `Advanced Layout` |
| **6. Concise Definition** | Full-screen multi-region application frame orchestrating header, collapsible sidebar, main scrollable workspace, aside, and footer regions. |
| **7. Primary Responsibility** | Coordinate responsive layout landmarks, collapsible rail persistence, and non-obscuring sticky offsets across Web and Native app frames. |
| **8. Scope and Boundaries** | Includes structural `AppShell` and named layout regions (`AppHeader`, `AppSidebar`, `AppMain`, `AppFooter`); excludes navigation link items (`NavBar`/`NavList`) and overlay slide-over `Drawer`s. |
| **9. Representative Components** | `AppShell`, `AppHeader`, `AppSidebar`, `AppMain`, `AppFooter` |
| **10. Explicit Exclusions** | `NavBar`, `NavList`, `BottomNavBar` -> `CAT-015` (`Navigation Bars & Links`); `Drawer` -> `CAT-033` (`Drawers & Bottom Sheets`); `Box`, `Stack` -> `CAT-001` (`Layout Primitives`). |
| **11. Related Categories** | `CAT-015` (`Navigation Bars & Links`), `CAT-033` (`Drawers & Bottom Sheets`), `CAT-035` (`Responsive & Adaptive Containers`), `CAT-047` (`Accessibility Helpers` `SkipLink`). |
| **12. Web Applicability** | `YES` (CSS Grid layout regions, `<header>`/`<main>`/`<aside>`/`<footer>` HTML5 landmarks, `scroll-padding` protection for sticky headers per `WCAG 2.2 SC 2.4.11`). |
| **13. Native Applicability** | `YES` (Safe-area bounded top bar + main content + bottom slot or tablet side column without desktop hover-expand sidebars). |
| **14. Classification** | `Shared Slot/Collapse State + Separate Web Grid / Native Frame Implementations` (`HEADLESS_AND_STYLED` when collapsible / `STYLED_ONLY` static). |
| **15. Ownership Rationale** | Orchestrates full-application structural composition (`Advanced Layout`), distinct from atomic `Box` (`CAT-001`) and navigation item widgets (`CAT-015`). |

### `CAT-031` — Grid Systems `[PROPOSED]`

| Field | Specification |
|---|---|
| **1. Category ID** | `CAT-031` |
| **2. Category Number** | `31` |
| **3. Canonical Category Name** | `Grid Systems` `[PROPOSED]` |
| **4. Stable Kebab-Case Slug** | `grid-systems` |
| **5. Domain** | `Advanced Layout` |
| **6. Concise Definition** | Responsive 12-column, auto-fit, bento, and variable-height masonry layout grids (`Grid`, `GridItem`, `MasonryGrid`). |
| **7. Primary Responsibility** | Arrange two-dimensional multi-column layouts using breakpoint-aware column spans, gutters, and row alignment tokens. |
| **8. Scope and Boundaries** | Includes two-dimensional breakpoint grids (`Grid`, `SimpleGrid`, `MasonryGrid`, `BentoGrid`); excludes 1D `Stack`/`Flex` (`CAT-001`), tabular `Table` (`CAT-021`), and virtualized collection engines (`CAT-034`). |
| **9. Representative Components** | `Grid`, `GridItem`, `SimpleGrid`, `MasonryGrid`, `BentoGrid` |
| **10. Explicit Exclusions** | `Box`, `Stack`, `Flex` -> `CAT-001` (`Layout Primitives`); `Table`, `DataTable` -> `CAT-021` (`Data Tables`); `VirtualGrid` -> `CAT-034` (`Scroll Areas & Virtualization`). |
| **11. Related Categories** | `CAT-001` (`Layout Primitives`), `CAT-034` (`Scroll Areas & Virtualization`), `CAT-035` (`Responsive & Adaptive Containers`). |
| **12. Web Applicability** | `YES` (CSS Grid `grid-template-columns`, CSS gap/span custom properties, container/breakpoint responsiveness, RSC-safe static mode). |
| **13. Native Applicability** | `ADAPTED` (Yoga lacks full CSS Grid; computes responsive column percentages/masonry column buckets dynamically via layout measurement). |
| **14. Classification** | `Shared Responsive Column Contract + Web CSS Grid / Native Flex-Column Split` (`STYLED_ONLY` / `STYLED_WITH_BASIC_BEHAVIOR` for dynamic masonry). |
| **15. Ownership Rationale** | Two-dimensional breakpoint grid engines carry significantly higher structural complexity than 1D Foundation `Stack`/`Flex` (`CAT-001`). |

### `CAT-032` — Split & Resizable Panes `[PROPOSED]`

| Field | Specification |
|---|---|
| **1. Category ID** | `CAT-032` |
| **2. Category Number** | `32` |
| **3. Canonical Category Name** | `Split & Resizable Panes` `[PROPOSED]` |
| **4. Stable Kebab-Case Slug** | `split-and-resizable-panes` |
| **5. Domain** | `Advanced Layout` |
| **6. Concise Definition** | Multi-panel containers divided by interactive draggable and keyboard-adjustable splitter handles (`SplitPane`, `ResizablePanelGroup`). |
| **7. Primary Responsibility** | Persist and clamp adjacent panel ratios dynamically with pointer dragging, collapse snaps, keyboard arrow adjustment, and `SC 2.5.7` non-drag step alternatives. |
| **8. Scope and Boundaries** | Includes multi-pane horizontal/vertical splitters and handle controls; excludes static hairlines (`Divider`), edge overlay `Drawer`s (`CAT-033`), and static dual-pane `MasterDetailView` (`CAT-035`). |
| **9. Representative Components** | `SplitPane`, `ResizablePanelGroup`, `ResizablePanel`, `ResizeHandle` |
| **10. Explicit Exclusions** | `Divider` -> `CAT-005` (`Dividers & Separators`); `Drawer` -> `CAT-033` (`Drawers & Bottom Sheets`); `MasterDetailView` -> `CAT-035` (`Responsive & Adaptive Containers`). |
| **11. Related Categories** | `CAT-005` (`Dividers & Separators`), `CAT-030` (`Application Shells`), `CAT-035` (`Responsive & Adaptive Containers`). |
| **12. Web Applicability** | `PRIMARY` (`role="separator"` focusable slider/splitter with `aria-valuenow`/`min`/`max`, Left/Right/Up/Down/Home/End keyboard resizing + step fallback per `SC 2.5.7`). |
| **13. Native Applicability** | `ADAPTED` (constrained to tablet/desktop-width React Native layouts via PanResponder/gesture/button presets; collapses gracefully to single-pane or stacked panels on handsets). |
| **14. Classification** | `Web-Primary Interactive Splitter + Native Tablet/Fallback Adaptation` (`HEADLESS_AND_STYLED`). |
| **15. Ownership Rationale** | Interactive divider-ratio state machines and WAI-ARIA Window Splitter semantics warrant dedicated ownership in `Advanced Layout`. |

### `CAT-033` — Drawers & Bottom Sheets `[PROPOSED]`

| Field | Specification |
|---|---|
| **1. Category ID** | `CAT-033` |
| **2. Category Number** | `33` |
| **3. Canonical Category Name** | `Drawers & Bottom Sheets` `[PROPOSED]` |
| **4. Stable Kebab-Case Slug** | `drawers-and-bottom-sheets` |
| **5. Domain** | `Advanced Layout` |
| **6. Concise Definition** | Screen-edge slide-over drawers, side panels, snap-point bottom sheets, and mobile action sheets. |
| **7. Primary Responsibility** | Present transient or snap-positioned edge panels with backdrop dismissal, focus management (`CAT-046`), and click/button close parity alongside drag-to-dismiss gestures (`SC 2.5.7`). |
| **8. Scope and Boundaries** | Includes left/right/top/bottom slide-over panels and snap sheets; excludes centered modal prompts (`Dialog`/`AlertDialog` `CAT-027`), permanent app frame sidebars (`AppSidebar` `CAT-030`), and floating contextual `Menu` (`CAT-017`). |
| **9. Representative Components** | `Drawer`, `SideSheet`, `BottomSheet`, `ActionSheet` |
| **10. Explicit Exclusions** | `Dialog`, `AlertDialog` -> `CAT-027` (`Dialogs & Modals`); `AppSidebar` -> `CAT-030` (`Application Shells`); `Menu`, `ContextMenu` -> `CAT-017` (`Menus & Pagination`); `Portal`, `Overlay` -> `CAT-045` (`Portals & Overlay Layers`). |
| **11. Related Categories** | `CAT-027` (`Dialogs & Modals`), `CAT-030` (`Application Shells`), `CAT-045` (`Portals & Overlay Layers`), `CAT-046` (`Focus & Interaction Guards`). |
| **12. Web Applicability** | `YES` (`@evra-ui/headless-web` `Portal` + `FocusScope` + `Escape`/backdrop dismissal, CSS edge transitions honoring `prefers-reduced-motion`). |
| **13. Native Applicability** | `YES` (RN `Modal` / bottom-sheet snap gestures with Expo-safe Animated/PanResponder defaults + explicit button close per `CON-008` and `A11Y-012`–`016`). |
| **14. Classification** | `Shared Open/Snap State + Platform Sheet & Modal Adapters` (`HEADLESS_AND_STYLED` per `ADR-003`). |
| **15. Ownership Rationale** | Edge-docked layouts and bottom-sheet snap mechanics bridge Navigation chrome and overlay presentation within `Advanced Layout`. |

### `CAT-034` — Scroll Areas & Virtualization `[PROPOSED]`

| Field | Specification |
|---|---|
| **1. Category ID** | `CAT-034` |
| **2. Category Number** | `34` |
| **3. Canonical Category Name** | `Scroll Areas & Virtualization` `[PROPOSED]` |
| **4. Stable Kebab-Case Slug** | `scroll-areas-and-virtualization` |
| **5. Domain** | `Advanced Layout` |
| **6. Concise Definition** | Custom-styled scrollable viewports, sticky section header containers, and windowed virtual list/grid engines for large datasets. |
| **7. Primary Responsibility** | Virtualize large item windows cleanly, manage scroll offsets/sticky headers (`SC 2.4.11` `scroll-padding`), and wrap platform scroll primitives coherently. |
| **8. Scope and Boundaries** | Includes viewport scroll wrappers and windowed list/grid containers; excludes domain item presentation (`List` `CAT-020`, `DataTable` `CAT-021`) and reorder drag mechanics (`SortableList` `CAT-041`). |
| **9. Representative Components** | `ScrollArea`, `VirtualList`, `VirtualGrid`, `StickyHeaderSection` |
| **10. Explicit Exclusions** | `List`, `TreeView` -> `CAT-020` (`Lists & Trees`); `DataTable` -> `CAT-021` (`Data Tables`); `SortableList` -> `CAT-041` (`Sortable & Drag-Reorder`). |
| **11. Related Categories** | `CAT-020` (`Lists & Trees`), `CAT-021` (`Data Tables`), `CAT-030` (`Application Shells`). |
| **12. Web Applicability** | `YES` (accessible keyboard-scrollable container `tabIndex={0}` when non-interactive content overflows, custom subtle scrollbars, DOM measurement windowing). |
| **13. Native Applicability** | `YES` (`<ScrollView>` / `<FlatList>` / `<SectionList>` standardized EVRA props and `StyleSheet` container wrappers). |
| **14. Classification** | `Shared Window Calculation (`@evra-ui/core`) + Separate DOM Scroll/RN FlatList Adapters` (`HEADLESS_AND_STYLED` / `STYLED_WITH_BASIC_BEHAVIOR`). |
| **15. Ownership Rationale** | Isolates scroll virtualization and sticky-region math into `Advanced Layout` so `Lists`, `Select`, and `Data Tables` remain decoupled from windowing internals. |

### `CAT-035` — Responsive & Adaptive Containers `[PROPOSED]`

| Field | Specification |
|---|---|
| **1. Category ID** | `CAT-035` |
| **2. Category Number** | `35` |
| **3. Canonical Category Name** | `Responsive & Adaptive Containers` `[PROPOSED]` |
| **4. Stable Kebab-Case Slug** | `responsive-and-adaptive-containers` |
| **5. Domain** | `Advanced Layout` |
| **6. Concise Definition** | Breakpoint-bounded page containers, device safe-area inset wrappers, and responsive master-detail / multi-pane adaptive layouts. |
| **7. Primary Responsibility** | Align content max-widths to breakpoint tokens (`Container`), respect mobile hardware notches/system bars (`SafeAreaContainer`), and adapt master/detail flows cleanly across screen widths. |
| **8. Scope and Boundaries** | Includes width-constrained, inset-aware, and responsive single/dual-pane layout containers; excludes atomic `Box` (`CAT-001`), declarative visibility helper hooks/wrappers (`BreakpointShow` `CAT-050`), and drag-resizable splitters (`CAT-032`). |
| **9. Representative Components** | `Container`, `SafeAreaContainer`, `MasterDetailLayout`, `ResponsiveStack` |
| **10. Explicit Exclusions** | `Box`, `Stack` -> `CAT-001` (`Layout Primitives`); `SplitPane` -> `CAT-032` (`Split & Resizable Panes`); `BreakpointShow`, `MediaQuery` -> `CAT-050` (`Responsive & Capability Primitives`). |
| **11. Related Categories** | `CAT-001` (`Layout Primitives`), `CAT-030` (`Application Shells`), `CAT-031` (`Grid Systems`), `CAT-050` (`Responsive & Capability Primitives`). |
| **12. Web Applicability** | `YES` (`max-width` breakpoint CSS custom properties, CSS `env(safe-area-inset-*)`, responsive CSS container queries). |
| **13. Native Applicability** | `YES` (safe-area padding via Expo/RN safe-area context bridge or `SafeAreaView` fallback + handset/tablet adaptive `MasterDetailLayout`). |
| **14. Classification** | `Shared Breakpoint Token Contract + Separate Web/Native Inset & Pane Implementations` (`STYLED_ONLY` / `STYLED_WITH_BASIC_BEHAVIOR`). |
| **15. Ownership Rationale** | Bridges mobile safe-area layout needs and responsive master-detail containers cleanly inside `Advanced Layout`. |
