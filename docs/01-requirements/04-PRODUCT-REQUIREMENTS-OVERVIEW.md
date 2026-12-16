# Product Requirements Overview

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-017` |
| **Title** | Product Requirements Overview |
| **Version** | `1.0.1` |
| **Status** | `APPROVED` |
| **Approved Date** | `2026-12-16` |
| **Approved By** | `Ezhil` |
| **Owner** | Requirements Engineering Lead & Senior Software Architect |
| **Created Date** | `2026-12-16` |
| **Updated Date** | `2026-12-16` |
| **Purpose** | Define EVRA UI's product-level capability pillars, supported environments, platform parity model (`SHARED`, `WEB_ONLY`, `NATIVE_ONLY`, `PLATFORM_ADAPTED`, `NOT_APPLICABLE`), and quality/documentation expectations. |
| **Scope** | High-level product requirements bridging Phase 00 vision/scope (`EVRA-DOC-002`, `003`) to detailed Phase 01 requirements (`EVRA-DOC-018`–`026`). |
| **Related Documents** | [01-PHASE-01-OVERVIEW.md](./01-PHASE-01-OVERVIEW.md), [05-FUNCTIONAL-REQUIREMENTS.md](./05-FUNCTIONAL-REQUIREMENTS.md), [08-NON-FUNCTIONAL-REQUIREMENTS.md](./08-NON-FUNCTIONAL-REQUIREMENTS.md), [09-PLATFORM-AND-COMPATIBILITY-REQUIREMENTS.md](./09-PLATFORM-AND-COMPATIBILITY-REQUIREMENTS.md), [14-REQUIREMENTS-TRACEABILITY-MATRIX.md](./14-REQUIREMENTS-TRACEABILITY-MATRIX.md) |

---

## 1. Product Capabilities Summary

| Capability ID | Capability Area | Product-Level Requirement Summary | Authoritative Detail Doc |
|---|---|---|---|
| `CAP-001` | **Cross-Platform Component Ecosystem** | Provide a cohesive, categorized UI component library spanning 8 planned domains (`01–50`, enumeration deferred to Phase 03 `M1` per `Q-005`) using selective 3-tier architecture | `EVRA-DOC-018`, `EVRA-DOC-019` |
| `CAP-002` | **Unified Design Tokens & Theming** | Synchronize visual design via platform-agnostic design tokens and theme schemas driving CSS Variables on web and `StyleSheet` theme objects on native | `EVRA-DOC-018`, `EVRA-DOC-020` |
| `CAP-003` | **Reusability & Composition** | Support composable sub-components, shared state models, and selective headless primitives without forcing unnecessary wrappers onto simple visual components | `EVRA-DOC-018`, `EVRA-DOC-019` |
| `CAP-004` | **API & Visual Consistency** | Enforce uniform prop conventions (`variant`, `size`, `disabled`), controlled/uncontrolled patterns, and tokenized styling across all categories | `EVRA-DOC-019`, `EVRA-DOC-020` |
| `CAP-005` | **Extensibility & Customization** | Enable multi-level customization via theme overrides, platform style escape hatches, and headless behavior reuse | `EVRA-DOC-018`, `EVRA-DOC-020` |
| `CAP-006` | **Accessibility by Default** | Ship WAI-ARIA/keyboard/focus-managed web components and VoiceOver/TalkBack-compatible native components grounded in official accessibility standards | `EVRA-DOC-023` |
| `CAP-007` | **Developer Experience (TS & JS)** | Deliver strict TypeScript types, JavaScript-consumable outputs, editor IntelliSense, actionable diagnostics, and tree-shakeable imports | `EVRA-DOC-021`, `EVRA-DOC-024` |
| `CAP-008` | **Documentation & Verification** | Back every component and theme contract with specification-first API docs, platform notes, examples, and automated verification gates | `EVRA-DOC-025`, `EVRA-DOC-026` |

---

## 2. Supported Environments

EVRA UI must support:
* **Web Runtimes:** React applications and Next.js applications (including SSR and App Router client/server boundary awareness) across modern evergreen desktop and mobile browsers (`EVRA-DOC-022`).
* **Native Runtimes:** React Native applications and Expo applications (targeting managed-workflow compatibility unless explicitly isolated in a future ADR) across iOS and Android (`EVRA-DOC-022`).
* **Consumer Languages:** First-class TypeScript consumers (`.d.ts` type safety) and standard JavaScript consumers (compiled JS without consumer TS setup).
* *(Exact minimum version ranges for Node.js, React, Next.js, React Native, and Expo remain open under `Q-001`, `Q-011`, and `Q-012`.)*

---

## 3. Platform Parity Model & Boundaries

EVRA UI explicitly rejects forcing identical runtime behavior where web and mobile platforms diverge. Every requirement in Phase 01 is classified using the five-state parity model:

| Parity Classification | Meaning | Architectural Enforcement |
|---|---|---|
| **`SHARED`** | Identical conceptual contract, token schema, or pure state logic across web and native | Authored in platform-independent shared layers with zero `react-dom` or `react-native` imports |
| **`WEB_ONLY`** | Browser/DOM/SSR capability applicable exclusively to React & Next.js | Isolated inside Web platform layers (`CSS Modules`, `CSS Variables`, DOM/ARIA) |
| **`NATIVE_ONLY`** | Mobile/RN capability applicable exclusively to React Native & Expo | Isolated inside Native platform layers (`StyleSheet`, `Pressable`, RN accessibility props) |
| **`PLATFORM_ADAPTED`** | Shared user/product intent realized through distinct idiomatic web and native implementations | Shared contract + separated Web and Native adapters/components |
| **`NOT_APPLICABLE`** | Capability does not apply to the target context | Explicitly documented as excluded |

### Explicit Platform Parity Boundaries
1. **No CSS Cascade on Native:** Web CSS Variables and CSS Modules do not exist in React Native; native achieves parity through resolved JS theme objects and `StyleSheet`.
2. **No DOM Focus/Keyboard Model on Mobile:** Browser `:focus-visible`, tab order, and `keydown` shortcuts apply to web; native uses press interactions, native focus where supported, and screen-reader traversal.
3. **No React Native Imports in Web Bundles (and Vice Versa):** Consumer bundlers (Webpack/Vite/Next.js vs. Metro) must never pull incompatible platform runtimes.
4. **Consumer App Ownership Preserved:** Routing, API data fetching, authentication, and domain business logic remain outside EVRA UI (`EVRA-DOC-009`).
