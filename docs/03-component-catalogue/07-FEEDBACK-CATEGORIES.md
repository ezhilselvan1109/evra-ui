# Feedback Categories (`CAT-024` – `CAT-029`)

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-126` |
| **Title** | Feedback Categories (`CAT-024` – `CAT-029`) |
| **Version** | `1.0.0` |
| **Status** | `APPROVED` |
| **Approved Date** | `2026-12-17` |
| **Approved By** | `Ezhil` *(Maintainer — `DEC-P3-M1-001`, `DEC-P3-M1-002`, `DEC-P3-M1-003`; M1.1 evidence `EVRA-DOC-133`–`139`)* |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Software Architect & Interaction Feedback Lead |
| **Reviewer** | Maintainer (`Ezhil` — Approved `2026-12-17`) |
| **Purpose** | Define, bound, and classify all six component categories in the `Feedback` domain (`24–29`) with complete 15-field taxonomy specifications. |
| **Scope** | `CAT-024` through `CAT-029` (`Feedback`, `24–29`): inline alerts/banners, toasts, progress/loading, dialogs/modals, tooltips/popovers, and empty/error state views. |
| **Related Documents** | [01-M1-COMPONENT-TAXONOMY-OVERVIEW.md](./01-M1-COMPONENT-TAXONOMY-OVERVIEW.md), [02-50-CATEGORY-MASTER-CATALOGUE.md](./02-50-CATEGORY-MASTER-CATALOGUE.md), [08-ADVANCED-LAYOUT-CATEGORIES.md](./08-ADVANCED-LAYOUT-CATEGORIES.md), [10-INFRASTRUCTURE-CATEGORIES.md](./10-INFRASTRUCTURE-CATEGORIES.md), [11-COMPONENT-CATEGORY-OWNERSHIP-MATRIX.md](./11-COMPONENT-CATEGORY-OWNERSHIP-MATRIX.md) |
| **Source References** | `SRC-003` Section 2 (`L97`, `24–29`: *"System feedback and interactions"*), Section 6 (`Spinner` L542; `Select`/`Autocomplete`/`DatePicker` -> `Popover` L569–571; `Dialog` L572; `AlertDialog` L573; `Progress` L575), Section 7 (`Dialog` anatomy L615–640), Section 8 (`Dialog` L651, L657–679). |

---

## 1. Domain Purpose & Structural Rules

The **Feedback** domain (`CAT-024`–`CAT-029`) communicates system status, asynchronous progress, contextual hints, blocking decisions, and recoverable failure views. Interactive overlays (`Dialog`, `Popover`, `Tooltip`) compose low-level Infrastructure primitives (`CAT-045` `Portal`/`Overlay`, `CAT-046` `FocusScope`/`DismissableLayer`, `CAT-048` `FloatingAnchor`) without duplicating focus trapping or portal logic (`REC-013`, `SRC-003` L677).

---

## 2. Category Specifications (`CAT-024` – `CAT-029`)

### `CAT-024` — Alerts & Banners `[PROPOSED]`

| Field | Specification |
|---|---|
| **1. Category ID** | `CAT-024` |
| **2. Category Number** | `24` |
| **3. Canonical Category Name** | `Alerts & Banners` `[PROPOSED]` |
| **4. Stable Kebab-Case Slug** | `alerts-and-banners` |
| **5. Domain** | `Feedback` |
| **6. Concise Definition** | Persistent inline alerts, full-width page announcement banners, and semantic status callouts (`info`, `success`, `warning`, `error`). |
| **7. Primary Responsibility** | Convey contextual or page-level diagnostic messages inline within document/screen flow with accessible severity roles and optional dismiss/action buttons. |
| **8. Scope and Boundaries** | Includes in-flow `Alert`, `Banner`, and `Callout`; excludes ephemeral floating `Toast` queues, blocking `AlertDialog` modals, and inline form field errors (`FormErrorMessage`). |
| **9. Representative Components** | `Alert`, `AlertTitle`, `AlertDescription`, `Banner`, `Callout` |
| **10. Explicit Exclusions** | `Toast`, `Snackbar` -> `CAT-025` (`Toasts & Notifications`); `AlertDialog` -> `CAT-027` (`Dialogs & Modals`); `FormErrorMessage` -> `CAT-007` (`Form Structure & Validation`); `Badge` -> `CAT-018` (`Avatars, Badges & Chips`). |
| **11. Related Categories** | `CAT-004` (`Icons`), `CAT-025` (`Toasts & Notifications`), `CAT-027` (`Dialogs & Modals`). |
| **12. Web Applicability** | `YES` (`role="alert"` vs. `role="status"` based on urgency, semantic color contrast pairs `>= 4.5:1`). |
| **13. Native Applicability** | `YES` (`<View>` + optional `accessibilityLiveRegion` `"polite"` / `"assertive"` Android and `AccessibilityInfo` critical status dispatch). |
| **14. Classification** | `Shared Severity Contract + Separate Web/Native Renderers` (`STYLED_WITH_BASIC_BEHAVIOR` when dismissible / `STYLED_ONLY` static). |
| **15. Ownership Rationale** | Separates static/in-flow persistent alerts from transient floating toast queues (`CAT-025`) and modal interrupts (`CAT-027`). |

### `CAT-025` — Toasts & Notifications `[PROPOSED]`

| Field | Specification |
|---|---|
| **1. Category ID** | `CAT-025` |
| **2. Category Number** | `25` |
| **3. Canonical Category Name** | `Toasts & Notifications` `[PROPOSED]` |
| **4. Stable Kebab-Case Slug** | `toasts-and-notifications` |
| **5. Domain** | `Feedback` |
| **6. Concise Definition** | Non-blocking, ephemeral toast/snackbar popups, managed toast queue engines, and viewport containers. |
| **7. Primary Responsibility** | Deliver time-bounded or dismissible asynchronous status feedback cleanly over active UI without hijacking keyboard focus (`SC 2.4.11` & `A11Y-020` live-announcement rules). |
| **8. Scope and Boundaries** | Includes managed `Toast`, `Snackbar`, `ToastViewport`, and imperative toast queue controllers; excludes in-flow `Alert`/`Banner` and blocking modal `Dialog`. |
| **9. Representative Components** | `Toast`, `Snackbar`, `ToastProvider`, `ToastViewport`, `ToastAction` |
| **10. Explicit Exclusions** | `Alert`, `Banner` -> `CAT-024` (`Alerts & Banners`); `Dialog`, `AlertDialog` -> `CAT-027` (`Dialogs & Modals`); `LiveRegion` -> `CAT-047` (`Accessibility Helpers`); `Portal` -> `CAT-045` (`Portals & Overlay Layers`). |
| **11. Related Categories** | `CAT-024` (`Alerts & Banners`), `CAT-045` (`Portals & Overlay Layers`), `CAT-047` (`Accessibility Helpers`). |
| **12. Web Applicability** | `YES` (`Portal` viewport stacking, `aria-live="polite"`/`"assertive"` via `CAT-047`, pause-on-hover/focus auto-dismiss timer, zero focus theft). |
| **13. Native Applicability** | `YES` (RN overlay host + `AccessibilityInfo.announceForAccessibility()` throttled announcements per `A11Y-020` + swipe/tap dismiss). |
| **14. Classification** | `Shared Queue State Machine (`@evra-ui/core`) + Platform Portal/Announcer Split` (`HEADLESS_AND_STYLED`). |
| **15. Ownership Rationale** | Ephemeral queue lifecycle, timer pausing, and non-stealing live announcements constitute a distinct Feedback pattern from persistent `Alert` (`CAT-024`). |

### `CAT-026` — Progress & Loading `[PROPOSED]`

| Field | Specification |
|---|---|
| **1. Category ID** | `CAT-026` |
| **2. Category Number** | `26` |
| **3. Canonical Category Name** | `Progress & Loading` `[PROPOSED]` |
| **4. Stable Kebab-Case Slug** | `progress-and-loading` |
| **5. Domain** | `Feedback` |
| **6. Concise Definition** | Indeterminate spinners, determinate/indeterminate progress bars and rings, skeleton layout placeholders, and section loading overlays. |
| **7. Primary Responsibility** | Communicate pending computation, file transfer progress (`FileUpload`), or asynchronous content hydration while honoring reduced-motion settings. |
| **8. Scope and Boundaries** | Includes `Spinner`, `Progress`, `ProgressCircle`, `Skeleton`, and `LoadingOverlay`; excludes interactive `Slider` inputs and empty-dataset cards. |
| **9. Representative Components** | `Spinner`, `Progress`, `ProgressBar`, `CircularProgress`, `Skeleton`, `LoadingOverlay` |
| **10. Explicit Exclusions** | `Slider`, `RangeSlider` -> `CAT-009` (`Numeric & Range Controls`); `EmptyState` -> `CAT-029` (`Empty States & Error Fallbacks`); `Button` -> `CAT-003` (`Buttons` composes `Spinner`). |
| **11. Related Categories** | `CAT-003` (`Buttons`), `CAT-013` (`File Upload & Dropzones`), `CAT-029` (`Empty States & Error Fallbacks`). |
| **12. Web Applicability** | `YES` (`role="progressbar"`, `aria-valuenow`/`min`/`max`, CSS `@media (prefers-reduced-motion: reduce)` calming per `A11Y-010`, SVG stroke transitions). |
| **13. Native Applicability** | `YES` (`<ActivityIndicator>` wrapper / Animated bar + `accessibilityRole="progressbar"`, `AccessibilityInfo` reduced-motion awareness). |
| **14. Classification** | `Shared Value Normalization (`@evra-ui/core`) + Separate Web/Native Renderers` (`STYLED_WITH_BASIC_BEHAVIOR` / `STYLED_ONLY` for static `Skeleton`). |
| **15. Ownership Rationale** | Houses `Spinner` (`SRC-003` L542) and `Progress` (`SRC-003` L575) under one non-interactive asynchronous feedback family. |

### `CAT-027` — Dialogs & Modals `[PROPOSED]`

| Field | Specification |
|---|---|
| **1. Category ID** | `CAT-027` |
| **2. Category Number** | `27` |
| **3. Canonical Category Name** | `Dialogs & Modals` `[PROPOSED]` |
| **4. Stable Kebab-Case Slug** | `dialogs-and-modals` |
| **5. Domain** | `Feedback` |
| **6. Concise Definition** | Centered blocking modal dialogs, destructive confirmation alert dialogs, and compound modal dialog shells. |
| **7. Primary Responsibility** | Manage modal disclosure (`open`/`onOpenChange`), backdrop dismissal, focus capture/restoration, and screen-reader dialog announcement via `CAT-045` & `CAT-046`. |
| **8. Scope and Boundaries** | Includes centered `Dialog`, `AlertDialog`, and modal container sub-parts; excludes edge-anchored `Drawer`/`BottomSheet` (`CAT-033`), non-modal `Popover` (`CAT-028`), and low-level `Portal`/`FocusScope`/`Overlay` (`CAT-045`–`046`). |
| **9. Representative Components** | `Dialog`, `DialogTrigger`, `DialogContent`, `DialogHeader`, `DialogTitle`, `DialogDescription`, `DialogActions`, `AlertDialog` |
| **10. Explicit Exclusions** | `Drawer`, `BottomSheet` -> `CAT-033` (`Drawers & Bottom Sheets`); `Popover` -> `CAT-028` (`Tooltips & Popovers`); `Portal`, `Overlay` -> `CAT-045` (`Portals & Overlay Layers`); `FocusScope` -> `CAT-046` (`Focus & Interaction Guards`). |
| **11. Related Categories** | `CAT-003` (`Buttons`), `CAT-028` (`Tooltips & Popovers`), `CAT-033` (`Drawers & Bottom Sheets`), `CAT-045` (`Portals & Overlay Layers`), `CAT-046` (`Focus & Interaction Guards`). |
| **12. Web Applicability** | `YES` (`role="dialog"` / `role="alertdialog"`, `aria-modal="true"`, `aria-labelledby`, `@evra-ui/headless-web` `FocusScope` + `Escape` + outside click). |
| **13. Native Applicability** | `YES` (`<Modal>` + `onRequestClose` Android back + backdrop `<Pressable>` + `accessibilityViewIsModal` iOS via `@evra-ui/native/headless`, `REC-013`). |
| **14. Classification** | `Shared Disclosure State (`@evra-ui/core`) + Platform Headless & Compound Styled Split` (`HEADLESS_AND_STYLED` per `ADR-003`). |
| **15. Ownership Rationale** | Directly anchors `Dialog` (`SRC-003` L572, L615–679) and `AlertDialog` (`SRC-003` L573), preserving strict `REC-013` separation from DOM `FocusScope`/`Portal` (`CAT-045`–`046`). |

### `CAT-028` — Tooltips & Popovers `[PROPOSED]`

| Field | Specification |
|---|---|
| **1. Category ID** | `CAT-028` |
| **2. Category Number** | `28` |
| **3. Canonical Category Name** | `Tooltips & Popovers` `[PROPOSED]` |
| **4. Stable Kebab-Case Slug** | `tooltips-and-popovers` |
| **5. Domain** | `Feedback` |
| **6. Concise Definition** | Non-blocking anchor-positioned micro-overlays providing hover/focus textual hints (`Tooltip`), rich hover cards (`HoverCard`), and interactive popovers (`Popover`). |
| **7. Primary Responsibility** | Coordinate trigger timing/dismissal and anchored coordinate placement (`CAT-048` `FloatingAnchor`) with unobscured collision avoidance (`SC 2.4.11`). |
| **8. Scope and Boundaries** | Includes general UI `Tooltip`, `Popover`, and `HoverCard`; excludes chart crosshair `ChartTooltip` (`CAT-023`), form `Select` (`CAT-011`), action `Menu` (`CAT-017`), and onboarding `Coachmark` (`CAT-043`). |
| **9. Representative Components** | `Tooltip`, `Popover`, `PopoverTrigger`, `PopoverContent`, `HoverCard` |
| **10. Explicit Exclusions** | `ChartTooltip` -> `CAT-023` (`Data Visualization`, explicit `SRC-003` L109 rule); `Select` -> `CAT-011` (`Select & Combobox`); `Menu` -> `CAT-017` (`Menus & Pagination`); `Coachmark` -> `CAT-043` (`Guided Tours & Onboarding`); `FloatingAnchor` -> `CAT-048` (`Positioning & Floating Anchors`). |
| **11. Related Categories** | `CAT-011` (`Select & Combobox`), `CAT-012` (`Date & Time Pickers`), `CAT-023` (`Data Visualization`), `CAT-045` (`Portals & Overlay Layers`), `CAT-048` (`Positioning & Floating Anchors`). |
| **12. Web Applicability** | `YES` (`role="tooltip"` / `aria-describedby` hover+focus+`Escape` dismissible `Tooltip`; `Popover` dialog/non-modal anchored surface). |
| **13. Native Applicability** | `ADAPTED` (`Popover` uses anchored RN `Modal`/measureInWindow overlay; `Tooltip`/`HoverCard` adapt Web-hover to tap-and-hold or explicit info-icon tap triggers without simulating CSS `:hover`). |
| **14. Classification** | `Shared Open/Delay State (`@evra-ui/core`) + Platform Anchor & Trigger Split` (`HEADLESS_AND_STYLED`). |
| **15. Ownership Rationale** | Houses `Popover` (`SRC-003` L569–571 composite dependency of `Select`, `Autocomplete`, `DatePicker`) cleanly while respecting `ChartTooltip -> Data Visualization` (`CAT-023`). |

### `CAT-029` — Empty States & Error Fallbacks `[PROPOSED]`

| Field | Specification |
|---|---|
| **1. Category ID** | `CAT-029` |
| **2. Category Number** | `29` |
| **3. Canonical Category Name** | `Empty States & Error Fallbacks` `[PROPOSED]` |
| **4. Stable Kebab-Case Slug** | `empty-states-and-error-fallbacks` |
| **5. Domain** | `Feedback` |
| **6. Concise Definition** | Standardized empty-collection states, recoverable error-fallback panels, and structured status result views (`404`, permission denied, completion summary). |
| **7. Primary Responsibility** | Provide consistent visual composition slots (illustration/icon, heading, explanation, primary/secondary action triggers) for absent data or failed render states. |
| **8. Scope and Boundaries** | Includes visual `EmptyState`, `ErrorFallback`, and `ResultView`; excludes React runtime `ErrorBoundary` catching wrappers (`CAT-049`) and ephemeral `Toast` / inline `Alert`. |
| **9. Representative Components** | `EmptyState`, `ErrorFallback`, `StatusResult` |
| **10. Explicit Exclusions** | `ErrorBoundary` -> `CAT-049` (`SSR, Hydration & Error Boundaries`); `Alert` -> `CAT-024` (`Alerts & Banners`); `Skeleton` -> `CAT-026` (`Progress & Loading`). |
| **11. Related Categories** | `CAT-003` (`Buttons`), `CAT-004` (`Icons`), `CAT-024` (`Alerts & Banners`), `CAT-049` (`SSR, Hydration & Error Boundaries`). |
| **12. Web Applicability** | `YES` (semantic landmark/heading layout, CSS spacing tokens, RSC-safe when static). |
| **13. Native Applicability** | `YES` (`<View>` centered flexible layout with dynamic text scaling support). |
| **14. Classification** | `Shared Slot Contract + Separate Web/Native Renderers` (`STYLED_ONLY` tier). |
| **15. Ownership Rationale** | Distinct multi-slot fallback views cleanly separate visual presentation from React lifecycle `ErrorBoundary` mechanics (`CAT-049`). |
