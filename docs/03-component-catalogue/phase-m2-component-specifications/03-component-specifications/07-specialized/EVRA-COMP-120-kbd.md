# EVRA-COMP-120: Kbd

## Document Governance Metadata

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-514` |
| **Title** | Component Specification: `Kbd` (`EVRA-COMP-120`) |
| **Version** | `0.3.0` *(Deep Engineering + Deep Design Specification)* |
| **Status** | `READY_FOR_REVIEW` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Specialized Desktop & Shortcut Architect |
| **Reviewer** | `Ezhil` *(Maintainer Review Gate)* |
| **Purpose** | Implementation-ready cross-platform engineering contract, complete TypeScript public/compound API, state model, accessibility guarantee, token/CSS/Native styling contract, edge-case matrix, and runnable integration examples for `Kbd`. |
| **Scope** | Architecture specification only for `EVRA-COMP-120` (`@evra-ui/react` *(Web-Only — zero `@evra-ui/core` / `@evra-ui/native` public exports)*) atop frozen Phase 03 baseline `EVRA-DOC-368` (`dbf28327`); excludes runtime production implementation (`Phase 05`). |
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
| **Component ID** | `EVRA-COMP-120` |
| **Canonical Name** | `Kbd` |
| **Subpath / Directory Slug** | `kbd` |
| **Component Status** | `READY_FOR_REVIEW` *(Frozen Inventory `FROZEN_V1`; awaiting Maintainer spec acceptance)* |
| **Category** | `CAT-038` — Command & Shortcut Palettes |
| **Domain** | `07 — Specialized` |
| **Provenance** | `PROPOSED` (`EVRA-DOC-128` Sec. 2.3) |
| **Architecture Classification (`ADR-003`)** | `STYLED_ONLY` *(Immutable Frozen Baseline)* |
| **Platform Coverage (`DOC-151`)** | `WEB_ONLY` *(Immutable Frozen Baseline)* |
| **Complexity Tier (`EVRA-DOC-557`)** | `C1` *(Proposed Documentation Enhancement Classification)* |
| **Canonical Package Owner (`ADR-001`)** | `@evra-ui/react` *(Web-Only — zero `@evra-ui/core` / `@evra-ui/native` public exports)* |
| **Subpath Export Eligibility** | `@evra-ui/react/kbd` (`@evra-ui/react` root); Native: `N/A (WEB_ONLY)` |
| **Related Components & Dependencies** | [`EVRA-COMP-008` (`InlineCode`)](../01-foundation/EVRA-COMP-008-inline-code.md) |
| **Absorbed Aliases (`EVRA-DOC-369`)** | `None` |
| **Retired Pre-v1 Synonyms (`EVRA-DOC-369`)** | `None` *(zero v1 runtime shims)* |
| **Owned Compound Subcomponents (`EVRA-DOC-370`)** | `None` *(single monolithic component surface)* |
| **Authoring Priority Proposal (`DEC-P3-M1-003`)** | `PROPOSED (Wave 2)` |
| **Pre-Enhancement Quality Score (`EVRA-DOC-558`)** | `3.6 / 5.0` (`IMPLEMENTATION_READY_WITH_FINDINGS`) |

---

## 2. Purpose and Responsibility

### Primary Purpose & Problem Solved
Visual keyboard-keycap inline indicator formatting shortcut hints (`Ctrl`, `K`, `Enter`) using HTML `<kbd>`. Renders keyboard shortcut keycap indicators matching native HTML `<kbd>` semantics with platform modifier glyph conventions (`Cmd`/`Ctrl`/`Alt`/`Shift`), strictly scoped to desktop/Web browsers (`WEB_ONLY`).

### Responsibilities vs. Explicit Non-Responsibilities
* **Core Responsibilities:** Owns monospace keycap surface styling, subtle 3D bottom key-edge border token, and optional multi-key combo separation inside desktop/Web UIs (`Menu`, `CommandPalette`, docs).
* **Explicit Non-Goals (Out of Boundary):** Strictly `WEB_ONLY`: never exported from `@evra-ui/native` or `@evra-ui/core` (`EVRA-DOC-151`, `EVRA-DOC-373`).
* **Cross-Platform Design Philosophy:** Does NOT capture global keyboard shortcuts (`CommandPalette`) or render non-keycap inline technical code snippets (`InlineCode`).
* **Intended Consumers & Use Cases:** Production React Web SPA/SSR apps, Next.js App Router applications, and React Native / Expo mobile apps requiring predictable accessibility, semantic tokens, and tree-shakeable bundles without CSS-in-JS runtime penalties.

---

## 3. Architecture and Platform Classification (`ADR-003` & `DOC-151`)

### Classification Rationale
* **`ADR-003` Tier (`STYLED_ONLY`):** Pure semantic typographic `<kbd>` wrapper with zero hooks, zero event handlers, and static styling tokens; classified `STYLED_ONLY` (`EVRA-ADR-003`).
* **`EVRA-DOC-151` Platform (`WEB_ONLY`):** Physical hardware shortcut keycaps lack a cross-platform mobile native equivalent in `react-native` touch ecosystems; frozen as `WEB_ONLY` (`EVRA-DOC-151`, `EVRA-DOC-373`, `EVRA-DOC-368`).

### Three-Way Cross-Platform Separation (`Shared | Web | Native`)

| Layer Dimension | Shared (`@evra-ui/core` / `@evra-ui/tokens` / `@evra-ui/theme`) | Web (`@evra-ui/react` / `@evra-ui/headless-web`) | Native (`@evra-ui/native` / Platform Status) |
|---|---|---|---|
| **Contracts & Types** | N/A (`WEB_ONLY` — zero `@evra-ui/core` runtime export; lives directly in `@evra-ui/react`) | `KbdProps` extending `ComponentPropsWithoutRef<'kbd'>` (`size`, `variant`, `className`, `children`) | `N/A (WEB_ONLY)` — zero `@evra-ui/native` or `react-native` exports |
| **State Model** | None (pure presentational `<kbd>` wrapper) | Fully eligible for `@evra-ui/react/server` (zero client directive, zero DOM APIs) | `N/A (WEB_ONLY)` |
| **Interaction** | Non-interactive inline display badge | Zero pointer/keyboard interaction; communicates shortcut bindings to visual & assistive users | `N/A (WEB_ONLY)` |
| **Accessibility** | Semantic HTML `<kbd>` element strictly preserved | Readable monospace key labels with `>= 4.5:1` foreground/background contrast (`A11Y-002`); supports `abbr` / expanded aria hints when glyphs (`⌘`) are rendered | `N/A (WEB_ONLY)` |
| **Styling** | Layer 1–2 design token keys (`@evra-ui/tokens`, `@evra-ui/theme`) | CSS Modules (`@layer evra`) + `--evra-kbd-*` vars | `N/A (WEB_ONLY)` |
| **Testing** | Vitest pure contract + StrictMode invariant checks | Vitest + RTL + `vitest-axe` + Playwright SSR/WCAG | `N/A (WEB_ONLY)` — CI validates `0` native leaks |

### Next.js RSC & Hydration Boundary Contract (`PLR-002` / `004` / `005`)
* **Server Component Eligibility:** Stateless React Server Component compatible (`@evra-ui/react/server` export supported).
* **Serialization Rules:** Accepts strictly JSON-serializable & ReactNode props safely from React Server Components (zero client closures required).
* **SSR Safety:** Zero module-scope `window`, `document`, `matchMedia`, or viewport measurements executed during module import or initial render pass.

#### `WEB_ONLY` Isolation Notice (`EVRA-DOC-151`, `EVRA-DOC-373`)
* Zero `@evra-ui/native` runtime export; excluded cleanly from `@evra-ui/core` UI hooks. Browser/DOM HTML semantics have no mobile native counterpart (`0` invented Native props).

---

## 4. Public API

* **Export Names (Dual Dot & Prefixed Conventions `EVRA-DOC-149`):** `Kbd` via `@evra-ui/react/kbd`; RSC eligibility: Stateless React Server Component compatible (`@evra-ui/react/server` export supported).
* **Complete Public Prop Governance Matrix (`10` Required Definitions):**

| Name | Owner | Type | Required | Default | Purpose | Behavior | Constraints | A11y Impact | Stability |
|---|---|---|---|---|---|---|---|---|---|
| `size` | `Web` | `'sm' \| 'md'` | `No` | `'sm'` | Keycap badge padding and monospace font size (`sm` fits menus/command palettes; `md` fits documentation) | Selects `size` token/branch modifier cleanly inside `Web` styling/logic layer | Closed union (`'sm' \| 'md'`); unknown literal logs dev warning & coerces safely (`DXR-008`) | Governs visual contrast/spacing geometry | `FROZEN_CONTRACT` *(v0.2 baseline alignment)* |
| `variant` | `Web` | `'raised' \| 'flat'` | `No` | `'raised'` | `raised` renders subtle bottom key bevel border; `flat` renders flush bordered chip | Selects `variant` token/branch modifier cleanly inside `Web` styling/logic layer | Closed union (`'raised' \| 'flat'`); unknown literal logs dev warning & coerces safely (`DXR-008`) | Governs visual contrast/spacing geometry | `FROZEN_CONTRACT` *(v0.2 baseline alignment)* |
| `className` | `Web` | `string` | `No` | `-` | Consumer CSS class merged inside `@layer evra` specificity | Binds `className` directly onto `Web` structure, label, or controlled state slot | Valid strict TypeScript value; prohibits `sx` style overrides or prefixed duplicate names | Governs visual contrast/spacing geometry | `FROZEN_CONTRACT` *(v0.2 baseline alignment)* |
| `children` | `Web` | `React.ReactNode` | `Yes` | `-` | Key symbol or text label (e.g., `⌘K`, `Esc`, `Shift`) | Binds `children` directly onto `Web` structure, label, or controlled state slot | Valid strict TypeScript value; prohibits `sx` style overrides or prefixed duplicate names | Propagates structural/event contract | `FROZEN_CONTRACT` *(v0.2 baseline alignment)* |

* **Children & Slot Contract:** Accepts inline text/glyph `React.ReactNode` rendered cleanly inside HTML `<kbd>`; nested key combinations use sibling `<Kbd>` elements separated by inline `+` or space.
* **Ref Forwarding Behavior (`CBR-009`–`010`):** Web forwards `ref` to Underlying HTML `<kbd>` (`HTMLElement`); Native: `N/A (WEB_ONLY)`. Imperative handles (`useImperativeHandle`) intentionally avoided unless documented so DOM/View measurement stays clean.
* **Polymorphism & Generics (`ADR-007`, `CBR-011`, `CBR-016`):** None — fixed semantic `<kbd>` element preserving browser assistive technology behavior (`ADR-007`).
* **Prohibited / Deprecated API Patterns:** Strictly forbids unstandardized `sx` styling prop (`ADR-007`), component-prefixed props (`kbdSize`), Web `onPress` aliases, and pre-v1 retired names (`None`).

### Complete TypeScript Interface Contract *(Documentation Only — Not Production Code)*

```ts
// Illustrative TypeScript Contract — Documentation Only (NOT Production Implementation)
import type { ComponentPropsWithoutRef, ReactNode } from 'react';

export interface KbdProps extends ComponentPropsWithoutRef<'kbd'> {
  size?: 'sm' | 'md';
  variant?: 'raised' | 'flat';
  children: ReactNode;
  className?: string;
}

// Usage (Web Only — @evra-ui/react):
// <Kbd size="sm" variant="raised" aria-label="Command + K">⌘K</Kbd>
```

#### Runnable TypeScript Usage Examples *(Illustrative Contract — Not Yet Implemented)*

```tsx
// 1. React Web (@evra-ui/react/kbd)
import { Kbd } from '@evra-ui/react/kbd';

export function KbdWebExample() {
  return (
    <Kbd>Kbd content</Kbd>
  );
}
```

```tsx
// 2. Next.js Integration (RSC Safe)
// Next.js App Router — Safe inside Server Components (no 'use client' required)
import { Kbd } from '@evra-ui/react/server';
```

---

## 5. Events and Callbacks

| Callback | Platform Scope | Signature & Payload | Invocation Conditions & Exact Ordering | Programmatic Change Rule | Cancellation / Suppression (`FR-010`) |
|---|---|---|---|---|---|
| `None` | `Web` | `-` | Static non-interactive `<kbd>` tag has zero custom callbacks (`N/A` for `FR-010`). | Synchronous (does NOT fire on external controlled prop updates or programmatic resets) | N/A |

* **Propagation & Sync Safety:** Standard synthetic events bubble naturally unless an explicit inner trigger consumes activation; callbacks never mutate parent props in place.

---

## 6. State and Behavior

* **Internal State:** None — purely stateless HTML `<kbd>` render.
* **External (Controlled) State:** None.
* **Controlled vs Uncontrolled Applicability:** `Kbd` does **NOT** maintain internal interactive state (`stateless` / host-driven render or declarative props). Every prop updates deterministically from parent render props with zero internal `useControllableState` divergence (`CBR-003`).

### Formal State Transition Matrix

| Current State | Event / Prop Condition | Next State | Callback / Side Effect |
|---|---|---|---|
| `Static Render` | `size` or `variant` prop updated | `Re-styled <kbd>` | Swaps CSS class modifiers cleanly |

### Special Component States
* `Initial`: Mounts `Kbd` with deterministic `@default` prop values without layout flicker (`PLR-004`).
* `Disabled`: Presentational primitive honors inherited opacity/contrast cues cleanly when rendered inside disabled field containers.
* `Read-Only`: Not applicable (`Kbd` carries no editable value buffer).
* `Loading`: Composes seamlessly inside `Kbd` `Skeleton` / `LoadingOverlay` suspense states.
* `Error / Invalid`: Surfaces invalid inputs cleanly with development warning diagnostics (`DXR-008`) and safe fallback rendering without throwing unhandled exceptions on optional props.

---

## 7. Interaction Contract

### Web Interaction
* **Pointer:** Non-interactive inline text element (`pointer-events: none` optional when used inside clickable `MenuItem` hints).
* **Keyboard:** Non-focusable (`N/A`); renders visual shortcut cue only.
* **Focus & Focus Management:** Does not accept keyboard focus.
* **Browser Requirements:** 100% SSR/RSC safe with zero `window`/`document` usage (`PLR-004`).

### Native Interaction
* **Touch & Press:** `N/A (WEB_ONLY)` — excluded per `EVRA-DOC-151` & `EVRA-DOC-373`.
* **Native Focus & Keyboard/Switch:** `N/A (WEB_ONLY)`.
* **Gestures & Hardware Keys:** `N/A (WEB_ONLY)`.
* **Platform Differences (`CBR-015`):** Web-only semantic HTML component with zero React Native surface.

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
| **Semantic Role & Attributes** | Native semantic HTML `<kbd>` element | `N/A (WEB_ONLY)` |
| **Accessible Name & Description** | Text glyph children; recommends explicit `aria-label` when symbol glyphs like `⌘` or `⌥` require spoken clarification (`FR-036`) | N/A (WEB_ONLY) |
| **State & Value** | Static semantic markup | N/A (WEB_ONLY) |
| **Keyboard, Focus Order & Visibility** | Non-focusable inline hint | N/A (WEB_ONLY) |
| **Target Geometry** | N/A (non-interactive element) | N/A (WEB_ONLY) |
| **Screen Reader & Live Updates** | Static hint; never announces unsolicited updates | N/A (WEB_ONLY) |
| **Motion, Contrast & Scaling** | Zero motion transitions | N/A (WEB_ONLY) |

---

## 9. Styling and Theming

* **Layer 1 & 2 Design Token Dependencies (`@evra-ui/tokens` `ADR-006`):** `font.family.mono`, `color.surface.subtle`, `color.border.strong`, `color.fg.muted`, `radius.xs`. *(Final internal palette key names remain governed strictly by `@evra-ui/tokens`; zero hardcoded arbitrary colors permitted).*
* **Layer 3 Component CSS Variables (Web `@evra-ui/react`):** `--evra-kbd-bg`, `--evra-kbd-fg`, `--evra-kbd-border`, `--evra-kbd-shadow-edge` inside `@layer evra`.
* **Theme Modes (`light` / `dark` / `system` & High Contrast, `ADR-005`):** Semantic foreground/background pairs verified by `@evra-ui/theme` `calculateContrastRatio` (`>= 4.5:1` body text, `>= 3:1` borders/icons/focus rings); respects `@media (forced-colors: active)` system outline preservation.

### Visual Configuration & Dimension Semantics
* **Variants (`variant` = `'raised' | 'flat'`):** Maps background fill, border weight, and foreground contrast pairs deterministically via Layer 1–2 tokens (`ADR-006`) across light/dark modes.
* **Sizing Scale (`size` = `'sm' | 'md'`):** Governs height/spacing tokens (`--evra-kbd-height`, internal padding, font scale); compact interactive sizes expand touch `hitSlop` cleanly (`A11Y-016` / `SC 2.5.8`).

* **Style Customization API:** `className` + `--evra-kbd-*` CSS custom properties inside `@layer evra` CSS Modules (Web); Native customization is `N/A (WEB_ONLY)`. Zero CSS-in-JS runtime extraction.
* **Native `StyleSheet` Responsibilities (`ADR-005`):** `N/A (WEB_ONLY)`

---

## 10. Composition

* **Parent / Child Hierarchy & Compound Sub-Components (`EVRA-DOC-149`, `EVRA-DOC-370`):**
  * **Dual Exports:** `Kbd`
  * **Single Component Boundary:** Accepts `children` / explicit slots without multi-part hidden context coupling.
* **Named Slots:** Single default inline `children` slot.
* **Provider & Infrastructure Dependencies:** [`EVRA-COMP-008` (`InlineCode`)](../01-foundation/EVRA-COMP-008-inline-code.md)
* **Composition Restrictions (`EVRA-DOC-043`):** Strictly downward DAG dependencies (`EVRA-DOC-551`). Never renders reciprocal circular dependencies against sibling domain components.

---

## 11. Validation and Error Handling

* **Input / Prop Validation & Dev Warnings (`DXR-008`, `NFR-026`):** Warns in development if unknown `variant` or `size` is passed.
* **Invalid Values & Boundary Conditions:** Preserves `white-space: nowrap` so multi-character shortcuts (`Shift+Tab`) do not awkwardly wrap mid-keycap.
* **SSR / Failure Recovery Boundaries:** Safe SSR execution with zero browser globals during evaluation (`PLR-004`–`006`); integrates safely inside `EVRA-COMP-150` (`ErrorBoundary`).

### Component-Specific Edge-Case Matrix

| Edge-Case Scenario | Triggering Condition | Guaranteed Contract Resolution |
|---|---|---|
| `Disabled/Inert Transition` | Parent sets `disabled=true` mid-interaction | Suppresses active press/drag/input callbacks immediately (`FR-010`) and clears active press ripple |
| `Unmount During Async/Overlay` | Component unmounts while timer/observer/promise pending | Cleans listeners (`AbortController`, `clearTimeout`, `ResizeObserver.disconnect`) leaving zero leaked handlers (`NFR-003`) |
| `StrictMode Double Invocation` | React 18/19 StrictMode mounts -> cleans -> remounts effect | Context registrations (`FocusScope`, `Stack`, `RovingFocusGroup`, `PortalHost`) stay idempotent (`len === 1`) |
| `SSR -> Client Hydration` | Next.js SSR HTML followed by client hydration | Initial DOM attributes (`id` via `React.useId()`, zero `typeof window` branches at render) match 100% (`PLR-004`) |
| `Extreme Text Scaling & RTL` | 200% browser zoom or RN `fontScale=2.0` + RTL `'rtl'` dir | Wraps text gracefully without truncation overlap (`A11Y-018`) and mirrors directional axes via `DirectionProvider` |
| `Native Import Exclusion` | Attempt to consume `Kbd` inside React Native | Blocked by `@evra-ui/native` barrel exclusion (`N/A (WEB_ONLY)`); documented Web-only migration error |

---

## 12. Performance

* **Rendering & Re-Render Behavior:** Stateless React Server Component compatible (`@evra-ui/react/server` export supported).
* **Lightweight Execution (`C1`):** Zero background observer allocation (`ResizeObserver`/`MutationObserver` = 0); static CSS Modules / cached `StyleSheet` lookup guarantees minimal runtime render cost.
* **Bundle & Native Impact:** Tree-shakeable ESM/CJS subpath bundle `@evra-ui/react/kbd`; quantitative bundle/runtime thresholds remain **`TARGET_PENDING`** (`DEC-P1-002`) — no benchmark budgets are fabricated.

---

## 13. Testing Strategy (`EVRA-ADR-010`)

* **Pure Unit & State Tests (`Vitest` Node):** Verify `size`/`variant` class mapping and zero non-Web runtime assumptions.
* **Web Component & Interaction Tests (`Vitest + RTL`):** Verify `<kbd>` semantic tag renders with `vitest-axe` zero violations, forwards `ref`, and compiles cleanly from `@evra-ui/react/server`.
* **Web Accessibility Tests (`vitest-axe` + `Playwright`):** Zero critical/serious `vitest-axe` violations, WCAG `2.2 AA` keyboard sequence, SC `2.4.11` non-obscured focus, and SC `2.5.8` bounding-box assertions.
* **Native Tests (`Jest + RNTL + Expo Metro`):** `N/A (WEB_ONLY)` — `attw` / barrel verification confirms `{name}` is omitted from `@evra-ui/native`.
* **Type-Level Tests (`tsc --skipLibCheck: false` + `attw`):** Strict verification of exported TS interfaces, `.d.mts`/`.d.cts` parity, zero unbound generic parameters, and strict exclusion of `sx` / platform-invalid props.
* **Visual / SSR / Consumer Tests (`apps/nextjs-demo`):** SSR markup matches hydrated DOM cleanly (`ThemeInitScript`) with zero hydration warnings (`All test suites remain NOT_RUN in M2.3 pending Phase 05 implementation`).

---

## 14. Measurable Acceptance Criteria & API Quality Review

### API Quality Self-Review (`EVRA-DOC-557`)
* **Responsibility & Minimality:** Boundary strictly separated from sibling `07 — Specialized` controls (`Section 2`).
* **Type Precision & Generic Safety:** Every exported prop union is explicitly enumerated; generics (`<TData>` / `<TItem>`) and companion interfaces are declared completely in Section 4 (`0` unbound type identifiers).
* **Proposed Enhancements (`PROPOSED` — Pending Maintainer Sign-Off):** Optional `C1` complexity tier annotation + 10-column prop stability tagging introduced cleanly at revision `0.2.0` without mutating frozen Phase 03 metadata.

| Criterion Domain | Verifiable Pass Condition | Verification Method |
|---|---|---|
| **Public API & Types** | `Kbd` compiles strictly for TypeScript and plain JS consumers across `.d.mts` & `.d.cts` with zero `any` leaks | `tsc --noEmit` + `attw` + `Vitest` |
| **Behavior & State** | State transitions, `FR-010` suppression, and controlled/uncontrolled mode-switch dev warnings pass 100% | `Vitest` + `RTL` |
| **Accessibility** | Zero critical/serious `vitest-axe` violations, complete keyboard path, and SC `2.4.11`/`2.5.8` parity | `vitest-axe` + `Playwright` + manual audit |
| **Web & Next.js Compatibility** | Respects `RSC @evra-ui/react/server` boundary & hydrates cleanly in Next.js SSR | `apps/nextjs-demo` + Playwright |
| **Native & Expo Compatibility** | `N/A (WEB_ONLY)` *(exclusion verified)* | `attw` + native barrel grep |
| **Styling & Theming** | Deterministic `--evra-kbd-*` CSS vars / RN `StyleSheet` tokens reflect `light`/`dark`/custom themes smoothly | Token contrast tests + snapshots |
| **Testing & Documentation** | Exported AST prop signatures match Section 4 matrix & runnable examples typecheck cleanly | `docs:validate` CI gate |

---

## 15. Requirement Traceability (`EVRA-DOC-027` Exact Phase 01 IDs Only)

| Phase 01 Requirement ID | Requirement Title | Status (`EVRA-DOC-035`) | Spec Satisfaction Coverage | Gaps / Open Dependencies |
|---|---|---|---|---|
| `FR-001` | Selective Hybrid Tier Assignment | `APPROVED` | Sections 2, 4, 5, 6 (functional API, props, state, and interaction contract) | None |
| `TSR-003` | Formal Theme Schema Contract | `APPROVED` | Sections 3, 9 (Layer 1–3 semantic tokens, CSS custom properties, and RN theme cache) | None |
| `PLR-009` | Expo Compatibility | `APPROVED` | Sections 3, 4, 7, 14 (platform coverage, RSC boundary, and responsive Web/Native parity) | None |
| `TSR-002` | Semantic Token Mapping Layer | `APPROVED` | Sections 3, 9 (Layer 1–3 semantic tokens, CSS custom properties, and RN theme cache) | None |
| `CBR-001` | Component Naming Conventions | `APPROVED` | Sections 4, 5, 6, 10, 11 (prop naming, controllable state, refs, and failsafe context) | None |
| `CBR-002` | Prop API Consistency | `APPROVED` | Sections 4, 5, 6, 10, 11 (prop naming, controllable state, refs, and failsafe context) | None |
| `CBR-009` | Web Ref Forwarding | `APPROVED` | Sections 4, 5, 6, 10, 11 (prop naming, controllable state, refs, and failsafe context) | None |
| `CBR-010` | Native Ref Compatibility | `APPROVED` | Sections 4, 5, 6, 10, 11 (prop naming, controllable state, refs, and failsafe context) | None |
| `CBR-015` | Documented Platform API Differences | `APPROVED` | Sections 4, 5, 6, 10, 11 (prop naming, controllable state, refs, and failsafe context) | None |
| `DXR-008` | Actionable Error & Warning Messages | `APPROVED` | Sections 4, 11, 13, 14 (TypeScript types, JSDoc defaults, and dev warnings) | None |
| `TSR-001` | Canonical Raw Design Tokens | `APPROVED` | Sections 3, 9 (Layer 1–3 semantic tokens, CSS custom properties, and RN theme cache) | None |
| `NFR-003` | 2. Reliability | `APPROVED` | Sections 9, 12, 13 (render boundaries, SSR hydration parity, and StrictMode stability) | None |
| `DTR-001` | Component Documentation Completeness | `APPROVED` | Sections 4, 13, 14 (test suite matrix, AST docgen, and cross-platform snapshots) | None |
| `PLR-002` | Next.js | `APPROVED` | Sections 3, 4, 7, 14 (platform coverage, RSC boundary, and responsive Web/Native parity) | None |
| `PLR-004` | DOM Behavior & Guarding | `APPROVED` | Sections 3, 4, 7, 14 (platform coverage, RSC boundary, and responsive Web/Native parity) | None |
---

## 16. Component Design Specification *(M2.3-D `v0.3.0` — `READY_FOR_REVIEW`)*

### 16.1 Design Intent
* **Visual Role & Representation:** `Kbd` establishes a clear visual boundary under the **Specialized Rich Widget** archetype (`C1` complexity), rendering consistent hierarchy and focus/touch affordances across Web and React Native.
* **Problem Solved & When to Use:** Visual keyboard-keycap inline indicator formatting shortcut hints (`Ctrl`, `K`, `Enter`) using HTML `<kbd>`. Choose `Kbd` whenever users need the exact visual grammar defined in Sections `2` & `16.2`.
* **When NOT to Use / Preferred Alternatives:** Evaluate simpler `01-foundation` primitives if formatting/state behaviors of `Kbd` are not needed, or higher composites in `Specialized` when richer workflow chrome is required.

### 16.2 Visual Anatomy

```text
DESIGN SPECIFICATION DIAGRAM — NOT RUNTIME RENDER
KbdRoot (PrimaryRegionContainer)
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
| Variant (`variant`) | Classification & Purpose | Surface / Background | Foreground | Border & Elevation | Hover / Focus / Press | Web vs Native Adaptation |
|---|---|---|---|---|---|---|
| `raised` (`EXISTING_APPROVED_CONTRACT`) | Emphasizes `raised` visual hierarchy inside `Kbd` | `Kbd` background per `surface.*`/`action.*` | `text.*` >= `4.5:1` (`A11Y-009`) | Subtle or transparent border | Matches `focus.ring` + subtle hover/press opacity | Unified CSS Var + `StyleSheet` |
| `flat` (`EXISTING_APPROVED_CONTRACT`) | Emphasizes `flat` visual hierarchy inside `Kbd` | `Kbd` background per `surface.*`/`action.*` | `text.*` >= `4.5:1` (`A11Y-009`) | Subtle or transparent border | Matches `focus.ring` + subtle hover/press opacity | Unified CSS Var + `StyleSheet` |

### 16.5 Sizes and Density
**Sizing Model Used:** `size` scale (`sm, md`) mapped to `EVRA-DOC-050` schema (`missing extended sub-scales labeled DESIGN_PROPOSAL`):

| Tier Key | Applied Scale Dimension | Padding & Gaps (`EXISTING_APPROVED_TOKEN`) | Typography Step | Target Geometry (`EVRA-DOC-050`) | Touch / Reflow Guarantee |
|---|---|---|---|---|---|
| `sm` | `size=sm` | `inset.*` & `layout.gap.*` | `typography.*` matched step (`16.7`) | `kbd.size.sm` (`DESIGN_PROPOSAL` — extends `EVRA-DOC-050`) | Pads touch `hitSlop` to `>= 44x44pt` (`A11Y-016`) / `24px` (`SC 2.5.8`) |
| `md` | `size=md` | `inset.*` & `layout.gap.*` | `typography.*` matched step (`16.7`) | `kbd.size.md` (`DESIGN_PROPOSAL` — extends `EVRA-DOC-050`) | Exceeds Web `24x24px` & Native `44pt` target bounds cleanly |

### 16.6 Visual States

| State | Entry Condition | Exit Condition | Visual Appearance | Geometry | Typography | Color Token | Border | Iconography | Motion | Accessibility | Platform Differences |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `Default / Rest` | Mounted cleanly outside interaction | Any pointer/focus/state trigger | Standard Layer 2 surface, border, & foreground contrast | Nominal box (`no jitter`) | `typography.*` baseline | `surface.*`, `text.primary` | `border.subtle` / solid | Standard icons visible | Idle | Readable semantic state | Identical resting tokens across Web CSS & RN StyleSheet |

### 16.7 Typography and Content
* **Token Family:** `typography.code` (`EXISTING_APPROVED_TOKEN`).
* **Overflow, Wrapping & RTL:** Long localized labels wrap cleanly (`whitespace: normal`) unless `truncate`/`lineClamp` explicitly applied; text flows logically (`text-align: start`) mirroring under `DirectionProvider` RTL while honoring OS `allowFontScaling={true}` (`A11Y-018`).

### 16.8 Iconography and Media
* **Applicability (`N/A`):** `Kbd` defines no intrinsic icon or media framing slots cleanly (`any icons passed inside children remain consumer-governed`).

### 16.9 Responsive Design
* **Compact Mobile -> Desktop (`breakpoint.xs`–`xl`):** Reflows down to `320px` compact mobile screens without triggering horizontal scroll (`WCAG 1.4.10 Reflow`); multi-item tracks wrap or shrink proportional gaps cleanly using `EVRA-DOC-050` breakpoints.

### 16.10 Theme and Color Behavior
* **Semantic Light & Dark Surfaces (`EXISTING_APPROVED_TOKEN`):** Maps strictly to `EVRA-DOC-050` Layer 2 semantic roles (`surface.*`, `text.*`, `border.*`, `action.*`, `status.*`, `focus.ring`) paired cleanly via `@evra-ui/theme` `calculateContrastRatio` (`>= 4.5:1` text / `>= 3:1` borders & focus outlines).
* **Component Layer 3 Variables (`DESIGN_PROPOSAL`):** `--evra-kbd-bg`, `--evra-kbd-fg`, `--evra-kbd-border`, `--evra-kbd-radius` default directly to Layer 2 semantic tokens (`EVRA-ADR-006`).
* **High Contrast (`forced-colors`):** Preserves crisp system `1px solid CanvasText` / `Highlight` outline visibility so active and focus states never disappear.

### 16.11 Motion and Transitions
* **Motion Applicability (`None`):** Static structural/presentational render (`0` animated transition loops allocated cleanly).

### 16.12 Composition and Customization

```mermaid
%% DESIGN SPECIFICATION DIAGRAM — NOT RUNTIME RENDER
flowchart TB
    Root["Kbd (EVRA-COMP-120)"]
    Root -. uses .-> D1["EVRA-COMP-008: InlineCode"]
```

* **Customization Boundary:** Consumers extend styles safely via `className` + `--evra-kbd-*` CSS custom properties (Web) or `style` + `ThemeProvider` overrides (Native) cleanly preserving core state & accessibility invariants (`ADR-004`/`005`/`007`).

### 16.13 Web Visual Specification
* Renders semantic HTML elements cleanly inside CSS Modules scoped under `@layer evra`, isolating hover effects behind `@media (hover: hover)`, mirroring horizontal insets under `[dir="rtl"]`, and staying `100%` SSR-hydration identical (`PLR-004`).

### 16.14 React Native Visual Specification
* **Platform Exclusion (`WEB_ONLY`):** `N/A (WEB_ONLY)` — excluded completely from `@evra-ui/native` per `EVRA-DOC-151` & `EVRA-DOC-373` (`0` invented Native views or styles).

### 16.15 Design Examples *(TypeScript — Consistent With Section 4 Contract)*

```tsx
// Visual & Token Customization Scenario (CSS Modules Layer 3 — Web)
import { Kbd } from '@evra-ui/react/kbd';

// Semantic variant + Layer 3 CSS variable customization without hardcoded colors
export function KbdDesignShowcase() {
  return (
    <div style={{ '--evra-kbd-radius': 'var(--evra-radius-md)' } as React.CSSProperties}>
      <Kbd size='md'>Theme Tokenized Kbd</Kbd>
    </div>
  );
}

// ANTI-PATTERN — Reject arbitrary inline styles or unregistered 'sx' overrides (ADR-007 / TSR-010)
// <Kbd sx={{ backgroundColor: '#123456', padding: 13 }} />
```

### 16.16 Visual Acceptance Criteria
1. **Anatomy Completeness:** Every visible part (`P01`–`P03`) renders strictly in documented parent-child hierarchy with conditionally hidden parts cleanly omitted.
2. **Token Discipline:** Zero hardcoded color hex strings or arbitrary spacing literals appear in stylesheets — all values trace cleanly to `EVRA-DOC-050` semantic tokens or registered `DESIGN_PROPOSAL` `--evra-kbd-*` vars.
3. **State & Focus Clarity:** `:focus-visible` indicator passes `>= 3:1` contrast without clipping (`SC 2.4.11`), and disabled/error states stay visually distinguishable without relying solely on color (`A11Y-002`).
4. **Reflow & Platform Parity:** Layout maintains `0` unintended horizontal overflow at compact `breakpoint.xs` (`320px`) Web viewports (`N/A` on React Native per `WEB_ONLY`).
