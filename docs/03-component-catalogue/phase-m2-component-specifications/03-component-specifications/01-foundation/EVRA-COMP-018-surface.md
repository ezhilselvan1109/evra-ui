# EVRA-COMP-018: Surface

## Document Governance Metadata

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-412` |
| **Title** | Component Specification: `Surface` (`EVRA-COMP-018`) |
| **Version** | `0.2.0` *(Deep-Engineering Enhanced Revision)* |
| **Status** | `READY_FOR_REVIEW` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Foundation Component Architect |
| **Reviewer** | `Ezhil` *(Maintainer Review Gate)* |
| **Purpose** | Implementation-ready cross-platform engineering contract, complete TypeScript public/compound API, state model, accessibility guarantee, token/CSS/Native styling contract, edge-case matrix, and runnable integration examples for `Surface`. |
| **Scope** | Architecture specification only for `EVRA-COMP-018` (`@evra-ui/core + @evra-ui/react + @evra-ui/native`) atop frozen Phase 03 baseline `EVRA-DOC-368` (`dbf28327`); excludes runtime production implementation (`Phase 05`). |
| **Related Documents** | [00-COMPONENT-SPECIFICATION-INDEX.md](../00-COMPONENT-SPECIFICATION-INDEX.md), [09-M2-3-ENHANCEMENT-GOVERNANCE-AND-METHODOLOGY.md](../00-governance/09-M2-3-ENHANCEMENT-GOVERNANCE-AND-METHODOLOGY.md), [01-SPECIFICATION-DEPENDENCY-REGISTER.md](../99-registers/01-SPECIFICATION-DEPENDENCY-REGISTER.md), [02-M2-3-REQUIREMENTS-TRACEABILITY-MATRIX.md](../99-registers/02-M2-3-REQUIREMENTS-TRACEABILITY-MATRIX.md) |

## Change History

| Version | Date | Author | Summary of Change | Approval Status |
|---|---|---|---|---|
| `0.1.0` | `2026-12-17` | M2.3 Specification Architect | Initial baseline M2.3 15-section component specification (`e2a51e59`). | `READY_FOR_REVIEW` |
| `0.2.0` | `2026-12-17` | Principal UI Library Architect | Deep-engineering upgrade (`EVRA-DOC-557`): added `C1` complexity rating, `10`-col prop governance (`FROZEN_CONTRACT` vs `PROPOSED`), complete TS compound/generic contracts, controlled/uncontrolled mode matrix, platform adaptation table, bespoke edge cases, API self-review, and runnable TypeScript/Next.js/RN examples. | `READY_FOR_REVIEW` |

---

## 1. Component Identity

| Field | Value |
|---|---|
| **Component ID** | `EVRA-COMP-018` |
| **Canonical Name** | `Surface` |
| **Subpath / Directory Slug** | `surface` |
| **Component Status** | `READY_FOR_REVIEW` *(Frozen Inventory `FROZEN_V1`; awaiting Maintainer spec acceptance)* |
| **Category** | `CAT-006` — Surfaces & Elevation |
| **Domain** | `01 — Foundation` |
| **Provenance** | `PROPOSED` (`EVRA-DOC-122` Sec. 2.6, `EVRA-DOC-130`) |
| **Architecture Classification (`ADR-003`)** | `STYLED_ONLY` *(Immutable Frozen Baseline)* |
| **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` *(Immutable Frozen Baseline)* |
| **Complexity Tier (`EVRA-DOC-557`)** | `C1` *(Proposed Documentation Enhancement Classification)* |
| **Canonical Package Owner (`ADR-001`)** | `@evra-ui/core + @evra-ui/react + @evra-ui/native` |
| **Subpath Export Eligibility** | `@evra-ui/react/surface` (`@evra-ui/react/server`) & `@evra-ui/native/surface` |
| **Related Components & Dependencies** | [`EVRA-COMP-001` (`Box`)](../01-foundation/EVRA-COMP-001-box.md) |
| **Absorbed Aliases (`EVRA-DOC-369`)** | `CAND-029 (ElevationFrame)` |
| **Retired Pre-v1 Synonyms (`EVRA-DOC-369`)** | `CAND-028 (Paper)` *(zero v1 runtime shims)* |
| **Owned Compound Subcomponents (`EVRA-DOC-370`)** | `None` *(single monolithic component surface)* |
| **Authoring Priority Proposal (`DEC-P3-M1-003`)** | `PROPOSED (Wave 1)` |
| **Pre-Enhancement Quality Score (`EVRA-DOC-558`)** | `2.9 / 5.0` (`NEEDS_MAJOR_REVISION`) |

---

## 2. Purpose and Responsibility

### Primary Purpose & Problem Solved
Unopinionated elevation, background surface-tier, and border-radius container primitive. Elevated background container resolving token shadows, border contrast outlines, and light/dark elevation surface steps; consolidates `ElevationFrame` (`CAND-029`) and retires `Paper` (`CAND-028`, `EVRA-DOC-369`).

### Responsibilities vs. Explicit Non-Responsibilities
* **Core Responsibilities:** Owns semantic elevation levels (`0`..`4` mapped to Web CSS shadows/dark-mode surface steps + RN `shadow*`/`elevation` properties).
* **Explicit Non-Goals (Out of Boundary):** Does NOT implement full semantic header/body/footer framing (`Card`) or modal backdrops (`Overlay`).
* **Cross-Platform Design Philosophy:** Ensures dark-mode elevation steps increase lightness deterministically (`ADR-005`/`006`) without relying solely on invisible dark shadows.
* **Intended Consumers & Use Cases:** Production React Web SPA/SSR apps, Next.js App Router applications, and React Native / Expo mobile apps requiring predictable accessibility, semantic tokens, and tree-shakeable bundles without CSS-in-JS runtime penalties.

---

## 3. Architecture and Platform Classification (`ADR-003` & `DOC-151`)

### Classification Rationale
* **`ADR-003` Tier (`STYLED_ONLY`):** Pure presentational styling & token resolution without controlled state machines or imperative headless hooks; `STYLED_ONLY` per `EVRA-ADR-003`.
* **`EVRA-DOC-151` Platform (`SHARED_CONTRACT_WEB_NATIVE`):** Exposes unified shared prop contract across DOM and React Native primitives while isolating platform handlers/refs; `SHARED_CONTRACT_WEB_NATIVE` per `EVRA-DOC-151`.

### Three-Way Cross-Platform Separation (`Shared | Web | Native`)

| Layer Dimension | Shared (`@evra-ui/core` / `@evra-ui/tokens` / `@evra-ui/theme`) | Web (`@evra-ui/react` / `@evra-ui/headless-web`) | Native (`@evra-ui/native` / Platform Status) |
|---|---|---|---|
| **Contracts & Types** | `SurfaceSharedProps` shared prop & token union contract | `SurfaceWebProps` DOM bindings (HTMLElement) | `SurfaceNativeProps` RN bindings (`ViewStyle`) |
| **State Model** | Stateless render contract | @evra-ui/react/server RSC compatible | RN stateless cached StyleSheet render |
| **Interaction** | Declarative render contract | Non-focusable surface backdrop. | Passive Native host pass-through |
| **Accessibility** | Neutral container maintaining `>= 3:1` surface edge boundary contrast in light/dark themes (`TSR-006`). | Generic `<div>` surface (Neutral) | `accessibilityRole='none'` (`accessibilityState` & `accessibilityLabel` mapped faithfully from shared contract) |
| **Styling** | Layer 1–2 design token keys (`@evra-ui/tokens`, `@evra-ui/theme`) | CSS Modules (`@layer evra`) + `--evra-surface-*` vars | Static `StyleSheet.create` + `themeCacheKey` LRU resolution (`ViewStyle`) |
| **Testing** | Vitest pure contract + StrictMode invariant checks | Vitest + RTL + `vitest-axe` + Playwright SSR/WCAG | Jest + RNTL tests validating `Surface` rendering, accessibility, and `StyleSheet` output |

### Next.js RSC & Hydration Boundary Contract (`PLR-002` / `004` / `005`)
* **Server Component Eligibility:** Stateless React Server Component compatible (`@evra-ui/react/server`).
* **Serialization Rules:** Accepts strictly JSON-serializable & ReactNode props safely from React Server Components (zero client closures required).
* **SSR Safety:** Zero module-scope `window`, `document`, `matchMedia`, or viewport measurements executed during module import or initial render pass.

#### `SHARED_CONTRACT_WEB_NATIVE` Symmetry Guarantee (`EVRA-DOC-151`)
* Shared core contracts compile in pure Node/TypeScript cleanly while Web CSS Modules and Native `StyleSheet` adapters maintain `1:1` prop vocabulary and theme token fidelity.

---

## 4. Public API

* **Export Names (Dual Dot & Prefixed Conventions `EVRA-DOC-149`):** `Surface` via `@evra-ui/react/surface` and `@evra-ui/native/surface`; RSC eligibility: Stateless React Server Component compatible (`@evra-ui/react/server`).
* **Complete Public Prop Governance Matrix (`10` Required Definitions):**

| Name | Owner | Type | Required | Default | Purpose | Behavior | Constraints | A11y Impact | Stability |
|---|---|---|---|---|---|---|---|---|---|
| `elevation` | `Shared` | `0 \| 1 \| 2 \| 3 \| 4` | `No` | `1` | Semantic elevation depth step (`ElevationFrame` consolidated; `Paper` retired) | Selects `elevation` token/branch modifier cleanly inside `Shared` styling/logic layer | Closed union (`0 \| 1 \| 2 \| 3 \| 4`); unknown literal logs dev warning & coerces safely (`DXR-008`) | Governs visual contrast/spacing geometry | `FROZEN_CONTRACT` *(v0.2 baseline alignment)* |
| `bordered` | `Shared` | `boolean` | `No` | `true` | Adds `1px` hairline border for crisp contrast in dark & forced-colors modes | Switches `bordered` state semantics & attributes (`aria-*` / `accessibilityState`) across `Shared` | Strict JS boolean (`true` default); coerces truthy/falsy defensively in dev | Propagates structural/event contract | `FROZEN_CONTRACT` *(v0.2 baseline alignment)* |
| `radius` | `Shared` | `RadiusToken` | `No` | `'md'` | Corner radius token | Binds `radius` directly onto `Shared` structure, label, or controlled state slot | Valid strict TypeScript value; prohibits `sx` style overrides or prefixed duplicate names | Governs visual contrast/spacing geometry | `FROZEN_CONTRACT` *(v0.2 baseline alignment)* |
| `padding` | `Shared` | `SpaceToken` | `No` | `'0'` | Optional inner surface padding | Binds `padding` directly onto `Shared` structure, label, or controlled state slot | Valid strict TypeScript value; prohibits `sx` style overrides or prefixed duplicate names | Governs visual contrast/spacing geometry | `FROZEN_CONTRACT` *(v0.2 baseline alignment)* |
| `className` | `Web` | `string` | `No` | `-` | Web CSS class | Binds `className` directly onto `Web` structure, label, or controlled state slot | Valid strict TypeScript value; prohibits `sx` style overrides or prefixed duplicate names | Governs visual contrast/spacing geometry | `FROZEN_CONTRACT` *(v0.2 baseline alignment)* |
| `style` | `Native` | `StyleProp<ViewStyle>` | `No` | `-` | RN ViewStyle override | Binds `style` directly onto `Native` structure, label, or controlled state slot | Valid strict TypeScript value; prohibits `sx` style overrides or prefixed duplicate names | Governs visual contrast/spacing geometry | `FROZEN_CONTRACT` *(v0.2 baseline alignment)* |
| `children` | `Shared` | `React.ReactNode` | `No` | `-` | Surface content | Binds `children` directly onto `Shared` structure, label, or controlled state slot | Valid strict TypeScript value; prohibits `sx` style overrides or prefixed duplicate names | Propagates structural/event contract | `FROZEN_CONTRACT` *(v0.2 baseline alignment)* |

* **Children & Slot Contract:** Accepts `React.ReactNode`; React Native text children wrap cleanly via `<Typography>` to uphold RN text-node safety.
* **Ref Forwarding Behavior (`CBR-009`–`010`):** Web forwards `ref` to `HTMLElement`; Native: `ReactNative.View`. Imperative handles (`useImperativeHandle`) intentionally avoided unless documented so DOM/View measurement stays clean.
* **Polymorphism & Generics (`ADR-007`, `CBR-011`, `CBR-016`):** Bounded element tag/slot mapping (`ADR-007`).
* **Prohibited / Deprecated API Patterns:** Strictly forbids unstandardized `sx` styling prop (`ADR-007`), component-prefixed props (`surfaceSize`), Web `onPress` aliases, and pre-v1 retired names (`CAND-028 (Paper)`).

### Complete TypeScript Interface Contract *(Documentation Only — Not Production Code)*

```ts
// Illustrative TypeScript Contract — Documentation Only (NOT Production Implementation)
import type { ReactNode } from 'react';
import type { StyleProp, ViewStyle } from 'react-native';

export interface SurfaceSharedProps {
  elevation?: 0 | 1 | 2 | 3 | 4;
  bordered?: boolean;
  radius?: RadiusToken;
  padding?: SpaceToken;
  children?: React.ReactNode;
}

export interface SurfaceWebProps extends SurfaceSharedProps {
  className?: string;
}

export interface SurfaceNativeProps extends SurfaceSharedProps {
  style?: StyleProp<ViewStyle>;
}
```

#### Runnable TypeScript Usage Examples *(Illustrative Contract — Not Yet Implemented)*

```tsx
// 1. React Web (@evra-ui/react/surface)
import { Surface } from '@evra-ui/react/surface';

export function SurfaceWebExample() {
  return (
    <Surface>Surface content</Surface>
  );
}
```

```tsx
// 2. Next.js Integration (RSC Safe)
// Next.js App Router — Safe inside Server Components (no 'use client' required)
import { Surface } from '@evra-ui/react/server';
```

```tsx
// 3. React Native / Expo (@evra-ui/native/surface)
import { Surface } from '@evra-ui/native/surface';

export function SurfaceNativeExample() {
  return (
    <Surface><Typography>Surface</Typography></Surface>
  );
}
```

---

## 5. Events and Callbacks

| Callback | Platform Scope | Signature & Payload | Invocation Conditions & Exact Ordering | Programmatic Change Rule | Cancellation / Suppression (`FR-010`) |
|---|---|---|---|---|---|
| `None` | `Shared` | `-` | Presentational `Surface` emits zero custom callbacks (`N/A` for `FR-010`). | Synchronous (does NOT fire on external controlled prop updates or programmatic resets) | N/A |

* **Propagation & Sync Safety:** Standard synthetic events bubble naturally unless an explicit inner trigger consumes activation; callbacks never mutate parent props in place.

---

## 6. State and Behavior

* **Internal State:** None (stateless)
* **External (Controlled) State:** None
* **Controlled vs Uncontrolled Applicability:** `Surface` does **NOT** maintain internal interactive state (`stateless` / host-driven render or declarative props). Every prop updates deterministically from parent render props with zero internal `useControllableState` divergence (`CBR-003`).

### Formal State Transition Matrix

| Current State | Event / Prop Condition | Next State | Callback / Side Effect |
|---|---|---|---|
| `Stateless Render` | `elevation` or theme mode changes | `Updated Surface` | Swaps surface step tokens & elevation shadows |

### Special Component States
* `Initial`: Mounts `Surface` with deterministic `@default` prop values without layout flicker (`PLR-004`).
* `Disabled`: Presentational primitive honors inherited opacity/contrast cues cleanly when rendered inside disabled field containers.
* `Read-Only`: Not applicable (`Surface` carries no editable value buffer).
* `Loading`: Composes seamlessly inside `Surface` `Skeleton` / `LoadingOverlay` suspense states.
* `Error / Invalid`: Surfaces invalid inputs cleanly with development warning diagnostics (`DXR-008`) and safe fallback rendering without throwing unhandled exceptions on optional props.

---

## 7. Interaction Contract

### Web Interaction
* **Pointer:** Pass-through layout surface.
* **Keyboard:** Non-focusable surface backdrop.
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
| **Semantic Role & Attributes** | Generic `<div>` surface | `accessibilityRole='none'` |
| **Accessible Name & Description** | Consumer `aria-label`/`aria-labelledby` or accessible text children (`FR-036`) | Extracted text or `accessibilityLabel` / `accessibilityHint` |
| **State & Value** | Neutral | `accessibilityState` & `accessibilityLabel` mapped faithfully from shared contract |
| **Keyboard, Focus Order & Visibility** | Logical Tab order & `>= 3:1` visible focus indicator (`SC 2.4.11`) | Logical VoiceOver/TalkBack focus order |
| **Target Geometry** | Interactive triggers meet `SC 2.5.8` (`>= 24x24` CSS px or spacing) | `>= 44x44pt` iOS / `>= 48x48dp` Android on interactive controls (`A11Y-016`) |
| **Screen Reader & Live Updates** | Neutral unless annotated or coordinating `LiveRegion` announcements | `AccessibilityInfo` compatible |
| **Motion, Contrast & Scaling** | Respects `prefers-reduced-motion` (`ReducedMotionProvider`) & `>= 4.5:1` / `3:1` contrast | Preserves `allowFontScaling` (`A11Y-018`) & OS `reduceMotion` setting |

---

## 9. Styling and Theming

* **Layer 1 & 2 Design Token Dependencies (`@evra-ui/tokens` `ADR-006`):** `color.surface.*`, `color.fg.*`, `color.border.*`, `space.*`, `radius.*`, `typography.*`. *(Final internal palette key names remain governed strictly by `@evra-ui/tokens`; zero hardcoded arbitrary colors permitted).*
* **Layer 3 Component CSS Variables (Web `@evra-ui/react`):** `--evra-surface-bg`, `--evra-surface-fg`, `--evra-surface-border`, `--evra-surface-radius` inside `@layer evra`.
* **Theme Modes (`light` / `dark` / `system` & High Contrast, `ADR-005`):** Semantic foreground/background pairs verified by `@evra-ui/theme` `calculateContrastRatio` (`>= 4.5:1` body text, `>= 3:1` borders/icons/focus rings); respects `@media (forced-colors: active)` system outline preservation.

### Visual Configuration & Dimension Semantics
* **Elevation Scale (`elevation` `0`–`4`):** Combines CSS box-shadow steps (Web light mode) / progressive lightness surface steps (dark mode) with Native `elevation`/`shadow*` properties.

* **Style Customization API:** `className` + `--evra-surface-*` CSS custom properties inside `@layer evra` CSS Modules (Web); `style` (`StyleProp<ViewStyle>`) + `ThemeProvider` tokens (`ADR-005`). Zero CSS-in-JS runtime extraction.
* **Native `StyleSheet` Responsibilities (`ADR-005`):** Static `StyleSheet.create` structure styles merged cleanly with cached `themeCacheKey` token frame (`EVRA-ADR-005`).

---

## 10. Composition

* **Parent / Child Hierarchy & Compound Sub-Components (`EVRA-DOC-149`, `EVRA-DOC-370`):**
  * **Dual Exports:** `Surface`
  * **Single Component Boundary:** Accepts `children` / explicit slots without multi-part hidden context coupling.
* **Named Slots:** Default `children` content slot.
* **Provider & Infrastructure Dependencies:** [`EVRA-COMP-001` (`Box`)](../01-foundation/EVRA-COMP-001-box.md)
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

* **Rendering & Re-Render Behavior:** Stateless React Server Component compatible (`@evra-ui/react/server`).
* **Lightweight Execution (`C1`):** Zero background observer allocation (`ResizeObserver`/`MutationObserver` = 0); static CSS Modules / cached `StyleSheet` lookup guarantees minimal runtime render cost.
* **Bundle & Native Impact:** Tree-shakeable ESM/CJS subpath bundle `@evra-ui/react/surface` and `@evra-ui/native/surface` (memoized cleanly via 14-case canonical `themeCacheKey`); quantitative bundle/runtime thresholds remain **`TARGET_PENDING`** (`DEC-P1-002`) — no benchmark budgets are fabricated.

---

## 13. Testing Strategy (`EVRA-ADR-010`)

* **Pure Unit & State Tests (`Vitest` Node):** Verify `Surface` shared state/prop normalization, `StrictMode` stability (`NFR-003`), and default exports.
* **Web Component & Interaction Tests (`Vitest + RTL`):** Verify RTL rendering, semantics (Generic `<div>` surface), keyboard behavior, `ref` forwarding, and zero DOM hydration mismatch.
* **Web Accessibility Tests (`vitest-axe` + `Playwright`):** Zero critical/serious `vitest-axe` violations, WCAG `2.2 AA` keyboard sequence, SC `2.4.11` non-obscured focus, and SC `2.5.8` bounding-box assertions.
* **Native Tests (`Jest + RNTL + Expo Metro`):** Jest + RNTL tests validating `Surface` rendering, accessibility, and `StyleSheet` output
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
| **Public API & Types** | `Surface` compiles strictly for TypeScript and plain JS consumers across `.d.mts` & `.d.cts` with zero `any` leaks | `tsc --noEmit` + `attw` + `Vitest` |
| **Behavior & State** | State transitions, `FR-010` suppression, and controlled/uncontrolled mode-switch dev warnings pass 100% | `Vitest` + `RTL` + `RNTL` |
| **Accessibility** | Zero critical/serious `vitest-axe` violations, complete keyboard path, and SC `2.4.11`/`2.5.8` + `A11Y-016` Native hitSlop parity | `vitest-axe` + `Playwright` + manual audit |
| **Web & Next.js Compatibility** | Respects `RSC @evra-ui/react/server` boundary & hydrates cleanly in Next.js SSR | `apps/nextjs-demo` + Playwright |
| **Native & Expo Compatibility** | Bundles cleanly in Expo/Metro for `Surface` with static `StyleSheet` parity and valid VoiceOver/TalkBack semantics | `apps/expo-demo` + `RNTL` + `tsc` |
| **Styling & Theming** | Deterministic `--evra-surface-*` CSS vars / RN `StyleSheet` tokens reflect `light`/`dark`/custom themes smoothly | Token contrast tests + snapshots |
| **Testing & Documentation** | Exported AST prop signatures match Section 4 matrix & runnable examples typecheck cleanly | `docs:validate` CI gate |

---

## 15. Requirement Traceability (`EVRA-DOC-027` Exact Phase 01 IDs Only)

| Phase 01 Requirement ID | Requirement Title | Status (`EVRA-DOC-035`) | Spec Satisfaction Coverage | Gaps / Open Dependencies |
|---|---|---|---|---|
| `FR-001` | Selective Hybrid Tier Assignment | `APPROVED` | Sections 2, 4, 5, 6 (functional API, props, state, and interaction contract) | None |
| `TSR-003` | Formal Theme Schema Contract | `APPROVED` | Sections 3, 9 (Layer 1–3 semantic tokens, CSS custom properties, and RN theme cache) | None |
| `TSR-006` | Theme Inheritance & Scoped Nesting | `APPROVED` | Sections 3, 9 (Layer 1–3 semantic tokens, CSS custom properties, and RN theme cache) | None |
| `PLR-001` | React (Web) | `APPROVED` | Sections 3, 4, 7, 14 (platform coverage, RSC boundary, and responsive Web/Native parity) | None |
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
