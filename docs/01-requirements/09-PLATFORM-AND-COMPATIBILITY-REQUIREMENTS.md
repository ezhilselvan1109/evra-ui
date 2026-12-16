# Platform and Compatibility Requirements

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-022` |
| **Title** | Platform and Compatibility Requirements |
| **Version** | `1.1.0` |
| **Status** | `IN_REVIEW` |
| **Owner** | Cross-Platform Architect & Requirements Lead |
| **Created Date** | `2026-12-16` |
| **Updated Date** | `2026-12-16` |
| **Purpose** | Specify Web (React, Next.js, DOM, SSR/hydration), Native (React Native, Expo, Metro), and Shared (TS/JS, public API parity, platform entry points) compatibility requirements (`PLR-001`–`PLR-018`) without inventing unresolved version floors. |
| **Scope** | Runtime compatibility, SSR/hydration, bundler behavior, and cross-platform entry-point separation; exact minimum version ranges remain open (`Q-001`, `Q-011`, `Q-012`). |
| **Related Documents** | [04-ARCHITECTURE-BASELINE.md](../00-overview/04-ARCHITECTURE-BASELINE.md), [05-ASSUMPTIONS-AND-CONSTRAINTS.md](../00-overview/05-ASSUMPTIONS-AND-CONSTRAINTS.md), [08-NON-FUNCTIONAL-REQUIREMENTS.md](./08-NON-FUNCTIONAL-REQUIREMENTS.md), [10-ACCESSIBILITY-REQUIREMENTS.md](./10-ACCESSIBILITY-REQUIREMENTS.md), [14-REQUIREMENTS-TRACEABILITY-MATRIX.md](./14-REQUIREMENTS-TRACEABILITY-MATRIX.md) |

---

## 1. Unresolved Version Range Notice

Per `EVRA-DOC-006`, exact minimum supported version ranges for **Node.js (`Q-011`)**, **React & React Native (`Q-001`)**, and **Next.js & Expo (`Q-012`)** remain **open decisions** for maintainer/Phase 02 ratification. Phase 01 specifies behavioral and compatibility guarantees without fabricating version numbers.

---

## 2. Web Platform Requirements (`PLR-001`–`PLR-007`)

| ID | Target | Requirement | Origin | Priority | Platform | Dependencies | Acceptance Criteria | Verification | Status |
|---|---|---|---|---|---|---|---|---|---|
| `PLR-001` | **React (Web)** | Web components MUST execute cleanly in client-rendered React DOM applications across the exact React version range ratified under `Q-001` (currently unresolved). | `APPROVED_PROJECT_BASELINE` (`EVRA-DOC-005`) | `P0` | `WEB_ONLY` | `Q-001` | React SPA integration test matching `Q-001` floor renders and interacts with core web components with zero React warnings. | `DEMONSTRATION` | `UNDER_REVIEW` |
| `PLR-002` | **Next.js** | Web components MUST support Next.js applications (router modes and SSR/RSC versions ratified under `Q-012`; currently unresolved). | `APPROVED_PROJECT_BASELINE` (`EVRA-DOC-005`) | `P0` | `WEB_ONLY` | `Q-012`, `FR-037` | Next.js demo build matching `Q-012` floor (`next build`) succeeds and renders interactive & static routes cleanly. | `DEMONSTRATION` | `UNDER_REVIEW` |
| `PLR-003` | **Browser Environments** | Web components MUST render and behave consistently across modern evergreen desktop and mobile browsers (Chromium, Firefox, WebKit/Safari) without proprietary browser-only extensions. | `ENGINEERING_RECOMMENDATION` | `P0` | `WEB_ONLY` | `FR-031` | Cross-browser smoke checks confirm core styling and DOM interaction across target engines. | `TEST` | `UNDER_REVIEW` |
| `PLR-004` | **DOM Behavior & Guarding** | Shared modules MUST never access `window`/`document`; web modules accessing DOM globals MUST guard browser-only calls inside client effects, event handlers, or runtime environment checks. | `APPROVED_PROJECT_BASELINE` (`EVRA-DOC-005`, `006`) | `P0` | `WEB_ONLY` | `FR-009`, `PLR-005` | Importing web components in a Node SSR environment does not throw `ReferenceError: window/document is not defined`. | `TEST` | `UNDER_REVIEW` |
| `PLR-005` | **SSR & Client Boundaries** | Interactive components using React client hooks MUST be safely usable across Next.js React Server Components / SSR boundaries (via `'use client'` strategy finalized in Phase 02 ADR), while pure tokens and types remain server-importable. | `APPROVED_PROJECT_BASELINE` (`EVRA-DOC-006` `ASM-006`, `CON-007`) | `P0` | `WEB_ONLY` | `FR-037`, `Q-012` | Next.js App Router tests confirm Server Components import tokens/types without error and Client boundaries render interactive components. | `TEST` | `UNDER_REVIEW` |
| `PLR-006` | **Hydration Consistency** | Server-rendered HTML output for web components MUST match initial client hydration output cleanly without hydration mismatch warnings, deterministic ID collisions, or layout/theme flash regressions. | `ENGINEERING_RECOMMENDATION` | `P0` | `WEB_ONLY` | `PLR-005`, `Q-015` | SSR + hydrate tests report `0` React hydration mismatch warnings across themed and interactive components (`useId` / SSR-safe IDs). | `TEST` | `UNDER_REVIEW` |
| `PLR-007` | **Browser Accessibility APIs** | Web components MUST rely on standard HTML5 semantics, DOM focus APIs, and WAI-ARIA attributes supported by browser accessibility trees. | `APPROVED_PROJECT_BASELINE` (`EVRA-DOC-005`) | `P0` | `WEB_ONLY` | `A11Y-001`–`A11Y-005`, `A11Y-007`–`A11Y-009` | Web accessibility audit confirms browser accessibility tree exposes expected roles, names, focus rings, and states. | `TEST` | `UNDER_REVIEW` |

---

## 3. Native Platform Requirements (`PLR-008`–`PLR-013`)

| ID | Target | Requirement | Origin | Priority | Platform | Dependencies | Acceptance Criteria | Verification | Status |
|---|---|---|---|---|---|---|---|---|---|
| `PLR-008` | **React Native** | Native components MUST build atop standard React Native primitives (`View`, `Text`, `Pressable`, `TextInput`, `Modal`, etc.) across the React Native version range ratified under `Q-001` (currently unresolved). | `APPROVED_PROJECT_BASELINE` (`EVRA-DOC-005`) | `P0` | `NATIVE_ONLY` | `Q-001`, `FR-032` | React Native integration suite matching `Q-001` floor renders and exercises core components on iOS and Android runtimes. | `DEMONSTRATION` | `UNDER_REVIEW` |
| `PLR-009` | **Expo Compatibility** | Core native components MUST work in Expo managed workflows across SDK versions ratified under `Q-012` without requiring custom native C++/Swift/Kotlin modules (`CON-008`). | `APPROVED_PROJECT_BASELINE` (`EVRA-DOC-005`, `006`) | `P0` | `NATIVE_ONLY` | `CON-008`, `Q-001`, `Q-012`, `FR-038` | Expo demo project matching `Q-012` floor bundles and runs core components without prebuild/native-module errors. | `DEMONSTRATION` | `UNDER_REVIEW` |
| `PLR-010` | **Native Interaction** | Native interactive components MUST use touch/press interaction primitives (`Pressable`, native gesture/scroll handlers) rather than simulated browser mouse/hover events. | `APPROVED_PROJECT_BASELINE` (`EVRA-DOC-005` Sec. 3.4) | `P0` | `NATIVE_ONLY` | `FR-012` | Native interaction tests verify press-in, press-out, `onPress`, and disabled suppression. | `TEST` | `UNDER_REVIEW` |
| `PLR-011` | **Native Accessibility** | Native components MUST expose React Native accessibility props (`accessible`, `accessibilityRole`, `accessibilityLabel`, `accessibilityState`, `accessibilityHint`) compatible with iOS VoiceOver and Android TalkBack. | `APPROVED_PROJECT_BASELINE` (`EVRA-DOC-006`) | `P0` | `NATIVE_ONLY` | `A11Y-012`–`A11Y-015` | Native tests assert expected `accessibility*` prop mappings on rendered host nodes. | `TEST` | `UNDER_REVIEW` |
| `PLR-012` | **Metro Bundler Compatibility** | Native packages and shared dependencies MUST resolve cleanly under React Native Metro bundler (accounting for `exports`/CommonJS/ESM resolution configured in Phase 02). | `SOURCE_MATERIAL` (`SRC-003` L740) | `P0` | `NATIVE_ONLY` | `Q-010`, `Q-013`, `Q-016` | Metro bundle build succeeds in Expo/RN test apps with `0` module-resolution errors and `0` DOM/CSS imports. | `DEMONSTRATION` | `UNDER_REVIEW` |
| `PLR-013` | **Native-Specific Rendering** | Native components MUST respect platform-specific rendering constraints (iOS vs. Android elevation/shadows, `SafeAreaView` awareness where applicable, native text wrapping inside `<Text>`). | `ENGINEERING_RECOMMENDATION` | `P1` | `NATIVE_ONLY` | `PLR-008`, `TSR-014` | Native render tests confirm zero raw-text-outside-`<Text>` errors and documented iOS/Android visual parity rules. | `TEST` | `UNDER_REVIEW` |

---

## 4. Shared Cross-Platform Requirements (`PLR-014`–`PLR-018`)

| ID | Target | Requirement | Origin | Priority | Platform | Dependencies | Acceptance Criteria | Verification | Status |
|---|---|---|---|---|---|---|---|---|---|
| `PLR-014` | **Pure Shared TypeScript Contracts** | Shared contract, token, theme-schema, and state-model modules MUST compile cleanly with zero `react-dom`, `dom`, or `react-native` type/runtime dependencies. | `APPROVED_PROJECT_BASELINE` (`EVRA-DOC-005` Sec. 2.5) | `P0` | `SHARED` | `FR-009`, `Q-003` | Shared package `tsconfig` omits `dom` lib (or proves zero DOM/RN imports via static check). | `ANALYSIS` | `UNDER_REVIEW` |
| `PLR-015` | **JavaScript Consumer Support** | Every published package MUST execute cleanly in plain JavaScript React/Next.js and React Native/Expo projects without TypeScript dependencies or syntax errors. | `APPROVED_PROJECT_BASELINE` (`EVRA-DOC-005`) | `P0` | `SHARED` | `FR-046`, `NFR-012` | Plain `.js`/`.jsx` consumer smoke tests pass on both web and native targets. | `TEST` | `UNDER_REVIEW` |
| `PLR-016` | **Cross-Platform Public API Consistency** | Components available on both web and native MUST align on component names, core semantic props (`variant`, `color`, `size`, `disabled`), and state models while documenting platform-specific differences. | `APPROVED_PROJECT_BASELINE` (`EVRA-DOC-005`, `CBR-015`) | `P0` | `PLATFORM_ADAPTED` | `FR-004`, `CBR-002`, `CBR-015` | Cross-platform spec reviews confirm shared core prop alignment across paired web/native components. | `INSPECTION` | `UNDER_REVIEW` |
| `PLR-017` | **Platform-Specific Entry Points** | Web and Native implementations MUST expose clearly separated entry points (or platform-scoped packages decided under `Q-002`, `Q-010`) so bundlers never pull cross-platform code. | `APPROVED_PROJECT_BASELINE` (`EVRA-DOC-005`, `FR-039`) | `P0` | `PLATFORM_ADAPTED` | `Q-002`, `Q-003`, `Q-010` | Bundle graphs confirm web entry imports zero RN code and native entry imports zero DOM/CSS code. | `ANALYSIS` | `UNDER_REVIEW` |
| `PLR-018` | **Node.js Tooling Floor Compliance** | Monorepo tooling (`pnpm`, `Turborepo`, build, and verification scripts) MUST document and enforce the minimum supported Node.js LTS version once ratified under `Q-011`. | `ENGINEERING_RECOMMENDATION` | `P1` | `SHARED` | `Q-011`, `FR-047` | Root config declares `engines.node` and CI runs against the ratified Node.js target. | `INSPECTION` | `UNDER_REVIEW` |
