# System Context and Boundaries

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-039` |
| **Title** | System Context and Boundaries |
| **Version** | `1.2.0` |
| **Status** | `APPROVED` |
| **Owner** | Principal Software Architect |
| **Reviewer** | Maintainer (`Ezhil` — Approved `2026-12-17`) |
| **Created Date** | `2026-12-16` |
| **Updated Date** | `2026-12-17` |
| **Purpose** | Define the EVRA UI system boundary, consumer and maintainer actors, target runtime environments, external runtime/dev/build dependencies, testing/documentation environments, and platform integration points. |
| **Scope** | Macro system boundary separating the published EVRA UI ecosystem from consuming applications, host frameworks, OS assistive technologies, and developer toolchains. |
| **Related Documents** | [08-PROJECT-BOUNDARIES.md](../00-overview/08-PROJECT-BOUNDARIES.md), [04-PRODUCT-REQUIREMENTS-OVERVIEW.md](../01-requirements/04-PRODUCT-REQUIREMENTS-OVERVIEW.md), [09-PLATFORM-AND-COMPATIBILITY-REQUIREMENTS.md](../01-requirements/09-PLATFORM-AND-COMPATIBILITY-REQUIREMENTS.md), [04-HIGH-LEVEL-SYSTEM-ARCHITECTURE.md](./04-HIGH-LEVEL-SYSTEM-ARCHITECTURE.md) |
| **Related Requirements** | `FR-016`, `FR-019`, `FR-037`–`039`, `FR-046`–`048`, `CBR-007`, `NFR-011`–`014`, `PLR-001`–`018`, `DXR-001`–`004` |

---

## 1. System Context Diagram

```mermaid
flowchart TB
    subgraph PEOPLE["Human & Process Actors"]
        MNT["Library Maintainers and Contributors"]
        JSDEV["JavaScript App Developers"]
        TSDEV["TypeScript App Developers"]
        DSYS["Design System / Theme Authors"]
        ATUSER["End Users and Assistive Tech (Screen Readers, Keyboard, Switch)"]
    end

    subgraph HOST["Consuming Application Environments (Outside EVRA UI Boundary)"]
        WEB_HOST["Web Apps: React SPA / Next.js (App & Pages Router) + DOM / Browsers"]
        NAT_HOST["Native Apps: React Native / Expo Managed + Metro + iOS / Android"]
        BIZ["App Routing, API Fetching, Auth, Validation Schemas, Domain Entities"]
    end

    subgraph EVRA["EVRA UI Published System Boundary (MIT)"]
        PUB_SH["Shared Contracts, Tokens & Theme Schema"]
        PUB_WEB["Web UI, Web Headless & CSS Variables/Modules"]
        PUB_NAT["Native UI, Native Headless & StyleSheet Theme Engine"]
        PUB_ICONS["Cross-Platform Icons"]
    end

    subgraph INFRA["Dev, Build, Verification & Distribution Toolchain (Outside Consumer Runtime)"]
        TOOL["pnpm + Turborepo + TypeScript + Bundler + Test Runners + Docs Portal"]
        REG["npm Registry (Distributable JS + .d.ts + CSS Tarballs)"]
    end

    MNT -->|"Specs, ADRs & Tests"| TOOL
    TOOL -->|"Publishes verified packages"| REG
    REG -->|"Installed as dependencies"| WEB_HOST
    REG -->|"Installed as dependencies"| NAT_HOST
    JSDEV --> WEB_HOST
    TSDEV --> WEB_HOST
    JSDEV --> NAT_HOST
    TSDEV --> NAT_HOST
    DSYS -->|"Theme tokens & overrides"| PUB_SH
    WEB_HOST --> PUB_WEB
    WEB_HOST --> PUB_SH
    WEB_HOST --> PUB_ICONS
    NAT_HOST --> PUB_NAT
    NAT_HOST --> PUB_SH
    NAT_HOST --> PUB_ICONS
    BIZ -. "Props, children & callbacks only" .-> WEB_HOST
    BIZ -. "Props, children & callbacks only" .-> NAT_HOST
    WEB_HOST -->|"WAI-ARIA & DOM Events"| ATUSER
    NAT_HOST -->|"VoiceOver & TalkBack Props"| ATUSER
```

---

## 2. Boundary Definitions

### 2.1 EVRA UI System Boundary (Inside Core Responsibility)
EVRA UI strictly owns:
1. **Shared Foundation:** Pure TypeScript component prop/state contracts, canonical raw & semantic design-token definitions, theme schema contracts, theme merge/validation utilities, and platform-independent state models (`FR-004`, `FR-009`, `FR-028`–`029`).
2. **Web Platform Layer:** Semantic HTML/DOM components, browser keyboard/pointer/focus adapters, WAI-ARIA role/state/announcement wiring, CSS Modules + `--evra-*` CSS Variables, and Next.js SSR/`'use client'` boundary safety (`FR-011`, `FR-031`, `FR-034`, `FR-037`).
3. **Native Platform Layer:** React Native primitive components, touch/press interaction adapters, iOS VoiceOver / Android TalkBack accessibility properties, Expo-compatible StyleSheet theme resolution, and Metro resolution safety (`FR-012`, `FR-032`, `FR-038`).
4. **Published Artifacts:** Compiled JS + strict `.d.ts` declarations + compiled web CSS + `package.json` export maps (`FR-046`, `RCR-007`).

### 2.2 Outside EVRA UI System Boundary (Consumer & External Ownership)
Explicitly excluded (`EVRA-DOC-009`, `CBR-007`, `FR-016`, `FR-019`, `FR-021`):
* **Application Business Logic & Domain Widgets:** Domain entities (`ProductCard` excluded per `Q-021`), REST/GraphQL fetching, auth sessions, form validation engines (e.g., Zod/Yup schemas), and deferred complex data suites (`ChartTooltip`, `EventCalendar`, `DataTable` per `FR-021`).
* **Routing & Navigation Engines:** Next.js Router, React Router, Expo Router, React Navigation (components accept `href`/callbacks/slots cleanly without coupling to router packages — `FR-016`).
* **Host Bundlers & App Compilers:** Consumer Webpack/Vite/Turbopack/Metro configs remain app-owned; EVRA UI supplies standard bundler-compatible artifacts (`PLR-002`, `PLR-012`).
* **User Input Sanitization & Security Headers:** Consumer apps sanitize untrusted rich text/URLs and enforce CSP (`EVRA-DOC-021` Sec. 4).

---

## 3. External Dependency Classification

| Dependency Category | Relationship to EVRA UI | Runtime vs. Dev/Build | Governance Constraint |
|---|---|---|---|
| **Peer Runtimes (`react`, `react-dom`, `react-native`, `expo` compatibility)** | Supplied once by consuming app (`peerDependencies`) | **Consumer Runtime** | Exact floors **`ACCEPTED`** in [ADR-002](./adr/ADR-002-runtime-compatibility-floors-and-peer-dependencies.md) (`Q-001`, `Q-012`, `v1.4.1`; `Officially Supported = NONE`, smoke-gated); avoids multiple React instances in bundle. |
| **External Third-Party Runtime Helpers** | Kept minimal/near-zero (`NFR-014`, `Q-009`) | **Consumer Runtime (Strict Gate)** | Only MIT-compatible, vulnerability-free, SSR/RN-safe utilities permitted if justified ([ADR-011](./adr/ADR-011-versioning-compatibility-and-supply-chain-governance.md)); **no** CSS-in-JS runtimes (`NFR-001`) and **no** mandatory native C++/Swift/Kotlin modules (`CON-008`). |
| **Monorepo & Build Toolchain (`pnpm`, `Turborepo`, TypeScript, Bundler)** | Repository dev/CI pipeline only (`devDependencies`) | **Dev / Build-Time Only** | Never enters consumer bundles (`EVRA-DOC-005` Sec. 5.2; [ADR-009](./adr/ADR-009-build-distribution-esm-cjs-and-package-exports.md)). |
| **Testing & Docs Environments (`Vitest`, Testing Library, `axe`, Playwright, `apps/docs` — Storybook Excluded)** | Internal verification and interactive showcase apps (`apps/docs`, `apps/nextjs-demo`, `apps/expo-demo`, `tooling/*`) | **Dev / Verification-Time Only** | Never shipped inside published npm library tarballs (`RCR-007`; [ADR-010](./adr/ADR-010-testing-documentation-and-ci-verification-architecture.md) `ACCEPTED`). |

---

## 4. Platform Integration Points

* **Web DOM Integration (`PLR-001`–`007`):** React event system, DOM `HTMLElement` refs, `:focus-visible`, CSS custom properties scoped to provider root or document theme host, React Portal target containers, and Next.js `'use client'` module boundaries for interactive exports.
* **Native Integration (`PLR-008`–`013`):** Core React Native primitives (`View`, `Text`, `Pressable`, `TextInput`, `Modal`), `StyleSheet.create` + memoized dynamic styles, `AccessibilityInfo` subscriptions/announcements, and Expo managed workflow compatibility without ejecting.
