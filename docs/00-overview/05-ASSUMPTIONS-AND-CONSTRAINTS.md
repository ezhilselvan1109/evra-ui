# Assumptions and Constraints

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-006` |
| **Title** | Assumptions and Constraints |
| **Version** | `1.0.0` |
| **Status** | `IN_REVIEW` |
| **Created Date** | `2026-12-16` |
| **Updated Date** | `2026-12-16` |
| **Purpose** | Record all confirmed and proposed project assumptions, technical/platform/architectural/documentation constraints, security and accessibility obligations, build considerations, and unresolved technical questions. |
| **Scope** | Cross-cutting assumptions, constraints, and open questions identified during Phase 00 across EVRA UI. |
| **Related Documents** | [03-SOURCE-INPUT-REGISTER.md](./03-SOURCE-INPUT-REGISTER.md), [04-ARCHITECTURE-BASELINE.md](./04-ARCHITECTURE-BASELINE.md), [07-DOCUMENTATION-GOVERNANCE.md](./07-DOCUMENTATION-GOVERNANCE.md), [08-PROJECT-BOUNDARIES.md](./08-PROJECT-BOUNDARIES.md), [PHASE-00-COMPLETION-REPORT.md](./PHASE-00-COMPLETION-REPORT.md) |

---

## 1. Confirmed Assumptions (`APPROVED`)

| ID | Assumption | Status | Source / Impact |
|---|---|---|---|
| `ASM-001` | EVRA UI targets both TypeScript and JavaScript consumer applications across web (React, Next.js) and native (React Native, Expo). | `APPROVED` | `SRC-001`; requires compiled JS outputs alongside `.d.ts` type declarations. |
| `ASM-002` | All core architectural baseline selections in [04-ARCHITECTURE-BASELINE.md](./04-ARCHITECTURE-BASELINE.md) (`pnpm`, Turborepo, TypeScript, CSS Modules + CSS Variables, RN `StyleSheet`, Hybrid Headless + Styled) remain authoritative unless formally changed by an ADR. | `APPROVED` | `SRC-001` Sec. 3. |
| `ASM-003` | EVRA UI is distributed under the MIT License as recorded in the repository root `LICENSE` file. | `APPROVED` | `SRC-005` (`LICENSE`). |
| `ASM-004` | Engineering execution follows sequential, specification-first, verification-gated phases aligned with FlowPilot discipline. | `APPROVED` | `SRC-001` Sec. 11; prevents premature code generation ahead of approved specs. |

---

## 2. Proposed Assumptions (`PROPOSED`)

These assumptions are reasonable working expectations for upcoming phases and **require explicit maintainer or ADR confirmation** before becoming binding:

| ID | Assumption | Status | Target Resolution Phase |
|---|---|---|---|
| `ASM-005` | Consumers will run modern React (18+ / 19+) and modern Node.js LTS tooling compatible with ESM-first dual-module packaging. | `PROPOSED` | Phase 01 (`docs/01-requirements/`) & Phase 02 (`docs/02-architecture/`) |
| `ASM-006` | Web consumers using Next.js App Router will import interactive EVRA UI components within Client Component boundaries (`'use client'`), while static tokens/types remain server-safe. | `PROPOSED` | Phase 02 ADR |
| `ASM-007` | Headless behavioral hooks and shared design tokens can be authored without importing `react-dom` or `react-native`, enabling pure-TypeScript unit testing. | `PROPOSED` | Phase 02 ADR |
| `ASM-008` | Architectural patterns from reference OSS libraries (`SRC-006`) will be evaluated individually via ADRs rather than adopted wholesale. | `PROPOSED` | Phase 02 (`docs/02-architecture/`) |

---

## 3. Constraints

### 3.1 Technical Constraints
| ID | Constraint | Status | Impact |
|---|---|---|---|
| `CON-001` | Implementation language for the library is strictly TypeScript. | `APPROVED` | Strict type modeling required for contracts, tokens, themes, and components. |
| `CON-002` | Monorepo orchestration is fixed to `pnpm` workspaces and `Turborepo`. | `APPROVED` | All build, lint, test, and package scripts (Phase 05+) must fit `pnpm` + `Turborepo` pipelines. |
| `CON-003` | Web styling is constrained to `CSS Modules + CSS Variables`; native styling is constrained to `React Native StyleSheet`. | `APPROVED` | Excludes runtime CSS-in-JS dependencies and requires separate styling pipelines per platform. |
| `CON-004` | Generated artifacts must remain usable by plain JavaScript consumers without requiring TypeScript compilation in consumer apps. | `APPROVED` | Packages must publish pre-transpiled JS alongside `.d.ts` declarations (designed in Phase 02/05). |

### 3.2 Platform Constraints
| ID | Constraint | Status | Impact |
|---|---|---|---|
| `CON-005` | Web DOM APIs (`window`, `document`, CSS selectors, `:hover`, `:focus-visible`, ARIA attributes) do not exist in React Native. | `APPROVED` | Web-specific interaction/styling logic must stay isolated in web packages/adapters. |
| `CON-006` | React Native (`View`, `Text`, `Pressable`, `StyleSheet`, `AccessibilityInfo`) does not support CSS cascade, CSS Variables natively, or DOM events. | `APPROVED` | Native theme resolution must translate shared tokens into JS style objects at runtime/theme context level. |
| `CON-007` | Next.js Server Components cannot execute React client hooks (`useState`, `useEffect`, `useContext`) or access browser globals. | `APPROVED` | Client-interactive components must respect Next.js client/server boundary rules. |
| `CON-008` | Expo managed workflow compatibility requires avoiding mandatory custom native C++/Swift/Kotlin modules for core UI components unless explicitly justified and isolated. | `PROPOSED` | Keeps core native components pure JS/TS + standard React Native primitives. |

### 3.3 Architectural & Process Constraints
| ID | Constraint | Status | Impact |
|---|---|---|---|
| `CON-009` | Platform-independent contracts, tokens, theme models, and reusable logic must be shared; web and native implementations must remain separate where platform behavior diverges. | `APPROVED` | Enforces unidirectional dependency flow from platform packages to shared foundation. |
| `CON-010` | Phase 00 is strictly documentation-only; creating `package.json`, `pnpm-workspace.yaml`, `turbo.json`, `tsconfig.json`, source files, or scripts is forbidden. | `APPROVED` | Prevents premature scaffolding before requirements and architecture phases are approved. |
| `CON-011` | FlowPilot's own Java/Maven repository (`D:\learning\flowpilot`) must never be altered by EVRA UI work. | `APPROVED` | Any future FlowPilot configuration for EVRA UI stays inside `evra-ui`. |

### 3.4 Documentation Constraints
| ID | Constraint | Status | Impact |
|---|---|---|---|
| `CON-012` | Only `docs/00-overview/` may be populated in Phase 00; `docs/01-requirements/` through `docs/08-audit/` must remain unpopulated until their phases. | `APPROVED` | Preserves sequential phase boundaries. |
| `CON-013` | Missing source inputs (`Creating a UI Library.txt`, `UI Component Categories.txt`) must be disclosed and never fabricated. | `APPROVED` | Component catalogue and source-specific rules remain open until inputs are provided. |

---

## 4. Security, Accessibility & Build Considerations

### 4.1 Security Considerations
* **No Embedded Secrets or Telemetry:** A UI library runs inside consumer bundles and must never hardcode credentials, tokens, or unauthorized network telemetry.
* **XSS & Unsafe HTML Avoidance:** Web components must avoid unsafe raw HTML injection (`dangerouslySetInnerHTML`) by default and sanitize/escape user-provided labels safely via standard React rendering.
* **Supply-Chain Hygiene:** Minimal, audited third-party runtime dependencies; exact dependency policies to be specified in Phase 02/06.

### 4.2 Accessibility Requirements
* **Web:** Interactive primitives and styled components must target WAI-ARIA Authoring Practices (roles, states, keyboard navigation, focus trapping/restoration for overlays, visible focus rings, and sufficient color contrast tokens).
* **Native:** Components must expose React Native accessibility props (`accessible`, `accessibilityRole`, `accessibilityLabel`, `accessibilityState`, `accessibilityHint`) and respect platform touch-target minimums and dynamic font scaling considerations.
* Detailed WCAG conformance level (e.g., WCAG 2.1/2.2 AA) and automated audit tooling will be locked in Phase 01 (`docs/01-requirements/`).

### 4.3 Build & Distribution Considerations
* Packages must support clean tree-shaking, predictable entry points (avoiding barrel-file bloat where feasible), deterministic builds via Turborepo caching, and clear separation between web and native entry points so bundlers (Vite, Webpack/Next.js, Metro) do not pull incompatible runtime code.
* Exact bundler, transpiler, CSS bundling strategy, and package publishing workflow are deferred to Phase 02 ADRs.

---

## 5. Unresolved Technical Questions

| Question ID | Question | Impacted Phase / Area | Owner |
|---|---|---|---|
| `Q-001` | What are the minimum supported versions for React, Next.js, React Native, Expo, and Node.js? | Phase 01 (`01-requirements/`), Phase 02 (`02-architecture/`) | Maintainer |
| `Q-002` | What will the exact monorepo package names, scope prefix (e.g., `@evra-ui/*`), and package boundaries look like? | Phase 02 (`02-architecture/`) | Architect + Maintainer |
| `Q-003` | How granular should the split be between headless behavioral hooks/primitives and styled web/native packages? | Phase 02 (`02-architecture/`) | Architect |
| `Q-004` | Where is `Creating a UI Library.txt` (`SRC-002`) located, or should Phase 01/02 proceed without it? | Phase 00/01 | Maintainer |
| `Q-005` | Where is `UI Component Categories.txt` (`SRC-003`) located, or should EVRA UI define a fresh component taxonomy in Phase 03? | Phase 03 (`03-component-catalogue/`) | Maintainer |
| `Q-006` | Which Markdown/link/Mermaid validation tools will run in CI during Phase 06+? | Phase 06 (`06-engineering-process/`) | Engineering Lead |
| `Q-007` | Which specific patterns from MUI, Radix, Base UI, React Aria, RN Paper, and Tamagui will be adopted via Phase 02 ADRs? | Phase 02 (`02-architecture/`) | Architect |
| `Q-008` | Will EVRA UI create local `.flowpilot/` task manifests inside `d:\learning\evra-ui` in Phase 07 (or earlier planning)? | Phase 06/07 | Maintainer |
| `Q-009` | Are there specific third-party dependency license restrictions beyond MIT compatibility? | Phase 02 (`02-architecture/`) | Maintainer |
| `Q-010` | Should EVRA UI ship a single unified cross-platform facade package in addition to explicit web/native packages, or keep entry points strictly platform-scoped? | Phase 02 (`02-architecture/`) | Architect + Maintainer |
