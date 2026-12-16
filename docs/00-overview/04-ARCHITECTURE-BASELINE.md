# Architecture Baseline

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-005` |
| **Title** | Architecture Baseline |
| **Version** | `1.0.0` |
| **Status** | `IN_REVIEW` |
| **Created Date** | `2026-12-16` |
| **Updated Date** | `2026-12-16` |
| **Purpose** | Document EVRA UI's approved baseline architectural decisions, conceptual platform separation, shared foundation, dependency direction rules, decision rationales, and reference research strategy. |
| **Scope** | Conceptual and baseline architecture only. Detailed package names, public APIs, directory layouts, and implementation ADRs are intentionally deferred to Phase 02 (`docs/02-architecture/`). |
| **Related Documents** | [00-PROJECT-OVERVIEW.md](./00-PROJECT-OVERVIEW.md), [03-SOURCE-INPUT-REGISTER.md](./03-SOURCE-INPUT-REGISTER.md), [05-ASSUMPTIONS-AND-CONSTRAINTS.md](./05-ASSUMPTIONS-AND-CONSTRAINTS.md), [06-GLOSSARY.md](./06-GLOSSARY.md), [08-PROJECT-BOUNDARIES.md](./08-PROJECT-BOUNDARIES.md) |

---

## 1. Architectural Baseline Summary

The following baseline decisions are **`APPROVED`** from `SRC-001` and govern all downstream engineering phases unless superseded by an approved Architecture Decision Record (`EVRA-ADR-xxx`):

| Architectural Area | Approved Decision | Classification |
|---|---|---|
| **Implementation Language** | TypeScript (supporting JS & TS consumers) | `APPROVED` |
| **Repository Architecture** | Monorepo (`pnpm` workspaces + `Turborepo`) | `APPROVED` |
| **Web Stack** | React with Next.js compatibility | `APPROVED` |
| **Native Stack** | React Native with Expo compatibility | `APPROVED` |
| **Web Styling** | CSS Modules + CSS Variables | `APPROVED` |
| **Native Styling** | React Native `StyleSheet` | `APPROVED` |
| **Component Architecture** | Hybrid: Headless + Styled layers | `APPROVED` |
| **Design Architecture** | Shared design tokens and theme contracts | `APPROVED` |
| **Cross-Platform Rule** | Share contracts, tokens, theme models, reusable logic; separate web and native component implementations where platform behavior requires it | `APPROVED` |

> **Scope Guardrail:** Detailed workspace package names (such as specific `@evra-ui/*` scopes), bundler choices, export maps, and source-code directory trees have **not** been finalized in Phase 00 and remain **`DEFERRED`** to Phase 02 ADRs.

---

## 2. Core Architectural Views (Mermaid Diagrams)

### 2.1 System Context Diagram

Shows how EVRA UI fits between design/engineering inputs and consuming web and native applications:

```mermaid
flowchart TB
    AUTH["Design System Maintainers and Contributors"]
    SPEC["EVRA UI Specifications and Governance Docs"]
    EVRA["EVRA UI Ecosystem (Shared Foundation + Web + Native Layers)"]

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

Illustrates the conceptual layered architecture connecting design tokens, themes, headless behavior, and platform-styled components:

```mermaid
flowchart TB
    TOKENS["Design Tokens (Color, Typography, Spacing, Radius, Elevation, Motion)"]
    THEME["Theme Contracts and Theme Provider Model"]
    CONTRACTS["Platform-Independent Component Contracts and Types"]
    HEADLESS["Headless Behavior Layer (State, Interaction, A11y State Models)"]

    WEBSTYLED["Web Styled Components (React + CSS Modules + CSS Variables)"]
    NATSTYLED["Native Styled Components (React Native + StyleSheet)"]

    TOKENS --> THEME
    CONTRACTS --> HEADLESS
    THEME --> WEBSTYLED
    THEME --> NATSTYLED
    HEADLESS --> WEBSTYLED
    HEADLESS --> NATSTYLED
```

### 2.3 Platform Separation Diagram

Demonstrates strict isolation between web runtime artifacts and native runtime artifacts:

```mermaid
flowchart LR
    SHARED["Shared Platform-Independent Foundation"]

    subgraph WEB["Web Runtime Boundary"]
        W_ADAPT["Web Platform Adapters (DOM, Keyboard, WAI-ARIA)"]
        W_CSS["CSS Modules and CSS Variables"]
        W_COMP["React and Next.js Components"]
        W_ADAPT --> W_COMP
        W_CSS --> W_COMP
    end

    subgraph NATIVE["Native Runtime Boundary"]
        N_ADAPT["Native Platform Adapters (Pressable, Accessibility Props)"]
        N_SS["React Native StyleSheet and Theme Object Resolver"]
        N_COMP["React Native and Expo Components"]
        N_ADAPT --> N_COMP
        N_SS --> N_COMP
    end

    SHARED --> W_ADAPT
    SHARED --> N_ADAPT
```

### 2.4 Shared Foundation Diagram

Shows the responsibilities housed inside the platform-independent foundation layer:

```mermaid
flowchart TB
    subgraph FOUNDATION["Shared Foundation (Pure TypeScript, Zero Platform Imports)"]
        F_TOKENS["Canonical Design Token Definitions"]
        F_THEME["Theme Schema, Contracts, and Resolution Utilities"]
        F_TYPES["Component Contracts and Public Type Definitions"]
        F_STATE["Controlled / Uncontrolled and Interaction State Logic"]
        F_UTILS["Pure Utilities (Clamping, Merging, ID/State Helpers)"]
    end

    F_TOKENS --> F_THEME
    F_TYPES --> F_STATE
    F_UTILS --> F_STATE
```

### 2.5 Dependency Direction Principles

Enforces unidirectional, acyclic dependencies across the monorepo:

```mermaid
flowchart BT
    TOKENS["1. Design Tokens and Pure Contracts"]
    THEME["2. Theme Models and Shared Utilities"]
    HEADLESS["3. Headless Behavior Primitives"]
    ADAPTERS["4. Platform Styled Components (Web OR Native)"]
    APPS["5. Consumer Applications (Next.js / React / Expo / RN)"]

    APPS --> ADAPTERS
    APPS -. "Optional direct headless use" .-> HEADLESS
    ADAPTERS --> HEADLESS
    ADAPTERS --> THEME
    HEADLESS --> TOKENS
    THEME --> TOKENS
```

**Dependency Invariant:** Lower layers never import from higher layers, and the Web and Native layers never import from each other.

---

## 3. Baseline Technical Architecture Details

### 3.1 TypeScript Architecture
* **Language Baseline (`APPROVED`):** All library source code is authored in strict TypeScript to provide static correctness across component contracts, token schemas, and state machines.
* **Dual Consumer Support (`APPROVED`):** Compiled distribution artifacts must serve both TypeScript consumers (preserving full `.d.ts` declarations and clean generic ergonomics) and JavaScript consumers (clean transpiled JS without runtime TypeScript dependencies).
* **Contract-First Types:** Shared prop contracts, variant unions, and theme interfaces reside in the shared foundation so web and native surfaces stay API-aligned.

### 3.2 Monorepo, pnpm Workspaces, and Turborepo
* **Monorepo Architecture (`APPROVED`):** Houses shared tokens, theme contracts, headless logic, web packages, native packages, documentation, and verification tooling in one synchronized repository.
* **pnpm Workspace Strategy (`APPROVED`):** `pnpm` provides strict dependency isolation (preventing phantom dependencies), fast content-addressable installs, and explicit workspace protocol linking between internal packages.
* **Turborepo Responsibility (`APPROVED`):** `Turborepo` orchestrates topological task pipelines (`build`, `typecheck`, `lint`, `test`, `docs:validate`), caching outputs deterministically across workspace packages.

### 3.3 Web Architecture (React + Next.js Compatibility)
* **React Web Architecture (`APPROVED`):** Targets semantic HTML elements, WAI-ARIA roles/attributes, keyboard navigation, and pointer/focus ergonomics appropriate for browser runtimes.
* **Next.js Compatibility (`APPROVED`):** Components must remain compatible with Next.js SSR and App Router architectures. Specifically, interactive client-only hooks/event handlers will require explicit client boundary handling (`'use client'` or documented client-component usage—exact boundary design `PROPOSED` for a Phase 02 ADR) while pure tokens, types, and non-interactive utilities remain server-safe.

### 3.4 Native Architecture (React Native + Expo Compatibility)
* **React Native Architecture (`APPROVED`):** Targets native primitives (`View`, `Text`, `Pressable`, `ScrollView`, etc.) and React Native accessibility semantics (`accessibilityRole`, `accessibilityState`, `accessibilityLabel`).
* **Expo Compatibility (`APPROVED`):** Core components aim to operate cleanly inside Expo-managed workflows without requiring mandatory custom native binary modules unless explicitly isolated and justified in a future ADR (`PROPOSED`).

### 3.5 Styling Architecture (CSS Modules + CSS Variables vs. RN StyleSheet)
* **Web Styling (`APPROVED`):** Uses **CSS Modules** for locally scoped, zero-runtime-overhead component styles combined with **CSS Variables** (`--evra-*` custom properties) driven by EVRA UI design tokens for dynamic theming (light/dark/custom overrides) without runtime CSS-in-JS style injection.
* **Native Styling (`APPROVED`):** Uses **React Native `StyleSheet`** paired with resolved JavaScript theme objects derived from the shared token contract via the native `ThemeProvider`.
* **No Shared Style Runtime Mandate:** EVRA UI intentionally avoids forcing a single cross-platform CSS-in-JS compiler across web and native, preferring native platform styling idioms fed by one token truth.

### 3.6 Hybrid Headless + Styled Component Architecture
* **Headless Layer (`APPROVED`):** Encapsulates state transitions, controlled/uncontrolled synchronization, interaction states (`disabled`, `selected`, `open`, `invalid`), and accessibility state derivation without visual opinions.
* **Styled Layer (`APPROVED`):** Composes the headless layer with EVRA UI design tokens, design variants, layout structure, and platform styling (`CSS Modules` on web, `StyleSheet` on native).
* **Benefits:** Product teams get batteries-included styled components out of the box, while teams with bespoke brand UIs can consume headless hooks/primitives directly without duplicating behavior or accessibility logic.

### 3.7 Shared Foundation, Tokens, Theme & Component Ownership
* **Design Token Responsibilities:** Tokens act as the single canonical representation of visual values (raw scales + semantic aliases) compiled or mapped into web CSS variables and native theme dictionaries.
* **Theme Architecture (Conceptual):** A unified theme contract defines semantic slots (surface, text, border, accent, typography, spacing, radii). A platform-appropriate `ThemeProvider` supplies active theme values to styled components and supports nested or mode-based overrides.
* **Component Ownership & Package Boundaries:** Each package owns a single coherent architectural layer (tokens, theme contracts, headless logic, web UI, native UI). Exact workspace package names and export granularity will be locked in Phase 02 ADRs before Phase 05 scaffolding begins.

---

## 4. Deep Decision Rationale (Baseline Decisions)

Per EVRA UI engineering documentation standards, major architectural decisions require explicit rationale covering context, alternatives, trade-offs, and consequences.

### 4.1 Hybrid Headless + Styled Architecture (`APPROVED`)
1. **Decision:** Build EVRA UI as a two-tier hybrid architecture: headless behavioral primitives/hooks beneath token-driven styled components.
2. **Why Necessary:** Modern product teams need fast out-of-the-box components for standard screens alongside escape hatches for bespoke brand UIs without losing accessibility.
3. **Problem Solved:** Avoids both the rigidity of purely styled libraries (hard to restyle deeply) and the boilerplate burden of purely headless libraries (every team rebuilds styling from scratch).
4. **Alternatives Considered:** (a) Styled-only monolithic components; (b) Headless-only primitives with no visual defaults.
5. **Why Alternatives Were Not Selected:** Styled-only limits deep customization and encourages fork-and-copy anti-patterns; headless-only slows initial adoption for teams wanting an immediate cohesive design system.
6. **Advantages:** Clear separation of behavior and presentation; behavioral/a11y logic is testable independently of CSS/`StyleSheet`; higher reuse across web and native.
7. **Disadvantages:** Doubles API surface documentation (both headless and styled contracts must be maintained) and requires discipline to keep styling concerns out of headless hooks.
8. **Future Consequences:** Phase 04 component specs must explicitly separate behavioral contracts from visual variant specs.
9. **Affected Areas:** Shared foundation, web components, native components, testing strategy, component documentation.

### 4.2 Platform-Separated Styling (`CSS Modules + CSS Variables` on Web / `StyleSheet` on Native) (`APPROVED`)
1. **Decision:** Use native platform styling (`CSS Modules + CSS Variables` for web; `React Native StyleSheet` for native) fed by shared design tokens, rather than a unified runtime CSS-in-JS or compiler-coupled abstraction.
2. **Why Necessary:** Web browsers and React Native have fundamentally different layout, cascade, selector, SSR, and styling performance models.
3. **Problem Solved:** Prevents SSR hydration mismatches, runtime JS style-injection overhead on web, and unnatural CSS abstractions on mobile.
4. **Alternatives Considered:** (a) Runtime CSS-in-JS (Emotion/Styled-Components); (b) Unified cross-platform compiler/universal primitive engine (e.g., Tamagui-style compiler); (c) Utility-first Tailwind-only coupling.
5. **Why Alternatives Were Not Selected:** Runtime CSS-in-JS creates friction with React Server Components/Next.js and adds runtime cost; compiler-heavy universal styling introduces significant build complexity and locks consumers into a specific compiler; Tailwind-only forces consumer build setup assumptions.
6. **Advantages:** Zero-runtime styling overhead on web, clean Next.js SSR compatibility, standard React Native performance, and zero bundler lock-in beyond standard CSS Modules.
7. **Disadvantages:** Visual styles must be authored separately for web and native, requiring disciplined token parity tests to prevent visual drift.
8. **Future Consequences:** Phase 02 must define token-to-CSS-variable and token-to-RN-object generation/mapping contracts; Phase 05 must verify CSS bundling for JS/TS consumers.
9. **Affected Areas:** Design tokens, theme system, web components, native components, build pipeline.

### 4.3 `pnpm` + `Turborepo` TypeScript Monorepo (`APPROVED`)
1. **Decision:** Structure EVRA UI as a `pnpm` workspace monorepo orchestrated by `Turborepo` in strict TypeScript.
2. **Why Necessary:** Multi-package libraries (tokens, themes, headless, web, native, docs) require synchronized versioning, strict dependency boundaries, and fast incremental builds.
3. **Problem Solved:** Prevents circular dependencies, phantom `node_modules` resolution bugs, and slow full-repo rebuilds.
4. **Alternatives Considered:** (a) Single-package repository; (b) Polyrepo (separate repos per platform); (c) npm/yarn workspaces without Turborepo.
5. **Why Alternatives Were Not Selected:** A single package risks leaking React Native imports into web bundles (and vice versa); polyrepos make cross-platform contract refactoring slow and error-prone; `pnpm` prevents phantom dependencies better than flat node_modules layouts.
6. **Advantages:** Atomic cross-package commits, strict dependency enforcement, remote/local build caching, clean tree-shaking across package boundaries.
7. **Disadvantages:** Slightly higher initial tooling setup in Phase 05 and requires clear release/versioning coordination.
8. **Future Consequences:** Phase 02 will establish package boundary rules and release versioning policies (`EVRA-ADR-xxx`).
9. **Affected Areas:** Build infrastructure, package boundaries, CI/CD, contributor workflow.

---

## 5. Architectural Reference Research Strategy (`PROPOSED`)

EVRA UI studies six established open-source UI ecosystems as architectural references—**never copying implementations blindly** and **never claiming EVRA UI implements any feature merely because a reference supports it**. All candidate patterns remain **`PROPOSED`** until evaluated and ratified via Phase 02 ADRs:

| Reference Project | Repository | Primary Research Focus | Relevance & Proposed Evaluation Scope for EVRA UI | Target Status |
|---|---|---|---|---|
| **Material UI (MUI)** | `https://github.com/mui/material-ui` | Component APIs, theme structures, variant ergonomics | Study semantic theme tokens, slot customization patterns, and clear developer-facing prop ergonomics | `PROPOSED` (Phase 02 ADR) |
| **Radix UI Primitives** | `https://github.com/radix-ui/primitives` | Headless behavior, compound components, focus/overlay management | Study `Root`/`Trigger`/`Content` compound composition, `asChild`/polymorphism trade-offs, and keyboard dismissal | `PROPOSED` (Phase 02 ADR) |
| **Base UI** | `https://github.com/mui/base-ui` | Primitive composition, unstyled hooks/render-prop customization | Study separation of headless state hooks from styled shells and CSS-variable-friendly state attributes (`data-*`) | `PROPOSED` (Phase 02 ADR) |
| **React Aria** | `https://github.com/adobe/react-spectrum` | Accessibility architecture, cross-input interaction hooks | Study rigorous ARIA state modeling, press/focus/hover normalization, and platform-agnostic behavior hooks | `PROPOSED` (Phase 02 ADR) |
| **React Native Paper** | `https://github.com/callstack/react-native-paper` | Native components, RN theming, Expo compatibility | Study `StyleSheet`-driven theme resolution, native touch feedback, and Expo-safe component packaging | `PROPOSED` (Phase 02 ADR) |
| **Tamagui** | `https://github.com/tamagui/tamagui` | Cross-platform architecture and token sharing | Study shared token contracts and cross-platform API parity while intentionally avoiding Tamagui's compiler complexity per our CSS Modules / RN `StyleSheet` baseline | `PROPOSED` (Phase 02 ADR) |
