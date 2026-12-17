# EVRA-COMP-140: FocusScope

## Document Governance Metadata

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-534` |
| **Title** | Component Specification: `FocusScope` (`EVRA-COMP-140`) |
| **Version** | `0.1.0` |
| **Status** | `READY_FOR_REVIEW` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Accessibility & Focus Infrastructure Lead |
| **Reviewer** | `Ezhil` *(Maintainer Review Gate)* |
| **Purpose** | Formal cross-platform engineering contract, TypeScript API, state machine, accessibility standard, token styling, and verification gates for `FocusScope`. |
| **Scope** | Architecture specification only for `EVRA-COMP-140` (`@evra-ui/core + @evra-ui/react + @evra-ui/native`) atop frozen baseline `EVRA-DOC-368`; excludes runtime source implementation. |
| **Related Documents** | [00-COMPONENT-SPECIFICATION-INDEX.md](../00-COMPONENT-SPECIFICATION-INDEX.md), [01-SPECIFICATION-DEPENDENCY-REGISTER.md](../99-registers/01-SPECIFICATION-DEPENDENCY-REGISTER.md), [02-M2-3-REQUIREMENTS-TRACEABILITY-MATRIX.md](../99-registers/02-M2-3-REQUIREMENTS-TRACEABILITY-MATRIX.md), [04-M2-2-5-FINAL-CANONICAL-COMPONENT-REGISTRY.md](../../02-component-inventory/05-frozen-inventory-baseline/04-M2-2-5-FINAL-CANONICAL-COMPONENT-REGISTRY.md) |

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
| **Architecture Classification (`ADR-003`)** | `HEADLESS_AND_STYLED` |
| **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| **Canonical Package Owner (`ADR-001`)** | `@evra-ui/core + @evra-ui/react + @evra-ui/native` |
| **Subpath Export Eligibility** | `@evra-ui/react/focus-scope` (client-only (`'use client'`)) & `@evra-ui/native/focus-scope` |
| **Related Components & Dependencies** | [`EVRA-COMP-138` (`PortalHost`)](../08-infrastructure/EVRA-COMP-138-portal-host.md) |
| **Absorbed Aliases (`EVRA-DOC-369`)** | `None` |
| **Retired Pre-v1 Synonyms (`EVRA-DOC-369`)** | `None` *(zero v1 runtime shims)* |
| **Owned Compound Subcomponents (`EVRA-DOC-370`)** | `None` *(no frozen M2.2.5 parent-owned subcomponent entries in `EVRA-DOC-370`)* |
| **Authoring Priority Proposal (`DEC-P3-M1-003`)** | `PROPOSED (Wave 1)` |

---

## 2. Purpose and Responsibility

### Primary Purpose
Traps keyboard Tab focus inside an active modal surface, manages initial autofocus targeting, background `inert` masking, and restores focus to trigger on unmount. Provides deterministic focus containment, loop wrapping, initial focus targeting, and mount/unmount focus restoration across overlays (`Dialog`, `Drawer`, `BottomSheet`, `Menu`, `Popover`) while coordinating WCAG `2.2` SC `2.4.11` Focus-Not-Obscured guarantees (`A11Y-007`, `A11Y-008`).

### Architectural Boundaries & Invariants
* **Ownership Boundary:** Owns DOM tabbable-node discovery, `Tab`/`Shift+Tab` focus trapping, `onMountAutoFocus`, and `onUnmountAutoFocus` restoration to the previously focused trigger element (`A11Y-007`, `A11Y-008`).
* **Explicit Non-Goals:** Does NOT implement visual overlay dimming (`Overlay`), DOM escape/outside dismissal (`DismissableLayer`), or layout styling (`0` emitted CSS).
* **Cross-Platform Fidelity:** Adapts cleanly to React Native `accessibilityViewIsModal` container containment + `AccessibilityInfo.setAccessibilityFocus` trigger restoration.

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
| **Accessibility** | Satisfies WCAG `2.2` `2.1.2` No Keyboard Trap (coordinated with `DismissableLayer` `Escape`), `2.4.3` Focus Order, `2.4.7`, `2.4.11` Focus-Not-Obscured, and `A11Y-007`/`A11Y-008` | Captures pre-open `document.activeElement`; checks `inert` fallback or focus sentinel redirection while scrolling focused element smoothly away from sticky headers (`2.4.11`) | Sets `accessibilityViewIsModal={Boolean(trapped)}` and restores screen-reader focus via `AccessibilityInfo.setAccessibilityFocus` on unmount |
| **Styling** | Semantic token roles (`@evra-ui/tokens`, `@evra-ui/theme`) | CSS Modules (`@layer evra`) + `--evra-focus-scope-*` vars | Zero visual styling (`StyleSheet` pass-through `display: contents`/transparent wrapper) |
| **Testing** | Vitest pure contract + StrictMode invariant checks | Vitest + RTL + `vitest-axe` + Playwright SSR/WCAG | Jest + RNTL verify `accessibilityViewIsModal` toggle + `AccessibilityInfo.setAccessibilityFocus` call on unmount |

---

## 4. Public API

* **Export Names:** Named `FocusScope` (`@evra-ui/react/focus-scope`, `@evra-ui/native/focus-scope`), compound members: None (single component surface); RSC entry: Client-only (`'use client'`) runtime DOM/Native focus lifecycle coordinator.
* **Required vs. Optional Props & `@default` Contracts:**

| Prop | Owner (`Shared`/`Web`/`Native`) | Type | Required | Default | Description |
|---|---|---|---|---|---|
| `trapped` | `Shared` | `boolean` | `No` | `false` | When `true`, restricts Tab navigation (Web) / AT swipe traversal (Native) inside scope bounds |
| `loop` | `Web` | `boolean` | `No` | `true` | Wraps `Tab` from last focusable element to first (and `Shift+Tab` in reverse) when `trapped={true}` |
| `restoreFocus` | `Shared` | `boolean` | `No` | `true` | Restores focus to previously active trigger (or `finalFocusRef`) cleanly upon unmount |
| `initialFocusRef` | `Shared` | `React.RefObject<unknown>` | `No` | `-` | Explicit target ref focused immediately on mount (`preventDefault` on `onMountAutoFocus` also cancels) |
| `finalFocusRef` | `Shared` | `React.RefObject<unknown>` | `No` | `-` | Explicit override element receiving focus on scope unmount when trigger was destroyed |
| `onMountAutoFocus` | `Web` | `(event: Event) => void` | `No` | `-` | Cancellable event fired before automatic initial focus moves into scope |
| `onUnmountAutoFocus` | `Web` | `(event: Event) => void` | `No` | `-` | Cancellable event fired before restoring focus upon unmount |
| `children` | `Shared` | `React.ReactNode` | `Yes` | `-` | Subtree wrapped in focus containment |

* **Children Contract:** Accepts any subtree (`React.ReactNode`); renders zero extra layout wrapper on Web if consumer supplies `asChild` or clean structural `<div data-evra-focus-scope>`.
* **Ref Forwarding Behavior (`CBR-009`–`010`):** Web forwards `ref` to Root `<div data-evra-focus-scope>` (`HTMLDivElement`); Native: Root RN `View` (`accessibilityViewIsModal` host).
* **Polymorphism & Generics (`ADR-007`, `CBR-011`, `CBR-016`):** Bounded `asChild` / `render` slot delegation (`ADR-007`, `CBR-011` `PROPOSED`).
* **Prohibited / Deprecated API Patterns:** Strictly prohibits unstandardized `sx` styling prop (`ADR-007`), component-prefixed props (`focusscopeSize`), Web `onPress` aliases, and pre-v1 retired names (`None`).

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

---

## 5. Events and Callbacks

| Callback | Platform Scope | Signature & Payload | Invocation Conditions & Ordering | Cancellation / Suppression (`FR-010`) |
|---|---|---|---|---|
| `onMountAutoFocus` | `Web` | `(event: Event) => void` | Fires inside mount effect before programmatic `.focus()`. Calling `event.preventDefault()` hands focus control to caller. | N/A |
| `onUnmountAutoFocus` | `Web` | `(event: Event) => void` | Fires synchronously during unmount cleanup prior to restoring trigger focus. | Calling `event.preventDefault()` skips restoration. |

---

## 6. State and Behavior

* **Internal State:** Registers scope handle on internal singleton FocusStack (`activeScopes[]`); pauses underlying scopes whenever a nested scope mounts on top.
* **External (Controlled) State:** `trapped` and `loop` props dynamically toggle active trap listeners without losing captured `previousFocusElement`.
* **Controlled vs. Uncontrolled Transitions & Mode-Switch Dev Guard (`FR-007`–`008`, `CBR-003`, `CBR-006`):**

| Current State | Event / Prop Condition | Next State | Callback / Side Effect |
|---|---|---|---|
| `Unmounted` | Scope mounts inside effect | `Paused / ActiveTop` | Pushes to FocusStack, saves trigger `activeElement`, focuses `initialFocusRef` or first tabbable |
| `ActiveTop` | Nested `FocusScope` mounts above it | `Paused` | Top scope yields trap events strictly to newer scope without losing trigger history |
| `ActiveTop` | Scope unmounts (`restoreFocus=true`) | `Restored` | Pops stack, resumes parent scope, restores focus to `finalFocusRef` or saved trigger (`A11Y-008`) |

* **Matrix of Special Component States:**
  * `Initial`: Focus moves cleanly into scope without page scroll jumps (`preventScroll: true` checked vs sticky headers for `SC 2.4.11`).
  * `Disabled`: `trapped={false}` keeps child traversal open inside non-modal popovers while still supporting `restoreFocus`.
  * `Read-Only`: N/A (headless focus guard).
  * `Loading`: If container has 0 tabbable nodes initially (async loading skeleton), focuses container (`tabIndex={-1}`) so Tab never escapes to `<body>`!
  * `Error / Invalid`: If captured `previousFocus` detached from DOM before close, falls back safely to `finalFocusRef` or `document.body` without throwing.
  * `Empty / Edge Cases`: Two modals stacked sequentially restore trigger B -> Modal A -> trigger A deterministically even under React 18+ `StrictMode` double-mount cleanup!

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

* **Target Standard (`DEC-P1-001`):** Web `WCAG 2.2 Level AA` + `WAI-ARIA 1.2 APG` | Native `React Native Accessibility API` (VoiceOver iOS + TalkBack Android). *(EVRA UI supplies accessible component defaults; final application conformance remains consumer-verified.)*

| Accessibility Dimension | Web Specification | Native Specification |
|---|---|---|
| **Semantic Role & Attributes** | Headless container wrapper (`data-evra-focus-scope`, zero forced ARIA widget role) | Headless RN `View` (`accessibilityViewIsModal={trapped}`) |
| **Accessible Name & Description** | Transparent to assistive naming | Transparent pass-through |
| **State & Value** | Marks external focus sentinels neutral (`aria-hidden='true'`, `tabIndex={-1}` fallback) | Modal containment boolean `accessibilityViewIsModal` |
| **Keyboard, Focus Order & Visibility** | Primary owner of `A11Y-007` trap/loop, `A11Y-008` restore, and `SC 2.4.11` scroll margin coordination | Restores screen reader focus via `AccessibilityInfo.setAccessibilityFocus` on unmount |
| **Target Geometry** | Zero geometry impact (`display: contents` compatible) | Zero layout hit impact |
| **Screen Reader & Live Updates** | Silent focus infrastructure | Silent focus infrastructure |
| **Motion, Contrast & Scaling** | Zero animations; focus scroll uses instant vs smooth respecting `ReducedMotionProvider` | Zero animations |

---

## 9. Styling and Theming

* **Layer 1 & 2 Design Token Dependencies (`@evra-ui/tokens` `ADR-006`):** None (`headless` focus guard emits zero visual colors or typography tokens).
* **Layer 3 Component CSS Variables (Web `@evra-ui/react`):** None (`0` CSS variables emitted).
* **Theme Modes (`light` / `dark` / `system`, `ADR-005`):** Semantic light/dark token pairs validated by `@evra-ui/theme` `calculateContrastRatio` (`>= 4.5:1` text, `>= 3:1` UI borders/focus rings) synchronized with pre-hydration SSR attribute resolution.
* **Variants, Sizes, Density & Slots:** Modes: `trapped` (`true`/`false`), `loop` (`true`/`false`), `restoreFocus` (`true`/`false`). Zero visual variants.
* **Style Customization API:** `className` + `--evra-focus-scope-*` CSS custom properties inside `@layer evra` CSS Modules (Web); `style` (`StyleProp<ViewStyle>`) + `ThemeProvider` token overrides (`ADR-005` — zero runtime CSS-in-JS or `sx`)
* **Native `StyleSheet` Responsibilities (`ADR-005`):** None — empty style pass-through (`box-none` touch compatibility).

---

## 10. Composition

* **Parent / Child & Compound Sub-Components:**
  * None — standalone primitive accepting `children` / named slots without compound context split.
* **Named Slots:** Single transparent `children` wrapper slot.
* **Provider & Infrastructure Dependencies:** [`EVRA-COMP-138` (`PortalHost`)](../08-infrastructure/EVRA-COMP-138-portal-host.md)
* **Composition Restrictions (`EVRA-DOC-043`):** Strictly downward DAG composition; circular nesting with peer containers is disallowed and detached subparts throw contextual development errors (`CBR-012`).

---

## 11. Validation and Error Handling

* **Input / Prop Validation & Dev Warnings (`DXR-008`, `NFR-026`):** Warns in development if `trapped={true}` contains zero focusable nodes and `initialFocusRef` is invalid.
* **Invalid Values & Boundary Conditions:** React StrictMode double-effect mount/unmount leaves global FocusStack clean (`len === 0` after unmount).
* **SSR / Failure Recovery Boundaries:** Zero module-scope `window`, `document`, or `matchMedia` dereferences during SSR (`PLR-004`–`006`); compatible with parent `EVRA-COMP-150` (`ErrorBoundary`) isolation.

---

## 12. Performance

* **Rendering & Re-Render Behavior:** Client-only (`'use client'`) runtime DOM/Native focus lifecycle coordinator; avoid unnecessary closure churn inside hot render paths and preserve stable prop references.
* **Large-Data / Virtualization / Lazy Loading:** Tabbable query computed lazily on `Tab` keydown or mount rather than running continuous DOM `MutationObserver` loops.
* **Bundle & Native Impact:** Tree-shakeable ESM/CJS subpath bundle `@evra-ui/react/focus-scope` and `@evra-ui/native/focus-scope` (memoized via 14-case canonical `themeCacheKey`); quantitative bundle/render targets remain `TARGET_PENDING` per `DEC-P1-002`.

---

## 13. Testing Strategy (`EVRA-ADR-010`)

* **Pure Unit & State Tests (`Vitest` Node):** Unit-test FocusStack push/pause/pop invariants under `StrictMode` double invocation (`NFR-003`).
* **Web Component & Interaction Tests (`Vitest + RTL`):** Verify `Tab`/`Shift+Tab` loop inside `Dialog`, stacked modal pauses outer trap, `finalFocusRef` wins when trigger unmounts, `2.4.11` sticky offset verification.
* **Web Accessibility Tests (`vitest-axe` + `Playwright`):** Zero critical/serious `vitest-axe` violations, WCAG `2.2 AA` keyboard focus order, `2.4.11` focus-not-obscured check, and `2.5.8` bounding-box check (`>= 24x24` CSS px or spacing).
* **Native Tests (`Jest + RNTL + Expo Metro`):** Jest + RNTL verify `accessibilityViewIsModal` toggle + `AccessibilityInfo.setAccessibilityFocus` call on unmount
* **Type-Level Tests (`tsc --skipLibCheck: false` + `attw`):** Strict verification of exported TS interfaces, `.d.mts`/`.d.cts` dual-format parity, ref types, and exclusion of `sx` / Web-only handlers on Native.
* **Visual / SSR / Consumer Tests (`apps/nextjs-demo`, `apps/expo-demo`):** SSR markup matches client hydration with zero flash-of-unstyled-theme (`ThemeInitScript`) and consistent theme switching.

---

## 14. Measurable Acceptance Criteria

| Criterion Domain | Verifiable Pass Condition | Verification Method |
|---|---|---|
| **Public API & Types** | `FocusScope` compiles cleanly with zero `any` leaks and accurate defaults in both `.d.mts` and `.d.cts` outputs | `tsc --noEmit` + `attw` + `Vitest` |
| **Behavior & State** | State transitions, `FR-010` disabled/loading suppression, and controlled/uncontrolled parity pass 100% | `Vitest` + `RTL` + `RNTL` |
| **Accessibility** | Zero critical/serious `vitest-axe` findings, complete keyboard path, and SC `2.4.11`/`2.5.8` + `A11Y-016` Native hitSlop compliance | `vitest-axe` + `Playwright` + manual audit |
| **Web & Next.js Compatibility** | Renders identically under Next.js SSR + client hydration with zero mismatch warnings | `apps/nextjs-demo` + Playwright |
| **Native & Expo Compatibility** | Bundles cleanly in Expo/Metro for `FocusScope` with static `StyleSheet` parity and valid VoiceOver/TalkBack semantics | `apps/expo-demo` + `RNTL` + `tsc` |
| **Styling & Theming** | Light/dark theme swaps update `--evra-focus-scope-*` / `StyleSheet` tokens deterministically while passing contrast checks | Token contrast tests + snapshots |
| **Testing & Documentation** | Exported props match `apps/docs` AST extraction (`docs:validate`) with runnable snippets | `docs:validate` CI gate |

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
