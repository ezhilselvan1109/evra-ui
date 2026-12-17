# EVRA-COMP-120: Kbd

## Document Governance Metadata

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-514` |
| **Title** | Component Specification: `Kbd` (`EVRA-COMP-120`) |
| **Version** | `0.1.0` |
| **Status** | `READY_FOR_REVIEW` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Specialized Desktop & Shortcut Architect |
| **Reviewer** | `Ezhil` *(Maintainer Review Gate)* |
| **Purpose** | Formal cross-platform engineering contract, TypeScript API, state machine, accessibility standard, token styling, and verification gates for `Kbd`. |
| **Scope** | Architecture specification only for `EVRA-COMP-120` (`@evra-ui/react` *(Web-Only — zero `@evra-ui/core` / `@evra-ui/native` public exports)*) atop frozen baseline `EVRA-DOC-368`; excludes runtime source implementation. |
| **Related Documents** | [00-COMPONENT-SPECIFICATION-INDEX.md](../00-COMPONENT-SPECIFICATION-INDEX.md), [01-SPECIFICATION-DEPENDENCY-REGISTER.md](../99-registers/01-SPECIFICATION-DEPENDENCY-REGISTER.md), [02-M2-3-REQUIREMENTS-TRACEABILITY-MATRIX.md](../99-registers/02-M2-3-REQUIREMENTS-TRACEABILITY-MATRIX.md), [04-M2-2-5-FINAL-CANONICAL-COMPONENT-REGISTRY.md](../../02-component-inventory/05-frozen-inventory-baseline/04-M2-2-5-FINAL-CANONICAL-COMPONENT-REGISTRY.md) |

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
| **Architecture Classification (`ADR-003`)** | `STYLED_ONLY` |
| **Platform Coverage (`DOC-151`)** | `WEB_ONLY` |
| **Canonical Package Owner (`ADR-001`)** | `@evra-ui/react` *(Web-Only — zero `@evra-ui/core` / `@evra-ui/native` public exports)* |
| **Subpath Export Eligibility** | `@evra-ui/react/kbd` (`@evra-ui/react` root); Native: `N/A (WEB_ONLY)` |
| **Related Components & Dependencies** | [`EVRA-COMP-008` (`InlineCode`)](../01-foundation/EVRA-COMP-008-inline-code.md) |
| **Absorbed Aliases (`EVRA-DOC-369`)** | `None` |
| **Retired Pre-v1 Synonyms (`EVRA-DOC-369`)** | `None` *(zero v1 runtime shims)* |
| **Owned Compound Subcomponents (`EVRA-DOC-370`)** | `None` *(no frozen M2.2.5 parent-owned subcomponent entries in `EVRA-DOC-370`)* |
| **Authoring Priority Proposal (`DEC-P3-M1-003`)** | `PROPOSED (Wave 2)` |

---

## 2. Purpose and Responsibility

### Primary Purpose
Visual keyboard-keycap inline indicator formatting shortcut hints (`Ctrl`, `K`, `Enter`) using HTML `<kbd>`. Renders keyboard shortcut keycap indicators matching native HTML `<kbd>` semantics with platform modifier glyph conventions (`Cmd`/`Ctrl`/`Alt`/`Shift`), strictly scoped to desktop/Web browsers (`WEB_ONLY`).

### Architectural Boundaries & Invariants
* **Ownership Boundary:** Owns monospace keycap surface styling, subtle 3D bottom key-edge border token, and optional multi-key combo separation inside desktop/Web UIs (`Menu`, `CommandPalette`, docs).
* **Explicit Non-Goals:** Strictly `WEB_ONLY`: never exported from `@evra-ui/native` or `@evra-ui/core` (`EVRA-DOC-151`, `EVRA-DOC-373`).
* **Cross-Platform Fidelity:** Does NOT capture global keyboard shortcuts (`CommandPalette`) or render non-keycap inline technical code snippets (`InlineCode`).

---

## 3. Architecture and Platform Classification (`ADR-003` & `DOC-151`)

### Classification Rationale
* **`ADR-003` Tier (`STYLED_ONLY`):** Pure semantic typographic `<kbd>` wrapper with zero hooks, zero event handlers, and static styling tokens; classified `STYLED_ONLY` (`EVRA-ADR-003`).
* **`EVRA-DOC-151` Platform (`WEB_ONLY`):** Physical hardware shortcut keycaps lack a cross-platform mobile native equivalent in `react-native` touch ecosystems; frozen as `WEB_ONLY` (`EVRA-DOC-151`, `EVRA-DOC-373`, `EVRA-DOC-368`).

### Three-Way Cross-Platform Separation (`Shared | Web | Native`)

| Layer Dimension | Shared (`@evra-ui/core` / `@evra-ui/tokens` / `@evra-ui/theme`) | Web (`@evra-ui/react` / `@evra-ui/headless-web`) | Native (`@evra-ui/native` / Platform Status) |
|---|---|---|---|
| **Contracts & Types** | N/A (`WEB_ONLY` — zero `@evra-ui/core` runtime export; lives directly in `@evra-ui/react`) | `KbdProps` extending `ComponentPropsWithoutRef<'kbd'>` (`size`, `variant`, `className`, `children`) | `N/A (WEB_ONLY)` — zero `@evra-ui/native` or `react-native` props or exports |
| **State Model** | None (pure presentational `<kbd>` wrapper) | Fully eligible for `@evra-ui/react/server` (zero client directive, zero DOM APIs) | `N/A (WEB_ONLY)` |
| **Interaction** | Non-interactive inline display badge | Zero pointer/keyboard interaction; communicates shortcut bindings to visual & assistive users | `N/A (WEB_ONLY)` — excluded per `EVRA-DOC-151` & `EVRA-DOC-373` |
| **Accessibility** | Semantic HTML `<kbd>` element strictly preserved | Readable monospace key labels with `>= 4.5:1` foreground/background contrast (`A11Y-002`); supports `abbr` / expanded aria hints when glyphs (`⌘`) are rendered | `N/A (WEB_ONLY)` |
| **Styling** | Semantic token roles (`@evra-ui/tokens`, `@evra-ui/theme`) | CSS Modules (`@layer evra`) + `--evra-kbd-*` vars | `N/A (WEB_ONLY)` — no `StyleSheet` entries generated |
| **Testing** | Vitest pure contract + StrictMode invariant checks | Vitest + RTL + `vitest-axe` + Playwright SSR/WCAG | `N/A (WEB_ONLY)` — assert `0` imports from `react-native` or DOM leak into native barrels |

---

## 4. Public API

* **Export Names:** Named `Kbd` (`@evra-ui/react/kbd`), compound members: None (single component surface); RSC entry: Stateless React Server Component compatible (`@evra-ui/react/server` export supported).
* **Required vs. Optional Props & `@default` Contracts:**

| Prop | Owner (`Shared`/`Web`/`Native`) | Type | Required | Default | Description |
|---|---|---|---|---|---|
| `size` | `Web` | `'sm' \| 'md'` | `No` | `'sm'` | Keycap badge padding and monospace font size (`sm` fits menus/command palettes; `md` fits documentation) |
| `variant` | `Web` | `'raised' \| 'flat'` | `No` | `'raised'` | `raised` renders subtle bottom key bevel border; `flat` renders flush bordered chip |
| `className` | `Web` | `string` | `No` | `-` | Consumer CSS class merged inside `@layer evra` specificity |
| `children` | `Web` | `React.ReactNode` | `Yes` | `-` | Key symbol or text label (e.g., `⌘K`, `Esc`, `Shift`) |

* **Children Contract:** Accepts inline text/glyph `React.ReactNode` rendered cleanly inside HTML `<kbd>`; nested key combinations use sibling `<Kbd>` elements separated by inline `+` or space.
* **Ref Forwarding Behavior (`CBR-009`–`010`):** Web forwards `ref` to Underlying HTML `<kbd>` (`HTMLElement`); Native: `N/A (WEB_ONLY)`.
* **Polymorphism & Generics (`ADR-007`, `CBR-011`, `CBR-016`):** None — fixed semantic `<kbd>` element preserving browser assistive technology behavior (`ADR-007`).
* **Prohibited / Deprecated API Patterns:** Strictly prohibits unstandardized `sx` styling prop (`ADR-007`), component-prefixed props (`kbdSize`), Web `onPress` aliases, and pre-v1 retired names (`None`).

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

---

## 5. Events and Callbacks

| Callback | Platform Scope | Signature & Payload | Invocation Conditions & Ordering | Cancellation / Suppression (`FR-010`) |
|---|---|---|---|---|
| `None` | `Web` | `-` | Static non-interactive `<kbd>` tag has zero custom callbacks (`N/A` for `FR-010`). | N/A |

---

## 6. State and Behavior

* **Internal State:** None — purely stateless HTML `<kbd>` render.
* **External (Controlled) State:** None.
* **Controlled vs. Uncontrolled Transitions & Mode-Switch Dev Guard (`FR-007`–`008`, `CBR-003`, `CBR-006`):**

| Current State | Event / Prop Condition | Next State | Callback / Side Effect |
|---|---|---|---|
| `Static Render` | `size` or `variant` prop updated | `Re-styled <kbd>` | Swaps CSS class modifiers cleanly |

* **Matrix of Special Component States:**
  * `Initial`: Defaults to `size='sm'`, `variant='raised'`, tabular monospace font.
  * `Disabled`: inherits visual muted state gracefully inside disabled `Menu` items (`data-disabled`).
  * `Read-Only`: N/A (non-editable display element).
  * `Loading`: N/A.
  * `Error / Invalid`: Unknown `size`/`variant` coerces safely to `'sm'`/`'raised'` with dev warning.
  * `Empty / Edge Cases`: Explicitly marked `N/A (WEB_ONLY)` across Native barrels; any attempt to import from `@evra-ui/native` is excluded by package export maps.

---

## 7. Interaction Contract

### Web Interaction
* **Pointer:** Non-interactive inline text element (`pointer-events: none` optional when used inside clickable `MenuItem` hints).
* **Keyboard:** Non-focusable (`N/A`); renders visual shortcut cue only.
* **Focus & Focus Management:** Does not accept keyboard focus.
* **Browser Requirements:** 100% SSR/RSC safe with zero `window`/`document` usage (`PLR-004`).

### Native Interaction
* **Touch & Press:** `N/A (WEB_ONLY)` — browser/DOM-specific surface with no React Native target (`EVRA-DOC-151`, `EVRA-DOC-373`).
* **Native Focus & Keyboard/Switch:** `N/A (WEB_ONLY)`.
* **Gestures & Hardware Keys:** `N/A (WEB_ONLY)`.
* **Platform Differences (`CBR-015`):** Strictly limited to Web/DOM (`@evra-ui/react`); excluded from `@evra-ui/native` barrel and `@evra-ui/core` shared runtime exports.

---

## 8. Accessibility

* **Target Standard (`DEC-P1-001`):** Web `WCAG 2.2 Level AA` + `WAI-ARIA 1.2 APG` | Native `React Native Accessibility API` (VoiceOver iOS + TalkBack Android). *(EVRA UI supplies accessible component defaults; final application conformance remains consumer-verified.)*

| Accessibility Dimension | Web Specification | Native Specification |
|---|---|---|
| **Semantic Role & Attributes** | Native semantic HTML `<kbd>` element | N/A (WEB_ONLY) |
| **Accessible Name & Description** | Text glyph children; recommends explicit `aria-label` when symbol glyphs like `⌘` or `⌥` require spoken clarification (`FR-036`) | N/A (WEB_ONLY) |
| **State & Value** | Static semantic markup | N/A (WEB_ONLY) |
| **Keyboard, Focus Order & Visibility** | Non-focusable inline hint | N/A (WEB_ONLY) |
| **Target Geometry** | N/A (non-interactive element) | N/A (WEB_ONLY) |
| **Screen Reader & Live Updates** | Static hint; never announces unsolicited updates | N/A (WEB_ONLY) |
| **Motion, Contrast & Scaling** | Zero motion transitions | N/A (WEB_ONLY) |

---

## 9. Styling and Theming

* **Layer 1 & 2 Design Token Dependencies (`@evra-ui/tokens` `ADR-006`):** `font.family.mono`, `color.surface.subtle`, `color.border.strong`, `color.fg.muted`, `radius.xs`.
* **Layer 3 Component CSS Variables (Web `@evra-ui/react`):** `--evra-kbd-bg`, `--evra-kbd-fg`, `--evra-kbd-border`, `--evra-kbd-shadow-edge` inside `@layer evra`.
* **Theme Modes (`light` / `dark` / `system`, `ADR-005`):** Semantic light/dark token pairs validated by `@evra-ui/theme` `calculateContrastRatio` (`>= 4.5:1` text, `>= 3:1` UI borders/focus rings) synchronized with pre-hydration SSR attribute resolution.
* **Variants, Sizes, Density & Slots:** `2` variants (`raised`, `flat`) x `2` sizes (`sm`, `md`). Zero Native variants (`N/A (WEB_ONLY)`).
* **Style Customization API:** `className` + `--evra-kbd-*` CSS custom properties inside `@layer evra` CSS Modules (Web); Native customization is `N/A (WEB_ONLY)`.
* **Native `StyleSheet` Responsibilities (`ADR-005`):** `N/A (WEB_ONLY)` — zero `StyleSheet.create` objects or `themeCacheKey` entries.

---

## 10. Composition

* **Parent / Child & Compound Sub-Components:**
  * None — standalone primitive accepting `children` / named slots without compound context split.
* **Named Slots:** Single default inline `children` slot.
* **Provider & Infrastructure Dependencies:** [`EVRA-COMP-008` (`InlineCode`)](../01-foundation/EVRA-COMP-008-inline-code.md)
* **Composition Restrictions (`EVRA-DOC-043`):** Strictly downward DAG composition; circular nesting with peer containers is disallowed and detached subparts throw contextual development errors (`CBR-012`).

---

## 11. Validation and Error Handling

* **Input / Prop Validation & Dev Warnings (`DXR-008`, `NFR-026`):** Warns in development if unknown `variant` or `size` is passed.
* **Invalid Values & Boundary Conditions:** Preserves `white-space: nowrap` so multi-character shortcuts (`Shift+Tab`) do not awkwardly wrap mid-keycap.
* **SSR / Failure Recovery Boundaries:** Zero module-scope `window`, `document`, or `matchMedia` dereferences during SSR (`PLR-004`–`006`); compatible with parent `EVRA-COMP-150` (`ErrorBoundary`) isolation.

---

## 12. Performance

* **Rendering & Re-Render Behavior:** Stateless React Server Component compatible (`@evra-ui/react/server` export supported); avoid unnecessary closure churn inside hot render paths and preserve stable prop references.
* **Large-Data / Virtualization / Lazy Loading:** Negligible static HTML inline element.
* **Bundle & Native Impact:** Tree-shakeable ESM/CJS subpath bundle `@evra-ui/react/kbd`; quantitative bundle/render targets remain `TARGET_PENDING` per `DEC-P1-002`.

---

## 13. Testing Strategy (`EVRA-ADR-010`)

* **Pure Unit & State Tests (`Vitest` Node):** Verify `size`/`variant` class mapping and zero non-Web runtime assumptions.
* **Web Component & Interaction Tests (`Vitest + RTL`):** Verify `<kbd>` semantic tag renders with `vitest-axe` zero violations, forwards `ref`, and compiles cleanly from `@evra-ui/react/server`.
* **Web Accessibility Tests (`vitest-axe` + `Playwright`):** Zero critical/serious `vitest-axe` violations, WCAG `2.2 AA` keyboard focus order, `2.4.11` focus-not-obscured check, and `2.5.8` bounding-box check (`>= 24x24` CSS px or spacing).
* **Native Tests (`Jest + RNTL + Expo Metro`):** `N/A (WEB_ONLY)` — CI validates zero accidental `@evra-ui/native` re-export or `react-native` import via bundle check.
* **Type-Level Tests (`tsc --skipLibCheck: false` + `attw`):** Strict verification of exported TS interfaces, `.d.mts`/`.d.cts` dual-format parity, ref types, and exclusion of `sx` / Web-only handlers on Native.
* **Visual / SSR / Consumer Tests (`apps/nextjs-demo`):** SSR markup matches client hydration with zero flash-of-unstyled-theme (`ThemeInitScript`) and consistent theme switching.

---

## 14. Measurable Acceptance Criteria

| Criterion Domain | Verifiable Pass Condition | Verification Method |
|---|---|---|
| **Public API & Types** | `Kbd` compiles cleanly with zero `any` leaks and accurate defaults in both `.d.mts` and `.d.cts` outputs | `tsc --noEmit` + `attw` + `Vitest` |
| **Behavior & State** | State transitions, `FR-010` disabled/loading suppression, and controlled/uncontrolled parity pass 100% | `Vitest` + `RTL` |
| **Accessibility** | Zero critical/serious `vitest-axe` findings, complete keyboard path, and SC `2.4.11`/`2.5.8` compliance | `vitest-axe` + `Playwright` + manual audit |
| **Web & Next.js Compatibility** | Renders identically under Next.js SSR + client hydration with zero mismatch warnings | `apps/nextjs-demo` + Playwright |
| **Native & Expo Compatibility** | `N/A (WEB_ONLY)` *(exclusion verified)* | `attw` + native barrel grep |
| **Styling & Theming** | Light/dark theme swaps update `--evra-kbd-*` / `StyleSheet` tokens deterministically while passing contrast checks | Token contrast tests + snapshots |
| **Testing & Documentation** | Exported props match `apps/docs` AST extraction (`docs:validate`) with runnable snippets | `docs:validate` CI gate |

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
