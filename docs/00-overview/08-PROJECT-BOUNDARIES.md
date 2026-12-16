# Project Boundaries

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-009` |
| **Title** | Project Boundaries |
| **Version** | `1.2.1` |
| **Status** | `APPROVED` |
| **Approved Date** | `2026-12-16` |
| **Approved By** | Maintainer (`MANUAL` approval) |
| **Created Date** | `2026-12-16` |
| **Updated Date** | `2026-12-16` |
| **Purpose** | Define clear ownership boundaries across EVRA UI's ten architectural/operational domains and separate library responsibilities from consumer application responsibilities. |
| **Scope** | Functional, technical, and ownership boundaries between EVRA UI subsystems and consuming applications. |
| **Related Documents** | [00-PROJECT-OVERVIEW.md](./00-PROJECT-OVERVIEW.md), [02-PRODUCT-SCOPE-AND-GOALS.md](./02-PRODUCT-SCOPE-AND-GOALS.md), [04-ARCHITECTURE-BASELINE.md](./04-ARCHITECTURE-BASELINE.md), [06-GLOSSARY.md](./06-GLOSSARY.md) |

---

## 1. Purpose of Explicit Boundaries

A cross-platform UI library degrades quickly when platform interaction code leaks into shared foundations, styling bleeds into headless state models, or application business rules creep into reusable UI components. This document establishes strict ownership lines for every layer of EVRA UI and between EVRA UI and its consumers.

---

## 2. Internal Domain Ownership Matrix

| # | Domain | Owns (In Boundary) | Does NOT Own (Outside Boundary) |
|---|---|---|---|
| **1** | **Shared Foundation** | Platform-agnostic TypeScript contracts, public type definitions, design token definitions, theme schemas/contracts, platform-independent state models, pure utilities, and genuinely platform-independent behavioral algorithms | Any `react-dom`, browser DOM APIs, keyboard/focus DOM listeners, CSS files, or `react-native` imports |
| **2** | **Web Components** | React DOM rendering, semantic HTML markup, WAI-ARIA attributes, DOM focus management, keyboard & pointer event adapters, Next.js client-boundary compatibility, CSS Module bindings | React Native components, `StyleSheet`, mobile touch/press drivers, or consumer routing/data fetching |
| **3** | **Native Components** | React Native rendering (`View`, `Text`, `Pressable`, etc.), Expo-compatible native primitives, native accessibility props, touch/press & native focus adapters, `StyleSheet`-based layout/styling | HTML tags, DOM focus/keyboard events, CSS Modules, CSS Variables, or browser-only polyfills |
| **4** | **Headless Behavior** | Applicable selectively to `HEADLESS_AND_STYLED` components: platform-independent state models/algorithms (shared) paired with platform-scoped interaction & accessibility adapters (web or native) | Visual styling, colors, spacing, shadows, CSS classes, `StyleSheet` objects, or forcing headless wrappers onto `STYLED_ONLY` / `STYLED_WITH_BASIC_BEHAVIOR` components |
| **5** | **Styled Presentation** | Token-bound visual styles, variant mappings (`size`, `variant`, `tone`), visual state styling (`hover`, `focus`, `pressed`, `disabled`), and layout composition across all three component tiers | Re-implementing complex stateful/a11y logic independently when a headless contract exists |
| **6** | **Theme Infrastructure** | Theme contract definitions, `ThemeProvider`, theme merging/resolution, dark/light mode switching contracts, CSS Variable mapping (web) & theme context objects (native) | Hardcoded product brand copy or app-specific user preference persistence (e.g., backend/AsyncStorage calls) |
| **7** | **Design Tokens** | Raw and semantic design token definitions (color, typography, spacing, radius, elevation, motion) acting as the single visual source of truth | Runtime component logic, business-specific dashboard layouts, or third-party app assets |
| **8** | **Build Infrastructure** | `pnpm` workspace configuration, `Turborepo` task graph, TypeScript build config, JS/type emission, CSS bundling, and bundle-size verification (deferred to Phase 02/05) | Consumer application bundlers (Next.js/Metro app configs) or FlowPilot's own Java/Maven build configuration |
| **9** | **Testing Infrastructure** | Library unit tests, component interaction tests, accessibility assertions, type-level tests, and cross-platform isolation checks (deferred to Phase 02/06) | Consumer application end-to-end business tests or production backend integration suites |
| **10** | **Documentation Infrastructure** | Markdown specifications (`docs/00`–`08`), ADRs, component API docs, glossary, traceability registers, and documentation validation | Consumer product manuals or external proprietary app documentation |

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
        STYLED["Platform Styled Components (Web OR Native)"]
        ADAPT["Platform Interaction Adapters (Web OR Native)"]
        SHARED["Shared Foundations and Independent State Models"]
        THEME["Theme Contracts and Providers"]
        TOKENS["Shared Design Tokens"]
    end

    ROUTE --> STYLED
    BRAND --> THEME
    BRAND --> ADAPT
    STYLED --> ADAPT
    STYLED --> THEME
    ADAPT --> SHARED
    THEME --> TOKENS
    SHARED --> TOKENS
    BIZ -. "Passed via props / callbacks" .-> STYLED
    DATA -. "Passed via props / callbacks" .-> ADAPT
```

| Concern | EVRA UI Responsibility | Consumer Application Responsibility |
|---|---|---|
| **Domain Business Logic** | None — components remain domain-agnostic | Pricing rules, workflows, permissions, domain entities |
| **Data Fetching & Persistence** | None — accepts data via props and emits events/callbacks | REST/GraphQL calls, React Query/SWR, local/async storage |
| **Authentication & Authorization** | None — may render auth UI inputs/buttons | Login flows, token refresh, session management, route guards |
| **Application Routing** | Optional polymorphic/link props or navigation-agnostic triggers | Next.js Router, React Router, Expo Router, React Navigation |
| **Form & Validation Business Rules** | Visual input states (`invalid`, `disabled`, helper/error slots) and accessibility wiring | Domain validation schemas, submission handlers, API error mapping |
| **Brand Customization** | Theme contracts, token overrides, and selective headless primitives | Supplying brand palette/typography tokens and app-specific composed screens |
| **Server vs. Client Boundaries** | Documenting which EVRA UI exports require browser/client execution | Placing `'use client'` boundaries appropriately in Next.js App Router pages/wrappers |

---

## 4. Boundary Enforcement Rules for Future Phases

1. **No Business-Specific Components:** Components coupled to a single domain (e.g., proprietary finance ledgers, company-specific workflows, or illustrative domain widgets such as `ProductCard` referenced in `SRC-003` line 576) must never enter EVRA UI core packages (see `Q-021`).
2. **No Silent Cross-Platform Imports:** Build and lint rules (designed in Phase 02/06) must reject imports of web-only modules into shared or native layers, and native-only modules into shared or web layers.
3. **No Premature Public Exports:** Only symbols explicitly defined in Phase 04 component specifications and Phase 05 foundation specs may become part of EVRA UI's Public API.
4. **Workspace Isolation from FlowPilot:** EVRA UI artifacts remain strictly inside `evra-ui`; FlowPilot's Java/Maven project (`D:\learning\flowpilot`) remains completely untouched.
