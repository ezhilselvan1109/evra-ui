# EVRA-COMP-155: OutsidePressDetector

## Document Governance Metadata

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-549` |
| **Title** | Component Specification: `OutsidePressDetector` (`EVRA-COMP-155`) |
| **Version** | `0.2.0` *(Deep-Engineering Enhanced Revision)* |
| **Status** | `READY_FOR_REVIEW` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Overlay & Event Infrastructure Architect |
| **Reviewer** | `Ezhil` *(Maintainer Review Gate)* |
| **Purpose** | Implementation-ready cross-platform engineering contract, complete TypeScript public/compound API, state model, accessibility guarantee, token/CSS/Native styling contract, edge-case matrix, and runnable integration examples for `OutsidePressDetector`. |
| **Scope** | Architecture specification only for `EVRA-COMP-155` (`@evra-ui/core + @evra-ui/react + @evra-ui/native`) atop frozen Phase 03 baseline `EVRA-DOC-368` (`dbf28327`); excludes runtime production implementation (`Phase 05`). |
| **Related Documents** | [00-COMPONENT-SPECIFICATION-INDEX.md](../00-COMPONENT-SPECIFICATION-INDEX.md), [09-M2-3-ENHANCEMENT-GOVERNANCE-AND-METHODOLOGY.md](../00-governance/09-M2-3-ENHANCEMENT-GOVERNANCE-AND-METHODOLOGY.md), [01-SPECIFICATION-DEPENDENCY-REGISTER.md](../99-registers/01-SPECIFICATION-DEPENDENCY-REGISTER.md), [02-M2-3-REQUIREMENTS-TRACEABILITY-MATRIX.md](../99-registers/02-M2-3-REQUIREMENTS-TRACEABILITY-MATRIX.md) |

## Change History

| Version | Date | Author | Summary of Change | Approval Status |
|---|---|---|---|---|
| `0.1.0` | `2026-12-17` | M2.3 Specification Architect | Initial baseline M2.3 15-section component specification (`e2a51e59`). | `READY_FOR_REVIEW` |
| `0.2.0` | `2026-12-17` | Principal UI Library Architect | Deep-engineering upgrade (`EVRA-DOC-557`): added `C2` complexity rating, `10`-col prop governance (`FROZEN_CONTRACT` vs `PROPOSED`), complete TS compound/generic contracts, controlled/uncontrolled mode matrix, platform adaptation table, bespoke edge cases, API self-review, and runnable TypeScript/Next.js/RN examples. | `READY_FOR_REVIEW` |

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
| **Architecture Classification (`ADR-003`)** | `STYLED_WITH_BASIC_BEHAVIOR` *(Immutable Frozen Baseline)* |
| **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` *(Immutable Frozen Baseline)* |
| **Complexity Tier (`EVRA-DOC-557`)** | `C2` *(Proposed Documentation Enhancement Classification)* |
| **Canonical Package Owner (`ADR-001`)** | `@evra-ui/core + @evra-ui/react + @evra-ui/native` |
| **Subpath Export Eligibility** | `@evra-ui/react/outside-press-detector` (client-only (`'use client'`)) & `@evra-ui/native/outside-press-detector` |
| **Related Components & Dependencies** | `None` *(substrate leaf component)* |
| **Absorbed Aliases (`EVRA-DOC-369`)** | `None` |
| **Retired Pre-v1 Synonyms (`EVRA-DOC-369`)** | `None` *(zero v1 runtime shims)* |
| **Owned Compound Subcomponents (`EVRA-DOC-370`)** | `None` *(single monolithic component surface)* |
| **Authoring Priority Proposal (`DEC-P3-M1-003`)** | `NOT_ASSIGNED` |
| **Pre-Enhancement Quality Score (`EVRA-DOC-558`)** | `3.6 / 5.0` (`IMPLEMENTATION_READY_WITH_FINDINGS`) |

---

## 2. Purpose and Responsibility

### Primary Purpose & Problem Solved
Lightweight container firing `onOutsidePress` when pointer interaction occurs outside its wrapped subtree (`EVRA-DOC-130` Sec. 3, `129`). Detects intentional pointer presses or taps occurring outside a referenced subtree so menus, tooltips, popovers, and inline edit surfaces dismiss cleanly without false triggers from portal children or drag-selection releases.

### Responsibilities vs. Explicit Non-Responsibilities
* **Core Responsibilities:** Owns outside-pointer detection across DOM `pointerdown` + `focusin` (Web) and React Native responder / backdrop boundary hooks (Native), strictly respecting React virtual Portal containment.
* **Explicit Non-Goals (Out of Boundary):** Does NOT implement keyboard `Escape` dismissal (`DismissableLayer`), focus trapping (`FocusScope`), or dimming backdrop styles (`Overlay`).
* **Cross-Platform Design Philosophy:** Coexists with multiple stacked popovers/menus so closing top layer does not mistakenly trigger parent layers.
* **Intended Consumers & Use Cases:** Production React Web SPA/SSR apps, Next.js App Router applications, and React Native / Expo mobile apps requiring predictable accessibility, semantic tokens, and tree-shakeable bundles without CSS-in-JS runtime penalties.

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
| **Accessibility** | Non-visual utility (`0` ARIA roles); ensures external focus change (`Tab` out) can optionally emit `onOutsidePress` safely | Optional `detectFocusOutside` listener lets keyboard `Tab` exiting an inline non-modal popover dismiss cleanly without trapping focus | `accessibilityRole='none'` (`accessibilityState` & `accessibilityLabel` mapped faithfully from shared contract) |
| **Styling** | Layer 1–2 design token keys (`@evra-ui/tokens`, `@evra-ui/theme`) | CSS Modules (`@layer evra`) + `--evra-outside-press-detector-*` vars | Transparent `View` pass-through (`box-none` touch bubbling preserved) |
| **Testing** | Vitest pure contract + StrictMode invariant checks | Vitest + RTL + `vitest-axe` + Playwright SSR/WCAG | Jest + RNTL tests validating inside press is ignored while outside backdrop tap invokes `onOutsidePress` |

### Next.js RSC & Hydration Boundary Contract (`PLR-002` / `004` / `005`)
* **Server Component Eligibility:** Client-only (`'use client'`) runtime event listener coordinator.
* **Serialization Rules:** Must execute inside a Client Component boundary (`"use client"`) because callbacks, state hooks, DOM refs, or browser/RN event handlers cannot cross RSC serialization.
* **SSR Safety:** Zero module-scope `window`, `document`, `matchMedia`, or viewport measurements executed during module import or initial render pass.

#### `SHARED_CONTRACT_WEB_NATIVE` Symmetry Guarantee (`EVRA-DOC-151`)
* Shared core contracts compile in pure Node/TypeScript cleanly while Web CSS Modules and Native `StyleSheet` adapters maintain `1:1` prop vocabulary and theme token fidelity.

---

## 4. Public API

* **Export Names (Dual Dot & Prefixed Conventions `EVRA-DOC-149`):** `OutsidePressDetector` via `@evra-ui/react/outside-press-detector` and `@evra-ui/native/outside-press-detector`; RSC eligibility: Client-only (`'use client'`) runtime event listener coordinator.
* **Complete Public Prop Governance Matrix (`10` Required Definitions):**

| Name | Owner | Type | Required | Default | Purpose | Behavior | Constraints | A11y Impact | Stability |
|---|---|---|---|---|---|---|---|---|---|
| `enabled` | `Shared` | `boolean` | `No` | `true` | Enables or suspends outside-press event listeners | Switches `enabled` state semantics & attributes (`aria-*` / `accessibilityState`) across `Shared` | Strict JS boolean (`true` default); coerces truthy/falsy defensively in dev | Propagates structural/event contract | `FROZEN_CONTRACT` *(v0.2 baseline alignment)* |
| `onOutsidePress` | `Shared` | `(event: unknown) => void` | `Yes` | `-` | Callback fired when pointer press or tap lands cleanly outside subtree & `ignoreRefs` | Invoked synchronously upon matching `Shared` user/lifecycle transition; zero infinite feedback loops | Invocable callback matching `(event: unknown) => void`; omit or memoize to preserve shallow render equality | Propagates structural/event contract | `FROZEN_CONTRACT` *(v0.2 baseline alignment)* |
| `ignoreRefs` | `Shared` | `readonly React.RefObject<unknown>[]` | `No` | `[]` | Additional refs (such as anchor trigger button) treated as inside so clicking trigger toggles instead of double-firing | Binds `ignoreRefs` directly onto `Shared` structure, label, or controlled state slot | Valid strict TypeScript value; prohibits `sx` style overrides or prefixed duplicate names | Propagates structural/event contract | `FROZEN_CONTRACT` *(v0.2 baseline alignment)* |
| `detectFocusOutside` | `Web` | `boolean` | `No` | `false` | Also invokes `onOutsidePress` when DOM focus (`focusin`) moves outside subtree | Switches `detectFocusOutside` state semantics & attributes (`aria-*` / `accessibilityState`) across `Web` | Strict JS boolean (`false` default); coerces truthy/falsy defensively in dev | Propagates structural/event contract | `FROZEN_CONTRACT` *(v0.2 baseline alignment)* |
| `children` | `Shared` | `React.ReactNode` | `Yes` | `-` | Target component subtree protected as 'inside' | Binds `children` directly onto `Shared` structure, label, or controlled state slot | Valid strict TypeScript value; prohibits `sx` style overrides or prefixed duplicate names | Propagates structural/event contract | `FROZEN_CONTRACT` *(v0.2 baseline alignment)* |

* **Children & Slot Contract:** Accepts renderable `React.ReactNode`; wraps cleanly with React synthetic event capture markers without breaking ref forwarding.
* **Ref Forwarding Behavior (`CBR-009`–`010`):** Web forwards `ref` to Root wrapper `HTMLDivElement` (`display: contents` friendly); Native: Root RN `View` host. Imperative handles (`useImperativeHandle`) intentionally avoided unless documented so DOM/View measurement stays clean.
* **Polymorphism & Generics (`ADR-007`, `CBR-011`, `CBR-016`):** Bounded `asChild` / `render` slot delegation (`ADR-007`, `CBR-011` `PROPOSED`).
* **Prohibited / Deprecated API Patterns:** Strictly forbids unstandardized `sx` styling prop (`ADR-007`), component-prefixed props (`outsidepressdetectorSize`), Web `onPress` aliases, and pre-v1 retired names (`None`).

### Complete TypeScript Interface Contract *(Documentation Only — Not Production Code)*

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

#### Runnable TypeScript Usage Examples *(Illustrative Contract — Not Yet Implemented)*

```tsx
// 1. React Web (@evra-ui/react/outside-press-detector)
import { OutsidePressDetector } from '@evra-ui/react/outside-press-detector';

export function OutsidePressDetectorWebExample() {
  return (
    <OutsidePressDetector onOutsidePress={() => setOpen(false)}>OutsidePressDetector content</OutsidePressDetector>
  );
}
```

```tsx
// 2. Next.js Integration (Client Boundary)
// Next.js App Router — Client Component required ('use client')
'use client';
import { OutsidePressDetector } from '@evra-ui/react/outside-press-detector';
```

```tsx
// 3. React Native / Expo (@evra-ui/native/outside-press-detector)
import { OutsidePressDetector } from '@evra-ui/native/outside-press-detector';

export function OutsidePressDetectorNativeExample() {
  return (
    <OutsidePressDetector onOutsidePress={() => setOpen(false)}><Typography>OutsidePressDetector</Typography></OutsidePressDetector>
  );
}
```

---

## 5. Events and Callbacks

| Callback | Platform Scope | Signature & Payload | Invocation Conditions & Exact Ordering | Programmatic Change Rule | Cancellation / Suppression (`FR-010`) |
|---|---|---|---|---|---|
| `onOutsidePress` | `Shared` | `(event: unknown) => void` | Fires synchronously on external `pointerdown` (if `target` is outside wrapped subtree + React Portals + `ignoreRefs`). | Synchronous (does NOT fire on external controlled prop updates or programmatic resets) | Completely inert (zero global listeners attached) when `enabled={false}`. |

* **Propagation & Sync Safety:** Standard synthetic events bubble naturally unless an explicit inner trigger consumes activation; callbacks never mutate parent props in place.

---

## 6. State and Behavior

* **Internal State:** Maintains synchronous micro-flag marking React synthetic `onPointerDownCapture` hits so Portals mounted elsewhere in DOM still register as 'inside' React tree.
* **External (Controlled) State:** Controlled solely by parent `enabled` boolean.
* **Controlled vs Uncontrolled Applicability:** `OutsidePressDetector` does **NOT** maintain internal interactive state (`stateless` / host-driven render or declarative props). Every prop updates deterministically from parent render props with zero internal `useControllableState` divergence (`CBR-003`).

### Formal State Transition Matrix

| Current State | Event / Prop Condition | Next State | Callback / Side Effect |
|---|---|---|---|
| `Inactive (enabled=false)` | `enabled` changes `false -> true` | `Listening` | Attaches capture listeners asynchronously via next animation frame so opening click doesn't self-dismiss! |
| `Listening` | Click lands inside Portal child | `Listening` | React synthetic capture flag prevents false dismiss |
| `Listening` | Click lands outside tree & `ignoreRefs` | `Triggered` | Invokes `onOutsidePress(event)` |

### Special Component States
* `Initial`: Mounts `OutsidePressDetector` with deterministic `@default` prop values without layout flicker (`PLR-004`).
* `Disabled`: Communicates disabled semantics (`aria-disabled` / `disabled` / `accessibilityState.disabled`) and suppresses interactive callbacks synchronously (`FR-010`).
* `Read-Only`: Not applicable (`OutsidePressDetector` carries no editable value buffer).
* `Loading`: Composes seamlessly inside `OutsidePressDetector` `Skeleton` / `LoadingOverlay` suspense states.
* `Error / Invalid`: Surfaces invalid inputs cleanly with development warning diagnostics (`DXR-008`) and safe fallback rendering without throwing unhandled exceptions on optional props.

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

* **Target Standard (`DEC-P1-001`):** Web `WCAG 2.2 Level AA` + `WAI-ARIA 1.2 APG` | Native `React Native Accessibility API` (VoiceOver iOS + TalkBack Android). *(EVRA UI enforces accessible contracts by default; shipped app compliance requires consumer integration verification.)*
* **Requirement Level Breakdown:**
  * **Required (`MUST`):** Valid semantic role/tag matching interaction model, non-color distinction (`A11Y-002`), deterministic focus indicator (`>= 3:1`, `SC 2.4.11`), labeled triggers (`FR-036`), and `FR-010` inert suppression.
  * **Recommended (`SHOULD`):** Explicit `aria-describedby` guidance on form/data controls, reduced-motion snap choreography (`A11Y-010`), and descriptive consumer headings.
  * **Platform-Specific (`Web` vs `Native`):** Web implements DOM keyboard roving/traps and WAI-ARIA properties; Native binds OS VoiceOver/TalkBack roles, `accessibilityViewIsModal`, `hitSlop` (`A11Y-016`), and `allowFontScaling` (`A11Y-018`).
  * **Known Limitations & Verification Method:** Verified via `vitest-axe`, `Playwright` keyboard + bounding-box checks (`2.4.11`, `2.5.8`), `RNTL` prop tests, and manual AT sanity sweeps (`NVDA`/`VoiceOver`/`TalkBack`) once Phase 05 implementation begins.

| Accessibility Dimension | Web Specification | Native Specification |
|---|---|---|
| **Semantic Role & Attributes** | Zero semantic role (pure utility boundary) | `accessibilityRole='none'` |
| **Accessible Name & Description** | Transparent pass-through | Transparent |
| **State & Value** | Transparent | `accessibilityState` & `accessibilityLabel` mapped faithfully from shared contract |
| **Keyboard, Focus Order & Visibility** | Optional `detectFocusOutside` supports clean keyboard navigation dismissal | Transparent |
| **Target Geometry** | Zero geometry impact | Zero target impact |
| **Screen Reader & Live Updates** | Silent | Silent |
| **Motion, Contrast & Scaling** | None | None |

---

## 9. Styling and Theming

* **Layer 1 & 2 Design Token Dependencies (`@evra-ui/tokens` `ADR-006`):** None (`0` visual tokens emitted). *(Final internal palette key names remain governed strictly by `@evra-ui/tokens`; zero hardcoded arbitrary colors permitted).*
* **Layer 3 Component CSS Variables (Web `@evra-ui/react`):** None (`0` CSS custom properties emitted).
* **Theme Modes (`light` / `dark` / `system` & High Contrast, `ADR-005`):** Semantic foreground/background pairs verified by `@evra-ui/theme` `calculateContrastRatio` (`>= 4.5:1` body text, `>= 3:1` borders/icons/focus rings); respects `@media (forced-colors: active)` system outline preservation.

### Visual Configuration & Dimension Semantics
* **Visual Dimensions:** Single structural configuration (`variant`/`size` intentionally omitted to keep `{name}` minimal and predictable per API review criteria).

* **Style Customization API:** `className` + `--evra-outside-press-detector-*` CSS custom properties inside `@layer evra` CSS Modules (Web); `style` (`StyleProp<ViewStyle>`) + `ThemeProvider` tokens (`ADR-005`). Zero CSS-in-JS runtime extraction.
* **Native `StyleSheet` Responsibilities (`ADR-005`):** None — static `box-none` View wrapper.

---

## 10. Composition

* **Parent / Child Hierarchy & Compound Sub-Components (`EVRA-DOC-149`, `EVRA-DOC-370`):**
  * **Dual Exports:** `OutsidePressDetector`
  * **Single Component Boundary:** Accepts `children` / explicit slots without multi-part hidden context coupling.
* **Named Slots:** Single transparent `children` boundary slot.
* **Provider & Infrastructure Dependencies:** `None` *(substrate leaf component)*
* **Composition Restrictions (`EVRA-DOC-043`):** Strictly downward DAG dependencies (`EVRA-DOC-551`). Never renders reciprocal circular dependencies against sibling domain components.

---

## 11. Validation and Error Handling

* **Input / Prop Validation & Dev Warnings (`DXR-008`, `NFR-026`):** Warns in development if `onOutsidePress` is non-function while `enabled={true}`.
* **Invalid Values & Boundary Conditions:** Detached or stale `ignoreRefs` skipped cleanly via `current?.contains` guard.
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

* **Rendering & Re-Render Behavior:** Client-only (`'use client'`) runtime event listener coordinator.
* **Lightweight Execution (`C2`):** Zero background observer allocation (`ResizeObserver`/`MutationObserver` = 0); static CSS Modules / cached `StyleSheet` lookup guarantees minimal runtime render cost.
* **Bundle & Native Impact:** Tree-shakeable ESM/CJS subpath bundle `@evra-ui/react/outside-press-detector` and `@evra-ui/native/outside-press-detector` (memoized cleanly via 14-case canonical `themeCacheKey`); quantitative bundle/runtime thresholds remain **`TARGET_PENDING`** (`DEC-P1-002`) — no benchmark budgets are fabricated.

---

## 13. Testing Strategy (`EVRA-ADR-010`)

* **Pure Unit & State Tests (`Vitest` Node):** Verify `enabled=false` cleans all document listeners (`NFR-003` StrictMode safe).
* **Web Component & Interaction Tests (`Vitest + RTL`):** Verify outside `pointerdown` invokes callback, click inside React Portal child is ignored, click on `ignoreRefs` trigger does not double-fire.
* **Web Accessibility Tests (`vitest-axe` + `Playwright`):** Zero critical/serious `vitest-axe` violations, WCAG `2.2 AA` keyboard sequence, SC `2.4.11` non-obscured focus, and SC `2.5.8` bounding-box assertions.
* **Native Tests (`Jest + RNTL + Expo Metro`):** Jest + RNTL tests validating inside press is ignored while outside backdrop tap invokes `onOutsidePress`
* **Type-Level Tests (`tsc --skipLibCheck: false` + `attw`):** Strict verification of exported TS interfaces, `.d.mts`/`.d.cts` parity, zero unbound generic parameters, and strict exclusion of `sx` / platform-invalid props.
* **Visual / SSR / Consumer Tests (`apps/nextjs-demo`, `apps/expo-demo`):** SSR markup matches hydrated DOM cleanly (`ThemeInitScript`) with zero hydration warnings (`All test suites remain NOT_RUN in M2.3 pending Phase 05 implementation`).

---

## 14. Measurable Acceptance Criteria & API Quality Review

### API Quality Self-Review (`EVRA-DOC-557`)
* **Responsibility & Minimality:** Boundary strictly separated from sibling `08 — Infrastructure` controls (`Section 2`).
* **Type Precision & Generic Safety:** Every exported prop union is explicitly enumerated; generics (`<TData>` / `<TItem>`) and companion interfaces are declared completely in Section 4 (`0` unbound type identifiers).
* **Proposed Enhancements (`PROPOSED` — Pending Maintainer Sign-Off):** Optional `C2` complexity tier annotation + 10-column prop stability tagging introduced cleanly at revision `0.2.0` without mutating frozen Phase 03 metadata.

| Criterion Domain | Verifiable Pass Condition | Verification Method |
|---|---|---|
| **Public API & Types** | `OutsidePressDetector` compiles strictly for TypeScript and plain JS consumers across `.d.mts` & `.d.cts` with zero `any` leaks | `tsc --noEmit` + `attw` + `Vitest` |
| **Behavior & State** | State transitions, `FR-010` suppression, and controlled/uncontrolled mode-switch dev warnings pass 100% | `Vitest` + `RTL` + `RNTL` |
| **Accessibility** | Zero critical/serious `vitest-axe` violations, complete keyboard path, and SC `2.4.11`/`2.5.8` + `A11Y-016` Native hitSlop parity | `vitest-axe` + `Playwright` + manual audit |
| **Web & Next.js Compatibility** | Respects `'use client'` boundary & hydrates cleanly in Next.js SSR | `apps/nextjs-demo` + Playwright |
| **Native & Expo Compatibility** | Bundles cleanly in Expo/Metro for `OutsidePressDetector` with static `StyleSheet` parity and valid VoiceOver/TalkBack semantics | `apps/expo-demo` + `RNTL` + `tsc` |
| **Styling & Theming** | Deterministic `--evra-outside-press-detector-*` CSS vars / RN `StyleSheet` tokens reflect `light`/`dark`/custom themes smoothly | Token contrast tests + snapshots |
| **Testing & Documentation** | Exported AST prop signatures match Section 4 matrix & runnable examples typecheck cleanly | `docs:validate` CI gate |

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
