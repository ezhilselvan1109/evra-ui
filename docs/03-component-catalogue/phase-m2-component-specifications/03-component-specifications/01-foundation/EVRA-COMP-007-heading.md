# EVRA-COMP-007: Heading

## Document Governance Metadata

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-401` |
| **Title** | Component Specification: `Heading` (`EVRA-COMP-007`) |
| **Version** | `0.3.0` *(Deep Engineering + Deep Design Specification)* |
| **Status** | `READY_FOR_REVIEW` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Foundation Component Architect |
| **Reviewer** | `Ezhil` *(Maintainer Review Gate)* |
| **Purpose** | Implementation-ready cross-platform engineering contract, complete TypeScript public/compound API, state model, accessibility guarantee, token/CSS/Native styling contract, edge-case matrix, and runnable integration examples for `Heading`. |
| **Scope** | Architecture specification only for `EVRA-COMP-007` (`@evra-ui/core + @evra-ui/react + @evra-ui/native`) atop frozen Phase 03 baseline `EVRA-DOC-368` (`dbf28327`); excludes runtime production implementation (`Phase 05`). |
| **Related Documents** | [00-COMPONENT-SPECIFICATION-INDEX.md](../00-COMPONENT-SPECIFICATION-INDEX.md), [09-M2-3-ENHANCEMENT-GOVERNANCE-AND-METHODOLOGY.md](../00-governance/09-M2-3-ENHANCEMENT-GOVERNANCE-AND-METHODOLOGY.md), [01-SPECIFICATION-DEPENDENCY-REGISTER.md](../99-registers/01-SPECIFICATION-DEPENDENCY-REGISTER.md), [02-M2-3-REQUIREMENTS-TRACEABILITY-MATRIX.md](../99-registers/02-M2-3-REQUIREMENTS-TRACEABILITY-MATRIX.md) |

## Change History

| Version | Date | Author | Summary of Change | Approval Status |
|---|---|---|---|---|
| `0.1.0` | `2026-12-17` | M2.3 Specification Architect | Initial baseline M2.3 15-section component specification (`e2a51e59`). | `READY_FOR_REVIEW` |
| `0.2.0` | `2026-12-17` | Principal UI Library Architect | Deep-engineering upgrade (`EVRA-DOC-557`): added `C1` complexity rating, `10`-col prop governance (`FROZEN_CONTRACT` vs `PROPOSED`), complete TS compound/generic contracts, controlled/uncontrolled mode matrix, platform adaptation table, bespoke edge cases, API self-review, and runnable TypeScript/Next.js/RN examples. | `READY_FOR_REVIEW` |
| `0.3.0` | `2026-12-17` | Principal Design Systems Architect | Added Section 16 Deep Component Design Specification (`EVRA-DOC-564` M2.3-D: 14-col visual anatomy, layout/geometry tokens, variant/size matrices, 12-col states, motion, Web/RN visual specs & acceptance gates). | `READY_FOR_REVIEW` |

---

## 1. Component Identity

| Field | Value |
|---|---|
| **Component ID** | `EVRA-COMP-007` |
| **Canonical Name** | `Heading` |
| **Subpath / Directory Slug** | `heading` |
| **Component Status** | `READY_FOR_REVIEW` *(Frozen Inventory `FROZEN_V1`; awaiting Maintainer spec acceptance)* |
| **Category** | `CAT-002` — Typography |
| **Domain** | `01 — Foundation` |
| **Provenance** | `PROPOSED` (`EVRA-DOC-122` Sec. 2.2) |
| **Architecture Classification (`ADR-003`)** | `STYLED_ONLY` *(Immutable Frozen Baseline)* |
| **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` *(Immutable Frozen Baseline)* |
| **Complexity Tier (`EVRA-DOC-557`)** | `C1` *(Proposed Documentation Enhancement Classification)* |
| **Canonical Package Owner (`ADR-001`)** | `@evra-ui/core + @evra-ui/react + @evra-ui/native` |
| **Subpath Export Eligibility** | `@evra-ui/react/heading` (`@evra-ui/react/server`) & `@evra-ui/native/heading` |
| **Related Components & Dependencies** | [`EVRA-COMP-006` (`Typography`)](../01-foundation/EVRA-COMP-006-typography.md) |
| **Absorbed Aliases (`EVRA-DOC-369`)** | `None` |
| **Retired Pre-v1 Synonyms (`EVRA-DOC-369`)** | `None` *(zero v1 runtime shims)* |
| **Owned Compound Subcomponents (`EVRA-DOC-370`)** | `None` *(single monolithic component surface)* |
| **Authoring Priority Proposal (`DEC-P3-M1-003`)** | `PROPOSED (Wave 1)` |
| **Pre-Enhancement Quality Score (`EVRA-DOC-558`)** | `2.9 / 5.0` (`NEEDS_MAJOR_REVISION`) |

---

## 2. Purpose and Responsibility

### Primary Purpose & Problem Solved
Semantic section heading enforcing accessible `h1`–`h6` hierarchy and RN `header` role. Renders accessible structural section headings (`level` `1`–`6` -> HTML `<h1>`–`<h6>` & RN `accessibilityRole='header'`) decoupling visual size from semantic outline level (`A11Y-001`).

### Responsibilities vs. Explicit Non-Responsibilities
* **Core Responsibilities:** Owns strict decoupling of document heading `level` (`h1`–`h6`) from visual scale `size` (`display`, `2xl`, `xl`, `lg`, `md`, `sm`) so visual design never breaks screen-reader outline hierarchy.
* **Explicit Non-Goals (Out of Boundary):** Does NOT implement body paragraph flow (`Typography`) or anchor link behavior (`Link`).
* **Cross-Platform Design Philosophy:** Maps Web `<h1..h6>` cleanly to RN `accessibilityRole='header'` (`A11Y-001`).
* **Intended Consumers & Use Cases:** Production React Web SPA/SSR apps, Next.js App Router applications, and React Native / Expo mobile apps requiring predictable accessibility, semantic tokens, and tree-shakeable bundles without CSS-in-JS runtime penalties.

---

## 3. Architecture and Platform Classification (`ADR-003` & `DOC-151`)

### Classification Rationale
* **`ADR-003` Tier (`STYLED_ONLY`):** Pure presentational styling & token resolution without controlled state machines or imperative headless hooks; `STYLED_ONLY` per `EVRA-ADR-003`.
* **`EVRA-DOC-151` Platform (`SHARED_CONTRACT_WEB_NATIVE`):** Exposes unified shared prop contract across DOM and React Native primitives while isolating platform handlers/refs; `SHARED_CONTRACT_WEB_NATIVE` per `EVRA-DOC-151`.

### Three-Way Cross-Platform Separation (`Shared | Web | Native`)

| Layer Dimension | Shared (`@evra-ui/core` / `@evra-ui/tokens` / `@evra-ui/theme`) | Web (`@evra-ui/react` / `@evra-ui/headless-web`) | Native (`@evra-ui/native` / Platform Status) |
|---|---|---|---|
| **Contracts & Types** | `HeadingSharedProps` shared prop & token union contract | `HeadingWebProps` DOM bindings (`HTMLHeadingElement`) | `HeadingNativeProps` RN bindings (`TextStyle`) |
| **State Model** | Stateless render contract | @evra-ui/react/server RSC compatible | RN stateless cached StyleSheet render |
| **Interaction** | Declarative render contract | Non-focusable unless consumer passes explicit `tabIndex={-1}` for `SkipLink` anchor jumping. | Passive Native host pass-through |
| **Accessibility** | Enforces semantic `<h1>`–`<h6>` landmark navigation (`A11Y-001`) and RN `accessibilityRole='header'`. | Semantic `<h1>`..`<h6>` element matching `level` (Native heading level hierarchy) | `accessibilityRole='header'` (`allowFontScaling={true}` preserved (`A11Y-018`)) |
| **Styling** | Layer 1–2 design token keys (`@evra-ui/tokens`, `@evra-ui/theme`) | CSS Modules (`@layer evra`) + `--evra-heading-*` vars | Static `StyleSheet.create` + `themeCacheKey` LRU resolution (`TextStyle`) |
| **Testing** | Vitest pure contract + StrictMode invariant checks | Vitest + RTL + `vitest-axe` + Playwright SSR/WCAG | Jest + RNTL tests validating `Heading` rendering, header, and `StyleSheet` output |

### Next.js RSC & Hydration Boundary Contract (`PLR-002` / `004` / `005`)
* **Server Component Eligibility:** Stateless React Server Component compatible (`@evra-ui/react/server`).
* **Serialization Rules:** Accepts strictly JSON-serializable & ReactNode props safely from React Server Components (zero client closures required).
* **SSR Safety:** Zero module-scope `window`, `document`, `matchMedia`, or viewport measurements executed during module import or initial render pass.

#### `SHARED_CONTRACT_WEB_NATIVE` Symmetry Guarantee (`EVRA-DOC-151`)
* Shared core contracts compile in pure Node/TypeScript cleanly while Web CSS Modules and Native `StyleSheet` adapters maintain `1:1` prop vocabulary and theme token fidelity.

---

## 4. Public API

* **Export Names (Dual Dot & Prefixed Conventions `EVRA-DOC-149`):** `Heading` via `@evra-ui/react/heading` and `@evra-ui/native/heading`; RSC eligibility: Stateless React Server Component compatible (`@evra-ui/react/server`).
* **Complete Public Prop Governance Matrix (`10` Required Definitions):**

| Name | Owner | Type | Required | Default | Purpose | Behavior | Constraints | A11y Impact | Stability |
|---|---|---|---|---|---|---|---|---|---|
| `level` | `Shared` | `1 \| 2 \| 3 \| 4 \| 5 \| 6` | `No` | `2` | Semantic document outline level (`h1`–`h6` Web; header role Native) | Selects `level` token/branch modifier cleanly inside `Shared` styling/logic layer | Closed union (`1 \| 2 \| 3 \| 4 \| 5 \| 6`); unknown literal logs dev warning & coerces safely (`DXR-008`) | Directly controls ARIA / RN accessibility semantics | `FROZEN_CONTRACT` *(v0.2 baseline alignment)* |
| `size` | `Shared` | `'display' \| '2xl' \| 'xl' \| 'lg' \| 'md' \| 'sm'` | `No` | `Derived from level` | Visual typographic size scale independent of semantic `level` | Selects `size` token/branch modifier cleanly inside `Shared` styling/logic layer | Closed union (`'display' \| '2xl' \| 'xl' \| 'lg' \| 'md' \| 'sm'`); unknown literal logs dev warning & coerces safely (`DXR-008`) | Governs visual contrast/spacing geometry | `FROZEN_CONTRACT` *(v0.2 baseline alignment)* |
| `color` | `Shared` | `'default' \| 'muted' \| 'accent'` | `No` | `'default'` | Foreground heading token (`>= 4.5:1` / `3:1` AA) | Selects `color` token/branch modifier cleanly inside `Shared` styling/logic layer | Closed union (`'default' \| 'muted' \| 'accent'`); unknown literal logs dev warning & coerces safely (`DXR-008`) | Governs visual contrast/spacing geometry | `FROZEN_CONTRACT` *(v0.2 baseline alignment)* |
| `lineClamp` | `Shared` | `number` | `No` | `-` | Optional multi-line clamp | Scales `lineClamp` dimension/index/bounds deterministically within `Shared` metrics | Finite JS numeric scalar; non-finite (`NaN`/`Infinity`) clamped cleanly with dev warning | Propagates structural/event contract | `FROZEN_CONTRACT` *(v0.2 baseline alignment)* |
| `allowFontScaling` | `Native` | `boolean` | `No` | `true` | Preserves OS accessibility font scaling (`A11Y-018`) | Switches `allowFontScaling` state semantics & attributes (`aria-*` / `accessibilityState`) across `Native` | Strict JS boolean (`true` default); coerces truthy/falsy defensively in dev | Propagates structural/event contract | `FROZEN_CONTRACT` *(v0.2 baseline alignment)* |
| `className` | `Web` | `string` | `No` | `-` | Web CSS class | Binds `className` directly onto `Web` structure, label, or controlled state slot | Valid strict TypeScript value; prohibits `sx` style overrides or prefixed duplicate names | Governs visual contrast/spacing geometry | `FROZEN_CONTRACT` *(v0.2 baseline alignment)* |
| `style` | `Native` | `StyleProp<TextStyle>` | `No` | `-` | RN TextStyle override | Binds `style` directly onto `Native` structure, label, or controlled state slot | Valid strict TypeScript value; prohibits `sx` style overrides or prefixed duplicate names | Governs visual contrast/spacing geometry | `FROZEN_CONTRACT` *(v0.2 baseline alignment)* |
| `children` | `Shared` | `React.ReactNode` | `Yes` | `-` | Heading text content | Binds `children` directly onto `Shared` structure, label, or controlled state slot | Valid strict TypeScript value; prohibits `sx` style overrides or prefixed duplicate names | Propagates structural/event contract | `FROZEN_CONTRACT` *(v0.2 baseline alignment)* |

* **Children & Slot Contract:** Accepts `React.ReactNode`; React Native text children wrap cleanly via `<Typography>` to uphold RN text-node safety.
* **Ref Forwarding Behavior (`CBR-009`–`010`):** Web forwards `ref` to `HTMLHeadingElement`; Native: `ReactNative.Text`. Imperative handles (`useImperativeHandle`) intentionally avoided unless documented so DOM/View measurement stays clean.
* **Polymorphism & Generics (`ADR-007`, `CBR-011`, `CBR-016`):** Bounded element tag/slot mapping (`ADR-007`).
* **Prohibited / Deprecated API Patterns:** Strictly forbids unstandardized `sx` styling prop (`ADR-007`), component-prefixed props (`headingSize`), Web `onPress` aliases, and pre-v1 retired names (`None`).

### Complete TypeScript Interface Contract *(Documentation Only — Not Production Code)*

```ts
// Illustrative TypeScript Contract — Documentation Only (NOT Production Implementation)
import type { ReactNode } from 'react';
import type { StyleProp, TextStyle } from 'react-native';

export interface HeadingSharedProps {
  level?: 1 | 2 | 3 | 4 | 5 | 6;
  size?: 'display' | '2xl' | 'xl' | 'lg' | 'md' | 'sm';
  color?: 'default' | 'muted' | 'accent';
  lineClamp?: number;
  children: React.ReactNode;
}

export interface HeadingWebProps extends HeadingSharedProps {
  className?: string;
}

export interface HeadingNativeProps extends HeadingSharedProps {
  allowFontScaling?: boolean;
  style?: StyleProp<TextStyle>;
}
```

#### Runnable TypeScript Usage Examples *(Illustrative Contract — Not Yet Implemented)*

```tsx
// 1. React Web (@evra-ui/react/heading)
import { Heading } from '@evra-ui/react/heading';

export function HeadingWebExample() {
  return (
    <Heading>Heading content</Heading>
  );
}
```

```tsx
// 2. Next.js Integration (RSC Safe)
// Next.js App Router — Safe inside Server Components (no 'use client' required)
import { Heading } from '@evra-ui/react/server';
```

```tsx
// 3. React Native / Expo (@evra-ui/native/heading)
import { Heading } from '@evra-ui/native/heading';

export function HeadingNativeExample() {
  return (
    <Heading><Typography>Heading</Typography></Heading>
  );
}
```

---

## 5. Events and Callbacks

| Callback | Platform Scope | Signature & Payload | Invocation Conditions & Exact Ordering | Programmatic Change Rule | Cancellation / Suppression (`FR-010`) |
|---|---|---|---|---|---|
| `None` | `Shared` | `-` | Presentational `Heading` emits zero custom callbacks (`N/A` for `FR-010`). | Synchronous (does NOT fire on external controlled prop updates or programmatic resets) | N/A |

* **Propagation & Sync Safety:** Standard synthetic events bubble naturally unless an explicit inner trigger consumes activation; callbacks never mutate parent props in place.

---

## 6. State and Behavior

* **Internal State:** None (stateless)
* **External (Controlled) State:** None
* **Controlled vs Uncontrolled Applicability:** `Heading` does **NOT** maintain internal interactive state (`stateless` / host-driven render or declarative props). Every prop updates deterministically from parent render props with zero internal `useControllableState` divergence (`CBR-003`).

### Formal State Transition Matrix

| Current State | Event / Prop Condition | Next State | Callback / Side Effect |
|---|---|---|---|
| `Stateless Render` | `level` or `size` updated | `Updated Heading` | Applies heading tag/role and visual font tokens |

### Special Component States
* `Initial`: Mounts `Heading` with deterministic `@default` prop values without layout flicker (`PLR-004`).
* `Disabled`: Presentational primitive honors inherited opacity/contrast cues cleanly when rendered inside disabled field containers.
* `Read-Only`: Not applicable (`Heading` carries no editable value buffer).
* `Loading`: Composes seamlessly inside `Heading` `Skeleton` / `LoadingOverlay` suspense states.
* `Error / Invalid`: Surfaces invalid inputs cleanly with development warning diagnostics (`DXR-008`) and safe fallback rendering without throwing unhandled exceptions on optional props.

---

## 7. Interaction Contract

### Web Interaction
* **Pointer:** Pass-through layout surface.
* **Keyboard:** Non-focusable unless consumer passes explicit `tabIndex={-1}` for `SkipLink` anchor jumping.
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
| **Semantic Role & Attributes** | Semantic `<h1>`..`<h6>` element matching `level` | `accessibilityRole='header'` |
| **Accessible Name & Description** | Consumer `aria-label`/`aria-labelledby` or accessible text children (`FR-036`) | Extracted text or `accessibilityLabel` / `accessibilityHint` |
| **State & Value** | Native heading level hierarchy | `allowFontScaling={true}` preserved (`A11Y-018`) |
| **Keyboard, Focus Order & Visibility** | Logical Tab order & `>= 3:1` visible focus indicator (`SC 2.4.11`) | Logical VoiceOver/TalkBack focus order |
| **Target Geometry** | Interactive triggers meet `SC 2.5.8` (`>= 24x24` CSS px or spacing) | `>= 44x44pt` iOS / `>= 48x48dp` Android on interactive controls (`A11Y-016`) |
| **Screen Reader & Live Updates** | Neutral unless annotated or coordinating `LiveRegion` announcements | `AccessibilityInfo` compatible |
| **Motion, Contrast & Scaling** | Respects `prefers-reduced-motion` (`ReducedMotionProvider`) & `>= 4.5:1` / `3:1` contrast | Preserves `allowFontScaling` (`A11Y-018`) & OS `reduceMotion` setting |

---

## 9. Styling and Theming

* **Layer 1 & 2 Design Token Dependencies (`@evra-ui/tokens` `ADR-006`):** `color.surface.*`, `color.fg.*`, `color.border.*`, `space.*`, `radius.*`, `typography.*`. *(Final internal palette key names remain governed strictly by `@evra-ui/tokens`; zero hardcoded arbitrary colors permitted).*
* **Layer 3 Component CSS Variables (Web `@evra-ui/react`):** `--evra-heading-bg`, `--evra-heading-fg`, `--evra-heading-border`, `--evra-heading-radius` inside `@layer evra`.
* **Theme Modes (`light` / `dark` / `system` & High Contrast, `ADR-005`):** Semantic foreground/background pairs verified by `@evra-ui/theme` `calculateContrastRatio` (`>= 4.5:1` body text, `>= 3:1` borders/icons/focus rings); respects `@media (forced-colors: active)` system outline preservation.

### Visual Configuration & Dimension Semantics
* **Sizing Scale (`size` = `'display' | '2xl' | 'xl' | 'lg' | 'md' | 'sm'`):** Governs height/spacing tokens (`--evra-heading-height`, internal padding, font scale); compact interactive sizes expand touch `hitSlop` cleanly (`A11Y-016` / `SC 2.5.8`).
* **Semantic Intent (`color` = `'default' | 'muted' | 'accent'`):** Resolves `>= 4.5:1` text and `>= 3:1` UI boundary pairs via `@evra-ui/theme`; interactive status states never rely on hue alone (`A11Y-002`).

* **Style Customization API:** `className` + `--evra-heading-*` CSS custom properties inside `@layer evra` CSS Modules (Web); `style` (`StyleProp<TextStyle>`) + `ThemeProvider` tokens (`ADR-005`). Zero CSS-in-JS runtime extraction.
* **Native `StyleSheet` Responsibilities (`ADR-005`):** Static `StyleSheet.create` structure styles merged cleanly with cached `themeCacheKey` token frame (`EVRA-ADR-005`).

---

## 10. Composition

* **Parent / Child Hierarchy & Compound Sub-Components (`EVRA-DOC-149`, `EVRA-DOC-370`):**
  * **Dual Exports:** `Heading`
  * **Single Component Boundary:** Accepts `children` / explicit slots without multi-part hidden context coupling.
* **Named Slots:** Default `children` content slot.
* **Provider & Infrastructure Dependencies:** [`EVRA-COMP-006` (`Typography`)](../01-foundation/EVRA-COMP-006-typography.md)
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
* **Bundle & Native Impact:** Tree-shakeable ESM/CJS subpath bundle `@evra-ui/react/heading` and `@evra-ui/native/heading` (memoized cleanly via 14-case canonical `themeCacheKey`); quantitative bundle/runtime thresholds remain **`TARGET_PENDING`** (`DEC-P1-002`) — no benchmark budgets are fabricated.

---

## 13. Testing Strategy (`EVRA-ADR-010`)

* **Pure Unit & State Tests (`Vitest` Node):** Verify `Heading` shared state/prop normalization, `StrictMode` stability (`NFR-003`), and default exports.
* **Web Component & Interaction Tests (`Vitest + RTL`):** Verify RTL rendering, semantics (Semantic `<h1>`..`<h6>` element matching `level`), keyboard behavior, `ref` forwarding, and zero DOM hydration mismatch.
* **Web Accessibility Tests (`vitest-axe` + `Playwright`):** Zero critical/serious `vitest-axe` violations, WCAG `2.2 AA` keyboard sequence, SC `2.4.11` non-obscured focus, and SC `2.5.8` bounding-box assertions.
* **Native Tests (`Jest + RNTL + Expo Metro`):** Jest + RNTL tests validating `Heading` rendering, header, and `StyleSheet` output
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
| **Public API & Types** | `Heading` compiles strictly for TypeScript and plain JS consumers across `.d.mts` & `.d.cts` with zero `any` leaks | `tsc --noEmit` + `attw` + `Vitest` |
| **Behavior & State** | State transitions, `FR-010` suppression, and controlled/uncontrolled mode-switch dev warnings pass 100% | `Vitest` + `RTL` + `RNTL` |
| **Accessibility** | Zero critical/serious `vitest-axe` violations, complete keyboard path, and SC `2.4.11`/`2.5.8` + `A11Y-016` Native hitSlop parity | `vitest-axe` + `Playwright` + manual audit |
| **Web & Next.js Compatibility** | Respects `RSC @evra-ui/react/server` boundary & hydrates cleanly in Next.js SSR | `apps/nextjs-demo` + Playwright |
| **Native & Expo Compatibility** | Bundles cleanly in Expo/Metro for `Heading` with static `StyleSheet` parity and valid VoiceOver/TalkBack semantics | `apps/expo-demo` + `RNTL` + `tsc` |
| **Styling & Theming** | Deterministic `--evra-heading-*` CSS vars / RN `StyleSheet` tokens reflect `light`/`dark`/custom themes smoothly | Token contrast tests + snapshots |
| **Testing & Documentation** | Exported AST prop signatures match Section 4 matrix & runnable examples typecheck cleanly | `docs:validate` CI gate |

---

## 15. Requirement Traceability (`EVRA-DOC-027` Exact Phase 01 IDs Only)

| Phase 01 Requirement ID | Requirement Title | Status (`EVRA-DOC-035`) | Spec Satisfaction Coverage | Gaps / Open Dependencies |
|---|---|---|---|---|
| `FR-001` | Selective Hybrid Tier Assignment | `APPROVED` | Sections 2, 4, 5, 6 (functional API, props, state, and interaction contract) | None |
| `TSR-002` | Semantic Token Mapping Layer | `APPROVED` | Sections 3, 9 (Layer 1–3 semantic tokens, CSS custom properties, and RN theme cache) | None |
| `A11Y-001` | Semantic HTML First | `APPROVED` | Sections 7, 8, 13, 14 (WCAG 2.2 AA / WAI-ARIA 1.2 Web + RN Accessibility API) | None |
| `A11Y-018` | Dynamic Text & Font Scaling | `APPROVED` | Sections 7, 8, 13, 14 (WCAG 2.2 AA / WAI-ARIA 1.2 Web + RN Accessibility API) | None |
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
* **Visual Role & Representation:** `Heading` establishes a clear visual boundary under the **Typography Surface** archetype (`C1` complexity), rendering consistent hierarchy and focus/touch affordances across Web and React Native.
* **Problem Solved & When to Use:** Semantic section heading enforcing accessible `h1`–`h6` hierarchy and RN `header` role. Choose `Heading` whenever users need the exact visual grammar defined in Sections `2` & `16.2`.
* **When NOT to Use / Preferred Alternatives:** Evaluate simpler `01-foundation` primitives if formatting/state behaviors of `Heading` are not needed, or higher composites in `Foundation` when richer workflow chrome is required.

### 16.2 Visual Anatomy

```text
DESIGN SPECIFICATION DIAGRAM — NOT RUNTIME RENDER
HeadingRoot (PrimaryRegionContainer)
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
No standalone surface `variant` prop; exposes **`color` semantic palette intents** (`default, muted, accent`) pairing `status.*` colors strictly with non-color icons/labels (`A11Y-002`, `EXISTING_APPROVED_TOKEN`).

### 16.5 Sizes and Density
**Sizing Model Used:** `size` scale (`display, 2xl, xl, lg, md, sm`) mapped to `EVRA-DOC-050` schema (`missing extended sub-scales labeled DESIGN_PROPOSAL`):

| Tier Key | Applied Scale Dimension | Padding & Gaps (`EXISTING_APPROVED_TOKEN`) | Typography Step | Target Geometry (`EVRA-DOC-050`) | Touch / Reflow Guarantee |
|---|---|---|---|---|---|
| `display` | `size=display` | `inset.*` & `layout.gap.*` | `typography.*` matched step (`16.7`) | `heading.size.display` (`DESIGN_PROPOSAL` — extends `EVRA-DOC-050`) | Exceeds Web `24x24px` & Native `44pt` target bounds cleanly |
| `2xl` | `size=2xl` | `inset.*` & `layout.gap.*` | `typography.*` matched step (`16.7`) | `heading.size.2xl` (`DESIGN_PROPOSAL` — extends `EVRA-DOC-050`) | Exceeds Web `24x24px` & Native `44pt` target bounds cleanly |
| `xl` | `size=xl` | `inset.*` & `layout.gap.*` | `typography.*` matched step (`16.7`) | `heading.size.xl` (`DESIGN_PROPOSAL` — extends `EVRA-DOC-050`) | Exceeds Web `24x24px` & Native `44pt` target bounds cleanly |
| `lg` | `size=lg` | `inset.*` & `layout.gap.*` | `typography.*` matched step (`16.7`) | `heading.size.lg` (`DESIGN_PROPOSAL` — extends `EVRA-DOC-050`) | Exceeds Web `24x24px` & Native `44pt` target bounds cleanly |
| `md` | `size=md` | `inset.*` & `layout.gap.*` | `typography.*` matched step (`16.7`) | `heading.size.md` (`DESIGN_PROPOSAL` — extends `EVRA-DOC-050`) | Exceeds Web `24x24px` & Native `44pt` target bounds cleanly |
| `sm` | `size=sm` | `inset.*` & `layout.gap.*` | `typography.*` matched step (`16.7`) | `heading.size.sm` (`DESIGN_PROPOSAL` — extends `EVRA-DOC-050`) | Pads touch `hitSlop` to `>= 44x44pt` (`A11Y-016`) / `24px` (`SC 2.5.8`) |

### 16.6 Visual States

| State | Entry Condition | Exit Condition | Visual Appearance | Geometry | Typography | Color Token | Border | Iconography | Motion | Accessibility | Platform Differences |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `Default / Rest` | Mounted cleanly outside interaction | Any pointer/focus/state trigger | Standard Layer 2 surface, border, & foreground contrast | Nominal box (`no jitter`) | `typography.*` baseline | `surface.*`, `text.primary` | `border.subtle` / solid | Standard icons visible | Idle | Readable semantic state | Identical resting tokens across Web CSS & RN StyleSheet |

### 16.7 Typography and Content
* **Token Family:** `typography.heading.*` (`EXISTING_APPROVED_TOKEN`).
* **Overflow, Wrapping & RTL:** Long localized labels wrap cleanly (`whitespace: normal`) unless `truncate`/`lineClamp` explicitly applied; text flows logically (`text-align: start`) mirroring under `DirectionProvider` RTL while honoring OS `allowFontScaling={true}` (`A11Y-018`).

### 16.8 Iconography and Media
* **Applicability (`N/A`):** `Heading` defines no intrinsic icon or media framing slots cleanly (`any icons passed inside children remain consumer-governed`).

### 16.9 Responsive Design
* **Compact Mobile -> Desktop (`breakpoint.xs`–`xl`):** Reflows down to `320px` compact mobile screens without triggering horizontal scroll (`WCAG 1.4.10 Reflow`); multi-item tracks wrap or shrink proportional gaps cleanly using `EVRA-DOC-050` breakpoints.

### 16.10 Theme and Color Behavior
* **Semantic Light & Dark Surfaces (`EXISTING_APPROVED_TOKEN`):** Maps strictly to `EVRA-DOC-050` Layer 2 semantic roles (`surface.*`, `text.*`, `border.*`, `action.*`, `status.*`, `focus.ring`) paired cleanly via `@evra-ui/theme` `calculateContrastRatio` (`>= 4.5:1` text / `>= 3:1` borders & focus outlines).
* **Component Layer 3 Variables (`DESIGN_PROPOSAL`):** `--evra-heading-bg`, `--evra-heading-fg`, `--evra-heading-border`, `--evra-heading-radius` default directly to Layer 2 semantic tokens (`EVRA-ADR-006`).
* **High Contrast (`forced-colors`):** Preserves crisp system `1px solid CanvasText` / `Highlight` outline visibility so active and focus states never disappear.

### 16.11 Motion and Transitions
* **Motion Applicability (`None`):** Static structural/presentational render (`0` animated transition loops allocated cleanly).

### 16.12 Composition and Customization

```mermaid
%% DESIGN SPECIFICATION DIAGRAM — NOT RUNTIME RENDER
flowchart TB
    Root["Heading (EVRA-COMP-007)"]
    Root -. uses .-> D1["EVRA-COMP-006: Typography"]
```

* **Customization Boundary:** Consumers extend styles safely via `className` + `--evra-heading-*` CSS custom properties (Web) or `style` + `ThemeProvider` overrides (Native) cleanly preserving core state & accessibility invariants (`ADR-004`/`005`/`007`).

### 16.13 Web Visual Specification
* Renders semantic HTML elements cleanly inside CSS Modules scoped under `@layer evra`, isolating hover effects behind `@media (hover: hover)`, mirroring horizontal insets under `[dir="rtl"]`, and staying `100%` SSR-hydration identical (`PLR-004`).

### 16.14 React Native Visual Specification
* **Native Visual Tree:** Builds clean React Native `View` / `Text` / `Pressable` / `Modal` primitives styled via cached static `StyleSheet.create` (`themeCacheKey` LRU `ADR-005`), distinguishing iOS subtle `shadow*` + press opacity from Android `elevation` + `android_ripple`, respecting `SafeAreaContainer` insets (`PLR-006`), `allowFontScaling` (`A11Y-018`), and `>= 44pt`/`48dp` touch bounds (`A11Y-016`).

### 16.15 Design Examples *(TypeScript — Consistent With Section 4 Contract)*

```tsx
// Visual & Token Customization Scenario (CSS Modules Layer 3 — Web)
import { Heading } from '@evra-ui/react/heading';

// Semantic variant + Layer 3 CSS variable customization without hardcoded colors
export function HeadingDesignShowcase() {
  return (
    <div style={{ '--evra-heading-radius': 'var(--evra-radius-md)' } as React.CSSProperties}>
      <Heading size='md'>Theme Tokenized Heading</Heading>
    </div>
  );
}

// ANTI-PATTERN — Reject arbitrary inline styles or unregistered 'sx' overrides (ADR-007 / TSR-010)
// <Heading sx={{ backgroundColor: '#123456', padding: 13 }} />
```

### 16.16 Visual Acceptance Criteria
1. **Anatomy Completeness:** Every visible part (`P01`–`P03`) renders strictly in documented parent-child hierarchy with conditionally hidden parts cleanly omitted.
2. **Token Discipline:** Zero hardcoded color hex strings or arbitrary spacing literals appear in stylesheets — all values trace cleanly to `EVRA-DOC-050` semantic tokens or registered `DESIGN_PROPOSAL` `--evra-heading-*` vars.
3. **State & Focus Clarity:** `:focus-visible` indicator passes `>= 3:1` contrast without clipping (`SC 2.4.11`), and disabled/error states stay visually distinguishable without relying solely on color (`A11Y-002`).
4. **Reflow & Platform Parity:** Layout maintains `0` unintended horizontal overflow at compact `breakpoint.xs` (`320px`) Web viewports and preserves `>= 44pt`/`48dp` RN tap bounds + VoiceOver/TalkBack structure cleanly.
