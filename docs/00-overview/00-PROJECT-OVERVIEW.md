# EVRA UI — Project Overview

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-001` |
| **Title** | EVRA UI — Project Overview |
| **Version** | `1.5.0` |
| **Status** | `APPROVED` |
| **Approved Date** | `2026-12-16` |
| **Approved By** | Maintainer (`MANUAL` approval) |
| **Created Date** | `2026-12-16` |
| **Updated Date** | `2026-12-16` |
| **Purpose** | Serve as the primary entry point explaining what EVRA UI is, why it exists, its architectural baseline, scope, governance, and multi-phase roadmap. |
| **Scope** | High-level project overview for maintainers, contributors, architects, and AI engineering workflows across all EVRA UI phases. |
| **Related Documents** | [01-PROJECT-VISION-AND-MISSION.md](./01-PROJECT-VISION-AND-MISSION.md), [02-PRODUCT-SCOPE-AND-GOALS.md](./02-PRODUCT-SCOPE-AND-GOALS.md), [03-SOURCE-INPUT-REGISTER.md](./03-SOURCE-INPUT-REGISTER.md), [04-ARCHITECTURE-BASELINE.md](./04-ARCHITECTURE-BASELINE.md), [05-ASSUMPTIONS-AND-CONSTRAINTS.md](./05-ASSUMPTIONS-AND-CONSTRAINTS.md), [06-GLOSSARY.md](./06-GLOSSARY.md), [07-DOCUMENTATION-GOVERNANCE.md](./07-DOCUMENTATION-GOVERNANCE.md), [08-PROJECT-BOUNDARIES.md](./08-PROJECT-BOUNDARIES.md), [PHASE-00-COMPLETION-REPORT.md](./PHASE-00-COMPLETION-REPORT.md), [PHASE-00-REVIEW-REPORT.md](./PHASE-00-REVIEW-REPORT.md), [PHASE-00.2-SOURCE-RECONCILIATION-REPORT.md](./PHASE-00.2-SOURCE-RECONCILIATION-REPORT.md), [50-CATEGORY-TAXONOMY-VALIDATION.md](./50-CATEGORY-TAXONOMY-VALIDATION.md) |

---

## 1. What EVRA UI Is

**EVRA UI** is a planned, production-grade, cross-platform UI component library and design system authored in **TypeScript** inside a **`pnpm` + `Turborepo` monorepo**. It is designed to provide cohesive design tokens, theme contracts, headless interaction primitives, and styled UI components for both web and mobile applications.

> **Current Project Stage (Phase 00):** EVRA UI is in its foundational documentation and governance phase. No runtime packages, build configs, or UI components have been implemented yet.

---

## 2. Why EVRA UI Is Being Developed & The Problem It Solves

Product teams building across React web and React Native mobile frequently face one of two costly compromises:
1. **Fragmented Ecosystems:** Using completely unrelated UI libraries on web and mobile causes inconsistent visual branding, divergent component APIs, duplicated accessibility/state logic, and slower onboarding across teams.
2. **Leaky Universal Abstractions:** Forcing web DOM styling and React Native views through a single lowest-common-denominator runtime or heavy compiler introduces SSR friction, runtime overhead, or unnatural platform ergonomics.

EVRA UI solves this by establishing **shared platform-independent foundations** (design tokens, theme contracts, component contracts, and reusable behavioral logic) paired with **dedicated, idiomatic web and native component implementations**.

---

## 3. Intended Users

| User Group | Primary Needs Addressed by EVRA UI |
|---|---|
| **Application Developers (TypeScript & JavaScript)** | Predictable, well-typed, tree-shakeable components with consistent APIs across React, Next.js, React Native, and Expo |
| **Design System & Brand Teams** | Tokenized theming (`ThemeProvider`, CSS Variables, native theme objects) for light/dark modes and brand customization |
| **Accessibility-Focused Product Teams** | Built-in keyboard interactions, focus management, ARIA web semantics, and native accessibility props |
| **Library Contributors & AI Engineering Workflows** | Clear documentation, ADRs, component specifications, and verifiable task gates before implementation |

---

## 4. Product Vision & Core Capabilities

EVRA UI's vision is to deliver a maintainable, extensible, modular ecosystem with consistent developer ergonomics across platforms while honoring web and native runtime differences (see [01-PROJECT-VISION-AND-MISSION.md](./01-PROJECT-VISION-AND-MISSION.md) for full vision, mission, and design principles).

Planned core capabilities include:
* **Shared Design Tokens & Theme Contracts** synchronized across platforms.
* **Hybrid Component Architecture** offering both **headless** behavioral primitives and **styled** token-driven components.
* **Cross-Platform Coverage** spanning React, Next.js, React Native, and Expo.
* **First-Class TypeScript & JavaScript Support** via strict types and compiled JS distribution artifacts.
* **Specification-First Documentation** with full traceability from requirements through verification.

---

## 5. Supported Platforms

| Platform / Consumer | Role in EVRA UI | Styling / Runtime Mechanism |
|---|---|---|
| **React (Web)** | Core web component target | HTML/WAI-ARIA + CSS Modules + CSS Variables |
| **Next.js (Web / SSR / App Router)** | First-class web framework compatibility | Server-safe tokens/types + client-safe interactive components |
| **React Native (Mobile)** | Core native component target | Native primitives + React Native `StyleSheet` + native accessibility props |
| **Expo (Mobile)** | First-class native framework compatibility | Pure JS/TS + standard RN primitives (managed-workflow friendly) |
| **TypeScript Consumers** | Primary typed DX target | Strict `.d.ts` declarations and inferred variant/prop contracts |
| **JavaScript Consumers** | First-class non-TS consumer target | Clean transpiled JS outputs without requiring TS in consumer builds |

---

## 6. Approved Technology Baseline

The following baseline decisions are `APPROVED` (`SRC-001`, Section 3); detailed rationale and diagrams reside in [04-ARCHITECTURE-BASELINE.md](./04-ARCHITECTURE-BASELINE.md):

| Area | Approved Baseline |
|---|---|
| Implementation Language | TypeScript (supporting JS & TS consumers) |
| Monorepo & Tooling | Monorepo managed with `pnpm` workspaces and `Turborepo` |
| Web Stack | React with Next.js compatibility; `CSS Modules + CSS Variables` |
| Native Stack | React Native with Expo compatibility; `React Native StyleSheet` |
| Component Model | Hybrid: Headless + Styled |
| Design Architecture | Shared tokens and theme contracts |
| Engineering Workflow | Specification-first, sequential task-based development |

---

## 7. High-Level Architecture

```mermaid
flowchart TB
    subgraph SHARED["Shared Foundation (Platform-Independent)"]
        TOKENS["Design Tokens and Theme Schemas"]
        STATE["Contracts and Independent State Models"]
    end

    subgraph WEB["Web Platform Layer"]
        W_ADAPT["Web Interaction and A11y Adapters"]
        WEBCSS["CSS Modules and CSS Variables"]
        WEBCOMP["React and Next.js Components"]
        W_ADAPT --> WEBCOMP
        WEBCSS --> WEBCOMP
    end

    subgraph NATIVE["Native Platform Layer"]
        N_ADAPT["Native Interaction and A11y Adapters"]
        NATSS["React Native StyleSheet and Theme Resolver"]
        NATCOMP["React Native and Expo Components"]
        N_ADAPT --> NATCOMP
        NATSS --> NATCOMP
    end

    TOKENS --> WEBCOMP
    TOKENS --> NATCOMP
    STATE --> W_ADAPT
    STATE --> N_ADAPT
    STATE --> WEBCOMP
    STATE --> NATCOMP
```

### 7.1 Design System, Headless/Styled & Cross-Platform Strategy
* **Design System Responsibilities:** Own canonical design tokens, theme schemas, semantic interaction states, and visual variant contracts—never consumer application business logic (see [08-PROJECT-BOUNDARIES.md](./08-PROJECT-BOUNDARIES.md)).
* **Selective Hybrid Headless + Styled Strategy:** EVRA UI supports three component classifications decided per component in Phase 04 (`STYLED_ONLY`, `STYLED_WITH_BASIC_BEHAVIOR`, and `HEADLESS_AND_STYLED`), avoiding forced headless abstractions on simple visual primitives.
* **Cross-Platform Strategy:** Share platform-independent contracts, tokens, theme schemas, and pure state/behavioral logic; keep DOM focus/keyboard/WAI-ARIA/CSS Modules on web and touch/press/native accessibility/`StyleSheet` on native strictly separated across platform layers (authoritative details in [04-ARCHITECTURE-BASELINE.md](./04-ARCHITECTURE-BASELINE.md)).

---

## 8. Project Scope & Non-Goals

* **In Scope:** Component ecosystem, design tokens, theme system, headless behavior, styled components, web and native platforms, accessibility, documentation, testing, monorepo build/distribution, and developer tooling.
* **Non-Goals (Out of Scope):** Consumer domain business logic, backend API/auth/routing frameworks, non-React frameworks (Vue/Angular/Flutter), and runtime CSS-in-JS engines. Full scope boundaries and measurable targets are documented in [02-PRODUCT-SCOPE-AND-GOALS.md](./02-PRODUCT-SCOPE-AND-GOALS.md).

---

## 9. Development Philosophy & Documentation-First Methodology

EVRA UI operates under **specification-first, sequential, verification-gated development** aligned with **FlowPilot** governance rules ([07-DOCUMENTATION-GOVERNANCE.md](./07-DOCUMENTATION-GOVERNANCE.md)):
1. **Document Before Implementing:** Requirements, ADRs, foundation contracts, and component specifications precede code.
2. **Sequential Phase Gates:** Downstream phases depend on explicit `MANUAL` maintainer approval of upstream phases.
3. **Evidence Over Claims:** Every document, link, and future implementation task requires independent verification evidence.
4. **Reference-Informed Originality:** Mature OSS ecosystems (Material UI, Radix UI, Base UI, React Aria, React Native Paper, Tamagui) inform architectural analysis without blind copying.

---

## 10. Major Development Phases

The repository `docs/` hierarchy maps directly to EVRA UI's sequential development lifecycle:

| Phase | Directory | Focus | Current Status |
|---|---|---|---|
| **Phase 00** | `docs/00-overview/` | Project foundation, source audit, governance, architecture baseline | `APPROVED` (`2026-12-16`) |
| **Phase 01** | `docs/01-requirements/` | Functional/non-functional requirements (`EVRA-REQ-xxx`), target versions, a11y criteria | Reserved (`NOT_STARTED`) |
| **Phase 02** | `docs/02-architecture/` | ADRs (`EVRA-ADR-xxx`), monorepo package map, build/styling/SSR/native technical design | Reserved (`NOT_STARTED`) |
| **Phase 03** | `docs/03-component-catalogue/` | Planned 50-category component ecosystem across 8 domains (01–50), priority tiers, registry (`SRC-003` verified 8 domain ranges; 50-category enumeration `BLOCKED` / deferred to Milestone `M1` under `APPROVED` `Q-005`) | Reserved (`NOT_STARTED`) |
| **Phase 04** | `docs/04-component-specifications/` | Formal component specs (`EVRA-COMP-xxx`): APIs, states, tokens, a11y, platform diffs | Reserved (Not started) |
| **Phase 05** | `docs/05-foundation/` | Monorepo scaffolding specs, token/theme foundation, tooling setup | Reserved (Not started) |
| **Phase 06** | `docs/06-engineering-process/` | Coding standards, component implementation workflow, testing & CI/CD gates | Reserved (Not started) |
| **Phase 07** | `docs/07-planning/` | Task breakdowns (`EVRA-TASK-xxx`), FlowPilot manifests, release milestones | Reserved (Not started) |
| **Phase 08** | `docs/08-audit/` | Phase completion audits, traceability verification, release readiness checks | Reserved (Not started) |

---

## 11. Project Success Criteria

EVRA UI succeeds when:
1. Every architectural choice and component API is traceable from documented sources through specifications and verified tests.
2. Web (React, Next.js) and native (React Native, Expo) consumers install clean, tree-shakeable packages with zero cross-platform runtime leakage.
3. TypeScript and JavaScript developers experience consistent, accessible, well-documented components across platforms.
4. All phase deliverables pass independent verification and maintainer review (full measurable goals in [02-PRODUCT-SCOPE-AND-GOALS.md](./02-PRODUCT-SCOPE-AND-GOALS.md)).

---

## 12. Related Documents (Phase 00 Suite)

| Document ID | File | Purpose |
|---|---|---|
| `EVRA-DOC-001` | [00-PROJECT-OVERVIEW.md](./00-PROJECT-OVERVIEW.md) | Primary project entry point (this document) |
| `EVRA-DOC-002` | [01-PROJECT-VISION-AND-MISSION.md](./01-PROJECT-VISION-AND-MISSION.md) | Product & engineering vision, mission, principles, DX & quality goals |
| `EVRA-DOC-003` | [02-PRODUCT-SCOPE-AND-GOALS.md](./02-PRODUCT-SCOPE-AND-GOALS.md) | In-scope capabilities, non-goals, measurable goals |
| `EVRA-DOC-004` | [03-SOURCE-INPUT-REGISTER.md](./03-SOURCE-INPUT-REGISTER.md) | Source inventory, classification, traceability, missing input disclosure |
| `EVRA-DOC-005` | [04-ARCHITECTURE-BASELINE.md](./04-ARCHITECTURE-BASELINE.md) | Approved baseline architecture, diagrams, rationales, reference strategy |
| `EVRA-DOC-006` | [05-ASSUMPTIONS-AND-CONSTRAINTS.md](./05-ASSUMPTIONS-AND-CONSTRAINTS.md) | Assumptions, technical/platform/process constraints, open questions |
| `EVRA-DOC-007` | [06-GLOSSARY.md](./06-GLOSSARY.md) | Standardized EVRA UI engineering & design-system glossary |
| `EVRA-DOC-008` | [07-DOCUMENTATION-GOVERNANCE.md](./07-DOCUMENTATION-GOVERNANCE.md) | Document IDs, SemVer, statuses, metadata schema, traceability rules |
| `EVRA-DOC-009` | [08-PROJECT-BOUNDARIES.md](./08-PROJECT-BOUNDARIES.md) | Domain ownership matrix and library vs. consumer app boundaries |
| `EVRA-DOC-010` | [PHASE-00-COMPLETION-REPORT.md](./PHASE-00-COMPLETION-REPORT.md) | Phase 00 audit summary, validation evidence, and review readiness |
| `EVRA-DOC-011` | [PHASE-00-REVIEW-REPORT.md](./PHASE-00-REVIEW-REPORT.md) | Phase 00.1 independent review, source reconciliation, and corrections report |
| `EVRA-DOC-012` | [PHASE-00.2-SOURCE-RECONCILIATION-REPORT.md](./PHASE-00.2-SOURCE-RECONCILIATION-REPORT.md) | Phase 00.2 source availability reconciliation, historical proposal tracking, and taxonomy validation status |
| `EVRA-DOC-013` | [50-CATEGORY-TAXONOMY-VALIDATION.md](./50-CATEGORY-TAXONOMY-VALIDATION.md) | Full extraction and validation of `UI Component Categories.txt` (`SRC-003`) 8-domain / 50-category taxonomy |
