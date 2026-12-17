# EVRA-COMP-001: Box

## Document Governance Metadata

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-395` |
| **Title** | Component Specification: `Box` (`EVRA-COMP-001`) |
| **Version** | `0.1.0` |
| **Status** | `READY_FOR_REVIEW` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Foundation Layout Architect |
| **Reviewer** | `Ezhil` *(Maintainer Review Gate)* |
| **Purpose** | Formal cross-platform engineering contract, TypeScript API, state machine, accessibility standard, token styling, and verification gates for `Box`. |
| **Scope** | Architecture specification only for `EVRA-COMP-001` (`@evra-ui/core + @evra-ui/react + @evra-ui/native`) atop frozen baseline `EVRA-DOC-368`; excludes runtime source implementation. |
| **Related Documents** | [00-COMPONENT-SPECIFICATION-INDEX.md](../00-COMPONENT-SPECIFICATION-INDEX.md), [01-SPECIFICATION-DEPENDENCY-REGISTER.md](../99-registers/01-SPECIFICATION-DEPENDENCY-REGISTER.md), [02-M2-3-REQUIREMENTS-TRACEABILITY-MATRIX.md](../99-registers/02-M2-3-REQUIREMENTS-TRACEABILITY-MATRIX.md), [04-M2-2-5-FINAL-CANONICAL-COMPONENT-REGISTRY.md](../../02-component-inventory/05-frozen-inventory-baseline/04-M2-2-5-FINAL-CANONICAL-COMPONENT-REGISTRY.md) |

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
| **Architecture Classification (`ADR-003`)** | `STYLED_ONLY` |
| **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| **Canonical Package Owner (`ADR-001`)** | `@evra-ui/core + @evra-ui/react + @evra-ui/native` |
| **Subpath Export Eligibility** | `@evra-ui/react/box` (`@evra-ui/react/server`) & `@evra-ui/native/box` |
| **Related Components & Dependencies** | `None` *(substrate leaf component)* |
| **Absorbed Aliases (`EVRA-DOC-369`)** | `None` |
| **Retired Pre-v1 Synonyms (`EVRA-DOC-369`)** | `None` *(zero v1 runtime shims)* |
| **Owned Compound Subcomponents (`EVRA-DOC-370`)** | `None` *(no frozen M2.2.5 parent-owned subcomponent entries in `EVRA-DOC-370`)* |
| **Authoring Priority Proposal (`DEC-P3-M1-003`)** | `PROPOSED (Wave 1 Baseline)` |

---

## 2. Purpose and Responsibility

### Primary Purpose
Fundamental polymorphic box-model spacing and layout container primitive. Serves as EVRA UI's zero-behavior layout canvas resolving spacing, surface background, border radius, and display tokens deterministically across HTML containers and React Native Views without introducing runtime CSS-in-JS overhead.

### Architectural Boundaries & Invariants
* **Ownership Boundary:** Owns spacing (`p`, `px`, `py`, `m`, `mx`, `my`), corner radius, border, and surface background token resolution via static class utilities (Web) and `themeCacheKey`-memoized `StyleSheet` entries (Native).
* **Explicit Non-Goals:** Does NOT implement flex-direction orchestration (`Flex`), linear item gaps (`Stack`), focus trapping (`FocusScope`), or arbitrary runtime `sx` prop serialization (`ADR-007`).
* **Cross-Platform Fidelity:** Translates numeric spacing tokens consistently to CSS `var(--evra-space-*)` rem/px scales on Web and device-independent dp numbers via `ThemeProvider` on React Native.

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
| **Accessibility** | Semantic neutral layout wrapper (`<div>` / `<View>`) preserving consumer-supplied ARIA or RN accessibility props verbatim | Respects semantic landmark tags (`section`, `article`, `aside`, `main`, `header`, `footer`) via bounded `as` prop (`A11Y-001`) | Passes `accessible`, `accessibilityRole`, `accessibilityLabel`, and `importantForAccessibility` directly to `View` |
| **Styling** | Semantic token roles (`@evra-ui/tokens`, `@evra-ui/theme`) | CSS Modules (`@layer evra`) + `--evra-box-*` vars | Static `StyleSheet.create` base rules combined with cached token `ViewStyle` lookup keyed by `themeCacheKey` |
| **Testing** | Vitest pure contract + StrictMode invariant checks | Vitest + RTL + `vitest-axe` + Playwright SSR/WCAG | Jest + RNTL snapshot/style assertions verifying numeric dp token resolution & zero CSS imports |

---

## 4. Public API

* **Export Names:** Named `Box` (`@evra-ui/react/box`, `@evra-ui/native/box`), compound members: None (single component surface); RSC entry: Stateless React Server Component compatible (`@evra-ui/react/server` default export safe).
* **Required vs. Optional Props & `@default` Contracts:**

| Prop | Owner (`Shared`/`Web`/`Native`) | Type | Required | Default | Description |
|---|---|---|---|---|---|
| `as` | `Web` | `'div' \| 'span' \| 'section' \| 'article' \| 'aside' \| 'header' \| 'footer' \| 'main' \| 'nav'` | `No` | `'div'` | Bounded semantic HTML container tag (`ADR-007`, `CBR-016`) |
| `padding` | `Shared` | `SpaceToken \| ResponsiveValue<SpaceToken>` | `No` | `-` | Uniform inner spacing mapped to Layer 1/2 space tokens (`p` alias accepted via prop normalization) |
| `margin` | `Shared` | `SpaceToken \| ResponsiveValue<SpaceToken>` | `No` | `-` | Uniform outer margin mapped to space tokens |
| `radius` | `Shared` | `RadiusToken` | `No` | `'none'` | Border radius mapped to `--evra-radius-*` / RN `borderRadius` |
| `bg` | `Shared` | `SurfaceColorToken` | `No` | `'transparent'` | Semantic background surface color token key |
| `borderWidth` | `Shared` | `'none' \| 'thin' \| 'medium'` | `No` | `'none'` | Border stroke width token |
| `borderColor` | `Shared` | `BorderColorToken` | `No` | `'subtle'` | Border color token key when `borderWidth !== 'none'` |
| `display` | `Web` | `'block' \| 'inline-block' \| 'contents' \| 'none'` | `No` | `'block'` | Web CSS display mode (`contents` excluded on Native) |
| `className` | `Web` | `string` | `No` | `-` | Consumer CSS module class merged inside `@layer evra` specificity order |
| `style` | `Native` | `StyleProp<ViewStyle>` | `No` | `-` | React Native style override concatenated cleanly after token styles |
| `children` | `Shared` | `React.ReactNode` | `No` | `-` | Renderable child nodes; string literals wrapped in `<Typography>` on RN |

* **Children Contract:** Accepts arbitrary `React.ReactNode` on Web; on React Native enforces the invariant that raw text strings must be placed inside `<Typography>` rather than direct `View` children (`FR-001`, dev warning raised on raw string child on RN).
* **Ref Forwarding Behavior (`CBR-009`–`010`):** Web forwards `ref` to Resolved root `HTMLElement` matching `as` tag (`HTMLDivElement` default); Native: Root `ReactNative.View` instance (`React.ElementRef<typeof View>`).
* **Polymorphism & Generics (`ADR-007`, `CBR-011`, `CBR-016`):** Bounded Web element union via `as?: 'div' | 'span' | 'section' | 'article' | 'aside' | 'header' | 'footer' | 'main' | 'nav'` (`EVRA-ADR-007`); `Native` renders strictly `View`.
* **Prohibited / Deprecated API Patterns:** Strictly prohibits unstandardized `sx` styling prop (`ADR-007`), component-prefixed props (`boxSize`), Web `onPress` aliases, and pre-v1 retired names (`None`).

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

---

## 5. Events and Callbacks

| Callback | Platform Scope | Signature & Payload | Invocation Conditions & Ordering | Cancellation / Suppression (`FR-010`) |
|---|---|---|---|---|
| `onLayout` | `Native` | `(event: LayoutChangeEvent) => void` | Forwarded synchronously to underlying RN `View` upon bounds measurement. | No EVRA suppression applied; pure View pass-through. |
| `onClick / pointer events` | `Web` | `(event: React.MouseEvent<HTMLElement>) => void` | Standard DOM event bubbling on chosen `as` tag (`disabled` is not applicable to non-interactive `Box`). | Not intercepted by `Box`. |

---

## 6. State and Behavior

* **Internal State:** None — completely stateless presentational primitive.
* **External (Controlled) State:** None — renders deterministically from props and `ThemeProvider` context.
* **Controlled vs. Uncontrolled Transitions & Mode-Switch Dev Guard (`FR-007`–`008`, `CBR-003`, `CBR-006`):**

| Current State | Event / Prop Condition | Next State | Callback / Side Effect |
|---|---|---|---|
| `Stateless Render` | Token prop (`padding`, `bg`, `radius`) updated | `Re-rendered Container` | Web updates class/var attributes; RN looks up `themeCacheKey` in LRU map |
| `Theme Mode Toggle` | `light` <-> `dark` change in `ThemeProvider` | `Re-themed Container` | CSS vars switch automatically on Web; RN resolves next theme token frame |

* **Matrix of Special Component States:**
  * `Initial`: Renders neutral container with `padding` / `bg` / `radius` defaults without allocating visual elevation.
  * `Disabled`: N/A — layout primitive is non-interactive (`Button` / inputs own `disabled` semantics).
  * `Read-Only`: N/A.
  * `Loading`: N/A.
  * `Error / Invalid`: Unknown token keys warn in development and safely fall back to `'0'` / `'transparent'` without throwing.
  * `Empty / Edge Cases`: Nested `Box` components compose linearly without margin collapse hacks or context leaks; SSR renders identically to hydrated HTML.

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

* **Target Standard (`DEC-P1-001`):** Web `WCAG 2.2 Level AA` + `WAI-ARIA 1.2 APG` | Native `React Native Accessibility API` (VoiceOver iOS + TalkBack Android). *(EVRA UI supplies accessible component defaults; final application conformance remains consumer-verified.)*

| Accessibility Dimension | Web Specification | Native Specification |
|---|---|---|
| **Semantic Role & Attributes** | Implicit landmark role from `as` (`section`, `main`, `nav`, `article`, or generic `<div>`/`<span>`) | Mirrors optional `accessibilityRole` (`'none'`/`'summary'`/landmark pass-through) |
| **Accessible Name & Description** | Consumer-supplied `aria-label` / `aria-labelledby` forwarded verbatim when landmark tag is used | Forwards `accessibilityLabel` and `accessibilityHint` |
| **State & Value** | Consumer `aria-*` pass-through | Forwards `accessibilityState` |
| **Keyboard, Focus Order & Visibility** | Non-interactive container; zero focus interference | Respects `accessible` grouping boolean |
| **Target Geometry** | N/A unless consumer supplies interactive elements | N/A unless interactive children rendered |
| **Screen Reader & Live Updates** | Neutral; forwards `aria-live` if annotated by consumer | Forwards `accessibilityLiveRegion` |
| **Motion, Contrast & Scaling** | Zero motion transitions built in | Supports RN `allowFontScaling` down the subtree |

---

## 9. Styling and Theming

* **Layer 1 & 2 Design Token Dependencies (`@evra-ui/tokens` `ADR-006`):** `space.*` (`0`..`12`), `radius.*` (`xs`..`full`), `color.surface.*` (`canvas`, `surface`, `subtle`), `color.border.*`, `borderWidth.*`.
* **Layer 3 Component CSS Variables (Web `@evra-ui/react`):** `--evra-box-bg`, `--evra-box-border-color`, `--evra-box-border-width`, `--evra-box-radius`, `--evra-box-padding` inside `@layer evra`.
* **Theme Modes (`light` / `dark` / `system`, `ADR-005`):** Semantic light/dark token pairs validated by `@evra-ui/theme` `calculateContrastRatio` (`>= 4.5:1` text, `>= 3:1` UI borders/focus rings) synchronized with pre-hydration SSR attribute resolution.
* **Variants, Sizes, Density & Slots:** Variants: surface polarity via `bg` (`transparent`, `canvas`, `surface`, `subtle`); Borders: `none`, `thin` (`1px`), `medium` (`2px`); Radii: `none`..`full`; zero density tiers.
* **Style Customization API:** `className` + `--evra-box-*` CSS custom properties inside `@layer evra` CSS Modules (Web); `style` (`StyleProp<ViewStyle>`) + `ThemeProvider` token overrides (`ADR-005` — zero runtime CSS-in-JS or `sx`)
* **Native `StyleSheet` Responsibilities (`ADR-005`):** Static `StyleSheet.create` base flex reset plus cached `ViewStyle` lookup keyed by `themeCacheKey` (`ThemeId`, `colorMode`, spacing/radius token key).

---

## 10. Composition

* **Parent / Child & Compound Sub-Components:**
  * None — standalone primitive accepting `children` / named slots without compound context split.
* **Named Slots:** Single default `children` slot (no named accessory slots).
* **Provider & Infrastructure Dependencies:** `None` *(substrate leaf component)*
* **Composition Restrictions (`EVRA-DOC-043`):** Strictly downward DAG composition; circular nesting with peer containers is disallowed and detached subparts throw contextual development errors (`CBR-012`).

---

## 11. Validation and Error Handling

* **Input / Prop Validation & Dev Warnings (`DXR-008`, `NFR-026`):** Dev-only check warns if invalid spacing/radius token string is passed or if React Native receives bare text node directly inside `Box` without `<Typography>`.
* **Invalid Values & Boundary Conditions:** Unrecognized token strings safely resolve to `'0'` / `'transparent'` rather than emitting broken CSS custom properties or `NaN` dimensions in RN.
* **SSR / Failure Recovery Boundaries:** Zero module-scope `window`, `document`, or `matchMedia` dereferences during SSR (`PLR-004`–`006`); compatible with parent `EVRA-COMP-150` (`ErrorBoundary`) isolation.

---

## 12. Performance

* **Rendering & Re-Render Behavior:** Stateless React Server Component compatible (`@evra-ui/react/server` default export safe); avoid unnecessary closure churn inside hot render paths and preserve stable prop references.
* **Large-Data / Virtualization / Lazy Loading:** N/A (single layout box primitive).
* **Bundle & Native Impact:** Tree-shakeable ESM/CJS subpath bundle `@evra-ui/react/box` and `@evra-ui/native/box` (memoized via 14-case canonical `themeCacheKey`); quantitative bundle/render targets remain `TARGET_PENDING` per `DEC-P1-002`.

---

## 13. Testing Strategy (`EVRA-ADR-010`)

* **Pure Unit & State Tests (`Vitest` Node):** Token key resolution mapping (`padding='4'` -> `--evra-space-4` Web / `16` dp Native), `ThemeProvider` mode change under `StrictMode`.
* **Web Component & Interaction Tests (`Vitest + RTL`):** Verify `as='section'` renders `<section>`, `ref` attaches to DOM node, class merging preserves `@layer evra`, RSC import compiles cleanly from `@evra-ui/react/server`.
* **Web Accessibility Tests (`vitest-axe` + `Playwright`):** Zero critical/serious `vitest-axe` violations, WCAG `2.2 AA` keyboard focus order, `2.4.11` focus-not-obscured check, and `2.5.8` bounding-box check (`>= 24x24` CSS px or spacing).
* **Native Tests (`Jest + RNTL + Expo Metro`):** RNTL renders `<Box padding='4' radius='md'>`, validates resolved `ViewStyle` dimensions and `StyleSheet` cache hit stability.
* **Type-Level Tests (`tsc --skipLibCheck: false` + `attw`):** Strict verification of exported TS interfaces, `.d.mts`/`.d.cts` dual-format parity, ref types, and exclusion of `sx` / Web-only handlers on Native.
* **Visual / SSR / Consumer Tests (`apps/nextjs-demo`, `apps/expo-demo`):** SSR markup matches client hydration with zero flash-of-unstyled-theme (`ThemeInitScript`) and consistent theme switching.

---

## 14. Measurable Acceptance Criteria

| Criterion Domain | Verifiable Pass Condition | Verification Method |
|---|---|---|
| **Public API & Types** | `Box` compiles cleanly with zero `any` leaks and accurate defaults in both `.d.mts` and `.d.cts` outputs | `tsc --noEmit` + `attw` + `Vitest` |
| **Behavior & State** | State transitions, `FR-010` disabled/loading suppression, and controlled/uncontrolled parity pass 100% | `Vitest` + `RTL` + `RNTL` |
| **Accessibility** | Zero critical/serious `vitest-axe` findings, complete keyboard path, and SC `2.4.11`/`2.5.8` + `A11Y-016` Native hitSlop compliance | `vitest-axe` + `Playwright` + manual audit |
| **Web & Next.js Compatibility** | Renders identically under Next.js SSR + client hydration with zero mismatch warnings | `apps/nextjs-demo` + Playwright |
| **Native & Expo Compatibility** | Bundles cleanly in Expo/Metro for `Box` with static `StyleSheet` parity and valid VoiceOver/TalkBack semantics | `apps/expo-demo` + `RNTL` + `tsc` |
| **Styling & Theming** | Light/dark theme swaps update `--evra-box-*` / `StyleSheet` tokens deterministically while passing contrast checks | Token contrast tests + snapshots |
| **Testing & Documentation** | Exported props match `apps/docs` AST extraction (`docs:validate`) with runnable snippets | `docs:validate` CI gate |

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
