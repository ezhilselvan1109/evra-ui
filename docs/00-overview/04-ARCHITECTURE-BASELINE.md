# Architecture Baseline

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-005` |
| **Title** | Architecture Baseline |
| **Version** | `1.2.1` |
| **Status** | `APPROVED` |
| **Approved Date** | `2026-12-16` |
| **Approved By** | Maintainer (`MANUAL` approval) |
| **Created Date** | `2026-12-16` |
| **Updated Date** | `2026-12-16` |
| **Purpose** | Document EVRA UI's approved baseline architectural decisions, shared vs. platform-specific responsibilities, 3-tier component classification, dependency direction invariants, decision rationales, source reconciliation summary, and reference research strategy. |
| **Scope** | Conceptual and baseline architecture only. Detailed workspace package names, public export surfaces, source directory layouts, and implementation ADRs are intentionally deferred to Phase 02 (`docs/02-architecture/`). |
| **Related Documents** | [00-PROJECT-OVERVIEW.md](./00-PROJECT-OVERVIEW.md), [03-SOURCE-INPUT-REGISTER.md](./03-SOURCE-INPUT-REGISTER.md), [05-ASSUMPTIONS-AND-CONSTRAINTS.md](./05-ASSUMPTIONS-AND-CONSTRAINTS.md), [06-GLOSSARY.md](./06-GLOSSARY.md), [08-PROJECT-BOUNDARIES.md](./08-PROJECT-BOUNDARIES.md), [PHASE-00-REVIEW-REPORT.md](./PHASE-00-REVIEW-REPORT.md), [50-CATEGORY-TAXONOMY-VALIDATION.md](./50-CATEGORY-TAXONOMY-VALIDATION.md) |

---

## 1. Architectural Baseline Summary

The following baseline decisions are **`APPROVED`** from `SRC-001` and `SRC-008` and govern all downstream engineering phases unless superseded by an approved Architecture Decision Record (`EVRA-ADR-xxx`):

| Architectural Area | Approved Decision | Classification |
|---|---|---|
| **Implementation Language** | TypeScript (supporting JS & TS consumers) | `APPROVED` |
| **Repository Architecture** | Monorepo (`pnpm` workspaces + `Turborepo`) | `APPROVED` |
| **Web Stack** | React with Next.js compatibility | `APPROVED` |
| **Native Stack** | React Native with Expo compatibility | `APPROVED` |
| **Web Styling** | CSS Modules + CSS Variables | `APPROVED` |
| **Native Styling** | React Native `StyleSheet` | `APPROVED` |
| **Component Architecture** | Hybrid: Headless + Styled (selective per-component classification) | `APPROVED` |
| **Design Architecture** | Shared design tokens and theme contracts | `APPROVED` |
| **Cross-Platform Rule** | Share contracts, tokens, theme schemas, and genuinely platform-independent state/logic; keep platform-specific interaction adapters, accessibility wiring, and component rendering separate per runtime | `APPROVED` |

> **Scope Guardrail:** Detailed workspace package names, public export maps, build tool details, and source-code directory structures have **not** been finalized in Phase 00 and remain **`DEFERRED`** to Phase 02 ADRs.

---

## 2. Core Architectural Views (Mermaid Diagrams)

### 2.1 System Context Diagram

Shows how EVRA UI fits between specifications/maintainers and consuming web and native applications:

```mermaid
flowchart TB
    AUTH["Design System Maintainers and Contributors"]
    SPEC["EVRA UI Specifications and Governance Docs"]
    EVRA["EVRA UI Ecosystem (Shared Foundations + Platform Implementations)"]

    WEBAPP["React and Next.js Consumer Applications"]
    NATAPP["React Native and Expo Consumer Applications"]
    JSDEV["JavaScript Consumers"]
    TSDEV["TypeScript Consumers"]

    AUTH --> SPEC
    SPEC --> EVRA
    EVRA --> WEBAPP
    EVRA --> NATAPP
    WEBAPP --> JSDEV
    WEBAPP --> TSDEV
    NATAPP --> JSDEV
    NATAPP --> TSDEV
```

### 2.2 High-Level Component Ecosystem Diagram

Illustrates how shared foundations and genuinely platform-independent behavioral capabilities feed into platform-specific adapters and components (classified individually as `STYLED_ONLY`, `STYLED_WITH_BASIC_BEHAVIOR`, or `HEADLESS_AND_STYLED`):

```mermaid
flowchart TB
    FOUND["Shared Foundations (Contracts, Public Types, Design Tokens, Theme Schemas, Pure Utilities)"]
    BEHAVIOR["Shared Behavioral Capabilities (Platform-Independent State Models and Algorithms)"]

    subgraph WEB["Web Platform Layer"]
        W_ADAPT["Web Interaction and A11y Adapters (DOM Focus, Keyboard, Pointer, WAI-ARIA)"]
        W_STYLE["Web Styling (CSS Modules and CSS Variables)"]
        W_COMP["Web Components (Styled-Only, Basic Behavior, or Headless + Styled)"]
        W_ADAPT --> W_COMP
        W_STYLE --> W_COMP
    end

    subgraph NATIVE["Native Platform Layer"]
        N_ADAPT["Native Interaction and A11y Adapters (Touch, Press, Native Focus, RN A11y Props)"]
        N_STYLE["Native Styling (React Native StyleSheet and Theme Resolver)"]
        N_COMP["Native Components (Styled-Only, Basic Behavior, or Headless + Styled)"]
        N_ADAPT --> N_COMP
        N_STYLE --> N_COMP
    end

    FOUND --> BEHAVIOR
    FOUND --> W_STYLE
    FOUND --> N_STYLE
    FOUND --> W_COMP
    FOUND --> N_COMP
    BEHAVIOR --> W_ADAPT
    BEHAVIOR --> N_ADAPT
```

### 2.3 Platform Separation Diagram

Demonstrates strict isolation between web runtime artifacts and native runtime artifacts while separating shared state models from platform-specific interaction behavior:

```mermaid
flowchart LR
    SHARED["Shared Foundation and Platform-Independent State Models"]

    subgraph WEB["Web Runtime Boundary (React and Next.js)"]
        W_ADAPT["Web Interaction Adapters (DOM Focus, Keyboard Events, Pointer, WAI-ARIA)"]
        W_CSS["CSS Modules and CSS Variables"]
        W_COMP["Web Components (Semantic HTML + Next.js Compatibility)"]
        W_ADAPT --> W_COMP
        W_CSS --> W_COMP
    end

    subgraph NATIVE["Native Runtime Boundary (React Native and Expo)"]
        N_ADAPT["Native Interaction Adapters (Touch/Press, Native Focus, RN A11y Props)"]
        N_SS["React Native StyleSheet and Theme Object Resolver"]
        N_COMP["Native Components (RN Primitives + Expo Compatibility)"]
        N_ADAPT --> N_COMP
        N_SS --> N_COMP
    end

    SHARED --> W_ADAPT
    SHARED --> W_COMP
    SHARED --> N_ADAPT
    SHARED --> N_COMP
```

### 2.4 Shared Foundation Diagram

Shows strictly what belongs inside the platform-independent foundation layer (and confirms that DOM/native interaction mechanics do **not** live here):

```mermaid
flowchart TB
    subgraph FOUNDATION["Shared Foundation (Pure TypeScript, Zero Web/Native Imports)"]
        F_TYPES["TypeScript Contracts and Public Type Definitions"]
        F_TOKENS["Canonical Design Token Definitions"]
        F_THEME["Theme Schemas and Contracts"]
        F_STATE["Platform-Independent State Models (e.g., Controlled value/onChange, Open/Closed)"]
        F_ALGO["Genuinely Platform-Independent Behavioral Algorithms and Pure Utilities"]
    end

    F_TOKENS --> F_THEME
    F_TYPES --> F_STATE
    F_ALGO --> F_STATE
```

### 2.5 Dependency Direction Principles

Enforces unidirectional, acyclic dependencies across EVRA UI layers:

```mermaid
flowchart BT
    L1["1. Shared Foundations (Contracts, Types, Design Tokens, Theme Schemas, Pure Utilities)"]
    L2["2. Shared Behavioral Capabilities (Platform-Independent State Models and Algorithms)"]
    L3["3. Platform-Specific Adapters and Components (Web OR Native, Isolated)"]
    L4["4. Consumer Applications (React / Next.js / React Native / Expo)"]

    L4 --> L3
    L4 -. "Optional direct use of shared contracts/state" .-> L2
    L3 --> L2
    L3 --> L1
    L2 --> L1
```

**Mandatory Dependency Rules:**
1. Shared packages/layers never import web-only modules (`react-dom`, browser DOM globals, CSS files).
2. Shared packages/layers never import native-only modules (`react-native`, Expo native modules).
3. Web packages/layers never depend on native rendering packages.
4. Native packages/layers never depend on DOM APIs or CSS Modules.
5. Platform-specific adapters depend on shared contracts and shared behavioral capabilities where appropriate, without pushing platform-specific interaction behavior back into the shared layer.
6. Circular dependencies across packages or layers are strictly prohibited.

---

## 3. Shared Foundations vs. Platform-Specific Responsibilities

### 3.1 Critical Separation Rule: Shared State Models vs. Platform Interaction Behavior

EVRA UI does **not** treat all interaction behavior as platform-independent. Instead, behavioral responsibilities are explicitly split across five distinct layers:

| Responsibility Layer | Belongs In | Concrete Examples |
|---|---|---|
| **Shared Component Contracts** | Shared Foundation | Common prop interfaces such as `value`, `defaultValue`, `onChange`, `open`, `defaultOpen`, `onOpenChange`, `disabled`, variant/size token unions |
| **Shared State Models** | Shared Foundation | Controlled vs. uncontrolled state synchronization, open/closed transitions, single/multi-selection state reducers |
| **Shared Behavioral Algorithms** | Shared Behavioral Capabilities | Pure range clamping, step rounding, option filtering/indexing, collection state helpers (when free of DOM/RN dependencies) |
| **Platform Interaction Adapters** | Web Layer **OR** Native Layer | **Web:** DOM focus management, `keydown`/`keyup` keyboard handlers, hover/pointer tracking, portal/dismissal DOM listeners.<br>**Native:** Touch/press lifecycle (`Pressable`), gesture responder wiring, native focus behavior where supported, native platform event handlers |
| **Platform Rendering & Accessibility** | Web Layer **OR** Native Layer | **Web:** Semantic HTML elements (`<button>`, `<dialog>`), WAI-ARIA attributes (`aria-expanded`, `role`), `CSS Modules + CSS Variables`.<br>**Native:** React Native primitives (`View`, `Text`, `Pressable`), `accessibilityRole`/`accessibilityState`/`accessibilityLabel`, `React Native StyleSheet` |

### 3.2 Shared Foundation Responsibilities
Shared layers may contain only:
* TypeScript contracts and public type definitions.
* Design token definitions.
* Theme schemas and theme contracts.
* Platform-independent state models (for example, controlled/uncontrolled `value`/`onChange` or `open`/`closed` models).
* Pure utility functions.
* Shared behavioral logic **only where it is genuinely platform-independent**.

### 3.3 Web Platform Responsibilities
Web layers own:
* React DOM rendering and semantic HTML output.
* WAI-ARIA attributes and roles.
* DOM focus management (focus rings, focus trapping, focus restoration).
* Keyboard event handling and browser pointer interactions.
* CSS Modules and CSS Variables (`--evra-*` custom properties).
* Next.js server/client compatibility (including explicit client-boundary design deferred to a Phase 02 ADR).

### 3.4 Native Platform Responsibilities
Native layers own:
* React Native rendering (`View`, `Text`, `Pressable`, etc.).
* Native accessibility properties (`accessible`, `accessibilityRole`, `accessibilityState`, `accessibilityLabel`, `accessibilityHint`).
* Native focus behavior where supported by the target platform.
* Touch and press interactions and native platform event handling.
* React Native `StyleSheet` and resolved JS theme objects.
* Expo compatibility (managed-workflow-safe primitives unless isolated in a future ADR).

---

## 4. Hybrid Component Architecture & Component Classification

### 4.1 Selective Hybrid Model (`STYLED_ONLY`, `STYLED_WITH_BASIC_BEHAVIOR`, `HEADLESS_AND_STYLED`)

EVRA UI's **Hybrid: Headless + Styled** architecture (`APPROVED`) **does not require every component to expose or implement a separate headless primitive**. Forcing headless hooks onto purely visual elements creates unnecessary abstraction, API bloat, and maintenance overhead.

Instead, every component is classified individually during **Phase 04 component specification** into one of three tiers:

| Classification | Definition | When to Use | Examples (Illustrative Only — Not Final Catalogue) |
|---|---|---|---|
| **`STYLED_ONLY`** | Components that primarily provide visual presentation and layout; no independent headless primitive is necessary. | Static typography, dividers, layout stacks, containers, visual badges/surfaces driven purely by design tokens and variants. | Structural layout boxes, dividers, typographic text, static badges |
| **`STYLED_WITH_BASIC_BEHAVIOR`** | Components with simple interaction or trivial state that does not justify a standalone headless public API. | Simple press/click triggers, basic links, simple visual toggles or indicators where platform primitive props + light state suffice. | Simple buttons, icon triggers, basic cards with press state |
| **`HEADLESS_AND_STYLED`** | Components with meaningful interaction, state management, keyboard/focus coordination, accessibility requirements, or multi-part composition. | Complex interactive widgets and overlays where consumers benefit from reusing headless state/contracts or composing custom styled shells. | Dialogs, menus, selects, tabs, accordions, comboboxes |

**Governance Rule:** Component classification is decided case by case in `docs/04-component-specifications/` (`EVRA-COMP-xxx`) rather than forced uniformly across the planned 50-category ecosystem.

---

## 5. Baseline Technical Stack Details

### 5.1 TypeScript Architecture & Dual Consumer Support (`APPROVED`)
* Library source code is authored in strict TypeScript to validate contracts, token schemas, and state models statically.
* Distribution outputs must support both TypeScript consumers (`.d.ts` declarations) and plain JavaScript consumers (compiled JS outputs). Exact ESM/CJS module strategy is `DEFERRED` to Phase 02 ADRs.

### 5.2 Monorepo, pnpm Workspaces, and Turborepo (`APPROVED`)
* **Monorepo:** Houses shared foundation, platform layers, documentation, and verification tooling in one synchronized repository.
* **pnpm Workspaces:** Enforces strict dependency isolation (preventing phantom dependencies) and clean workspace linking.
* **Turborepo:** Orchestrates topological task graphs (`build`, `typecheck`, `lint`, `test`, `docs:validate`) with deterministic caching.
* Exact workspace package naming, package boundaries, and public export strategies remain `DEFERRED` to Phase 02 ADRs.

### 5.3 Styling, Tokens & Theme Contracts (`APPROVED`)
* **Design Tokens:** Platform-agnostic visual definitions (color, typography, spacing, radius, elevation, motion) mapped into web CSS Variables and native JS theme dictionaries.
* **Theme Architecture (Conceptual):** Shared theme schemas define semantic roles; a platform-appropriate `ThemeProvider` delivers resolved theme values to styled components and supports light/dark or custom theme overrides. Exact theme resolution implementation is `DEFERRED` to Phase 02 ADRs.
* **Platform Styling Separation:** Web uses **CSS Modules + CSS Variables** (zero runtime CSS-in-JS); native uses **React Native `StyleSheet`**.

---

## 6. Deep Decision Rationale (Baseline Decisions)

### 6.1 Selective Hybrid Headless + Styled Architecture (`APPROVED`)
1. **Decision:** Adopt a hybrid Headless + Styled architecture with per-component classification (`STYLED_ONLY`, `STYLED_WITH_BASIC_BEHAVIOR`, `HEADLESS_AND_STYLED`).
2. **Why Necessary:** Teams need immediate styled components for productivity and headless extensibility for complex interactive widgets, without over-engineering simple visual primitives.
3. **Problem Solved:** Balances customization power against API simplicity and maintenance cost across a large multi-category library.
4. **Alternatives Considered:** (a) Mandatory headless primitives for every component; (b) Styled-only monolithic components; (c) Headless-only library.
5. **Why Alternatives Were Not Selected:** Mandatory headless wrappers around static boxes/text add pointless indirection; styled-only blocks custom brand shells; headless-only leaves teams without turnkey UI.
6. **Advantages:** Pragmatic abstraction depth, testable stateful logic where warranted, zero forced boilerplate on simple components.
7. **Disadvantages:** Phase 04 spec authors must explicitly justify each component's classification tier.
8. **Future Consequences:** Phase 04 templates must include a mandatory `Architectural Classification` field.
9. **Affected Areas:** Component specifications, headless API surface, web/native components, testing scope.

### 6.2 Platform-Separated Interaction Adapters & Styling (`APPROVED`)
1. **Decision:** Keep DOM/keyboard/focus/WAI-ARIA/CSS Modules in the web layer and touch/press/native accessibility/`StyleSheet` in the native layer, sharing only contracts, tokens, theme schemas, and genuinely platform-independent state/logic.
2. **Why Necessary:** Browser DOM interaction mechanics and React Native interaction/rendering primitives differ fundamentally.
3. **Problem Solved:** Prevents leaky abstractions, SSR hydration bugs, broken native accessibility, and cross-runtime bundler contamination.
4. **Alternatives Considered:** (a) Universal DOM-emulating interaction abstractions in shared code; (b) Runtime CSS-in-JS or compiler-coupled cross-platform primitives.
5. **Why Alternatives Were Not Selected:** Universal DOM emulation creates awkward ergonomics on mobile and extra runtime cost on web; runtime CSS-in-JS conflicts with React Server Components/Next.js goals.
6. **Advantages:** Zero-runtime CSS overhead on web, authentic Next.js and Expo ergonomics, clean tree-shaking, pure-TS testability for shared state models.
7. **Disadvantages:** Platform adapters and styles must be authored and tested per platform.
8. **Future Consequences:** Phase 02 ADRs must codify shared-vs-adapter boundaries and cross-platform lint/import rules.
9. **Affected Areas:** Shared foundation, web components, native components, testing, build boundaries.

### 6.3 `pnpm` + `Turborepo` TypeScript Monorepo (`APPROVED`)
1. **Decision:** Organize EVRA UI as a `pnpm` workspace monorepo orchestrated by `Turborepo` in TypeScript.
2. **Why Necessary:** Enforces dependency direction between shared foundations and separated web/native packages while supporting incremental builds.
3. **Problem Solved:** Eliminates phantom dependencies, circular imports, and platform leakage across a multi-package ecosystem.
4. **Alternatives Considered:** (a) Single-package repo; (b) Polyrepo; (c) npm/yarn without Turborepo.
5. **Why Alternatives Were Not Selected:** Single-package risks cross-platform bundle leaks; polyrepo slows cross-cutting contract changes; `pnpm` enforces stricter dependency boundaries than flat workspace layouts.
6. **Advantages:** Atomic multi-package changes, strict dependency graph, cached task execution.
7. **Disadvantages:** Requires careful Phase 02 package-boundary and release tooling design.
8. **Future Consequences:** Package names, export maps, and build pipeline details will be formalized in Phase 02 ADRs.
9. **Affected Areas:** Build infrastructure, package boundaries, CI/CD, contributor workflow.

---

## 7. Architectural Reference Research Strategy (`PROPOSED`)

EVRA UI studies six open-source UI ecosystems as architectural references—**never copying implementations blindly** and **never claiming EVRA UI implements any feature merely because a reference supports it**. All candidate patterns remain **`PROPOSED`** until evaluated via Phase 02 ADRs:

| Reference Project | Repository | Primary Research Focus | Proposed Evaluation Scope for EVRA UI | Target Status |
|---|---|---|---|---|
| **Material UI (MUI)** | `https://github.com/mui/material-ui` | Component APIs, theme structures, variant ergonomics | Evaluate semantic theme tokens, slot patterns, and prop ergonomics | `PROPOSED` (Phase 02 ADR) |
| **Radix UI Primitives** | `https://github.com/radix-ui/primitives` | Headless behavior, compound components, focus/overlay management | Evaluate `Root`/`Trigger`/`Content` composition and overlay dismissal patterns | `PROPOSED` (Phase 02 ADR) |
| **Base UI** | `https://github.com/mui/base-ui` | Primitive composition, unstyled hooks/render-prop customization | Evaluate headless hook separation and CSS-variable-friendly `data-*` state hooks | `PROPOSED` (Phase 02 ADR) |
| **React Aria** | `https://github.com/adobe/react-spectrum` | Accessibility architecture, interaction state modeling | Evaluate ARIA state modeling and clean separation of shared state from DOM/RN press & focus adapters | `PROPOSED` (Phase 02 ADR) |
| **React Native Paper** | `https://github.com/callstack/react-native-paper` | Native components, RN theming, Expo compatibility | Evaluate `StyleSheet`-driven theme resolution and Expo-safe native packaging | `PROPOSED` (Phase 02 ADR) |
| **Tamagui** | `https://github.com/tamagui/tamagui` | Cross-platform token sharing | Evaluate shared token parity concepts while intentionally avoiding compiler coupling per EVRA UI's baseline | `PROPOSED` (Phase 02 ADR) |

---

## 8. Reconciliation Summary Against Inspected Sources (`SRC-002` & `SRC-003`)

Full inspection of `Creating a UI Library.txt` (`SRC-002`, `625` lines) and `UI Component Categories.txt` (`SRC-003`, `877` lines) confirms alignment with EVRA UI's core dependency invariants while keeping historical implementation details strictly `DEFERRED` or rejected where they conflict with approved governance (full line-level table in [03-SOURCE-INPUT-REGISTER.md](./03-SOURCE-INPUT-REGISTER.md)):

* **Aligned Principles:** Theme and core contracts must not depend on components; no circular dependencies (`SRC-002` L199–205, L523–532; `SRC-003` L580–588); selective 3-tier component classification (`SRC-003` Sec. 8).
* **Architecture Guardrails Preserved:**
  * `SRC-002` assumes a web-only React library (`@ez-ui/*`, `DOM helpers`, optional `sx` prop); EVRA UI rejects web-only narrowing, rejects automatic `@ez-ui/*` adoption, and does not approve a runtime `sx` prop (`Q-002`, `Q-019`).
  * `SRC-003` Section 8's illustrative `Dialog` tree (`L666–670`) groups `Focus management` and `Keyboard handling` inside `Headless Primitive`; EVRA UI keeps DOM focus and keyboard adapters strictly inside the Web Platform Layer (`Section 3.1`), sharing only platform-independent state models.
  * `SRC-003` Section 4A's `"styled" | "headless" | "both"` registry enum is reconciled against the approved 3-tier classification (`STYLED_ONLY`, `STYLED_WITH_BASIC_BEHAVIOR`, `HEADLESS_AND_STYLED`) via `Q-020`.
* **Strictly Deferred to Phase 02–04 ADRs:** Both `SRC-002`'s 4-package layout (`@ez-ui/react`, `theme`, `styles`, `icons`) and `SRC-003`'s 13-package layout (`core`, `types`, `tokens`, `theme`, `theme-web`, `theme-native`, etc.), `Vite`/`Rollup` bundling, `ESM`-first v1 distribution, `onPress` universal callback (`SRC-003` L517), and `createTheme()` runtime details remain **`DEFERRED`** (`Q-002`, `Q-003`, `Q-010`, `Q-013`–`Q-017`, `Q-021`).
