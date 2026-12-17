# High-Level System Architecture

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-040` |
| **Title** | High-Level System Architecture |
| **Version** | `1.1.1` |
| **Status** | `APPROVED` |
| **Owner** | Principal Software Architect |
| **Reviewer** | Maintainer (`Ezhil` — Approved `2026-12-17`) |
| **Created Date** | `2026-12-16` |
| **Updated Date** | `2026-12-17` |
| **Purpose** | Define EVRA UI's overall end-to-end technical architecture, explicitly separating runtime execution paths across Web and Native consumers from build-time compilation, packaging, documentation, and verification workflows. |
| **Scope** | System-wide architecture connecting consumer apps, public entry points, shared foundations, Web/Native adapters and components, theme/token engines, build/distribution, and docs/testing subsystems. |
| **Related Documents** | [03-SYSTEM-CONTEXT-AND-BOUNDARIES.md](./03-SYSTEM-CONTEXT-AND-BOUNDARIES.md), [05-MONOREPO-AND-TOOLING-ARCHITECTURE.md](./05-MONOREPO-AND-TOOLING-ARCHITECTURE.md), [06-PACKAGE-ARCHITECTURE.md](./06-PACKAGE-ARCHITECTURE.md), [07-PACKAGE-DEPENDENCY-AND-BOUNDARY-RULES.md](./07-PACKAGE-DEPENDENCY-AND-BOUNDARY-RULES.md), [18-BUILD-AND-DISTRIBUTION-ARCHITECTURE.md](./18-BUILD-AND-DISTRIBUTION-ARCHITECTURE.md) |
| **Related Requirements** | `FR-001`–`FR-048`, `TSR-001`–`TSR-016`, `NFR-001`–`NFR-030`, `PLR-001`–`PLR-018`, `DTR-001`–`DTR-014`, `RCR-007`–`RCR-009` |

---

## 1. End-to-End Architecture Diagram (Runtime vs. Build-Time Separated)

```mermaid
flowchart TB
    subgraph RT_WEB["Runtime Path A: Web Consumer App (React / Next.js)"]
        W_APP["Web Consumer App (Server & Client Components)"]
        W_PUB["Public Web Entry (@evra-ui/react + styles.css)"]
        W_COMP["Web Styled Components (Tier 1 / Tier 2 / Tier 3)"]
        W_HEAD["Web Headless & A11y Adapters (DOM Focus, Keyboard, ARIA)"]
        W_CSS["CSS Modules + CSS Variables (--evra-*) + Web ThemeProvider"]
        W_APP --> W_PUB
        W_PUB --> W_COMP
        W_PUB --> W_CSS
        W_COMP --> W_HEAD
        W_COMP --> W_CSS
    end

    subgraph RT_NAT["Runtime Path B: Native Consumer App (React Native / Expo)"]
        N_APP["Native Consumer App (iOS / Android)"]
        N_PUB["Public Native Entry (@evra-ui/native)"]
        N_COMP["Native Styled Components (Tier 1 / Tier 2 / Tier 3)"]
        N_HEAD["Native Interaction & A11y Adapters (Pressable, HitSlop, AccessibilityInfo)"]
        N_SS["RN StyleSheet Factory + Cached Theme Context Resolver"]
        N_APP --> N_PUB
        N_PUB --> N_COMP
        N_PUB --> N_SS
        N_COMP --> N_HEAD
        N_COMP --> N_SS
    end

    subgraph RT_SHARED["Shared Runtime & Contract Core (Zero DOM / Zero RN Imports)"]
        SH_ICON["Icons Entry (@evra-ui/icons: platform Web / Native outputs)"]
        SH_CORE["Shared Core (@evra-ui/core: Contracts, State Models, Pure Algorithms — 0 EVRA Deps)"]
        SH_THEME["Shared Theme (@evra-ui/theme: Schema, createTheme, Deep Merge, Contrast Validation)"]
        SH_TOK["Design Tokens (@evra-ui/tokens: Raw & Semantic Token Objects)"]
        SH_THEME --> SH_TOK
    end

    W_COMP --> SH_CORE
    W_HEAD --> SH_CORE
    W_CSS --> SH_THEME
    W_CSS --> SH_TOK
    N_COMP --> SH_CORE
    N_HEAD --> SH_CORE
    N_SS --> SH_THEME
    N_SS --> SH_TOK
    W_APP -. "Optional icons" .-> SH_ICON
    N_APP -. "Optional icons" .-> SH_ICON

    subgraph BT_SYS["Build-Time, Verification & Documentation System (Zero Runtime Inclusion)"]
        BT_MON["Monorepo (pnpm + Turborepo Task DAG)"]
        BT_BLD["Build Pipeline (TS -> ESM/CJS + .d.ts + CSS Modules + CSS Var Maps)"]
        BT_TST["Test Suite (Unit Node, RTL, RN Jest, axe-core, Playwright, tsd)"]
        BT_DOC["Docs & Example Apps (Component Pages, API Sync, Next.js & Expo Demos)"]
        BT_MON --> BT_BLD
        BT_MON --> BT_TST
        BT_MON --> BT_DOC
        BT_BLD -. "Produces dist/ JS, .d.ts & .css artifacts" .-> W_PUB
        BT_BLD -. "Produces dist/ JS & .d.ts artifacts" .-> N_PUB
        BT_BLD -. "Produces token JS & tokens.css" .-> SH_TOK
    end
```

---

## 2. Runtime Architecture Relationships

At application runtime inside a consumer bundle, **Web and Native paths never touch each other**:
1. **Shared Runtime Foundation (`@evra-ui/tokens`, `@evra-ui/theme`, `@evra-ui/core`):**
   * Exports immutable raw & semantic token objects, pure `createTheme()` deep-merge/contrast validation helpers, canonical TypeScript prop/variant unions (erased at JS runtime, consumed cleanly at TS compile time), and controlled/uncontrolled / selection / disclosure state machines (`FR-007`–`FR-009`).
   * Contains zero `window`, `document`, `react-dom`, CSS imports, or `react-native` calls (`PLR-004`, `PLR-014`).
2. **Web Runtime Path (`@evra-ui/react`, `@evra-ui/headless-web`):**
   * Consumes precompiled CSS Modules with hashed local class names alongside CSS Custom Properties (`--evra-*`) emitted onto the Web `ThemeProvider` root wrapper (with `:root` fallback defaults for `TSR-016` zero-provider rendering).
   * Interactive (`HEADLESS_AND_STYLED` and `STYLED_WITH_BASIC_BEHAVIOR`) modules carry `'use client'` module directives where React state/effects/DOM APIs run, keeping pure tokens/static style contracts safe inside Next.js Server Components (`PLR-005`, `FR-037`).
3. **Native Runtime Path (`@evra-ui/native`, `@evra-ui/native/headless` Subpath):**
   * Resolves active semantic theme tokens into memoized `StyleSheet` style objects via React Context (`ThemeProvider`), avoiding per-render style object churn (`NFR-002`, `TSR-009`).
   * Maps interaction and accessibility onto React Native primitives (`Pressable`, `Modal`, `AccessibilityInfo`, `hitSlop`) cleanly compatible with Expo managed workflow and Metro (`PLR-008`–`012`).
4. **Icons Separation (`@evra-ui/icons`):**
   * Exposes platform-resolved vector icon components (DOM `<svg>` on Web; `react-native-svg` compatible / platform conditional export entry on Native) without bundling the rest of `@evra-ui/react` or `@evra-ui/native` (`NFR-018`, `SRC-002` L146–154).

---

## 3. Build-Time & Verification Relationships (Strictly Off Runtime Path)

Unlike runtime execution, the **Build, Documentation, and Testing Infrastructure** operates exclusively in CI and developer workspaces (`NFR-009`, `DTR-008`–`014`):
1. **Token Generation & Compilation:** Design token TypeScript definitions compile into JS modules, `.d.ts` files, and static Web `tokens.css` custom property stylesheets at build time (`Q-014`, `Q-015`).
2. **Library Compilation:** Strict TypeScript source compiles into tree-shakeable ESM + CJS JS bundles (`Q-013`), strict `.d.ts` declarations (`NFR-025`), and deduplicated Web CSS (`Q-014`, `Q-016`).
3. **Dependency & Boundary Enforcement:** Static graph checks confirm zero circular imports (`NFR-005`), zero DOM imports in shared/native targets, zero RN imports in shared/web targets, and clean `pnpm pack` artifact manifests (`RCR-007`).
4. **Documentation & Demo Synchronization:** Docs extraction validates component API tables against TypeScript definitions (`NFR-024`) and compiles usage examples against built packages (`DXR-007`).
