# Project Boundaries

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-009` |
| **Title** | Project Boundaries |
| **Version** | `1.0.0` |
| **Status** | `IN_REVIEW` |
| **Created Date** | `2026-12-16` |
| **Updated Date** | `2026-12-16` |
| **Purpose** | Define clear ownership boundaries across EVRA UI's ten architectural/operational domains and separate library responsibilities from consumer application responsibilities. |
| **Scope** | Functional, technical, and ownership boundaries between EVRA UI subsystems and consuming applications. |
| **Related Documents** | [00-PROJECT-OVERVIEW.md](./00-PROJECT-OVERVIEW.md), [02-PRODUCT-SCOPE-AND-GOALS.md](./02-PRODUCT-SCOPE-AND-GOALS.md), [04-ARCHITECTURE-BASELINE.md](./04-ARCHITECTURE-BASELINE.md), [06-GLOSSARY.md](./06-GLOSSARY.md) |

---

## 1. Purpose of Explicit Boundaries

A cross-platform UI library degrades quickly when platform code leaks into shared logic, styling bleeds into headless behavior, or application business rules creep into reusable UI components. This document establishes strict ownership lines for every layer of EVRA UI and between EVRA UI and its consumers.

---

## 2. Internal Domain Ownership Matrix

| # | Domain | Owns (In Boundary) | Does NOT Own (Outside Boundary) |
|---|---|---|---|
| **1** | **Shared Foundation** | Platform-agnostic TypeScript contracts, utility types, shared pure-TS helpers, controlled/uncontrolled state primitives, and base token/theme schemas | Any `react-dom`, browser DOM APIs, CSS files, or `react-native` imports |
| **2** | **Web Components** | React DOM rendering, HTML semantic markup, WAI-ARIA attributes, web keyboard/focus handlers, Next.js client-boundary compatibility, CSS Module bindings | React Native components, `StyleSheet`, mobile gesture drivers, or consumer routing/data fetching |
| **3** | **Native Components** | React Native rendering (`View`, `Text`, `Pressable`, etc.), Expo-compatible native primitives, native accessibility props, `StyleSheet`-based layout/styling | HTML tags, DOM events, CSS Modules, CSS Variables, or browser-only polyfills |
| **4** | **Headless Behavior** | Interaction state machines, keyboard/selection/open-close logic, focus-intent tracking, accessibility state derivation, and behavioral hooks/contracts | Visual styling, colors, spacing, shadows, CSS classes, or `StyleSheet` objects |
| **5** | **Styled Presentation** | Token-bound visual styles, variant mappings (`size`, `variant`, `tone`), state styling (`hover`, `focus`, `disabled`), and layout composition over headless contracts | Re-implementing core behavioral state machines independently of the headless layer |
| **6** | **Theme Infrastructure** | Theme contract definitions, `ThemeProvider`, theme merging/resolution, dark/light mode switching contracts, CSS Variable injection (web) & theme context objects (native) | Hardcoded product brand copy, app-specific user preference persistence (e.g., backend/AsyncStorage calls) |
| **7** | **Design Tokens** | Raw and semantic design token definitions (color, typography, spacing, radius, elevation, motion) acting as the single visual source of truth | Runtime component logic, business-specific dashboard layouts, or third-party app assets |
| **8** | **Build Infrastructure** | `pnpm` workspace configuration, `Turborepo` task graph, TypeScript build config, ESM/CJS/type emission, CSS bundling, and bundle-size verification | Consumer application bundlers (Next.js/Metro app configs) or FlowPilot's own Java/Maven build configuration |
| **9** | **Testing Infrastructure** | Library unit tests, component interaction tests, accessibility assertions, type-level tests, and cross-platform isolation checks | Consumer application end-to-end business tests or production backend integration suites |
| **10** | **Documentation Infrastructure** | Markdown specifications (`docs/00`–`08`), ADRs, component API docs, glossary, traceability registers, and automated documentation link/metadata validation | Consumer product manuals or external proprietary app documentation |

---

## 3. EVRA UI vs. Consumer Application Boundary

EVRA UI is a **UI component and design-system library**, not an application framework or business platform. Application-specific logic must remain in the consuming application.

```mermaid
flowchart LR
    subgraph APP["Consumer Application (React / Next.js / RN / Expo)"]
        BIZ["Business Logic and Domain Rules"]
        DATA["API Fetching, Auth, Caching, App State"]
        ROUTE["App Routing and Screen Composition"]
        BRAND["App Theme Overrides and Custom Views"]
    end

    subgraph EVRA["EVRA UI Library Ecosystem"]
        STYLED["Styled Components and Variants"]
        HEADLESS["Headless Primitives and Hooks"]
        THEME["Theme Provider and Contracts"]
        TOKENS["Shared Design Tokens"]
    end

    ROUTE --> STYLED
    BRAND --> THEME
    BRAND --> HEADLESS
    STYLED --> HEADLESS
    STYLED --> THEME
    THEME --> TOKENS
    BIZ -. "Passed via props / callbacks" .-> STYLED
    DATA -. "Passed via props / callbacks" .-> HEADLESS
```

| Concern | EVRA UI Responsibility | Consumer Application Responsibility |
|---|---|---|
| **Domain Business Logic** | None — components remain domain-agnostic | Pricing rules, workflows, permissions, domain entities |
| **Data Fetching & Persistence** | None — accepts data via props and emits events/callbacks | REST/GraphQL calls, React Query/SWR, local/async storage |
| **Authentication & Authorization** | None — may render auth UI inputs/buttons | Login flows, token refresh, session management, route guards |
| **Application Routing** | Optional polymorphic/link props or navigation-agnostic triggers | Next.js Router, React Router, Expo Router, React Navigation |
| **Form & Validation Business Rules** | Visual input states (`invalid`, `disabled`, helper/error slots) and accessibility wiring | Domain validation schemas, submission handlers, API error mapping |
| **Brand Customization** | Theme contracts, token overrides, and composable headless primitives | Supplying brand palette/typography tokens and app-specific composed screens |
| **Server vs. Client Boundaries** | Documenting which EVRA UI exports require browser/client execution | Placing `'use client'` boundaries appropriately in Next.js App Router pages/wrappers |

---

## 4. Boundary Enforcement Rules for Future Phases

1. **No Business-Specific Components:** Components coupled to a single domain (e.g., proprietary finance ledgers or company-specific workflows) must never enter EVRA UI core packages.
2. **No Silent Cross-Platform Imports:** Build and lint rules (designed in Phase 02/06) must reject imports of web-only modules into shared or native layers, and native-only modules into shared or web layers.
3. **No Premature Public Exports:** Only symbols explicitly defined in Phase 04 component specifications and Phase 05 foundation specs may become part of EVRA UI's Public API.
4. **Workspace Isolation from FlowPilot:** EVRA UI artifacts remain strictly inside `evra-ui`; FlowPilot's Java/Maven project (`D:\learning\flowpilot`) remains completely untouched.
