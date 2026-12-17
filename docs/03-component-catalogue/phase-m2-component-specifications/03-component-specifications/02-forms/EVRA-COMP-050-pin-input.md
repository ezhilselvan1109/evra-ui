# EVRA-COMP-050: PinInput

## Document Governance Metadata

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-444` |
| **Title** | Component Specification: `PinInput` (`EVRA-COMP-050`) |
| **Version** | `0.1.0` |
| **Status** | `READY_FOR_REVIEW` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Forms Component Architect |
| **Reviewer** | `Ezhil` *(Maintainer Review Gate)* |
| **Purpose** | Formal cross-platform engineering contract, TypeScript API, state machine, accessibility standard, token styling, and verification gates for `PinInput`. |
| **Scope** | Architecture specification only for `EVRA-COMP-050` (`@evra-ui/core + @evra-ui/react + @evra-ui/native`) atop frozen baseline `EVRA-DOC-368`; excludes runtime source implementation. |
| **Related Documents** | [00-COMPONENT-SPECIFICATION-INDEX.md](../00-COMPONENT-SPECIFICATION-INDEX.md), [01-SPECIFICATION-DEPENDENCY-REGISTER.md](../99-registers/01-SPECIFICATION-DEPENDENCY-REGISTER.md), [02-M2-3-REQUIREMENTS-TRACEABILITY-MATRIX.md](../99-registers/02-M2-3-REQUIREMENTS-TRACEABILITY-MATRIX.md), [04-M2-2-5-FINAL-CANONICAL-COMPONENT-REGISTRY.md](../../02-component-inventory/05-frozen-inventory-baseline/04-M2-2-5-FINAL-CANONICAL-COMPONENT-REGISTRY.md) |

---

## 1. Component Identity

| Field | Value |
|---|---|
| **Component ID** | `EVRA-COMP-050` |
| **Canonical Name** | `PinInput` |
| **Subpath / Directory Slug** | `pin-input` |
| **Component Status** | `READY_FOR_REVIEW` *(Frozen Inventory `FROZEN_V1`; awaiting Maintainer spec acceptance)* |
| **Category** | `CAT-014` — Token & Verification Inputs |
| **Domain** | `02 — Forms` |
| **Provenance** | `PROPOSED` (`EVRA-DOC-123` Sec. 2.8) |
| **Architecture Classification (`ADR-003`)** | `HEADLESS_AND_STYLED` |
| **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| **Canonical Package Owner (`ADR-001`)** | `@evra-ui/core + @evra-ui/react + @evra-ui/native` |
| **Subpath Export Eligibility** | `@evra-ui/react/pin-input` (client-only (`'use client'`)) & `@evra-ui/native/pin-input` |
| **Related Components & Dependencies** | [`EVRA-COMP-020` (`FormField`)](../02-forms/EVRA-COMP-020-form-field.md), [`EVRA-COMP-025` (`Input`)](../02-forms/EVRA-COMP-025-input.md), [`EVRA-COMP-135` (`DirectionProvider`)](../08-infrastructure/EVRA-COMP-135-direction-provider.md) |
| **Absorbed Aliases (`EVRA-DOC-369`)** | `CAND-067 (OtpInput)` |
| **Retired Pre-v1 Synonyms (`EVRA-DOC-369`)** | `None` *(zero v1 runtime shims)* |
| **Owned Compound Subcomponents (`EVRA-DOC-370`)** | `None` *(no frozen M2.2.5 parent-owned subcomponent entries in `EVRA-DOC-370`)* |
| **Authoring Priority Proposal (`DEC-P3-M1-003`)** | `PROPOSED (Wave 2)` |

---

## 2. Purpose and Responsibility

### Primary Purpose
Fixed-length segmented character/numeric code input with auto-advance, backspace retreat, paste-fill, and optional masking. Multi-slot one-time verification code (`OTP`) input array (`OtpInput` alias `CAND-067` consolidated per `EVRA-DOC-369`) supporting paste distribution, SMS WebOTP autofill, masking, and arrow navigation (`A11Y-015`).

### Architectural Boundaries & Invariants
* **Ownership Boundary:** Owns N isolated single-character slots synchronized into one concatenated `value` string with instant multi-char paste distribution (`123456` fills all slots seamlessly).
* **Explicit Non-Goals:** Never places arbitrary focus traps (`A11Y-015`: auto-advance only on explicit character typing, allowing `Backspace`, `ArrowLeft`/`ArrowRight`, and `Tab` exits cleanly!).
* **Cross-Platform Fidelity:** Respects `DirectionProvider` RTL arrow direction cleanly.

---

## 3. Architecture and Platform Classification (`ADR-003` & `DOC-151`)

### Classification Rationale
* **`ADR-003` Tier (`HEADLESS_AND_STYLED`):** Separates pure state/accessibility behavior hook from visual token skinning across `@evra-ui/headless-web` / `@evra-ui/native/headless`; `HEADLESS_AND_STYLED` per `EVRA-ADR-003`.
* **`EVRA-DOC-151` Platform (`SHARED_CONTRACT_WEB_NATIVE`):** Exposes unified shared prop contract across DOM and React Native primitives while isolating platform handlers/refs; `SHARED_CONTRACT_WEB_NATIVE` per `EVRA-DOC-151`.

### Three-Way Cross-Platform Separation (`Shared | Web | Native`)

| Layer Dimension | Shared (`@evra-ui/core` / `@evra-ui/tokens` / `@evra-ui/theme`) | Web (`@evra-ui/react` / `@evra-ui/headless-web`) | Native (`@evra-ui/native` / Platform Status) |
|---|---|---|---|
| **Contracts & Types** | `PinInputSharedProps` shared prop & token union contract | `PinInputWebProps` DOM bindings (HTMLElement) | `PinInputNativeProps` RN bindings (`ViewStyle`) |
| **State Model** | Controlled/uncontrolled state hook | 'use client' interactive boundary (SSR markup safe) | Synchronized RN state/responder bindings |
| **Interaction** | Platform-idiomatic trigger/selection coordination | Typing advances focus right (`LTR`); `Backspace` clears current cell or deletes & retreats; `ArrowLeft`/`ArrowRight` step across cells without altering values (`A11Y-015`). | Native `Pressable` / touch accessibility navigation |
| **Accessibility** | `role='group'` labeling each slot explicitly (`Digit 1 of 6`) without trapping `Tab`/`Shift+Tab` (`A11Y-015`). | `role='group'` hosting per-slot `<input aria-label='Digit X of N'>` (`autoComplete='one-time-code'`, `inputMode='numeric'`) | `accessibilityRole='none'` (accessible pass-through) |
| **Styling** | Semantic token roles (`@evra-ui/tokens`, `@evra-ui/theme`) | CSS Modules (`@layer evra`) + `--evra-pin-input-*` vars | Static `StyleSheet.create` + `themeCacheKey` LRU resolution (`ViewStyle`) |
| **Testing** | Vitest pure contract + StrictMode invariant checks | Vitest + RTL + `vitest-axe` + Playwright SSR/WCAG | Jest + RNTL tests validating `PinInput` rendering, accessibility, and `StyleSheet` output |

---

## 4. Public API

* **Export Names:** Named `PinInput` (`@evra-ui/react/pin-input`, `@evra-ui/native/pin-input`), compound members: None (single component surface); RSC entry: Client-only (`'use client'`) runtime interactive/hook boundary.
* **Required vs. Optional Props & `@default` Contracts:**

| Prop | Owner (`Shared`/`Web`/`Native`) | Type | Required | Default | Description |
|---|---|---|---|---|---|
| `length` | `Shared` | `number` | `No` | `6` | Number of character cells (`OtpInput` consolidated) |
| `value` | `Shared` | `string` | `No` | `-` | Controlled verification code string |
| `defaultValue` | `Shared` | `string` | `No` | `''` | Uncontrolled default string |
| `type` | `Shared` | `'numeric' \| 'alphanumeric'` | `No` | `'numeric'` | Filters disallowed characters & selects mobile numeric keyboard |
| `mask` | `Shared` | `boolean` | `No` | `false` | Obscures typed characters (`•`) for PIN entry |
| `otp` | `Web` | `boolean` | `No` | `true` | Sets `autocomplete='one-time-code'` for mobile SMS autofill |
| `disabled` | `Shared` | `boolean` | `No` | `false` | Disables all cells (`FR-010`) |
| `onChange` | `Shared` | `(value: string) => void` | `No` | `-` | Fires on every digit/paste change |
| `onComplete` | `Shared` | `(code: string) => void` | `No` | `-` | Fires once concatenated string reaches exact `length` |

* **Children Contract:** Accepts `React.ReactNode`; React Native text children wrap cleanly via `<Typography>` to uphold RN text-node safety.
* **Ref Forwarding Behavior (`CBR-009`–`010`):** Web forwards `ref` to `HTMLElement`; Native: `ReactNative.View`.
* **Polymorphism & Generics (`ADR-007`, `CBR-011`, `CBR-016`):** Bounded `asChild` / `render` slot delegation (`ADR-007`).
* **Prohibited / Deprecated API Patterns:** Strictly prohibits unstandardized `sx` styling prop (`ADR-007`), component-prefixed props (`pininputSize`), Web `onPress` aliases, and pre-v1 retired names (`None`).

```ts
// Illustrative TypeScript Contract — Documentation Only (NOT Production Implementation)
import type { ReactNode } from 'react';
import type { StyleProp, ViewStyle } from 'react-native';

export interface PinInputSharedProps {
  length?: number;
  value?: string;
  defaultValue?: string;
  type?: 'numeric' | 'alphanumeric';
  mask?: boolean;
  disabled?: boolean;
  onChange?: (value: string) => void;
  onComplete?: (code: string) => void;
}

export interface PinInputWebProps extends PinInputSharedProps {
  otp?: boolean;
  className?: string;
}

export interface PinInputNativeProps extends PinInputSharedProps {
  style?: StyleProp<ViewStyle>;
}
```

---

## 5. Events and Callbacks

| Callback | Platform Scope | Signature & Payload | Invocation Conditions & Ordering | Cancellation / Suppression (`FR-010`) |
|---|---|---|---|---|
| `onChange` | `Shared` | `(value: string) => void` | Emits current concatenated code string. | Suppressed when `disabled`. |
| `onComplete` | `Shared` | `(code: string) => void` | Fires once `code.length === length`. | Suppressed when `disabled`. |

---

## 6. State and Behavior

* **Internal State:** Transient hover/pressed/open visual state and uncontrolled fallback for `PinInput`.
* **External (Controlled) State:** Controlled props override internal state identically via `useControllableState` with zero mirror drift (`CBR-003`).
* **Controlled vs. Uncontrolled Transitions & Mode-Switch Dev Guard (`FR-007`–`008`, `CBR-003`, `CBR-006`):**

| Current State | Event / Prop Condition | Next State | Callback / Side Effect |
|---|---|---|---|
| `Entering (len=5)` | User types/pastes final digit | `Completed (len=6)` | Emits `onChange` and `onComplete(code)` |

* **Matrix of Special Component States:**
  * `Initial`: Renders `PinInput` with documented `@default` props cleanly on initial paint.
  * `Disabled`: Suppresses interactive callbacks and sets `aria-disabled`/`accessibilityState.disabled` cleanly (`FR-010`).
  * `Read-Only`: Non-mutating structural mode or N/A.
  * `Loading`: Pairs cleanly with `Skeleton` / `Spinner` placeholders.
  * `Error / Invalid`: Logs concise development warning on invalid variant/size keys and recovers cleanly to safe defaults (`DXR-008`).
  * `Empty / Edge Cases`: Consolidates aliases cleanly per `EVRA-DOC-369`; hydrates identically across Next.js SSR and Expo Metro.

---

## 7. Interaction Contract

### Web Interaction
* **Pointer:** Standard DOM click/hover responsiveness (`@media (hover: hover)`).
* **Keyboard:** Typing advances focus right (`LTR`); `Backspace` clears current cell or deletes & retreats; `ArrowLeft`/`ArrowRight` step across cells without altering values (`A11Y-015`).
* **Focus & Focus Management:** Preserves logical `Tab` order and `>= 3:1` `:focus-visible` indicator (`SC 2.4.11`).
* **Browser Requirements:** Zero module-scope `window`/`document` reads (`PLR-004` SSR safe).

### Native Interaction
* **Touch & Press:** Touch-safe layout container; interactive surfaces enforce `>= 44pt` iOS / `48dp` Android `hitSlop` (`A11Y-016`).
* **Native Focus & Keyboard/Switch:** Compatible with VoiceOver/TalkBack directional traversal (`accessible`, `accessibilityRole`).
* **Gestures & Hardware Keys:** Standard RN responder / `Modal` back handling where applicable.
* **Platform Differences (`CBR-015`):** Aligns shared props/visual intent cleanly while honoring Web DOM semantics vs RN View/Text primitives.

---

## 8. Accessibility

* **Target Standard (`DEC-P1-001`):** Web `WCAG 2.2 Level AA` + `WAI-ARIA 1.2 APG` | Native `React Native Accessibility API` (VoiceOver iOS + TalkBack Android). *(EVRA UI supplies accessible component defaults; final application conformance remains consumer-verified.)*

| Accessibility Dimension | Web Specification | Native Specification |
|---|---|---|
| **Semantic Role & Attributes** | `role='group'` hosting per-slot `<input aria-label='Digit X of N'>` | `accessibilityRole='none'` |
| **Accessible Name & Description** | Consumer `aria-label`/`aria-labelledby` or accessible text children (`FR-036`) | Extracted text or `accessibilityLabel` / `accessibilityHint` |
| **State & Value** | `autoComplete='one-time-code'`, `inputMode='numeric'` | `accessibilityState` pass-through |
| **Keyboard, Focus Order & Visibility** | Logical Tab order & `>= 3:1` visible focus indicator (`SC 2.4.11`) | Logical VoiceOver/TalkBack focus order |
| **Target Geometry** | Interactive triggers meet `SC 2.5.8` (`>= 24x24` CSS px or spacing) | `>= 44x44pt` iOS / `>= 48x48dp` Android on interactive controls (`A11Y-016`) |
| **Screen Reader & Live Updates** | Neutral unless annotated or coordinating `LiveRegion` announcements | `AccessibilityInfo` compatible |
| **Motion, Contrast & Scaling** | Respects `prefers-reduced-motion` (`ReducedMotionProvider`) & `>= 4.5:1` / `3:1` contrast | Preserves `allowFontScaling` (`A11Y-018`) & OS `reduceMotion` setting |

---

## 9. Styling and Theming

* **Layer 1 & 2 Design Token Dependencies (`@evra-ui/tokens` `ADR-006`):** `color.surface.*`, `color.fg.*`, `color.border.*`, `space.*`, `radius.*`, `typography.*`.
* **Layer 3 Component CSS Variables (Web `@evra-ui/react`):** `--evra-pin-input-bg`, `--evra-pin-input-fg`, `--evra-pin-input-border`, `--evra-pin-input-radius` inside `@layer evra`.
* **Theme Modes (`light` / `dark` / `system`, `ADR-005`):** Semantic light/dark token pairs validated by `@evra-ui/theme` `calculateContrastRatio` (`>= 4.5:1` text, `>= 3:1` UI borders/focus rings) synchronized with pre-hydration SSR attribute resolution.
* **Variants, Sizes, Density & Slots:** Defined variants, sizes, and visual slots resolved cleanly via Layer 1–3 tokens.
* **Style Customization API:** `className` + `--evra-pin-input-*` CSS custom properties inside `@layer evra` CSS Modules (Web); `style` (`StyleProp<ViewStyle>`) + `ThemeProvider` token overrides (`ADR-005` — zero runtime CSS-in-JS or `sx`)
* **Native `StyleSheet` Responsibilities (`ADR-005`):** Static `StyleSheet.create` structure styles merged cleanly with cached `themeCacheKey` token frame (`EVRA-ADR-005`).

---

## 10. Composition

* **Parent / Child & Compound Sub-Components:**
  * None — standalone primitive accepting `children` / named slots without compound context split.
* **Named Slots:** Default `children` content slot.
* **Provider & Infrastructure Dependencies:** [`EVRA-COMP-020` (`FormField`)](../02-forms/EVRA-COMP-020-form-field.md), [`EVRA-COMP-025` (`Input`)](../02-forms/EVRA-COMP-025-input.md), [`EVRA-COMP-135` (`DirectionProvider`)](../08-infrastructure/EVRA-COMP-135-direction-provider.md)
* **Composition Restrictions (`EVRA-DOC-043`):** Strictly downward DAG composition; circular nesting with peer containers is disallowed and detached subparts throw contextual development errors (`CBR-012`).

---

## 11. Validation and Error Handling

* **Input / Prop Validation & Dev Warnings (`DXR-008`, `NFR-026`):** Dev-only runtime check validates enum props, required accessibility labels (`FR-036`), and invalid `sx` prop omission (`DXR-008`).
* **Invalid Values & Boundary Conditions:** Coerces out-of-range values gracefully and avoids runtime crashes on undefined optional context.
* **SSR / Failure Recovery Boundaries:** Zero module-scope `window`, `document`, or `matchMedia` dereferences during SSR (`PLR-004`–`006`); compatible with parent `EVRA-COMP-150` (`ErrorBoundary`) isolation.

---

## 12. Performance

* **Rendering & Re-Render Behavior:** Client-only (`'use client'`) runtime interactive/hook boundary; avoid unnecessary closure churn inside hot render paths and preserve stable prop references.
* **Large-Data / Virtualization / Lazy Loading:** Minimal static render tree; zero continuous observers unless explicitly noted.
* **Bundle & Native Impact:** Tree-shakeable ESM/CJS subpath bundle `@evra-ui/react/pin-input` and `@evra-ui/native/pin-input` (memoized via 14-case canonical `themeCacheKey`); quantitative bundle/render targets remain `TARGET_PENDING` per `DEC-P1-002`.

---

## 13. Testing Strategy (`EVRA-ADR-010`)

* **Pure Unit & State Tests (`Vitest` Node):** Verify `PinInput` shared state/prop normalization, `StrictMode` stability (`NFR-003`), and default exports.
* **Web Component & Interaction Tests (`Vitest + RTL`):** Verify RTL rendering, semantics (`role='group'` hosting per-slot `<input aria-label='Digit X of N'>`), keyboard behavior, `ref` forwarding, and zero DOM hydration mismatch.
* **Web Accessibility Tests (`vitest-axe` + `Playwright`):** Zero critical/serious `vitest-axe` violations, WCAG `2.2 AA` keyboard focus order, `2.4.11` focus-not-obscured check, and `2.5.8` bounding-box check (`>= 24x24` CSS px or spacing).
* **Native Tests (`Jest + RNTL + Expo Metro`):** Jest + RNTL tests validating `PinInput` rendering, accessibility, and `StyleSheet` output
* **Type-Level Tests (`tsc --skipLibCheck: false` + `attw`):** Strict verification of exported TS interfaces, `.d.mts`/`.d.cts` dual-format parity, ref types, and exclusion of `sx` / Web-only handlers on Native.
* **Visual / SSR / Consumer Tests (`apps/nextjs-demo`, `apps/expo-demo`):** SSR markup matches client hydration with zero flash-of-unstyled-theme (`ThemeInitScript`) and consistent theme switching.

---

## 14. Measurable Acceptance Criteria

| Criterion Domain | Verifiable Pass Condition | Verification Method |
|---|---|---|
| **Public API & Types** | `PinInput` compiles cleanly with zero `any` leaks and accurate defaults in both `.d.mts` and `.d.cts` outputs | `tsc --noEmit` + `attw` + `Vitest` |
| **Behavior & State** | State transitions, `FR-010` disabled/loading suppression, and controlled/uncontrolled parity pass 100% | `Vitest` + `RTL` + `RNTL` |
| **Accessibility** | Zero critical/serious `vitest-axe` findings, complete keyboard path, and SC `2.4.11`/`2.5.8` + `A11Y-016` Native hitSlop compliance | `vitest-axe` + `Playwright` + manual audit |
| **Web & Next.js Compatibility** | Renders identically under Next.js SSR + client hydration with zero mismatch warnings | `apps/nextjs-demo` + Playwright |
| **Native & Expo Compatibility** | Bundles cleanly in Expo/Metro for `PinInput` with static `StyleSheet` parity and valid VoiceOver/TalkBack semantics | `apps/expo-demo` + `RNTL` + `tsc` |
| **Styling & Theming** | Light/dark theme swaps update `--evra-pin-input-*` / `StyleSheet` tokens deterministically while passing contrast checks | Token contrast tests + snapshots |
| **Testing & Documentation** | Exported props match `apps/docs` AST extraction (`docs:validate`) with runnable snippets | `docs:validate` CI gate |

---

## 15. Requirement Traceability (`EVRA-DOC-027` Exact Phase 01 IDs Only)

| Phase 01 Requirement ID | Requirement Title | Status (`EVRA-DOC-035`) | Spec Satisfaction Coverage | Gaps / Open Dependencies |
|---|---|---|---|---|
| `FR-008` | Uncontrolled Mode with Default State | `APPROVED` | Sections 2, 4, 5, 6 (functional API, props, state, and interaction contract) | None |
| `FR-015` | Selection Controls & Text Entry Parity | `APPROVED` | Sections 2, 4, 5, 6 (functional API, props, state, and interaction contract) | None |
| `A11Y-005` | Visible Focus Indicators | `APPROVED` | Sections 7, 8, 13, 14 (WCAG 2.2 AA / WAI-ARIA 1.2 Web + RN Accessibility API) | None |
| `A11Y-015` | Accessibility Roles & States | `APPROVED` | Sections 7, 8, 13, 14 (WCAG 2.2 AA / WAI-ARIA 1.2 Web + RN Accessibility API) | None |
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
