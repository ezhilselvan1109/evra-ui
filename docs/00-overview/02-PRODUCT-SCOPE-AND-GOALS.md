# Product Scope and Goals

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-003` |
| **Title** | Product Scope and Goals |
| **Version** | `1.4.0` |
| **Status** | `APPROVED` |
| **Approved Date** | `2026-12-16` |
| **Approved By** | Maintainer (`MANUAL` approval) |
| **Created Date** | `2026-12-16` |
| **Updated Date** | `2026-12-16` |
| **Purpose** | Define what capabilities are in scope and out of scope for EVRA UI, and establish measurable project goals and phase-level success criteria. |
| **Scope** | Product-level capability boundaries and success criteria for the EVRA UI ecosystem; detailed architectural boundaries are in [08-PROJECT-BOUNDARIES.md](./08-PROJECT-BOUNDARIES.md). |
| **Related Documents** | [00-PROJECT-OVERVIEW.md](./00-PROJECT-OVERVIEW.md), [01-PROJECT-VISION-AND-MISSION.md](./01-PROJECT-VISION-AND-MISSION.md), [03-SOURCE-INPUT-REGISTER.md](./03-SOURCE-INPUT-REGISTER.md), [05-ASSUMPTIONS-AND-CONSTRAINTS.md](./05-ASSUMPTIONS-AND-CONSTRAINTS.md), [08-PROJECT-BOUNDARIES.md](./08-PROJECT-BOUNDARIES.md), [50-CATEGORY-TAXONOMY-VALIDATION.md](./50-CATEGORY-TAXONOMY-VALIDATION.md) |

---

## 1. Scope Governance Notice

All items listed under **In Scope** represent **planned** deliverables across EVRA UI's sequential engineering phases (Phase 00 through Phase 08). As of Phase 00, **none of these runtime packages or UI components are implemented yet**; this phase establishes the foundational overview documentation only.

---

## 2. In Scope

| Scope Area | Planned Capability Description | Target Phase(s) |
|---|---|---|
| **Component Ecosystem** | Planned 50-category reusable UI component library across 8 domains built from formal specifications (`SRC-003` verified 8 domains; 50-category enumeration `BLOCKED` / deferred to Phase 03 Milestone `M1` under `APPROVED` `Q-005` — see [50-CATEGORY-TAXONOMY-VALIDATION.md](./50-CATEGORY-TAXONOMY-VALIDATION.md)) | Phase 03–06 |
| **Design Tokens** | Platform-agnostic token definitions (color, typography, spacing, radius, elevation, motion) mapped to web CSS variables and native theme objects | Phase 02, 05+ |
| **Theme System** | Shared theme contracts, theme resolution utilities, and `ThemeProvider` abstractions supporting light/dark and custom theme overrides | Phase 02, 05+ |
| **Headless Behavior** | Platform-independent state models and platform-scoped interaction adapters applied selectively to `HEADLESS_AND_STYLED` components (not forced onto `STYLED_ONLY` or `STYLED_WITH_BASIC_BEHAVIOR` components) | Phase 02, 04–06 |
| **Styled Components** | Token-driven styled components across `STYLED_ONLY`, `STYLED_WITH_BASIC_BEHAVIOR`, and `HEADLESS_AND_STYLED` tiers | Phase 04–06 |
| **Web Platform** | React web components compatible with standard React SPAs and Next.js applications using `CSS Modules + CSS Variables` | Phase 02, 04–06 |
| **Native Platform** | React Native components compatible with bare React Native and Expo applications using `React Native StyleSheet` | Phase 02, 04–06 |
| **Accessibility** | Built-in keyboard navigation, DOM focus management, WAI-ARIA roles/attributes (web), and native accessibility props/roles (mobile) | Phase 01, 04–06 |
| **Component Documentation** | Specification-first component docs covering classifications, APIs, variants, states, accessibility, platform notes, and usage guidance | Phase 00–06 |
| **Testing Infrastructure** | Automated unit, component interaction, accessibility, type-checking, and cross-platform verification suites | Phase 02, 06+ |
| **Build and Distribution** | Monorepo build orchestration (`pnpm` + `Turborepo`) producing JS and TypeScript declaration outputs (exact ESM/CJS strategy deferred to Phase 02) | Phase 02, 05–07 |
| **Developer Tooling** | Linting, formatting, documentation validation, and FlowPilot-aligned sequential task/verification tooling within `evra-ui` | Phase 00, 05–07 |

---

## 3. Out of Scope (Non-Goals & Deferred Capabilities)

The following items are **explicitly excluded** from the EVRA UI component library's initial scope or deferred until a dedicated future ADR approves them:

| Excluded / Deferred Item | Classification | Rationale |
|---|---|---|
| **Application Business Logic & Domain State** | Out of Scope (Permanent) | EVRA UI provides UI primitives and components, not domain workflows, state stores, or business rules belonging to consumer applications (see [08-PROJECT-BOUNDARIES.md](./08-PROJECT-BOUNDARIES.md)). |
| **Backend API Clients, Routing & Auth Services** | Out of Scope (Permanent) | Data fetching, HTTP clients, application routing, and authentication backends are consumer responsibilities. |
| **Framework-Agnostic Web Components / Vue / Angular / Flutter** | Out of Scope (Initial) | Approved baseline targets React/Next.js and React Native/Expo only (`SRC-001`). Supporting other frameworks would require a major future ADR. |
| **Runtime CSS-in-JS Engines (e.g., Styled-Components / Emotion)** | Out of Scope (Approved Baseline) | Web styling is standardized on `CSS Modules + CSS Variables`; native styling uses `React Native StyleSheet`. |
| **Full WYSIWYG / Rich-Text Editors, Data Visualization Suites, or Mapping SDKs** | Deferred (`DEFERRED`) | Specialized complex domains are excluded from the core foundational library unless explicitly prioritized in Phase 03 (`docs/03-component-catalogue/`) via an approved specification. |
| **Visual Design-Tool Plugins (Figma Sync Automation)** | Deferred (`DEFERRED`) | Helpful in mature design systems, but outside the core library foundation unless scheduled in later planning. |
| **Implementation Files During Phase 00** | Out of Scope (Phase 00) | Phase 00 is strictly documentation-only; no code, `package.json`, `tsconfig.json`, or build scripts may be created now. |

---

## 4. Measurable Project Goals and Success Criteria

| Goal ID | Goal Area | Measurable Target | Verification Stage |
|---|---|---|---|
| `GOAL-001` | **Documentation Governance** | 100% of Phase 00–08 documents carry valid `EVRA-DOC-xxx` metadata, pass relative-link checks, and maintain traceable source links. | Phase 00 & continuous audit (`docs/08-audit/`) |
| `GOAL-002` | **Specification Coverage** | Every implemented component has an approved `EVRA-COMP-xxx` specification prior to implementation code being authored. | Phase 04 & Phase 06 |
| `GOAL-003` | **Cross-Platform Parity & Isolation** | Shared contracts and tokens compile cleanly without platform leakage; web builds contain zero React Native runtime code and native builds contain zero DOM/CSS-module code. | Phase 05–07 CI checks |
| `GOAL-004` | **TypeScript & JS Consumability** | All public packages compile cleanly under strict TypeScript, emit valid `.d.ts` declarations, and are importable from standard JavaScript consumer projects. | Phase 05–07 build & integration tests |
| `GOAL-005` | **Accessibility Compliance** | Every interactive component specification and implementation passes documented keyboard, focus, and ARIA/native accessibility test criteria. | Phase 04 & Phase 06 |
| `GOAL-006` | **Framework Compatibility** | Verified integration smoke tests pass on target React, Next.js, React Native, and Expo consumer setups. | Phase 06–07 |
| `GOAL-007` | **Independent Verification Discipline** | Zero tasks marked complete without executed verification commands and recorded evidence per FlowPilot governance. | All phases |

*Note: Exact numeric thresholds (such as bundle size budgets, test coverage percentages, and minimum framework versions) remain deferred to Phase 01 (`docs/01-requirements/`) and Phase 02 (`docs/02-architecture/`). Both `SRC-002` and `SRC-003` in `docs/resource/` have now been inspected; under `APPROVED` decision `Q-005` (`2026-12-16`), authoring and validating all 50 individual category names and descriptions is deferred to `Phase 03 -> Milestone M1 -> docs/03-component-catalogue/` while preserving the 8 verified domain ranges (`01–50`).*
