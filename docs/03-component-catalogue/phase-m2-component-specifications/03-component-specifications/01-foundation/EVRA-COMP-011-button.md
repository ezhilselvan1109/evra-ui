# EVRA-COMP-011: Button

## Document Governance Metadata

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-405` |
| **Title** | Component Specification: `Button` (`EVRA-COMP-011`) |
| **Version** | `0.1.0` |
| **Status** | `READY_FOR_REVIEW` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Foundation Interaction Architect |
| **Reviewer** | `Ezhil` *(Maintainer Review Gate)* |
| **Purpose** | Formal cross-platform engineering contract, TypeScript API, state machine, accessibility standard, token styling, and verification gates for `Button`. |
| **Scope** | Architecture specification only for `EVRA-COMP-011` (`@evra-ui/core + @evra-ui/react + @evra-ui/native`) atop frozen baseline `EVRA-DOC-368`; excludes runtime source implementation. |
| **Related Documents** | [00-COMPONENT-SPECIFICATION-INDEX.md](../00-COMPONENT-SPECIFICATION-INDEX.md), [01-SPECIFICATION-DEPENDENCY-REGISTER.md](../99-registers/01-SPECIFICATION-DEPENDENCY-REGISTER.md), [02-M2-3-REQUIREMENTS-TRACEABILITY-MATRIX.md](../99-registers/02-M2-3-REQUIREMENTS-TRACEABILITY-MATRIX.md), [04-M2-2-5-FINAL-CANONICAL-COMPONENT-REGISTRY.md](../../02-component-inventory/05-frozen-inventory-baseline/04-M2-2-5-FINAL-CANONICAL-COMPONENT-REGISTRY.md) |

---

## 1. Component Identity

| Field | Value |
|---|---|
| **Component ID** | `EVRA-COMP-011` |
| **Canonical Name** | `Button` |
| **Subpath / Directory Slug** | `button` |
| **Component Status** | `READY_FOR_REVIEW` *(Frozen Inventory `FROZEN_V1`; awaiting Maintainer spec acceptance)* |
| **Category** | `CAT-003` — Buttons |
| **Domain** | `01 — Foundation` |
| **Provenance** | `SOURCE_DERIVED` (`SRC-003` L125, L317, L652, L764) |
| **Architecture Classification (`ADR-003`)** | `STYLED_WITH_BASIC_BEHAVIOR` |
| **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| **Canonical Package Owner (`ADR-001`)** | `@evra-ui/core + @evra-ui/react + @evra-ui/native` |
| **Subpath Export Eligibility** | `@evra-ui/react/button` (client-only (`'use client'`)) & `@evra-ui/native/button` |
| **Related Components & Dependencies** | [`EVRA-COMP-016` (`Icon`)](../01-foundation/EVRA-COMP-016-icon.md) |
| **Absorbed Aliases (`EVRA-DOC-369`)** | `None` |
| **Retired Pre-v1 Synonyms (`EVRA-DOC-369`)** | `None` *(zero v1 runtime shims)* |
| **Owned Compound Subcomponents (`EVRA-DOC-370`)** | `None` *(no frozen M2.2.5 parent-owned subcomponent entries in `EVRA-DOC-370`)* |
| **Authoring Priority Proposal (`DEC-P3-M1-003`)** | `PROPOSED (Wave 1)` |

---

## 2. Purpose and Responsibility

### Primary Purpose
Primary action trigger supporting variants, sizes, disabled/loading suppression, and start/end icons. Provides EVRA UI's foundational accessible trigger control unifying visual variants, loading indicators, icon slots, disabled/busy suppression (`FR-010`), and idiomatic `onClick` (Web) / `onPress` (Native) contracts (`ADR-007`).

### Architectural Boundaries & Invariants
* **Ownership Boundary:** Owns interactive trigger styling (`solid`, `outline`, `ghost`, `soft`), size scale (`sm`, `md`, `lg`), dual icon slots, and synchronous `loading` / `disabled` event suppression (`FR-010`).
* **Explicit Non-Goals:** Does NOT implement toggle selection state (`ToggleButton`), group roving focus (`ButtonGroup`), split menu popovers (`SplitButton`), or anchor navigation (`Link`).
* **Cross-Platform Fidelity:** Strictly preserves platform-idiomatic handlers (`onClick` on `@evra-ui/react` vs `onPress` on `@evra-ui/native` — never forces Web `onPress`).

---

## 3. Architecture and Platform Classification (`ADR-003` & `DOC-151`)

### Classification Rationale
* **`ADR-003` Tier (`STYLED_WITH_BASIC_BEHAVIOR`):** Manages press/active visual states, busy spinner coordination, keyboard Enter/Space parity, and `disabled || loading` suppression without needing full external `useControllableState` widget complexity; matches `STYLED_WITH_BASIC_BEHAVIOR` (`EVRA-ADR-003`).
* **`EVRA-DOC-151` Platform (`SHARED_CONTRACT_WEB_NATIVE`):** Shares identical visual tokens, variants, sizes, and `disabled`/`loading` state rules across HTML `<button>` and RN `Pressable` while isolating `onClick` vs `onPress`; `SHARED_CONTRACT_WEB_NATIVE` (`EVRA-DOC-151`).

### Three-Way Cross-Platform Separation (`Shared | Web | Native`)

| Layer Dimension | Shared (`@evra-ui/core` / `@evra-ui/tokens` / `@evra-ui/theme`) | Web (`@evra-ui/react` / `@evra-ui/headless-web`) | Native (`@evra-ui/native` / Platform Status) |
|---|---|---|---|
| **Contracts & Types** | `ButtonSharedProps` (`variant`, `color`, `size`, `disabled`, `loading`, `loadingText`, `startIcon`, `endIcon`, `fullWidth`) | `ButtonWebProps` extending `ComponentPropsWithoutRef<'button'>` (`onClick`, `type`, `asChild`) | `ButtonNativeProps` extending RN `PressableProps` (`onPress`, `onLongPress`, `hitSlop`, `style`) |
| **State Model** | Computed `isInert = Boolean(disabled || loading)` invariant governing interaction suppression and busy semantics | `'use client'` interactive component preserving safe initial SSR render (`aria-disabled` / `disabled` markup matches hydration) | RN `Pressable` pressed/focused/disabled state callback mapped cleanly to `StyleSheet` rules |
| **Interaction** | Press triggers action callback unless `disabled` or `loading` is `true` (`FR-010`) | Native `<button>` click, `Enter` & `Space` keydown activation, `:focus-visible` `>= 3:1` focus indicator (`SC 2.4.11`) | `Pressable` `onPress` + auto-computed `hitSlop` ensuring `>= 44x44pt` (iOS) / `>= 48x48dp` (Android) touch bounds (`A11Y-016`) |
| **Accessibility** | Role `button`, busy vs disabled distinction (`aria-disabled`/`aria-busy` vs `accessibilityState={{ disabled, busy }}`), contrast `>= 4.5:1` label & `>= 3:1` outline/focus border | Emits `<button type='button'>` by default (preventing accidental form submission), `aria-busy={loading}`, optional `aria-disabled` mode | Emits `accessibilityRole='button'`, `accessibilityState={{ disabled: isInert, busy: loading }}`, `allowFontScaling={true}` |
| **Styling** | Semantic token roles (`@evra-ui/tokens`, `@evra-ui/theme`) | CSS Modules (`@layer evra`) + `--evra-button-*` vars | Static `StyleSheet.create` size/variant styles cached by `themeCacheKey` + `Pressable` opacity/scale press state |
| **Testing** | Vitest pure contract + StrictMode invariant checks | Vitest + RTL + `vitest-axe` + Playwright SSR/WCAG | Jest + RNTL press, `loading` suppression, `hitSlop`, `accessibilityState`, and `allowFontScaling` tests |

---

## 4. Public API

* **Export Names:** Named `Button` (`@evra-ui/react/button`, `@evra-ui/native/button`), compound members: None (single component surface); RSC entry: Client-only (`'use client'`) interactive trigger (`onClick` / press states); not re-exported from `@evra-ui/react/server`.
* **Required vs. Optional Props & `@default` Contracts:**

| Prop | Owner (`Shared`/`Web`/`Native`) | Type | Required | Default | Description |
|---|---|---|---|---|---|
| `variant` | `Shared` | `'solid' \| 'outline' \| 'soft' \| 'ghost'` | `No` | `'solid'` | Visual treatment hierarchy (`ADR-006` semantic contrast pairs) |
| `color` | `Shared` | `'primary' \| 'neutral' \| 'danger' \| 'success'` | `No` | `'primary'` | Semantic palette intent applied to surface/text tokens |
| `size` | `Shared` | `'sm' \| 'md' \| 'lg'` | `No` | `'md'` | Height, horizontal padding, and font scale (`md` >= 36px Web / `sm` padded for `2.5.8`) |
| `disabled` | `Shared` | `boolean` | `No` | `false` | Prevents press activation and communicates disabled state to AT (`FR-010`) |
| `loading` | `Shared` | `boolean` | `No` | `false` | Replaces/anchors loading indicator, sets busy semantics, suppresses action handlers (`FR-010`) |
| `loadingText` | `Shared` | `string` | `No` | `-` | Optional label displayed alongside spinner during `loading={true}` |
| `startIcon` | `Shared` | `React.ReactNode` | `No` | `-` | Leading icon rendered before `children` |
| `endIcon` | `Shared` | `React.ReactNode` | `No` | `-` | Trailing icon rendered after `children` |
| `fullWidth` | `Shared` | `boolean` | `No` | `false` | Stretches trigger to `100%` of parent container width |
| `type` | `Web` | `'button' \| 'submit' \| 'reset'` | `No` | `'button'` | Native HTML button type (`'button'` prevents unintended `<form>` submit) |
| `onClick` | `Web` | `React.MouseEventHandler<HTMLButtonElement>` | `No` | `-` | Web press handler suppressed when `disabled || loading` |
| `onPress` | `Native` | `PressableProps['onPress']` | `No` | `-` | React Native press handler (`ADR-007`) suppressed when `disabled || loading` |
| `hitSlop` | `Native` | `Insets \| number` | `No` | `Auto >= 44pt/48dp` | Minimum touch target expansion when `size='sm'` renders under platform floor (`A11Y-016`) |

* **Children Contract:** Accepts `React.ReactNode` label on Web; on React Native string/number `children` automatically wrap inside styled internal `<Typography>` matching button foreground color tokens.
* **Ref Forwarding Behavior (`CBR-009`–`010`):** Web forwards `ref` to Underlying `HTMLButtonElement` (or child element when `asChild` renders custom link wrapper); Native: Underlying RN `View` (`Pressable` host ref).
* **Polymorphism & Generics (`ADR-007`, `CBR-011`, `CBR-016`):** Bounded `asChild` / `render` slot delegation (`ADR-007`, `CBR-011` `PROPOSED`).
* **Prohibited / Deprecated API Patterns:** Strictly prohibits unstandardized `sx` styling prop (`ADR-007`), component-prefixed props (`buttonSize`), Web `onPress` aliases, and pre-v1 retired names (`None`).

```ts
// Illustrative TypeScript Contract — Documentation Only (NOT Production Implementation)
import type { ReactNode, ComponentPropsWithoutRef, MouseEventHandler } from 'react';
import type { Insets, PressableProps, StyleProp, ViewStyle } from 'react-native';

export type ButtonVariant = 'solid' | 'outline' | 'soft' | 'ghost';
export type ButtonColor = 'primary' | 'neutral' | 'danger' | 'success';
export type ButtonSize = 'sm' | 'md' | 'lg';

export interface ButtonSharedProps {
  variant?: ButtonVariant;
  color?: ButtonColor;
  size?: ButtonSize;
  disabled?: boolean;
  loading?: boolean;
  loadingText?: string;
  startIcon?: ReactNode;
  endIcon?: ReactNode;
  fullWidth?: boolean;
  children?: ReactNode;
}

export interface ButtonWebProps
  extends ButtonSharedProps,
    Omit<ComponentPropsWithoutRef<'button'>, keyof ButtonSharedProps> {
  type?: 'button' | 'submit' | 'reset';
  asChild?: boolean;
  onClick?: MouseEventHandler<HTMLButtonElement>;
  className?: string;
}

export interface ButtonNativeProps
  extends ButtonSharedProps,
    Omit<PressableProps, keyof ButtonSharedProps | 'style'> {
  hitSlop?: Insets | number;
  style?: StyleProp<ViewStyle>;
}
```

---

## 5. Events and Callbacks

| Callback | Platform Scope | Signature & Payload | Invocation Conditions & Ordering | Cancellation / Suppression (`FR-010`) |
|---|---|---|---|---|
| `onClick` | `Web` | `(event: React.MouseEvent<HTMLButtonElement>) => void` | Fires synchronously on pointer click or `Enter`/`Space` activation. | Suppressed & `event.preventDefault()` called if `disabled || loading` (`FR-010`). |
| `onPress` | `Native` | `(event: GestureResponderEvent) => void` | Fires upon `Pressable` touch release inside hit bounds. | Suppressed completely (`disabled={isInert}`) if `disabled || loading` (`FR-010`). |
| `onLongPress` | `Native` | `(event: GestureResponderEvent) => void` | Optional RN long-press handler passed to `Pressable`. | Suppressed when `disabled || loading`. |

---

## 6. State and Behavior

* **Internal State:** Transient `:hover` / `:active` (Web) and `pressed` state (`Pressable` render-prop callback on Native) driving background/opacity tokens.
* **External (Controlled) State:** Stateless action trigger; parent application controls `disabled` and async `loading` booleans.
* **Controlled vs. Uncontrolled Transitions & Mode-Switch Dev Guard (`FR-007`–`008`, `CBR-003`, `CBR-006`):**

| Current State | Event / Prop Condition | Next State | Callback / Side Effect |
|---|---|---|---|
| `Idle` | Pointer down / Space keydown | `Pressed` | Applies `--evra-button-active-bg` / RN pressed opacity |
| `Pressed` | Pointer up / Enter keydown (if `!disabled && !loading`) | `Idle` | Invokes `onClick` (Web) or `onPress` (Native) |
| `Idle` | `loading` transitions `false -> true` | `Busy (Inert)` | Mounts loading indicator, sets `aria-busy='true'`, blocks further presses (`FR-010`) |
| `Idle` | `disabled` becomes `true` | `Disabled (Inert)` | Applies disabled contrast tokens, sets `disabled` / `accessibilityState.disabled=true` |

* **Matrix of Special Component States:**
  * `Initial`: Default `variant='solid'`, `color='primary'`, `size='md'`, `type='button'`.
  * `Disabled`: Pointer cursor `not-allowed` / non-clickable; all click/press handlers strictly suppressed (`FR-010`).
  * `Read-Only`: N/A (action triggers have no read-only edit state).
  * `Loading`: Maintains horizontal width when no `loadingText` is set to avoid layout shift; sets `aria-busy='true'` and suppresses `onClick`/`onPress`.
  * `Error / Invalid`: Use `color='danger'` for destructive intent (semantic confirmation belongs in parent `AlertDialog`).
  * `Empty / Edge Cases`: Prevents double-submit race conditions by blocking synchronous rapid clicks while `loading={true}`.

---

## 7. Interaction Contract

### Web Interaction
* **Pointer:** Triggers on primary mouse click; ignores pointer presses while `disabled || loading`; shows subtle hover background on pointer devices (`@media (hover: hover)`).
* **Keyboard:** `Enter` fires `onClick` on keydown; `Space` activates on keyup (cancels if focus moves off element before keyup); `Tab` enters/exits normally.
* **Focus & Focus Management:** Renders crisp `>= 3:1` `:focus-visible` outline (`SC 2.4.11`); stays focusable when `loading` so screen readers do not lose focus unexpectedly.
* **Browser Requirements:** No DOM globals read at module evaluation; safe in Next.js App Router `'use client'` boundaries.

### Native Interaction
* **Touch & Press:** Uses RN `Pressable` with platform feedback; automatically expands `hitSlop` on `'sm'` size to satisfy `>= 44x44pt` iOS / `>= 48x48dp` Android (`A11Y-016`).
* **Native Focus & Keyboard/Switch:** Focusable by VoiceOver/TalkBack swipe navigation (`accessible={true}`); hardware keyboard Return triggers `onPress` via RN focusable pressable.
* **Gestures & Hardware Keys:** Supports `onLongPress` pass-through; ignores swipe-out release.
* **Platform Differences (`CBR-015`):** Web exposes `type='submit'` and `onClick`; Native exposes `onPress`, `onLongPress`, and `hitSlop`.

---

## 8. Accessibility

* **Target Standard (`DEC-P1-001`):** Web `WCAG 2.2 Level AA` + `WAI-ARIA 1.2 APG` | Native `React Native Accessibility API` (VoiceOver iOS + TalkBack Android). *(EVRA UI supplies accessible component defaults; final application conformance remains consumer-verified.)*

| Accessibility Dimension | Web Specification | Native Specification |
|---|---|---|
| **Semantic Role & Attributes** | Native `<button>` element (`role='button'` implicit); uses `aria-disabled` only when focus preservation on disabled action is explicitly requested | `accessibilityRole='button'` |
| **Accessible Name & Description** | Text `children` or explicit `aria-label` (required if label is visually hidden; `IconButton` handles icon-only checks) | Extracted string `children` or explicit `accessibilityLabel` + `accessibilityHint` |
| **State & Value** | `disabled` or `aria-disabled='true'`, plus `aria-busy='true'` when `loading={true}` | `accessibilityState={{ disabled: isInert, busy: loading }}` |
| **Keyboard, Focus Order & Visibility** | Standard Tab sequence; `:focus-visible` outline `>= 3:1` contrast (`SC 2.4.11`) | VoiceOver / TalkBack focusable element with clear label read once (spinner marked `importantForAccessibility='no'`) |
| **Target Geometry** | `sm` = `32px` min-height + recommended spacing >= 24px (`SC 2.5.8`); `md` (`40px`) and `lg` (`48px`) exceed 24x24px natively | `hitSlop` auto-expanded on `'sm'` so tap area >= `44x44pt` (iOS) / `48x48dp` (Android) (`A11Y-016`) |
| **Screen Reader & Live Updates** | Consumer optional `loadingText` changes announced politely inside parent status region when needed | `loadingText` fallback avoids abrupt focus loss |
| **Motion, Contrast & Scaling** | Loading spinner respects `prefers-reduced-motion` (`ReducedMotionProvider`) | Spinner rotation stops or switches to static pulse under `AccessibilityInfo.isReduceMotionEnabled`; `allowFontScaling` preserved (`A11Y-018`) |

---

## 9. Styling and Theming

* **Layer 1 & 2 Design Token Dependencies (`@evra-ui/tokens` `ADR-006`):** `color.accent.*`, `color.danger.*`, `color.success.*`, `color.neutral.*`, `color.fg.onSolid`, `radius.md`, `space.*`, `font.weight.medium`.
* **Layer 3 Component CSS Variables (Web `@evra-ui/react`):** `--evra-button-bg`, `--evra-button-bg-hover`, `--evra-button-bg-active`, `--evra-button-fg`, `--evra-button-border`, `--evra-button-radius`, `--evra-button-height` inside `@layer evra`.
* **Theme Modes (`light` / `dark` / `system`, `ADR-005`):** Semantic light/dark token pairs validated by `@evra-ui/theme` `calculateContrastRatio` (`>= 4.5:1` text, `>= 3:1` UI borders/focus rings) synchronized with pre-hydration SSR attribute resolution.
* **Variants, Sizes, Density & Slots:** `4` variants (`solid`, `outline`, `soft`, `ghost`) x `4` colors (`primary`, `neutral`, `danger`, `success`) x `3` sizes (`sm`, `md`, `lg`) + `loading` & `disabled` states.
* **Style Customization API:** `className` + `--evra-button-*` CSS custom properties inside `@layer evra` CSS Modules (Web); `style` (`StyleProp<ViewStyle>`) + `ThemeProvider` token overrides (`ADR-005` — zero runtime CSS-in-JS or `sx`)
* **Native `StyleSheet` Responsibilities (`ADR-005`):** Static `StyleSheet.create` for `row`, `center`, size padding constants, and `themeCacheKey`-indexed variant color styles.

---

## 10. Composition

* **Parent / Child & Compound Sub-Components:**
  * None — standalone primitive accepting `children` / named slots without compound context split.
* **Named Slots:** `startIcon`, `endIcon`, and `children` label slot (plus automatic internal spinner slot when `loading={true}`).
* **Provider & Infrastructure Dependencies:** [`EVRA-COMP-016` (`Icon`)](../01-foundation/EVRA-COMP-016-icon.md)
* **Composition Restrictions (`EVRA-DOC-043`):** Strictly downward DAG composition; circular nesting with peer containers is disallowed and detached subparts throw contextual development errors (`CBR-012`).

---

## 11. Validation and Error Handling

* **Input / Prop Validation & Dev Warnings (`DXR-008`, `NFR-026`):** Warns in development if Web `<Button>` renders icon-only children without `aria-label` (recommending `EVRA-COMP-012` `IconButton`), or if `onPress` is mistakenly passed to `@evra-ui/react` `<Button>` (`ADR-007`).
* **Invalid Values & Boundary Conditions:** Coerces unknown `size`/`variant` to `'md'`/`'solid'` safely with dev warning; trims extraneous whitespace around `loadingText`.
* **SSR / Failure Recovery Boundaries:** Zero module-scope `window`, `document`, or `matchMedia` dereferences during SSR (`PLR-004`–`006`); compatible with parent `EVRA-COMP-150` (`ErrorBoundary`) isolation.

---

## 12. Performance

* **Rendering & Re-Render Behavior:** Client-only (`'use client'`) interactive trigger (`onClick` / press states); not re-exported from `@evra-ui/react/server`; avoid unnecessary closure churn inside hot render paths and preserve stable prop references.
* **Large-Data / Virtualization / Lazy Loading:** N/A (individual action control; zero observer overhead).
* **Bundle & Native Impact:** Tree-shakeable ESM/CJS subpath bundle `@evra-ui/react/button` and `@evra-ui/native/button` (memoized via 14-case canonical `themeCacheKey`); quantitative bundle/render targets remain `TARGET_PENDING` per `DEC-P1-002`.

---

## 13. Testing Strategy (`EVRA-ADR-010`)

* **Pure Unit & State Tests (`Vitest` Node):** Assert `isInert = disabled || loading`, variant/size token resolution, and dev warning when `onPress` is passed to Web component.
* **Web Component & Interaction Tests (`Vitest + RTL`):** Verify `onClick` executes on click/`Enter`/`Space`, blocked 100% when `loading={true}` or `disabled={true}` (`FR-010`), `type='button'` default inside `<form>`, `ref` points to `HTMLButtonElement`.
* **Web Accessibility Tests (`vitest-axe` + `Playwright`):** Zero critical/serious `vitest-axe` violations, WCAG `2.2 AA` keyboard focus order, `2.4.11` focus-not-obscured check, and `2.5.8` bounding-box check (`>= 24x24` CSS px or spacing).
* **Native Tests (`Jest + RNTL + Expo Metro`):** Jest + RNTL press, `loading` suppression, `hitSlop`, `accessibilityState`, and `allowFontScaling` tests
* **Type-Level Tests (`tsc --skipLibCheck: false` + `attw`):** Strict verification of exported TS interfaces, `.d.mts`/`.d.cts` dual-format parity, ref types, and exclusion of `sx` / Web-only handlers on Native.
* **Visual / SSR / Consumer Tests (`apps/nextjs-demo`, `apps/expo-demo`):** SSR markup matches client hydration with zero flash-of-unstyled-theme (`ThemeInitScript`) and consistent theme switching.

---

## 14. Measurable Acceptance Criteria

| Criterion Domain | Verifiable Pass Condition | Verification Method |
|---|---|---|
| **Public API & Types** | `Button` compiles cleanly with zero `any` leaks and accurate defaults in both `.d.mts` and `.d.cts` outputs | `tsc --noEmit` + `attw` + `Vitest` |
| **Behavior & State** | State transitions, `FR-010` disabled/loading suppression, and controlled/uncontrolled parity pass 100% | `Vitest` + `RTL` + `RNTL` |
| **Accessibility** | Zero critical/serious `vitest-axe` findings, complete keyboard path, and SC `2.4.11`/`2.5.8` + `A11Y-016` Native hitSlop compliance | `vitest-axe` + `Playwright` + manual audit |
| **Web & Next.js Compatibility** | Renders identically under Next.js SSR + client hydration with zero mismatch warnings | `apps/nextjs-demo` + Playwright |
| **Native & Expo Compatibility** | Bundles cleanly in Expo/Metro for `Button` with static `StyleSheet` parity and valid VoiceOver/TalkBack semantics | `apps/expo-demo` + `RNTL` + `tsc` |
| **Styling & Theming** | Light/dark theme swaps update `--evra-button-*` / `StyleSheet` tokens deterministically while passing contrast checks | Token contrast tests + snapshots |
| **Testing & Documentation** | Exported props match `apps/docs` AST extraction (`docs:validate`) with runnable snippets | `docs:validate` CI gate |

---

## 15. Requirement Traceability (`EVRA-DOC-027` Exact Phase 01 IDs Only)

| Phase 01 Requirement ID | Requirement Title | Status (`EVRA-DOC-035`) | Spec Satisfaction Coverage | Gaps / Open Dependencies |
|---|---|---|---|---|
| `FR-001` | Selective Hybrid Tier Assignment | `APPROVED` | Sections 2, 4, 5, 6 (functional API, props, state, and interaction contract) | None |
| `FR-004` | Shared Semantic Prop Contracts | `APPROVED` | Sections 2, 4, 5, 6 (functional API, props, state, and interaction contract) | None |
| `FR-010` | Disabled & Loading Interaction Suppression | `APPROVED` | Sections 2, 4, 5, 6 (functional API, props, state, and interaction contract) | None |
| `CBR-002` | Prop API Consistency | `APPROVED` | Sections 4, 5, 6, 10, 11 (prop naming, controllable state, refs, and failsafe context) | None |
| `A11Y-012` | iOS VoiceOver Compatibility | `APPROVED` | Sections 7, 8, 13, 14 (WCAG 2.2 AA / WAI-ARIA 1.2 Web + RN Accessibility API) | None |
| `A11Y-016` | Minimum Touch Target Geometry | `APPROVED` | Sections 7, 8, 13, 14 (WCAG 2.2 AA / WAI-ARIA 1.2 Web + RN Accessibility API) | None |
| `FR-008` | Uncontrolled Mode with Default State | `APPROVED` | Sections 2, 4, 5, 6 (functional API, props, state, and interaction contract) | None |
| `A11Y-005` | Visible Focus Indicators | `APPROVED` | Sections 7, 8, 13, 14 (WCAG 2.2 AA / WAI-ARIA 1.2 Web + RN Accessibility API) | None |
| `PLR-009` | Expo Compatibility | `APPROVED` | Sections 3, 4, 7, 14 (platform coverage, RSC boundary, and responsive Web/Native parity) | None |
| `CBR-001` | Component Naming Conventions | `APPROVED` | Sections 4, 5, 6, 10, 11 (prop naming, controllable state, refs, and failsafe context) | None |
| `CBR-009` | Web Ref Forwarding | `APPROVED` | Sections 4, 5, 6, 10, 11 (prop naming, controllable state, refs, and failsafe context) | None |
| `CBR-010` | Native Ref Compatibility | `APPROVED` | Sections 4, 5, 6, 10, 11 (prop naming, controllable state, refs, and failsafe context) | None |
| `CBR-015` | Documented Platform API Differences | `APPROVED` | Sections 4, 5, 6, 10, 11 (prop naming, controllable state, refs, and failsafe context) | None |
| `DXR-008` | Actionable Error & Warning Messages | `APPROVED` | Sections 4, 11, 13, 14 (TypeScript types, JSDoc defaults, and dev warnings) | None |
| `TSR-001` | Canonical Raw Design Tokens | `APPROVED` | Sections 3, 9 (Layer 1–3 semantic tokens, CSS custom properties, and RN theme cache) | None |
| `NFR-003` | 2. Reliability | `APPROVED` | Sections 9, 12, 13 (render boundaries, SSR hydration parity, and StrictMode stability) | None |
| `DTR-001` | Component Documentation Completeness | `APPROVED` | Sections 4, 13, 14 (test suite matrix, AST docgen, and cross-platform snapshots) | None |
| `PLR-001` | React (Web) | `APPROVED` | Sections 3, 4, 7, 14 (platform coverage, RSC boundary, and responsive Web/Native parity) | None |
| `PLR-006` | Hydration Consistency | `APPROVED` | Sections 3, 4, 7, 14 (platform coverage, RSC boundary, and responsive Web/Native parity) | None |
