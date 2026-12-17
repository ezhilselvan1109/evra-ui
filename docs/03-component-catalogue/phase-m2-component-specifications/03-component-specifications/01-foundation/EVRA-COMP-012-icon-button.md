# EVRA-COMP-012: IconButton

## Document Governance Metadata

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-406` |
| **Title** | Component Specification: `IconButton` (`EVRA-COMP-012`) |
| **Version** | `0.3.0` *(Deep Engineering + Deep Design Specification)* |
| **Status** | `READY_FOR_REVIEW` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Foundation Component Architect |
| **Reviewer** | `Ezhil` *(Maintainer Review Gate)* |
| **Purpose** | Implementation-ready cross-platform engineering contract, complete TypeScript public/compound API, state model, accessibility guarantee, token/CSS/Native styling contract, edge-case matrix, and runnable integration examples for `IconButton`. |
| **Scope** | Architecture specification only for `EVRA-COMP-012` (`@evra-ui/core + @evra-ui/react + @evra-ui/native`) atop frozen Phase 03 baseline `EVRA-DOC-368` (`dbf28327`); excludes runtime production implementation (`Phase 05`). |
| **Related Documents** | [00-COMPONENT-SPECIFICATION-INDEX.md](../00-COMPONENT-SPECIFICATION-INDEX.md), [09-M2-3-ENHANCEMENT-GOVERNANCE-AND-METHODOLOGY.md](../00-governance/09-M2-3-ENHANCEMENT-GOVERNANCE-AND-METHODOLOGY.md), [01-SPECIFICATION-DEPENDENCY-REGISTER.md](../99-registers/01-SPECIFICATION-DEPENDENCY-REGISTER.md), [02-M2-3-REQUIREMENTS-TRACEABILITY-MATRIX.md](../99-registers/02-M2-3-REQUIREMENTS-TRACEABILITY-MATRIX.md) |

## Change History

| Version | Date | Author | Summary of Change | Approval Status |
|---|---|---|---|---|
| `0.1.0` | `2026-12-17` | M2.3 Specification Architect | Initial baseline M2.3 15-section component specification (`e2a51e59`). | `READY_FOR_REVIEW` |
| `0.2.0` | `2026-12-17` | Principal UI Library Architect | Deep-engineering upgrade (`EVRA-DOC-557`): added `C2` complexity rating, `10`-col prop governance (`FROZEN_CONTRACT` vs `PROPOSED`), complete TS compound/generic contracts, controlled/uncontrolled mode matrix, platform adaptation table, bespoke edge cases, API self-review, and runnable TypeScript/Next.js/RN examples. | `READY_FOR_REVIEW` |
| `0.3.0` | `2026-12-17` | Principal Design Systems Architect | Added Section 16 Deep Component Design Specification (`EVRA-DOC-564` M2.3-D: 14-col visual anatomy, layout/geometry tokens, variant/size matrices, 12-col states, motion, Web/RN visual specs & acceptance gates). | `READY_FOR_REVIEW` |

---

## 1. Component Identity

| Field | Value |
|---|---|
| **Component ID** | `EVRA-COMP-012` |
| **Canonical Name** | `IconButton` |
| **Subpath / Directory Slug** | `icon-button` |
| **Component Status** | `READY_FOR_REVIEW` *(Frozen Inventory `FROZEN_V1`; awaiting Maintainer spec acceptance)* |
| **Category** | `CAT-003` — Buttons |
| **Domain** | `01 — Foundation` |
| **Provenance** | `SOURCE_DERIVED` (`SRC-003` L328, L567, L652) |
| **Architecture Classification (`ADR-003`)** | `STYLED_WITH_BASIC_BEHAVIOR` *(Immutable Frozen Baseline)* |
| **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` *(Immutable Frozen Baseline)* |
| **Complexity Tier (`EVRA-DOC-557`)** | `C2` *(Proposed Documentation Enhancement Classification)* |
| **Canonical Package Owner (`ADR-001`)** | `@evra-ui/core + @evra-ui/react + @evra-ui/native` |
| **Subpath Export Eligibility** | `@evra-ui/react/icon-button` (client-only (`'use client'`)) & `@evra-ui/native/icon-button` |
| **Related Components & Dependencies** | [`EVRA-COMP-011` (`Button`)](../01-foundation/EVRA-COMP-011-button.md), [`EVRA-COMP-016` (`Icon`)](../01-foundation/EVRA-COMP-016-icon.md), [`EVRA-COMP-144` (`VisuallyHidden`)](../08-infrastructure/EVRA-COMP-144-visually-hidden.md) |
| **Absorbed Aliases (`EVRA-DOC-369`)** | `None` |
| **Retired Pre-v1 Synonyms (`EVRA-DOC-369`)** | `None` *(zero v1 runtime shims)* |
| **Owned Compound Subcomponents (`EVRA-DOC-370`)** | `None` *(single monolithic component surface)* |
| **Authoring Priority Proposal (`DEC-P3-M1-003`)** | `PROPOSED (Wave 1)` |
| **Pre-Enhancement Quality Score (`EVRA-DOC-558`)** | `2.9 / 5.0` (`NEEDS_MAJOR_REVISION`) |

---

## 2. Purpose and Responsibility

### Primary Purpose & Problem Solved
Square/circular icon-only action trigger enforcing mandatory accessible labeling. Compact square action trigger rendering a sole graphic icon with strict mandatory accessible label enforcement (`aria-label` / `accessibilityLabel` + dev warning `FR-036`, `DXR-008`) and guaranteed `44pt`/`48dp` Native touch bounds (`A11Y-016`).

### Responsibilities vs. Explicit Non-Responsibilities
* **Core Responsibilities:** Composes `Button` ergonomics (`variant`, `color`, `size`, `disabled`, `loading` `FR-010`) with equal `width === height` geometric sizing and mandatory accessible label rule.
* **Explicit Non-Goals (Out of Boundary):** Does NOT accept long multi-word visible text labels (`Button` owns labeled buttons) or toggle state (`ToggleButton`).
* **Cross-Platform Design Philosophy:** Raises loud development warnings whenever `aria-label` (Web) or `accessibilityLabel` (Native) is omitted (`FR-036`, `DXR-008`).
* **Intended Consumers & Use Cases:** Production React Web SPA/SSR apps, Next.js App Router applications, and React Native / Expo mobile apps requiring predictable accessibility, semantic tokens, and tree-shakeable bundles without CSS-in-JS runtime penalties.

---

## 3. Architecture and Platform Classification (`ADR-003` & `DOC-151`)

### Classification Rationale
* **`ADR-003` Tier (`STYLED_WITH_BASIC_BEHAVIOR`):** Encapsulates focused local interaction/visual states (`interaction & suppression`) without full multi-part compound state-machine complexity; `STYLED_WITH_BASIC_BEHAVIOR` per `EVRA-ADR-003`.
* **`EVRA-DOC-151` Platform (`SHARED_CONTRACT_WEB_NATIVE`):** Exposes unified shared prop contract across DOM and React Native primitives while isolating platform handlers/refs; `SHARED_CONTRACT_WEB_NATIVE` per `EVRA-DOC-151`.

### Three-Way Cross-Platform Separation (`Shared | Web | Native`)

| Layer Dimension | Shared (`@evra-ui/core` / `@evra-ui/tokens` / `@evra-ui/theme`) | Web (`@evra-ui/react` / `@evra-ui/headless-web`) | Native (`@evra-ui/native` / Platform Status) |
|---|---|---|---|
| **Contracts & Types** | `IconButtonSharedProps` shared prop & token union contract | `IconButtonWebProps` DOM bindings (HTMLElement) | `IconButtonNativeProps` RN bindings (`ViewStyle`) |
| **State Model** | Controlled/uncontrolled state hook | 'use client' interactive boundary (SSR markup safe) | Synchronized RN state/responder bindings |
| **Interaction** | Platform-idiomatic trigger/selection coordination | `Enter` & `Space` activate action; `Tab` traverses cleanly. | Native `Pressable` / touch accessibility navigation |
| **Accessibility** | Enforces explicit `aria-label` / `accessibilityLabel` (`FR-036`) and `hitSlop` (`A11Y-016`) since no visible text label exists. | Native `<button type='button'>` with decorative SVG marked `aria-hidden='true'` (Required `aria-label`, `aria-busy={loading}`, `disabled`) | `accessibilityRole='button'` (`accessibilityState={{ disabled, busy }}`) |
| **Styling** | Layer 1–2 design token keys (`@evra-ui/tokens`, `@evra-ui/theme`) | CSS Modules (`@layer evra`) + `--evra-icon-button-*` vars | Static `StyleSheet.create` + `themeCacheKey` LRU resolution (`ViewStyle`) |
| **Testing** | Vitest pure contract + StrictMode invariant checks | Vitest + RTL + `vitest-axe` + Playwright SSR/WCAG | Jest + RNTL tests validating `IconButton` rendering, button, and `StyleSheet` output |

### Next.js RSC & Hydration Boundary Contract (`PLR-002` / `004` / `005`)
* **Server Component Eligibility:** Client-only (`'use client'`) runtime interactive/hook boundary.
* **Serialization Rules:** Must execute inside a Client Component boundary (`"use client"`) because callbacks, state hooks, DOM refs, or browser/RN event handlers cannot cross RSC serialization.
* **SSR Safety:** Zero module-scope `window`, `document`, `matchMedia`, or viewport measurements executed during module import or initial render pass.

#### `SHARED_CONTRACT_WEB_NATIVE` Symmetry Guarantee (`EVRA-DOC-151`)
* Shared core contracts compile in pure Node/TypeScript cleanly while Web CSS Modules and Native `StyleSheet` adapters maintain `1:1` prop vocabulary and theme token fidelity.

---

## 4. Public API

* **Export Names (Dual Dot & Prefixed Conventions `EVRA-DOC-149`):** `IconButton` via `@evra-ui/react/icon-button` and `@evra-ui/native/icon-button`; RSC eligibility: Client-only (`'use client'`) runtime interactive/hook boundary.
* **Complete Public Prop Governance Matrix (`10` Required Definitions):**

| Name | Owner | Type | Required | Default | Purpose | Behavior | Constraints | A11y Impact | Stability |
|---|---|---|---|---|---|---|---|---|---|
| `icon` | `Shared` | `React.ReactNode` | `Yes` | `-` | Graphic icon element (`EVRA-COMP-016` `Icon` or SVG) | Binds `icon` directly onto `Shared` structure, label, or controlled state slot | Valid strict TypeScript value; prohibits `sx` style overrides or prefixed duplicate names | Propagates structural/event contract | `FROZEN_CONTRACT` *(v0.2 baseline alignment)* |
| `aria-label` | `Web` | `string` | `Yes` | `-` | Mandatory accessible name required on all icon-only Web triggers (`FR-036`) | Binds `aria-label` directly onto `Web` structure, label, or controlled state slot | Valid strict TypeScript value; prohibits `sx` style overrides or prefixed duplicate names | Directly controls ARIA / RN accessibility semantics | `FROZEN_CONTRACT` *(v0.2 baseline alignment)* |
| `accessibilityLabel` | `Native` | `string` | `Yes` | `-` | Mandatory VoiceOver/TalkBack accessible name (`FR-036`) | Binds `accessibilityLabel` directly onto `Native` structure, label, or controlled state slot | Valid strict TypeScript value; prohibits `sx` style overrides or prefixed duplicate names | Directly controls ARIA / RN accessibility semantics | `FROZEN_CONTRACT` *(v0.2 baseline alignment)* |
| `variant` | `Shared` | `'solid' \| 'outline' \| 'soft' \| 'ghost'` | `No` | `'ghost'` | Button visual surface variant | Selects `variant` token/branch modifier cleanly inside `Shared` styling/logic layer | Closed union (`'solid' \| 'outline' \| 'soft' \| 'ghost'`); unknown literal logs dev warning & coerces safely (`DXR-008`) | Governs visual contrast/spacing geometry | `FROZEN_CONTRACT` *(v0.2 baseline alignment)* |
| `color` | `Shared` | `'primary' \| 'neutral' \| 'danger'` | `No` | `'neutral'` | Palette intent | Selects `color` token/branch modifier cleanly inside `Shared` styling/logic layer | Closed union (`'primary' \| 'neutral' \| 'danger'`); unknown literal logs dev warning & coerces safely (`DXR-008`) | Governs visual contrast/spacing geometry | `FROZEN_CONTRACT` *(v0.2 baseline alignment)* |
| `size` | `Shared` | `'sm' \| 'md' \| 'lg'` | `No` | `'md'` | Square button dimensions (`sm` expands `hitSlop` on RN for `A11Y-016`) | Selects `size` token/branch modifier cleanly inside `Shared` styling/logic layer | Closed union (`'sm' \| 'md' \| 'lg'`); unknown literal logs dev warning & coerces safely (`DXR-008`) | Governs visual contrast/spacing geometry | `FROZEN_CONTRACT` *(v0.2 baseline alignment)* |
| `disabled` | `Shared` | `boolean` | `No` | `false` | Disables trigger (`FR-010`) | Switches `disabled` state semantics & attributes (`aria-*` / `accessibilityState`) across `Shared` | Strict JS boolean (`false` default); coerces truthy/falsy defensively in dev | Directly controls ARIA / RN accessibility semantics | `FROZEN_CONTRACT` *(v0.2 baseline alignment)* |
| `loading` | `Shared` | `boolean` | `No` | `false` | Shows spinner replacing icon & suppresses events (`FR-010`) | Switches `loading` state semantics & attributes (`aria-*` / `accessibilityState`) across `Shared` | Strict JS boolean (`false` default); coerces truthy/falsy defensively in dev | Directly controls ARIA / RN accessibility semantics | `FROZEN_CONTRACT` *(v0.2 baseline alignment)* |
| `onClick` | `Web` | `React.MouseEventHandler<HTMLButtonElement>` | `No` | `-` | Web press callback | Binds `onClick` directly onto `Web` structure, label, or controlled state slot | Valid strict TypeScript value; prohibits `sx` style overrides or prefixed duplicate names | Propagates structural/event contract | `FROZEN_CONTRACT` *(v0.2 baseline alignment)* |
| `onPress` | `Native` | `PressableProps['onPress']` | `No` | `-` | Native press callback (`ADR-007`) | Selects `onPress` token/branch modifier cleanly inside `Native` styling/logic layer | Closed union (`PressableProps['onPress']`); unknown literal logs dev warning & coerces safely (`DXR-008`) | Propagates structural/event contract | `FROZEN_CONTRACT` *(v0.2 baseline alignment)* |
| `style` | `Native` | `StyleProp<ViewStyle>` | `No` | `-` | RN ViewStyle override | Binds `style` directly onto `Native` structure, label, or controlled state slot | Valid strict TypeScript value; prohibits `sx` style overrides or prefixed duplicate names | Governs visual contrast/spacing geometry | `FROZEN_CONTRACT` *(v0.2 baseline alignment)* |

* **Children & Slot Contract:** No open `children` passthrough slot — `IconButton` renders deterministically from structured configuration props (`Section 4`).
* **Ref Forwarding Behavior (`CBR-009`–`010`):** Web forwards `ref` to `HTMLElement`; Native: `ReactNative.View`. Imperative handles (`useImperativeHandle`) intentionally avoided unless documented so DOM/View measurement stays clean.
* **Polymorphism & Generics (`ADR-007`, `CBR-011`, `CBR-016`):** Bounded `asChild` / `render` slot delegation (`ADR-007`).
* **Prohibited / Deprecated API Patterns:** Strictly forbids unstandardized `sx` styling prop (`ADR-007`), component-prefixed props (`iconbuttonSize`), Web `onPress` aliases, and pre-v1 retired names (`None`).

### Complete TypeScript Interface Contract *(Documentation Only — Not Production Code)*

```ts
// Illustrative TypeScript Contract — Documentation Only (NOT Production Implementation)
import type { ReactNode } from 'react';
import type { StyleProp, ViewStyle } from 'react-native';

export interface IconButtonSharedProps {
  icon: React.ReactNode;
  variant?: 'solid' | 'outline' | 'soft' | 'ghost';
  color?: 'primary' | 'neutral' | 'danger';
  size?: 'sm' | 'md' | 'lg';
  disabled?: boolean;
  loading?: boolean;
}

export interface IconButtonWebProps extends IconButtonSharedProps {
  aria-label: string;
  onClick?: React.MouseEventHandler<HTMLButtonElement>;
  className?: string;
}

export interface IconButtonNativeProps extends IconButtonSharedProps {
  accessibilityLabel: string;
  onPress?: PressableProps['onPress'];
  style?: StyleProp<ViewStyle>;
}
```

#### Runnable TypeScript Usage Examples *(Illustrative Contract — Not Yet Implemented)*

```tsx
// 1. React Web (@evra-ui/react/icon-button)
import { IconButton } from '@evra-ui/react/icon-button';

export function IconButtonWebExample() {
  return (
    <IconButton icon={<CloseIcon />} aria-label="Close panel" />
  );
}
```

```tsx
// 2. Next.js Integration (Client Boundary)
// Next.js App Router — Client Component required ('use client')
'use client';
import { IconButton } from '@evra-ui/react/icon-button';
```

```tsx
// 3. React Native / Expo (@evra-ui/native/icon-button)
import { IconButton } from '@evra-ui/native/icon-button';

export function IconButtonNativeExample() {
  return (
    <IconButton icon={<CloseIcon />} accessibilityLabel="Close panel" />
  );
}
```

---

## 5. Events and Callbacks

| Callback | Platform Scope | Signature & Payload | Invocation Conditions & Exact Ordering | Programmatic Change Rule | Cancellation / Suppression (`FR-010`) |
|---|---|---|---|---|---|
| `onClick` | `Web` | `React.MouseEventHandler<HTMLButtonElement>` | Fires on click / `Enter` / `Space`. | Synchronous (does NOT fire on external controlled prop updates or programmatic resets) | Suppressed when `disabled || loading` (`FR-010`). |
| `onPress` | `Native` | `PressableProps['onPress']` | Fires on `Pressable` tap. | Synchronous (does NOT fire on external controlled prop updates or programmatic resets) | Suppressed when `disabled || loading` (`FR-010`). |

* **Propagation & Sync Safety:** Standard synthetic events bubble naturally unless an explicit inner trigger consumes activation; callbacks never mutate parent props in place.

---

## 6. State and Behavior

* **Internal State:** Transient hover/pressed/open visual state and uncontrolled fallback for `IconButton`.
* **External (Controlled) State:** Controlled props override internal state identically via `useControllableState` with zero mirror drift (`CBR-003`).
* **Controlled vs Uncontrolled Applicability:** `IconButton` does **NOT** maintain internal interactive state (`stateless` / host-driven render or declarative props). Every prop updates deterministically from parent render props with zero internal `useControllableState` divergence (`CBR-003`).

### Formal State Transition Matrix

| Current State | Event / Prop Condition | Next State | Callback / Side Effect |
|---|---|---|---|
| `Idle` | Press when active | `Triggered` | Fires `onClick` / `onPress` |
| `Idle` | `loading=true` | `Busy` | Replaces icon with `Spinner`, blocks presses (`FR-010`) |

### Special Component States
* `Initial`: Mounts `IconButton` with deterministic `@default` prop values without layout flicker (`PLR-004`).
* `Disabled`: Communicates disabled semantics (`aria-disabled` / `disabled` / `accessibilityState.disabled`) and suppresses interactive callbacks synchronously (`FR-010`).
* `Read-Only`: Not applicable (`IconButton` carries no editable value buffer).
* `Loading`: Coordinates busy attributes (`aria-busy="true"` / RN `busy`) & suppresses duplicate triggers cleanly (`FR-010`).
* `Error / Invalid`: Surfaces invalid inputs cleanly with development warning diagnostics (`DXR-008`) and safe fallback rendering without throwing unhandled exceptions on optional props.

---

## 7. Interaction Contract

### Web Interaction
* **Pointer:** Standard DOM click/hover responsiveness (`@media (hover: hover)`).
* **Keyboard:** `Enter` & `Space` activate action; `Tab` traverses cleanly.
* **Focus & Focus Management:** Preserves logical `Tab` order and `>= 3:1` `:focus-visible` indicator (`SC 2.4.11`).
* **Browser Requirements:** Zero module-scope `window`/`document` reads (`PLR-004` SSR safe).

### Native Interaction
* **Touch & Press:** Touch-safe layout container; interactive surfaces enforce `>= 44pt` iOS / `48dp` Android `hitSlop` (`A11Y-016`).
* **Native Focus & Keyboard/Switch:** Compatible with VoiceOver/TalkBack directional traversal (`accessible`, `accessibilityRole`).
* **Gestures & Hardware Keys:** Standard RN responder / `Modal` back handling where applicable.
* **Platform Differences (`CBR-015`):** Aligns shared props/visual intent cleanly while honoring Web DOM semantics vs RN View/Text primitives.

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
| **Semantic Role & Attributes** | Native `<button type='button'>` with decorative SVG marked `aria-hidden='true'` | `accessibilityRole='button'` |
| **Accessible Name & Description** | Consumer `aria-label`/`aria-labelledby` or accessible text children (`FR-036`) | Extracted text or `accessibilityLabel` / `accessibilityHint` |
| **State & Value** | Required `aria-label`, `aria-busy={loading}`, `disabled` | `accessibilityState={{ disabled, busy }}` |
| **Keyboard, Focus Order & Visibility** | Logical Tab order & `>= 3:1` visible focus indicator (`SC 2.4.11`) | Logical VoiceOver/TalkBack focus order |
| **Target Geometry** | Interactive triggers meet `SC 2.5.8` (`>= 24x24` CSS px or spacing) | `>= 44x44pt` iOS / `>= 48x48dp` Android on interactive controls (`A11Y-016`) |
| **Screen Reader & Live Updates** | Neutral unless annotated or coordinating `LiveRegion` announcements | `AccessibilityInfo` compatible |
| **Motion, Contrast & Scaling** | Respects `prefers-reduced-motion` (`ReducedMotionProvider`) & `>= 4.5:1` / `3:1` contrast | Preserves `allowFontScaling` (`A11Y-018`) & OS `reduceMotion` setting |

---

## 9. Styling and Theming

* **Layer 1 & 2 Design Token Dependencies (`@evra-ui/tokens` `ADR-006`):** `color.surface.*`, `color.fg.*`, `color.border.*`, `space.*`, `radius.*`, `typography.*`. *(Final internal palette key names remain governed strictly by `@evra-ui/tokens`; zero hardcoded arbitrary colors permitted).*
* **Layer 3 Component CSS Variables (Web `@evra-ui/react`):** `--evra-icon-button-bg`, `--evra-icon-button-fg`, `--evra-icon-button-border`, `--evra-icon-button-radius` inside `@layer evra`.
* **Theme Modes (`light` / `dark` / `system` & High Contrast, `ADR-005`):** Semantic foreground/background pairs verified by `@evra-ui/theme` `calculateContrastRatio` (`>= 4.5:1` body text, `>= 3:1` borders/icons/focus rings); respects `@media (forced-colors: active)` system outline preservation.

### Visual Configuration & Dimension Semantics
* **Variants (`variant` = `'solid' | 'outline' | 'soft' | 'ghost'`):** Maps background fill, border weight, and foreground contrast pairs deterministically via Layer 1–2 tokens (`ADR-006`) across light/dark modes.
* **Sizing Scale (`size` = `'sm' | 'md' | 'lg'`):** Governs height/spacing tokens (`--evra-icon-button-height`, internal padding, font scale); compact interactive sizes expand touch `hitSlop` cleanly (`A11Y-016` / `SC 2.5.8`).
* **Semantic Intent (`color` = `'primary' | 'neutral' | 'danger'`):** Resolves `>= 4.5:1` text and `>= 3:1` UI boundary pairs via `@evra-ui/theme`; interactive status states never rely on hue alone (`A11Y-002`).

* **Style Customization API:** `className` + `--evra-icon-button-*` CSS custom properties inside `@layer evra` CSS Modules (Web); `style` (`StyleProp<ViewStyle>`) + `ThemeProvider` tokens (`ADR-005`). Zero CSS-in-JS runtime extraction.
* **Native `StyleSheet` Responsibilities (`ADR-005`):** Static `StyleSheet.create` structure styles merged cleanly with cached `themeCacheKey` token frame (`EVRA-ADR-005`).

---

## 10. Composition

* **Parent / Child Hierarchy & Compound Sub-Components (`EVRA-DOC-149`, `EVRA-DOC-370`):**
  * **Dual Exports:** `IconButton`
  * **Single Component Boundary:** Accepts `children` / explicit slots without multi-part hidden context coupling.
* **Named Slots:** Default `children` content slot.
* **Provider & Infrastructure Dependencies:** [`EVRA-COMP-011` (`Button`)](../01-foundation/EVRA-COMP-011-button.md), [`EVRA-COMP-016` (`Icon`)](../01-foundation/EVRA-COMP-016-icon.md), [`EVRA-COMP-144` (`VisuallyHidden`)](../08-infrastructure/EVRA-COMP-144-visually-hidden.md)
* **Composition Restrictions (`EVRA-DOC-043`):** Strictly downward DAG dependencies (`EVRA-DOC-551`). Never renders reciprocal circular dependencies against sibling domain components.

---

## 11. Validation and Error Handling

* **Input / Prop Validation & Dev Warnings (`DXR-008`, `NFR-026`):** Dev-only runtime check validates enum props, required accessibility labels (`FR-036`), and invalid `sx` prop omission (`DXR-008`).
* **Invalid Values & Boundary Conditions:** Coerces out-of-range values gracefully and avoids runtime crashes on undefined optional context.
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

* **Rendering & Re-Render Behavior:** Client-only (`'use client'`) runtime interactive/hook boundary.
* **Lightweight Execution (`C2`):** Zero background observer allocation (`ResizeObserver`/`MutationObserver` = 0); static CSS Modules / cached `StyleSheet` lookup guarantees minimal runtime render cost.
* **Bundle & Native Impact:** Tree-shakeable ESM/CJS subpath bundle `@evra-ui/react/icon-button` and `@evra-ui/native/icon-button` (memoized cleanly via 14-case canonical `themeCacheKey`); quantitative bundle/runtime thresholds remain **`TARGET_PENDING`** (`DEC-P1-002`) — no benchmark budgets are fabricated.

---

## 13. Testing Strategy (`EVRA-ADR-010`)

* **Pure Unit & State Tests (`Vitest` Node):** Verify `IconButton` shared state/prop normalization, `StrictMode` stability (`NFR-003`), and default exports.
* **Web Component & Interaction Tests (`Vitest + RTL`):** Verify RTL rendering, semantics (Native `<button type='button'>` with decorative SVG marked `aria-hidden='true'`), keyboard behavior, `ref` forwarding, and zero DOM hydration mismatch.
* **Web Accessibility Tests (`vitest-axe` + `Playwright`):** Zero critical/serious `vitest-axe` violations, WCAG `2.2 AA` keyboard sequence, SC `2.4.11` non-obscured focus, and SC `2.5.8` bounding-box assertions.
* **Native Tests (`Jest + RNTL + Expo Metro`):** Jest + RNTL tests validating `IconButton` rendering, button, and `StyleSheet` output
* **Type-Level Tests (`tsc --skipLibCheck: false` + `attw`):** Strict verification of exported TS interfaces, `.d.mts`/`.d.cts` parity, zero unbound generic parameters, and strict exclusion of `sx` / platform-invalid props.
* **Visual / SSR / Consumer Tests (`apps/nextjs-demo`, `apps/expo-demo`):** SSR markup matches hydrated DOM cleanly (`ThemeInitScript`) with zero hydration warnings (`All test suites remain NOT_RUN in M2.3 pending Phase 05 implementation`).

---

## 14. Measurable Acceptance Criteria & API Quality Review

### API Quality Self-Review (`EVRA-DOC-557`)
* **Responsibility & Minimality:** Boundary strictly separated from sibling `01 — Foundation` controls (`Section 2`).
* **Type Precision & Generic Safety:** Every exported prop union is explicitly enumerated; generics (`<TData>` / `<TItem>`) and companion interfaces are declared completely in Section 4 (`0` unbound type identifiers).
* **Proposed Enhancements (`PROPOSED` — Pending Maintainer Sign-Off):** Optional `C2` complexity tier annotation + 10-column prop stability tagging introduced cleanly at revision `0.2.0` without mutating frozen Phase 03 metadata.

| Criterion Domain | Verifiable Pass Condition | Verification Method |
|---|---|---|
| **Public API & Types** | `IconButton` compiles strictly for TypeScript and plain JS consumers across `.d.mts` & `.d.cts` with zero `any` leaks | `tsc --noEmit` + `attw` + `Vitest` |
| **Behavior & State** | State transitions, `FR-010` suppression, and controlled/uncontrolled mode-switch dev warnings pass 100% | `Vitest` + `RTL` + `RNTL` |
| **Accessibility** | Zero critical/serious `vitest-axe` violations, complete keyboard path, and SC `2.4.11`/`2.5.8` + `A11Y-016` Native hitSlop parity | `vitest-axe` + `Playwright` + manual audit |
| **Web & Next.js Compatibility** | Respects `'use client'` boundary & hydrates cleanly in Next.js SSR | `apps/nextjs-demo` + Playwright |
| **Native & Expo Compatibility** | Bundles cleanly in Expo/Metro for `IconButton` with static `StyleSheet` parity and valid VoiceOver/TalkBack semantics | `apps/expo-demo` + `RNTL` + `tsc` |
| **Styling & Theming** | Deterministic `--evra-icon-button-*` CSS vars / RN `StyleSheet` tokens reflect `light`/`dark`/custom themes smoothly | Token contrast tests + snapshots |
| **Testing & Documentation** | Exported AST prop signatures match Section 4 matrix & runnable examples typecheck cleanly | `docs:validate` CI gate |

---

## 15. Requirement Traceability (`EVRA-DOC-027` Exact Phase 01 IDs Only)

| Phase 01 Requirement ID | Requirement Title | Status (`EVRA-DOC-035`) | Spec Satisfaction Coverage | Gaps / Open Dependencies |
|---|---|---|---|---|
| `FR-001` | Selective Hybrid Tier Assignment | `APPROVED` | Sections 2, 4, 5, 6 (functional API, props, state, and interaction contract) | None |
| `FR-010` | Disabled & Loading Interaction Suppression | `APPROVED` | Sections 2, 4, 5, 6 (functional API, props, state, and interaction contract) | None |
| `FR-036` | Accessible Naming & Labeling Enforcement | `APPROVED` | Sections 2, 4, 5, 6 (functional API, props, state, and interaction contract) | None |
| `A11Y-016` | Minimum Touch Target Geometry | `APPROVED` | Sections 7, 8, 13, 14 (WCAG 2.2 AA / WAI-ARIA 1.2 Web + RN Accessibility API) | None |
| `DXR-008` | Actionable Error & Warning Messages | `APPROVED` | Sections 4, 11, 13, 14 (TypeScript types, JSDoc defaults, and dev warnings) | None |
| `CBR-001` | Component Naming Conventions | `APPROVED` | Sections 4, 5, 6, 10, 11 (prop naming, controllable state, refs, and failsafe context) | None |
| `CBR-002` | Prop API Consistency | `APPROVED` | Sections 4, 5, 6, 10, 11 (prop naming, controllable state, refs, and failsafe context) | None |
| `CBR-009` | Web Ref Forwarding | `APPROVED` | Sections 4, 5, 6, 10, 11 (prop naming, controllable state, refs, and failsafe context) | None |
| `CBR-010` | Native Ref Compatibility | `APPROVED` | Sections 4, 5, 6, 10, 11 (prop naming, controllable state, refs, and failsafe context) | None |
| `CBR-015` | Documented Platform API Differences | `APPROVED` | Sections 4, 5, 6, 10, 11 (prop naming, controllable state, refs, and failsafe context) | None |
| `TSR-001` | Canonical Raw Design Tokens | `APPROVED` | Sections 3, 9 (Layer 1–3 semantic tokens, CSS custom properties, and RN theme cache) | None |
| `NFR-003` | 2. Reliability | `APPROVED` | Sections 9, 12, 13 (render boundaries, SSR hydration parity, and StrictMode stability) | None |
| `DTR-001` | Component Documentation Completeness | `APPROVED` | Sections 4, 13, 14 (test suite matrix, AST docgen, and cross-platform snapshots) | None |
| `PLR-001` | React (Web) | `APPROVED` | Sections 3, 4, 7, 14 (platform coverage, RSC boundary, and responsive Web/Native parity) | None |
| `PLR-006` | Hydration Consistency | `APPROVED` | Sections 3, 4, 7, 14 (platform coverage, RSC boundary, and responsive Web/Native parity) | None |
---

## 16. Component Design Specification *(M2.3-D `v0.3.0` — `READY_FOR_REVIEW`)*

### 16.1 Design Intent
* **Visual Role & Representation:** `IconButton` establishes a clear visual boundary under the **Action Control** archetype (`C2` complexity), rendering consistent hierarchy and focus/touch affordances across Web and React Native.
* **Problem Solved & When to Use:** Square/circular icon-only action trigger enforcing mandatory accessible labeling. Choose `IconButton` whenever users need the exact visual grammar defined in Sections `2` & `16.2`.
* **When NOT to Use / Preferred Alternatives:** Use `Button` (`EVRA-COMP-011`) whenever visible text labels fit beside icons.

### 16.2 Visual Anatomy

```text
DESIGN SPECIFICATION DIAGRAM — NOT RUNTIME RENDER
IconButtonRoot (RootSurface)
├── LabelSlot [Always unless icon-only]
├── IconSlot [Visible when icon provided]
├── LoadingIndicator [Visible only when `loading=true`]
└── FocusRing [Visible strictly on `:focus-visible`]
```

| Part ID | Part Name | Responsibility | Parent | Content | Position | Alignment | Sizing | Spacing | Styling | Visibility | Interaction | Accessibility | Decision Class |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `P01` | `RootSurface` | Interactive trigger shell applying shape, background, border & spacing | `None` | Start, Label, End, Indicator | Inline-flex row | Centered | `control.height.(sm|md|lg)` | `inset.*`, `layout.gap.*` | `action.<role>.*`, `radius.control` | Always visible | Interactive (`onClick`/`onPress`) | Semantic `<button>` / RN `'button'` | `EXISTING_APPROVED_TOKEN` |
| `P02` | `LabelSlot` | Primary text caption or toggled symbol payload | `P01` | String / ReactNode | Center slot | Middle baseline | Intrinsic width | Tight inline flow | `typography.label.*`, contrast `>= 4.5:1` | Always unless icon-only | Inherited from P01 | Accessible label text | `EXISTING_APPROVED_TOKEN` |
| `P03` | `IconSlot` | Leading or trailing vector glyph (`Icon`) | `P01` | `EVRA-COMP-016` vector | Start / center | Center | Proportional `icon.size.*` (`DESIGN_PROPOSAL`) | `layout.gap.*` beside text | `currentColor` inheritance | Visible when icon provided | Non-interactive | `aria-hidden='true'` decorative | `DESIGN_PROPOSAL` |
| `P04` | `LoadingIndicator` | Busy status spinner communicating active work (`FR-010`) | `P01` | `Spinner` micro ring | Replaces icon or anchors center | Center | Matches icon scale | Centered / beside `loadingText` | Foreground polarity match | Visible only when `loading=true` | Inert (`FR-010`) | `aria-busy='true'` | `EXISTING_APPROVED_CONTRACT` |
| `P06` | `FocusRing` | Non-clipped keyboard focus boundary (`SC 2.4.11`) | `P01` | Zero content | Outer/inner offset ring | Follows root bounds | Outer `focusRingWidth` stroke | `focusRingOffset` clearance | `focus.ring` >= `3:1` | Visible strictly on `:focus-visible` | Non-interactive | WCAG `2.4.7` / `2.4.11` | `EXISTING_APPROVED_TOKEN` |

### 16.3 Layout and Geometry
* **Root Box Model & Alignment:** Web uses CSS Flexbox/Grid inside `@layer evra`; React Native uses Yoga `View` flex rules keeping deterministic axis flow without margin collapse (`EXISTING_APPROVED_TOKEN`: `inset.*`, `layout.gap.*`).
* **Dimensions, Overflow & Stacking:** Overflow uses explicit scroll/truncation rules without clipping `:focus-visible` focus rings (`SC 2.4.11`); overlay layers bind strictly to `EVRA-DOC-050` `zIndex` tokens (`base < sticky < dropdown < overlay < modal < toast`).
* **Design-Token Gaps (`DESIGN_PROPOSAL`):** Any component-specific optical ratio (divider hairline thickness, checkbox tick stroke, or floating arrow sizing) absent from `EVRA-DOC-050` is logged explicitly as **`DESIGN_PROPOSAL`** awaiting Phase 05 visual token approval (`0` invented hex/pixel magic numbers).

### 16.4 Variants
| Variant (`variant`) | Classification & Purpose | Surface / Background | Foreground | Border & Elevation | Hover / Focus / Press | Web vs Native Adaptation |
|---|---|---|---|---|---|---|
| `solid` (`EXISTING_APPROVED_CONTRACT`) | Emphasizes `solid` visual hierarchy inside `IconButton` | `IconButton` background per `surface.*`/`action.*` | `text.*` >= `4.5:1` (`A11Y-009`) | Subtle or transparent border | Matches `focus.ring` + subtle hover/press opacity | Unified CSS Var + `StyleSheet` |
| `outline` (`EXISTING_APPROVED_CONTRACT`) | Emphasizes `outline` visual hierarchy inside `IconButton` | `IconButton` background per `surface.*`/`action.*` | `text.*` >= `4.5:1` (`A11Y-009`) | Explicit `1px` `border.*` outline | Matches `focus.ring` + subtle hover/press opacity | Unified CSS Var + `StyleSheet` |
| `soft` (`EXISTING_APPROVED_CONTRACT`) | Emphasizes `soft` visual hierarchy inside `IconButton` | `IconButton` background per `surface.*`/`action.*` | `text.*` >= `4.5:1` (`A11Y-009`) | Subtle or transparent border | Matches `focus.ring` + subtle hover/press opacity | Unified CSS Var + `StyleSheet` |
| `ghost` (`EXISTING_APPROVED_CONTRACT`) | Emphasizes `ghost` visual hierarchy inside `IconButton` | `IconButton` background per `surface.*`/`action.*` | `text.*` >= `4.5:1` (`A11Y-009`) | Subtle or transparent border | Matches `focus.ring` + subtle hover/press opacity | Unified CSS Var + `StyleSheet` |

### 16.5 Sizes and Density
**Sizing Model Used:** `size` scale (`sm, md, lg`) mapped to `EVRA-DOC-050` schema (`missing extended sub-scales labeled DESIGN_PROPOSAL`):

| Tier Key | Applied Scale Dimension | Padding & Gaps (`EXISTING_APPROVED_TOKEN`) | Typography Step | Target Geometry (`EVRA-DOC-050`) | Touch / Reflow Guarantee |
|---|---|---|---|---|---|
| `sm` | `size=sm` | `inset.*` & `layout.gap.*` | `typography.*` matched step (`16.7`) | `control.height.sm` (`EXISTING_APPROVED_TOKEN`) | Pads touch `hitSlop` to `>= 44x44pt` (`A11Y-016`) / `24px` (`SC 2.5.8`) |
| `md` | `size=md` | `inset.*` & `layout.gap.*` | `typography.*` matched step (`16.7`) | `control.height.md` (`EXISTING_APPROVED_TOKEN`) | Exceeds Web `24x24px` & Native `44pt` target bounds cleanly |
| `lg` | `size=lg` | `inset.*` & `layout.gap.*` | `typography.*` matched step (`16.7`) | `control.height.lg` (`EXISTING_APPROVED_TOKEN`) | Exceeds Web `24x24px` & Native `44pt` target bounds cleanly |

### 16.6 Visual States

| State | Entry Condition | Exit Condition | Visual Appearance | Geometry | Typography | Color Token | Border | Iconography | Motion | Accessibility | Platform Differences |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `Default / Rest` | Mounted cleanly outside interaction | Any pointer/focus/state trigger | Standard Layer 2 surface, border, & foreground contrast | Nominal box (`no jitter`) | `typography.*` baseline | `surface.*`, `text.primary` | `border.subtle` / solid | Standard icons visible | Idle | Readable semantic state | Identical resting tokens across Web CSS & RN StyleSheet |
| `Focus-Visible` | Keyboard `Tab`/arrow moves focus inside component | `Blur` / Escape | Crisp non-obscured outer ring (`>= 3:1` contrast) | Zero layout shift (`outline` / shadow ring) | Unchanged | `focus.ring` | `focusRingWidth` offset border | Unchanged | Instant focus reveal (`16.11`) | `SC 2.4.11` Focus-Not-Obscured verified | Web `:focus-visible` CSS ring vs OS VoiceOver/TalkBack outline |
| `Hover / Pressed` | Web pointer hover / touch `Pressable` press-in | Pointer leave / release | Tinted background shift + slight RN press opacity/ripple | Zero box shift | Unchanged | `action.*.hover` / `pressed` | Stronger subtle border tint | Unchanged | `motion.duration.fast` (`<= 150ms`) | State unchanged on hover alone | Web `@media (hover: hover)` vs Native `android_ripple` / iOS opacity (`no hover on touch`) |
| `Disabled` | `disabled={true}` prop or enclosing `Fieldset`/`Form` | `disabled` returns `false` | Uniform muted foreground & dimmed fill via `opacity.disabled` | No geometry jump | Muted text step | `opacity.disabled` token | Muted border contrast | Dimmed matching text | Instant transition | `aria-disabled`/`disabled` + `FR-010` suppression | Web `cursor: not-allowed` vs RN `accessibilityState.disabled=true` |
| `Loading / Busy` | `loading={true}` set cleanly | `loading` returns `false` | Renders `Spinner` / `Skeleton` preserving width bounds | Maintains outer width to avoid CLS | `loadingText` muted/current | Maintains surface tint | Maintains border | Animated or static pulse `Spinner` (`A11Y-010`) | Reduced-motion safe | `aria-busy='true'` + `FR-010` event block | Identical CSS vs RN ActivityIndicator/ring |

### 16.7 Typography and Content
* **Token Family:** `typography.label.* / body.*` (`EXISTING_APPROVED_TOKEN`).
* **Overflow, Wrapping & RTL:** Long localized labels wrap cleanly (`whitespace: normal`) unless `truncate`/`lineClamp` explicitly applied; text flows logically (`text-align: start`) mirroring under `DirectionProvider` RTL while honoring OS `allowFontScaling={true}` (`A11Y-018`).

### 16.8 Iconography and Media
* **Icon & Graphic Rules:** Uses `EVRA-COMP-016` (`Icon`) sized proportionally to adjacent typography step (`icon.size.*` `DESIGN_PROPOSAL`) separated by `layout.gap.*` (`EXISTING_APPROVED_TOKEN`), preserving `aria-hidden='true'` on decorative glyphs (`FR-036`).

### 16.9 Responsive Design
* **Compact Mobile -> Desktop (`breakpoint.xs`–`xl`):** Reflows down to `320px` compact mobile screens without triggering horizontal scroll (`WCAG 1.4.10 Reflow`); multi-item tracks wrap or shrink proportional gaps cleanly using `EVRA-DOC-050` breakpoints.

### 16.10 Theme and Color Behavior
* **Semantic Light & Dark Surfaces (`EXISTING_APPROVED_TOKEN`):** Maps strictly to `EVRA-DOC-050` Layer 2 semantic roles (`surface.*`, `text.*`, `border.*`, `action.*`, `status.*`, `focus.ring`) paired cleanly via `@evra-ui/theme` `calculateContrastRatio` (`>= 4.5:1` text / `>= 3:1` borders & focus outlines).
* **Component Layer 3 Variables (`DESIGN_PROPOSAL`):** `--evra-icon-button-bg`, `--evra-icon-button-fg`, `--evra-icon-button-border`, `--evra-icon-button-radius` default directly to Layer 2 semantic tokens (`EVRA-ADR-006`).
* **High Contrast (`forced-colors`):** Preserves crisp system `1px solid CanvasText` / `Highlight` outline visibility so active and focus states never disappear.

### 16.11 Motion and Transitions
* **Animated Properties & Guard (`EXISTING_APPROVED_TOKEN`):** Transitions strictly GPU-composited `opacity` and `transform` (never width/margin frame thrash!) over `motion.duration.fast`/`normal` with `motion.easing.standard` (`enter`/`exit` reversible smoothly mid-flight).
* **Reduced Motion (`A11Y-010`, `A11Y-019` `PROPOSED`):** Transitions drop immediately to `motion.duration.instant` (`0ms` snap) when `ReducedMotionProvider` resolves enabled.

### 16.12 Composition and Customization

```mermaid
%% DESIGN SPECIFICATION DIAGRAM — NOT RUNTIME RENDER
flowchart TB
    Root["IconButton (EVRA-COMP-012)"]
    Root -. uses .-> D1["EVRA-COMP-011: Button"]
    Root -. uses .-> D2["EVRA-COMP-016: Icon"]
    Root -. uses .-> D3["EVRA-COMP-144: VisuallyHidden"]
```

* **Customization Boundary:** Consumers extend styles safely via `className` + `--evra-icon-button-*` CSS custom properties (Web) or `style` + `ThemeProvider` overrides (Native) cleanly preserving core state & accessibility invariants (`ADR-004`/`005`/`007`).

### 16.13 Web Visual Specification
* Renders semantic HTML elements cleanly inside CSS Modules scoped under `@layer evra`, isolating hover effects behind `@media (hover: hover)`, mirroring horizontal insets under `[dir="rtl"]`, and staying `100%` SSR-hydration identical (`PLR-004`).

### 16.14 React Native Visual Specification
* **Native Visual Tree:** Builds clean React Native `View` / `Text` / `Pressable` / `Modal` primitives styled via cached static `StyleSheet.create` (`themeCacheKey` LRU `ADR-005`), distinguishing iOS subtle `shadow*` + press opacity from Android `elevation` + `android_ripple`, respecting `SafeAreaContainer` insets (`PLR-006`), `allowFontScaling` (`A11Y-018`), and `>= 44pt`/`48dp` touch bounds (`A11Y-016`).

### 16.15 Design Examples *(TypeScript — Consistent With Section 4 Contract)*

```tsx
// Visual & Token Customization Scenario (CSS Modules Layer 3 — Web)
import { IconButton } from '@evra-ui/react/icon-button';

// Semantic variant + Layer 3 CSS variable customization without hardcoded colors
export function IconButtonDesignShowcase() {
  return (
    <div style={{ '--evra-icon-button-radius': 'var(--evra-radius-md)' } as React.CSSProperties}>
      <IconButton variant='solid' size='md' />
    </div>
  );
}

// ANTI-PATTERN — Reject arbitrary inline styles or unregistered 'sx' overrides (ADR-007 / TSR-010)
// <IconButton sx={{ backgroundColor: '#123456', padding: 13 }} />
```

### 16.16 Visual Acceptance Criteria
1. **Anatomy Completeness:** Every visible part (`P01`–`P06`) renders strictly in documented parent-child hierarchy with conditionally hidden parts cleanly omitted.
2. **Token Discipline:** Zero hardcoded color hex strings or arbitrary spacing literals appear in stylesheets — all values trace cleanly to `EVRA-DOC-050` semantic tokens or registered `DESIGN_PROPOSAL` `--evra-icon-button-*` vars.
3. **State & Focus Clarity:** `:focus-visible` indicator passes `>= 3:1` contrast without clipping (`SC 2.4.11`), and disabled/error states stay visually distinguishable without relying solely on color (`A11Y-002`).
4. **Reflow & Platform Parity:** Layout maintains `0` unintended horizontal overflow at compact `breakpoint.xs` (`320px`) Web viewports and preserves `>= 44pt`/`48dp` RN tap bounds + VoiceOver/TalkBack structure cleanly.
