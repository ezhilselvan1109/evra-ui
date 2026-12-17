# Infrastructure Categories (`CAT-044` – `CAT-050`)

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-129` |
| **Title** | Infrastructure Categories (`CAT-044` – `CAT-050`) |
| **Version** | `1.0.0` |
| **Status** | `APPROVED` |
| **Approved Date** | `2026-12-17` |
| **Approved By** | `Ezhil` *(Maintainer — `DEC-P3-M1-001`, `DEC-P3-M1-002`, `DEC-P3-M1-003`; M1.1 evidence `EVRA-DOC-133`–`139`)* |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Software Architect & Runtime Infrastructure Lead |
| **Reviewer** | Maintainer (`Ezhil` — Approved `2026-12-17`) |
| **Purpose** | Define, bound, and classify all seven component categories in the `Infrastructure` domain (`44–50`) with complete 15-field taxonomy specifications. |
| **Scope** | `CAT-044` through `CAT-050` (`Infrastructure`, `44–50`): context providers, portals/overlay layers, focus/interaction guards, accessibility helpers, floating positioning, SSR/hydration/error boundaries, and responsive/capability primitives. |
| **Related Documents** | [01-M1-COMPONENT-TAXONOMY-OVERVIEW.md](./01-M1-COMPONENT-TAXONOMY-OVERVIEW.md), [02-50-CATEGORY-MASTER-CATALOGUE.md](./02-50-CATEGORY-MASTER-CATALOGUE.md), [07-FEEDBACK-CATEGORIES.md](./07-FEEDBACK-CATEGORIES.md), [08-ADVANCED-LAYOUT-CATEGORIES.md](./08-ADVANCED-LAYOUT-CATEGORIES.md), [11-COMPONENT-CATEGORY-OWNERSHIP-MATRIX.md](./11-COMPONENT-CATEGORY-OWNERSHIP-MATRIX.md), [15-THEME-ARCHITECTURE.md](../02-architecture/15-THEME-ARCHITECTURE.md), [16-ACCESSIBILITY-ARCHITECTURE.md](../02-architecture/16-ACCESSIBILITY-ARCHITECTURE.md) |
| **Source References** | `SRC-003` Section 2 (`L100`, `44–50`: *"Providers, accessibility and utilities"*; `L110` `DOM Utilities` -> `Portal`; `L111` `Providers` -> `ThemeProvider`), Section 6 (`Dialog` -> `Portal`, `FocusScope`, `Overlay` L572); `EVRA-DOC-013` Sec. 12 & Sec. 16 (`DOM Utilities` cross-platform renaming recommendation). |

---

## 1. Domain Purpose & Structural Rules

The **Infrastructure** domain (`CAT-044`–`CAT-050`) defines cross-cutting **component and headless primitive families** consumed by higher domains (`Dialog`, `Drawer`, `Select`, `Menu`, `Popover`, `Toast`, `Tour`) and application roots. Per Section 5 rules, these categories classify exported React/React Native primitives (`ThemeProvider`, `Portal`, `FocusScope`, `VisuallyHidden`, `ClientOnly`, `ErrorBoundary`)—they **do not** mirror internal packages (`@evra-ui/tokens`, `@evra-ui/theme`, `@evra-ui/core`, `@evra-ui/icons`).

---

## 2. Category Specifications (`CAT-044` – `CAT-050`)

### `CAT-044` — Providers `[SOURCE_DERIVED]`

| Field | Specification |
|---|---|
| **1. Category ID** | `CAT-044` |
| **2. Category Number** | `44` |
| **3. Canonical Category Name** | `Providers` `[SOURCE_DERIVED]` *(Verbatim from `SRC-003` L111 `"Providers"`)* |
| **4. Stable Kebab-Case Slug** | `providers` |
| **5. Domain** | `Infrastructure` |
| **6. Concise Definition** | Root and nested React Context provider components supplying resolved themes, color modes, RTL text direction, and reduced-motion/portal preferences. |
| **7. Primary Responsibility** | Distribute active theme tokens cleanly across Web CSS custom-property scopes (`ADR-005`) and Native LRU `StyleSheet` context trees (`owns ThemeProvider`). |
| **8. Scope and Boundaries** | Includes React provider wrappers (`ThemeProvider`, `EvraProvider`, `DirectionProvider`, `ReducedMotionProvider`); excludes pure non-component `@evra-ui/theme` functions (`createTheme` live in Foundation architecture packages, not component categories) and portal target hosts (`CAT-045`). |
| **9. Representative Components** | `ThemeProvider`, `EvraProvider`, `DirectionProvider`, `ReducedMotionProvider` |
| **10. Explicit Exclusions** | `Portal`, `PortalHost` -> `CAT-045` (`Portals & Overlay Layers`); `ToastProvider` -> `CAT-025` (`Toasts & Notifications`); `ClientOnly`, `ThemeInitScript` helpers -> `CAT-049` (`SSR, Hydration & Error Boundaries`). |
| **11. Related Categories** | `CAT-006` (`Surfaces & Elevation`), `CAT-045` (`Portals & Overlay Layers`), `CAT-049` (`SSR, Hydration & Error Boundaries`). |
| **12. Web Applicability** | `YES` (`ThemeProvider` zero-wrapper Root/`display: contents` inert fallback with closed allowlist `{ children, theme, mode, target, defaultMode }` + `--evra-*` var emission, `ADR-005` `v1.5.0`; dual ESM/CJS `_internal/context.cjs` per `ADR-009`). |
| **13. Native Applicability** | `YES` (Native `ThemeProvider` supplying 14-case serialized `themeCacheKey` + pinned/bounded LRU `StyleSheet` context per `ADR-005` `v1.5.0`). |
| **14. Classification** | `Shared Theme Contract + Separate Web CSS-Var / Native Context Implementations` (`HEADLESS_AND_STYLED` / Provider infrastructure). |
| **15. Ownership Rationale** | Directly satisfies `SRC-003` L111 (`"ThemeProvider belongs to Providers"`) without creating a category mirroring `@evra-ui/theme`. |

### `CAT-045` — Portals & Overlay Layers `[PROPOSED (Source-Adapted)]`

| Field | Specification |
|---|---|
| **1. Category ID** | `CAT-045` |
| **2. Category Number** | `45` |
| **3. Canonical Category Name** | `Portals & Overlay Layers` `[PROPOSED (Source-Adapted)]` *(Reconciles `SRC-003` L110 `"DOM Utilities"` per `EVRA-DOC-013` Sec. 16.3)* |
| **4. Stable Kebab-Case Slug** | `portals-and-overlay-layers` |
| **5. Domain** | `Infrastructure` |
| **6. Concise Definition** | Subtree teleportation portals, theme-preserving portal hosts, z-index overlay layers, and dimmed modal backdrops. |
| **7. Primary Responsibility** | Render modal/floating overlays outside clipped ancestors while preserving active `ThemeProvider` CSS variables (`data-evra-theme` delta tokens) and React Native root modal stacking (`owns Portal`, `Overlay`). |
| **8. Scope and Boundaries** | Includes `Portal`, `PortalHost`, `Overlay`, and `Backdrop`; excludes `FocusScope` trapping (`CAT-046`), high-level `Dialog` (`CAT-027`), and `Drawer` (`CAT-033`). |
| **9. Representative Components** | `Portal`, `PortalHost`, `Overlay`, `Backdrop`, `OverlayLayer` |
| **10. Explicit Exclusions** | `FocusScope`, `DismissableLayer` -> `CAT-046` (`Focus & Interaction Guards`); `Dialog` -> `CAT-027` (`Dialogs & Modals`); `Drawer` -> `CAT-033` (`Drawers & Bottom Sheets`); `Surface` -> `CAT-006` (`Surfaces & Elevation`). |
| **11. Related Categories** | `CAT-025` (`Toasts & Notifications`), `CAT-027` (`Dialogs & Modals`), `CAT-028` (`Tooltips & Popovers`), `CAT-033` (`Drawers & Bottom Sheets`), `CAT-044` (`Providers`), `CAT-046` (`Focus & Interaction Guards`). |
| **12. Web Applicability** | `YES` (`ReactDOM.createPortal` SSR-guarded mount inside `useEffect`/`useLayoutEffect` per `PLR-004` + propagating `data-evra-theme` delta vars per `EVRA-DOC-045`). |
| **13. Native Applicability** | `YES` (RN `<Modal>` transparency/stacking host or in-tree `<PortalHost>` root outlet propagating RN `ThemeContext` cleanly). |
| **14. Classification** | `Shared Z-Index/Layer Contract + Separate DOM Portal / Native Modal-Host Split` (`HEADLESS_AND_STYLED` primitive). |
| **15. Ownership Rationale** | Preserves `SRC-003` L110 & L572 (`Portal`, `Overlay`) under one Infrastructure owner while replacing the Web-biased name `"DOM Utilities"` per `EVRA-DOC-013` Sec. 16.3. |

### `CAT-046` — Focus & Interaction Guards `[PROPOSED]`

| Field | Specification |
|---|---|
| **1. Category ID** | `CAT-046` |
| **2. Category Number** | `46` |
| **3. Canonical Category Name** | `Focus & Interaction Guards` `[PROPOSED]` |
| **4. Stable Kebab-Case Slug** | `focus-and-interaction-guards` |
| **5. Domain** | `Infrastructure` |
| **6. Concise Definition** | Headless behavioral primitives enforcing focus trapping/restoration (`FocusScope`), roving keyboard traversal, outside/Escape dismissal, and background scroll locking. |
| **7. Primary Responsibility** | Centralize browser focus containment, pointer-outside dismissal, and platform modal isolation (`REC-013`: DOM focus stays in `@evra-ui/headless-web`; RN back/modal isolation stays in `@evra-ui/native/headless`). |
| **8. Scope and Boundaries** | Includes `FocusScope`, `RovingFocusGroup`, `DismissableLayer`, and `ScrollLock`; excludes visual `Dialog`/`Popover` shells and screen-reader-only announcement primitives (`CAT-047`). |
| **9. Representative Components** | `FocusScope`, `RovingFocusGroup`, `DismissableLayer`, `ScrollLock` |
| **10. Explicit Exclusions** | `Portal`, `Overlay` -> `CAT-045` (`Portals & Overlay Layers`); `Dialog` -> `CAT-027` (`Dialogs & Modals`); `VisuallyHidden`, `LiveRegion` -> `CAT-047` (`Accessibility Helpers`); `ClickAwayListener` -> `CAT-050` *(see note on outside-press vs. modal layer)*. |
| **11. Related Categories** | `CAT-016` (`Tabs`), `CAT-017` (`Menus`), `CAT-027` (`Dialogs & Modals`), `CAT-033` (`Drawers`), `CAT-045` (`Portals & Overlay Layers`). |
| **12. Web Applicability** | `YES` (`@evra-ui/headless-web` DOM `FocusScope` trap/restore, `Escape`/`pointerdown` listeners, `inert` background handling, body scrollbar compensation). |
| **13. Native Applicability** | `YES` (`@evra-ui/native/headless` `onRequestClose` Android hardware back hook, backdrop press dismissal, iOS `accessibilityViewIsModal`; excludes DOM tab-focus loops per `CON-005` and `REC-013`). |
| **14. Classification** | `Platform-Separated Headless Adapters (Web DOM vs. Native Modal/Back)` (`HEADLESS_AND_STYLED` primitives). |
| **15. Ownership Rationale** | Anchors `FocusScope` (`SRC-003` L572) cleanly in Infrastructure while enforcing `REC-013`'s strict ban on leaking DOM focus traps into `@evra-ui/core`. |

### `CAT-047` — Accessibility Helpers `[PROPOSED]`

| Field | Specification |
|---|---|
| **1. Category ID** | `CAT-047` |
| **2. Category Number** | `47` |
| **3. Canonical Category Name** | `Accessibility Helpers` `[PROPOSED]` |
| **4. Stable Kebab-Case Slug** | `accessibility-helpers` |
| **5. Domain** | `Infrastructure` |
| **6. Concise Definition** | Non-visual assistive primitives including visually hidden labels, live-region announcers, and keyboard skip links. |
| **7. Primary Responsibility** | Provide reusable assistive-technology helpers (`VisuallyHidden`, `LiveRegion`, `SkipLink`, `AccessibilityAnnouncer`) complying with `WCAG 2.2 AA` and VoiceOver/TalkBack (`EVRA-ADR-008`). |
| **8. Scope and Boundaries** | Includes assistive-only primitives and skip links; excludes visible `Typography` (`CAT-002`), navigation links inside `NavBar` (`CAT-015`), and modal `FocusScope` (`CAT-046`). |
| **9. Representative Components** | `VisuallyHidden`, `LiveRegion`, `AccessibilityAnnouncer`, `SkipLink` |
| **10. Explicit Exclusions** | `Typography`, `Text` -> `CAT-002` (`Typography`); `Link` -> `CAT-015` (`Navigation Bars & Links`); `FocusScope` -> `CAT-046` (`Focus & Interaction Guards`); `@evra-ui/theme` `calculateContrastRatio` utility -> Theme engine package (not a UI component category). |
| **11. Related Categories** | `CAT-024` (`Alerts & Banners`), `CAT-025` (`Toasts & Notifications`), `CAT-030` (`Application Shells`), `CAT-041` (`Sortable & Drag-Reorder`). |
| **12. Web Applicability** | `YES` (`sr-only` clipped CSS, `aria-live` `"polite"` / `"assertive"`, `SkipLink` jump to `#main-content` visible on `:focus-visible`). |
| **13. Native Applicability** | `ADAPTED` (`AccessibilityAnnouncer` invokes `AccessibilityInfo.announceForAccessibility()` throttled per `A11Y-020` + `accessibilityLiveRegion` Android; `SkipLink` omitted on Native touch UI). |
| **14. Classification** | `Web-Primary DOM Assistive + Native Live Announcement Adapter` (`STYLED_ONLY` / `HEADLESS_AND_STYLED`). |
| **15. Ownership Rationale** | Centralizes assistive announcements and hidden text (`SRC-003` L100 *"Providers, accessibility and utilities"*) so components never re-invent `aria-live` or `sr-only` rules. |

### `CAT-048` — Positioning & Floating Anchors `[PROPOSED]`

| Field | Specification |
|---|---|
| **1. Category ID** | `CAT-048` |
| **2. Category Number** | `48` |
| **3. Canonical Category Name** | `Positioning & Floating Anchors` `[PROPOSED]` |
| **4. Stable Kebab-Case Slug** | `positioning-and-floating-anchors` |
| **5. Domain** | `Infrastructure` |
| **6. Concise Definition** | Anchor-measurement, viewport collision-flipping, shift alignment, and arrow-placement primitives for floating overlays. |
| **7. Primary Responsibility** | Position `Popover`, `Tooltip`, `Select`, `Menu`, `DatePicker`, and `Coachmark` cleanly around reference triggers while avoiding viewport clipping and sticky-chrome occlusion (`SC 2.4.11`). |
| **8. Scope and Boundaries** | Includes low-level `FloatingAnchor`, `Positioner`, and `FloatingArrow`; excludes semantic trigger/content widgets (`Popover`, `Menu`, `Select`). |
| **9. Representative Components** | `FloatingAnchor`, `Positioner`, `FloatingArrow` |
| **10. Explicit Exclusions** | `Popover`, `Tooltip` -> `CAT-028` (`Tooltips & Popovers`); `Menu` -> `CAT-017` (`Menus & Pagination`); `Select` -> `CAT-011` (`Select & Combobox`); `Portal` -> `CAT-045` (`Portals & Overlay Layers`). |
| **11. Related Categories** | `CAT-011` (`Select & Combobox`), `CAT-017` (`Menus & Pagination`), `CAT-023` (`ChartTooltip`), `CAT-028` (`Tooltips & Popovers`), `CAT-043` (`Guided Tours & Onboarding`), `CAT-045` (`Portals & Overlay Layers`). |
| **12. Web Applicability** | `YES` (`getBoundingClientRect()` inside `useLayoutEffect`/observers, viewport flip/shift geometry, CSS transform/anchor offsets). |
| **13. Native Applicability** | `YES` (`ref.measureInWindow()` bounded within `Dimensions` / safe-area coordinates for anchored popovers). |
| **14. Classification** | `Shared Pure Collision/Offset Geometry (`@evra-ui/core`) + Separate DOM/Native Measurement Adapters` (`HEADLESS_AND_STYLED` primitive). |
| **15. Ownership Rationale** | Prevents every floating overlay (`Select`, `Menu`, `Popover`, `Tooltip`, `DatePicker`) from duplicating bounding-box collision logic. |

### `CAT-049` — SSR, Hydration & Error Boundaries `[PROPOSED]`

| Field | Specification |
|---|---|
| **1. Category ID** | `CAT-049` |
| **2. Category Number** | `49` |
| **3. Canonical Category Name** | `SSR, Hydration & Error Boundaries` `[PROPOSED]` |
| **4. Stable Kebab-Case Slug** | `ssr-hydration-and-error-boundaries` |
| **5. Domain** | `Infrastructure` |
| **6. Concise Definition** | Client-only hydration gates, React UI subtree error recovery boundaries, and server/client pre-hydration theme utility components (`ThemeInitScript`). |
| **7. Primary Responsibility** | Prevent SSR/hydration mismatch errors (`ClientOnly`/`NoSsr`, `ADR-005` pre-hydration theme bootstrap helpers) and contain component-subtree crashes gracefully (`ErrorBoundary` rendering `CAT-029` fallbacks). |
| **8. Scope and Boundaries** | Includes UI hydration wrappers and React error boundaries; excludes telemetry/crash-reporting SaaS SDKs (`EVRA-DOC-006` Sec. 4.1) and visual `ErrorFallback` layouts (`CAT-029`). |
| **9. Representative Components** | `ClientOnly`, `NoSsr`, `ErrorBoundary`, `ThemeInitScript` |
| **10. Explicit Exclusions** | `ErrorFallback`, `EmptyState` -> `CAT-029` (`Empty States & Error Fallbacks`); `ThemeProvider` -> `CAT-044` (`Providers` owns context + `getRootThemeProps` root helpers). |
| **11. Related Categories** | `CAT-029` (`Empty States & Error Fallbacks`), `CAT-044` (`Providers`), `CAT-050` (`Responsive & Capability Primitives`). |
| **12. Web Applicability** | `YES` (`ClientOnly` / `NoSsr` post-hydration mount gate via `useSyncExternalStore`, pre-hydration nonce script helpers per `ADR-005` `v1.5.0`, `ErrorBoundary` React class boundary). |
| **13. Native Applicability** | `PARTIAL` (`ErrorBoundary` applies identically on React Native; `ClientOnly`/`NoSsr`/`ThemeInitScript` are Web-SSR-specific primitives). |
| **14. Classification** | `Web-Specific Hydration Gates + Cross-Platform React ErrorBoundary` (`HEADLESS_AND_STYLED` / Runtime primitives). |
| **15. Ownership Rationale** | Supports `PLR-002`–`006` Next.js App/Pages SSR safety and separates runtime failure containment (`ErrorBoundary`) from visual fallback design (`CAT-029`). |

### `CAT-050` — Responsive & Capability Primitives `[PROPOSED]`

| Field | Specification |
|---|---|
| **1. Category ID** | `CAT-050` |
| **2. Category Number** | `50` |
| **3. Canonical Category Name** | `Responsive & Capability Primitives` `[PROPOSED]` |
| **4. Stable Kebab-Case Slug** | `responsive-and-capability-primitives` |
| **5. Domain** | `Infrastructure` |
| **6. Concise Definition** | Declarative breakpoint visibility switches, element resize/intersection observers, and standalone outside-interaction listener wrappers. |
| **7. Primary Responsibility** | Provide clean declarative wrappers around viewport breakpoints (`BreakpointShow`/`Hide`), layout resize observers, and outside-press detection without leaking `window`/`matchMedia` during SSR. |
| **8. Scope and Boundaries** | Includes declarative utility wrappers and observer components; excludes visual layout containers (`Container`/`SafeAreaContainer` `CAT-035`) and modal `DismissableLayer` stacking (`CAT-046`). |
| **9. Representative Components** | `BreakpointShow`, `BreakpointHide`, `ResizeObserverBox`, `ViewportSentinel`, `OutsidePressDetector` |
| **10. Explicit Exclusions** | `Container`, `SafeAreaContainer` -> `CAT-035` (`Responsive & Adaptive Containers`); `DismissableLayer` -> `CAT-046` (`Focus & Interaction Guards`); `Box` -> `CAT-001` (`Layout Primitives`). |
| **11. Related Categories** | `CAT-035` (`Responsive & Adaptive Containers`), `CAT-046` (`Focus & Interaction Guards`), `CAT-049` (`SSR, Hydration & Error Boundaries`). |
| **12. Web Applicability** | `YES` (SSR-safe `matchMedia`, `ResizeObserver`, `IntersectionObserver`, and pointer-outside listeners guarded inside effects per `PLR-004`). |
| **13. Native Applicability** | `YES` (`useWindowDimensions` / `Dimensions`, `onLayout` resize adapter, RN backdrop/press-outside adapter). |
| **14. Classification** | `Shared Breakpoint Token Thresholds + Separate Browser/Native Observer Adapters` (`HEADLESS_AND_STYLED` primitives). |
| **15. Ownership Rationale** | Distinct capability-observer utilities serve `Application Shells`, `Grid Systems`, and consumer responsive flows without bloating `@evra-ui/core` (`PLR-014`). |
