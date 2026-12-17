# Navigation Categories (`CAT-015` – `CAT-017`)

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-124` |
| **Title** | Navigation Categories (`CAT-015` – `CAT-017`) |
| **Version** | `1.0.0` |
| **Status** | `APPROVED` |
| **Approved Date** | `2026-12-17` |
| **Approved By** | `Ezhil` *(Maintainer — `DEC-P3-M1-001`, `DEC-P3-M1-002`, `DEC-P3-M1-003`; M1.1 evidence `EVRA-DOC-133`–`139`)* |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Software Architect & Navigation Lead |
| **Reviewer** | Maintainer (`Ezhil` — Approved `2026-12-17`) |
| **Purpose** | Define, bound, and classify all three component categories in the `Navigation` domain (`15–17`) with complete 15-field taxonomy specifications. |
| **Scope** | `CAT-015` through `CAT-017` (`Navigation`, `15–17`); router-agnostic UI navigation landmarks, links, tabs, steppers, menus, and pagination. |
| **Related Documents** | [01-M1-COMPONENT-TAXONOMY-OVERVIEW.md](./01-M1-COMPONENT-TAXONOMY-OVERVIEW.md), [02-50-CATEGORY-MASTER-CATALOGUE.md](./02-50-CATEGORY-MASTER-CATALOGUE.md), [03-FOUNDATION-CATEGORIES.md](./03-FOUNDATION-CATEGORIES.md), [04-FORM-CATEGORIES.md](./04-FORM-CATEGORIES.md), [08-ADVANCED-LAYOUT-CATEGORIES.md](./08-ADVANCED-LAYOUT-CATEGORIES.md), [11-COMPONENT-CATEGORY-OWNERSHIP-MATRIX.md](./11-COMPONENT-CATEGORY-OWNERSHIP-MATRIX.md) |
| **Source References** | `SRC-003` Section 2 (`L95`, `15–17`: *"Application navigation"*), Section 6 (`Pagination` in `DataTable` L574; `Navigation` ref in `DatePicker` L571), Section 8 (`Tabs` L651, `Menu` L679). |

---

## 1. Domain Purpose & Structural Rules

The **Navigation** domain (`CAT-015`–`CAT-017`) provides router-agnostic UI controls for traversing screens, views, hierarchies, and command menus. Consistent with `EVRA-DOC-009` Section 3, EVRA UI owns visual/semantic navigation widgets without bundling Next.js Router, React Router, or Expo Router logic directly.

---

## 2. Category Specifications (`CAT-015` – `CAT-017`)

### `CAT-015` — Navigation Bars & Links `[PROPOSED]`

| Field | Specification |
|---|---|
| **1. Category ID** | `CAT-015` |
| **2. Category Number** | `15` |
| **3. Canonical Category Name** | `Navigation Bars & Links` `[PROPOSED]` |
| **4. Stable Kebab-Case Slug** | `navigation-bars-and-links` |
| **5. Domain** | `Navigation` |
| **6. Concise Definition** | Hyperlink triggers, top navigation headers, vertical navigation rails/items, and mobile bottom navigation bars. |
| **7. Primary Responsibility** | Render accessible navigation landmarks, active-destination indicators, and router-composable link primitives (`asChild` / `render` on Web triggers per `ADR-007`). |
| **8. Scope and Boundaries** | Includes inline/navigation links and primary navigation bar widgets; excludes full multi-region page frames (`AppShell`), sliding `Drawer` overlays, and push action `Button`s. |
| **9. Representative Components** | `Link`, `NavBar`, `NavList`, `NavItem`, `NavRail`, `BottomNavBar` |
| **10. Explicit Exclusions** | `Button` -> `CAT-003` (`Buttons`); `AppShell` -> `CAT-030` (`Application Shells`); `Drawer` -> `CAT-033` (`Drawers & Bottom Sheets`); `SkipLink` -> `CAT-047` (`Accessibility Helpers`); `Breadcrumbs`, `Tabs` -> `CAT-016`. |
| **11. Related Categories** | `CAT-003` (`Buttons`), `CAT-016` (`Tabs, Breadcrumbs & Steppers`), `CAT-030` (`Application Shells`), `CAT-033` (`Drawers & Bottom Sheets`). |
| **12. Web Applicability** | `YES` (`<a href>`, `<nav aria-label>`, `aria-current="page"`, Next.js `<Link>` composition via bounded `render`/`asChild` trigger polymorphism per `ADR-007`; inline prose link exception noted in `WCAG 2.2 SC 2.5.8`). |
| **13. Native Applicability** | `YES` (`BottomNavBar` / `<Pressable>` with `accessibilityRole="link"` or `"tab"`, `accessibilityState={{ selected }}`, Expo Router callback integration). |
| **14. Classification** | `Shared Active-Item Contract + Separate Web/Native Renderers` (`STYLED_WITH_BASIC_BEHAVIOR`). |
| **15. Ownership Rationale** | Centralizes primary destination navigation widgets without encroaching on full-page frame shells (`CAT-030`). |

### `CAT-016` — Tabs, Breadcrumbs & Steppers `[PROPOSED]`

| Field | Specification |
|---|---|
| **1. Category ID** | `CAT-016` |
| **2. Category Number** | `16` |
| **3. Canonical Category Name** | `Tabs, Breadcrumbs & Steppers` `[PROPOSED]` |
| **4. Stable Kebab-Case Slug** | `tabs-breadcrumbs-and-steppers` |
| **5. Domain** | `Navigation` |
| **6. Concise Definition** | View-switching tab lists, segmented switch bars, hierarchical breadcrumb trails, and sequential multi-step wizards. |
| **7. Primary Responsibility** | Manage active tab/step/segment selection (`@evra-ui/core` controllable selection state), arrow-key roving focus (`@evra-ui/headless-web`), and hierarchy/progress semantics. |
| **8. Scope and Boundaries** | Includes `Tabs`, `SegmentedControl`, `Breadcrumbs`, and `Stepper`; excludes boolean/form inputs (`Checkbox`/`Radio`) and collapsible content cards (`Accordion`). |
| **9. Representative Components** | `Tabs`, `TabList`, `Tab`, `TabPanel`, `SegmentedControl`, `Breadcrumbs`, `BreadcrumbItem`, `Stepper`, `Step` |
| **10. Explicit Exclusions** | `RadioGroup` -> `CAT-010` (`Selection Controls`); `Accordion` -> `CAT-019` (`Cards & Disclosure Content`); `Progress` -> `CAT-026` (`Progress & Loading`). |
| **11. Related Categories** | `CAT-015` (`Navigation Bars & Links`), `CAT-019` (`Cards & Disclosure Content`), `CAT-026` (`Progress & Loading`). |
| **12. Web Applicability** | `YES` (`role="tablist"`/`"tab"`/`"tabpanel"`, automatic vs. manual activation roving `tabIndex`, `<nav aria-label="Breadcrumb">` with `aria-current` `"page"` / `"step"`). |
| **13. Native Applicability** | `YES` (scrollable native tab bars, `SegmentedControl`, vertical/compact steppers using `accessibilityRole="tab"` & `accessibilityState={{ selected }}`). |
| **14. Classification** | `Shared Selection/Step Model (`@evra-ui/core`) + Platform Headless & Styled Split` (`HEADLESS_AND_STYLED` per `ADR-003`). |
| **15. Ownership Rationale** | Preserves `Tabs` (`SRC-003` L651) alongside closely aligned view/sequence navigation controls (`Breadcrumbs`, `Stepper`) inside Navigation's 3-slot allocation. |

### `CAT-017` — Menus & Pagination `[PROPOSED]`

| Field | Specification |
|---|---|
| **1. Category ID** | `CAT-017` |
| **2. Category Number** | `17` |
| **3. Canonical Category Name** | `Menus & Pagination` `[PROPOSED]` |
| **4. Stable Kebab-Case Slug** | `menus-and-pagination` |
| **5. Domain** | `Navigation` |
| **6. Concise Definition** | Floating or contextual action/navigation command menus and discrete dataset page-navigation controls (`Pagination`). |
| **7. Primary Responsibility** | Coordinate popup menu item focus/keyboard/dismissal (`CAT-046`/`CAT-048`) and pure page-window range math (`@evra-ui/core`) for paged datasets. |
| **8. Scope and Boundaries** | Includes popup `Menu`, `ContextMenu`, `MenuItem`, and `Pagination`; excludes form value dropdowns (`Select`) and global `Cmd+K` search dialogs (`CommandPalette`). |
| **9. Representative Components** | `Menu`, `MenuTrigger`, `MenuList`, `MenuItem`, `ContextMenu`, `DropdownMenu`, `Pagination`, `PaginationItem` |
| **10. Explicit Exclusions** | `Select`, `Combobox` -> `CAT-011` (`Select & Combobox`); `DataTable` -> `CAT-021` (`Data Tables` composes `Pagination`); `Popover` -> `CAT-028` (`Tooltips & Popovers`); `CommandPalette` -> `CAT-038` (`Command & Shortcut Palettes`); `ActionSheet` -> `CAT-033` (`Drawers & Bottom Sheets`). |
| **11. Related Categories** | `CAT-011` (`Select & Combobox`), `CAT-021` (`Data Tables`), `CAT-028` (`Tooltips & Popovers`), `CAT-045` (`Portals & Overlay Layers`), `CAT-046` (`Focus & Interaction Guards`), `CAT-048` (`Positioning & Floating Anchors`). |
| **12. Web Applicability** | `YES` (WAI-ARIA `role="menu"`/`"menuitem"`, Arrow/Home/End/typeahead focus, `<nav aria-label="Pagination">` with `aria-current="page"`). |
| **13. Native Applicability** | `YES` (`Menu` adapts to anchored RN modal popover or native sheet; `Pagination` uses compact prev/next/page pill buttons with `hitSlop` compliance). |
| **14. Classification** | `Shared Menu/Pagination Algorithms (`@evra-ui/core`) + Platform Headless & Styled Split` (`HEADLESS_AND_STYLED` / `STYLED_WITH_BASIC_BEHAVIOR`). |
| **15. Ownership Rationale** | Resolves `SRC-003` L574 (`DataTable` composes `Pagination`) & L679 (`Menu`) cleanly under one canonical Navigation slot without distorting `Data Tables` (`CAT-021`). |
