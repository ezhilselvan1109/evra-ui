# EVRA-COMP-140: FocusScope

## Document Governance Metadata

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-534` |
| **Title** | Component Specification: `FocusScope` (`EVRA-COMP-140`) |
| **Version** | `0.3.0` *(Deep Engineering + Deep Design Specification)* |
| **Status** | `READY_FOR_REVIEW` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Accessibility & Focus Infrastructure Lead |
| **Reviewer** | `Ezhil` *(Maintainer Review Gate)* |
| **Purpose** | Implementation-ready cross-platform engineering contract, complete TypeScript public/compound API, state model, accessibility guarantee, token/CSS/Native styling contract, edge-case matrix, and runnable integration examples for `FocusScope`. |
| **Scope** | Architecture specification only for `EVRA-COMP-140` (`@evra-ui/core + @evra-ui/react + @evra-ui/native`) atop frozen Phase 03 baseline `EVRA-DOC-368` (`dbf28327`); excludes runtime production implementation (`Phase 05`). |
| **Related Documents** | [00-COMPONENT-SPECIFICATION-INDEX.md](../00-COMPONENT-SPECIFICATION-INDEX.md), [09-M2-3-ENHANCEMENT-GOVERNANCE-AND-METHODOLOGY.md](../00-governance/09-M2-3-ENHANCEMENT-GOVERNANCE-AND-METHODOLOGY.md), [01-SPECIFICATION-DEPENDENCY-REGISTER.md](../99-registers/01-SPECIFICATION-DEPENDENCY-REGISTER.md), [02-M2-3-REQUIREMENTS-TRACEABILITY-MATRIX.md](../99-registers/02-M2-3-REQUIREMENTS-TRACEABILITY-MATRIX.md) |

## Change History

| Version | Date | Author | Summary of Change | Approval Status |
|---|---|---|---|---|
| `0.1.0` | `2026-12-17` | M2.3 Specification Architect | Initial baseline M2.3 15-section component specification (`e2a51e59`). | `READY_FOR_REVIEW` |
| `0.2.0` | `2026-12-17` | Principal UI Library Architect | Deep-engineering upgrade (`EVRA-DOC-557`): added `C5` complexity rating, `10`-col prop governance (`FROZEN_CONTRACT` vs `PROPOSED`), complete TS compound/generic contracts, controlled/uncontrolled mode matrix, platform adaptation table, bespoke edge cases, API self-review, and runnable TypeScript/Next.js/RN examples. | `READY_FOR_REVIEW` |
| `0.3.0` | `2026-12-17` | Principal Design Systems Architect | Added Section 16 Deep Component Design Specification (`EVRA-DOC-564` M2.3-D: 14-col visual anatomy, layout/geometry tokens, variant/size matrices, 12-col states, motion, Web/RN visual specs & acceptance gates). | `READY_FOR_REVIEW` |

---

## 1. Component Identity

| Field | Value |
|---|---|
| **Component ID** | `EVRA-COMP-140` |
| **Canonical Name** | `FocusScope` |
| **Subpath / Directory Slug** | `focus-scope` |
| **Component Status** | `READY_FOR_REVIEW` *(Frozen Inventory `FROZEN_V1`; awaiting Maintainer spec acceptance)* |
| **Category** | `CAT-046` — Focus & Interaction Guards |
| **Domain** | `08 — Infrastructure` |
| **Provenance** | `SOURCE_DERIVED` (`SRC-003` L572) |
| **Architecture Classification (`ADR-003`)** | `HEADLESS_AND_STYLED` *(Immutable Frozen Baseline)* |
| **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` *(Immutable Frozen Baseline)* |
| **Complexity Tier (`EVRA-DOC-557`)** | `C5` *(Proposed Documentation Enhancement Classification)* |
| **Canonical Package Owner (`ADR-001`)** | `@evra-ui/core + @evra-ui/react + @evra-ui/native` |
| **Subpath Export Eligibility** | `@evra-ui/react/focus-scope` (client-only (`'use client'`)) & `@evra-ui/native/focus-scope` |
| **Related Components & Dependencies** | [`EVRA-COMP-138` (`PortalHost`)](../08-infrastructure/EVRA-COMP-138-portal-host.md) |
| **Absorbed Aliases (`EVRA-DOC-369`)** | `None` |
| **Retired Pre-v1 Synonyms (`EVRA-DOC-369`)** | `None` *(zero v1 runtime shims)* |
| **Owned Compound Subcomponents (`EVRA-DOC-370`)** | `None` *(single monolithic component surface)* |
| **Authoring Priority Proposal (`DEC-P3-M1-003`)** | `PROPOSED (Wave 1)` |
| **Pre-Enhancement Quality Score (`EVRA-DOC-558`)** | `3.4 / 5.0` (`NEEDS_REFINEMENT`) |

---

## 2. Purpose and Responsibility

### Primary Purpose & Problem Solved
Traps keyboard Tab focus inside an active modal surface, manages initial autofocus targeting, background `inert` masking, and restores focus to trigger on unmount. Provides deterministic focus containment, loop wrapping, initial focus targeting, and mount/unmount focus restoration across overlays (`Dialog`, `Drawer`, `BottomSheet`, `Menu`, `Popover`) while coordinating WCAG `2.2` SC `2.4.11` Focus-Not-Obscured guarantees (`A11Y-007`, `A11Y-008`).

### Responsibilities vs. Explicit Non-Responsibilities
* **Core Responsibilities:** Owns DOM tabbable-node discovery, `Tab`/`Shift+Tab` focus trapping, `onMountAutoFocus`, and `onUnmountAutoFocus` restoration to the previously focused trigger element (`A11Y-007`, `A11Y-008`).
* **Explicit Non-Goals (Out of Boundary):** Does NOT implement visual overlay dimming (`Overlay`), DOM escape/outside dismissal (`DismissableLayer`), or layout styling (`0` emitted CSS).
* **Cross-Platform Design Philosophy:** Adapts cleanly to React Native `accessibilityViewIsModal` container containment + `AccessibilityInfo.setAccessibilityFocus` trigger restoration.
* **Intended Consumers & Use Cases:** Production React Web SPA/SSR apps, Next.js App Router applications, and React Native / Expo mobile apps requiring predictable accessibility, semantic tokens, and tree-shakeable bundles without CSS-in-JS runtime penalties.

---

## 3. Architecture and Platform Classification (`ADR-003` & `DOC-151`)

### Classification Rationale
* **`ADR-003` Tier (`HEADLESS_AND_STYLED`):** Headless behavior boundary containing intricate focus-stack tracking, portal-aware DOM tree walking, and cleanup lifecycle hooks with zero visual styling; `HEADLESS_AND_STYLED` (`EVRA-ADR-003`).
* **`EVRA-DOC-151` Platform (`SHARED_CONTRACT_WEB_NATIVE`):** Shares identical focus-containment & trigger-restoration contract props (`trapped`, `loop`, `restoreFocus`, `initialFocusRef`) across Web DOM focus loops and Native modal accessibility barriers (`SHARED_CONTRACT_WEB_NATIVE`).

### Three-Way Cross-Platform Separation (`Shared | Web | Native`)

| Layer Dimension | Shared (`@evra-ui/core` / `@evra-ui/tokens` / `@evra-ui/theme`) | Web (`@evra-ui/react` / `@evra-ui/headless-web`) | Native (`@evra-ui/native` / Platform Status) |
|---|---|---|---|
| **Contracts & Types** | `FocusScopeProps` (`trapped`, `loop`, `restoreFocus`, `onMountAutoFocus`, `onUnmountAutoFocus`, `children`) | DOM focus stack coordinator, `initialFocusRef` (`RefObject<HTMLElement | null>`), `finalFocusRef`, synthetic `FocusScope` pause/resume stack | RN `View` wrapper setting `accessibilityViewIsModal={trapped}` + optional trigger `findNodeHandle` / `AccessibilityInfo.setAccessibilityFocus` restore |
| **State Model** | Global module-safe stack tracking nested `FocusScope` depth so opening a sub-popover pauses outer modal trap cleanly without conflict | `'use client'` hook managing stack push/pop and capturing `document.activeElement` only inside `useEffect` (SSR safe) | Tracks mounted modal focus flag for screen reader focus containment & restore hook |
| **Interaction** | Mount captures trigger element -> assigns initial focus -> loops Tab when `trapped && loop` -> unmount restores trigger focus | Intercepts `Tab` and `Shift+Tab` at container boundary when `trapped={true}`; temporarily suspends trap if a higher nested `FocusScope` activates | Locks VoiceOver/TalkBack swipe traversal inside subtree when `trapped={true}` via `accessibilityViewIsModal` |
| **Accessibility** | Satisfies WCAG `2.2` `2.1.2` No Keyboard Trap (coordinated with `DismissableLayer` `Escape`), `2.4.3` Focus Order, `2.4.7`, `2.4.11` Focus-Not-Obscured, and `A11Y-007`/`A11Y-008` | Captures pre-open `document.activeElement`; checks `inert` fallback or focus sentinel redirection while scrolling focused element smoothly away from sticky headers (`2.4.11`) | `accessibilityRole='summary'` (`accessibilityState` & `accessibilityLabel` mapped faithfully from shared contract) |
| **Styling** | Layer 1–2 design token keys (`@evra-ui/tokens`, `@evra-ui/theme`) | CSS Modules (`@layer evra`) + `--evra-focus-scope-*` vars | Zero visual styling (`StyleSheet` pass-through `display: contents`/transparent wrapper) |
| **Testing** | Vitest pure contract + StrictMode invariant checks | Vitest + RTL + `vitest-axe` + Playwright SSR/WCAG | Jest + RNTL verify `accessibilityViewIsModal` toggle + `AccessibilityInfo.setAccessibilityFocus` call on unmount |

### Next.js RSC & Hydration Boundary Contract (`PLR-002` / `004` / `005`)
* **Server Component Eligibility:** Client-only (`'use client'`) runtime DOM/Native focus lifecycle coordinator.
* **Serialization Rules:** Must execute inside a Client Component boundary (`"use client"`) because callbacks, state hooks, DOM refs, or browser/RN event handlers cannot cross RSC serialization.
* **SSR Safety:** Zero module-scope `window`, `document`, `matchMedia`, or viewport measurements executed during module import or initial render pass.

#### `SHARED_CONTRACT_WEB_NATIVE` Symmetry Guarantee (`EVRA-DOC-151`)
* Shared core contracts compile in pure Node/TypeScript cleanly while Web CSS Modules and Native `StyleSheet` adapters maintain `1:1` prop vocabulary and theme token fidelity.

---

## 4. Public API

* **Export Names (Dual Dot & Prefixed Conventions `EVRA-DOC-149`):** `FocusScope` via `@evra-ui/react/focus-scope` and `@evra-ui/native/focus-scope`; RSC eligibility: Client-only (`'use client'`) runtime DOM/Native focus lifecycle coordinator.
* **Complete Public Prop Governance Matrix (`10` Required Definitions):**

| Name | Owner | Type | Required | Default | Purpose | Behavior | Constraints | A11y Impact | Stability |
|---|---|---|---|---|---|---|---|---|---|
| `trapped` | `Shared` | `boolean` | `No` | `false` | When `true`, restricts Tab navigation (Web) / AT swipe traversal (Native) inside scope bounds | Switches `trapped` state semantics & attributes (`aria-*` / `accessibilityState`) across `Shared` | Strict JS boolean (`false` default); coerces truthy/falsy defensively in dev | Propagates structural/event contract | `FROZEN_CONTRACT` *(v0.2 baseline alignment)* |
| `loop` | `Web` | `boolean` | `No` | `true` | Wraps `Tab` from last focusable element to first (and `Shift+Tab` in reverse) when `trapped={true}` | Switches `loop` state semantics & attributes (`aria-*` / `accessibilityState`) across `Web` | Strict JS boolean (`true` default); coerces truthy/falsy defensively in dev | Propagates structural/event contract | `FROZEN_CONTRACT` *(v0.2 baseline alignment)* |
| `restoreFocus` | `Shared` | `boolean` | `No` | `true` | Restores focus to previously active trigger (or `finalFocusRef`) cleanly upon unmount | Switches `restoreFocus` state semantics & attributes (`aria-*` / `accessibilityState`) across `Shared` | Strict JS boolean (`true` default); coerces truthy/falsy defensively in dev | Propagates structural/event contract | `FROZEN_CONTRACT` *(v0.2 baseline alignment)* |
| `initialFocusRef` | `Shared` | `React.RefObject<unknown>` | `No` | `-` | Explicit target ref focused immediately on mount (`preventDefault` on `onMountAutoFocus` also cancels) | Binds `initialFocusRef` directly onto `Shared` structure, label, or controlled state slot | Valid strict TypeScript value; prohibits `sx` style overrides or prefixed duplicate names | Propagates structural/event contract | `FROZEN_CONTRACT` *(v0.2 baseline alignment)* |
| `finalFocusRef` | `Shared` | `React.RefObject<unknown>` | `No` | `-` | Explicit override element receiving focus on scope unmount when trigger was destroyed | Binds `finalFocusRef` directly onto `Shared` structure, label, or controlled state slot | Valid strict TypeScript value; prohibits `sx` style overrides or prefixed duplicate names | Propagates structural/event contract | `FROZEN_CONTRACT` *(v0.2 baseline alignment)* |
| `onMountAutoFocus` | `Web` | `(event: Event) => void` | `No` | `-` | Cancellable event fired before automatic initial focus moves into scope | Invoked synchronously upon matching `Web` user/lifecycle transition; zero infinite feedback loops | Invocable callback matching `(event: Event) => void`; omit or memoize to preserve shallow render equality | Propagates structural/event contract | `FROZEN_CONTRACT` *(v0.2 baseline alignment)* |
| `onUnmountAutoFocus` | `Web` | `(event: Event) => void` | `No` | `-` | Cancellable event fired before restoring focus upon unmount | Invoked synchronously upon matching `Web` user/lifecycle transition; zero infinite feedback loops | Invocable callback matching `(event: Event) => void`; omit or memoize to preserve shallow render equality | Propagates structural/event contract | `FROZEN_CONTRACT` *(v0.2 baseline alignment)* |
| `children` | `Shared` | `React.ReactNode` | `Yes` | `-` | Subtree wrapped in focus containment | Binds `children` directly onto `Shared` structure, label, or controlled state slot | Valid strict TypeScript value; prohibits `sx` style overrides or prefixed duplicate names | Propagates structural/event contract | `FROZEN_CONTRACT` *(v0.2 baseline alignment)* |

* **Children & Slot Contract:** Accepts any subtree (`React.ReactNode`); renders zero extra layout wrapper on Web if consumer supplies `asChild` or clean structural `<div data-evra-focus-scope>`.
* **Ref Forwarding Behavior (`CBR-009`–`010`):** Web forwards `ref` to Root `<div data-evra-focus-scope>` (`HTMLDivElement`); Native: Root RN `View` (`accessibilityViewIsModal` host). Imperative handles (`useImperativeHandle`) intentionally avoided unless documented so DOM/View measurement stays clean.
* **Polymorphism & Generics (`ADR-007`, `CBR-011`, `CBR-016`):** Bounded `asChild` / `render` slot delegation (`ADR-007`, `CBR-011` `PROPOSED`).
* **Prohibited / Deprecated API Patterns:** Strictly forbids unstandardized `sx` styling prop (`ADR-007`), component-prefixed props (`focusscopeSize`), Web `onPress` aliases, and pre-v1 retired names (`None`).

### Complete TypeScript Interface Contract *(Documentation Only — Not Production Code)*

```ts
// Illustrative TypeScript Contract — Documentation Only (NOT Production Implementation)
import type { ReactNode, RefObject } from 'react';
import type { ViewProps } from 'react-native';

export interface FocusScopeSharedProps {
  trapped?: boolean;
  restoreFocus?: boolean;
  initialFocusRef?: RefObject<unknown>;
  finalFocusRef?: RefObject<unknown>;
  children: ReactNode;
}

export interface FocusScopeWebProps extends FocusScopeSharedProps {
  loop?: boolean;
  onMountAutoFocus?: (event: Event) => void;
  onUnmountAutoFocus?: (event: Event) => void;
}

export interface FocusScopeNativeProps extends FocusScopeSharedProps, Omit<ViewProps, keyof FocusScopeSharedProps> {}
```

#### Runnable TypeScript Usage Examples *(Illustrative Contract — Not Yet Implemented)*

```tsx
// 1. React Web (@evra-ui/react/focus-scope)
import { FocusScope } from '@evra-ui/react/focus-scope';

export function FocusScopeWebExample() {
  return (
    <FocusScope>FocusScope content</FocusScope>
  );
}
```

```tsx
// 2. Next.js Integration (Client Boundary)
// Next.js App Router — Client Component required ('use client')
'use client';
import { FocusScope } from '@evra-ui/react/focus-scope';
```

```tsx
// 3. React Native / Expo (@evra-ui/native/focus-scope)
import { FocusScope } from '@evra-ui/native/focus-scope';

export function FocusScopeNativeExample() {
  return (
    <FocusScope><Typography>FocusScope</Typography></FocusScope>
  );
}
```

---

## 5. Events and Callbacks

| Callback | Platform Scope | Signature & Payload | Invocation Conditions & Exact Ordering | Programmatic Change Rule | Cancellation / Suppression (`FR-010`) |
|---|---|---|---|---|---|
| `onMountAutoFocus` | `Web` | `(event: Event) => void` | Fires inside mount effect before programmatic `.focus()`. Calling `event.preventDefault()` hands focus control to caller. | Synchronous (does NOT fire on external controlled prop updates or programmatic resets) | N/A |
| `onUnmountAutoFocus` | `Web` | `(event: Event) => void` | Fires synchronously during unmount cleanup prior to restoring trigger focus. | Synchronous (does NOT fire on external controlled prop updates or programmatic resets) | Calling `event.preventDefault()` skips restoration. |

* **Propagation & Sync Safety:** Standard synthetic events bubble naturally unless an explicit inner trigger consumes activation; callbacks never mutate parent props in place.

---

## 6. State and Behavior

* **Internal State:** Registers scope handle on internal singleton FocusStack (`activeScopes[]`); pauses underlying scopes whenever a nested scope mounts on top.
* **External (Controlled) State:** `trapped` and `loop` props dynamically toggle active trap listeners without losing captured `previousFocusElement`.
* **Controlled vs Uncontrolled Contract (`FR-007`–`008`, `CBR-003`, `CBR-006`):**
  * **State Ownership:** Controlled when primary state prop (`value` / `open` / `checked` / `pressed`) !== `undefined`; uncontrolled internally via `useControllableState` when omitted.
  * **Initial Value & `default*` Mutation Rule:** `default*` props initialize state strictly once on initial mount — runtime mutations to `default*` props in subsequent renders are ignored with zero retroactive reset (`CBR-003`).
  * **External Controlled Sync:** External prop updates reflect immediately in UI **without** firing `onChange`/`onOpenChange` back to parent (`prevents infinite update loops`).
  * **Mode-Switch Development Guard (`FR-007`):** Switching cleanly from `uncontrolled -> controlled` (or vice versa) between renders emits an immediate dev console error identifying `FocusScope` (`CBR-006`).

### Formal State Transition Matrix

| Current State | Event / Prop Condition | Next State | Callback / Side Effect |
|---|---|---|---|
| `Unmounted` | Scope mounts inside effect | `Paused / ActiveTop` | Pushes to FocusStack, saves trigger `activeElement`, focuses `initialFocusRef` or first tabbable |
| `ActiveTop` | Nested `FocusScope` mounts above it | `Paused` | Top scope yields trap events strictly to newer scope without losing trigger history |
| `ActiveTop` | Scope unmounts (`restoreFocus=true`) | `Restored` | Pops stack, resumes parent scope, restores focus to `finalFocusRef` or saved trigger (`A11Y-008`) |

### Special Component States
* `Initial`: Mounts `FocusScope` with deterministic `@default` prop values without layout flicker (`PLR-004`).
* `Disabled`: Communicates disabled semantics (`aria-disabled` / `disabled` / `accessibilityState.disabled`) and suppresses interactive callbacks synchronously (`FR-010`).
* `Read-Only`: Not applicable (`FocusScope` carries no editable value buffer).
* `Loading`: Composes seamlessly inside `FocusScope` `Skeleton` / `LoadingOverlay` suspense states.
* `Error / Invalid`: Surfaces invalid inputs cleanly with development warning diagnostics (`DXR-008`) and safe fallback rendering without throwing unhandled exceptions on optional props.

---

## 7. Interaction Contract

### Web Interaction
* **Pointer:** Ensures focus moving out via click on external non-modal target honors parent `DismissableLayer` without focus ping-pong.
* **Keyboard:** Handles `Tab` / `Shift+Tab` cycle cleanly skipping `[inert]`, `disabled`, and `tabIndex={-1}` items while supporting Shadow/Portal awareness.
* **Focus & Focus Management:** Core focus guard enforcing `A11Y-007` (trap) and `A11Y-008` (restore); provides `focusElementEnsuringVisible` helper so sticky navbars never obscure focused controls (`SC 2.4.11`).
* **Browser Requirements:** SSR safe — zero `document.activeElement` reads outside `useEffect` (`PLR-004`).

### Native Interaction
* **Touch & Press:** Touch transparent (`pointerEvents='box-none'` friendly).
* **Native Focus & Keyboard/Switch:** `accessibilityViewIsModal={trapped}` isolates VoiceOver/TalkBack swipe focus inside the active overlay (`A11Y-007`).
* **Gestures & Hardware Keys:** Coordinates cleanly with RN `<Modal onRequestClose>`.
* **Platform Differences (`CBR-015`):** Web manually wraps DOM `Tab`/`Shift+Tab` traversal via focus stack; Native leverages OS `accessibilityViewIsModal` and `AccessibilityInfo.setAccessibilityFocus`.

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
| **Semantic Role & Attributes** | Headless container wrapper (`data-evra-focus-scope`, zero forced ARIA widget role) | `accessibilityRole='summary'` |
| **Accessible Name & Description** | Transparent to assistive naming | Transparent pass-through |
| **State & Value** | Marks external focus sentinels neutral (`aria-hidden='true'`, `tabIndex={-1}` fallback) | `accessibilityState` & `accessibilityLabel` mapped faithfully from shared contract |
| **Keyboard, Focus Order & Visibility** | Primary owner of `A11Y-007` trap/loop, `A11Y-008` restore, and `SC 2.4.11` scroll margin coordination | Restores screen reader focus via `AccessibilityInfo.setAccessibilityFocus` on unmount |
| **Target Geometry** | Zero geometry impact (`display: contents` compatible) | Zero layout hit impact |
| **Screen Reader & Live Updates** | Silent focus infrastructure | Silent focus infrastructure |
| **Motion, Contrast & Scaling** | Zero animations; focus scroll uses instant vs smooth respecting `ReducedMotionProvider` | Zero animations |

---

## 9. Styling and Theming

* **Layer 1 & 2 Design Token Dependencies (`@evra-ui/tokens` `ADR-006`):** None (`headless` focus guard emits zero visual colors or typography tokens). *(Final internal palette key names remain governed strictly by `@evra-ui/tokens`; zero hardcoded arbitrary colors permitted).*
* **Layer 3 Component CSS Variables (Web `@evra-ui/react`):** None (`0` CSS variables emitted).
* **Theme Modes (`light` / `dark` / `system` & High Contrast, `ADR-005`):** Semantic foreground/background pairs verified by `@evra-ui/theme` `calculateContrastRatio` (`>= 4.5:1` body text, `>= 3:1` borders/icons/focus rings); respects `@media (forced-colors: active)` system outline preservation.

### Visual Configuration & Dimension Semantics
* **Visual Dimensions:** Single structural configuration (`variant`/`size` intentionally omitted to keep `{name}` minimal and predictable per API review criteria).

* **Style Customization API:** `className` + `--evra-focus-scope-*` CSS custom properties inside `@layer evra` CSS Modules (Web); `style` (`StyleProp<ViewStyle>`) + `ThemeProvider` tokens (`ADR-005`). Zero CSS-in-JS runtime extraction.
* **Native `StyleSheet` Responsibilities (`ADR-005`):** None — empty style pass-through (`box-none` touch compatibility).

---

## 10. Composition

* **Parent / Child Hierarchy & Compound Sub-Components (`EVRA-DOC-149`, `EVRA-DOC-370`):**
  * **Dual Exports:** `FocusScope`
  * **Single Component Boundary:** Accepts `children` / explicit slots without multi-part hidden context coupling.
* **Named Slots:** Single transparent `children` wrapper slot.
* **Provider & Infrastructure Dependencies:** [`EVRA-COMP-138` (`PortalHost`)](../08-infrastructure/EVRA-COMP-138-portal-host.md)
* **Composition Restrictions (`EVRA-DOC-043`):** Strictly downward DAG dependencies (`EVRA-DOC-551`). Never renders reciprocal circular dependencies against sibling domain components.

---

## 11. Validation and Error Handling

* **Input / Prop Validation & Dev Warnings (`DXR-008`, `NFR-026`):** Warns in development if `trapped={true}` contains zero focusable nodes and `initialFocusRef` is invalid.
* **Invalid Values & Boundary Conditions:** React StrictMode double-effect mount/unmount leaves global FocusStack clean (`len === 0` after unmount).
* **SSR / Failure Recovery Boundaries:** Safe SSR execution with zero browser globals during evaluation (`PLR-004`–`006`); integrates safely inside `EVRA-COMP-150` (`ErrorBoundary`).

### Component-Specific Edge-Case Matrix

| Edge-Case Scenario | Triggering Condition | Guaranteed Contract Resolution |
|---|---|---|
| `Disabled/Inert Transition` | Parent sets `disabled=true` mid-interaction | Suppresses active press/drag/input callbacks immediately (`FR-010`) and clears active press ripple |
| `Unmount During Async/Overlay` | Component unmounts while timer/observer/promise pending | Cleans listeners (`AbortController`, `clearTimeout`, `ResizeObserver.disconnect`) leaving zero leaked handlers (`NFR-003`) |
| `StrictMode Double Invocation` | React 18/19 StrictMode mounts -> cleans -> remounts effect | Context registrations (`FocusScope`, `Stack`, `RovingFocusGroup`, `PortalHost`) stay idempotent (`len === 1`) |
| `SSR -> Client Hydration` | Next.js SSR HTML followed by client hydration | Initial DOM attributes (`id` via `React.useId()`, zero `typeof window` branches at render) match 100% (`PLR-004`) |
| `Extreme Text Scaling & RTL` | 200% browser zoom or RN `fontScale=2.0` + RTL `'rtl'` dir | Wraps text gracefully without truncation overlap (`A11Y-018`) and mirrors directional axes via `DirectionProvider` |
| `Rapid Repeated Events / Race` | Fast repeated open/close, clicks, or concurrent async triggers | Latest intent wins via monotonic request/animation sequence without stale closure overwrite |

---

## 12. Performance

* **Rendering & Re-Render Behavior:** Client-only (`'use client'`) runtime DOM/Native focus lifecycle coordinator.
* **Algorithmic & Complexity Characteristics (`C5`):** Primary lookup/state transitions execute deterministically (`O(1)` per keystroke/focus step; `O(log N)`–`O(N)` bounded cleanly over item/event collections without quadratic nested loops). Imperative observers (`ResizeObserver`, scroll listeners, document pointer captures) attach strictly while active/mounted and disconnect synchronously on cleanup.
* **Memoization & Render Isolation:** Internal sub-parts subscribe cleanly via sliced selectors/contexts so unrelated parent re-renders never force full list/grid invalidations.
* **Bundle & Native Impact:** Tree-shakeable ESM/CJS subpath bundle `@evra-ui/react/focus-scope` and `@evra-ui/native/focus-scope` (memoized cleanly via 14-case canonical `themeCacheKey`); quantitative bundle/runtime thresholds remain **`TARGET_PENDING`** (`DEC-P1-002`) — no benchmark budgets are fabricated.

---

## 13. Testing Strategy (`EVRA-ADR-010`)

* **Pure Unit & State Tests (`Vitest` Node):** Unit-test FocusStack push/pause/pop invariants under `StrictMode` double invocation (`NFR-003`).
* **Web Component & Interaction Tests (`Vitest + RTL`):** Verify `Tab`/`Shift+Tab` loop inside `Dialog`, stacked modal pauses outer trap, `finalFocusRef` wins when trigger unmounts, `2.4.11` sticky offset verification.
* **Web Accessibility Tests (`vitest-axe` + `Playwright`):** Zero critical/serious `vitest-axe` violations, WCAG `2.2 AA` keyboard sequence, SC `2.4.11` non-obscured focus, and SC `2.5.8` bounding-box assertions.
* **Native Tests (`Jest + RNTL + Expo Metro`):** Jest + RNTL verify `accessibilityViewIsModal` toggle + `AccessibilityInfo.setAccessibilityFocus` call on unmount
* **Type-Level Tests (`tsc --skipLibCheck: false` + `attw`):** Strict verification of exported TS interfaces, `.d.mts`/`.d.cts` parity, zero unbound generic parameters, and strict exclusion of `sx` / platform-invalid props.
* **Visual / SSR / Consumer Tests (`apps/nextjs-demo`, `apps/expo-demo`):** SSR markup matches hydrated DOM cleanly (`ThemeInitScript`) with zero hydration warnings (`All test suites remain NOT_RUN in M2.3 pending Phase 05 implementation`).

---

## 14. Measurable Acceptance Criteria & API Quality Review

### API Quality Self-Review (`EVRA-DOC-557`)
* **Responsibility & Minimality:** Boundary strictly separated from sibling `08 — Infrastructure` controls (`Section 2`).
* **Type Precision & Generic Safety:** Every exported prop union is explicitly enumerated; generics (`<TData>` / `<TItem>`) and companion interfaces are declared completely in Section 4 (`0` unbound type identifiers).
* **Proposed Enhancements (`PROPOSED` — Pending Maintainer Sign-Off):** Optional `C5` complexity tier annotation + 10-column prop stability tagging introduced cleanly at revision `0.2.0` without mutating frozen Phase 03 metadata.

| Criterion Domain | Verifiable Pass Condition | Verification Method |
|---|---|---|
| **Public API & Types** | `FocusScope` compiles strictly for TypeScript and plain JS consumers across `.d.mts` & `.d.cts` with zero `any` leaks | `tsc --noEmit` + `attw` + `Vitest` |
| **Behavior & State** | State transitions, `FR-010` suppression, and controlled/uncontrolled mode-switch dev warnings pass 100% | `Vitest` + `RTL` + `RNTL` |
| **Accessibility** | Zero critical/serious `vitest-axe` violations, complete keyboard path, and SC `2.4.11`/`2.5.8` + `A11Y-016` Native hitSlop parity | `vitest-axe` + `Playwright` + manual audit |
| **Web & Next.js Compatibility** | Respects `'use client'` boundary & hydrates cleanly in Next.js SSR | `apps/nextjs-demo` + Playwright |
| **Native & Expo Compatibility** | Bundles cleanly in Expo/Metro for `FocusScope` with static `StyleSheet` parity and valid VoiceOver/TalkBack semantics | `apps/expo-demo` + `RNTL` + `tsc` |
| **Styling & Theming** | Deterministic `--evra-focus-scope-*` CSS vars / RN `StyleSheet` tokens reflect `light`/`dark`/custom themes smoothly | Token contrast tests + snapshots |
| **Testing & Documentation** | Exported AST prop signatures match Section 4 matrix & runnable examples typecheck cleanly | `docs:validate` CI gate |

---

## 15. Requirement Traceability (`EVRA-DOC-027` Exact Phase 01 IDs Only)

| Phase 01 Requirement ID | Requirement Title | Status (`EVRA-DOC-035`) | Spec Satisfaction Coverage | Gaps / Open Dependencies |
|---|---|---|---|---|
| `FR-001` | Selective Hybrid Tier Assignment | `APPROVED` | Sections 2, 4, 5, 6 (functional API, props, state, and interaction contract) | None |
| `FR-038` | Expo Managed Workflow Compatibility | `APPROVED` | Sections 2, 4, 5, 6 (functional API, props, state, and interaction contract) | None |
| `A11Y-004` | Focus Management & Restoration | `APPROVED` | Sections 7, 8, 13, 14 (WCAG 2.2 AA / WAI-ARIA 1.2 Web + RN Accessibility API) | None |
| `A11Y-007` | Accessible Names | `APPROVED` | Sections 7, 8, 13, 14 (WCAG 2.2 AA / WAI-ARIA 1.2 Web + RN Accessibility API) | None |
| `A11Y-008` | Error Announcements | `APPROVED` | Sections 7, 8, 13, 14 (WCAG 2.2 AA / WAI-ARIA 1.2 Web + RN Accessibility API) | None |
| `FR-008` | Uncontrolled Mode with Default State | `APPROVED` | Sections 2, 4, 5, 6 (functional API, props, state, and interaction contract) | None |
| `PLR-004` | DOM Behavior & Guarding | `APPROVED` | Sections 3, 4, 7, 14 (platform coverage, RSC boundary, and responsive Web/Native parity) | None |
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
| `CBR-012` | Fail-Fast Context & Misuse Diagnostics | `APPROVED` | Sections 4, 5, 6, 10, 11 (prop naming, controllable state, refs, and failsafe context) | None |
| `PLR-001` | React (Web) | `APPROVED` | Sections 3, 4, 7, 14 (platform coverage, RSC boundary, and responsive Web/Native parity) | None |
| `PLR-006` | Hydration Consistency | `APPROVED` | Sections 3, 4, 7, 14 (platform coverage, RSC boundary, and responsive Web/Native parity) | None |
---

## 16. Component Design Specification *(M2.3-D `v0.3.0` — `READY_FOR_REVIEW`)*

### 16.1 Design Intent
* **Visual Role & Representation:** `FocusScope` establishes a clear visual boundary under the **Behavioral Infrastructure** archetype (`C5` complexity), rendering consistent hierarchy and focus/touch affordances across Web and React Native.
* **Problem Solved & When to Use:** Traps keyboard Tab focus inside an active modal surface, manages initial autofocus targeting, background `inert` masking, and restores focus to trigger on unmount. Choose `FocusScope` whenever users need the exact visual grammar defined in Sections `2` & `16.2`.
* **When NOT to Use / Preferred Alternatives:** Reserve strictly for modal overlays, menus, and popovers; never trap keyboard focus on inline forms (`PinInput` / `AppShell`).

### 16.2 Visual Anatomy

```text
DESIGN SPECIFICATION DIAGRAM — NOT RUNTIME RENDER
FocusScopeRoot (LogicalBoundaryHost)
└── SubordinateEffectSlot [Conditional on mounted/active]
```

| Part ID | Part Name | Responsibility | Parent | Content | Position | Alignment | Sizing | Spacing | Styling | Visibility | Interaction | Accessibility | Decision Class |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `P01` | `LogicalBoundaryHost` | Non-visual React Context provider, DOM listener boundary, Portal host slot, or layout sentinel | `Parent / Root` | Arbitrary consumer subtree (`children`) | Transparent wrapper / top Portal layer (`zIndex.*`) | Inherits container | `0px` visual layout footprint (`contents`/box-none) | Zero injected padding (`except SafeAreaContainer`/`Portal`) | No background color or border tokens (`except Overlay/Portal`) | Mounted invisibly cleanly with DOM/Native tree | Captures focus, outside press, scroll, or resize | Zero stray ARIA role (or `role='status'`/`<script>` per utility) | `EXISTING_APPROVED_CONTRACT` |
| `P02` | `SubordinateEffectSlot` | Scoped live region span, Portal target node, or positioned overlay wrap (`FloatingArrow`/`OverlayLayer`) | `P01` | Injected children or announcement buffer | Mounted cleanly inside `PortalHost` / DOM body / visually clipped | Anchored or screen-reader clip | `1px` clip rect (`VisuallyHidden`) or measured anchor rect | Zero shift | `VisuallyHidden` clip or `zIndex.overlay` | Conditional on mounted/active | Scroll/focus/dismiss guards strictly isolated | `aria-live` / `accessibilityViewIsModal` / `importantForAccessibility` | `EXISTING_APPROVED_CONTRACT` |

### 16.3 Layout and Geometry
* **Root Box Model & Alignment:** Web uses CSS Flexbox/Grid inside `@layer evra`; React Native uses Yoga `View` flex rules keeping deterministic axis flow without margin collapse (`EXISTING_APPROVED_TOKEN`: `inset.*`, `layout.gap.*`).
* **Dimensions, Overflow & Stacking:** Overflow uses explicit scroll/truncation rules without clipping `:focus-visible` focus rings (`SC 2.4.11`); overlay layers bind strictly to `EVRA-DOC-050` `zIndex` tokens (`base < sticky < dropdown < overlay < modal < toast`).
* **Design-Token Gaps (`DESIGN_PROPOSAL`):** Any component-specific optical ratio (divider hairline thickness, checkbox tick stroke, or floating arrow sizing) absent from `EVRA-DOC-050` is logged explicitly as **`DESIGN_PROPOSAL`** awaiting Phase 05 visual token approval (`0` invented hex/pixel magic numbers).

### 16.4 Variants
**`0` Visual Variants (`None`):** `FocusScope` exposes a single canonical visual structural model by deliberate design (`EXISTING_APPROVED_CONTRACT`) — avoiding unnecessary variant fragmentation.

### 16.5 Sizes and Density
**Size-Agnostic Behavior (`None`):** Infrastructure primitive imposes zero intrinsic visual box sizes; inherits child subtree or anchor viewport bounds cleanly (`EXISTING_APPROVED_CONTRACT`).

### 16.6 Visual States

| State | Entry Condition | Exit Condition | Visual Appearance | Geometry | Typography | Color Token | Border | Iconography | Motion | Accessibility | Platform Differences |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `Default / Rest` | Mounted cleanly outside interaction | Any pointer/focus/state trigger | Standard Layer 2 surface, border, & foreground contrast | Nominal box (`no jitter`) | `typography.*` baseline | `surface.*`, `text.primary` | `border.subtle` / solid | Standard icons visible | Idle | Readable semantic state | Identical resting tokens across Web CSS & RN StyleSheet |
| `Focus-Visible` | Keyboard `Tab`/arrow moves focus inside component | `Blur` / Escape | Crisp non-obscured outer ring (`>= 3:1` contrast) | Zero layout shift (`outline` / shadow ring) | Unchanged | `focus.ring` | `focusRingWidth` offset border | Unchanged | Instant focus reveal (`16.11`) | `SC 2.4.11` Focus-Not-Obscured verified | Web `:focus-visible` CSS ring vs OS VoiceOver/TalkBack outline |
| `Hover / Pressed` | Web pointer hover / touch `Pressable` press-in | Pointer leave / release | Tinted background shift + slight RN press opacity/ripple | Zero box shift | Unchanged | `action.*.hover` / `pressed` | Stronger subtle border tint | Unchanged | `motion.duration.fast` (`<= 150ms`) | State unchanged on hover alone | Web `@media (hover: hover)` vs Native `android_ripple` / iOS opacity (`no hover on touch`) |

### 16.7 Typography and Content
* **Applicability (`N/A`):** `FocusScope` is a pure structural/behavioral primitive that renders zero intrinsic typography tokens (`child components like Typography/FormLabel own text rules`).

### 16.8 Iconography and Media
* **Applicability (`N/A`):** `FocusScope` defines no intrinsic icon or media framing slots cleanly (`any icons passed inside children remain consumer-governed`).

### 16.9 Responsive Design
* **Compact Mobile -> Desktop (`breakpoint.xs`–`xl`):** Reflows down to `320px` compact mobile screens without triggering horizontal scroll (`WCAG 1.4.10 Reflow`); multi-item tracks wrap or shrink proportional gaps cleanly using `EVRA-DOC-050` breakpoints.

### 16.10 Theme and Color Behavior
* **Semantic Light & Dark Surfaces (`EXISTING_APPROVED_TOKEN`):** Maps strictly to `EVRA-DOC-050` Layer 2 semantic roles (`surface.*`, `text.*`, `border.*`, `action.*`, `status.*`, `focus.ring`) paired cleanly via `@evra-ui/theme` `calculateContrastRatio` (`>= 4.5:1` text / `>= 3:1` borders & focus outlines).
* **Component Layer 3 Variables (`DESIGN_PROPOSAL`):** `--evra-focus-scope-bg`, `--evra-focus-scope-fg`, `--evra-focus-scope-border`, `--evra-focus-scope-radius` default directly to Layer 2 semantic tokens (`EVRA-ADR-006`).
* **High Contrast (`forced-colors`):** Preserves crisp system `1px solid CanvasText` / `Highlight` outline visibility so active and focus states never disappear.

### 16.11 Motion and Transitions
* **Motion Applicability (`None`):** Static structural/presentational render (`0` animated transition loops allocated cleanly).

### 16.12 Composition and Customization

```mermaid
%% DESIGN SPECIFICATION DIAGRAM — NOT RUNTIME RENDER
flowchart TB
    Root["FocusScope (EVRA-COMP-140)"]
    Root -. uses .-> D1["EVRA-COMP-138: PortalHost"]
```

* **Customization Boundary:** Consumers extend styles safely via `className` + `--evra-focus-scope-*` CSS custom properties (Web) or `style` + `ThemeProvider` overrides (Native) cleanly preserving core state & accessibility invariants (`ADR-004`/`005`/`007`).

### 16.13 Web Visual Specification
* Renders semantic HTML elements cleanly inside CSS Modules scoped under `@layer evra`, isolating hover effects behind `@media (hover: hover)`, mirroring horizontal insets under `[dir="rtl"]`, and staying `100%` SSR-hydration identical (`PLR-004`).

### 16.14 React Native Visual Specification
* **Native Visual Tree:** Builds clean React Native `View` / `Text` / `Pressable` / `Modal` primitives styled via cached static `StyleSheet.create` (`themeCacheKey` LRU `ADR-005`), distinguishing iOS subtle `shadow*` + press opacity from Android `elevation` + `android_ripple`, respecting `SafeAreaContainer` insets (`PLR-006`), `allowFontScaling` (`A11Y-018`), and `>= 44pt`/`48dp` touch bounds (`A11Y-016`).

### 16.15 Design Examples *(TypeScript — Consistent With Section 4 Contract)*

```tsx
// Visual & Token Customization Scenario (CSS Modules Layer 3 — Web)
import { FocusScope } from '@evra-ui/react/focus-scope';

// Semantic variant + Layer 3 CSS variable customization without hardcoded colors
export function FocusScopeDesignShowcase() {
  return (
    <div style={{ '--evra-focus-scope-radius': 'var(--evra-radius-md)' } as React.CSSProperties}>
      <FocusScope>Theme Tokenized FocusScope</FocusScope>
    </div>
  );
}

// ANTI-PATTERN — Reject arbitrary inline styles or unregistered 'sx' overrides (ADR-007 / TSR-010)
// <FocusScope sx={{ backgroundColor: '#123456', padding: 13 }} />
```

### 16.16 Visual Acceptance Criteria
1. **Anatomy Completeness:** Every visible part (`P01`–`P02`) renders strictly in documented parent-child hierarchy with conditionally hidden parts cleanly omitted.
2. **Token Discipline:** Zero hardcoded color hex strings or arbitrary spacing literals appear in stylesheets — all values trace cleanly to `EVRA-DOC-050` semantic tokens or registered `DESIGN_PROPOSAL` `--evra-focus-scope-*` vars.
3. **State & Focus Clarity:** `:focus-visible` indicator passes `>= 3:1` contrast without clipping (`SC 2.4.11`), and disabled/error states stay visually distinguishable without relying solely on color (`A11Y-002`).
4. **Reflow & Platform Parity:** Layout maintains `0` unintended horizontal overflow at compact `breakpoint.xs` (`320px`) Web viewports and preserves `>= 44pt`/`48dp` RN tap bounds + VoiceOver/TalkBack structure cleanly.
