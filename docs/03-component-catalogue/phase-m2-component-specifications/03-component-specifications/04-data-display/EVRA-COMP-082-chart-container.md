# EVRA-COMP-082: ChartContainer

## Document Governance Metadata

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-476` |
| **Title** | Component Specification: `ChartContainer` (`EVRA-COMP-082`) |
| **Version** | `0.1.0` |
| **Status** | `READY_FOR_REVIEW` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Data Visualization Architect |
| **Reviewer** | `Ezhil` *(Maintainer Review Gate)* |
| **Purpose** | Formal cross-platform engineering contract, TypeScript API, state machine, accessibility standard, token styling, and verification gates for `ChartContainer`. |
| **Scope** | Architecture specification only for `EVRA-COMP-082` (`@evra-ui/core + @evra-ui/react + @evra-ui/native`) atop frozen baseline `EVRA-DOC-368`; excludes runtime source implementation. |
| **Related Documents** | [00-COMPONENT-SPECIFICATION-INDEX.md](../00-COMPONENT-SPECIFICATION-INDEX.md), [01-SPECIFICATION-DEPENDENCY-REGISTER.md](../99-registers/01-SPECIFICATION-DEPENDENCY-REGISTER.md), [02-M2-3-REQUIREMENTS-TRACEABILITY-MATRIX.md](../99-registers/02-M2-3-REQUIREMENTS-TRACEABILITY-MATRIX.md), [04-M2-2-5-FINAL-CANONICAL-COMPONENT-REGISTRY.md](../../02-component-inventory/05-frozen-inventory-baseline/04-M2-2-5-FINAL-CANONICAL-COMPONENT-REGISTRY.md) |

---

## 1. Component Identity

| Field | Value |
|---|---|
| **Component ID** | `EVRA-COMP-082` |
| **Canonical Name** | `ChartContainer` |
| **Subpath / Directory Slug** | `chart-container` |
| **Component Status** | `READY_FOR_REVIEW` *(Frozen Inventory `FROZEN_V1`; awaiting Maintainer spec acceptance)* |
| **Category** | `CAT-023` — Data Visualization |
| **Domain** | `04 — Data Display` |
| **Provenance** | `PROPOSED` (`EVRA-DOC-125` Sec. 2.6; `Q-021`) |
| **Architecture Classification (`ADR-003`)** | `HEADLESS_AND_STYLED` |
| **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| **Canonical Package Owner (`ADR-001`)** | `@evra-ui/core + @evra-ui/react + @evra-ui/native` |
| **Subpath Export Eligibility** | `@evra-ui/react/chart-container` (client-only (`'use client'`)) & `@evra-ui/native/chart-container` |
| **Related Components & Dependencies** | [`EVRA-COMP-001` (`Box`)](../01-foundation/EVRA-COMP-001-box.md), [`EVRA-COMP-018` (`Surface`)](../01-foundation/EVRA-COMP-018-surface.md), [`EVRA-COMP-148` (`Positioner`)](../08-infrastructure/EVRA-COMP-148-positioner.md), [`EVRA-COMP-153` (`ResizeObserverBox`)](../08-infrastructure/EVRA-COMP-153-resize-observer-box.md) |
| **Absorbed Aliases (`EVRA-DOC-369`)** | `None` |
| **Retired Pre-v1 Synonyms (`EVRA-DOC-369`)** | `None` *(zero v1 runtime shims)* |
| **Owned Compound Subcomponents (`EVRA-DOC-370`)** | `ChartContainer.ChartTooltip` (`ChartContainerChartTooltip`) |
| **Authoring Priority Proposal (`DEC-P3-M1-003`)** | `PROPOSED (Wave 3 - Q-021)` |

---

## 2. Purpose and Responsibility

### Primary Purpose
Responsive accessible wrapper sizing SVG/chart surfaces via `ResizeObserverBox` and coordinating chart legend, axis, and crosshair context (`Q-021`). Provides the shared coordinate canvas, responsive `ResizeObserverBox` measurement frame, colorblind-safe legend/series palette allocation (`A11Y-002`), accessible data-table/screen-reader fallback, and context-coupled `ChartContainer.Tooltip` (`ChartTooltip` `CAND-109` `EVRA-DOC-370`) powering `BarChart`, `LineChart`, `AreaChart`, and `PieChart`.

### Architectural Boundaries & Invariants
* **Ownership Boundary:** Owns responsive viewport scaling (`width`/`height`/`aspectRatio`), categorical colorblind-safe token mapping + SVG patterns, active-datum crosshair/hover/keyboard focus coordination, and `ChartContainer.Tooltip` positioning (`EVRA-DOC-370`).
* **Explicit Non-Goals:** Does NOT implement specific series geometry shaders (`BarChart`, `LineChart`, `AreaChart`, `PieChart` render inside `ChartContainer`) or inline non-chart data grids (`DataTable`).
* **Cross-Platform Fidelity:** Works cleanly on Web SVG/Canvas and React Native via optional `react-native-svg` peer (`EVRA-ADR-002`).

---

## 3. Architecture and Platform Classification (`ADR-003` & `DOC-151`)

### Classification Rationale
* **`ADR-003` Tier (`HEADLESS_AND_STYLED`):** Manages active focused/hovered datapoint indices (`useControllableState`), responsive ResizeObserver geometry, accessible keyboard series scrubbing, and positioned tooltip context; requires `HEADLESS_AND_STYLED` (`EVRA-ADR-003`).
* **`EVRA-DOC-151` Platform (`SHARED_CONTRACT_WEB_NATIVE`):** Shares identical declarative series-config, legend metadata, color-blind palette tokens, and tooltip state hooks across Web SVG and RN `react-native-svg` (`SHARED_CONTRACT_WEB_NATIVE`, `EVRA-ADR-002` optional peer).

### Three-Way Cross-Platform Separation (`Shared | Web | Native`)

| Layer Dimension | Shared (`@evra-ui/core` / `@evra-ui/tokens` / `@evra-ui/theme`) | Web (`@evra-ui/react` / `@evra-ui/headless-web`) | Native (`@evra-ui/native` / Platform Status) |
|---|---|---|---|
| **Contracts & Types** | `ChartContainerSharedProps`, `ChartConfigRecord` (series labels, tokens, pattern keys), `ActiveDatumState` | `ChartContainerWebProps` (SVG `aria-label`, optional HTML legend + visually-hidden data table toggle) | `ChartContainerNativeProps` (touch-scrub pan/press point selection + optional `react-native-svg` viewBox sizing) |
| **State Model** | `activeIndex` / `activeSeriesKey` selection model plus measured `bounds: { width, height }` state | `'use client'` hook driving `ResizeObserverBox` measurement + keyboard arrow navigation across chart data points | Maintains touch scrub active coordinate index without allocating per-frame StyleSheet allocations |
| **Interaction** | Hover (Web), touch scrub (Native), or keyboard ArrowLeft/Right updates active datum index shared with `ChartContainer.Tooltip` | ArrowLeft/ArrowRight moves keyboard cursor across datapoints; `Escape` dismisses pinned tooltip; mouse leave clears hover focus | Touch tap / pan scrub updates active datum & displays floating or anchored `ChartContainer.Tooltip` within safe bounds |
| **Accessibility** | Never encodes meaning by hue alone (`A11Y-002`): pairs categorical colors with dash patterns, hatch fills, or point shapes plus accessible series summary | SVG `<figure role='figure'>` with `aria-label`, `aria-describedby` summary, and optional `<table className='visually-hidden'>` screen-reader data mirror | `accessibilityRole='image'`/`'summary'` with accessible spoken active-point announcement when scrubbing across values |
| **Styling** | Semantic token roles (`@evra-ui/tokens`, `@evra-ui/theme`) | CSS Modules (`@layer evra`) + `--evra-chart-container-*` vars | Static `StyleSheet.create` wrapper + legend styles resolved from `themeCacheKey` + palette tokens |
| **Testing** | Vitest pure contract + StrictMode invariant checks | Vitest + RTL + `vitest-axe` + Playwright SSR/WCAG | Jest + RNTL tests mocking `react-native-svg` presence AND verifying explicit actionable error when peer is absent (`EVRA-ADR-002`) |

---

## 4. Public API

* **Export Names:** Named `ChartContainer` (`@evra-ui/react/chart-container`, `@evra-ui/native/chart-container`), compound members: `ChartContainer.ChartTooltip`; RSC entry: Client-only (`'use client'`) interactive measurement, tooltip positioning, and hover/keyboard scrubbing boundary.
* **Required vs. Optional Props & `@default` Contracts:**

| Prop | Owner (`Shared`/`Web`/`Native`) | Type | Required | Default | Description |
|---|---|---|---|---|---|
| `config` | `Shared` | `Record<string, ChartSeriesConfig>` | `Yes` | `-` | Series key -> `{ label, colorToken, pattern?, shape? }` palette configuration |
| `title` | `Shared` | `string` | `No` | `-` | Accessible figure caption and optional visual chart heading |
| `description` | `Shared` | `string` | `No` | `-` | Accessible summary describing key trend/purpose for assistive technologies (`A11Y-002`) |
| `aspectRatio` | `Shared` | `number` | `No` | `1.777` | Responsive width-to-height ratio (defaults ~16:9 when fixed `height` omitted) |
| `minHeight` | `Shared` | `number` | `No` | `200` | Minimum container height in px/dp to prevent cramped tick overlap |
| `activeIndex` | `Shared` | `number \| null` | `No` | `-` | Controlled active datapoint index (`null` clears highlight) |
| `defaultActiveIndex` | `Shared` | `number \| null` | `No` | `null` | Initial uncontrolled active datapoint index |
| `showLegend` | `Shared` | `boolean` | `No` | `true` | Renders accessible legend swatches pairing color + pattern/shape (`A11Y-002`) |
| `includeSrDataTable` | `Web` | `boolean` | `No` | `true` | Renders visually-hidden `<table>` representation of data for screen readers |
| `onActiveIndexChange` | `Shared` | `(index: number \| null) => void` | `No` | `-` | Emits whenever keyboard, hover, or touch scrub focuses a new datum |
| `className` | `Web` | `string` | `No` | `-` | CSS class on chart `<figure>` container |
| `style` | `Native` | `StyleProp<ViewStyle>` | `No` | `-` | React Native ViewStyle container override |
| `children` | `Shared` | `React.ReactNode` | `Yes` | `-` | Child chart implementation (`BarChart`, `LineChart`, etc.) plus optional `<ChartContainer.Tooltip />` |

* **Children Contract:** Renders primary visualization child (`BarChart`/`LineChart`/`AreaChart`/`PieChart`) alongside optional declarative `<ChartContainer.Tooltip />` (`ChartTooltip` `CAND-109`).
* **Ref Forwarding Behavior (`CBR-009`–`010`):** Web forwards `ref` to Outer `<figure>` element (`HTMLElement`); Native: Outer RN `View` host ref.
* **Polymorphism & Generics (`ADR-007`, `CBR-011`, `CBR-016`):** Bounded `asChild` / `render` slot delegation (`ADR-007`, `CBR-011` `PROPOSED`).
* **Prohibited / Deprecated API Patterns:** Strictly prohibits unstandardized `sx` styling prop (`ADR-007`), component-prefixed props (`chartcontainerSize`), Web `onPress` aliases, and pre-v1 retired names (`None`).

```ts
// Illustrative TypeScript Contract — Documentation Only (NOT Production Implementation)
import type { ReactNode } from 'react';
import type { StyleProp, ViewStyle } from 'react-native';

export interface ChartSeriesConfig {
  label: string;
  colorToken: string;
  pattern?: 'solid' | 'dashed' | 'dotted' | 'hatch';
  shape?: 'circle' | 'square' | 'triangle' | 'diamond';
}

export interface ChartContainerSharedProps {
  config: Record<string, ChartSeriesConfig>;
  title?: string;
  description?: string;
  aspectRatio?: number;
  minHeight?: number;
  activeIndex?: number | null;
  defaultActiveIndex?: number | null;
  showLegend?: boolean;
  onActiveIndexChange?: (index: number | null) => void;
  children: ReactNode;
}

export interface ChartContainerWebProps extends ChartContainerSharedProps {
  includeSrDataTable?: boolean;
  className?: string;
}

export interface ChartContainerNativeProps extends ChartContainerSharedProps {
  style?: StyleProp<ViewStyle>;
}

export interface ChartTooltipProps {
  formatter?: (value: unknown, seriesKey: string) => ReactNode;
  hideIndicator?: boolean;
}
```

---

## 5. Events and Callbacks

| Callback | Platform Scope | Signature & Payload | Invocation Conditions & Ordering | Cancellation / Suppression (`FR-010`) |
|---|---|---|---|---|
| `onActiveIndexChange` | `Shared` | `(index: number \| null) => void` | Fires cleanly when pointer hover, keyboard `ArrowLeft`/`ArrowRight`, or Native touch scrub targets a new datapoint. | No action emitted if focused datum index did not change. |

---

## 6. State and Behavior

* **Internal State:** Stores ResizeObserver measured `{ width, height }`, uncontrolled `activeIndex`, and active pointer coordinate anchor for `Positioner`/`ChartTooltip`.
* **External (Controlled) State:** Controlled `activeIndex` overrides internal hover/keyboard cursor cleanly (`useControllableState`) so linked charts synchronize tooltips.
* **Controlled vs. Uncontrolled Transitions & Mode-Switch Dev Guard (`FR-007`–`008`, `CBR-003`, `CBR-006`):**

| Current State | Event / Prop Condition | Next State | Callback / Side Effect |
|---|---|---|---|
| `Idle (activeIndex=null)` | Hover / Keyboard focus + ArrowRight / RN Press | `ActiveDatum` | Highlights datum, opens `ChartContainer.Tooltip`, emits `onActiveIndexChange(idx)` |
| `ActiveDatum` | `Escape` key / Pointer leave / Tap outside | `Idle` | Clears active marker, hides `ChartTooltip`, emits `onActiveIndexChange(null)` |
| `Mounting` | Container resizes via `ResizeObserverBox` | `ScaledLayout` | Recomputes SVG coordinate viewBox deterministically without flickering |

* **Matrix of Special Component States:**
  * `Initial`: Initializes responsive frame before zero-flicker paint once container bounds measure (`minHeight` fallback prevents 0px collapse).
  * `Disabled`: Static non-interactive mode disables hover/scrub tooltip telemetry while keeping legend readable.
  * `Read-Only`: Charts are read-only visualizations (`N/A` edit state).
  * `Loading`: Coordinates smoothly with `Skeleton` shimmer placeholder (`EVRA-COMP-094`) when data array is loading.
  * `Error / Invalid`: Pairs cleanly with `EmptyState` / `ErrorFallback` if series array is empty (`length === 0`) or `react-native-svg` peer missing.
  * `Empty / Edge Cases`: Detached `<ChartContainer.Tooltip />` outside `<ChartContainer>` throws `CBR-012` contextual Error; missing `react-native-svg` peer raises crisp actionable setup Error (`EVRA-ADR-002`).

---

## 7. Interaction Contract

### Web Interaction
* **Pointer:** Mouse move hits nearest datum Voronoi band; pointer leave smoothly dismisses `ChartTooltip`.
* **Keyboard:** `ArrowLeft`/`ArrowRight` step across data points (`Home`/`End` jump first/last), `Escape` closes `ChartTooltip`.
* **Focus & Focus Management:** Chart surface carries single `tabIndex={0}` entry (`SC 2.4.11` visible focus outline); `aria-activedescendant` updates as user scrubs points.
* **Browser Requirements:** Never reads `ResizeObserver` or bounding rects during module evaluation (`PLR-004`).

### Native Interaction
* **Touch & Press:** Tap or horizontal pan scrub locks active datapoint and renders `ChartContainer.Tooltip` via `Positioner`.
* **Native Focus & Keyboard/Switch:** `accessible` summary reads chart title + description; scrubbed values trigger polite accessibility feedback.
* **Gestures & Hardware Keys:** Release gesture optionally holds last active datum or clears based on tooltip pinning.
* **Platform Differences (`CBR-015`):** Web injects visually hidden HTML `<table>`; Native renders accessible summary text list fallback cleanly (`react-native-svg` optional peer per `ADR-002`).

---

## 8. Accessibility

* **Target Standard (`DEC-P1-001`):** Web `WCAG 2.2 Level AA` + `WAI-ARIA 1.2 APG` | Native `React Native Accessibility API` (VoiceOver iOS + TalkBack Android). *(EVRA UI supplies accessible component defaults; final application conformance remains consumer-verified.)*

| Accessibility Dimension | Web Specification | Native Specification |
|---|---|---|
| **Semantic Role & Attributes** | `<figure role='figure'>` wrapping accessible `<svg>` + optional visually hidden `<table>` (`includeSrDataTable`) | `accessibilityRole='summary'` / SVG container image fallback |
| **Accessible Name & Description** | `title` + `description` bound via `aria-labelledby` / `aria-describedby` | `title` and `description` joined for screen reader summary |
| **State & Value** | `aria-activedescendant` or live point summary as keyboard cursor scrubs datapoints | Active datum summary announced smoothly on tap |
| **Keyboard, Focus Order & Visibility** | Keyboard scrubbable single `tabIndex={0}` region (`>= 3:1` focus border) | Grouped accessible summary node plus touchable legend chips |
| **Target Geometry** | Legend toggles/swatches meet `SC 2.5.8` bounding size | Legend chips padded cleanly (`A11Y-016`) |
| **Screen Reader & Live Updates** | Polite point announcements on keyboard step (`LiveRegion` optional) | `AccessibilityInfo.announceForAccessibility` during datum scrub |
| **Motion, Contrast & Scaling** | Series entrance animation disabled under `prefers-reduced-motion`; `A11Y-002` distinct patterns + contrast >= 3:1 graphical ratio | Respects `ReducedMotionProvider` and `allowFontScaling` on axis/legend labels (`A11Y-018`) |

---

## 9. Styling and Theming

* **Layer 1 & 2 Design Token Dependencies (`@evra-ui/tokens` `ADR-006`):** `color.chart.1`..`color.chart.8`, `color.surface.elevated` (`ChartTooltip`), `color.border.subtle`, `font.mono` (tabular numerals).
* **Layer 3 Component CSS Variables (Web `@evra-ui/react`):** `--evra-chart-grid-stroke`, `--evra-chart-axis-fg`, `--evra-chart-tooltip-bg`, `--evra-chart-radius` inside `@layer evra`.
* **Theme Modes (`light` / `dark` / `system`, `ADR-005`):** Semantic light/dark token pairs validated by `@evra-ui/theme` `calculateContrastRatio` (`>= 4.5:1` text, `>= 3:1` UI borders/focus rings) synchronized with pre-hydration SSR attribute resolution.
* **Variants, Sizes, Density & Slots:** Categorical palette slots (`1`–`8`), optional legend top/bottom slots, responsive `minHeight`, and `ChartContainer.Tooltip` floating surface.
* **Style Customization API:** `className` + `--evra-chart-container-*` CSS custom properties inside `@layer evra` CSS Modules (Web); `style` (`StyleProp<ViewStyle>`) + `ThemeProvider` token overrides (`ADR-005` — zero runtime CSS-in-JS or `sx`)
* **Native `StyleSheet` Responsibilities (`ADR-005`):** Static `StyleSheet.create` figure container, legend flex row, and tooltip surface cached via `themeCacheKey`.

---

## 10. Composition

* **Parent / Child & Compound Sub-Components:**
  * **`ChartContainer.ChartTooltip`** *(also `ChartContainerChartTooltip`)*: Context-bound declarative tooltip floating over active chart series datapoint (`CAND-109`, `DEC-M223-Q36`).
* **Named Slots:** `ChartContainer.Tooltip` (`ChartTooltip` `CAND-109`, `DEC-M223-Q36`), `legend`, and chart child slot.
* **Provider & Infrastructure Dependencies:** [`EVRA-COMP-001` (`Box`)](../01-foundation/EVRA-COMP-001-box.md), [`EVRA-COMP-018` (`Surface`)](../01-foundation/EVRA-COMP-018-surface.md), [`EVRA-COMP-148` (`Positioner`)](../08-infrastructure/EVRA-COMP-148-positioner.md), [`EVRA-COMP-153` (`ResizeObserverBox`)](../08-infrastructure/EVRA-COMP-153-resize-observer-box.md)
* **Composition Restrictions (`EVRA-DOC-043`):** Strictly downward DAG composition; circular nesting with peer containers is disallowed and detached subparts throw contextual development errors (`CBR-012`).

---

## 11. Validation and Error Handling

* **Input / Prop Validation & Dev Warnings (`DXR-008`, `NFR-026`):** Throws if `<ChartContainer.Tooltip>` mounts outside `<ChartContainer>` (`CBR-012`); warns on RN if `react-native-svg` cannot be resolved (`ADR-002`).
* **Invalid Values & Boundary Conditions:** Zero or single-point datasets guard division-by-zero cleanly in scale calculation.
* **SSR / Failure Recovery Boundaries:** Zero module-scope `window`, `document`, or `matchMedia` dereferences during SSR (`PLR-004`–`006`); compatible with parent `EVRA-COMP-150` (`ErrorBoundary`) isolation.

---

## 12. Performance

* **Rendering & Re-Render Behavior:** Client-only (`'use client'`) interactive measurement, tooltip positioning, and hover/keyboard scrubbing boundary; avoid unnecessary closure churn inside hot render paths and preserve stable prop references.
* **Large-Data / Virtualization / Lazy Loading:** Recommended downsampling / SVG path decimation guidance documented for datasets > `1,000` points; resize measurements debounced safely.
* **Bundle & Native Impact:** Tree-shakeable ESM/CJS subpath bundle `@evra-ui/react/chart-container` and `@evra-ui/native/chart-container` (memoized via 14-case canonical `themeCacheKey`); quantitative bundle/render targets remain `TARGET_PENDING` per `DEC-P1-002`.

---

## 13. Testing Strategy (`EVRA-ADR-010`)

* **Pure Unit & State Tests (`Vitest` Node):** Assert `config` series color/pattern resolution, `activeIndex` `useControllableState` transitions, and zero-division guards on empty series.
* **Web Component & Interaction Tests (`Vitest + RTL`):** Verify keyboard ArrowLeft/Right updates `ChartTooltip`, `includeSrDataTable` emits valid semantic `<table>`, detached `<ChartContainer.Tooltip>` throws.
* **Web Accessibility Tests (`vitest-axe` + `Playwright`):** Zero critical/serious `vitest-axe` violations, WCAG `2.2 AA` keyboard focus order, `2.4.11` focus-not-obscured check, and `2.5.8` bounding-box check (`>= 24x24` CSS px or spacing).
* **Native Tests (`Jest + RNTL + Expo Metro`):** Jest + RNTL tests mocking `react-native-svg` presence AND verifying explicit actionable error when peer is absent (`EVRA-ADR-002`)
* **Type-Level Tests (`tsc --skipLibCheck: false` + `attw`):** Strict verification of exported TS interfaces, `.d.mts`/`.d.cts` dual-format parity, ref types, and exclusion of `sx` / Web-only handlers on Native.
* **Visual / SSR / Consumer Tests (`apps/nextjs-demo`, `apps/expo-demo`):** SSR markup matches client hydration with zero flash-of-unstyled-theme (`ThemeInitScript`) and consistent theme switching.

---

## 14. Measurable Acceptance Criteria

| Criterion Domain | Verifiable Pass Condition | Verification Method |
|---|---|---|
| **Public API & Types** | `ChartContainer` compiles cleanly with zero `any` leaks and accurate defaults in both `.d.mts` and `.d.cts` outputs | `tsc --noEmit` + `attw` + `Vitest` |
| **Behavior & State** | State transitions, `FR-010` disabled/loading suppression, and controlled/uncontrolled parity pass 100% | `Vitest` + `RTL` + `RNTL` |
| **Accessibility** | Zero critical/serious `vitest-axe` findings, complete keyboard path, and SC `2.4.11`/`2.5.8` + `A11Y-016` Native hitSlop compliance | `vitest-axe` + `Playwright` + manual audit |
| **Web & Next.js Compatibility** | Renders identically under Next.js SSR + client hydration with zero mismatch warnings | `apps/nextjs-demo` + Playwright |
| **Native & Expo Compatibility** | Bundles cleanly in Expo/Metro for `ChartContainer` with static `StyleSheet` parity and valid VoiceOver/TalkBack semantics | `apps/expo-demo` + `RNTL` + `tsc` |
| **Styling & Theming** | Light/dark theme swaps update `--evra-chart-container-*` / `StyleSheet` tokens deterministically while passing contrast checks | Token contrast tests + snapshots |
| **Testing & Documentation** | Exported props match `apps/docs` AST extraction (`docs:validate`) with runnable snippets | `docs:validate` CI gate |

---

## 15. Requirement Traceability (`EVRA-DOC-027` Exact Phase 01 IDs Only)

| Phase 01 Requirement ID | Requirement Title | Status (`EVRA-DOC-035`) | Spec Satisfaction Coverage | Gaps / Open Dependencies |
|---|---|---|---|---|
| `FR-001` | Selective Hybrid Tier Assignment | `APPROVED` | Sections 2, 4, 5, 6 (functional API, props, state, and interaction contract) | None |
| `FR-009` | Platform-Independent State Models | `APPROVED` | Sections 2, 4, 5, 6 (functional API, props, state, and interaction contract) | None |
| `PLR-011` | Native Accessibility | `APPROVED` | Sections 3, 4, 7, 14 (platform coverage, RSC boundary, and responsive Web/Native parity) | None |
| `A11Y-002` | WAI-ARIA Roles & States | `APPROVED` | Sections 7, 8, 13, 14 (WCAG 2.2 AA / WAI-ARIA 1.2 Web + RN Accessibility API) | None |
| `FR-008` | Uncontrolled Mode with Default State | `APPROVED` | Sections 2, 4, 5, 6 (functional API, props, state, and interaction contract) | None |
| `CBR-012` | Fail-Fast Context & Misuse Diagnostics | `APPROVED` | Sections 4, 5, 6, 10, 11 (prop naming, controllable state, refs, and failsafe context) | None |
| `A11Y-005` | Visible Focus Indicators | `APPROVED` | Sections 7, 8, 13, 14 (WCAG 2.2 AA / WAI-ARIA 1.2 Web + RN Accessibility API) | None |
| `CBR-001` | Component Naming Conventions | `APPROVED` | Sections 4, 5, 6, 10, 11 (prop naming, controllable state, refs, and failsafe context) | None |
| `CBR-002` | Prop API Consistency | `APPROVED` | Sections 4, 5, 6, 10, 11 (prop naming, controllable state, refs, and failsafe context) | None |
| `CBR-009` | Web Ref Forwarding | `APPROVED` | Sections 4, 5, 6, 10, 11 (prop naming, controllable state, refs, and failsafe context) | None |
| `CBR-010` | Native Ref Compatibility | `APPROVED` | Sections 4, 5, 6, 10, 11 (prop naming, controllable state, refs, and failsafe context) | None |
| `CBR-015` | Documented Platform API Differences | `APPROVED` | Sections 4, 5, 6, 10, 11 (prop naming, controllable state, refs, and failsafe context) | None |
| `DXR-008` | Actionable Error & Warning Messages | `APPROVED` | Sections 4, 11, 13, 14 (TypeScript types, JSDoc defaults, and dev warnings) | None |
| `TSR-001` | Canonical Raw Design Tokens | `APPROVED` | Sections 3, 9 (Layer 1–3 semantic tokens, CSS custom properties, and RN theme cache) | None |
| `NFR-003` | 2. Reliability | `APPROVED` | Sections 9, 12, 13 (render boundaries, SSR hydration parity, and StrictMode stability) | None |
| `DTR-001` | Component Documentation Completeness | `APPROVED` | Sections 4, 13, 14 (test suite matrix, AST docgen, and cross-platform snapshots) | None |
| `CBR-003` | Controlled & Uncontrolled Consistency | `APPROVED` | Sections 4, 5, 6, 10, 11 (prop naming, controllable state, refs, and failsafe context) | None |
| `PLR-001` | React (Web) | `APPROVED` | Sections 3, 4, 7, 14 (platform coverage, RSC boundary, and responsive Web/Native parity) | None |
| `PLR-006` | Hydration Consistency | `APPROVED` | Sections 3, 4, 7, 14 (platform coverage, RSC boundary, and responsive Web/Native parity) | None |
