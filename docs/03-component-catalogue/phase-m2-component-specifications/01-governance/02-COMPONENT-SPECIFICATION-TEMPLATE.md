# EVRA UI — Authoritative Component Specification Template (`EVRA-COMP-NNN`)

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-148` |
| **Title** | EVRA UI — Authoritative Component Specification Template (`EVRA-COMP-NNN`) |
| **Version** | `1.0.0` |
| **Status** | `READY_FOR_REVIEW` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Software Architect & Specification Standards Lead |
| **Reviewer** | Maintainer (`Ezhil` — Pending M2.1 Review) |
| **Purpose** | Provide the mandatory 15-section canonical specification template (`Sections 6.1`–`6.15`) and cross-platform separation table (`Section 7`) required for every component specification in M2.3–M2.10. |
| **Scope** | All canonical `EVRA-COMP-NNN` specification documents under `03-component-specifications/<domain>/`. |
| **Related Documents** | [01-M2-1-SPECIFICATION-GOVERNANCE-OVERVIEW.md](./01-M2-1-SPECIFICATION-GOVERNANCE-OVERVIEW.md), [03-COMPONENT-IDENTITY-AND-NAMING-STANDARD.md](./03-COMPONENT-IDENTITY-AND-NAMING-STANDARD.md), [04-ARCHITECTURE-CLASSIFICATION-STANDARD.md](./04-ARCHITECTURE-CLASSIFICATION-STANDARD.md), [05-PLATFORM-COVERAGE-STANDARD.md](./05-PLATFORM-COVERAGE-STANDARD.md), [06-SPECIFICATION-ACCEPTANCE-CHECKLIST.md](./06-SPECIFICATION-ACCEPTANCE-CHECKLIST.md) |
| **Source References** | `SRC-003` Sec. 3 (`L191–238`), M2 Specification Standard (`Sec. 6` & `Sec. 7`), `EVRA-ADR-001`–`011`. |

---

## Usage Rules

1. Every canonical component specification document **must** preserve Sections `1` through `15` below (matching M2 `Sections 6.1`–`6.15`) in exact numerical order.
2. Illustrative TypeScript interfaces and usage snippets must be non-executable documentation examples conforming strictly to accepted ADRs (e.g., no `sx` prop, no Tailwind classes, no runtime CSS-in-JS, no Web `onPress`, no Native DOM attributes).
3. Phase 01 requirement IDs cited in Section `15` must come verbatim from [14-REQUIREMENTS-TRACEABILITY-MATRIX.md](../../../01-requirements/14-REQUIREMENTS-TRACEABILITY-MATRIX.md) (`186` IDs); unbacked claims or `TARGET_PENDING` metrics (`DEC-P1-002`) must be labeled transparently.

---

## Canonical Template (`EVRA-COMP-NNN`)

````markdown
# `EVRA-COMP-NNN` — <ComponentName>

## 1. Component Identity

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-XXX` |
| **Component ID** | `EVRA-COMP-NNN` |
| **Component Name** | `<PascalCaseName>` |
| **Slug** | `<kebab-case-slug>` |
| **Package / Subpath Proposal** | Shared: `@evra-ui/core` (if applicable) \| Web: `@evra-ui/react/<subpath>` (`@evra-ui/headless-web` if Tier 3) \| Native: `@evra-ui/native/<subpath>` (`@evra-ui/native/headless` if Tier 3) |
| **Canonical Category ID** | `CAT-NNN` |
| **Category Name** | `<Approved Category Name from EVRA-DOC-121>` |
| **Domain** | `<One of 8 Approved Domains>` |
| **Specification Version** | `1.0.0` |
| **Status** | `DRAFT` \| `READY_FOR_REVIEW` \| `APPROVED` \| `BLOCKED` \| `DEFERRED` |
| **Created Date** | `YYYY-MM-DD` |
| **Updated Date** | `YYYY-MM-DD` |
| **Provenance** | `SOURCE_DERIVED` \| `SOURCE_ADAPTED` \| `NEW_CANONICAL` *(with citation)* |
| **Related Components** | `<EVRA-COMP-xxx list or None>` |

---

## 2. Purpose and Responsibility

* **Purpose:** `<Concise engineering purpose>`
* **Problem Solved:** `<Specific UI/UX problem addressed>`
* **Responsibilities (In Boundary):**
  * `<Concrete responsibility 1>`
* **Non-Responsibilities (Outside Boundary):**
  * `<Explicit exclusions—business state, routing, HTTP transport, or sibling category ownership>`
* **Usage Scenarios:** `<Primary consumer scenarios>`
* **Intended Consumers:** `<Web React / Next.js RSC or Client / React Native / Expo / Headless customizers>`

---

## 3. Architecture Classification & Platform Coverage

* **ADR-003 Architecture Classification:** `STYLED_ONLY` \| `STYLED_WITH_BASIC_BEHAVIOR` \| `HEADLESS_AND_STYLED` *(Component-level assignment per `DEC-P3-M1-002`)*
* **Platform Coverage Classification:** `SHARED_CONTRACT_WEB_NATIVE` \| `WEB_PRIMARY_NATIVE_ADAPTED` \| `WEB_ONLY` \| `NATIVE_ONLY`
* **Classification Rationale:** `<Why this tier fits state, focus, keyboard, and a11y complexity>`
* **Interaction Ownership:** `<Owns simple/complex interaction or stateless visual only>`
* **Headless Behavior Justification (`DEC-P3-M1-002`):** `<Why headless hooks/primitives are exposed or intentionally omitted>`

### Shared vs. Web vs. Native Responsibility Separation

| Concern | Shared Foundation (`core` / `tokens` / `theme`) | Web (`@evra-ui/headless-web` / `@evra-ui/react`) | Native (`@evra-ui/native/headless` / `@evra-ui/native`) |
|---|---|---|---|
| **Public Contract** | `<Shared union/state interfaces>` | `<Web HTML attrs, className, onClick>` | `<Native Pressable/ViewProps, style, onPress>` |
| **State Model** | `<Pure controllable/reducer model or None>` | `<Web state binding / RSC boundary>` | `<Native state binding>` |
| **Interaction** | `<Abstract state rules>` | `<Keyboard, pointer, FocusScope, Portal>` | `<Touch/Pressable, hitSlop,Modal/onRequestClose>` |
| **Accessibility** | `<Semantic intent & contrast token refs>` | `<WCAG 2.2 AA, WAI-ARIA, SC 2.4.11/2.5.7/2.5.8>` | `<accessibilityRole/State/Label, allowFontScaling, VoiceOver/TalkBack>` |
| **Styling** | `<Layer 1–2 design tokens>` | `<CSS Modules, --evra-<comp>-* Layer 3 vars, @layer evra>` | `<React Native StyleSheet + LRU themeCacheKey>` |
| **Testing** | `<Pure Node / StrictMode unit suite>` | `<Vitest + RTL + vitest-axe + Playwright>` | `<Jest/RNTL + Expo Metro smoke>` |

---

## 4. Public API

* **Export Names:** `<Named PascalCase exports + compound sub-parts if any + ./server availability>`
* **Required vs. Optional Props & `@default` Contracts:**

| Prop | Owner (`Shared`/`Web`/`Native`) | Type | Required | Default | Description |
|---|---|---|---|---|---|
| `<prop>` | `<Scope>` | `<TS Type>` | `Yes`/`No` | `<@default or ->` | `<Meaning>` |

* **Children Contract:** `<ReactNode constraints / Text-inside-<Text> RN guard>`
* **Ref Forwarding Behavior (`CBR-009`–`010`):** `<Primary host element HTML vs RN ref>`
* **Polymorphism & Generics (`ADR-007`, `CBR-011`, `CBR-016`):** `<None / render or asChild on trigger / explicit tag union / <T> inference>`
* **Prohibited / Deprecated API Patterns:** Reject `sx` styling prop (`ADR-007`), component-prefixed duplicates (`buttonSize`), and universal Web `onPress` (`ADR-007`).

```ts
// Illustrative TypeScript Contract — Documentation Only (NOT Production Implementation)
// Show Shared contract, Web props interface, and Native props interface cleanly separated.
```

---

## 5. Events and Callbacks

| Callback | Platform Scope | Signature & Payload | Invocation Conditions & Ordering | Cancellation / Suppression (`FR-010`) |
|---|---|---|---|---|
| `<callback>` | `<Shared / Web / Native>` | `<(arg) => void>` | `<Exact trigger & ordering vs state transition>` | `<Suppressed when disabled/loading; preventDefault notes>` |

---

## 6. State and Behavior

* **Internal State:** `<Uncontrolled/transient visual states>`
* **External (Controlled) State:** `<Controlled prop precedence via useControllableState, zero internal mirror drift>`
* **Controlled vs. Uncontrolled Transitions & Mode-Switch Dev Guard (`FR-007`–`008`, `CBR-003`, `CBR-006`):**

| Current State | Event / Prop Condition | Next State | Callback / Side Effect |
|---|---|---|---|
| `<State>` | `<Condition>` | `<Next>` | `<Emission>` |

* **Matrix of Special Component States:** `Initial`, `Disabled`, `Read-Only` (N/A if non-input), `Loading` (`FR-010`), `Error / Invalid`, `Empty` (if collection/container), **Edge Cases & Multi-Instance State Synchronization**.

---

## 7. Interaction Contract

### Web Interaction
* **Pointer:** `<Hover, active, pointer-outside dismissal, no pointer-only trap>`
* **Keyboard:** `<Exact keys: Tab, Enter, Space, Escape, ArrowUp/Down/Left/Right, Home/End>`
* **Focus & Focus Management:** `<:focus-visible, FocusScope trap/restore on overlays, initial focus, roving tabIndex>`
* **Browser Requirements:** `<SSR hydration safety PLR-004/006, sticky chrome offset>`

### Native Interaction
* **Touch & Press:** `<Pressable onPress/onLongPress, hitSlop >= 44pt iOS / 48dp Android, no simulated :hover>`
* **Native Focus & Keyboard/Switch:** `<Screen-reader focus behavior; note A11Y-017 status if relevant>`
* **Gestures & Hardware Keys:** `<Android hardware back onRequestClose, swipe/step alternatives>`
* **Platform Differences (`CBR-015`):** `<Explicit table/notes contrasting Web vs Native>`

---

## 8. Accessibility

* **Target Standard (`DEC-P1-001`):** Web `WCAG 2.2 Level AA` + `WAI-ARIA 1.2 APG` | Native `React Native Accessibility API` (VoiceOver iOS + TalkBack Android). *(EVRA UI provides accessible component defaults; final application conformance remains consumer-verified.)*

| Accessibility Dimension | Web Specification | Native Specification |
|---|---|---|
| **Semantic Role & Attributes** | `<Native HTML tag / ARIA role>` | `<accessibilityRole>` |
| **Accessible Name & Description** | `<Children / aria-label / aria-describedby / dev warning FR-036>` | `<accessibilityLabel / accessibilityHint>` |
| **State & Value** | `<aria-disabled / aria-busy / aria-checked / aria-valuenow>` | `<accessibilityState / accessibilityValue>` |
| **Keyboard, Focus Order & Visibility** | `<Tab sequence, :focus-visible >= 3:1, SC 2.4.11 non-obscured>` | `<accessibilityViewIsModal (if modal), hitSlop A11Y-016>` |
| **Target Geometry** | `<SC 2.5.8 >= 24x24 CSS px or 24px spacing; SC 2.5.7 alt>` | `<hitSlop >= 44x44 pt iOS / >= 48x48 dp Android>` |
| **Screen Reader & Live Updates** | `<aria-live polite/assertive>` | `<AccessibilityInfo.announceForAccessibility / accessibilityLiveRegion>` |
| **Motion, Contrast & Scaling** | `<prefers-reduced-motion; >= 4.5:1 / 3:1 tokens; forced-colors note>` | `<AccessibilityInfo reducedMotion; allowFontScaling preserved A11Y-018>` |

---

## 9. Styling and Theming

* **Layer 1 & 2 Design Token Dependencies (`@evra-ui/tokens` `ADR-006`):** `<Exact semantic token roles used>`
* **Layer 3 Component CSS Variables (Web `@evra-ui/react`):** `<--evra-<comp>-* custom properties wrapped inside @layer evra CSS Modules>`
* **Theme Modes (`light` / `dark` / `system`, `ADR-005`):** `<Deterministic light/dark contrast pairs; SSR pre-hydration parity>`
* **Variants, Sizes, Density & Slots:** `<Exhaustive visual variant/size/slot matrix>`
* **Style Customization API:** `className` + `--evra-<comp>-*` CSS vars (Web); `style` prop + `ThemeProvider` tokens (Native) — zero runtime CSS-in-JS or `sx`.
* **Native `StyleSheet` Responsibilities (`ADR-005`):** `<Static StyleSheet.create + 14-case canonical themeCacheKey LRU cache tuple components>`

---

## 10. Composition

* **Parent / Child & Compound Sub-Components:** `<Root / Trigger / Content or N/A; implicit Context fail-fast CBR-012>`
* **Named Slots:** `<startIcon, endIcon, label, helperText, etc.>`
* **Provider & Infrastructure Dependencies:** `<ThemeProvider CAT-044, Portal CAT-045, FocusScope CAT-046, FloatingAnchor CAT-048>`
* **Composition Restrictions (`EVRA-DOC-043`):** `<Acyclic downward constraints, prohibited parent/child nesting>`

---

## 11. Validation and Error Handling

* **Input / Prop Validation & Dev Warnings (`DXR-008`, `NFR-026`):** `<Mode-switch warnings, missing accessible label warnings, out-of-context sub-component throws>`
* **Invalid Values & Boundary Conditions:** `<Clamping, fallback defaults, empty strings, extreme text scaling>`
* **SSR / Failure Recovery Boundaries:** `<Zero module-scope window/document reads; optional ErrorBoundary guidance>`

---

## 12. Performance

* **Rendering & Re-Render Behavior:** `<Stateless RSC eligibility (@evra-ui/react/server) vs 'use client' boundary; memoization notes only where justified>`
* **Large-Data / Virtualization / Lazy Loading:** `<Applicable if collection/chart/virtualized; otherwise N/A>`
* **Bundle & Native Impact:** `<Tree-shakeable ESM/CJS subpath impact; Native StyleSheet LRU cache key stability (`NFR-002` `TARGET_PENDING`)>`

---

## 13. Testing Strategy (`EVRA-ADR-010`)

* **Pure Unit & State Tests (`Vitest` Node):** `<Shared contracts, reducer transitions, edge cases, StrictMode NFR-003>`
* **Web Component & Interaction Tests (`Vitest + RTL`):** `<Render, click/keyboard sequences, disabled/loading suppression, ref forwarding>`
* **Web Accessibility Tests (`vitest-axe` + `Playwright`):** `<Zero critical/serious axe violations; SC 2.4.11 focus-not-obscured; SC 2.5.8 target bounding box; manual keyboard/screen-reader checklist>`
* **Native Tests (`Jest + RNTL + Expo Metro`):** `<onPress, accessibilityRole/State/Label, hitSlop, allowFontScaling, Android/iOS parity, zero DOM/CSS leaks>`
* **Type-Level Tests (`tsc --skipLibCheck: false` + `attw`):** `<Generic inference, strict Ref types, dual-format `.d.mts`/`.d.cts` parity>`
* **Visual / SSR / Consumer Tests (`apps/nextjs-demo`, `apps/expo-demo`):** `<SSR hydration parity & theme switching where applicable>`

---

## 14. Measurable Acceptance Criteria

| Criterion Domain | Verifiable Pass Condition | Verification Method |
|---|---|---|
| **Public API & Types** | Compiles cleanly for TypeScript and plain JS consumers under strict checks | `tsc` + type tests + build |
| **Behavior & State** | Controlled/uncontrolled modes and disabled/loading suppression match spec 100% | Unit + RTL + RNTL |
| **Accessibility** | Zero critical/serious `vitest-axe` failures; keyboard/focus/`2.4.11`/`2.5.8` & RN A11y checks pass | `vitest-axe`, `Playwright`, manual checklist |
| **Web & Next.js Compatibility** | Renders cleanly in React Web & Next.js SSR/RSC boundaries with zero hydration mismatch | `nextjs-demo` + Playwright |
| **Native & Expo Compatibility** | Bundles and renders in Expo/RN Metro with zero DOM/CSS errors and valid `StyleSheet` output | `expo-demo` + RNTL |
| **Styling & Theming** | Reflects `light`/`dark` & custom `ThemeProvider` tokens via CSS Vars / RN `StyleSheet` | Token & theme snapshot tests |
| **Testing & Documentation** | Meets `apps/docs` AST prop-table parity + runnable Web/Native snippet typecheck | `docs:validate` CI gate |

---

## 15. Requirement Traceability (`EVRA-DOC-027` Exact Phase 01 IDs Only)

| Phase 01 Requirement ID | Requirement Title | Status (`EVRA-DOC-035`) | Spec Satisfaction Coverage | Gaps / Open Dependencies |
|---|---|---|---|---|
| `<Exact ID e.g. FR-001>` | `<Exact Title>` | `<APPROVED / PROPOSED / DEFERRED>` | `<Section(s) in this spec>` | `<None / Target Pending>` |
````
