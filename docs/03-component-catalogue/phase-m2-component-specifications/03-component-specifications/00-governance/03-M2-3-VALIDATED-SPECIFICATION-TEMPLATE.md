# Phase 04 M2.3 — Validated Component Specification Template

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-389` |
| **Title** | Phase 04 M2.3 — Validated Component Specification Template |
| **Version** | `1.1.0` *(Deep-Engineering Subsection Model Added)* |
| **Status** | `READY_FOR_REVIEW` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Component API Architect & Design System Architect |
| **Reviewer** | `Ezhil` *(Maintainer Review Gate)* |
| **Scope** | Operational M2.3 deep-engineering markdown skeleton preserving all `15` mandatory sections of `EVRA-DOC-148` (`v1.1.0`) while requiring full Sections `8.1`–`8.18` engineering subsections across all `155` EVRA UI specifications (`v0.2.0`). |
| **Purpose** | Provide an unambiguous, machine-auditable 15-section template eliminating structural drift between pilot specs and batch specs. |
| **Source References** | [02-COMPONENT-SPECIFICATION-TEMPLATE.md](../../01-governance/02-COMPONENT-SPECIFICATION-TEMPLATE.md) (`EVRA-DOC-148` `v1.1.0`), [06-SPECIFICATION-ACCEPTANCE-CHECKLIST.md](../../01-governance/06-SPECIFICATION-ACCEPTANCE-CHECKLIST.md) (`EVRA-DOC-152`) |
| **Related Documents** | [01-M2-3-SPECIFICATION-GOVERNANCE-OVERVIEW.md](./01-M2-3-SPECIFICATION-GOVERNANCE-OVERVIEW.md), [04-M2-3-DIRECTORY-AND-NAMING-STANDARD.md](./04-M2-3-DIRECTORY-AND-NAMING-STANDARD.md) |

---

## 1. Template Verification Against `EVRA-DOC-148` (`v1.1.0`)

Every individual specification (`EVRA-COMP-001`–`155`) preserves all `15` mandatory top-level headings (`M2-GATE-02`) and enhances them with deep engineering subsections (`v0.2.0`):
1. Top `# EVRA-COMP-<NNN>: <ComponentName>` title + **Document Governance Metadata** table (`EVRA-DOC-395`–`549`, `Version: 0.2.0`, `Status: READY_FOR_REVIEW`, Change History `0.1.0` -> `0.2.0`).
2. **`## 1.` Identity + `Complexity Tier` (`C1`–`C5`)** + boundary links.
3. **`## 2.` Architectural Intent**: Problem Solved, Responsibilities vs Explicit Non-Responsibilities, Design Philosophy, Intended Consumers & Use Cases.
4. **`## 3.` Architecture, Platform & Next.js Boundary**: Tier rationale, Platform rationale, 3-way table (`Shared | Web | Native`), SSR/Hydration/Serialization contract, `WEB_PRIMARY_NATIVE_ADAPTED` delta table where applicable.
5. **`## 4.` Complete Public API**: Export list (including parent-prefixed + dot subparts), `10`-column Prop Governance Table (`Prop`, `Owner`, `Type`, `Required`, `Default`, `Purpose`, `Behavior`, `Constraints`, `A11y Impact`, `Stability`), Syntactically Valid TypeScript Contracts (`<TData>`/`<TItem>` declared, all helper & compound subpart interfaces included), Children/Ref/Polymorphism rationale, **Runnable TS Examples (Minimal, Controlled, Next.js SSR/`'use client'`, React Native where applicable)**.
6. **`## 5.` Events & Callbacks**: Signature, Platform Scope, Ordering, Programmatic trigger rules, Cancellation/Async safety, `FR-010` suppression.
7. **`## 6.` Behavioral Contract & State Model**: State machine transition table, Controlled vs Uncontrolled (`CBR-003`) full contract (`value`/`defaultValue` mutation rules, mode-switch dev guard, reset & cleanup), tailored Special States matrix.
8. **`## 7.` Interaction Contract**: Detailed Web (Pointer, Keyboard, Focus, SSR/Browser) + Detailed Native (Touch, VoiceOver/TalkBack, iOS/Android deltas, `CBR-015` contrasts) or strict `N/A (WEB_ONLY)`.
9. **`## 8.` Accessibility Engineering**: Required vs Recommended vs Platform-Specific vs Known Limitations + Verification Method + 7-row ARIA/RN matrix.
10. **`## 9.` Design Tokens & Visual Configuration**: Token dependencies, Layer 3 CSS vars, Variant/Size/Density impact tables (strictly matching component's real props!), Native `StyleSheet` + `themeCacheKey` caching.
11. **`## 10.` Composition, Overlay Layering & Form Integration**: Compound context hierarchy, detached errors (`CBR-012`), `Portal`/`FocusScope`/`ScrollLock` stack behavior, HTML `<form>`/`FormField` wiring.
12. **`## 11.` Validation, Error Handling & Component-Specific Edge Cases**: Tailored 8+ component-specific edge cases (no generic filler), dev warnings (`DXR-008`), SSR boundaries.
13. **`## 12.` Data Structures, Algorithms & Performance**: Complexity / virtualization / memoization contracts (`C4`/`C5` deep algorithms where applicable; `NFR-002 TARGET_PENDING`).
14. **`## 13.` Testing Strategy & Verification Matrix**: Unit, `tsc`/`attw` type tests, RTL, `vitest-axe`, Playwright `2.4.11`/`2.5.8`, RNTL/Expo, SSR hydration.
15. **`## 14.` API Quality Self-Review & Acceptance Criteria**: `PROPOSED` API refinements + measurable acceptance table.
16. **`## 15.` Requirement Traceability (`EVRA-DOC-027`)**: Exact Phase 01 IDs + verbatim titles + immutable statuses (`165`/`20`/`1`).

---

## 2. Canonical M2.3 Component Specification Skeleton

````markdown
# EVRA-COMP-<NNN>: <ComponentName>

## Document Governance Metadata

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-<394+N>` |
| **Title** | Component Specification: `<ComponentName>` (`EVRA-COMP-<NNN>`) |
| **Version** | `0.1.0` |
| **Status** | `READY_FOR_REVIEW` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | `<Domain Owner Role>` |
| **Reviewer** | `Ezhil` *(Maintainer Review Gate)* |
| **Purpose** | Formal cross-platform engineering contract, API surface, state model, accessibility guarantee, styling token contract, and verification gates for `<ComponentName>`. |
| **Scope** | Specification only for `EVRA-COMP-<NNN>` (`<PackageOwner>`) under frozen baseline `EVRA-DOC-368`; excludes implementation source and runtime code. |
| **Related Documents** | [00-COMPONENT-SPECIFICATION-INDEX.md](../00-COMPONENT-SPECIFICATION-INDEX.md), [04-M2-2-5-FINAL-CANONICAL-COMPONENT-REGISTRY.md](../../02-component-inventory/05-frozen-inventory-baseline/04-M2-2-5-FINAL-CANONICAL-COMPONENT-REGISTRY.md) |

---

## 1. Component Identity

| Field | Value |
|---|---|
| **Component ID** | `EVRA-COMP-<NNN>` |
| **Canonical Name** | `<ComponentName>` |
| **Subpath / Directory Slug** | `<slug>` |
| **Component Status** | `READY_FOR_REVIEW` *(Frozen Inventory Baseline `FROZEN_V1`; awaiting Maintainer spec approval)* |
| **Category** | `<CAT-NNN>` — `<CategoryName>` |
| **Domain** | `<DomainNumber> <DomainName>` |
| **Provenance** | `<SOURCE_DERIVED / PROPOSED with exact EVRA-DOC-368 ref>` |
| **Architecture Classification (`ADR-003`)** | `<STYLED_ONLY / STYLED_WITH_BASIC_BEHAVIOR / HEADLESS_AND_STYLED>` |
| **Platform Coverage (`DOC-151`)** | `<SHARED_CONTRACT_WEB_NATIVE / WEB_PRIMARY_NATIVE_ADAPTED / WEB_ONLY>` |
| **Canonical Package Owner (`ADR-001`)** | `<@evra-ui/* exact owners>` |
| **Subpath Export Eligibility** | `<@evra-ui/react/<slug> / ./server status / @evra-ui/native/<slug> or N/A (WEB_ONLY)>` |
| **Related Components & Dependencies** | `<EVRA-COMP-NNN links or None>` |
| **Absorbed Aliases (`EVRA-DOC-369`)** | `<Comma list or None>` |
| **Retired Pre-v1 Synonyms (`EVRA-DOC-369`)** | `<Comma list (0 v1 runtime shims) or None>` |
| **Owned Compound Subcomponents (`EVRA-DOC-370`)** | `<Parent.Subpart list or None>` |
| **Authoring Priority Proposal (`DEC-P3-M1-003`)** | `<PROPOSED Wave / NOT_ASSIGNED>` |

---

## 2. Purpose and Responsibility

### Primary Purpose
<Concise architectural summary of problem solved and responsibility boundary.>

### Architectural Boundaries & Invariants
* <Exact what it owns vs delegates.>
* <Explicit exclusions & anti-scope statements.>

---

## 3. Architecture and Platform Classification (`ADR-003` & `DOC-151`)

### Classification Rationale
<Justification of `STYLED_ONLY` / `STYLED_WITH_BASIC_BEHAVIOR` / `HEADLESS_AND_STYLED` and `SHARED_CONTRACT_WEB_NATIVE` / `WEB_PRIMARY_NATIVE_ADAPTED` / `WEB_ONLY`.>

### Three-Way Cross-Platform Separation (`Shared | Web | Native`)

| Layer Dimension | Shared (`@evra-ui/core` / `@evra-ui/tokens` / `@evra-ui/theme`) | Web (`@evra-ui/react` / `@evra-ui/headless-web`) | Native (`@evra-ui/native` / `N/A (WEB_ONLY)`) |
|---|---|---|---|
| **Contracts & Types** | `<Shared props interface & unions>` | `<Web DOM extension & HTML props>` | `<RN View/Text/Pressable extension or N/A>` |
| **State Model** | `<Pure state/hook or None>` | `<DOM state / RSC eligibility>` | `<Native responder / Modal state or N/A>` |
| **Interaction** | `<Abstract state rules>` | `<Keyboard/pointer/FocusScope/Portal>` | `<Pressable/hitSlop/onRequestClose or N/A>` |
| **Accessibility** | `<Intent & contrast token pairs>` | `<WCAG 2.2 AA / WAI-ARIA role/attrs>` | `<accessibilityRole/State/Label or N/A>` |
| **Styling** | `<Layer 1-2 semantic token keys>` | `<CSS Modules + --evra-<slug>-* + @layer evra>` | `<Static StyleSheet + 14-case themeCacheKey or N/A>` |
| **Testing** | `<Pure Node / StrictMode suite>` | `<Vitest + RTL + vitest-axe + Playwright>` | `<Jest + RNTL + Expo Metro or N/A>` |

---

## 4. Public API

* **Export Names:** `<Exact PascalCase exports, subparts, ./server export flag>`
* **Required vs. Optional Props & `@default` Contracts:**

| Prop | Owner (`Shared`/`Web`/`Native`) | Type | Required | Default | Description |
|---|---|---|---|---|---|
| `<prop>` | `<Owner>` | `<TS Type>` | `<Yes/No>` | `<@default or ->` | `<Contract meaning>` |

* **Children Contract:** `<Exact ReactNode rules + RN text-inside-<Text> invariant>`
* **Ref Forwarding Behavior (`CBR-009`–`010`):** `<Web element ref + RN View/Text/TextInput ref or N/A>`
* **Polymorphism & Generics (`ADR-007`, `CBR-011`, `CBR-016`):** `<None / asChild / bounded element union / generic <T>>`
* **Prohibited / Deprecated API Patterns:** Strictly prohibits `sx` runtime styling prop (`ADR-007`), component-prefixed duplicate props (`<slug>Size`), and universal Web `onPress`.

```ts
// Illustrative TypeScript Contract — Documentation Only (NOT Production Implementation)
// Cleanly separates Shared props, Web props, and Native props (or Web-only notice for WEB_ONLY).
```

---

## 5. Events and Callbacks

| Callback | Platform Scope | Signature & Payload | Invocation Conditions & Ordering | Cancellation / Suppression (`FR-010`) |
|---|---|---|---|---|
| `<callback>` | `<Shared/Web/Native>` | `<Signature>` | `<Exact ordering>` | `<Disabled/loading suppression rules>` |

---

## 6. State and Behavior

* **Internal State:** `<Uncontrolled / transient visual state>`
* **External (Controlled) State:** `<Controlled precedence + useControllableState zero mirror drift>`
* **Controlled vs. Uncontrolled Transitions & Mode-Switch Dev Guard (`FR-007`–`008`, `CBR-003`, `CBR-006`):**

| Current State | Event / Prop Condition | Next State | Callback / Side Effect |
|---|---|---|---|
| `<State>` | `<Condition>` | `<Next>` | `<Effect>` |

* **Matrix of Special Component States:** `Initial`, `Disabled`, `Read-Only`, `Loading`, `Error / Invalid`, `Empty`, **Edge Cases & Multi-Instance Synchronization**.

---

## 7. Interaction Contract

### Web Interaction
* **Pointer:** `<Exact pointer rules>`
* **Keyboard:** `<Exact key bindings>`
* **Focus & Focus Management:** `<:focus-visible, FocusScope, roving tabindex, SC 2.4.11>`
* **Browser Requirements:** `<SSR hydration PLR-004/006 & sticky chrome rules>`

### Native Interaction
* **Touch & Press:** `<Pressable / hitSlop or N/A (WEB_ONLY)>`
* **Native Focus & Keyboard/Switch:** `<VoiceOver / TalkBack focus order or N/A>`
* **Gestures & Hardware Keys:** `<Android back / swipe or N/A>`
* **Platform Differences (`CBR-015`):** `<Explicit contrast table/bullets>`

---

## 8. Accessibility

* **Target Standard (`DEC-P1-001`):** Web `WCAG 2.2 Level AA` + `WAI-ARIA 1.2 APG` | Native `React Native Accessibility API` *(EVRA UI provides accessible component defaults; final application conformance remains consumer-verified).*

| Accessibility Dimension | Web Specification | Native Specification |
|---|---|---|
| **Semantic Role & Attributes** | `<Web tag/role>` | `<accessibilityRole or N/A (WEB_ONLY)>` |
| **Accessible Name & Description** | `<Children / aria-label / FR-036>` | `<accessibilityLabel / Hint or N/A>` |
| **State & Value** | `<aria-*>` | `<accessibilityState / Value or N/A>` |
| **Keyboard, Focus Order & Visibility** | `<Tab / 2.4.11 / >= 3:1 focus ring>` | `<accessibilityViewIsModal / hitSlop or N/A>` |
| **Target Geometry** | `<SC 2.5.8 >= 24x24px / 24px spacing>` | `<A11Y-016 >= 44x44pt iOS / 48x48dp Android or N/A>` |
| **Screen Reader & Live Updates** | `<aria-live>` | `<AccessibilityInfo or N/A>` |
| **Motion, Contrast & Scaling** | `<prefers-reduced-motion; >= 4.5:1 / 3:1>` | `<allowFontScaling preserved A11Y-018 or N/A>` |

---

## 9. Styling and Theming

* **Layer 1 & 2 Design Token Dependencies (`@evra-ui/tokens` `ADR-006`):** `<Exact semantic token roles>`
* **Layer 3 Component CSS Variables (Web `@evra-ui/react`):** `<--evra-<slug>-* custom properties wrapped inside @layer evra CSS Modules>`
* **Theme Modes (`light` / `dark` / `system`, `ADR-005`):** `<Deterministic light/dark parity + SSR root attribute>`
* **Variants, Sizes, Density & Slots:** `<Exact variant/size/slot matrix>`
* **Style Customization API:** `className` + `--evra-<slug>-*` CSS vars (Web); `<style prop + ThemeProvider tokens (Native) or N/A (WEB_ONLY)>`.
* **Native `StyleSheet` Responsibilities (`ADR-005`):** `<Static StyleSheet.create + 14-case canonical themeCacheKey LRU cache or N/A (WEB_ONLY)>`.

---

## 10. Composition

* **Parent / Child & Compound Sub-Components:** `<Root / Parts or None; context fail-fast rule CBR-012>`
* **Named Slots:** `<Named slots or None>`
* **Provider & Infrastructure Dependencies:** `<EVRA-COMP-133 ThemeProvider, 137 Portal, 140 FocusScope, 148 Positioner, etc.>`
* **Composition Restrictions (`EVRA-DOC-043`):** `<Acyclic parent/child constraints>`

---

## 11. Validation and Error Handling

* **Input / Prop Validation & Dev Warnings (`DXR-008`, `NFR-026`):** `<Exact dev-mode warnings & fail-fast errors>`
* **Invalid Values & Boundary Conditions:** `<Clamping, defaults, extreme font scaling>`
* **SSR / Failure Recovery Boundaries:** `<Zero module-scope window/document reads>`

---

## 12. Performance

* **Rendering & Re-Render Behavior:** `<@evra-ui/react/server RSC eligibility vs 'use client' boundary>`
* **Large-Data / Virtualization / Lazy Loading:** `<Virtualization/memoization rules or N/A>`
* **Bundle & Native Impact:** `<Tree-shakeable ESM/CJS subpath + Native StyleSheet LRU cache stability; NFR-002 TARGET_PENDING>`

---

## 13. Testing Strategy (`EVRA-ADR-010`)

* **Pure Unit & State Tests (`Vitest` Node):** `<Shared logic, StrictMode NFR-003>`
* **Web Component & Interaction Tests (`Vitest + RTL`):** `<Render, events, keyboard, ref forwarding>`
* **Web Accessibility Tests (`vitest-axe` + `Playwright`):** `<Zero critical/serious axe violations, 2.4.11, 2.5.8>`
* **Native Tests (`Jest + RNTL + Expo Metro`):** `<Native checks or N/A (WEB_ONLY) + zero-RN-leak assertion>`
* **Type-Level Tests (`tsc --skipLibCheck: false` + `attw`):** `<Generic inference, Ref types, .d.mts/.d.cts parity>`
* **Visual / SSR / Consumer Tests (`apps/nextjs-demo`, `apps/expo-demo`):** `<SSR hydration parity & theme checks>`

---

## 14. Measurable Acceptance Criteria

| Criterion Domain | Verifiable Pass Condition | Verification Method |
|---|---|---|
| **Public API & Types** | `<Condition>` | `tsc` + `attw` + unit tests |
| **Behavior & State** | `<Condition>` | `Vitest` + `RTL` + `RNTL` |
| **Accessibility** | `<Condition>` | `vitest-axe` + `Playwright` + manual a11y audit |
| **Web & Next.js Compatibility** | `<Condition>` | `apps/nextjs-demo` + SSR Playwright check |
| **Native & Expo Compatibility** | `<Condition or N/A (WEB_ONLY)>` | `apps/expo-demo` + `RNTL` |
| **Styling & Theming** | `<Condition>` | Token contrast + theme snapshot tests |
| **Testing & Documentation** | `<Condition>` | `apps/docs` AST prop-table parity + `docs:validate` |

---

## 15. Requirement Traceability (`EVRA-DOC-027` Exact Phase 01 IDs Only)

| Phase 01 Requirement ID | Requirement Title | Status (`EVRA-DOC-035`) | Spec Satisfaction Coverage | Gaps / Open Dependencies |
|---|---|---|---|---|
| `<Exact EVRA-DOC-027 ID>` | `<Exact Verbatim Title>` | `<APPROVED / PROPOSED / DEFERRED>` | `<Specific section(s)>` | `<None / Target Pending / Maintainer approval pending>` |
````
