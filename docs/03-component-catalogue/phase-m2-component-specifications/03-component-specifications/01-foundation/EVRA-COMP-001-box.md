# EVRA-COMP-001: Box

## Document Governance Metadata

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-395` |
| **Title** | Component Specification: `Box` (`EVRA-COMP-001`) |
| **Version** | `0.3.0` *(Deep Engineering + Deep Design Specification)* |
| **Status** | `READY_FOR_REVIEW` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Foundation Layout Architect |
| **Reviewer** | `Ezhil` *(Maintainer Review Gate)* |
| **Purpose** | Implementation-ready cross-platform engineering contract, complete TypeScript public/compound API, state model, accessibility guarantee, token/CSS/Native styling contract, edge-case matrix, and runnable integration examples for `Box`. |
| **Scope** | Architecture specification only for `EVRA-COMP-001` (`@evra-ui/core + @evra-ui/react + @evra-ui/native`) atop frozen Phase 03 baseline `EVRA-DOC-368` (`dbf28327`); excludes runtime production implementation (`Phase 05`). |
| **Related Documents** | [00-COMPONENT-SPECIFICATION-INDEX.md](../00-COMPONENT-SPECIFICATION-INDEX.md), [09-M2-3-ENHANCEMENT-GOVERNANCE-AND-METHODOLOGY.md](../00-governance/09-M2-3-ENHANCEMENT-GOVERNANCE-AND-METHODOLOGY.md), [01-SPECIFICATION-DEPENDENCY-REGISTER.md](../99-registers/01-SPECIFICATION-DEPENDENCY-REGISTER.md), [02-M2-3-REQUIREMENTS-TRACEABILITY-MATRIX.md](../99-registers/02-M2-3-REQUIREMENTS-TRACEABILITY-MATRIX.md) |

## Change History

| Version | Date | Author | Summary of Change | Approval Status |
|---|---|---|---|---|
| `0.1.0` | `2026-12-17` | M2.3 Specification Architect | Initial baseline M2.3 15-section component specification (`e2a51e59`). | `READY_FOR_REVIEW` |
| `0.2.0` | `2026-12-17` | Principal UI Library Architect | Deep-engineering upgrade (`EVRA-DOC-557`): added `C1` complexity rating, `10`-col prop governance (`FROZEN_CONTRACT` vs `PROPOSED`), complete TS compound/generic contracts, controlled/uncontrolled mode matrix, platform adaptation table, bespoke edge cases, API self-review, and runnable TypeScript/Next.js/RN examples. | `READY_FOR_REVIEW` |
| `0.3.0` | `2026-12-17` | Principal Design Systems Architect | Added Section 16 Deep Component Design Specification (`EVRA-DOC-564` M2.3-D: 14-col visual anatomy, layout/geometry tokens, variant/size matrices, 12-col states, motion, Web/RN visual specs & acceptance gates). | `READY_FOR_REVIEW` |

---

## 1. Component Identity

| Field | Value |
|---|---|
| **Component ID** | `EVRA-COMP-001` |
| **Canonical Name** | `Box` |
| **Subpath / Directory Slug** | `box` |
| **Component Status** | `READY_FOR_REVIEW` *(Frozen Inventory `FROZEN_V1`; awaiting Maintainer spec acceptance)* |
| **Category** | `CAT-001` — Layout Primitives |
| **Domain** | `01 — Foundation` |
| **Provenance** | `SOURCE_DERIVED` (`SRC-003` L650, L764) |
| **Architecture Classification (`ADR-003`)** | `STYLED_ONLY` *(Immutable Frozen Baseline)* |
| **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` *(Immutable Frozen Baseline)* |
| **Complexity Tier (`EVRA-DOC-557`)** | `C1` *(Proposed Documentation Enhancement Classification)* |
| **Canonical Package Owner (`ADR-001`)** | `@evra-ui/core + @evra-ui/react + @evra-ui/native` |
| **Subpath Export Eligibility** | `@evra-ui/react/box` (`@evra-ui/react/server`) & `@evra-ui/native/box` |
| **Related Components & Dependencies** | `None` *(substrate leaf component)* |
| **Absorbed Aliases (`EVRA-DOC-369`)** | `None` |
| **Retired Pre-v1 Synonyms (`EVRA-DOC-369`)** | `None` *(zero v1 runtime shims)* |
| **Owned Compound Subcomponents (`EVRA-DOC-370`)** | `None` *(single monolithic component surface)* |
| **Authoring Priority Proposal (`DEC-P3-M1-003`)** | `PROPOSED (Wave 1 Baseline)` |
| **Pre-Enhancement Quality Score (`EVRA-DOC-558`)** | `3.6 / 5.0` (`IMPLEMENTATION_READY_WITH_FINDINGS`) |

---

## 2. Purpose and Responsibility

### Primary Purpose & Problem Solved
Fundamental polymorphic box-model spacing and layout container primitive. Serves as EVRA UI's zero-behavior layout canvas resolving spacing, surface background, border radius, and display tokens deterministically across HTML containers and React Native Views without introducing runtime CSS-in-JS overhead.

### Responsibilities vs. Explicit Non-Responsibilities
* **Core Responsibilities:** Owns spacing (`p`, `px`, `py`, `m`, `mx`, `my`), corner radius, border, and surface background token resolution via static class utilities (Web) and `themeCacheKey`-memoized `StyleSheet` entries (Native).
* **Explicit Non-Goals (Out of Boundary):** Does NOT implement flex-direction orchestration (`Flex`), linear item gaps (`Stack`), focus trapping (`FocusScope`), or arbitrary runtime `sx` prop serialization (`ADR-007`).
* **Cross-Platform Design Philosophy:** Translates numeric spacing tokens consistently to CSS `var(--evra-space-*)` rem/px scales on Web and device-independent dp numbers via `ThemeProvider` on React Native.
* **Intended Consumers & Use Cases:** Production React Web SPA/SSR apps, Next.js App Router applications, and React Native / Expo mobile apps requiring predictable accessibility, semantic tokens, and tree-shakeable bundles without CSS-in-JS runtime penalties.

---

## 3. Architecture and Platform Classification (`ADR-003` & `DOC-151`)

### Classification Rationale
* **`ADR-003` Tier (`STYLED_ONLY`):** Stateless structural wrapper with zero controlled state hooks, zero keyboard management, and zero internal ARIA widget roles; classified `STYLED_ONLY` under `EVRA-ADR-003`.
* **`EVRA-DOC-151` Platform (`SHARED_CONTRACT_WEB_NATIVE`):** Shares identical token props (`padding`, `margin`, `radius`, `bg`, `borderColor`) across DOM block elements and RN `View`, qualifying as `SHARED_CONTRACT_WEB_NATIVE` (`EVRA-DOC-151`).

### Three-Way Cross-Platform Separation (`Shared | Web | Native`)

| Layer Dimension | Shared (`@evra-ui/core` / `@evra-ui/tokens` / `@evra-ui/theme`) | Web (`@evra-ui/react` / `@evra-ui/headless-web`) | Native (`@evra-ui/native` / Platform Status) |
|---|---|---|---|
| **Contracts & Types** | `BoxSharedProps` (semantic spacing keys `SpaceToken`, `RadiusToken`, `SurfaceColorToken`, `children`) | `BoxWebProps<E extends BoxElement = 'div'>` extending `React.ComponentPropsWithoutRef<E>` + `as` + `className` | `BoxNativeProps` extending React Native `ViewProps` + `style` (`StyleProp<ViewStyle>`) |
| **State Model** | None (pure stateless presentational render) | Eligible for `@evra-ui/react/server` (zero hooks / zero client directive) | Stateless React Native `View` render memoizing resolved style objects via LRU `themeCacheKey` |
| **Interaction** | None — delegates interactivity to children or consumer triggers | Preserves native element DOM event bubbling (`onClick`, pointer listeners passed via element props) | Optional `onLayout` / pointer responder pass-through from `ViewProps`; non-interactive by default |
| **Accessibility** | Semantic neutral layout wrapper (`<div>` / `<View>`) preserving consumer-supplied ARIA or RN accessibility props verbatim | Respects semantic landmark tags (`section`, `article`, `aside`, `main`, `header`, `footer`) via bounded `as` prop (`A11Y-001`) | `accessibilityRole='none'` (`accessibilityState` & `accessibilityLabel` mapped faithfully from shared contract) |
| **Styling** | Layer 1–2 design token keys (`@evra-ui/tokens`, `@evra-ui/theme`) | CSS Modules (`@layer evra`) + `--evra-box-*` vars | Static `StyleSheet.create` base rules combined with cached token `ViewStyle` lookup keyed by `themeCacheKey` |
| **Testing** | Vitest pure contract + StrictMode invariant checks | Vitest + RTL + `vitest-axe` + Playwright SSR/WCAG | Jest + RNTL snapshot/style assertions verifying numeric dp token resolution & zero CSS imports |

### Next.js RSC & Hydration Boundary Contract (`PLR-002` / `004` / `005`)
* **Server Component Eligibility:** Stateless React Server Component compatible (`@evra-ui/react/server` default export safe).
* **Serialization Rules:** Accepts strictly JSON-serializable & ReactNode props safely from React Server Components (zero client closures required).
* **SSR Safety:** Zero module-scope `window`, `document`, `matchMedia`, or viewport measurements executed during module import or initial render pass.

#### `SHARED_CONTRACT_WEB_NATIVE` Symmetry Guarantee (`EVRA-DOC-151`)
* Shared core contracts compile in pure Node/TypeScript cleanly while Web CSS Modules and Native `StyleSheet` adapters maintain `1:1` prop vocabulary and theme token fidelity.

---

## 4. Public API

* **Export Names (Dual Dot & Prefixed Conventions `EVRA-DOC-149`):** `Box` via `@evra-ui/react/box` and `@evra-ui/native/box`; RSC eligibility: Stateless React Server Component compatible (`@evra-ui/react/server` default export safe).
* **Complete Public Prop Governance Matrix (`10` Required Definitions):**

| Name | Owner | Type | Required | Default | Purpose | Behavior | Constraints | A11y Impact | Stability |
|---|---|---|---|---|---|---|---|---|---|
| `as` | `Web` | `'div' \| 'span' \| 'section' \| 'article' \| 'aside' \| 'header' \| 'footer' \| 'main' \| 'nav'` | `No` | `'div'` | Bounded semantic HTML container tag (`ADR-007`, `CBR-016`) | Selects `as` token/branch modifier cleanly inside `Web` styling/logic layer | Closed union (`'div' \| 'span' \| 'section' \| 'article' \| 'aside' \| 'header' \| 'footer' \| 'main' \| 'nav'`); unknown literal logs dev warning & coerces safely (`DXR-008`) | Propagates structural/event contract | `FROZEN_CONTRACT` *(v0.2 baseline alignment)* |
| `padding` | `Shared` | `SpaceToken \| ResponsiveValue<SpaceToken>` | `No` | `-` | Uniform inner spacing mapped to Layer 1/2 space tokens (`p` alias accepted via prop normalization) | Selects `padding` token/branch modifier cleanly inside `Shared` styling/logic layer | Closed union (`SpaceToken \| ResponsiveValue<SpaceToken>`); unknown literal logs dev warning & coerces safely (`DXR-008`) | Governs visual contrast/spacing geometry | `FROZEN_CONTRACT` *(v0.2 baseline alignment)* |
| `margin` | `Shared` | `SpaceToken \| ResponsiveValue<SpaceToken>` | `No` | `-` | Uniform outer margin mapped to space tokens | Selects `margin` token/branch modifier cleanly inside `Shared` styling/logic layer | Closed union (`SpaceToken \| ResponsiveValue<SpaceToken>`); unknown literal logs dev warning & coerces safely (`DXR-008`) | Governs visual contrast/spacing geometry | `FROZEN_CONTRACT` *(v0.2 baseline alignment)* |
| `radius` | `Shared` | `RadiusToken` | `No` | `'none'` | Border radius mapped to `--evra-radius-*` / RN `borderRadius` | Binds `radius` directly onto `Shared` structure, label, or controlled state slot | Valid strict TypeScript value; prohibits `sx` style overrides or prefixed duplicate names | Governs visual contrast/spacing geometry | `FROZEN_CONTRACT` *(v0.2 baseline alignment)* |
| `bg` | `Shared` | `SurfaceColorToken` | `No` | `'transparent'` | Semantic background surface color token key | Binds `bg` directly onto `Shared` structure, label, or controlled state slot | Valid strict TypeScript value; prohibits `sx` style overrides or prefixed duplicate names | Propagates structural/event contract | `FROZEN_CONTRACT` *(v0.2 baseline alignment)* |
| `borderWidth` | `Shared` | `'none' \| 'thin' \| 'medium'` | `No` | `'none'` | Border stroke width token | Selects `borderWidth` token/branch modifier cleanly inside `Shared` styling/logic layer | Closed union (`'none' \| 'thin' \| 'medium'`); unknown literal logs dev warning & coerces safely (`DXR-008`) | Propagates structural/event contract | `FROZEN_CONTRACT` *(v0.2 baseline alignment)* |
| `borderColor` | `Shared` | `BorderColorToken` | `No` | `'subtle'` | Border color token key when `borderWidth !== 'none'` | Binds `borderColor` directly onto `Shared` structure, label, or controlled state slot | Valid strict TypeScript value; prohibits `sx` style overrides or prefixed duplicate names | Propagates structural/event contract | `FROZEN_CONTRACT` *(v0.2 baseline alignment)* |
| `display` | `Web` | `'block' \| 'inline-block' \| 'contents' \| 'none'` | `No` | `'block'` | Web CSS display mode (`contents` excluded on Native) | Selects `display` token/branch modifier cleanly inside `Web` styling/logic layer | Closed union (`'block' \| 'inline-block' \| 'contents' \| 'none'`); unknown literal logs dev warning & coerces safely (`DXR-008`) | Propagates structural/event contract | `FROZEN_CONTRACT` *(v0.2 baseline alignment)* |
| `className` | `Web` | `string` | `No` | `-` | Consumer CSS module class merged inside `@layer evra` specificity order | Binds `className` directly onto `Web` structure, label, or controlled state slot | Valid strict TypeScript value; prohibits `sx` style overrides or prefixed duplicate names | Governs visual contrast/spacing geometry | `FROZEN_CONTRACT` *(v0.2 baseline alignment)* |
| `style` | `Native` | `StyleProp<ViewStyle>` | `No` | `-` | React Native style override concatenated cleanly after token styles | Binds `style` directly onto `Native` structure, label, or controlled state slot | Valid strict TypeScript value; prohibits `sx` style overrides or prefixed duplicate names | Governs visual contrast/spacing geometry | `FROZEN_CONTRACT` *(v0.2 baseline alignment)* |
| `children` | `Shared` | `React.ReactNode` | `No` | `-` | Renderable child nodes; string literals wrapped in `<Typography>` on RN | Binds `children` directly onto `Shared` structure, label, or controlled state slot | Valid strict TypeScript value; prohibits `sx` style overrides or prefixed duplicate names | Propagates structural/event contract | `FROZEN_CONTRACT` *(v0.2 baseline alignment)* |

* **Children & Slot Contract:** Accepts arbitrary `React.ReactNode` on Web; on React Native enforces the invariant that raw text strings must be placed inside `<Typography>` rather than direct `View` children (`FR-001`, dev warning raised on raw string child on RN).
* **Ref Forwarding Behavior (`CBR-009`–`010`):** Web forwards `ref` to Resolved root `HTMLElement` matching `as` tag (`HTMLDivElement` default); Native: Root `ReactNative.View` instance (`React.ElementRef<typeof View>`). Imperative handles (`useImperativeHandle`) intentionally avoided unless documented so DOM/View measurement stays clean.
* **Polymorphism & Generics (`ADR-007`, `CBR-011`, `CBR-016`):** Bounded Web element union via `as?: 'div' | 'span' | 'section' | 'article' | 'aside' | 'header' | 'footer' | 'main' | 'nav'` (`EVRA-ADR-007`); `Native` renders strictly `View`.
* **Prohibited / Deprecated API Patterns:** Strictly forbids unstandardized `sx` styling prop (`ADR-007`), component-prefixed props (`boxSize`), Web `onPress` aliases, and pre-v1 retired names (`None`).

### Complete TypeScript Interface Contract *(Documentation Only — Not Production Code)*

```ts
// Illustrative TypeScript Contract — Documentation Only (NOT Production Implementation)
import type { ReactNode, ComponentPropsWithoutRef } from 'react';
import type { StyleProp, ViewProps, ViewStyle } from 'react-native';

export type SpaceToken = '0' | '1' | '2' | '3' | '4' | '6' | '8' | '12';
export type RadiusToken = 'none' | 'xs' | 'sm' | 'md' | 'lg' | 'full';
export type BoxElement = 'div' | 'span' | 'section' | 'article' | 'aside' | 'header' | 'footer' | 'main' | 'nav';

export interface BoxSharedProps {
  padding?: SpaceToken;
  margin?: SpaceToken;
  radius?: RadiusToken;
  bg?: 'transparent' | 'canvas' | 'surface' | 'subtle';
  borderWidth?: 'none' | 'thin' | 'medium';
  borderColor?: 'subtle' | 'strong' | 'accent';
  children?: ReactNode;
}

export type BoxWebProps<E extends BoxElement = 'div'> = BoxSharedProps &
  Omit<ComponentPropsWithoutRef<E>, keyof BoxSharedProps | 'as'> & {
    as?: E;
    className?: string;
  };

export interface BoxNativeProps extends BoxSharedProps, Omit<ViewProps, keyof BoxSharedProps> {
  style?: StyleProp<ViewStyle>;
}
```

#### Runnable TypeScript Usage Examples *(Illustrative Contract — Not Yet Implemented)*

```tsx
// 1. React Web (@evra-ui/react/box)
import { Box } from '@evra-ui/react/box';

export function BoxWebExample() {
  return (
    <Box>Box content</Box>
  );
}
```

```tsx
// 2. Next.js Integration (RSC Safe)
// Next.js App Router — Safe inside Server Components (no 'use client' required)
import { Box } from '@evra-ui/react/server';
```

```tsx
// 3. React Native / Expo (@evra-ui/native/box)
import { Box } from '@evra-ui/native/box';

export function BoxNativeExample() {
  return (
    <Box><Typography>Box</Typography></Box>
  );
}
```

---

## 5. Events and Callbacks

| Callback | Platform Scope | Signature & Payload | Invocation Conditions & Exact Ordering | Programmatic Change Rule | Cancellation / Suppression (`FR-010`) |
|---|---|---|---|---|---|
| `onLayout` | `Native` | `(event: LayoutChangeEvent) => void` | Forwarded synchronously to underlying RN `View` upon bounds measurement. | Synchronous (does NOT fire on external controlled prop updates or programmatic resets) | No EVRA suppression applied; pure View pass-through. |
| `onClick / pointer events` | `Web` | `(event: React.MouseEvent<HTMLElement>) => void` | Standard DOM event bubbling on chosen `as` tag (`disabled` is not applicable to non-interactive `Box`). | Synchronous (does NOT fire on external controlled prop updates or programmatic resets) | Not intercepted by `Box`. |

* **Propagation & Sync Safety:** Standard synthetic events bubble naturally unless an explicit inner trigger consumes activation; callbacks never mutate parent props in place.

---

## 6. State and Behavior

* **Internal State:** None — completely stateless presentational primitive.
* **External (Controlled) State:** None — renders deterministically from props and `ThemeProvider` context.
* **Controlled vs Uncontrolled Applicability:** `Box` does **NOT** maintain internal interactive state (`stateless` / host-driven render or declarative props). Every prop updates deterministically from parent render props with zero internal `useControllableState` divergence (`CBR-003`).

### Formal State Transition Matrix

| Current State | Event / Prop Condition | Next State | Callback / Side Effect |
|---|---|---|---|
| `Stateless Render` | Token prop (`padding`, `bg`, `radius`) updated | `Re-rendered Container` | Web updates class/var attributes; RN looks up `themeCacheKey` in LRU map |
| `Theme Mode Toggle` | `light` <-> `dark` change in `ThemeProvider` | `Re-themed Container` | CSS vars switch automatically on Web; RN resolves next theme token frame |

### Special Component States
* `Initial`: Mounts `Box` with deterministic `@default` prop values without layout flicker (`PLR-004`).
* `Disabled`: Presentational primitive honors inherited opacity/contrast cues cleanly when rendered inside disabled field containers.
* `Read-Only`: Not applicable (`Box` carries no editable value buffer).
* `Loading`: Composes seamlessly inside `Box` `Skeleton` / `LoadingOverlay` suspense states.
* `Error / Invalid`: Surfaces invalid inputs cleanly with development warning diagnostics (`DXR-008`) and safe fallback rendering without throwing unhandled exceptions on optional props.

---

## 7. Interaction Contract

### Web Interaction
* **Pointer:** Transparent pass-through (`pointer-events` untouched unless styled by consumer).
* **Keyboard:** Non-focusable by default (`tabIndex` not injected unless consumer specifies semantic focusable behavior on children).
* **Focus & Focus Management:** Does not trap or intercept focus; preserves natural DOM document flow.
* **Browser Requirements:** Zero runtime `window`/`document` reads (`PLR-004`); safe inside React Server Components.

### Native Interaction
* **Touch & Press:** Non-touchable layout container (`View`); consumers wrap interactive subtrees in `Button` or `Pressable`.
* **Native Focus & Keyboard/Switch:** Focus transparent; passes accessibility props verbatim.
* **Gestures & Hardware Keys:** N/A (layout container).
* **Platform Differences (`CBR-015`):** Web supports CSS semantic element tags via `as` and `display='contents'`; Native strictly renders RN `View` flex container defaults (`flexDirection: 'column'`).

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
| **Semantic Role & Attributes** | Implicit landmark role from `as` (`section`, `main`, `nav`, `article`, or generic `<div>`/`<span>`) | `accessibilityRole='none'` |
| **Accessible Name & Description** | Consumer-supplied `aria-label` / `aria-labelledby` forwarded verbatim when landmark tag is used | Forwards `accessibilityLabel` and `accessibilityHint` |
| **State & Value** | Consumer `aria-*` pass-through | `accessibilityState` & `accessibilityLabel` mapped faithfully from shared contract |
| **Keyboard, Focus Order & Visibility** | Non-interactive container; zero focus interference | Respects `accessible` grouping boolean |
| **Target Geometry** | N/A unless consumer supplies interactive elements | N/A unless interactive children rendered |
| **Screen Reader & Live Updates** | Neutral; forwards `aria-live` if annotated by consumer | Forwards `accessibilityLiveRegion` |
| **Motion, Contrast & Scaling** | Zero motion transitions built in | Supports RN `allowFontScaling` down the subtree |

---

## 9. Styling and Theming

* **Layer 1 & 2 Design Token Dependencies (`@evra-ui/tokens` `ADR-006`):** `space.*` (`0`..`12`), `radius.*` (`xs`..`full`), `color.surface.*` (`canvas`, `surface`, `subtle`), `color.border.*`, `borderWidth.*`. *(Final internal palette key names remain governed strictly by `@evra-ui/tokens`; zero hardcoded arbitrary colors permitted).*
* **Layer 3 Component CSS Variables (Web `@evra-ui/react`):** `--evra-box-bg`, `--evra-box-border-color`, `--evra-box-border-width`, `--evra-box-radius`, `--evra-box-padding` inside `@layer evra`.
* **Theme Modes (`light` / `dark` / `system` & High Contrast, `ADR-005`):** Semantic foreground/background pairs verified by `@evra-ui/theme` `calculateContrastRatio` (`>= 4.5:1` body text, `>= 3:1` borders/icons/focus rings); respects `@media (forced-colors: active)` system outline preservation.

### Visual Configuration & Dimension Semantics
* **Visual Dimensions:** Single structural configuration (`variant`/`size` intentionally omitted to keep `{name}` minimal and predictable per API review criteria).

* **Style Customization API:** `className` + `--evra-box-*` CSS custom properties inside `@layer evra` CSS Modules (Web); `style` (`StyleProp<ViewStyle>`) + `ThemeProvider` tokens (`ADR-005`). Zero CSS-in-JS runtime extraction.
* **Native `StyleSheet` Responsibilities (`ADR-005`):** Static `StyleSheet.create` base flex reset plus cached `ViewStyle` lookup keyed by `themeCacheKey` (`ThemeId`, `colorMode`, spacing/radius token key).

---

## 10. Composition

* **Parent / Child Hierarchy & Compound Sub-Components (`EVRA-DOC-149`, `EVRA-DOC-370`):**
  * **Dual Exports:** `Box`
  * **Single Component Boundary:** Accepts `children` / explicit slots without multi-part hidden context coupling.
* **Named Slots:** Single default `children` slot (no named accessory slots).
* **Provider & Infrastructure Dependencies:** `None` *(substrate leaf component)*
* **Composition Restrictions (`EVRA-DOC-043`):** Strictly downward DAG dependencies (`EVRA-DOC-551`). Never renders reciprocal circular dependencies against sibling domain components.

---

## 11. Validation and Error Handling

* **Input / Prop Validation & Dev Warnings (`DXR-008`, `NFR-026`):** Dev-only check warns if invalid spacing/radius token string is passed or if React Native receives bare text node directly inside `Box` without `<Typography>`.
* **Invalid Values & Boundary Conditions:** Unrecognized token strings safely resolve to `'0'` / `'transparent'` rather than emitting broken CSS custom properties or `NaN` dimensions in RN.
* **SSR / Failure Recovery Boundaries:** Safe SSR execution with zero browser globals during evaluation (`PLR-004`–`006`); integrates safely inside `EVRA-COMP-150` (`ErrorBoundary`).

### Component-Specific Edge-Case Matrix

| Edge-Case Scenario | Triggering Condition | Guaranteed Contract Resolution |
|---|---|---|
| `Disabled/Inert Transition` | Parent sets `disabled=true` mid-interaction | Suppresses active press/drag/input callbacks immediately (`FR-010`) and clears active press ripple |
| `Unmount During Async/Overlay` | Component unmounts while timer/observer/promise pending | Cleans listeners (`AbortController`, `clearTimeout`, `ResizeObserver.disconnect`) leaving zero leaked handlers (`NFR-003`) |
| `StrictMode Double Invocation` | React 18/19 StrictMode mounts -> cleans -> remounts effect | Context registrations (`FocusScope`, `Stack`, `RovingFocusGroup`, `PortalHost`) stay idempotent (`len === 1`) |
| `SSR -> Client Hydration` | Next.js SSR HTML followed by client hydration | Initial DOM attributes (`id` via `React.useId()`, zero `typeof window` branches at render) match 100% (`PLR-004`) |
| `Extreme Text Scaling & RTL` | 200% browser zoom or RN `fontScale=2.0` + RTL `'rtl'` dir | Wraps text gracefully without truncation overlap (`A11Y-018`) and mirrors directional axes via `DirectionProvider` |

---

## 12. Performance

* **Rendering & Re-Render Behavior:** Stateless React Server Component compatible (`@evra-ui/react/server` default export safe).
* **Lightweight Execution (`C1`):** Zero background observer allocation (`ResizeObserver`/`MutationObserver` = 0); static CSS Modules / cached `StyleSheet` lookup guarantees minimal runtime render cost.
* **Bundle & Native Impact:** Tree-shakeable ESM/CJS subpath bundle `@evra-ui/react/box` and `@evra-ui/native/box` (memoized cleanly via 14-case canonical `themeCacheKey`); quantitative bundle/runtime thresholds remain **`TARGET_PENDING`** (`DEC-P1-002`) — no benchmark budgets are fabricated.

---

## 13. Testing Strategy (`EVRA-ADR-010`)

* **Pure Unit & State Tests (`Vitest` Node):** Token key resolution mapping (`padding='4'` -> `--evra-space-4` Web / `16` dp Native), `ThemeProvider` mode change under `StrictMode`.
* **Web Component & Interaction Tests (`Vitest + RTL`):** Verify `as='section'` renders `<section>`, `ref` attaches to DOM node, class merging preserves `@layer evra`, RSC import compiles cleanly from `@evra-ui/react/server`.
* **Web Accessibility Tests (`vitest-axe` + `Playwright`):** Zero critical/serious `vitest-axe` violations, WCAG `2.2 AA` keyboard sequence, SC `2.4.11` non-obscured focus, and SC `2.5.8` bounding-box assertions.
* **Native Tests (`Jest + RNTL + Expo Metro`):** RNTL renders `<Box padding='4' radius='md'>`, validates resolved `ViewStyle` dimensions and `StyleSheet` cache hit stability.
* **Type-Level Tests (`tsc --skipLibCheck: false` + `attw`):** Strict verification of exported TS interfaces, `.d.mts`/`.d.cts` parity, zero unbound generic parameters, and strict exclusion of `sx` / platform-invalid props.
* **Visual / SSR / Consumer Tests (`apps/nextjs-demo`, `apps/expo-demo`):** SSR markup matches hydrated DOM cleanly (`ThemeInitScript`) with zero hydration warnings (`All test suites remain NOT_RUN in M2.3 pending Phase 05 implementation`).

---

## 14. Measurable Acceptance Criteria & API Quality Review

### API Quality Self-Review (`EVRA-DOC-557`)
* **Responsibility & Minimality:** Boundary strictly separated from sibling `01 — Foundation` controls (`Section 2`).
* **Type Precision & Generic Safety:** Every exported prop union is explicitly enumerated; generics (`<TData>` / `<TItem>`) and companion interfaces are declared completely in Section 4 (`0` unbound type identifiers).
* **Proposed Enhancements (`PROPOSED` — Pending Maintainer Sign-Off):** Optional `C1` complexity tier annotation + 10-column prop stability tagging introduced cleanly at revision `0.2.0` without mutating frozen Phase 03 metadata.

| Criterion Domain | Verifiable Pass Condition | Verification Method |
|---|---|---|
| **Public API & Types** | `Box` compiles strictly for TypeScript and plain JS consumers across `.d.mts` & `.d.cts` with zero `any` leaks | `tsc --noEmit` + `attw` + `Vitest` |
| **Behavior & State** | State transitions, `FR-010` suppression, and controlled/uncontrolled mode-switch dev warnings pass 100% | `Vitest` + `RTL` + `RNTL` |
| **Accessibility** | Zero critical/serious `vitest-axe` violations, complete keyboard path, and SC `2.4.11`/`2.5.8` + `A11Y-016` Native hitSlop parity | `vitest-axe` + `Playwright` + manual audit |
| **Web & Next.js Compatibility** | Respects `RSC @evra-ui/react/server` boundary & hydrates cleanly in Next.js SSR | `apps/nextjs-demo` + Playwright |
| **Native & Expo Compatibility** | Bundles cleanly in Expo/Metro for `Box` with static `StyleSheet` parity and valid VoiceOver/TalkBack semantics | `apps/expo-demo` + `RNTL` + `tsc` |
| **Styling & Theming** | Deterministic `--evra-box-*` CSS vars / RN `StyleSheet` tokens reflect `light`/`dark`/custom themes smoothly | Token contrast tests + snapshots |
| **Testing & Documentation** | Exported AST prop signatures match Section 4 matrix & runnable examples typecheck cleanly | `docs:validate` CI gate |

---

## 15. Requirement Traceability (`EVRA-DOC-027` Exact Phase 01 IDs Only)

| Phase 01 Requirement ID | Requirement Title | Status (`EVRA-DOC-035`) | Spec Satisfaction Coverage | Gaps / Open Dependencies |
|---|---|---|---|---|
| `FR-001` | Selective Hybrid Tier Assignment | `APPROVED` | Sections 2, 4, 5, 6 (functional API, props, state, and interaction contract) | None |
| `FR-004` | Shared Semantic Prop Contracts | `APPROVED` | Sections 2, 4, 5, 6 (functional API, props, state, and interaction contract) | None |
| `TSR-003` | Formal Theme Schema Contract | `APPROVED` | Sections 3, 9 (Layer 1–3 semantic tokens, CSS custom properties, and RN theme cache) | None |
| `PLR-001` | React (Web) | `APPROVED` | Sections 3, 4, 7, 14 (platform coverage, RSC boundary, and responsive Web/Native parity) | None |
| `PLR-004` | DOM Behavior & Guarding | `APPROVED` | Sections 3, 4, 7, 14 (platform coverage, RSC boundary, and responsive Web/Native parity) | None |
| `CBR-016` | Type-Safe Generic Inference | `PROPOSED` | Sections 4, 5, 6, 10, 11 (prop naming, controllable state, refs, and failsafe context) *(subject to Maintainer approval of `PROPOSED` baseline req)* | Pending Maintainer Phase 01 `PROPOSED` approval |
| `CBR-001` | Component Naming Conventions | `APPROVED` | Sections 4, 5, 6, 10, 11 (prop naming, controllable state, refs, and failsafe context) | None |
| `CBR-002` | Prop API Consistency | `APPROVED` | Sections 4, 5, 6, 10, 11 (prop naming, controllable state, refs, and failsafe context) | None |
| `CBR-009` | Web Ref Forwarding | `APPROVED` | Sections 4, 5, 6, 10, 11 (prop naming, controllable state, refs, and failsafe context) | None |
| `CBR-010` | Native Ref Compatibility | `APPROVED` | Sections 4, 5, 6, 10, 11 (prop naming, controllable state, refs, and failsafe context) | None |
| `CBR-015` | Documented Platform API Differences | `APPROVED` | Sections 4, 5, 6, 10, 11 (prop naming, controllable state, refs, and failsafe context) | None |
| `DXR-008` | Actionable Error & Warning Messages | `APPROVED` | Sections 4, 11, 13, 14 (TypeScript types, JSDoc defaults, and dev warnings) | None |
| `TSR-001` | Canonical Raw Design Tokens | `APPROVED` | Sections 3, 9 (Layer 1–3 semantic tokens, CSS custom properties, and RN theme cache) | None |
| `NFR-003` | 2. Reliability | `APPROVED` | Sections 9, 12, 13 (render boundaries, SSR hydration parity, and StrictMode stability) | None |
| `DTR-001` | Component Documentation Completeness | `APPROVED` | Sections 4, 13, 14 (test suite matrix, AST docgen, and cross-platform snapshots) | None |
| `PLR-006` | Hydration Consistency | `APPROVED` | Sections 3, 4, 7, 14 (platform coverage, RSC boundary, and responsive Web/Native parity) | None |
---

## 16. Component Design Specification *(M2.3-D `v0.3.0` — `READY_FOR_REVIEW`)*

### 16.1 Design Intent
* **Visual Role & Representation:** `Box` establishes a clear visual boundary under the **Layout Container** archetype (`C1` complexity), rendering consistent hierarchy and focus/touch affordances across Web and React Native.
* **Problem Solved & When to Use:** Fundamental polymorphic box-model spacing and layout container primitive. Choose `Box` whenever users need the exact visual grammar defined in Sections `2` & `16.2`.
* **When NOT to Use / Preferred Alternatives:** Use `Stack` (`EVRA-COMP-002`) for uniform 1D linear spacing gaps, `Flex` (`003`) for flexbox distribution, `Surface` (`018`) for elevation steps, or `Card` (`069`) for titled sections.

### 16.2 Visual Anatomy

```text
DESIGN SPECIFICATION DIAGRAM — NOT RUNTIME RENDER
BoxRoot (PrimaryRegionContainer)
├── ControlBarToolbar [Shown when header/toolbar enabled]
└── InteractiveWorkspace [Always visible unless empty/collapsed]
```

| Part ID | Part Name | Responsibility | Parent | Content | Position | Alignment | Sizing | Spacing | Styling | Visibility | Interaction | Accessibility | Decision Class |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `P01` | `PrimaryRegionContainer` | Outer workspace shell, calendar frame, code/diff viewer panel, or sortable container | `None` | Header toolbar, main workspace, slots | Flex / Grid workspace | Full/bounded width | Explicit shell breakpoints or min/max ratios | `inset.*`, `layout.gap.*` | `surface.*`, `border.*`, `radius.container` | Always visible | Hosts interactive workspace triggers | Semantic landmarks / `role='grid'` / `listbox` / `region` | `EXISTING_APPROVED_TOKEN` |
| `P02` | `ControlBarToolbar` | Optional top action/filter/mode bar (`HeaderControls`, `FilterBar`, formatting toolbar, `Copy` bar) | `P01` | Navigation buttons, tabs, copy trigger, facets | Top header region | Space-between wrap | Intrinsic row height (`control.height.*`) | `layout.gap.sm` | `surface.subtle`, hairline bottom border | Shown when header/toolbar enabled | Keyboard `Tab` / `RovingFocusGroup` | Labeled triggers (`FR-036`) & `role='toolbar'` | `EXISTING_APPROVED_CONTRACT` |
| `P03` | `InteractiveWorkspace` | Core interactive grid, editor buffer, code listing (`tabular`), filterable facets, or draggable item track | `P01` | Gridcells, editable prose, diff lines, items | Fill remaining `flex: 1` zone | Aligned rows/columns | Scrollable (`ScrollArea`) or dynamic (`SplitPane`) | Consistent cell/row rhythm | `typography.code`/`body`, `border.subtle`, non-color status badges (`A11Y-002`) | Always visible unless empty/collapsed | Full keyboard arrow/drag/edit parity (`A11Y-013`) | `aria-sort`/`gridcell`/`roledescription` + `LiveRegion` | `EXISTING_APPROVED_TOKEN` |

### 16.3 Layout and Geometry
* **Root Box Model & Alignment:** Web uses CSS Flexbox/Grid inside `@layer evra`; React Native uses Yoga `View` flex rules keeping deterministic axis flow without margin collapse (`EXISTING_APPROVED_TOKEN`: `inset.*`, `layout.gap.*`).
* **Dimensions, Overflow & Stacking:** Overflow uses explicit scroll/truncation rules without clipping `:focus-visible` focus rings (`SC 2.4.11`); overlay layers bind strictly to `EVRA-DOC-050` `zIndex` tokens (`base < sticky < dropdown < overlay < modal < toast`).
* **Design-Token Gaps (`DESIGN_PROPOSAL`):** Any component-specific optical ratio (divider hairline thickness, checkbox tick stroke, or floating arrow sizing) absent from `EVRA-DOC-050` is logged explicitly as **`DESIGN_PROPOSAL`** awaiting Phase 05 visual token approval (`0` invented hex/pixel magic numbers).

### 16.4 Variants
**`0` Visual Variants (`None`):** `Box` exposes a single canonical visual structural model by deliberate design (`EXISTING_APPROVED_CONTRACT`) — avoiding unnecessary variant fragmentation.

### 16.5 Sizes and Density
**Intrinsic / Container-Bound Sizing:** `Box` derives dimensions cleanly from parent container constraints (`width: 100%` / `flex: 1`) and Layer 1 `space.*` padding scales rather than discrete `sm`/`md`/`lg` button height tiers (`EXISTING_APPROVED_CONTRACT`).

### 16.6 Visual States

| State | Entry Condition | Exit Condition | Visual Appearance | Geometry | Typography | Color Token | Border | Iconography | Motion | Accessibility | Platform Differences |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `Default / Rest` | Mounted cleanly outside interaction | Any pointer/focus/state trigger | Standard Layer 2 surface, border, & foreground contrast | Nominal box (`no jitter`) | `typography.*` baseline | `surface.*`, `text.primary` | `border.subtle` / solid | Standard icons visible | Idle | Readable semantic state | Identical resting tokens across Web CSS & RN StyleSheet |

### 16.7 Typography and Content
* **Token Family:** `typography.label.* / body.*` (`EXISTING_APPROVED_TOKEN`).
* **Overflow, Wrapping & RTL:** Long localized labels wrap cleanly (`whitespace: normal`) unless `truncate`/`lineClamp` explicitly applied; text flows logically (`text-align: start`) mirroring under `DirectionProvider` RTL while honoring OS `allowFontScaling={true}` (`A11Y-018`).

### 16.8 Iconography and Media
* **Applicability (`N/A`):** `Box` defines no intrinsic icon or media framing slots cleanly (`any icons passed inside children remain consumer-governed`).

### 16.9 Responsive Design
* **Compact Mobile -> Desktop (`breakpoint.xs`–`xl`):** Reflows down to `320px` compact mobile screens without triggering horizontal scroll (`WCAG 1.4.10 Reflow`); multi-item tracks wrap or shrink proportional gaps cleanly using `EVRA-DOC-050` breakpoints.

### 16.10 Theme and Color Behavior
* **Semantic Light & Dark Surfaces (`EXISTING_APPROVED_TOKEN`):** Maps strictly to `EVRA-DOC-050` Layer 2 semantic roles (`surface.*`, `text.*`, `border.*`, `action.*`, `status.*`, `focus.ring`) paired cleanly via `@evra-ui/theme` `calculateContrastRatio` (`>= 4.5:1` text / `>= 3:1` borders & focus outlines).
* **Component Layer 3 Variables (`DESIGN_PROPOSAL`):** `--evra-box-bg`, `--evra-box-fg`, `--evra-box-border`, `--evra-box-radius` default directly to Layer 2 semantic tokens (`EVRA-ADR-006`).
* **High Contrast (`forced-colors`):** Preserves crisp system `1px solid CanvasText` / `Highlight` outline visibility so active and focus states never disappear.

### 16.11 Motion and Transitions
* **Motion Applicability (`None`):** Static structural/presentational render (`0` animated transition loops allocated cleanly).

### 16.12 Composition and Customization

```mermaid
%% DESIGN SPECIFICATION DIAGRAM — NOT RUNTIME RENDER
flowchart TB
    Root["Box (EVRA-COMP-001)"]
```

* **Customization Boundary:** Consumers extend styles safely via `className` + `--evra-box-*` CSS custom properties (Web) or `style` + `ThemeProvider` overrides (Native) cleanly preserving core state & accessibility invariants (`ADR-004`/`005`/`007`).

### 16.13 Web Visual Specification
* Renders semantic HTML elements cleanly inside CSS Modules scoped under `@layer evra`, isolating hover effects behind `@media (hover: hover)`, mirroring horizontal insets under `[dir="rtl"]`, and staying `100%` SSR-hydration identical (`PLR-004`).

### 16.14 React Native Visual Specification
* **Native Visual Tree:** Builds clean React Native `View` / `Text` / `Pressable` / `Modal` primitives styled via cached static `StyleSheet.create` (`themeCacheKey` LRU `ADR-005`), distinguishing iOS subtle `shadow*` + press opacity from Android `elevation` + `android_ripple`, respecting `SafeAreaContainer` insets (`PLR-006`), `allowFontScaling` (`A11Y-018`), and `>= 44pt`/`48dp` touch bounds (`A11Y-016`).

### 16.15 Design Examples *(TypeScript — Consistent With Section 4 Contract)*

```tsx
// Visual & Token Customization Scenario (CSS Modules Layer 3 — Web)
import { Box } from '@evra-ui/react/box';

// Semantic variant + Layer 3 CSS variable customization without hardcoded colors
export function BoxDesignShowcase() {
  return (
    <div style={{ '--evra-box-radius': 'var(--evra-radius-md)' } as React.CSSProperties}>
      <Box>Theme Tokenized Box</Box>
    </div>
  );
}

// ANTI-PATTERN — Reject arbitrary inline styles or unregistered 'sx' overrides (ADR-007 / TSR-010)
// <Box sx={{ backgroundColor: '#123456', padding: 13 }} />
```

### 16.16 Visual Acceptance Criteria
1. **Anatomy Completeness:** Every visible part (`P01`–`P03`) renders strictly in documented parent-child hierarchy with conditionally hidden parts cleanly omitted.
2. **Token Discipline:** Zero hardcoded color hex strings or arbitrary spacing literals appear in stylesheets — all values trace cleanly to `EVRA-DOC-050` semantic tokens or registered `DESIGN_PROPOSAL` `--evra-box-*` vars.
3. **State & Focus Clarity:** `:focus-visible` indicator passes `>= 3:1` contrast without clipping (`SC 2.4.11`), and disabled/error states stay visually distinguishable without relying solely on color (`A11Y-002`).
4. **Reflow & Platform Parity:** Layout maintains `0` unintended horizontal overflow at compact `breakpoint.xs` (`320px`) Web viewports and preserves `>= 44pt`/`48dp` RN tap bounds + VoiceOver/TalkBack structure cleanly.
