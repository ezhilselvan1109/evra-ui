# Foundation Categories (`CAT-001` – `CAT-006`)

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-122` |
| **Title** | Foundation Categories (`CAT-001` – `CAT-006`) |
| **Version** | `1.0.0` |
| **Status** | `APPROVED` |
| **Approved Date** | `2026-12-17` |
| **Approved By** | `Ezhil` *(Maintainer — `DEC-P3-M1-001`, `DEC-P3-M1-002`, `DEC-P3-M1-003`; M1.1 evidence `EVRA-DOC-133`–`139`)* |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Software Architect & Foundation System Lead |
| **Reviewer** | Maintainer (`Ezhil` — Approved `2026-12-17`) |
| **Purpose** | Define, bound, and classify all six component categories in the `Foundation` domain (`01–06`) with complete 15-field taxonomy specifications and platform ownership guidance. |
| **Scope** | `CAT-001` through `CAT-006` (`Foundation`, `01–06`); domain-level visual, typographic, action, icon, separator, and surface building blocks. |
| **Related Documents** | [01-M1-COMPONENT-TAXONOMY-OVERVIEW.md](./01-M1-COMPONENT-TAXONOMY-OVERVIEW.md), [02-50-CATEGORY-MASTER-CATALOGUE.md](./02-50-CATEGORY-MASTER-CATALOGUE.md), [06-DATA-DISPLAY-CATEGORIES.md](./06-DATA-DISPLAY-CATEGORIES.md), [08-ADVANCED-LAYOUT-CATEGORIES.md](./08-ADVANCED-LAYOUT-CATEGORIES.md), [11-COMPONENT-CATEGORY-OWNERSHIP-MATRIX.md](./11-COMPONENT-CATEGORY-OWNERSHIP-MATRIX.md) |
| **Source References** | `SRC-003` Section 2 (`L93`, `01–06`: *"Basic building blocks"*), Section 3 (`Buttons`), Section 4B (`buttons`), Section 8 (`Box`, `Typography`, `Divider`, `Button`, `IconButton`), Section 10 (`M10` initial components). |

---

## 1. Domain Purpose & Structural Rules

The **Foundation** domain (`CAT-001`–`CAT-006`) contains EVRA UI's lowest-level user-facing UI building blocks. Consistent with `EVRA-DOC-043` Section 3 (intra-package downward layering) and `SRC-003` Section 6, Foundation categories depend only on `@evra-ui/core`, `@evra-ui/tokens`, `@evra-ui/theme`, and their own platform headless layer—never on composite Forms, Data Display, Feedback, or Specialized categories.

---

## 2. Category Specifications (`CAT-001` – `CAT-006`)

### `CAT-001` — Layout Primitives `[PROPOSED]`

| Field | Specification |
|---|---|
| **1. Category ID** | `CAT-001` |
| **2. Category Number** | `01` |
| **3. Canonical Category Name** | `Layout Primitives` `[PROPOSED]` |
| **4. Stable Kebab-Case Slug** | `layout-primitives` |
| **5. Domain** | `Foundation` |
| **6. Concise Definition** | Fundamental box-model, flex, stack alignment, centering, and spacing wrapper components built on spacing and layout tokens. |
| **7. Primary Responsibility** | Provide ergonomic, token-aligned structural wrappers (`Box`, `Stack`, `Flex`) that organize immediate child layouts without embedding business semantics or complex page chrome. |
| **8. Scope and Boundaries** | Includes single-axis stacks, generic box wrappers, flex alignment helpers, spacers, and aspect-ratio frames; excludes multi-column responsive grids, application shells, split panes, drawers, and virtualized viewports. |
| **9. Representative Components** | `Box`, `Stack`, `HStack`, `VStack`, `Flex`, `Center`, `Spacer`, `AspectRatio` |
| **10. Explicit Exclusions** | `Grid`, `MasonryGrid` -> `CAT-031` (`Grid Systems`); `AppShell` -> `CAT-030` (`Application Shells`); `Container`, `SafeAreaBox` -> `CAT-035` (`Responsive & Adaptive Containers`); `Surface`, `Paper` -> `CAT-006` (`Surfaces & Elevation`). |
| **11. Related Categories** | `CAT-006` (`Surfaces & Elevation`), `CAT-030` (`Application Shells`), `CAT-031` (`Grid Systems`), `CAT-035` (`Responsive & Adaptive Containers`). |
| **12. Web Applicability** | `YES` (`<div>`/semantic element tag + CSS Module flex/spacing `--evra-*` custom properties; stateless exports RSC-safe via `@evra-ui/react/server`; excludes runtime `sx` prop per `ADR-007`). |
| **13. Native Applicability** | `YES` (`<View>` + Yoga Flexbox props + LRU `StyleSheet` token resolution). |
| **14. Classification** | `Shared Contract + Separate Web/Native Implementations` (`STYLED_ONLY` dominant tier). |
| **15. Ownership Rationale** | `Box` (`SRC-003` L650, L764) exemplifies Foundation's core atomic spacing primitive, distinct from page-level `Advanced Layout` (`30–35`). |

### `CAT-002` — Typography `[PROPOSED]`

| Field | Value |
|---|---|
| **1. Category ID** | `CAT-002` |
| **2. Category Number** | `02` |
| **3. Canonical Category Name** | `Typography` `[PROPOSED]` |
| **4. Stable Kebab-Case Slug** | `typography` |
| **5. Domain** | `Foundation` |
| **6. Concise Definition** | Tokenized typographic display components rendering headings, body paragraphs, captions, labels, and inline quotes/code spans with semantic accessibility roles. |
| **7. Primary Responsibility** | Map EVRA UI typography tokens (`fontFamily`, `fontSize`, `fontWeight`, `lineHeight`, semantic contrast color pairs) onto semantic HTML headings/paragraphs or Native `<Text>` nodes. |
| **8. Scope and Boundaries** | Includes general semantic text and inline typographic primitives; excludes form field label/validation slots, clickable links, multi-line syntax-highlighted code blocks, and rich-text editors. |
| **9. Representative Components** | `Typography`, `Text`, `Heading`, `Paragraph`, `Caption`, `InlineCode`, `Blockquote`, `HighlightText` |
| **10. Explicit Exclusions** | `FormLabel`, `FormHelperText` -> `CAT-007` (`Form Structure & Validation`); `Link` -> `CAT-015` (`Navigation Bars & Links`); `CodeBlock` -> `CAT-040` (`Code & Technical Content`); `VisuallyHidden` -> `CAT-047` (`Accessibility Helpers`). |
| **11. Related Categories** | `CAT-007` (`Form Structure & Validation`), `CAT-015` (`Navigation Bars & Links`), `CAT-040` (`Code & Technical Content`), `CAT-047` (`Accessibility Helpers`). |
| **12. Web Applicability** | `YES` (`<h1>`–`<h6>`, `<p>`, `<span>`, `<code>` semantic tag mapping via explicit `variant`/`tag` union per `ADR-007`; SSR/RSC safe). |
| **13. Native Applicability** | `YES` (`<Text>` with `accessibilityRole="header"` on headings, `allowFontScaling` preserved per `A11Y-018`—never disabled by default). |
| **14. Classification** | `Shared Contract + Separate Web/Native Implementations` (`STYLED_ONLY` dominant tier). |
| **15. Ownership Rationale** | `Typography` (`SRC-003` L650, L764) is a foundational visual primitive consumed universally across higher domains. |

### `CAT-003` — Buttons `[SOURCE_DERIVED]`

| Field | Specification |
|---|---|
| **1. Category ID** | `CAT-003` |
| **2. Category Number** | `03` |
| **3. Canonical Category Name** | `Buttons` `[SOURCE_DERIVED]` *(Verbatim from `SRC-003` L131 `"Buttons"` & L319 `"buttons"`)* |
| **4. Stable Kebab-Case Slug** | `buttons` |
| **5. Domain** | `Foundation` |
| **6. Concise Definition** | Interactive action triggers—including text, icon-only, toggle-action, split, and grouped buttons—that initiate immediate user commands. |
| **7. Primary Responsibility** | Execute discrete user actions with standardized variants (`contained`, `outlined`, `text`, `soft`), colors, sizes, focus visuals, accessible names, and `disabled`/`loading` suppression. |
| **8. Scope and Boundaries** | Includes instant push/toggle action buttons and cohesive button groups; excludes boolean form settings (`Switch`), multi-option field selectors (`Checkbox`/`Radio`), and route anchor links. |
| **9. Representative Components** | `Button`, `IconButton`, `ToggleButton`, `ButtonGroup`, `SplitButton` |
| **10. Explicit Exclusions** | `Checkbox`, `Radio`, `Switch` -> `CAT-010` (`Selection Controls`); `Link` -> `CAT-015` (`Navigation Bars & Links`); `Menu` -> `CAT-017` (`Menus & Pagination`). |
| **11. Related Categories** | `CAT-004` (`Icons`), `CAT-010` (`Selection Controls`), `CAT-015` (`Navigation Bars & Links`), `CAT-026` (`Progress & Loading`). |
| **12. Web Applicability** | `YES` (`<button type="button">` native semantics, `Enter`/`Space` activation, `:focus-visible`, `>= 24x24 CSS px` or `24px` spacing per `WCAG 2.2 SC 2.5.8`, `onClick` per `ADR-007`). |
| **13. Native Applicability** | `YES` (`<Pressable>`, `onPress` per `ADR-007`, `accessibilityRole="button"`, `accessibilityState`, `hitSlop >= 44x44 pt` iOS / `>= 48x48 dp` Android per `A11Y-016`). |
| **14. Classification** | `Shared Contract + Separate Web/Native Implementations` (`STYLED_WITH_BASIC_BEHAVIOR` dominant tier). |
| **15. Ownership Rationale** | Explicitly mandated by `SRC-003` (`L131`, `L319`, `L330`, `L652`) as Foundation's core action trigger family, owning `Button`, `IconButton`, and `ToggleButton`. |

### `CAT-004` — Icons `[PROPOSED]`

| Field | Specification |
|---|---|
| **1. Category ID** | `CAT-004` |
| **2. Category Number** | `04` |
| **3. Canonical Category Name** | `Icons` `[PROPOSED]` |
| **4. Stable Kebab-Case Slug** | `icons` |
| **5. Domain** | `Foundation` |
| **6. Concise Definition** | Vector glyph wrappers and standardized SVG icon primitives scaled and colored via design tokens. |
| **7. Primary Responsibility** | Render crisp, tree-shakeable vector icons consistently across Web SVG and Native SVG adapters with clean decorative (`aria-hidden`) vs. informative (`aria-label`/`accessibilityLabel`) semantics. |
| **8. Scope and Boundaries** | Includes base `Icon`/`SvgIcon` wrappers and standardized glyph primitives (`@evra-ui/icons` entry points); excludes clickable icon triggers (`IconButton`), raster photographs (`Image`), and loading spinners (`Spinner`). |
| **9. Representative Components** | `Icon`, `SvgIcon`, standardized vector glyph components |
| **10. Explicit Exclusions** | `IconButton` -> `CAT-003` (`Buttons`); `Image` -> `CAT-022` (`Media & Galleries`); `Spinner` -> `CAT-026` (`Progress & Loading`); `Avatar` -> `CAT-018` (`Avatars, Badges & Chips`). |
| **11. Related Categories** | `CAT-003` (`Buttons`), `CAT-018` (`Avatars, Badges & Chips`), `CAT-022` (`Media & Galleries`). |
| **12. Web Applicability** | `YES` (`<svg>` DOM element via `@evra-ui/icons` `"browser"` condition; zero `react-native-svg` dependency per `ADR-002` & `ADR-009`). |
| **13. Native Applicability** | `YES` (`@evra-ui/icons/native` `"react-native"` condition using optional `react-native-svg >= 15.0.0` peer per `ADR-002` `v1.4.1`). |
| **14. Classification** | `Shared Sizing Contract + Platform-Adapted Vector Renderers` (`STYLED_ONLY` tier). |
| **15. Ownership Rationale** | Distinct atomic graphic unit required as a low-level dependency by `Button`, `IconButton`, navigation controls, and feedback banners without representing the `@evra-ui/icons` package itself. |

### `CAT-005` — Dividers & Separators `[PROPOSED]`

| Field | Specification |
|---|---|
| **1. Category ID** | `CAT-005` |
| **2. Category Number** | `05` |
| **3. Canonical Category Name** | `Dividers & Separators` `[PROPOSED]` |
| **4. Stable Kebab-Case Slug** | `dividers-and-separators` |
| **5. Domain** | `Foundation` |
| **6. Concise Definition** | Lightweight horizontal and vertical visual or semantic dividing rules with optional inset spacing and centered label slots. |
| **7. Primary Responsibility** | Partition adjacent content blocks, toolbar actions, or list items cleanly using hairline border tokens. |
| **8. Scope and Boundaries** | Includes static and labeled horizontal/vertical dividers; excludes empty layout spacers (`Spacer`) and draggable splitter handles (`ResizeHandle`). |
| **9. Representative Components** | `Divider`, `Separator`, `LabeledDivider` |
| **10. Explicit Exclusions** | `Spacer` -> `CAT-001` (`Layout Primitives`); `ResizeHandle` -> `CAT-032` (`Split & Resizable Panes`); `List` -> `CAT-020` (`Lists & Trees`). |
| **11. Related Categories** | `CAT-001` (`Layout Primitives`), `CAT-006` (`Surfaces & Elevation`), `CAT-020` (`Lists & Trees`). |
| **12. Web Applicability** | `YES` (`<hr>` or `role="separator"` with `aria-orientation` `"horizontal"` / `"vertical"`; decorative mode supports `aria-hidden`; RSC-safe). |
| **13. Native Applicability** | `YES` (`<View>` using `StyleSheet.hairlineWidth` or border token + optional nested `<Text>`). |
| **14. Classification** | `Shared Contract + Separate Web/Native Implementations` (`STYLED_ONLY` tier). |
| **15. Ownership Rationale** | `Divider` (`SRC-003` L650, L747) is explicitly cited as Foundation's static visual separator needing zero complex interaction harnesses. |

### `CAT-006` — Surfaces & Elevation `[PROPOSED]`

| Field | Specification |
|---|---|
| **1. Category ID** | `CAT-006` |
| **2. Category Number** | `06` |
| **3. Canonical Category Name** | `Surfaces & Elevation` `[PROPOSED]` |
| **4. Stable Kebab-Case Slug** | `surfaces-and-elevation` |
| **5. Domain** | `Foundation` |
| **6. Concise Definition** | Primitive background-surface and elevation wrappers binding surface palette, border, radius, and shadow tokens to contained regions. |
| **7. Primary Responsibility** | Render consistent elevated or tonal background surfaces (`Surface`, `Paper`) across light/dark modes and platform shadow/elevation differences. |
| **8. Scope and Boundaries** | Includes unopinionated elevated surface primitives; excludes structured multi-slot content cards (`Card`), interactive overlay backdrops (`Backdrop`), and full app frames (`AppShell`). |
| **9. Representative Components** | `Surface`, `Paper`, `ElevationFrame` |
| **10. Explicit Exclusions** | `Card`, `StatCard` -> `CAT-019` (`Cards & Disclosure Content`); `Backdrop`, `Overlay` -> `CAT-045` (`Portals & Overlay Layers`); `Box` -> `CAT-001` (`Layout Primitives`); `AppShell` -> `CAT-030` (`Application Shells`). |
| **11. Related Categories** | `CAT-001` (`Layout Primitives`), `CAT-019` (`Cards & Disclosure Content`), `CAT-044` (`Providers`). |
| **12. Web Applicability** | `YES` (CSS `--evra-shadow-*` and `--evra-surface-*` custom properties + CSS Modules border/radius tokens; RSC-safe). |
| **13. Native Applicability** | `YES` (explicit iOS `shadowColor`/`shadowOffset`/`shadowOpacity`/`shadowRadius` vs. Android `elevation` mapping per `EVRA-DOC-046` & `TSR-014`). |
| **14. Classification** | `Shared Token Contract + Separate Web/Native Implementations` (`STYLED_ONLY` tier). |
| **15. Ownership Rationale** | Separates foundational elevation/surface mechanics (`Paper`/`Surface`) from structured informational cards (`CAT-019` `Card`) and layout primitives (`CAT-001` `Box`). |
