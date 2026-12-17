# EVRA-COMP-155: OutsidePressDetector

## Document Governance Metadata

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-549` |
| **Title** | Component Specification: `OutsidePressDetector` (`EVRA-COMP-155`) |
| **Version** | `0.1.0` |
| **Status** | `READY_FOR_REVIEW` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Overlay & Event Infrastructure Architect |
| **Reviewer** | `Ezhil` *(Maintainer Review Gate)* |
| **Purpose** | Formal cross-platform engineering contract, TypeScript API, state machine, accessibility standard, token styling, and verification gates for `OutsidePressDetector`. |
| **Scope** | Architecture specification only for `EVRA-COMP-155` (`@evra-ui/core + @evra-ui/react + @evra-ui/native`) atop frozen baseline `EVRA-DOC-368`; excludes runtime source implementation. |
| **Related Documents** | [00-COMPONENT-SPECIFICATION-INDEX.md](../00-COMPONENT-SPECIFICATION-INDEX.md), [01-SPECIFICATION-DEPENDENCY-REGISTER.md](../99-registers/01-SPECIFICATION-DEPENDENCY-REGISTER.md), [02-M2-3-REQUIREMENTS-TRACEABILITY-MATRIX.md](../99-registers/02-M2-3-REQUIREMENTS-TRACEABILITY-MATRIX.md), [04-M2-2-5-FINAL-CANONICAL-COMPONENT-REGISTRY.md](../../02-component-inventory/05-frozen-inventory-baseline/04-M2-2-5-FINAL-CANONICAL-COMPONENT-REGISTRY.md) |

---

## 1. Component Identity

| Field | Value |
|---|---|
| **Component ID** | `EVRA-COMP-155` |
| **Canonical Name** | `OutsidePressDetector` |
| **Subpath / Directory Slug** | `outside-press-detector` |
| **Component Status** | `READY_FOR_REVIEW` *(Frozen Inventory `FROZEN_V1`; awaiting Maintainer spec acceptance)* |
| **Category** | `CAT-050` — Responsive & Capability Primitives |
| **Domain** | `08 — Infrastructure` |
| **Provenance** | `PROPOSED` (`EVRA-DOC-129` Sec. 2.7, `EVRA-DOC-130`) |
| **Architecture Classification (`ADR-003`)** | `STYLED_WITH_BASIC_BEHAVIOR` |
| **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| **Canonical Package Owner (`ADR-001`)** | `@evra-ui/core + @evra-ui/react + @evra-ui/native` |
| **Subpath Export Eligibility** | `@evra-ui/react/outside-press-detector` (client-only (`'use client'`)) & `@evra-ui/native/outside-press-detector` |
| **Related Components & Dependencies** | `None` *(substrate leaf component)* |
| **Absorbed Aliases (`EVRA-DOC-369`)** | `None` |
| **Retired Pre-v1 Synonyms (`EVRA-DOC-369`)** | `None` *(zero v1 runtime shims)* |
| **Owned Compound Subcomponents (`EVRA-DOC-370`)** | `None` *(no frozen M2.2.5 parent-owned subcomponent entries in `EVRA-DOC-370`)* |
| **Authoring Priority Proposal (`DEC-P3-M1-003`)** | `NOT_ASSIGNED` |

---

## 2. Purpose and Responsibility

### Primary Purpose
Lightweight container firing `onOutsidePress` when pointer interaction occurs outside its wrapped subtree (`EVRA-DOC-130` Sec. 3, `129`). Detects intentional pointer presses or taps occurring outside a referenced subtree so menus, tooltips, popovers, and inline edit surfaces dismiss cleanly without false triggers from portal children or drag-selection releases.

### Architectural Boundaries & Invariants
* **Ownership Boundary:** Owns outside-pointer detection across DOM `pointerdown` + `focusin` (Web) and React Native responder / backdrop boundary hooks (Native), strictly respecting React virtual Portal containment.
* **Explicit Non-Goals:** Does NOT implement keyboard `Escape` dismissal (`DismissableLayer`), focus trapping (`FocusScope`), or dimming backdrop styles (`Overlay`).
* **Cross-Platform Fidelity:** Coexists with multiple stacked popovers/menus so closing top layer does not mistakenly trigger parent layers.

---

## 3. Architecture and Platform Classification (`ADR-003` & `DOC-151`)

### Classification Rationale
* **`ADR-003` Tier (`STYLED_WITH_BASIC_BEHAVIOR`):** Manages transient pointer-down-outside state (tracking `pointerDownTarget` vs `pointerUp` to avoid false dismiss when dragging text out of an input) and React listener attachment; `STYLED_WITH_BASIC_BEHAVIOR` (`EVRA-ADR-003`).
* **`EVRA-DOC-151` Platform (`SHARED_CONTRACT_WEB_NATIVE`):** Shares identical outside-press detection intent (`enabled`, `onOutsidePress`, `ignoreRefs`) across Web DOM pointer listeners and Native touch/backdrop coordinators (`SHARED_CONTRACT_WEB_NATIVE`).

### Three-Way Cross-Platform Separation (`Shared | Web | Native`)

| Layer Dimension | Shared (`@evra-ui/core` / `@evra-ui/tokens` / `@evra-ui/theme`) | Web (`@evra-ui/react` / `@evra-ui/headless-web`) | Native (`@evra-ui/native` / Platform Status) |
|---|---|---|---|
| **Contracts & Types** | `OutsidePressDetectorProps` (`enabled`, `onOutsidePress`, `ignoreRefs`, `children`) | DOM `pointerdown` + React `onPointerDownCapture` portal-safe flag (`detectFocusOutside` option) | RN responder wrapper / `PortalHost` backdrop coordinate hit check invoking `onOutsidePress` |
| **State Model** | Maintains boolean `isPointerDownInsideReactTreeRef` ref flag preventing React Portal false dismissal | `'use client'` hook attaching capture-phase `document` listeners strictly when `enabled={true}` | Tracks responder touch target vs excluded trigger bounds on React Native |
| **Interaction** | Press starting & completing outside target + `ignoreRefs` -> invokes `onOutsidePress` synchronously | Ignores pointerdown inside `children` (including React Portals inside children!) and any element inside `ignoreRefs` | Invokes `onOutsidePress` when user taps anywhere on screen outside wrapped subtree / backdrop host |
| **Accessibility** | Non-visual utility (`0` ARIA roles); ensures external focus change (`Tab` out) can optionally emit `onOutsidePress` safely | Optional `detectFocusOutside` listener lets keyboard `Tab` exiting an inline non-modal popover dismiss cleanly without trapping focus | Does not interfere with `accessibilityRole` or screen reader focus hierarchy |
| **Styling** | Semantic token roles (`@evra-ui/tokens`, `@evra-ui/theme`) | CSS Modules (`@layer evra`) + `--evra-outside-press-detector-*` vars | Transparent `View` pass-through (`box-none` touch bubbling preserved) |
| **Testing** | Vitest pure contract + StrictMode invariant checks | Vitest + RTL + `vitest-axe` + Playwright SSR/WCAG | Jest + RNTL tests validating inside press is ignored while outside backdrop tap invokes `onOutsidePress` |

---

## 4. Public API

* **Export Names:** Named `OutsidePressDetector` (`@evra-ui/react/outside-press-detector`, `@evra-ui/native/outside-press-detector`), compound members: None (single component surface); RSC entry: Client-only (`'use client'`) runtime event listener coordinator.
* **Required vs. Optional Props & `@default` Contracts:**

| Prop | Owner (`Shared`/`Web`/`Native`) | Type | Required | Default | Description |
|---|---|---|---|---|---|
| `enabled` | `Shared` | `boolean` | `No` | `true` | Enables or suspends outside-press event listeners |
| `onOutsidePress` | `Shared` | `(event: unknown) => void` | `Yes` | `-` | Callback fired when pointer press or tap lands cleanly outside subtree & `ignoreRefs` |
| `ignoreRefs` | `Shared` | `readonly React.RefObject<unknown>[]` | `No` | `[]` | Additional refs (such as anchor trigger button) treated as inside so clicking trigger toggles instead of double-firing |
| `detectFocusOutside` | `Web` | `boolean` | `No` | `false` | Also invokes `onOutsidePress` when DOM focus (`focusin`) moves outside subtree |
| `children` | `Shared` | `React.ReactNode` | `Yes` | `-` | Target component subtree protected as 'inside' |

* **Children Contract:** Accepts renderable `React.ReactNode`; wraps cleanly with React synthetic event capture markers without breaking ref forwarding.
* **Ref Forwarding Behavior (`CBR-009`–`010`):** Web forwards `ref` to Root wrapper `HTMLDivElement` (`display: contents` friendly); Native: Root RN `View` host.
* **Polymorphism & Generics (`ADR-007`, `CBR-011`, `CBR-016`):** Bounded `asChild` / `render` slot delegation (`ADR-007`, `CBR-011` `PROPOSED`).
* **Prohibited / Deprecated API Patterns:** Strictly prohibits unstandardized `sx` styling prop (`ADR-007`), component-prefixed props (`outsidepressdetectorSize`), Web `onPress` aliases, and pre-v1 retired names (`None`).

```ts
// Illustrative TypeScript Contract — Documentation Only (NOT Production Implementation)
import type { ReactNode, RefObject } from 'react';

export interface OutsidePressDetectorProps {
  enabled?: boolean;
  onOutsidePress: (event: unknown) => void;
  ignoreRefs?: readonly RefObject<unknown>[];
  detectFocusOutside?: boolean;
  children: ReactNode;
}
```

---

## 5. Events and Callbacks

| Callback | Platform Scope | Signature & Payload | Invocation Conditions & Ordering | Cancellation / Suppression (`FR-010`) |
|---|---|---|---|---|
| `onOutsidePress` | `Shared` | `(event: unknown) => void` | Fires synchronously on external `pointerdown` (if `target` is outside wrapped subtree + React Portals + `ignoreRefs`). | Completely inert (zero global listeners attached) when `enabled={false}`. |

---

## 6. State and Behavior

* **Internal State:** Maintains synchronous micro-flag marking React synthetic `onPointerDownCapture` hits so Portals mounted elsewhere in DOM still register as 'inside' React tree.
* **External (Controlled) State:** Controlled solely by parent `enabled` boolean.
* **Controlled vs. Uncontrolled Transitions & Mode-Switch Dev Guard (`FR-007`–`008`, `CBR-003`, `CBR-006`):**

| Current State | Event / Prop Condition | Next State | Callback / Side Effect |
|---|---|---|---|
| `Inactive (enabled=false)` | `enabled` changes `false -> true` | `Listening` | Attaches capture listeners asynchronously via next animation frame so opening click doesn't self-dismiss! |
| `Listening` | Click lands inside Portal child | `Listening` | React synthetic capture flag prevents false dismiss |
| `Listening` | Click lands outside tree & `ignoreRefs` | `Triggered` | Invokes `onOutsidePress(event)` |

* **Matrix of Special Component States:**
  * `Initial`: Delays listener attachment by one microtask/frame on mount so the click that opened a menu doesn't immediately dismiss it.
  * `Disabled`: `enabled={false}` tears down all `document` listeners immediately.
  * `Read-Only`: N/A.
  * `Loading`: N/A.
  * `Error / Invalid`: Handles missing/null `ignoreRefs.current` gracefully without throwing.
  * `Empty / Edge Cases`: Prevents classic drag-from-input-to-outside text selection release bug by checking `pointerdown` origin rather than `click` alone.

---

## 7. Interaction Contract

### Web Interaction
* **Pointer:** Uses capture-phase `pointerdown` + React `onPointerDownCapture` so stopPropagation inside third-party widgets cannot silently break outside dismissal.
* **Keyboard:** Optional `focusin` detection (`detectFocusOutside`) bridges keyboard `Tab`-out dismissal.
* **Focus & Focus Management:** Does not steal or alter focus directly.
* **Browser Requirements:** Zero `document` listener attachment until `useEffect` (`PLR-004` SSR safe).

### Native Interaction
* **Touch & Press:** Coordinates with `PortalHost` backdrop touch layer cleanly without capturing internal subtree taps.
* **Native Focus & Keyboard/Switch:** Transparent to VoiceOver/TalkBack.
* **Gestures & Hardware Keys:** Distinguishes tap vs scroll gesture cancellation cleanly on RN touch surfaces.
* **Platform Differences (`CBR-015`):** Web binds DOM `document` capture listeners (`pointerdown`/`focusin`); Native uses responder capture & `PortalHost` surface interception.

---

## 8. Accessibility

* **Target Standard (`DEC-P1-001`):** Web `WCAG 2.2 Level AA` + `WAI-ARIA 1.2 APG` | Native `React Native Accessibility API` (VoiceOver iOS + TalkBack Android). *(EVRA UI supplies accessible component defaults; final application conformance remains consumer-verified.)*

| Accessibility Dimension | Web Specification | Native Specification |
|---|---|---|
| **Semantic Role & Attributes** | Zero semantic role (pure utility boundary) | Transparent RN `View` |
| **Accessible Name & Description** | Transparent pass-through | Transparent |
| **State & Value** | Transparent | Transparent |
| **Keyboard, Focus Order & Visibility** | Optional `detectFocusOutside` supports clean keyboard navigation dismissal | Transparent |
| **Target Geometry** | Zero geometry impact | Zero target impact |
| **Screen Reader & Live Updates** | Silent | Silent |
| **Motion, Contrast & Scaling** | None | None |

---

## 9. Styling and Theming

* **Layer 1 & 2 Design Token Dependencies (`@evra-ui/tokens` `ADR-006`):** None (`0` visual tokens emitted).
* **Layer 3 Component CSS Variables (Web `@evra-ui/react`):** None (`0` CSS custom properties emitted).
* **Theme Modes (`light` / `dark` / `system`, `ADR-005`):** Semantic light/dark token pairs validated by `@evra-ui/theme` `calculateContrastRatio` (`>= 4.5:1` text, `>= 3:1` UI borders/focus rings) synchronized with pre-hydration SSR attribute resolution.
* **Variants, Sizes, Density & Slots:** Options: `enabled`, `detectFocusOutside`, `ignoreRefs`. Zero visual variants.
* **Style Customization API:** `className` + `--evra-outside-press-detector-*` CSS custom properties inside `@layer evra` CSS Modules (Web); `style` (`StyleProp<ViewStyle>`) + `ThemeProvider` token overrides (`ADR-005` — zero runtime CSS-in-JS or `sx`)
* **Native `StyleSheet` Responsibilities (`ADR-005`):** None — static `box-none` View wrapper.

---

## 10. Composition

* **Parent / Child & Compound Sub-Components:**
  * None — standalone primitive accepting `children` / named slots without compound context split.
* **Named Slots:** Single transparent `children` boundary slot.
* **Provider & Infrastructure Dependencies:** `None` *(substrate leaf component)*
* **Composition Restrictions (`EVRA-DOC-043`):** Strictly downward DAG composition; circular nesting with peer containers is disallowed and detached subparts throw contextual development errors (`CBR-012`).

---

## 11. Validation and Error Handling

* **Input / Prop Validation & Dev Warnings (`DXR-008`, `NFR-026`):** Warns in development if `onOutsidePress` is non-function while `enabled={true}`.
* **Invalid Values & Boundary Conditions:** Detached or stale `ignoreRefs` skipped cleanly via `current?.contains` guard.
* **SSR / Failure Recovery Boundaries:** Zero module-scope `window`, `document`, or `matchMedia` dereferences during SSR (`PLR-004`–`006`); compatible with parent `EVRA-COMP-150` (`ErrorBoundary`) isolation.

---

## 12. Performance

* **Rendering & Re-Render Behavior:** Client-only (`'use client'`) runtime event listener coordinator; avoid unnecessary closure churn inside hot render paths and preserve stable prop references.
* **Large-Data / Virtualization / Lazy Loading:** Attaches `0` global listeners while `enabled={false}`; uses passive/capture cleanup cleanly.
* **Bundle & Native Impact:** Tree-shakeable ESM/CJS subpath bundle `@evra-ui/react/outside-press-detector` and `@evra-ui/native/outside-press-detector` (memoized via 14-case canonical `themeCacheKey`); quantitative bundle/render targets remain `TARGET_PENDING` per `DEC-P1-002`.

---

## 13. Testing Strategy (`EVRA-ADR-010`)

* **Pure Unit & State Tests (`Vitest` Node):** Verify `enabled=false` cleans all document listeners (`NFR-003` StrictMode safe).
* **Web Component & Interaction Tests (`Vitest + RTL`):** Verify outside `pointerdown` invokes callback, click inside React Portal child is ignored, click on `ignoreRefs` trigger does not double-fire.
* **Web Accessibility Tests (`vitest-axe` + `Playwright`):** Zero critical/serious `vitest-axe` violations, WCAG `2.2 AA` keyboard focus order, `2.4.11` focus-not-obscured check, and `2.5.8` bounding-box check (`>= 24x24` CSS px or spacing).
* **Native Tests (`Jest + RNTL + Expo Metro`):** Jest + RNTL tests validating inside press is ignored while outside backdrop tap invokes `onOutsidePress`
* **Type-Level Tests (`tsc --skipLibCheck: false` + `attw`):** Strict verification of exported TS interfaces, `.d.mts`/`.d.cts` dual-format parity, ref types, and exclusion of `sx` / Web-only handlers on Native.
* **Visual / SSR / Consumer Tests (`apps/nextjs-demo`, `apps/expo-demo`):** SSR markup matches client hydration with zero flash-of-unstyled-theme (`ThemeInitScript`) and consistent theme switching.

---

## 14. Measurable Acceptance Criteria

| Criterion Domain | Verifiable Pass Condition | Verification Method |
|---|---|---|
| **Public API & Types** | `OutsidePressDetector` compiles cleanly with zero `any` leaks and accurate defaults in both `.d.mts` and `.d.cts` outputs | `tsc --noEmit` + `attw` + `Vitest` |
| **Behavior & State** | State transitions, `FR-010` disabled/loading suppression, and controlled/uncontrolled parity pass 100% | `Vitest` + `RTL` + `RNTL` |
| **Accessibility** | Zero critical/serious `vitest-axe` findings, complete keyboard path, and SC `2.4.11`/`2.5.8` + `A11Y-016` Native hitSlop compliance | `vitest-axe` + `Playwright` + manual audit |
| **Web & Next.js Compatibility** | Renders identically under Next.js SSR + client hydration with zero mismatch warnings | `apps/nextjs-demo` + Playwright |
| **Native & Expo Compatibility** | Bundles cleanly in Expo/Metro for `OutsidePressDetector` with static `StyleSheet` parity and valid VoiceOver/TalkBack semantics | `apps/expo-demo` + `RNTL` + `tsc` |
| **Styling & Theming** | Light/dark theme swaps update `--evra-outside-press-detector-*` / `StyleSheet` tokens deterministically while passing contrast checks | Token contrast tests + snapshots |
| **Testing & Documentation** | Exported props match `apps/docs` AST extraction (`docs:validate`) with runnable snippets | `docs:validate` CI gate |

---

## 15. Requirement Traceability (`EVRA-DOC-027` Exact Phase 01 IDs Only)

| Phase 01 Requirement ID | Requirement Title | Status (`EVRA-DOC-035`) | Spec Satisfaction Coverage | Gaps / Open Dependencies |
|---|---|---|---|---|
| `FR-008` | Uncontrolled Mode with Default State | `APPROVED` | Sections 2, 4, 5, 6 (functional API, props, state, and interaction contract) | None |
| `PLR-001` | React (Web) | `APPROVED` | Sections 3, 4, 7, 14 (platform coverage, RSC boundary, and responsive Web/Native parity) | None |
| `FR-001` | Selective Hybrid Tier Assignment | `APPROVED` | Sections 2, 4, 5, 6 (functional API, props, state, and interaction contract) | None |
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
| `PLR-006` | Hydration Consistency | `APPROVED` | Sections 3, 4, 7, 14 (platform coverage, RSC boundary, and responsive Web/Native parity) | None |
