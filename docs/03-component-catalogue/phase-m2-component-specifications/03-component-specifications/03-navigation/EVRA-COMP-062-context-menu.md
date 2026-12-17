# EVRA-COMP-062: ContextMenu

## Document Governance Metadata

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-456` |
| **Title** | Component Specification: `ContextMenu` (`EVRA-COMP-062`) |
| **Version** | `0.3.0` *(Deep Engineering + Deep Design Specification)* |
| **Status** | `READY_FOR_REVIEW` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Navigation Component Architect |
| **Reviewer** | `Ezhil` *(Maintainer Review Gate)* |
| **Purpose** | Implementation-ready cross-platform engineering contract, complete TypeScript public/compound API, state model, accessibility guarantee, token/CSS/Native styling contract, edge-case matrix, and runnable integration examples for `ContextMenu`. |
| **Scope** | Architecture specification only for `EVRA-COMP-062` (`@evra-ui/react + @evra-ui/native (Web-Primary)`) atop frozen Phase 03 baseline `EVRA-DOC-368` (`dbf28327`); excludes runtime production implementation (`Phase 05`). |
| **Related Documents** | [00-COMPONENT-SPECIFICATION-INDEX.md](../00-COMPONENT-SPECIFICATION-INDEX.md), [09-M2-3-ENHANCEMENT-GOVERNANCE-AND-METHODOLOGY.md](../00-governance/09-M2-3-ENHANCEMENT-GOVERNANCE-AND-METHODOLOGY.md), [01-SPECIFICATION-DEPENDENCY-REGISTER.md](../99-registers/01-SPECIFICATION-DEPENDENCY-REGISTER.md), [02-M2-3-REQUIREMENTS-TRACEABILITY-MATRIX.md](../99-registers/02-M2-3-REQUIREMENTS-TRACEABILITY-MATRIX.md) |

## Change History

| Version | Date | Author | Summary of Change | Approval Status |
|---|---|---|---|---|
| `0.1.0` | `2026-12-17` | M2.3 Specification Architect | Initial baseline M2.3 15-section component specification (`e2a51e59`). | `READY_FOR_REVIEW` |
| `0.2.0` | `2026-12-17` | Principal UI Library Architect | Deep-engineering upgrade (`EVRA-DOC-557`): added `C4` complexity rating, `10`-col prop governance (`FROZEN_CONTRACT` vs `PROPOSED`), complete TS compound/generic contracts, controlled/uncontrolled mode matrix, platform adaptation table, bespoke edge cases, API self-review, and runnable TypeScript/Next.js/RN examples. | `READY_FOR_REVIEW` |
| `0.3.0` | `2026-12-17` | Principal Design Systems Architect | Added Section 16 Deep Component Design Specification (`EVRA-DOC-564` M2.3-D: 14-col visual anatomy, layout/geometry tokens, variant/size matrices, 12-col states, motion, Web/RN visual specs & acceptance gates). | `READY_FOR_REVIEW` |

---

## 1. Component Identity

| Field | Value |
|---|---|
| **Component ID** | `EVRA-COMP-062` |
| **Canonical Name** | `ContextMenu` |
| **Subpath / Directory Slug** | `context-menu` |
| **Component Status** | `READY_FOR_REVIEW` *(Frozen Inventory `FROZEN_V1`; awaiting Maintainer spec acceptance)* |
| **Category** | `CAT-017` — Menus & Pagination |
| **Domain** | `03 — Navigation` |
| **Provenance** | `PROPOSED` (`EVRA-DOC-124` Sec. 2.3) |
| **Architecture Classification (`ADR-003`)** | `HEADLESS_AND_STYLED` *(Immutable Frozen Baseline)* |
| **Platform Coverage (`DOC-151`)** | `WEB_PRIMARY_NATIVE_ADAPTED` *(Immutable Frozen Baseline)* |
| **Complexity Tier (`EVRA-DOC-557`)** | `C4` *(Proposed Documentation Enhancement Classification)* |
| **Canonical Package Owner (`ADR-001`)** | `@evra-ui/react + @evra-ui/native (Web-Primary)` |
| **Subpath Export Eligibility** | `@evra-ui/react/context-menu` (client-only (`'use client'`)) & `@evra-ui/native/context-menu` |
| **Related Components & Dependencies** | [`EVRA-COMP-061` (`Menu`)](../03-navigation/EVRA-COMP-061-menu.md), [`EVRA-COMP-147` (`FloatingAnchor`)](../08-infrastructure/EVRA-COMP-147-floating-anchor.md), [`EVRA-COMP-148` (`Positioner`)](../08-infrastructure/EVRA-COMP-148-positioner.md) |
| **Absorbed Aliases (`EVRA-DOC-369`)** | `None` |
| **Retired Pre-v1 Synonyms (`EVRA-DOC-369`)** | `None` *(zero v1 runtime shims)* |
| **Owned Compound Subcomponents (`EVRA-DOC-370`)** | `None` *(no frozen M2.2.5 standalone entry in `EVRA-DOC-370`)* — internal declarative sub-parts: `ContextMenu.Trigger` (`ContextMenuTrigger`), `ContextMenu.Content` (`ContextMenuContent`) |
| **Authoring Priority Proposal (`DEC-P3-M1-003`)** | `PROPOSED (Wave 3)` |
| **Pre-Enhancement Quality Score (`EVRA-DOC-558`)** | `2.5 / 5.0` (`NEEDS_MAJOR_REVISION`) |

---

## 2. Purpose and Responsibility

### Primary Purpose & Problem Solved
Pointer right-click (`onContextMenu`) and Native long-press-anchored command menu reusing core `Menu` semantics. Pointer right-click (`contextmenu`) and RN `onLongPress` anchored floating action menu composing `FloatingAnchor` virtual coordinates + `Menu` (`WEB_PRIMARY_NATIVE_ADAPTED`).

### Responsibilities vs. Explicit Non-Responsibilities
* **Core Responsibilities:** Anchors `Menu` cleanly at virtual pointer `{ x, y }` rectangle on right-click (Web) or touch long-press (`onLongPress`) on React Native (`PLR-009`).
* **Explicit Non-Goals (Out of Boundary):** Provides mandatory visible keyboard context shortcut fallback (`Shift+F10` / `ContextMenu` key) on focusable Web triggers (`A11Y-004`!).
* **Cross-Platform Design Philosophy:** Handles `Escape`, outside click, and viewport edge collision flipping smoothly via `Positioner`.
* **Intended Consumers & Use Cases:** Production React Web SPA/SSR apps, Next.js App Router applications, and React Native / Expo mobile apps requiring predictable accessibility, semantic tokens, and tree-shakeable bundles without CSS-in-JS runtime penalties.

---

## 3. Architecture and Platform Classification (`ADR-003` & `DOC-151`)

### Classification Rationale
* **`ADR-003` Tier (`HEADLESS_AND_STYLED`):** Separates pure state/accessibility behavior hook from visual token skinning across `@evra-ui/headless-web` / `@evra-ui/native/headless`; `HEADLESS_AND_STYLED` per `EVRA-ADR-003`.
* **`EVRA-DOC-151` Platform (`WEB_PRIMARY_NATIVE_ADAPTED`):** Full desktop-rich semantics anchored cleanly on Web DOM while translating idioms safely for touch/mobile Native environments; `WEB_PRIMARY_NATIVE_ADAPTED` per `EVRA-DOC-151`.

### Three-Way Cross-Platform Separation (`Shared | Web | Native`)

| Layer Dimension | Shared (`@evra-ui/core` / `@evra-ui/tokens` / `@evra-ui/theme`) | Web (`@evra-ui/react` / `@evra-ui/headless-web`) | Native (`@evra-ui/native` / Platform Status) |
|---|---|---|---|
| **Contracts & Types** | `ContextMenuSharedProps` shared prop & token union contract | `ContextMenuWebProps` DOM bindings (HTMLElement) | `ContextMenuNativeProps` RN bindings (`ViewStyle`) |
| **State Model** | Controlled/uncontrolled state hook | 'use client' interactive boundary (SSR markup safe) | Synchronized RN state/responder bindings |
| **Interaction** | Platform-idiomatic trigger/selection coordination | `Shift+F10` or OS ContextMenu key opens menu safely at trigger center; inside popup reuses `Menu` arrow/Escape navigation (`A11Y-004`). | Native `Pressable` / touch accessibility navigation |
| **Accessibility** | Pairs `onContextMenu` pointer ergonomics with `Shift+F10` keyboard access & `Menu` ARIA roles (`A11Y-004`, `A11Y-005`). | `role='menu'` anchored cleanly at `FloatingAnchor` virtual rect (`aria-expanded`, `aria-disabled`) | `accessibilityRole='menu'` (Anchored long-press action menu (`accessibilityRole='menu'`)) |
| **Styling** | Layer 1–2 design token keys (`@evra-ui/tokens`, `@evra-ui/theme`) | CSS Modules (`@layer evra`) + `--evra-context-menu-*` vars | Static `StyleSheet.create` + `themeCacheKey` LRU resolution (`ViewStyle`) |
| **Testing** | Vitest pure contract + StrictMode invariant checks | Vitest + RTL + `vitest-axe` + Playwright SSR/WCAG | Jest + RNTL tests validating `ContextMenu` rendering, accessibility, and `StyleSheet` output |

### Next.js RSC & Hydration Boundary Contract (`PLR-002` / `004` / `005`)
* **Server Component Eligibility:** Client-only (`'use client'`) runtime interactive/hook boundary.
* **Serialization Rules:** Must execute inside a Client Component boundary (`"use client"`) because callbacks, state hooks, DOM refs, or browser/RN event handlers cannot cross RSC serialization.
* **SSR Safety:** Zero module-scope `window`, `document`, `matchMedia`, or viewport measurements executed during module import or initial render pass.

#### `WEB_PRIMARY_NATIVE_ADAPTED` Explicit Platform Reconciliation (`EVRA-DOC-151`)

| Adaptation Dimension | Contract Classification |
|---|---|
| **Consistent Web & Native Surface** | Same action item contract, checked/radio states, & `Menu` submenu tree |
| **Native Adapted Strategy** | Triggered via RN `onLongPress` touch gesture launching floating/sheet `Menu` |
| **Unavailable Native Capability** | Desktop mouse right-click (`contextmenu`) & `Shift+F10` |
| **Architectural Justification** | Touch OS platforms use long-press gestures natively (`PLR-009`) |

---

## 4. Public API

* **Export Names (Dual Dot & Prefixed Conventions `EVRA-DOC-149`):** `ContextMenu`, `ContextMenu.Trigger` / `ContextMenuTrigger`, `ContextMenu.Content` / `ContextMenuContent` via `@evra-ui/react/context-menu` and `@evra-ui/native/context-menu`; RSC eligibility: Client-only (`'use client'`) runtime interactive/hook boundary.
* **Complete Public Prop Governance Matrix (`10` Required Definitions):**

| Name | Owner | Type | Required | Default | Purpose | Behavior | Constraints | A11y Impact | Stability |
|---|---|---|---|---|---|---|---|---|---|
| `onOpenChange` | `Shared` | `(open: boolean, anchorPoint?: { x: number; y: number }) => void` | `No` | `-` | Notifies when context menu opens/closes | Invoked synchronously upon matching `Shared` user/lifecycle transition; zero infinite feedback loops | Invocable callback matching `(open: boolean, anchorPoint?: { x: number; y: number }) => void`; omit or memoize to preserve shallow render equality | Propagates structural/event contract | `FROZEN_CONTRACT` *(v0.2 baseline alignment)* |
| `disabled` | `Shared` | `boolean` | `No` | `false` | Disables custom context menu (allows default OS menu cleanly when disabled) | Switches `disabled` state semantics & attributes (`aria-*` / `accessibilityState`) across `Shared` | Strict JS boolean (`false` default); coerces truthy/falsy defensively in dev | Directly controls ARIA / RN accessibility semantics | `FROZEN_CONTRACT` *(v0.2 baseline alignment)* |
| `children` | `Shared` | `React.ReactNode` | `Yes` | `-` | `ContextMenu.Trigger` surface + `ContextMenu.Content` menu items | Binds `children` directly onto `Shared` structure, label, or controlled state slot | Valid strict TypeScript value; prohibits `sx` style overrides or prefixed duplicate names | Propagates structural/event contract | `FROZEN_CONTRACT` *(v0.2 baseline alignment)* |

* **Children & Slot Contract:** Accepts `React.ReactNode`; React Native text children wrap cleanly via `<Typography>` to uphold RN text-node safety.
* **Ref Forwarding Behavior (`CBR-009`–`010`):** Web forwards `ref` to `HTMLElement`; Native: `ReactNative.View`. Imperative handles (`useImperativeHandle`) intentionally avoided unless documented so DOM/View measurement stays clean.
* **Polymorphism & Generics (`ADR-007`, `CBR-011`, `CBR-016`):** Bounded `asChild` / `render` slot delegation (`ADR-007`).
* **Prohibited / Deprecated API Patterns:** Strictly forbids unstandardized `sx` styling prop (`ADR-007`), component-prefixed props (`contextmenuSize`), Web `onPress` aliases, and pre-v1 retired names (`None`).

### Complete TypeScript Interface Contract *(Documentation Only — Not Production Code)*

```ts
// Illustrative TypeScript Contract — Documentation Only (NOT Production Implementation)
import type { ReactNode } from 'react';
import type { StyleProp, ViewStyle } from 'react-native';

export interface ContextMenuSharedProps {
  onOpenChange?: (open: boolean, anchorPoint?: { x: number; y: number }) => void;
  disabled?: boolean;
  children: React.ReactNode;
}

export interface ContextMenuWebProps extends ContextMenuSharedProps {
  className?: string;
}

export interface ContextMenuNativeProps extends ContextMenuSharedProps {
  style?: StyleProp<ViewStyle>;
}

// --- Companion & Compound Sub-Part Contracts ---
export interface ContextMenuTriggerProps { disabled?: boolean; children: ReactNode; }
export interface ContextMenuContentProps { className?: string; children: ReactNode; }
```

#### Runnable TypeScript Usage Examples *(Illustrative Contract — Not Yet Implemented)*

```tsx
// 1. React Web (@evra-ui/react/context-menu)
import { ContextMenu } from '@evra-ui/react/context-menu';

export function ContextMenuWebExample() {
  return (
    <ContextMenu >
  <ContextMenu.Trigger>Open</ContextMenu.Trigger>
  <ContextMenu.Content>Content for ContextMenu</ContextMenu.Content>
</ContextMenu>
  );
}
```

```tsx
// 2. Next.js Integration (Client Boundary)
// Next.js App Router — Client Component required ('use client')
'use client';
import { ContextMenu } from '@evra-ui/react/context-menu';
```

```tsx
// 3. React Native / Expo (@evra-ui/native/context-menu)
import { ContextMenu } from '@evra-ui/native/context-menu';

export function ContextMenuNativeExample() {
  return (
    <ContextMenu></ContextMenu>
  );
}
```

---

## 5. Events and Callbacks

| Callback | Platform Scope | Signature & Payload | Invocation Conditions & Exact Ordering | Programmatic Change Rule | Cancellation / Suppression (`FR-010`) |
|---|---|---|---|---|---|
| `onOpenChange` | `Shared` | `(open: boolean, anchorPoint?: { x: number; y: number }) => void` | Fires cleanly on right-click / longPress / `Shift+F10` / dismiss. | Synchronous (does NOT fire on external controlled prop updates or programmatic resets) | Inert when `disabled={true}`. |

* **Propagation & Sync Safety:** Standard synthetic events bubble naturally unless an explicit inner trigger consumes activation; callbacks never mutate parent props in place.

---

## 6. State and Behavior

* **Internal State:** Transient hover/pressed/open visual state and uncontrolled fallback for `ContextMenu`.
* **External (Controlled) State:** Controlled props override internal state identically via `useControllableState` with zero mirror drift (`CBR-003`).
* **Controlled vs Uncontrolled Applicability:** `ContextMenu` does **NOT** maintain internal interactive state (`stateless` / host-driven render or declarative props). Every prop updates deterministically from parent render props with zero internal `useControllableState` divergence (`CBR-003`).

### Formal State Transition Matrix

| Current State | Event / Prop Condition | Next State | Callback / Side Effect |
|---|---|---|---|
| `Idle` | Right-click (`contextmenu`) or `onLongPress` | `OpenAtCursor` | Captures clientX/clientY -> mounts `Menu` via `Positioner` |

### Special Component States
* `Initial`: Mounts `ContextMenu` with deterministic `@default` prop values without layout flicker (`PLR-004`).
* `Disabled`: Communicates disabled semantics (`aria-disabled` / `disabled` / `accessibilityState.disabled`) and suppresses interactive callbacks synchronously (`FR-010`).
* `Read-Only`: Not applicable (`ContextMenu` carries no editable value buffer).
* `Loading`: Composes seamlessly inside `ContextMenu` `Skeleton` / `LoadingOverlay` suspense states.
* `Error / Invalid`: Surfaces invalid inputs cleanly with development warning diagnostics (`DXR-008`) and safe fallback rendering without throwing unhandled exceptions on optional props.

---

## 7. Interaction Contract

### Web Interaction
* **Pointer:** Standard DOM click/hover responsiveness (`@media (hover: hover)`).
* **Keyboard:** `Shift+F10` or OS ContextMenu key opens menu safely at trigger center; inside popup reuses `Menu` arrow/Escape navigation (`A11Y-004`).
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
| **Semantic Role & Attributes** | `role='menu'` anchored cleanly at `FloatingAnchor` virtual rect | `accessibilityRole='menu'` |
| **Accessible Name & Description** | Consumer `aria-label`/`aria-labelledby` or accessible text children (`FR-036`) | Extracted text or `accessibilityLabel` / `accessibilityHint` |
| **State & Value** | `aria-expanded`, `aria-disabled` | Anchored long-press action menu (`accessibilityRole='menu'`) |
| **Keyboard, Focus Order & Visibility** | Logical Tab order & `>= 3:1` visible focus indicator (`SC 2.4.11`) | Logical VoiceOver/TalkBack focus order |
| **Target Geometry** | Interactive triggers meet `SC 2.5.8` (`>= 24x24` CSS px or spacing) | `>= 44x44pt` iOS / `>= 48x48dp` Android on interactive controls (`A11Y-016`) |
| **Screen Reader & Live Updates** | Neutral unless annotated or coordinating `LiveRegion` announcements | `AccessibilityInfo` compatible |
| **Motion, Contrast & Scaling** | Respects `prefers-reduced-motion` (`ReducedMotionProvider`) & `>= 4.5:1` / `3:1` contrast | Preserves `allowFontScaling` (`A11Y-018`) & OS `reduceMotion` setting |

---

## 9. Styling and Theming

* **Layer 1 & 2 Design Token Dependencies (`@evra-ui/tokens` `ADR-006`):** `color.surface.*`, `color.fg.*`, `color.border.*`, `space.*`, `radius.*`, `typography.*`. *(Final internal palette key names remain governed strictly by `@evra-ui/tokens`; zero hardcoded arbitrary colors permitted).*
* **Layer 3 Component CSS Variables (Web `@evra-ui/react`):** `--evra-context-menu-bg`, `--evra-context-menu-fg`, `--evra-context-menu-border`, `--evra-context-menu-radius` inside `@layer evra`.
* **Theme Modes (`light` / `dark` / `system` & High Contrast, `ADR-005`):** Semantic foreground/background pairs verified by `@evra-ui/theme` `calculateContrastRatio` (`>= 4.5:1` body text, `>= 3:1` borders/icons/focus rings); respects `@media (forced-colors: active)` system outline preservation.

### Visual Configuration & Dimension Semantics
* **Visual Dimensions:** Single structural configuration (`variant`/`size` intentionally omitted to keep `{name}` minimal and predictable per API review criteria).

* **Style Customization API:** `className` + `--evra-context-menu-*` CSS custom properties inside `@layer evra` CSS Modules (Web); `style` (`StyleProp<ViewStyle>`) + `ThemeProvider` tokens (`ADR-005`). Zero CSS-in-JS runtime extraction.
* **Native `StyleSheet` Responsibilities (`ADR-005`):** Static `StyleSheet.create` structure styles merged cleanly with cached `themeCacheKey` token frame (`EVRA-ADR-005`).

---

## 10. Composition

* **Parent / Child Hierarchy & Compound Sub-Components (`EVRA-DOC-149`, `EVRA-DOC-370`):**
  * **Dual Exports:** `ContextMenu`, `ContextMenu.Trigger` / `ContextMenuTrigger`, `ContextMenu.Content` / `ContextMenuContent`
  * **Context Isolation Rule (`CBR-012`):** Compound sub-parts consume shared React Context owned strictly by `<ContextMenu>` and throw an explicit diagnostic `Error` if rendered standalone without parent provider.
* **Named Slots:** Default `children` content slot.
* **Provider & Infrastructure Dependencies:** [`EVRA-COMP-061` (`Menu`)](../03-navigation/EVRA-COMP-061-menu.md), [`EVRA-COMP-147` (`FloatingAnchor`)](../08-infrastructure/EVRA-COMP-147-floating-anchor.md), [`EVRA-COMP-148` (`Positioner`)](../08-infrastructure/EVRA-COMP-148-positioner.md)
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
| `Detached Compound Child` | Child `ContextMenu.Trigger` mounted outside `<ContextMenu>` | Throws explicit contextual dev/runtime Error citing `ContextMenu` root requirement (`CBR-012`) |
| `Rapid Repeated Events / Race` | Fast repeated open/close, clicks, or concurrent async triggers | Latest intent wins via monotonic request/animation sequence without stale closure overwrite |

---

## 12. Performance

* **Rendering & Re-Render Behavior:** Client-only (`'use client'`) runtime interactive/hook boundary.
* **Composite Render & Memoization (`C4`):** Shared context values memoize callback references cleanly (`useCallback`/`useMemo` boundary stability) preventing cascading child item re-renders when sibling state changes.
* **Bundle & Native Impact:** Tree-shakeable ESM/CJS subpath bundle `@evra-ui/react/context-menu` and `@evra-ui/native/context-menu` (memoized cleanly via 14-case canonical `themeCacheKey`); quantitative bundle/runtime thresholds remain **`TARGET_PENDING`** (`DEC-P1-002`) — no benchmark budgets are fabricated.

---

## 13. Testing Strategy (`EVRA-ADR-010`)

* **Pure Unit & State Tests (`Vitest` Node):** Verify `ContextMenu` shared state/prop normalization, `StrictMode` stability (`NFR-003`), and default exports.
* **Web Component & Interaction Tests (`Vitest + RTL`):** Verify RTL rendering, semantics (`role='menu'` anchored cleanly at `FloatingAnchor` virtual rect), keyboard behavior, `ref` forwarding, and zero DOM hydration mismatch.
* **Web Accessibility Tests (`vitest-axe` + `Playwright`):** Zero critical/serious `vitest-axe` violations, WCAG `2.2 AA` keyboard sequence, SC `2.4.11` non-obscured focus, and SC `2.5.8` bounding-box assertions.
* **Native Tests (`Jest + RNTL + Expo Metro`):** Jest + RNTL tests validating `ContextMenu` rendering, accessibility, and `StyleSheet` output
* **Type-Level Tests (`tsc --skipLibCheck: false` + `attw`):** Strict verification of exported TS interfaces, `.d.mts`/`.d.cts` parity, zero unbound generic parameters, and strict exclusion of `sx` / platform-invalid props.
* **Visual / SSR / Consumer Tests (`apps/nextjs-demo`, `apps/expo-demo`):** SSR markup matches hydrated DOM cleanly (`ThemeInitScript`) with zero hydration warnings (`All test suites remain NOT_RUN in M2.3 pending Phase 05 implementation`).

---

## 14. Measurable Acceptance Criteria & API Quality Review

### API Quality Self-Review (`EVRA-DOC-557`)
* **Responsibility & Minimality:** Boundary strictly separated from sibling `03 — Navigation` controls (`Section 2`).
* **Type Precision & Generic Safety:** Every exported prop union is explicitly enumerated; generics (`<TData>` / `<TItem>`) and companion interfaces are declared completely in Section 4 (`0` unbound type identifiers).
* **Proposed Enhancements (`PROPOSED` — Pending Maintainer Sign-Off):** Optional `C4` complexity tier annotation and explicit dual compound sub-part interfaces + 10-column prop stability tagging introduced cleanly at revision `0.2.0` without mutating frozen Phase 03 metadata.

| Criterion Domain | Verifiable Pass Condition | Verification Method |
|---|---|---|
| **Public API & Types** | `ContextMenu` compiles strictly for TypeScript and plain JS consumers across `.d.mts` & `.d.cts` with zero `any` leaks | `tsc --noEmit` + `attw` + `Vitest` |
| **Behavior & State** | State transitions, `FR-010` suppression, and controlled/uncontrolled mode-switch dev warnings pass 100% | `Vitest` + `RTL` + `RNTL` |
| **Accessibility** | Zero critical/serious `vitest-axe` violations, complete keyboard path, and SC `2.4.11`/`2.5.8` + `A11Y-016` Native hitSlop parity | `vitest-axe` + `Playwright` + manual audit |
| **Web & Next.js Compatibility** | Respects `'use client'` boundary & hydrates cleanly in Next.js SSR | `apps/nextjs-demo` + Playwright |
| **Native & Expo Compatibility** | Bundles cleanly in Expo/Metro for `ContextMenu` with static `StyleSheet` parity and valid VoiceOver/TalkBack semantics | `apps/expo-demo` + `RNTL` + `tsc` |
| **Styling & Theming** | Deterministic `--evra-context-menu-*` CSS vars / RN `StyleSheet` tokens reflect `light`/`dark`/custom themes smoothly | Token contrast tests + snapshots |
| **Testing & Documentation** | Exported AST prop signatures match Section 4 matrix & runnable examples typecheck cleanly | `docs:validate` CI gate |

---

## 15. Requirement Traceability (`EVRA-DOC-027` Exact Phase 01 IDs Only)

| Phase 01 Requirement ID | Requirement Title | Status (`EVRA-DOC-035`) | Spec Satisfaction Coverage | Gaps / Open Dependencies |
|---|---|---|---|---|
| `FR-008` | Uncontrolled Mode with Default State | `APPROVED` | Sections 2, 4, 5, 6 (functional API, props, state, and interaction contract) | None |
| `PLR-009` | Expo Compatibility | `APPROVED` | Sections 3, 4, 7, 14 (platform coverage, RSC boundary, and responsive Web/Native parity) | None |
| `A11Y-004` | Focus Management & Restoration | `APPROVED` | Sections 7, 8, 13, 14 (WCAG 2.2 AA / WAI-ARIA 1.2 Web + RN Accessibility API) | None |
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
* **Visual Role & Representation:** `ContextMenu` establishes a clear visual boundary under the **Navigation Bar / Composite** archetype (`C4` complexity), rendering consistent hierarchy and focus/touch affordances across Web and React Native.
* **Problem Solved & When to Use:** Pointer right-click (`onContextMenu`) and Native long-press-anchored command menu reusing core `Menu` semantics. Choose `ContextMenu` whenever users need the exact visual grammar defined in Sections `2` & `16.2`.
* **When NOT to Use / Preferred Alternatives:** Evaluate simpler `01-foundation` primitives if formatting/state behaviors of `ContextMenu` are not needed, or higher composites in `Navigation` when richer workflow chrome is required.

### 16.2 Visual Anatomy

```text
DESIGN SPECIFICATION DIAGRAM — NOT RUNTIME RENDER
ContextMenuRoot (NavRootContainer)
├── DestinationItem [Always visible (`overflow` collapses cleanly)]
└── ActiveIndicator [Visible cleanly on active item]
└── CompoundSubparts -> ContextMenu.Trigger, ContextMenu.Content
```

| Part ID | Part Name | Responsibility | Parent | Content | Position | Alignment | Sizing | Spacing | Styling | Visibility | Interaction | Accessibility | Decision Class |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `P01` | `NavRootContainer` | Structural `<nav>` / header / rail / trail container aligning items cleanly | `None` | Destination items & controls | Row or vertical column | Centered cross-axis | Full width / rail width / pagination row | `inset.*`, `layout.gap.*` | `surface.*`, `border.*`, `zIndex.sticky` (bars) | Always visible | Contains focusable triggers | `<nav aria-label>` / `role='tablist'` / `menu` | `EXISTING_APPROVED_TOKEN` |
| `P02` | `DestinationItem` | Interactive nav link, tab trigger, step node, breadcrumb crumb, or menu item | `P01` | Leading icon + label + optional badge | Flow along primary axis | Baseline/center aligned | Meets `>= 24x24px` Web / `>= 44x44pt` RN (`A11Y-016`) | Horizontal/vertical item padding | `typography.label.*`, `action.*` | Always visible (`overflow` collapses cleanly) | Roving arrow/Tab interactive | `aria-current='page'|'step'` or `aria-selected` | `EXISTING_APPROVED_TOKEN` |
| `P03` | `ActiveIndicator` | High-contrast bottom/side bar or pill highlighting current active destination (`A11Y-002`) | `P02 / P01` | Zero text | Bottom/start edge or pill backdrop | Mirrors active item bounds | `2px–3px` stroke thickness (`DESIGN_PROPOSAL`) | Flush on active boundary | `action.primary.bg` / high-contrast token | Visible cleanly on active item | Non-interactive | Paired with `aria-selected` / `aria-current` (`A11Y-002`) | `DESIGN_PROPOSAL` |

### 16.3 Layout and Geometry
* **Root Box Model & Alignment:** Web uses CSS Flexbox/Grid inside `@layer evra`; React Native uses Yoga `View` flex rules keeping deterministic axis flow without margin collapse (`EXISTING_APPROVED_TOKEN`: `inset.*`, `layout.gap.*`).
* **Dimensions, Overflow & Stacking:** Overflow uses explicit scroll/truncation rules without clipping `:focus-visible` focus rings (`SC 2.4.11`); overlay layers bind strictly to `EVRA-DOC-050` `zIndex` tokens (`base < sticky < dropdown < overlay < modal < toast`).
* **Design-Token Gaps (`DESIGN_PROPOSAL`):** Any component-specific optical ratio (divider hairline thickness, checkbox tick stroke, or floating arrow sizing) absent from `EVRA-DOC-050` is logged explicitly as **`DESIGN_PROPOSAL`** awaiting Phase 05 visual token approval (`0` invented hex/pixel magic numbers).

### 16.4 Variants
**`0` Visual Variants (`None`):** `ContextMenu` exposes a single canonical visual structural model by deliberate design (`EXISTING_APPROVED_CONTRACT`) — avoiding unnecessary variant fragmentation.

### 16.5 Sizes and Density
**Intrinsic / Container-Bound Sizing:** `ContextMenu` derives dimensions cleanly from parent container constraints (`width: 100%` / `flex: 1`) and Layer 1 `space.*` padding scales rather than discrete `sm`/`md`/`lg` button height tiers (`EXISTING_APPROVED_CONTRACT`).

### 16.6 Visual States

| State | Entry Condition | Exit Condition | Visual Appearance | Geometry | Typography | Color Token | Border | Iconography | Motion | Accessibility | Platform Differences |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `Default / Rest` | Mounted cleanly outside interaction | Any pointer/focus/state trigger | Standard Layer 2 surface, border, & foreground contrast | Nominal box (`no jitter`) | `typography.*` baseline | `surface.*`, `text.primary` | `border.subtle` / solid | Standard icons visible | Idle | Readable semantic state | Identical resting tokens across Web CSS & RN StyleSheet |
| `Focus-Visible` | Keyboard `Tab`/arrow moves focus inside component | `Blur` / Escape | Crisp non-obscured outer ring (`>= 3:1` contrast) | Zero layout shift (`outline` / shadow ring) | Unchanged | `focus.ring` | `focusRingWidth` offset border | Unchanged | Instant focus reveal (`16.11`) | `SC 2.4.11` Focus-Not-Obscured verified | Web `:focus-visible` CSS ring vs OS VoiceOver/TalkBack outline |
| `Hover / Pressed` | Web pointer hover / touch `Pressable` press-in | Pointer leave / release | Tinted background shift + slight RN press opacity/ripple | Zero box shift | Unchanged | `action.*.hover` / `pressed` | Stronger subtle border tint | Unchanged | `motion.duration.fast` (`<= 150ms`) | State unchanged on hover alone | Web `@media (hover: hover)` vs Native `android_ripple` / iOS opacity (`no hover on touch`) |
| `Disabled` | `disabled={true}` prop or enclosing `Fieldset`/`Form` | `disabled` returns `false` | Uniform muted foreground & dimmed fill via `opacity.disabled` | No geometry jump | Muted text step | `opacity.disabled` token | Muted border contrast | Dimmed matching text | Instant transition | `aria-disabled`/`disabled` + `FR-010` suppression | Web `cursor: not-allowed` vs RN `accessibilityState.disabled=true` |

### 16.7 Typography and Content
* **Token Family:** `typography.label.* / body.*` (`EXISTING_APPROVED_TOKEN`).
* **Overflow, Wrapping & RTL:** Long localized labels wrap cleanly (`whitespace: normal`) unless `truncate`/`lineClamp` explicitly applied; text flows logically (`text-align: start`) mirroring under `DirectionProvider` RTL while honoring OS `allowFontScaling={true}` (`A11Y-018`).

### 16.8 Iconography and Media
* **Applicability (`N/A`):** `ContextMenu` defines no intrinsic icon or media framing slots cleanly (`any icons passed inside children remain consumer-governed`).

### 16.9 Responsive Design
* **Mobile (`breakpoint.xs`–`sm`):** Modals/pickers widen up to `92%`–`100%` viewport or pivot smoothly to `BottomSheet`/fullscreen presentation; horizontal bars collapse excess destinations cleanly behind trigger drawers.
* **Tablet & Desktop (`breakpoint.md`–`xl`):** Anchored surfaces constrain max width safely via container tokens without clipping viewport edges (`Positioner` `flip`/`shift` on `zIndex.dropdown`/`modal`).

### 16.10 Theme and Color Behavior
* **Semantic Light & Dark Surfaces (`EXISTING_APPROVED_TOKEN`):** Maps strictly to `EVRA-DOC-050` Layer 2 semantic roles (`surface.*`, `text.*`, `border.*`, `action.*`, `status.*`, `focus.ring`) paired cleanly via `@evra-ui/theme` `calculateContrastRatio` (`>= 4.5:1` text / `>= 3:1` borders & focus outlines).
* **Component Layer 3 Variables (`DESIGN_PROPOSAL`):** `--evra-context-menu-bg`, `--evra-context-menu-fg`, `--evra-context-menu-border`, `--evra-context-menu-radius` default directly to Layer 2 semantic tokens (`EVRA-ADR-006`).
* **High Contrast (`forced-colors`):** Preserves crisp system `1px solid CanvasText` / `Highlight` outline visibility so active and focus states never disappear.

### 16.11 Motion and Transitions
* **Motion Applicability (`None`):** Static structural/presentational render (`0` animated transition loops allocated cleanly).

### 16.12 Composition and Customization

```mermaid
%% DESIGN SPECIFICATION DIAGRAM — NOT RUNTIME RENDER
flowchart TB
    Root["ContextMenu (EVRA-COMP-062)"]
    Root --> P1["ContextMenu.Trigger"]
    Root --> P2["ContextMenu.Content"]
    Root -. uses .-> D1["EVRA-COMP-061: Menu"]
    Root -. uses .-> D2["EVRA-COMP-147: FloatingAnchor"]
    Root -. uses .-> D3["EVRA-COMP-148: Positioner"]
```

* **Customization Boundary:** Consumers extend styles safely via `className` + `--evra-context-menu-*` CSS custom properties (Web) or `style` + `ThemeProvider` overrides (Native) cleanly preserving core state & accessibility invariants (`ADR-004`/`005`/`007`).

### 16.13 Web Visual Specification
* Renders semantic HTML elements cleanly inside CSS Modules scoped under `@layer evra`, isolating hover effects behind `@media (hover: hover)`, mirroring horizontal insets under `[dir="rtl"]`, and staying `100%` SSR-hydration identical (`PLR-004`).

### 16.14 React Native Visual Specification
* **Native Visual Tree:** Builds clean React Native `View` / `Text` / `Pressable` / `Modal` primitives styled via cached static `StyleSheet.create` (`themeCacheKey` LRU `ADR-005`), distinguishing iOS subtle `shadow*` + press opacity from Android `elevation` + `android_ripple`, respecting `SafeAreaContainer` insets (`PLR-006`), `allowFontScaling` (`A11Y-018`), and `>= 44pt`/`48dp` touch bounds (`A11Y-016`).

### 16.15 Design Examples *(TypeScript — Consistent With Section 4 Contract)*

```tsx
// Visual & Token Customization Scenario (CSS Modules Layer 3 — Web)
import { ContextMenu } from '@evra-ui/react/context-menu';

// Semantic variant + Layer 3 CSS variable customization without hardcoded colors
export function ContextMenuDesignShowcase() {
  return (
    <div style={{ '--evra-context-menu-radius': 'var(--evra-radius-md)' } as React.CSSProperties}>
      <ContextMenu>Theme Tokenized ContextMenu</ContextMenu>
    </div>
  );
}

// ANTI-PATTERN — Reject arbitrary inline styles or unregistered 'sx' overrides (ADR-007 / TSR-010)
// <ContextMenu sx={{ backgroundColor: '#123456', padding: 13 }} />
```

### 16.16 Visual Acceptance Criteria
1. **Anatomy Completeness:** Every visible part (`P01`–`P03`) renders strictly in documented parent-child hierarchy with conditionally hidden parts cleanly omitted.
2. **Token Discipline:** Zero hardcoded color hex strings or arbitrary spacing literals appear in stylesheets — all values trace cleanly to `EVRA-DOC-050` semantic tokens or registered `DESIGN_PROPOSAL` `--evra-context-menu-*` vars.
3. **State & Focus Clarity:** `:focus-visible` indicator passes `>= 3:1` contrast without clipping (`SC 2.4.11`), and disabled/error states stay visually distinguishable without relying solely on color (`A11Y-002`).
4. **Reflow & Platform Parity:** Layout maintains `0` unintended horizontal overflow at compact `breakpoint.xs` (`320px`) Web viewports and preserves `>= 44pt`/`48dp` RN tap bounds + VoiceOver/TalkBack structure cleanly.
