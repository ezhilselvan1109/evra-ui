# EVRA UI Glossary

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-007` |
| **Title** | EVRA UI Glossary |
| **Version** | `1.2.1` |
| **Status** | `APPROVED` |
| **Approved Date** | `2026-12-16` |
| **Approved By** | Maintainer (`MANUAL` approval) |
| **Created Date** | `2026-12-16` |
| **Updated Date** | `2026-12-16` |
| **Purpose** | Establish standardized, unambiguous engineering and design-system terminology across all EVRA UI documentation and subsequent implementation phases. |
| **Scope** | Core architectural, UI library, component classification, cross-platform, design-system, accessibility, and governance terms used throughout EVRA UI. |
| **Related Documents** | [00-PROJECT-OVERVIEW.md](./00-PROJECT-OVERVIEW.md), [04-ARCHITECTURE-BASELINE.md](./04-ARCHITECTURE-BASELINE.md), [07-DOCUMENTATION-GOVERNANCE.md](./07-DOCUMENTATION-GOVERNANCE.md), [08-PROJECT-BOUNDARIES.md](./08-PROJECT-BOUNDARIES.md) |

---

## 1. Purpose of Standardized Terminology

Cross-platform UI ecosystems span web DOM semantics, React Native rendering, design tokens, state models, and monorepo tooling. Consistent terminology prevents ambiguity between specifications, ADRs, component APIs, and implementation tasks. All EVRA UI documents must use the definitions below.

---

## 2. Component & UI Architecture Terms

| Term | Definition |
|---|---|
| **Component** | A reusable, self-contained UI building block with a documented public API, defined interaction states, accessibility semantics, and verifiable behavior. |
| **Primitive** | A low-level, foundational building block (often headless or minimally styled) that implements core behavior, DOM/native semantics, or layout mechanics upon which higher-level components are composed. |
| **Headless Component** | An unstyled behavior/state layer (hook or primitive) encapsulating platform-independent state models, shared behavioral algorithms, or platform-scoped interaction/accessibility wiring without prescribing visual styling. |
| **Styled Component** | A visual component layer that binds a component contract or headless behavior to EVRA UI design tokens, theme values, and platform-specific styling (`CSS Modules + CSS Variables` on web, `StyleSheet` on native). |
| **Styled-Only (`STYLED_ONLY`)** | A Phase 04 component classification for components that primarily provide visual presentation and require no independent headless primitive. |
| **Styled with Basic Behavior (`STYLED_WITH_BASIC_BEHAVIOR`)** | A Phase 04 component classification for components with simple interaction or state behavior that does not justify exposing or maintaining a separate headless API. |
| **Headless and Styled (`HEADLESS_AND_STYLED`)** | A Phase 04 component classification for components with meaningful interaction, state management, accessibility, or composition requirements that benefit from separate headless and styled layers. |
| **Compound Component** | A component pattern composed of a parent root and coordinated sub-components (for example, `Root`, `Trigger`, `Content`) that share implicit state via context while giving consumers flexible structural composition. |
| **Composition** | The practice of combining smaller primitives, hooks, or sub-components—rather than deep monolithic prop configuration—to build complex UI patterns while preserving clean ownership boundaries. |
| **Controlled Component** | A component whose primary state (such as `value` or `open`) is owned by the consumer via props and updated through change callbacks, giving the caller full authority over state transitions. |
| **Uncontrolled Component** | A component that manages its own internal state after initialization (typically accepting an initial/default prop) while optionally notifying the consumer of changes. |
| **Design Variant** | A named visual or structural variation of a styled component (such as appearance, emphasis, or size) mapped to semantic design tokens rather than ad-hoc consumer overrides. |
| **Interaction State** | A transient or persistent condition of a component driven by user input or system status—such as `hover`, `focus-visible`, `active`/`pressed`, `disabled`, `selected`, `loading`, or `invalid`—that governs both behavior and visual presentation. |

---

## 3. Design System & Styling Terms

| Term | Definition |
|---|---|
| **Design System** | The unified ecosystem combining design tokens, theme contracts, component specifications, accessibility standards, usage guidelines, and reusable component implementations. |
| **Design Token** | A platform-agnostic, named representation of a visual design decision (such as color, typography, spacing, radius, elevation, or motion) that acts as the single source of truth across web CSS variables and native theme objects. |
| **Theme** | A structured collection of resolved token values conforming to the EVRA UI theme contract, enabling consistent visual modes (for example, light, dark, or brand variants) across applications. |
| **Theme Provider** | The runtime context component/mechanism responsible for supplying resolved theme tokens and configuration down a React or React Native component tree. |

---

## 4. Platform, Contract & Boundary Terms

| Term | Definition |
|---|---|
| **Component Contract** | The platform-independent specification of a component's responsibilities, props/types, events, state transitions, variants, and accessibility guarantees, from which platform implementations derive. |
| **Platform Adapter** | A platform-scoped implementation boundary that binds shared contracts, state models, or tokens to web-specific interactions (DOM focus, keyboard, pointer, WAI-ARIA) or native-specific interactions (touch/press, native accessibility props, `StyleSheet`) without leaking platform dependencies into shared layers. |
| **Web Runtime** | The browser/SSR execution environment targeting React DOM and Next.js applications, styled through CSS Modules and CSS Variables and governed by HTML/WAI-ARIA semantics. |
| **Native Runtime** | The mobile/native execution environment targeting React Native and Expo applications, styled through React Native `StyleSheet` and governed by native accessibility props and gesture/layout primitives. |
| **Public API** | The explicitly exported, semantically versioned surface of a package (components, hooks, types, tokens, theme utilities) guaranteed for JavaScript and TypeScript consumers; internal helpers outside this boundary are non-contractual. |
| **Package Boundary** | The strict separation of responsibilities, exports, and allowed dependencies between workspace packages in the EVRA UI monorepo, enforcing clean dependency direction and tree-shakeable consumption. |

---

## 5. Specification, Governance & Ecosystem Terms

| Term | Definition |
|---|---|
| **Accessibility** | The engineering discipline of ensuring every EVRA UI component is perceivable, operable, understandable, and robust across assistive technologies (keyboard navigation, screen readers, focus management, ARIA on web, native accessibility roles/labels on mobile). |
| **Component Registry** | A structured catalog/metadata index of EVRA UI components recording their IDs, categories (planned 50-category ecosystem across 8 domains pending `SRC-003` validation), classification, platform support, specification status, and readiness across phases. |
| **Taxonomy Domain** | One of the high-level functional groupings organizing component categories (reference ranges: Foundation `01–06`, Forms `07–14`, Navigation `15–17`, Data display `18–23`, Feedback `24–29`, Advanced layout `30–35`, Specialized `36–43`, Infrastructure `44–50`, subject to `SRC-003` validation). |
| **Project Availability** | Whether a source artifact exists in project materials accessible to the overall workflow (including maintainer/attachment repositories), tracked independently of coding-agent filesystem access. |
| **Agent Availability** | Whether the coding agent can genuinely read a source artifact within its execution environment before claiming inspection or extracting normative details. |
| **Component Specification** | A formal Phase 04 engineering document (`EVRA-COMP-xxx`) defining a component's classification, anatomy, props API, state model, tokens, accessibility rules, platform differences, and test requirements prior to code implementation. |
| **Architecture Decision Record (ADR)** | A versioned document (`EVRA-ADR-xxx`) capturing a significant architectural choice, its context, evaluated alternatives, rationale, trade-offs, and consequences. |
| **Monorepo** | A single version-controlled repository managed with `pnpm` workspaces and `Turborepo` that houses EVRA UI's shared foundation, platform packages, tooling, and documentation. |
| **Tree-Shaking** | Dead-code elimination performed by consumer bundlers so applications importing specific EVRA UI components do not bundle unused components or unrelated platform code. |
| **FlowPilot** | The sequential, specification-first, verification-gated task orchestration methodology governing how EVRA UI phases and engineering tasks (`EVRA-TASK-xxx`) are planned, executed, and verified. |
