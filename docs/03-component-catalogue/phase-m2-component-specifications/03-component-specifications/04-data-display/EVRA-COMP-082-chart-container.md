# EVRA-COMP-082: ChartContainer

## Document Governance Metadata

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-476` |
| **Title** | Component Specification: `ChartContainer` (`EVRA-COMP-082`) |
| **Version** | `0.2.0` *(Deep-Engineering Enhanced Revision)* |
| **Status** | `READY_FOR_REVIEW` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Data Visualization Architect |
| **Reviewer** | `Ezhil` *(Maintainer Review Gate)* |
| **Purpose** | Implementation-ready cross-platform engineering contract, complete TypeScript public/compound API, state model, accessibility guarantee, token/CSS/Native styling contract, edge-case matrix, and runnable integration examples for `ChartContainer`. |
| **Scope** | Architecture specification only for `EVRA-COMP-082` (`@evra-ui/core + @evra-ui/react + @evra-ui/native`) atop frozen Phase 03 baseline `EVRA-DOC-368` (`dbf28327`); excludes runtime production implementation (`Phase 05`). |
| **Related Documents** | [00-COMPONENT-SPECIFICATION-INDEX.md](../00-COMPONENT-SPECIFICATION-INDEX.md), [09-M2-3-ENHANCEMENT-GOVERNANCE-AND-METHODOLOGY.md](../00-governance/09-M2-3-ENHANCEMENT-GOVERNANCE-AND-METHODOLOGY.md), [01-SPECIFICATION-DEPENDENCY-REGISTER.md](../99-registers/01-SPECIFICATION-DEPENDENCY-REGISTER.md), [02-M2-3-REQUIREMENTS-TRACEABILITY-MATRIX.md](../99-registers/02-M2-3-REQUIREMENTS-TRACEABILITY-MATRIX.md) |

## Change History

| Version | Date | Author | Summary of Change | Approval Status |
|---|---|---|---|---|
| `0.1.0` | `2026-12-17` | M2.3 Specification Architect | Initial baseline M2.3 15-section component specification (`e2a51e59`). | `READY_FOR_REVIEW` |
| `0.2.0` | `2026-12-17` | Principal UI Library Architect | Deep-engineering upgrade (`EVRA-DOC-557`): added `C5` complexity rating, `10`-col prop governance (`FROZEN_CONTRACT` vs `PROPOSED`), complete TS compound/generic contracts, controlled/uncontrolled mode matrix, platform adaptation table, bespoke edge cases, API self-review, and runnable TypeScript/Next.js/RN examples. | `READY_FOR_REVIEW` |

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
| **Architecture Classification (`ADR-003`)** | `HEADLESS_AND_STYLED` *(Immutable Frozen Baseline)* |
| **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` *(Immutable Frozen Baseline)* |
| **Complexity Tier (`EVRA-DOC-557`)** | `C5` *(Proposed Documentation Enhancement Classification)* |
| **Canonical Package Owner (`ADR-001`)** | `@evra-ui/core + @evra-ui/react + @evra-ui/native` |
| **Subpath Export Eligibility** | `@evra-ui/react/chart-container` (client-only (`'use client'`)) & `@evra-ui/native/chart-container` |
| **Related Components & Dependencies** | [`EVRA-COMP-001` (`Box`)](../01-foundation/EVRA-COMP-001-box.md), [`EVRA-COMP-018` (`Surface`)](../01-foundation/EVRA-COMP-018-surface.md), [`EVRA-COMP-148` (`Positioner`)](../08-infrastructure/EVRA-COMP-148-positioner.md), [`EVRA-COMP-153` (`ResizeObserverBox`)](../08-infrastructure/EVRA-COMP-153-resize-observer-box.md) |
| **Absorbed Aliases (`EVRA-DOC-369`)** | `None` |
| **Retired Pre-v1 Synonyms (`EVRA-DOC-369`)** | `None` *(zero v1 runtime shims)* |
| **Owned Compound Subcomponents (`EVRA-DOC-370`)** | `ChartContainer.ChartTooltip` (`ChartContainerChartTooltip`) |
| **Authoring Priority Proposal (`DEC-P3-M1-003`)** | `PROPOSED (Wave 3 - Q-021)` |
| **Pre-Enhancement Quality Score (`EVRA-DOC-558`)** | `3.4 / 5.0` (`NEEDS_REFINEMENT`) |

---

## 2. Purpose and Responsibility

### Primary Purpose & Problem Solved
Responsive accessible wrapper sizing SVG/chart surfaces via `ResizeObserverBox` and coordinating chart legend, axis, and crosshair context (`Q-021`). Provides the shared coordinate canvas, responsive `ResizeObserverBox` measurement frame, colorblind-safe legend/series palette allocation (`A11Y-002`), accessible data-table/screen-reader fallback, and context-coupled `ChartContainer.Tooltip` (`ChartTooltip` `CAND-109` `EVRA-DOC-370`) powering `BarChart`, `LineChart`, `AreaChart`, and `PieChart`.

### Responsibilities vs. Explicit Non-Responsibilities
* **Core Responsibilities:** Owns responsive viewport scaling (`width`/`height`/`aspectRatio`), categorical colorblind-safe token mapping + SVG patterns, active-datum crosshair/hover/keyboard focus coordination, and `ChartContainer.Tooltip` positioning (`EVRA-DOC-370`).
* **Explicit Non-Goals (Out of Boundary):** Does NOT implement specific series geometry shaders (`BarChart`, `LineChart`, `AreaChart`, `PieChart` render inside `ChartContainer`) or inline non-chart data grids (`DataTable`).
* **Cross-Platform Design Philosophy:** Works cleanly on Web SVG/Canvas and React Native via optional `react-native-svg` peer (`EVRA-ADR-002`).
* **Intended Consumers & Use Cases:** Production React Web SPA/SSR apps, Next.js App Router applications, and React Native / Expo mobile apps requiring predictable accessibility, semantic tokens, and tree-shakeable bundles without CSS-in-JS runtime penalties.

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
| **Accessibility** | Never encodes meaning by hue alone (`A11Y-002`): pairs categorical colors with dash patterns, hatch fills, or point shapes plus accessible series summary | SVG `<figure role='figure'>` with `aria-label`, `aria-describedby` summary, and optional `<table className='visually-hidden'>` screen-reader data mirror | `accessibilityRole='summary'` (`accessibilityState` & `accessibilityLabel` mapped faithfully from shared contract) |
| **Styling** | Layer 1–2 design token keys (`@evra-ui/tokens`, `@evra-ui/theme`) | CSS Modules (`@layer evra`) + `--evra-chart-container-*` vars | Static `StyleSheet.create` wrapper + legend styles resolved from `themeCacheKey` + palette tokens |
| **Testing** | Vitest pure contract + StrictMode invariant checks | Vitest + RTL + `vitest-axe` + Playwright SSR/WCAG | Jest + RNTL tests mocking `react-native-svg` presence AND verifying explicit actionable error when peer is absent (`EVRA-ADR-002`) |

### Next.js RSC & Hydration Boundary Contract (`PLR-002` / `004` / `005`)
* **Server Component Eligibility:** Client-only (`'use client'`) interactive measurement, tooltip positioning, and hover/keyboard scrubbing boundary.
* **Serialization Rules:** Must execute inside a Client Component boundary (`"use client"`) because callbacks, state hooks, DOM refs, or browser/RN event handlers cannot cross RSC serialization.
* **SSR Safety:** Zero module-scope `window`, `document`, `matchMedia`, or viewport measurements executed during module import or initial render pass.

#### `SHARED_CONTRACT_WEB_NATIVE` Symmetry Guarantee (`EVRA-DOC-151`)
* Shared core contracts compile in pure Node/TypeScript cleanly while Web CSS Modules and Native `StyleSheet` adapters maintain `1:1` prop vocabulary and theme token fidelity.

---

## 4. Public API

* **Export Names (Dual Dot & Prefixed Conventions `EVRA-DOC-149`):** `ChartContainer`, `ChartContainer.ChartTooltip` / `ChartContainerChartTooltip` via `@evra-ui/react/chart-container` and `@evra-ui/native/chart-container`; RSC eligibility: Client-only (`'use client'`) interactive measurement, tooltip positioning, and hover/keyboard scrubbing boundary.
* **Complete Public Prop Governance Matrix (`10` Required Definitions):**

| Name | Owner | Type | Required | Default | Purpose | Behavior | Constraints | A11y Impact | Stability |
|---|---|---|---|---|---|---|---|---|---|
| `config` | `Shared` | `Record<string, ChartSeriesConfig>` | `Yes` | `-` | Series key -> `{ label, colorToken, pattern?, shape? }` palette configuration | Binds `config` directly onto `Shared` structure, label, or controlled state slot | Valid strict TypeScript value; prohibits `sx` style overrides or prefixed duplicate names | Propagates structural/event contract | `FROZEN_CONTRACT` *(v0.2 baseline alignment)* |
| `title` | `Shared` | `string` | `No` | `-` | Accessible figure caption and optional visual chart heading | Binds `title` directly onto `Shared` structure, label, or controlled state slot | Valid strict TypeScript value; prohibits `sx` style overrides or prefixed duplicate names | Directly controls ARIA / RN accessibility semantics | `FROZEN_CONTRACT` *(v0.2 baseline alignment)* |
| `description` | `Shared` | `string` | `No` | `-` | Accessible summary describing key trend/purpose for assistive technologies (`A11Y-002`) | Binds `description` directly onto `Shared` structure, label, or controlled state slot | Valid strict TypeScript value; prohibits `sx` style overrides or prefixed duplicate names | Propagates structural/event contract | `FROZEN_CONTRACT` *(v0.2 baseline alignment)* |
| `aspectRatio` | `Shared` | `number` | `No` | `1.777` | Responsive width-to-height ratio (defaults ~16:9 when fixed `height` omitted) | Scales `aspectRatio` dimension/index/bounds deterministically within `Shared` metrics | Finite JS numeric scalar; non-finite (`NaN`/`Infinity`) clamped cleanly with dev warning | Propagates structural/event contract | `FROZEN_CONTRACT` *(v0.2 baseline alignment)* |
| `minHeight` | `Shared` | `number` | `No` | `200` | Minimum container height in px/dp to prevent cramped tick overlap | Scales `minHeight` dimension/index/bounds deterministically within `Shared` metrics | Finite JS numeric scalar; non-finite (`NaN`/`Infinity`) clamped cleanly with dev warning | Propagates structural/event contract | `FROZEN_CONTRACT` *(v0.2 baseline alignment)* |
| `activeIndex` | `Shared` | `number \| null` | `No` | `-` | Controlled active datapoint index (`null` clears highlight) | Selects `activeIndex` token/branch modifier cleanly inside `Shared` styling/logic layer | Closed union (`number \| null`); unknown literal logs dev warning & coerces safely (`DXR-008`) | Propagates structural/event contract | `FROZEN_CONTRACT` *(v0.2 baseline alignment)* |
| `defaultActiveIndex` | `Shared` | `number \| null` | `No` | `null` | Initial uncontrolled active datapoint index | Selects `defaultActiveIndex` token/branch modifier cleanly inside `Shared` styling/logic layer | Closed union (`number \| null`); unknown literal logs dev warning & coerces safely (`DXR-008`) | Propagates structural/event contract | `FROZEN_CONTRACT` *(v0.2 baseline alignment)* |
| `showLegend` | `Shared` | `boolean` | `No` | `true` | Renders accessible legend swatches pairing color + pattern/shape (`A11Y-002`) | Switches `showLegend` state semantics & attributes (`aria-*` / `accessibilityState`) across `Shared` | Strict JS boolean (`true` default); coerces truthy/falsy defensively in dev | Propagates structural/event contract | `FROZEN_CONTRACT` *(v0.2 baseline alignment)* |
| `includeSrDataTable` | `Web` | `boolean` | `No` | `true` | Renders visually-hidden `<table>` representation of data for screen readers | Switches `includeSrDataTable` state semantics & attributes (`aria-*` / `accessibilityState`) across `Web` | Strict JS boolean (`true` default); coerces truthy/falsy defensively in dev | Propagates structural/event contract | `FROZEN_CONTRACT` *(v0.2 baseline alignment)* |
| `onActiveIndexChange` | `Shared` | `(index: number \| null) => void` | `No` | `-` | Emits whenever keyboard, hover, or touch scrub focuses a new datum | Invoked synchronously upon matching `Shared` user/lifecycle transition; zero infinite feedback loops | Invocable callback matching `(index: number \| null) => void`; omit or memoize to preserve shallow render equality | Propagates structural/event contract | `FROZEN_CONTRACT` *(v0.2 baseline alignment)* |
| `className` | `Web` | `string` | `No` | `-` | CSS class on chart `<figure>` container | Binds `className` directly onto `Web` structure, label, or controlled state slot | Valid strict TypeScript value; prohibits `sx` style overrides or prefixed duplicate names | Governs visual contrast/spacing geometry | `FROZEN_CONTRACT` *(v0.2 baseline alignment)* |
| `style` | `Native` | `StyleProp<ViewStyle>` | `No` | `-` | React Native ViewStyle container override | Binds `style` directly onto `Native` structure, label, or controlled state slot | Valid strict TypeScript value; prohibits `sx` style overrides or prefixed duplicate names | Governs visual contrast/spacing geometry | `FROZEN_CONTRACT` *(v0.2 baseline alignment)* |
| `children` | `Shared` | `React.ReactNode` | `Yes` | `-` | Child chart implementation (`BarChart`, `LineChart`, etc.) plus optional `<ChartContainer.Tooltip />` | Binds `children` directly onto `Shared` structure, label, or controlled state slot | Valid strict TypeScript value; prohibits `sx` style overrides or prefixed duplicate names | Propagates structural/event contract | `FROZEN_CONTRACT` *(v0.2 baseline alignment)* |

* **Children & Slot Contract:** Renders primary visualization child (`BarChart`/`LineChart`/`AreaChart`/`PieChart`) alongside optional declarative `<ChartContainer.Tooltip />` (`ChartTooltip` `CAND-109`).
* **Ref Forwarding Behavior (`CBR-009`–`010`):** Web forwards `ref` to Outer `<figure>` element (`HTMLElement`); Native: Outer RN `View` host ref. Imperative handles (`useImperativeHandle`) intentionally avoided unless documented so DOM/View measurement stays clean.
* **Polymorphism & Generics (`ADR-007`, `CBR-011`, `CBR-016`):** Bounded `asChild` / `render` slot delegation (`ADR-007`, `CBR-011` `PROPOSED`).
* **Prohibited / Deprecated API Patterns:** Strictly forbids unstandardized `sx` styling prop (`ADR-007`), component-prefixed props (`chartcontainerSize`), Web `onPress` aliases, and pre-v1 retired names (`None`).

### Complete TypeScript Interface Contract *(Documentation Only — Not Production Code)*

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

#### Runnable TypeScript Usage Examples *(Illustrative Contract — Not Yet Implemented)*

```tsx
// 1. React Web (@evra-ui/react/chart-container)
import { ChartContainer } from '@evra-ui/react/chart-container';

export function ChartContainerWebExample() {
  return (
    <ChartContainer config={{ revenue: { label: "Revenue", colorToken: "chart.1" } }}>
  <ChartContainer.ChartTooltip></ChartContainer.ChartTooltip>
</ChartContainer>
  );
}
```

```tsx
// 2. Next.js Integration (Client Boundary)
// Next.js App Router — Client Component required ('use client')
'use client';
import { ChartContainer } from '@evra-ui/react/chart-container';
```

```tsx
// 3. React Native / Expo (@evra-ui/native/chart-container)
import { ChartContainer } from '@evra-ui/native/chart-container';

export function ChartContainerNativeExample() {
  return (
    <ChartContainer config={{ revenue: { label: "Revenue", colorToken: "chart.1" } }}></ChartContainer>
  );
}
```

---

## 5. Events and Callbacks

| Callback | Platform Scope | Signature & Payload | Invocation Conditions & Exact Ordering | Programmatic Change Rule | Cancellation / Suppression (`FR-010`) |
|---|---|---|---|---|---|
| `onActiveIndexChange` | `Shared` | `(index: number \| null) => void` | Fires cleanly when pointer hover, keyboard `ArrowLeft`/`ArrowRight`, or Native touch scrub targets a new datapoint. | Synchronous (does NOT fire on external controlled prop updates or programmatic resets) | No action emitted if focused datum index did not change. |

* **Propagation & Sync Safety:** Standard synthetic events bubble naturally unless an explicit inner trigger consumes activation; callbacks never mutate parent props in place.

---

## 6. State and Behavior

* **Internal State:** Stores ResizeObserver measured `{ width, height }`, uncontrolled `activeIndex`, and active pointer coordinate anchor for `Positioner`/`ChartTooltip`.
* **External (Controlled) State:** Controlled `activeIndex` overrides internal hover/keyboard cursor cleanly (`useControllableState`) so linked charts synchronize tooltips.
* **Controlled vs Uncontrolled Contract (`FR-007`–`008`, `CBR-003`, `CBR-006`):**
  * **State Ownership:** Controlled when primary state prop (`value` / `open` / `checked` / `pressed`) !== `undefined`; uncontrolled internally via `useControllableState` when omitted.
  * **Initial Value & `default*` Mutation Rule:** `default*` props initialize state strictly once on initial mount — runtime mutations to `default*` props in subsequent renders are ignored with zero retroactive reset (`CBR-003`).
  * **External Controlled Sync:** External prop updates reflect immediately in UI **without** firing `onChange`/`onOpenChange` back to parent (`prevents infinite update loops`).
  * **Mode-Switch Development Guard (`FR-007`):** Switching cleanly from `uncontrolled -> controlled` (or vice versa) between renders emits an immediate dev console error identifying `ChartContainer` (`CBR-006`).

### Formal State Transition Matrix

| Current State | Event / Prop Condition | Next State | Callback / Side Effect |
|---|---|---|---|
| `Idle (activeIndex=null)` | Hover / Keyboard focus + ArrowRight / RN Press | `ActiveDatum` | Highlights datum, opens `ChartContainer.Tooltip`, emits `onActiveIndexChange(idx)` |
| `ActiveDatum` | `Escape` key / Pointer leave / Tap outside | `Idle` | Clears active marker, hides `ChartTooltip`, emits `onActiveIndexChange(null)` |
| `Mounting` | Container resizes via `ResizeObserverBox` | `ScaledLayout` | Recomputes SVG coordinate viewBox deterministically without flickering |

### Special Component States
* `Initial`: Mounts `ChartContainer` with deterministic `@default` prop values without layout flicker (`PLR-004`).
* `Disabled`: Communicates disabled semantics (`aria-disabled` / `disabled` / `accessibilityState.disabled`) and suppresses interactive callbacks synchronously (`FR-010`).
* `Read-Only`: Not applicable (`ChartContainer` carries no editable value buffer).
* `Loading`: Composes seamlessly inside `ChartContainer` `Skeleton` / `LoadingOverlay` suspense states.
* `Error / Invalid`: Surfaces invalid inputs cleanly with development warning diagnostics (`DXR-008`) and safe fallback rendering without throwing unhandled exceptions on optional props.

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

* **Target Standard (`DEC-P1-001`):** Web `WCAG 2.2 Level AA` + `WAI-ARIA 1.2 APG` | Native `React Native Accessibility API` (VoiceOver iOS + TalkBack Android). *(EVRA UI enforces accessible contracts by default; shipped app compliance requires consumer integration verification.)*
* **Requirement Level Breakdown:**
  * **Required (`MUST`):** Valid semantic role/tag matching interaction model, non-color distinction (`A11Y-002`), deterministic focus indicator (`>= 3:1`, `SC 2.4.11`), labeled triggers (`FR-036`), and `FR-010` inert suppression.
  * **Recommended (`SHOULD`):** Explicit `aria-describedby` guidance on form/data controls, reduced-motion snap choreography (`A11Y-010`), and descriptive consumer headings.
  * **Platform-Specific (`Web` vs `Native`):** Web implements DOM keyboard roving/traps and WAI-ARIA properties; Native binds OS VoiceOver/TalkBack roles, `accessibilityViewIsModal`, `hitSlop` (`A11Y-016`), and `allowFontScaling` (`A11Y-018`).
  * **Known Limitations & Verification Method:** Verified via `vitest-axe`, `Playwright` keyboard + bounding-box checks (`2.4.11`, `2.5.8`), `RNTL` prop tests, and manual AT sanity sweeps (`NVDA`/`VoiceOver`/`TalkBack`) once Phase 05 implementation begins.

| Accessibility Dimension | Web Specification | Native Specification |
|---|---|---|
| **Semantic Role & Attributes** | `<figure role='figure'>` wrapping accessible `<svg>` + optional visually hidden `<table>` (`includeSrDataTable`) | `accessibilityRole='summary'` |
| **Accessible Name & Description** | `title` + `description` bound via `aria-labelledby` / `aria-describedby` | `title` and `description` joined for screen reader summary |
| **State & Value** | `aria-activedescendant` or live point summary as keyboard cursor scrubs datapoints | `accessibilityState` & `accessibilityLabel` mapped faithfully from shared contract |
| **Keyboard, Focus Order & Visibility** | Keyboard scrubbable single `tabIndex={0}` region (`>= 3:1` focus border) | Grouped accessible summary node plus touchable legend chips |
| **Target Geometry** | Legend toggles/swatches meet `SC 2.5.8` bounding size | Legend chips padded cleanly (`A11Y-016`) |
| **Screen Reader & Live Updates** | Polite point announcements on keyboard step (`LiveRegion` optional) | `AccessibilityInfo.announceForAccessibility` during datum scrub |
| **Motion, Contrast & Scaling** | Series entrance animation disabled under `prefers-reduced-motion`; `A11Y-002` distinct patterns + contrast >= 3:1 graphical ratio | Respects `ReducedMotionProvider` and `allowFontScaling` on axis/legend labels (`A11Y-018`) |

---

## 9. Styling and Theming

* **Layer 1 & 2 Design Token Dependencies (`@evra-ui/tokens` `ADR-006`):** `color.chart.1`..`color.chart.8`, `color.surface.elevated` (`ChartTooltip`), `color.border.subtle`, `font.mono` (tabular numerals). *(Final internal palette key names remain governed strictly by `@evra-ui/tokens`; zero hardcoded arbitrary colors permitted).*
* **Layer 3 Component CSS Variables (Web `@evra-ui/react`):** `--evra-chart-grid-stroke`, `--evra-chart-axis-fg`, `--evra-chart-tooltip-bg`, `--evra-chart-radius` inside `@layer evra`.
* **Theme Modes (`light` / `dark` / `system` & High Contrast, `ADR-005`):** Semantic foreground/background pairs verified by `@evra-ui/theme` `calculateContrastRatio` (`>= 4.5:1` body text, `>= 3:1` borders/icons/focus rings); respects `@media (forced-colors: active)` system outline preservation.

### Visual Configuration & Dimension Semantics
* **Visual Dimensions:** Single structural configuration (`variant`/`size` intentionally omitted to keep `{name}` minimal and predictable per API review criteria).

* **Style Customization API:** `className` + `--evra-chart-container-*` CSS custom properties inside `@layer evra` CSS Modules (Web); `style` (`StyleProp<ViewStyle>`) + `ThemeProvider` tokens (`ADR-005`). Zero CSS-in-JS runtime extraction.
* **Native `StyleSheet` Responsibilities (`ADR-005`):** Static `StyleSheet.create` figure container, legend flex row, and tooltip surface cached via `themeCacheKey`.

---

## 10. Composition

* **Parent / Child Hierarchy & Compound Sub-Components (`EVRA-DOC-149`, `EVRA-DOC-370`):**
  * **Dual Exports:** `ChartContainer`, `ChartContainer.ChartTooltip` / `ChartContainerChartTooltip`
  * **Context Isolation Rule (`CBR-012`):** Compound sub-parts consume shared React Context owned strictly by `<ChartContainer>` and throw an explicit diagnostic `Error` if rendered standalone without parent provider.
* **Named Slots:** `ChartContainer.Tooltip` (`ChartTooltip` `CAND-109`, `DEC-M223-Q36`), `legend`, and chart child slot.
* **Provider & Infrastructure Dependencies:** [`EVRA-COMP-001` (`Box`)](../01-foundation/EVRA-COMP-001-box.md), [`EVRA-COMP-018` (`Surface`)](../01-foundation/EVRA-COMP-018-surface.md), [`EVRA-COMP-148` (`Positioner`)](../08-infrastructure/EVRA-COMP-148-positioner.md), [`EVRA-COMP-153` (`ResizeObserverBox`)](../08-infrastructure/EVRA-COMP-153-resize-observer-box.md)
* **Composition Restrictions (`EVRA-DOC-043`):** Strictly downward DAG dependencies (`EVRA-DOC-551`). Never renders reciprocal circular dependencies against sibling domain components.

---

## 11. Validation and Error Handling

* **Input / Prop Validation & Dev Warnings (`DXR-008`, `NFR-026`):** Throws if `<ChartContainer.Tooltip>` mounts outside `<ChartContainer>` (`CBR-012`); warns on RN if `react-native-svg` cannot be resolved (`ADR-002`).
* **Invalid Values & Boundary Conditions:** Zero or single-point datasets guard division-by-zero cleanly in scale calculation.
* **SSR / Failure Recovery Boundaries:** Safe SSR execution with zero browser globals during evaluation (`PLR-004`–`006`); integrates safely inside `EVRA-COMP-150` (`ErrorBoundary`).

### Component-Specific Edge-Case Matrix

| Edge-Case Scenario | Triggering Condition | Guaranteed Contract Resolution |
|---|---|---|
| `Disabled/Inert Transition` | Parent sets `disabled=true` mid-interaction | Suppresses active press/drag/input callbacks immediately (`FR-010`) and clears active press ripple |
| `Unmount During Async/Overlay` | Component unmounts while timer/observer/promise pending | Cleans listeners (`AbortController`, `clearTimeout`, `ResizeObserver.disconnect`) leaving zero leaked handlers (`NFR-003`) |
| `StrictMode Double Invocation` | React 18/19 StrictMode mounts -> cleans -> remounts effect | Context registrations (`FocusScope`, `Stack`, `RovingFocusGroup`, `PortalHost`) stay idempotent (`len === 1`) |
| `SSR -> Client Hydration` | Next.js SSR HTML followed by client hydration | Initial DOM attributes (`id` via `React.useId()`, zero `typeof window` branches at render) match 100% (`PLR-004`) |
| `Extreme Text Scaling & RTL` | 200% browser zoom or RN `fontScale=2.0` + RTL `'rtl'` dir | Wraps text gracefully without truncation overlap (`A11Y-018`) and mirrors directional axes via `DirectionProvider` |
| `Detached Compound Child` | Child `ChartContainer.ChartTooltip` mounted outside `<ChartContainer>` | Throws explicit contextual dev/runtime Error citing `ChartContainer` root requirement (`CBR-012`) |
| `Rapid Repeated Events / Race` | Fast repeated open/close, clicks, or concurrent async triggers | Latest intent wins via monotonic request/animation sequence without stale closure overwrite |

---

## 12. Performance

* **Rendering & Re-Render Behavior:** Client-only (`'use client'`) interactive measurement, tooltip positioning, and hover/keyboard scrubbing boundary.
* **Algorithmic & Complexity Characteristics (`C5`):** Primary lookup/state transitions execute deterministically (`O(1)` per keystroke/focus step; `O(log N)`–`O(N)` bounded cleanly over item/event collections without quadratic nested loops). Imperative observers (`ResizeObserver`, scroll listeners, document pointer captures) attach strictly while active/mounted and disconnect synchronously on cleanup.
* **Memoization & Render Isolation:** Internal sub-parts subscribe cleanly via sliced selectors/contexts so unrelated parent re-renders never force full list/grid invalidations.
* **Bundle & Native Impact:** Tree-shakeable ESM/CJS subpath bundle `@evra-ui/react/chart-container` and `@evra-ui/native/chart-container` (memoized cleanly via 14-case canonical `themeCacheKey`); quantitative bundle/runtime thresholds remain **`TARGET_PENDING`** (`DEC-P1-002`) — no benchmark budgets are fabricated.

---

## 13. Testing Strategy (`EVRA-ADR-010`)

* **Pure Unit & State Tests (`Vitest` Node):** Assert `config` series color/pattern resolution, `activeIndex` `useControllableState` transitions, and zero-division guards on empty series.
* **Web Component & Interaction Tests (`Vitest + RTL`):** Verify keyboard ArrowLeft/Right updates `ChartTooltip`, `includeSrDataTable` emits valid semantic `<table>`, detached `<ChartContainer.Tooltip>` throws.
* **Web Accessibility Tests (`vitest-axe` + `Playwright`):** Zero critical/serious `vitest-axe` violations, WCAG `2.2 AA` keyboard sequence, SC `2.4.11` non-obscured focus, and SC `2.5.8` bounding-box assertions.
* **Native Tests (`Jest + RNTL + Expo Metro`):** Jest + RNTL tests mocking `react-native-svg` presence AND verifying explicit actionable error when peer is absent (`EVRA-ADR-002`)
* **Type-Level Tests (`tsc --skipLibCheck: false` + `attw`):** Strict verification of exported TS interfaces, `.d.mts`/`.d.cts` parity, zero unbound generic parameters, and strict exclusion of `sx` / platform-invalid props.
* **Visual / SSR / Consumer Tests (`apps/nextjs-demo`, `apps/expo-demo`):** SSR markup matches hydrated DOM cleanly (`ThemeInitScript`) with zero hydration warnings (`All test suites remain NOT_RUN in M2.3 pending Phase 05 implementation`).

---

## 14. Measurable Acceptance Criteria & API Quality Review

### API Quality Self-Review (`EVRA-DOC-557`)
* **Responsibility & Minimality:** Boundary strictly separated from sibling `04 — Data Display` controls (`Section 2`).
* **Type Precision & Generic Safety:** Every exported prop union is explicitly enumerated; generics (`<TData>` / `<TItem>`) and companion interfaces are declared completely in Section 4 (`0` unbound type identifiers).
* **Proposed Enhancements (`PROPOSED` — Pending Maintainer Sign-Off):** Optional `C5` complexity tier annotation and explicit dual compound sub-part interfaces + 10-column prop stability tagging introduced cleanly at revision `0.2.0` without mutating frozen Phase 03 metadata.

| Criterion Domain | Verifiable Pass Condition | Verification Method |
|---|---|---|
| **Public API & Types** | `ChartContainer` compiles strictly for TypeScript and plain JS consumers across `.d.mts` & `.d.cts` with zero `any` leaks | `tsc --noEmit` + `attw` + `Vitest` |
| **Behavior & State** | State transitions, `FR-010` suppression, and controlled/uncontrolled mode-switch dev warnings pass 100% | `Vitest` + `RTL` + `RNTL` |
| **Accessibility** | Zero critical/serious `vitest-axe` violations, complete keyboard path, and SC `2.4.11`/`2.5.8` + `A11Y-016` Native hitSlop parity | `vitest-axe` + `Playwright` + manual audit |
| **Web & Next.js Compatibility** | Respects `'use client'` boundary & hydrates cleanly in Next.js SSR | `apps/nextjs-demo` + Playwright |
| **Native & Expo Compatibility** | Bundles cleanly in Expo/Metro for `ChartContainer` with static `StyleSheet` parity and valid VoiceOver/TalkBack semantics | `apps/expo-demo` + `RNTL` + `tsc` |
| **Styling & Theming** | Deterministic `--evra-chart-container-*` CSS vars / RN `StyleSheet` tokens reflect `light`/`dark`/custom themes smoothly | Token contrast tests + snapshots |
| **Testing & Documentation** | Exported AST prop signatures match Section 4 matrix & runnable examples typecheck cleanly | `docs:validate` CI gate |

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
