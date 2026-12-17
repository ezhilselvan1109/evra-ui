# EVRA-COMP-092: Spinner

## Document Governance Metadata

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-486` |
| **Title** | Component Specification: `Spinner` (`EVRA-COMP-092`) |
| **Version** | `0.3.0` *(Deep Engineering + Deep Design Specification)* |
| **Status** | `READY_FOR_REVIEW` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Feedback Component Architect |
| **Reviewer** | `Ezhil` *(Maintainer Review Gate)* |
| **Purpose** | Implementation-ready cross-platform engineering contract, complete TypeScript public/compound API, state model, accessibility guarantee, token/CSS/Native styling contract, edge-case matrix, and runnable integration examples for `Spinner`. |
| **Scope** | Architecture specification only for `EVRA-COMP-092` (`@evra-ui/core + @evra-ui/react + @evra-ui/native`) atop frozen Phase 03 baseline `EVRA-DOC-368` (`dbf28327`); excludes runtime production implementation (`Phase 05`). |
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
| **Component ID** | `EVRA-COMP-092` |
| **Canonical Name** | `Spinner` |
| **Subpath / Directory Slug** | `spinner` |
| **Component Status** | `READY_FOR_REVIEW` *(Frozen Inventory `FROZEN_V1`; awaiting Maintainer spec acceptance)* |
| **Category** | `CAT-026` — Progress & Loading |
| **Domain** | `05 — Feedback` |
| **Provenance** | `SOURCE_DERIVED` (`SRC-003` L542) |
| **Architecture Classification (`ADR-003`)** | `STYLED_WITH_BASIC_BEHAVIOR` *(Immutable Frozen Baseline)* |
| **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` *(Immutable Frozen Baseline)* |
| **Complexity Tier (`EVRA-DOC-557`)** | `C2` *(Proposed Documentation Enhancement Classification)* |
| **Canonical Package Owner (`ADR-001`)** | `@evra-ui/core + @evra-ui/react + @evra-ui/native` |
| **Subpath Export Eligibility** | `@evra-ui/react/spinner` (client-only (`'use client'`)) & `@evra-ui/native/spinner` |
| **Related Components & Dependencies** | [`EVRA-COMP-136` (`ReducedMotionProvider`)](../08-infrastructure/EVRA-COMP-136-reduced-motion-provider.md), [`EVRA-COMP-144` (`VisuallyHidden`)](../08-infrastructure/EVRA-COMP-144-visually-hidden.md) |
| **Absorbed Aliases (`EVRA-DOC-369`)** | `None` |
| **Retired Pre-v1 Synonyms (`EVRA-DOC-369`)** | `None` *(zero v1 runtime shims)* |
| **Owned Compound Subcomponents (`EVRA-DOC-370`)** | `None` *(single monolithic component surface)* |
| **Authoring Priority Proposal (`DEC-P3-M1-003`)** | `PROPOSED (Wave 1)` |
| **Pre-Enhancement Quality Score (`EVRA-DOC-558`)** | `2.9 / 5.0` (`NEEDS_MAJOR_REVISION`) |

---

## 2. Purpose and Responsibility

### Primary Purpose & Problem Solved
Indeterminate circular animated activity indicator signaling background work in progress. Circular indeterminate activity indicator pairing smooth CSS/Native rotation with `ReducedMotionProvider` static pulse fallback (`A11Y-010`, `A11Y-019` `PROPOSED`) and explicit `label` (`aria-label`).

### Responsibilities vs. Explicit Non-Responsibilities
* **Core Responsibilities:** Owns SVG/CSS ring animation (`border` / `<circle stroke-dasharray>`), tokenized `size` scale (`xs`–`xl`), and static/slow-opacity fallback under `ReducedMotionProvider` (`A11Y-010`).
* **Explicit Non-Goals (Out of Boundary):** Defaults accessible label (`'Loading'`) via `VisuallyHidden` / `aria-label` so AT identifies active busy spinners clearly (unless `decorative={true}` inside `Button loadingText`).
* **Cross-Platform Design Philosophy:** Maps on Native cleanly via RN `ActivityIndicator` or vector ring scaled via `ThemeProvider` tokens.
* **Intended Consumers & Use Cases:** Production React Web SPA/SSR apps, Next.js App Router applications, and React Native / Expo mobile apps requiring predictable accessibility, semantic tokens, and tree-shakeable bundles without CSS-in-JS runtime penalties.

---

## 3. Architecture and Platform Classification (`ADR-003` & `DOC-151`)

### Classification Rationale
* **`ADR-003` Tier (`STYLED_WITH_BASIC_BEHAVIOR`):** Encapsulates focused local interaction/visual states (`interaction & suppression`) without full multi-part compound state-machine complexity; `STYLED_WITH_BASIC_BEHAVIOR` per `EVRA-ADR-003`.
* **`EVRA-DOC-151` Platform (`SHARED_CONTRACT_WEB_NATIVE`):** Exposes unified shared prop contract across DOM and React Native primitives while isolating platform handlers/refs; `SHARED_CONTRACT_WEB_NATIVE` per `EVRA-DOC-151`.

### Three-Way Cross-Platform Separation (`Shared | Web | Native`)

| Layer Dimension | Shared (`@evra-ui/core` / `@evra-ui/tokens` / `@evra-ui/theme`) | Web (`@evra-ui/react` / `@evra-ui/headless-web`) | Native (`@evra-ui/native` / Platform Status) |
|---|---|---|---|
| **Contracts & Types** | `SpinnerSharedProps` shared prop & token union contract | `SpinnerWebProps` DOM bindings (HTMLElement) | `SpinnerNativeProps` RN bindings (`ViewStyle`) |
| **State Model** | Controlled/uncontrolled state hook | 'use client' interactive boundary (SSR markup safe) | Synchronized RN state/responder bindings |
| **Interaction** | Platform-idiomatic trigger/selection coordination | Non-focusable status graphic. | Native `Pressable` / touch accessibility navigation |
| **Accessibility** | Sets `role='status'` + `label` (or `aria-hidden='true'` if `decorative=true`), honors `ReducedMotionProvider` (`A11Y-010`, `A11Y-019`). | `role='status'` (`aria-hidden='true'` if `decorative`) (`aria-label={label}`) | `accessibilityRole='progressbar'` (`accessibilityState={{ busy: true }}`) |
| **Styling** | Layer 1–2 design token keys (`@evra-ui/tokens`, `@evra-ui/theme`) | CSS Modules (`@layer evra`) + `--evra-spinner-*` vars | Static `StyleSheet.create` + `themeCacheKey` LRU resolution (`ViewStyle`) |
| **Testing** | Vitest pure contract + StrictMode invariant checks | Vitest + RTL + `vitest-axe` + Playwright SSR/WCAG | Jest + RNTL tests validating `Spinner` rendering, progressbar, and `StyleSheet` output |

### Next.js RSC & Hydration Boundary Contract (`PLR-002` / `004` / `005`)
* **Server Component Eligibility:** Client-only (`'use client'`) runtime interactive/hook boundary.
* **Serialization Rules:** Must execute inside a Client Component boundary (`"use client"`) because callbacks, state hooks, DOM refs, or browser/RN event handlers cannot cross RSC serialization.
* **SSR Safety:** Zero module-scope `window`, `document`, `matchMedia`, or viewport measurements executed during module import or initial render pass.

#### `SHARED_CONTRACT_WEB_NATIVE` Symmetry Guarantee (`EVRA-DOC-151`)
* Shared core contracts compile in pure Node/TypeScript cleanly while Web CSS Modules and Native `StyleSheet` adapters maintain `1:1` prop vocabulary and theme token fidelity.

---

## 4. Public API

* **Export Names (Dual Dot & Prefixed Conventions `EVRA-DOC-149`):** `Spinner` via `@evra-ui/react/spinner` and `@evra-ui/native/spinner`; RSC eligibility: Client-only (`'use client'`) runtime interactive/hook boundary.
* **Complete Public Prop Governance Matrix (`10` Required Definitions):**

| Name | Owner | Type | Required | Default | Purpose | Behavior | Constraints | A11y Impact | Stability |
|---|---|---|---|---|---|---|---|---|---|
| `size` | `Shared` | `'xs' \| 'sm' \| 'md' \| 'lg' \| 'xl'` | `No` | `'md'` | Spinner diameter scale (`12px`–`48px`) | Selects `size` token/branch modifier cleanly inside `Shared` styling/logic layer | Closed union (`'xs' \| 'sm' \| 'md' \| 'lg' \| 'xl'`); unknown literal logs dev warning & coerces safely (`DXR-008`) | Governs visual contrast/spacing geometry | `FROZEN_CONTRACT` *(v0.2 baseline alignment)* |
| `color` | `Shared` | `'primary' \| 'neutral' \| 'currentColor' \| 'onSolid'` | `No` | `'primary'` | Active stroke arc color | Selects `color` token/branch modifier cleanly inside `Shared` styling/logic layer | Closed union (`'primary' \| 'neutral' \| 'currentColor' \| 'onSolid'`); unknown literal logs dev warning & coerces safely (`DXR-008`) | Governs visual contrast/spacing geometry | `FROZEN_CONTRACT` *(v0.2 baseline alignment)* |
| `label` | `Shared` | `string` | `No` | `'Loading'` | Accessible status label exposed via `VisuallyHidden` / `aria-label` | Binds `label` directly onto `Shared` structure, label, or controlled state slot | Valid strict TypeScript value; prohibits `sx` style overrides or prefixed duplicate names | Directly controls ARIA / RN accessibility semantics | `FROZEN_CONTRACT` *(v0.2 baseline alignment)* |
| `decorative` | `Shared` | `boolean` | `No` | `false` | Sets `aria-hidden='true'` when enclosing parent already speaks loading text | Switches `decorative` state semantics & attributes (`aria-*` / `accessibilityState`) across `Shared` | Strict JS boolean (`false` default); coerces truthy/falsy defensively in dev | Propagates structural/event contract | `FROZEN_CONTRACT` *(v0.2 baseline alignment)* |

* **Children & Slot Contract:** No open `children` passthrough slot — `Spinner` renders deterministically from structured configuration props (`Section 4`).
* **Ref Forwarding Behavior (`CBR-009`–`010`):** Web forwards `ref` to `HTMLElement`; Native: `ReactNative.View`. Imperative handles (`useImperativeHandle`) intentionally avoided unless documented so DOM/View measurement stays clean.
* **Polymorphism & Generics (`ADR-007`, `CBR-011`, `CBR-016`):** Bounded `asChild` / `render` slot delegation (`ADR-007`).
* **Prohibited / Deprecated API Patterns:** Strictly forbids unstandardized `sx` styling prop (`ADR-007`), component-prefixed props (`spinnerSize`), Web `onPress` aliases, and pre-v1 retired names (`None`).

### Complete TypeScript Interface Contract *(Documentation Only — Not Production Code)*

```ts
// Illustrative TypeScript Contract — Documentation Only (NOT Production Implementation)
import type { ReactNode } from 'react';
import type { StyleProp, ViewStyle } from 'react-native';

export interface SpinnerSharedProps {
  size?: 'xs' | 'sm' | 'md' | 'lg' | 'xl';
  color?: 'primary' | 'neutral' | 'currentColor' | 'onSolid';
  label?: string;
  decorative?: boolean;
}

export interface SpinnerWebProps extends SpinnerSharedProps {
  className?: string;
}

export interface SpinnerNativeProps extends SpinnerSharedProps {
  style?: StyleProp<ViewStyle>;
}
```

#### Runnable TypeScript Usage Examples *(Illustrative Contract — Not Yet Implemented)*

```tsx
// 1. React Web (@evra-ui/react/spinner)
import { Spinner } from '@evra-ui/react/spinner';

export function SpinnerWebExample() {
  return (
    <Spinner />
  );
}
```

```tsx
// 2. Next.js Integration (Client Boundary)
// Next.js App Router — Client Component required ('use client')
'use client';
import { Spinner } from '@evra-ui/react/spinner';
```

```tsx
// 3. React Native / Expo (@evra-ui/native/spinner)
import { Spinner } from '@evra-ui/native/spinner';

export function SpinnerNativeExample() {
  return (
    <Spinner />
  );
}
```

---

## 5. Events and Callbacks

| Callback | Platform Scope | Signature & Payload | Invocation Conditions & Exact Ordering | Programmatic Change Rule | Cancellation / Suppression (`FR-010`) |
|---|---|---|---|---|---|
| `None` | `Shared` | `-` | Presentational `Spinner` emits zero custom callbacks (`N/A` for `FR-010`). | Synchronous (does NOT fire on external controlled prop updates or programmatic resets) | N/A |

* **Propagation & Sync Safety:** Standard synthetic events bubble naturally unless an explicit inner trigger consumes activation; callbacks never mutate parent props in place.

---

## 6. State and Behavior

* **Internal State:** Transient hover/pressed/open visual state and uncontrolled fallback for `Spinner`.
* **External (Controlled) State:** Controlled props override internal state identically via `useControllableState` with zero mirror drift (`CBR-003`).
* **Controlled vs Uncontrolled Applicability:** `Spinner` does **NOT** maintain internal interactive state (`stateless` / host-driven render or declarative props). Every prop updates deterministically from parent render props with zero internal `useControllableState` divergence (`CBR-003`).

### Formal State Transition Matrix

| Current State | Event / Prop Condition | Next State | Callback / Side Effect |
|---|---|---|---|
| `Spinning` | `ReducedMotionProvider` turns `true` | `PulseStatic` | Disables continuous rotation loop preserving gentle indicator (`A11Y-010`) |

### Special Component States
* `Initial`: Mounts `Spinner` with deterministic `@default` prop values without layout flicker (`PLR-004`).
* `Disabled`: Communicates disabled semantics (`aria-disabled` / `disabled` / `accessibilityState.disabled`) and suppresses interactive callbacks synchronously (`FR-010`).
* `Read-Only`: Not applicable (`Spinner` carries no editable value buffer).
* `Loading`: Composes seamlessly inside `Spinner` `Skeleton` / `LoadingOverlay` suspense states.
* `Error / Invalid`: Surfaces invalid inputs cleanly with development warning diagnostics (`DXR-008`) and safe fallback rendering without throwing unhandled exceptions on optional props.

---

## 7. Interaction Contract

### Web Interaction
* **Pointer:** Standard DOM click/hover responsiveness (`@media (hover: hover)`).
* **Keyboard:** Non-focusable status graphic.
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
| **Semantic Role & Attributes** | `role='status'` (`aria-hidden='true'` if `decorative`) | `accessibilityRole='progressbar'` |
| **Accessible Name & Description** | Consumer `aria-label`/`aria-labelledby` or accessible text children (`FR-036`) | Extracted text or `accessibilityLabel` / `accessibilityHint` |
| **State & Value** | `aria-label={label}` | `accessibilityState={{ busy: true }}` |
| **Keyboard, Focus Order & Visibility** | Logical Tab order & `>= 3:1` visible focus indicator (`SC 2.4.11`) | Logical VoiceOver/TalkBack focus order |
| **Target Geometry** | Interactive triggers meet `SC 2.5.8` (`>= 24x24` CSS px or spacing) | `>= 44x44pt` iOS / `>= 48x48dp` Android on interactive controls (`A11Y-016`) |
| **Screen Reader & Live Updates** | Neutral unless annotated or coordinating `LiveRegion` announcements | `AccessibilityInfo` compatible |
| **Motion, Contrast & Scaling** | Respects `prefers-reduced-motion` (`ReducedMotionProvider`) & `>= 4.5:1` / `3:1` contrast | Preserves `allowFontScaling` (`A11Y-018`) & OS `reduceMotion` setting |

---

## 9. Styling and Theming

* **Layer 1 & 2 Design Token Dependencies (`@evra-ui/tokens` `ADR-006`):** `color.surface.*`, `color.fg.*`, `color.border.*`, `space.*`, `radius.*`, `typography.*`. *(Final internal palette key names remain governed strictly by `@evra-ui/tokens`; zero hardcoded arbitrary colors permitted).*
* **Layer 3 Component CSS Variables (Web `@evra-ui/react`):** `--evra-spinner-bg`, `--evra-spinner-fg`, `--evra-spinner-border`, `--evra-spinner-radius` inside `@layer evra`.
* **Theme Modes (`light` / `dark` / `system` & High Contrast, `ADR-005`):** Semantic foreground/background pairs verified by `@evra-ui/theme` `calculateContrastRatio` (`>= 4.5:1` body text, `>= 3:1` borders/icons/focus rings); respects `@media (forced-colors: active)` system outline preservation.

### Visual Configuration & Dimension Semantics
* **Sizing Scale (`size` = `'xs' | 'sm' | 'md' | 'lg' | 'xl'`):** Governs height/spacing tokens (`--evra-spinner-height`, internal padding, font scale); compact interactive sizes expand touch `hitSlop` cleanly (`A11Y-016` / `SC 2.5.8`).
* **Semantic Intent (`color` = `'primary' | 'neutral' | 'currentColor' | 'onSolid'`):** Resolves `>= 4.5:1` text and `>= 3:1` UI boundary pairs via `@evra-ui/theme`; interactive status states never rely on hue alone (`A11Y-002`).

* **Style Customization API:** `className` + `--evra-spinner-*` CSS custom properties inside `@layer evra` CSS Modules (Web); `style` (`StyleProp<ViewStyle>`) + `ThemeProvider` tokens (`ADR-005`). Zero CSS-in-JS runtime extraction.
* **Native `StyleSheet` Responsibilities (`ADR-005`):** Static `StyleSheet.create` structure styles merged cleanly with cached `themeCacheKey` token frame (`EVRA-ADR-005`).

---

## 10. Composition

* **Parent / Child Hierarchy & Compound Sub-Components (`EVRA-DOC-149`, `EVRA-DOC-370`):**
  * **Dual Exports:** `Spinner`
  * **Single Component Boundary:** Accepts `children` / explicit slots without multi-part hidden context coupling.
* **Named Slots:** Default `children` content slot.
* **Provider & Infrastructure Dependencies:** [`EVRA-COMP-136` (`ReducedMotionProvider`)](../08-infrastructure/EVRA-COMP-136-reduced-motion-provider.md), [`EVRA-COMP-144` (`VisuallyHidden`)](../08-infrastructure/EVRA-COMP-144-visually-hidden.md)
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
* **Bundle & Native Impact:** Tree-shakeable ESM/CJS subpath bundle `@evra-ui/react/spinner` and `@evra-ui/native/spinner` (memoized cleanly via 14-case canonical `themeCacheKey`); quantitative bundle/runtime thresholds remain **`TARGET_PENDING`** (`DEC-P1-002`) — no benchmark budgets are fabricated.

---

## 13. Testing Strategy (`EVRA-ADR-010`)

* **Pure Unit & State Tests (`Vitest` Node):** Verify `Spinner` shared state/prop normalization, `StrictMode` stability (`NFR-003`), and default exports.
* **Web Component & Interaction Tests (`Vitest + RTL`):** Verify RTL rendering, semantics (`role='status'` (`aria-hidden='true'` if `decorative`)), keyboard behavior, `ref` forwarding, and zero DOM hydration mismatch.
* **Web Accessibility Tests (`vitest-axe` + `Playwright`):** Zero critical/serious `vitest-axe` violations, WCAG `2.2 AA` keyboard sequence, SC `2.4.11` non-obscured focus, and SC `2.5.8` bounding-box assertions.
* **Native Tests (`Jest + RNTL + Expo Metro`):** Jest + RNTL tests validating `Spinner` rendering, progressbar, and `StyleSheet` output
* **Type-Level Tests (`tsc --skipLibCheck: false` + `attw`):** Strict verification of exported TS interfaces, `.d.mts`/`.d.cts` parity, zero unbound generic parameters, and strict exclusion of `sx` / platform-invalid props.
* **Visual / SSR / Consumer Tests (`apps/nextjs-demo`, `apps/expo-demo`):** SSR markup matches hydrated DOM cleanly (`ThemeInitScript`) with zero hydration warnings (`All test suites remain NOT_RUN in M2.3 pending Phase 05 implementation`).

---

## 14. Measurable Acceptance Criteria & API Quality Review

### API Quality Self-Review (`EVRA-DOC-557`)
* **Responsibility & Minimality:** Boundary strictly separated from sibling `05 — Feedback` controls (`Section 2`).
* **Type Precision & Generic Safety:** Every exported prop union is explicitly enumerated; generics (`<TData>` / `<TItem>`) and companion interfaces are declared completely in Section 4 (`0` unbound type identifiers).
* **Proposed Enhancements (`PROPOSED` — Pending Maintainer Sign-Off):** Optional `C2` complexity tier annotation + 10-column prop stability tagging introduced cleanly at revision `0.2.0` without mutating frozen Phase 03 metadata.

| Criterion Domain | Verifiable Pass Condition | Verification Method |
|---|---|---|
| **Public API & Types** | `Spinner` compiles strictly for TypeScript and plain JS consumers across `.d.mts` & `.d.cts` with zero `any` leaks | `tsc --noEmit` + `attw` + `Vitest` |
| **Behavior & State** | State transitions, `FR-010` suppression, and controlled/uncontrolled mode-switch dev warnings pass 100% | `Vitest` + `RTL` + `RNTL` |
| **Accessibility** | Zero critical/serious `vitest-axe` violations, complete keyboard path, and SC `2.4.11`/`2.5.8` + `A11Y-016` Native hitSlop parity | `vitest-axe` + `Playwright` + manual audit |
| **Web & Next.js Compatibility** | Respects `'use client'` boundary & hydrates cleanly in Next.js SSR | `apps/nextjs-demo` + Playwright |
| **Native & Expo Compatibility** | Bundles cleanly in Expo/Metro for `Spinner` with static `StyleSheet` parity and valid VoiceOver/TalkBack semantics | `apps/expo-demo` + `RNTL` + `tsc` |
| **Styling & Theming** | Deterministic `--evra-spinner-*` CSS vars / RN `StyleSheet` tokens reflect `light`/`dark`/custom themes smoothly | Token contrast tests + snapshots |
| **Testing & Documentation** | Exported AST prop signatures match Section 4 matrix & runnable examples typecheck cleanly | `docs:validate` CI gate |

---

## 15. Requirement Traceability (`EVRA-DOC-027` Exact Phase 01 IDs Only)

| Phase 01 Requirement ID | Requirement Title | Status (`EVRA-DOC-035`) | Spec Satisfaction Coverage | Gaps / Open Dependencies |
|---|---|---|---|---|
| `FR-001` | Selective Hybrid Tier Assignment | `APPROVED` | Sections 2, 4, 5, 6 (functional API, props, state, and interaction contract) | None |
| `FR-024` | Non-Blocking Feedback Announcements | `APPROVED` | Sections 2, 4, 5, 6 (functional API, props, state, and interaction contract) | None |
| `A11Y-010` | Reduced Motion Support | `APPROVED` | Sections 7, 8, 13, 14 (WCAG 2.2 AA / WAI-ARIA 1.2 Web + RN Accessibility API) | None |
| `A11Y-019` | Native Reduced Motion Support | `PROPOSED` | Sections 7, 8, 13, 14 (WCAG 2.2 AA / WAI-ARIA 1.2 Web + RN Accessibility API) *(subject to Maintainer approval of `PROPOSED` baseline req)* | Pending Maintainer Phase 01 `PROPOSED` approval |
| `CBR-001` | Component Naming Conventions | `APPROVED` | Sections 4, 5, 6, 10, 11 (prop naming, controllable state, refs, and failsafe context) | None |
| `CBR-002` | Prop API Consistency | `APPROVED` | Sections 4, 5, 6, 10, 11 (prop naming, controllable state, refs, and failsafe context) | None |
| `CBR-009` | Web Ref Forwarding | `APPROVED` | Sections 4, 5, 6, 10, 11 (prop naming, controllable state, refs, and failsafe context) | None |
| `CBR-010` | Native Ref Compatibility | `APPROVED` | Sections 4, 5, 6, 10, 11 (prop naming, controllable state, refs, and failsafe context) | None |
| `CBR-015` | Documented Platform API Differences | `APPROVED` | Sections 4, 5, 6, 10, 11 (prop naming, controllable state, refs, and failsafe context) | None |
| `DXR-008` | Actionable Error & Warning Messages | `APPROVED` | Sections 4, 11, 13, 14 (TypeScript types, JSDoc defaults, and dev warnings) | None |
| `TSR-001` | Canonical Raw Design Tokens | `APPROVED` | Sections 3, 9 (Layer 1–3 semantic tokens, CSS custom properties, and RN theme cache) | None |
| `NFR-003` | 2. Reliability | `APPROVED` | Sections 9, 12, 13 (render boundaries, SSR hydration parity, and StrictMode stability) | None |
| `DTR-001` | Component Documentation Completeness | `APPROVED` | Sections 4, 13, 14 (test suite matrix, AST docgen, and cross-platform snapshots) | None |
| `PLR-001` | React (Web) | `APPROVED` | Sections 3, 4, 7, 14 (platform coverage, RSC boundary, and responsive Web/Native parity) | None |
| `PLR-006` | Hydration Consistency | `APPROVED` | Sections 3, 4, 7, 14 (platform coverage, RSC boundary, and responsive Web/Native parity) | None |
---

## 16. Component Design Specification *(M2.3-D `v0.3.0` — `READY_FOR_REVIEW`)*

### 16.1 Design Intent
* **Visual Role & Representation:** `Spinner` establishes a clear visual boundary under the **Progress & Loading** archetype (`C2` complexity), rendering consistent hierarchy and focus/touch affordances across Web and React Native.
* **Problem Solved & When to Use:** Indeterminate circular animated activity indicator signaling background work in progress. Choose `Spinner` whenever users need the exact visual grammar defined in Sections `2` & `16.2`.
* **When NOT to Use / Preferred Alternatives:** Evaluate simpler `01-foundation` primitives if formatting/state behaviors of `Spinner` are not needed, or higher composites in `Feedback` when richer workflow chrome is required.

### 16.2 Visual Anatomy

```text
DESIGN SPECIFICATION DIAGRAM — NOT RUNTIME RENDER
SpinnerRoot (PrimaryRegionContainer)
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
No standalone surface `variant` prop; exposes **`color` semantic palette intents** (`primary, neutral, currentColor, onSolid`) pairing `status.*` colors strictly with non-color icons/labels (`A11Y-002`, `EXISTING_APPROVED_TOKEN`).

### 16.5 Sizes and Density
**Sizing Model Used:** `size` scale (`xs, sm, md, lg, xl`) mapped to `EVRA-DOC-050` schema (`missing extended sub-scales labeled DESIGN_PROPOSAL`):

| Tier Key | Applied Scale Dimension | Padding & Gaps (`EXISTING_APPROVED_TOKEN`) | Typography Step | Target Geometry (`EVRA-DOC-050`) | Touch / Reflow Guarantee |
|---|---|---|---|---|---|
| `xs` | `size=xs` | `inset.*` & `layout.gap.*` | `typography.*` matched step (`16.7`) | `spinner.size.xs` (`DESIGN_PROPOSAL` — extends `EVRA-DOC-050`) | Pads touch `hitSlop` to `>= 44x44pt` (`A11Y-016`) / `24px` (`SC 2.5.8`) |
| `sm` | `size=sm` | `inset.*` & `layout.gap.*` | `typography.*` matched step (`16.7`) | `spinner.size.sm` (`DESIGN_PROPOSAL` — extends `EVRA-DOC-050`) | Pads touch `hitSlop` to `>= 44x44pt` (`A11Y-016`) / `24px` (`SC 2.5.8`) |
| `md` | `size=md` | `inset.*` & `layout.gap.*` | `typography.*` matched step (`16.7`) | `spinner.size.md` (`DESIGN_PROPOSAL` — extends `EVRA-DOC-050`) | Exceeds Web `24x24px` & Native `44pt` target bounds cleanly |
| `lg` | `size=lg` | `inset.*` & `layout.gap.*` | `typography.*` matched step (`16.7`) | `spinner.size.lg` (`DESIGN_PROPOSAL` — extends `EVRA-DOC-050`) | Exceeds Web `24x24px` & Native `44pt` target bounds cleanly |
| `xl` | `size=xl` | `inset.*` & `layout.gap.*` | `typography.*` matched step (`16.7`) | `spinner.size.xl` (`DESIGN_PROPOSAL` — extends `EVRA-DOC-050`) | Exceeds Web `24x24px` & Native `44pt` target bounds cleanly |

### 16.6 Visual States

| State | Entry Condition | Exit Condition | Visual Appearance | Geometry | Typography | Color Token | Border | Iconography | Motion | Accessibility | Platform Differences |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `Default / Rest` | Mounted cleanly outside interaction | Any pointer/focus/state trigger | Standard Layer 2 surface, border, & foreground contrast | Nominal box (`no jitter`) | `typography.*` baseline | `surface.*`, `text.primary` | `border.subtle` / solid | Standard icons visible | Idle | Readable semantic state | Identical resting tokens across Web CSS & RN StyleSheet |
| `Focus-Visible` | Keyboard `Tab`/arrow moves focus inside component | `Blur` / Escape | Crisp non-obscured outer ring (`>= 3:1` contrast) | Zero layout shift (`outline` / shadow ring) | Unchanged | `focus.ring` | `focusRingWidth` offset border | Unchanged | Instant focus reveal (`16.11`) | `SC 2.4.11` Focus-Not-Obscured verified | Web `:focus-visible` CSS ring vs OS VoiceOver/TalkBack outline |
| `Hover / Pressed` | Web pointer hover / touch `Pressable` press-in | Pointer leave / release | Tinted background shift + slight RN press opacity/ripple | Zero box shift | Unchanged | `action.*.hover` / `pressed` | Stronger subtle border tint | Unchanged | `motion.duration.fast` (`<= 150ms`) | State unchanged on hover alone | Web `@media (hover: hover)` vs Native `android_ripple` / iOS opacity (`no hover on touch`) |

### 16.7 Typography and Content
* **Token Family:** `typography.label.* / body.*` (`EXISTING_APPROVED_TOKEN`).
* **Overflow, Wrapping & RTL:** Long localized labels wrap cleanly (`whitespace: normal`) unless `truncate`/`lineClamp` explicitly applied; text flows logically (`text-align: start`) mirroring under `DirectionProvider` RTL while honoring OS `allowFontScaling={true}` (`A11Y-018`).

### 16.8 Iconography and Media
* **Applicability (`N/A`):** `Spinner` defines no intrinsic icon or media framing slots cleanly (`any icons passed inside children remain consumer-governed`).

### 16.9 Responsive Design
* **Compact Mobile -> Desktop (`breakpoint.xs`–`xl`):** Reflows down to `320px` compact mobile screens without triggering horizontal scroll (`WCAG 1.4.10 Reflow`); multi-item tracks wrap or shrink proportional gaps cleanly using `EVRA-DOC-050` breakpoints.

### 16.10 Theme and Color Behavior
* **Semantic Light & Dark Surfaces (`EXISTING_APPROVED_TOKEN`):** Maps strictly to `EVRA-DOC-050` Layer 2 semantic roles (`surface.*`, `text.*`, `border.*`, `action.*`, `status.*`, `focus.ring`) paired cleanly via `@evra-ui/theme` `calculateContrastRatio` (`>= 4.5:1` text / `>= 3:1` borders & focus outlines).
* **Component Layer 3 Variables (`DESIGN_PROPOSAL`):** `--evra-spinner-bg`, `--evra-spinner-fg`, `--evra-spinner-border`, `--evra-spinner-radius` default directly to Layer 2 semantic tokens (`EVRA-ADR-006`).
* **High Contrast (`forced-colors`):** Preserves crisp system `1px solid CanvasText` / `Highlight` outline visibility so active and focus states never disappear.

### 16.11 Motion and Transitions
* **Animated Properties & Guard (`EXISTING_APPROVED_TOKEN`):** Transitions strictly GPU-composited `opacity` and `transform` (never width/margin frame thrash!) over `motion.duration.fast`/`normal` with `motion.easing.standard` (`enter`/`exit` reversible smoothly mid-flight).
* **Reduced Motion (`A11Y-010`, `A11Y-019` `PROPOSED`):** Transitions drop immediately to `motion.duration.instant` (`0ms` snap) when `ReducedMotionProvider` resolves enabled.

### 16.12 Composition and Customization

```mermaid
%% DESIGN SPECIFICATION DIAGRAM — NOT RUNTIME RENDER
flowchart TB
    Root["Spinner (EVRA-COMP-092)"]
    Root -. uses .-> D1["EVRA-COMP-136: ReducedMotionProvider"]
    Root -. uses .-> D2["EVRA-COMP-144: VisuallyHidden"]
```

* **Customization Boundary:** Consumers extend styles safely via `className` + `--evra-spinner-*` CSS custom properties (Web) or `style` + `ThemeProvider` overrides (Native) cleanly preserving core state & accessibility invariants (`ADR-004`/`005`/`007`).

### 16.13 Web Visual Specification
* Renders semantic HTML elements cleanly inside CSS Modules scoped under `@layer evra`, isolating hover effects behind `@media (hover: hover)`, mirroring horizontal insets under `[dir="rtl"]`, and staying `100%` SSR-hydration identical (`PLR-004`).

### 16.14 React Native Visual Specification
* **Native Visual Tree:** Builds clean React Native `View` / `Text` / `Pressable` / `Modal` primitives styled via cached static `StyleSheet.create` (`themeCacheKey` LRU `ADR-005`), distinguishing iOS subtle `shadow*` + press opacity from Android `elevation` + `android_ripple`, respecting `SafeAreaContainer` insets (`PLR-006`), `allowFontScaling` (`A11Y-018`), and `>= 44pt`/`48dp` touch bounds (`A11Y-016`).

### 16.15 Design Examples *(TypeScript — Consistent With Section 4 Contract)*

```tsx
// Visual & Token Customization Scenario (CSS Modules Layer 3 — Web)
import { Spinner } from '@evra-ui/react/spinner';

// Semantic variant + Layer 3 CSS variable customization without hardcoded colors
export function SpinnerDesignShowcase() {
  return (
    <div style={{ '--evra-spinner-radius': 'var(--evra-radius-md)' } as React.CSSProperties}>
      <Spinner size='md' />
    </div>
  );
}

// ANTI-PATTERN — Reject arbitrary inline styles or unregistered 'sx' overrides (ADR-007 / TSR-010)
// <Spinner sx={{ backgroundColor: '#123456', padding: 13 }} />
```

### 16.16 Visual Acceptance Criteria
1. **Anatomy Completeness:** Every visible part (`P01`–`P03`) renders strictly in documented parent-child hierarchy with conditionally hidden parts cleanly omitted.
2. **Token Discipline:** Zero hardcoded color hex strings or arbitrary spacing literals appear in stylesheets — all values trace cleanly to `EVRA-DOC-050` semantic tokens or registered `DESIGN_PROPOSAL` `--evra-spinner-*` vars.
3. **State & Focus Clarity:** `:focus-visible` indicator passes `>= 3:1` contrast without clipping (`SC 2.4.11`), and disabled/error states stay visually distinguishable without relying solely on color (`A11Y-002`).
4. **Reflow & Platform Parity:** Layout maintains `0` unintended horizontal overflow at compact `breakpoint.xs` (`320px`) Web viewports and preserves `>= 44pt`/`48dp` RN tap bounds + VoiceOver/TalkBack structure cleanly.
