# Developer Experience Requirements

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-024` |
| **Title** | Developer Experience Requirements |
| **Version** | `1.2.0` |
| **Status** | `APPROVED` |
| **Approved Date** | `2026-12-16` |
| **Approved By** | `Ezhil` |
| **Owner** | Developer Experience Lead & Requirements Lead |
| **Created Date** | `2026-12-16` |
| **Updated Date** | `2026-12-16` |
| **Purpose** | Define verifiable developer experience requirements (`DXR-001`–`DXR-014`) for library consumers and contributors across installation, imports, TS/JS support, IntelliSense, docs, errors, customization, contributions, upgrades, and platform usage. |
| **Scope** | Consumer and contributor ergonomics; package names (`Q-002`) and exact export maps (`Q-010`) remain open Phase 02 ADR decisions. |
| **Related Documents** | [03-USER-PERSONAS-AND-USE-CASES.md](./03-USER-PERSONAS-AND-USE-CASES.md), [05-FUNCTIONAL-REQUIREMENTS.md](./05-FUNCTIONAL-REQUIREMENTS.md), [08-NON-FUNCTIONAL-REQUIREMENTS.md](./08-NON-FUNCTIONAL-REQUIREMENTS.md), [12-DOCUMENTATION-AND-TESTING-REQUIREMENTS.md](./12-DOCUMENTATION-AND-TESTING-REQUIREMENTS.md), [14-REQUIREMENTS-TRACEABILITY-MATRIX.md](./14-REQUIREMENTS-TRACEABILITY-MATRIX.md) |

---

## 1. Open Package Naming & Export Map Guardrail

Per `Q-002`, `Q-003`, and `Q-010`, Phase 01 does **not** finalize npm scope names (`@evra-ui/*` or alternatives) or package export-map granularity. Requirements below specify observable developer outcomes regardless of final Phase 02 package topology.

---

## 2. Developer Experience Requirements (`DXR-001`–`DXR-014`)

| ID | DX Area | Requirement Statement | Origin | Priority | Platform | Dependencies | Acceptance Criteria | Verification | Status |
|---|---|---|---|---|---|---|---|---|---|
| `DXR-001` | **Streamlined Installation** | Consumers MUST be able to install EVRA UI for React, Next.js, React Native, or Expo using standard package managers (`pnpm`, `npm`, `yarn`) with clear peer-dependency instructions. | `SOURCE_MATERIAL` (`SRC-002` L58, L149) | `P0` | `PLATFORM_ADAPTED` | `Q-002`, `Q-001` | Installation guides and peer-dependency checks pass in clean React, Next.js, RN, and Expo templates. | `DEMONSTRATION` | `APPROVED` |
| `DXR-002` | **Predictable Import Ergonomics** | Consumer imports MUST use intuitive, documented package entry points (finalized in `Q-002`/`Q-010`) without requiring consumers to reach into deep internal `dist/` or `src/` paths. | `APPROVED_PROJECT_BASELINE` (`EVRA-DOC-009`, `FR-005`) | `P0` | `SHARED` | `Q-002`, `Q-010` | Configured public package entry mechanism (decided under `Q-002`/`Q-010`/`Q-013`) and docs align 100% with zero internal deep-path workarounds needed. | `INSPECTION` | `APPROVED` |
| `DXR-003` | **Zero-Friction TypeScript Support** | TypeScript consumers MUST get complete `.d.ts` declarations, strict prop validation, and clean generic inference (`CBR-016`) out of the box. | `APPROVED_PROJECT_BASELINE` (`EVRA-DOC-005`) | `P0` | `SHARED` | `FR-046`, `NFR-025` | Strict TS consumer fixture builds cleanly with zero manual `@types/*` shims. | `TEST` | `APPROVED` |
| `DXR-004` | **Clean JavaScript Consumability** | Plain JavaScript consumers MUST be able to import components, hooks, and themes with sensible runtime defaults and zero TypeScript compilation steps. | `APPROVED_PROJECT_BASELINE` (`EVRA-DOC-005`) | `P0` | `SHARED` | `FR-046`, `PLR-015` | Plain JS React and Expo demo projects build and run cleanly. | `TEST` | `APPROVED` |
| `DXR-005` | **Rich Editor IntelliSense** | Public TypeScript interfaces, component props, and hook signatures MUST include concise JSDoc comments (description + default value) so VS Code / IDE hovers display inline guidance. | `ENGINEERING_RECOMMENDATION` | `P1` | `SHARED` | `CBR-004`, `NFR-025` | Inspection confirms public props carry JSDoc comments and IDE hover metadata survives `.d.ts` bundling. | `INSPECTION` | `APPROVED` |
| `DXR-006` | **Self-Sufficient Component Docs** | Every public component MUST have searchable, structured API and usage documentation so developers can adopt it without reading library source code (`DTR-001`–`005`). | `APPROVED_PROJECT_BASELINE` (`EVRA-DOC-002` Sec. 6) | `P1` | `SHARED` | `FR-044`, `DTR-001` | Docs audit verifies overview, props table, states, accessibility, and platform notes for every stable component. | `INSPECTION` | `APPROVED` |
| `DXR-007` | **Copy-Paste Ready Examples** | Documentation MUST provide complete, type-checked usage examples separately labeled for Web (React/Next.js) and Native (React Native/Expo) where platform differences apply. | `SOURCE_MATERIAL` (`SRC-002` L32; `SRC-003` L721) | `P1` | `PLATFORM_ADAPTED` | `FR-044`, `CBR-015` | Examples compile cleanly against public package types in CI doc-checks. | `TEST` | `APPROVED` |
| `DXR-008` | **Actionable Error & Warning Messages** | Development-time errors and warnings (missing parent compound root, invalid controlled/uncontrolled switch, missing accessible label on icon button) MUST clearly explain the cause and fix. | `ENGINEERING_RECOMMENDATION` | `P1` | `SHARED` | `CBR-003`, `CBR-012`, `NFR-026` | Negative tests confirm error messages name the component and actionable remediation. | `TEST` | `APPROVED` |
| `DXR-009` | **Progressive Customization Path** | Consumers MUST experience a smooth progression from zero-config defaults -> theme token overrides -> `className`/`style` overrides -> headless primitives (`HEADLESS_AND_STYLED`) without abrupt rewrites. | `APPROVED_PROJECT_BASELINE` (`EVRA-DOC-002` Sec. 5) | `P1` | `PLATFORM_ADAPTED` | `FR-033`, `FR-040`, `TSR-005` | Guides and integration examples demonstrate all customization tiers cleanly. | `DEMONSTRATION` | `APPROVED` |
| `DXR-010` | **Predictable Local Dev & HMR Behavior** | Importing EVRA UI components and CSS Modules SHOULD preserve Next.js Fast Refresh and Expo Hot Module Replacement (HMR) state without full-page reload regressions during style/component edits (minor full-reload edge cases acceptable for root provider schema changes). | `ENGINEERING_RECOMMENDATION` | `P2` | `PLATFORM_ADAPTED` | `PLR-002`, `PLR-009` | Dev-server smoke checks in Next.js and Expo confirm component/style edits trigger Fast Refresh cleanly without full reload. | `DEMONSTRATION` | `PROPOSED` |
| `DXR-011` | **Clear Contributor Workflow** | Contributors MUST have documented monorepo setup steps (`pnpm` + `Turborepo`), spec-first templates (`EVRA-COMP-xxx`), folder conventions, and local verification commands. | `APPROVED_PROJECT_BASELINE` (`EVRA-DOC-008`, `SRC-003` Sec. 3, 7) | `P1` | `SHARED` | `FR-043`, `FR-047` | Contributor guide walkthrough enables a fresh workspace clone to run lint/typecheck/test cleanly. | `DEMONSTRATION` | `APPROVED` |
| `DXR-012` | **Fast Contributor Feedback Loop** | Contributors working on one package or component MUST be able to run targeted unit/type tests incrementally via `pnpm` filters and `Turborepo` caching without running unrelated full-repo suites locally. | `ENGINEERING_RECOMMENDATION` | `P1` | `SHARED` | `NFR-009`, `FR-047` | Filtered package test command runs and isolates target package verification cleanly. | `DEMONSTRATION` | `APPROVED` |
| `DXR-013` | **Transparent Upgrade Experience** | Consumers upgrading across minor or major versions MUST receive concise release notes, deprecation warnings in dev, and step-by-step migration guides (`RCR-004`–`006`). | `APPROVED_PROJECT_BASELINE` (`EVRA-DOC-002` Sec. 8) | `P1` | `SHARED` | `NFR-029` | Every release containing breaking changes or deprecations includes a published migration guide (`RCR-004`–`RCR-006`). | `INSPECTION` | `APPROVED` |
| `DXR-014` | **Explicit Platform-Specific Usage Guidance** | Documentation MUST give clear platform recipes (Next.js `'use client'` boundaries, CSS import setup, Expo Metro setup, native `SafeArea`/text handling) to eliminate setup guesswork. | `APPROVED_PROJECT_BASELINE` (`EVRA-DOC-005`, `009`) | `P1` | `PLATFORM_ADAPTED` | `PLR-005`, `PLR-009`, `PLR-012` | Setup guides cover React SPA, Next.js SSR/Client boundaries, bare React Native, and Expo explicitly. | `INSPECTION` | `APPROVED` |
