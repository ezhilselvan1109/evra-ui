# EVRA-COMP-007: Heading

## Document Governance Metadata

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-401` |
| **Title** | Component Specification: `Heading` (`EVRA-COMP-007`) |
| **Version** | `0.1.0` |
| **Status** | `READY_FOR_REVIEW` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Foundation Component Architect |
| **Reviewer** | `Ezhil` *(Maintainer Review Gate)* |
| **Purpose** | Formal cross-platform engineering contract, TypeScript API, state machine, accessibility standard, token styling, and verification gates for `Heading`. |
| **Scope** | Architecture specification only for `EVRA-COMP-007` (`@evra-ui/core + @evra-ui/react + @evra-ui/native`) atop frozen baseline `EVRA-DOC-368`; excludes runtime source implementation. |
| **Related Documents** | [00-COMPONENT-SPECIFICATION-INDEX.md](../00-COMPONENT-SPECIFICATION-INDEX.md), [01-SPECIFICATION-DEPENDENCY-REGISTER.md](../99-registers/01-SPECIFICATION-DEPENDENCY-REGISTER.md), [02-M2-3-REQUIREMENTS-TRACEABILITY-MATRIX.md](../99-registers/02-M2-3-REQUIREMENTS-TRACEABILITY-MATRIX.md), [04-M2-2-5-FINAL-CANONICAL-COMPONENT-REGISTRY.md](../../02-component-inventory/05-frozen-inventory-baseline/04-M2-2-5-FINAL-CANONICAL-COMPONENT-REGISTRY.md) |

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
| **Architecture Classification (`ADR-003`)** | `STYLED_ONLY` |
| **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| **Canonical Package Owner (`ADR-001`)** | `@evra-ui/core + @evra-ui/react + @evra-ui/native` |
| **Subpath Export Eligibility** | `@evra-ui/react/heading` (`@evra-ui/react/server`) & `@evra-ui/native/heading` |
| **Related Components & Dependencies** | [`EVRA-COMP-006` (`Typography`)](../01-foundation/EVRA-COMP-006-typography.md) |
| **Absorbed Aliases (`EVRA-DOC-369`)** | `None` |
| **Retired Pre-v1 Synonyms (`EVRA-DOC-369`)** | `None` *(zero v1 runtime shims)* |
| **Owned Compound Subcomponents (`EVRA-DOC-370`)** | `None` *(no frozen M2.2.5 parent-owned subcomponent entries in `EVRA-DOC-370`)* |
| **Authoring Priority Proposal (`DEC-P3-M1-003`)** | `PROPOSED (Wave 1)` |

---

## 2. Purpose and Responsibility

### Primary Purpose
Semantic section heading enforcing accessible `h1`–`h6` hierarchy and RN `header` role. Renders accessible structural section headings (`level` `1`–`6` -> HTML `<h1>`–`<h6>` & RN `accessibilityRole='header'`) decoupling visual size from semantic outline level (`A11Y-001`).

### Architectural Boundaries & Invariants
* **Ownership Boundary:** Owns strict decoupling of document heading `level` (`h1`–`h6`) from visual scale `size` (`display`, `2xl`, `xl`, `lg`, `md`, `sm`) so visual design never breaks screen-reader outline hierarchy.
* **Explicit Non-Goals:** Does NOT implement body paragraph flow (`Typography`) or anchor link behavior (`Link`).
* **Cross-Platform Fidelity:** Maps Web `<h1..h6>` cleanly to RN `accessibilityRole='header'` (`A11Y-001`).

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
| **Accessibility** | Enforces semantic `<h1>`–`<h6>` landmark navigation (`A11Y-001`) and RN `accessibilityRole='header'`. | Semantic `<h1>`..`<h6>` element matching `level` (Native heading level hierarchy) | `accessibilityRole='header'` (accessible pass-through) |
| **Styling** | Semantic token roles (`@evra-ui/tokens`, `@evra-ui/theme`) | CSS Modules (`@layer evra`) + `--evra-heading-*` vars | Static `StyleSheet.create` + `themeCacheKey` LRU resolution (`TextStyle`) |
| **Testing** | Vitest pure contract + StrictMode invariant checks | Vitest + RTL + `vitest-axe` + Playwright SSR/WCAG | Jest + RNTL tests validating `Heading` rendering, header, and `StyleSheet` output |

---

## 4. Public API

* **Export Names:** Named `Heading` (`@evra-ui/react/heading`, `@evra-ui/native/heading`), compound members: None (single component surface); RSC entry: Stateless React Server Component compatible (`@evra-ui/react/server`).
* **Required vs. Optional Props & `@default` Contracts:**

| Prop | Owner (`Shared`/`Web`/`Native`) | Type | Required | Default | Description |
|---|---|---|---|---|---|
| `level` | `Shared` | `1 \| 2 \| 3 \| 4 \| 5 \| 6` | `No` | `2` | Semantic document outline level (`h1`–`h6` Web; header role Native) |
| `size` | `Shared` | `'display' \| '2xl' \| 'xl' \| 'lg' \| 'md' \| 'sm'` | `No` | `Derived from level` | Visual typographic size scale independent of semantic `level` |
| `color` | `Shared` | `'default' \| 'muted' \| 'accent'` | `No` | `'default'` | Foreground heading token (`>= 4.5:1` / `3:1` AA) |
| `lineClamp` | `Shared` | `number` | `No` | `-` | Optional multi-line clamp |
| `allowFontScaling` | `Native` | `boolean` | `No` | `true` | Preserves OS accessibility font scaling (`A11Y-018`) |
| `className` | `Web` | `string` | `No` | `-` | Web CSS class |
| `style` | `Native` | `StyleProp<TextStyle>` | `No` | `-` | RN TextStyle override |
| `children` | `Shared` | `React.ReactNode` | `Yes` | `-` | Heading text content |

* **Children Contract:** Accepts `React.ReactNode`; React Native text children wrap cleanly via `<Typography>` to uphold RN text-node safety.
* **Ref Forwarding Behavior (`CBR-009`–`010`):** Web forwards `ref` to `HTMLHeadingElement`; Native: `ReactNative.Text`.
* **Polymorphism & Generics (`ADR-007`, `CBR-011`, `CBR-016`):** Bounded element tag/slot mapping (`ADR-007`).
* **Prohibited / Deprecated API Patterns:** Strictly prohibits unstandardized `sx` styling prop (`ADR-007`), component-prefixed props (`headingSize`), Web `onPress` aliases, and pre-v1 retired names (`None`).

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

---

## 5. Events and Callbacks

| Callback | Platform Scope | Signature & Payload | Invocation Conditions & Ordering | Cancellation / Suppression (`FR-010`) |
|---|---|---|---|---|
| `None` | `Shared` | `-` | Presentational `Heading` emits zero custom callbacks (`N/A` for `FR-010`). | N/A |

---

## 6. State and Behavior

* **Internal State:** None (stateless)
* **External (Controlled) State:** None
* **Controlled vs. Uncontrolled Transitions & Mode-Switch Dev Guard (`FR-007`–`008`, `CBR-003`, `CBR-006`):**

| Current State | Event / Prop Condition | Next State | Callback / Side Effect |
|---|---|---|---|
| `Stateless Render` | `level` or `size` updated | `Updated Heading` | Applies heading tag/role and visual font tokens |

* **Matrix of Special Component States:**
  * `Initial`: Renders `Heading` with documented `@default` props cleanly on initial paint.
  * `Disabled`: Visual muted presentation when wrapped inside disabled parent surfaces.
  * `Read-Only`: Non-mutating structural mode or N/A.
  * `Loading`: Pairs cleanly with `Skeleton` / `Spinner` placeholders.
  * `Error / Invalid`: Logs concise development warning on invalid variant/size keys and recovers cleanly to safe defaults (`DXR-008`).
  * `Empty / Edge Cases`: Consolidates aliases cleanly per `EVRA-DOC-369`; hydrates identically across Next.js SSR and Expo Metro.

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

* **Target Standard (`DEC-P1-001`):** Web `WCAG 2.2 Level AA` + `WAI-ARIA 1.2 APG` | Native `React Native Accessibility API` (VoiceOver iOS + TalkBack Android). *(EVRA UI supplies accessible component defaults; final application conformance remains consumer-verified.)*

| Accessibility Dimension | Web Specification | Native Specification |
|---|---|---|
| **Semantic Role & Attributes** | Semantic `<h1>`..`<h6>` element matching `level` | `accessibilityRole='header'` |
| **Accessible Name & Description** | Consumer `aria-label`/`aria-labelledby` or accessible text children (`FR-036`) | Extracted text or `accessibilityLabel` / `accessibilityHint` |
| **State & Value** | Native heading level hierarchy | `accessibilityState` pass-through |
| **Keyboard, Focus Order & Visibility** | Logical Tab order & `>= 3:1` visible focus indicator (`SC 2.4.11`) | Logical VoiceOver/TalkBack focus order |
| **Target Geometry** | Interactive triggers meet `SC 2.5.8` (`>= 24x24` CSS px or spacing) | `>= 44x44pt` iOS / `>= 48x48dp` Android on interactive controls (`A11Y-016`) |
| **Screen Reader & Live Updates** | Neutral unless annotated or coordinating `LiveRegion` announcements | `AccessibilityInfo` compatible |
| **Motion, Contrast & Scaling** | Respects `prefers-reduced-motion` (`ReducedMotionProvider`) & `>= 4.5:1` / `3:1` contrast | Preserves `allowFontScaling` (`A11Y-018`) & OS `reduceMotion` setting |

---

## 9. Styling and Theming

* **Layer 1 & 2 Design Token Dependencies (`@evra-ui/tokens` `ADR-006`):** `color.surface.*`, `color.fg.*`, `color.border.*`, `space.*`, `radius.*`, `typography.*`.
* **Layer 3 Component CSS Variables (Web `@evra-ui/react`):** `--evra-heading-bg`, `--evra-heading-fg`, `--evra-heading-border`, `--evra-heading-radius` inside `@layer evra`.
* **Theme Modes (`light` / `dark` / `system`, `ADR-005`):** Semantic light/dark token pairs validated by `@evra-ui/theme` `calculateContrastRatio` (`>= 4.5:1` text, `>= 3:1` UI borders/focus rings) synchronized with pre-hydration SSR attribute resolution.
* **Variants, Sizes, Density & Slots:** Defined variants, sizes, and visual slots resolved cleanly via Layer 1–3 tokens.
* **Style Customization API:** `className` + `--evra-heading-*` CSS custom properties inside `@layer evra` CSS Modules (Web); `style` (`StyleProp<TextStyle>`) + `ThemeProvider` token overrides (`ADR-005` — zero runtime CSS-in-JS or `sx`)
* **Native `StyleSheet` Responsibilities (`ADR-005`):** Static `StyleSheet.create` structure styles merged cleanly with cached `themeCacheKey` token frame (`EVRA-ADR-005`).

---

## 10. Composition

* **Parent / Child & Compound Sub-Components:**
  * None — standalone primitive accepting `children` / named slots without compound context split.
* **Named Slots:** Default `children` content slot.
* **Provider & Infrastructure Dependencies:** [`EVRA-COMP-006` (`Typography`)](../01-foundation/EVRA-COMP-006-typography.md)
* **Composition Restrictions (`EVRA-DOC-043`):** Strictly downward DAG composition; circular nesting with peer containers is disallowed and detached subparts throw contextual development errors (`CBR-012`).

---

## 11. Validation and Error Handling

* **Input / Prop Validation & Dev Warnings (`DXR-008`, `NFR-026`):** Dev-only runtime check validates enum props, required accessibility labels (`FR-036`), and invalid `sx` prop omission (`DXR-008`).
* **Invalid Values & Boundary Conditions:** Coerces out-of-range values gracefully and avoids runtime crashes on undefined optional context.
* **SSR / Failure Recovery Boundaries:** Zero module-scope `window`, `document`, or `matchMedia` dereferences during SSR (`PLR-004`–`006`); compatible with parent `EVRA-COMP-150` (`ErrorBoundary`) isolation.

---

## 12. Performance

* **Rendering & Re-Render Behavior:** Stateless React Server Component compatible (`@evra-ui/react/server`); avoid unnecessary closure churn inside hot render paths and preserve stable prop references.
* **Large-Data / Virtualization / Lazy Loading:** Minimal static render tree; zero continuous observers unless explicitly noted.
* **Bundle & Native Impact:** Tree-shakeable ESM/CJS subpath bundle `@evra-ui/react/heading` and `@evra-ui/native/heading` (memoized via 14-case canonical `themeCacheKey`); quantitative bundle/render targets remain `TARGET_PENDING` per `DEC-P1-002`.

---

## 13. Testing Strategy (`EVRA-ADR-010`)

* **Pure Unit & State Tests (`Vitest` Node):** Verify `Heading` shared state/prop normalization, `StrictMode` stability (`NFR-003`), and default exports.
* **Web Component & Interaction Tests (`Vitest + RTL`):** Verify RTL rendering, semantics (Semantic `<h1>`..`<h6>` element matching `level`), keyboard behavior, `ref` forwarding, and zero DOM hydration mismatch.
* **Web Accessibility Tests (`vitest-axe` + `Playwright`):** Zero critical/serious `vitest-axe` violations, WCAG `2.2 AA` keyboard focus order, `2.4.11` focus-not-obscured check, and `2.5.8` bounding-box check (`>= 24x24` CSS px or spacing).
* **Native Tests (`Jest + RNTL + Expo Metro`):** Jest + RNTL tests validating `Heading` rendering, header, and `StyleSheet` output
* **Type-Level Tests (`tsc --skipLibCheck: false` + `attw`):** Strict verification of exported TS interfaces, `.d.mts`/`.d.cts` dual-format parity, ref types, and exclusion of `sx` / Web-only handlers on Native.
* **Visual / SSR / Consumer Tests (`apps/nextjs-demo`, `apps/expo-demo`):** SSR markup matches client hydration with zero flash-of-unstyled-theme (`ThemeInitScript`) and consistent theme switching.

---

## 14. Measurable Acceptance Criteria

| Criterion Domain | Verifiable Pass Condition | Verification Method |
|---|---|---|
| **Public API & Types** | `Heading` compiles cleanly with zero `any` leaks and accurate defaults in both `.d.mts` and `.d.cts` outputs | `tsc --noEmit` + `attw` + `Vitest` |
| **Behavior & State** | State transitions, `FR-010` disabled/loading suppression, and controlled/uncontrolled parity pass 100% | `Vitest` + `RTL` + `RNTL` |
| **Accessibility** | Zero critical/serious `vitest-axe` findings, complete keyboard path, and SC `2.4.11`/`2.5.8` + `A11Y-016` Native hitSlop compliance | `vitest-axe` + `Playwright` + manual audit |
| **Web & Next.js Compatibility** | Renders identically under Next.js SSR + client hydration with zero mismatch warnings | `apps/nextjs-demo` + Playwright |
| **Native & Expo Compatibility** | Bundles cleanly in Expo/Metro for `Heading` with static `StyleSheet` parity and valid VoiceOver/TalkBack semantics | `apps/expo-demo` + `RNTL` + `tsc` |
| **Styling & Theming** | Light/dark theme swaps update `--evra-heading-*` / `StyleSheet` tokens deterministically while passing contrast checks | Token contrast tests + snapshots |
| **Testing & Documentation** | Exported props match `apps/docs` AST extraction (`docs:validate`) with runnable snippets | `docs:validate` CI gate |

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
