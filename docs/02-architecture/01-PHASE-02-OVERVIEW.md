# Phase 02 Overview — Architecture & ADR Design

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-037` |
| **Title** | Phase 02 Overview — Architecture & ADR Design |
| **Version** | `1.4.0` |
| **Status** | `APPROVED` *(Maintainer Approved — `Ezhil`, `2026-12-17`; Phase 03 M1 Separate Authorization Pending)* |
| **Owner** | Principal Software Architect & UI Library Architect |
| **Reviewer** | Maintainer (`Ezhil` — Approved `2026-12-17`) |
| **Created Date** | `2026-12-16` |
| **Updated Date** | `2026-12-17` |
| **Purpose** | Establish the Phase 02 entry baseline, architecture design objectives, documentation inventory (`EVRA-DOC-037`–`062` and `EVRA-ADR-001`–`011`), Phase 00 open-question triage (`Q-001`–`Q-021`), and milestone completion gates prior to maintainer approval. |
| **Scope** | Architecture and ADR documentation under `docs/02-architecture/`; preserves `docs/00-overview/` (`EVRA-DOC-001`–`013`), `docs/01-requirements/` (`EVRA-DOC-014`–`036`), and `Q-005` Phase 03 M1 deferral (`EVRA-DOC-013` `BLOCKED`) without creating code or package manifests. |
| **Related Documents** | [04-ARCHITECTURE-BASELINE.md](../00-overview/04-ARCHITECTURE-BASELINE.md), [05-ASSUMPTIONS-AND-CONSTRAINTS.md](../00-overview/05-ASSUMPTIONS-AND-CONSTRAINTS.md), [01-PHASE-01-OVERVIEW.md](../01-requirements/01-PHASE-01-OVERVIEW.md), [22-PHASE-01-FORMAL-APPROVAL-RECORD.md](../01-requirements/22-PHASE-01-FORMAL-APPROVAL-RECORD.md), [26-ARCHITECTURE-DECISION-RECORDS.md](./26-ARCHITECTURE-DECISION-RECORDS.md), [25-PHASE-02-COMPLETION-AND-REVIEW-REPORT.md](./25-PHASE-02-COMPLETION-AND-REVIEW-REPORT.md) |
| **Related Requirements** | All `186` requirements across `EVRA-DOC-018`–`027` (`165` `APPROVED`, `20` `PROPOSED`, `1` `DEFERRED`) |

---

## 1. Entry Baseline & Authority

Phase 02 begins from formally approved baselines verified on branch `dev/create-document` at commit `99a53abd5766088ead7dd8dfe65246c38af103be`:
1. **Phase 00 Baseline (`EVRA-DOC-001`–`013`, `APPROVED`):** TypeScript, Monorepo (`pnpm` + `Turborepo`), React + Next.js (`CSS Modules + CSS Variables`), React Native + Expo (`StyleSheet`), Selective Hybrid 3-tier classification (`STYLED_ONLY`, `STYLED_WITH_BASIC_BEHAVIOR`, `HEADLESS_AND_STYLED`), MIT license, dual TS/JS consumer support, and `Q-005` deferral of all 50 numbered categories to Phase 03 Milestone `M1`.
2. **Phase 01 Baseline (`EVRA-DOC-014`–`036`, `APPROVED` on `2026-12-16` by `Ezhil`):** `186` requirements (`165` `APPROVED`, `20` `PROPOSED`, `1` `DEFERRED` `FR-021`; priorities `108` `P0`, `66` `P1`, `12` `P2`, `0` `P3`), `WCAG 2.2 Level AA` (`DEC-P1-001` `APPROVED`), and `8` `TARGET_PENDING` benchmark placeholders governed by the 4-step baseline PR gate (`DEC-P1-002` `APPROVED`).

### Governance Distinction
Every Phase 02 document separates:
* **Approved Project Baselines:** Binding architectural choices inherited from Phase 00 and Phase 01.
* **Approved Phase 02 Architecture Designs (`11`/`11` `ACCEPTED` ADRs — `Ezhil`, `2026-12-17`):** Technical topologies, package maps, API conventions, and all `11` accepted ADRs (`EVRA-ADR-001`–`011`) recorded in [37-ADR-MAINTAINER-DECISION-REGISTER.md](./37-ADR-MAINTAINER-DECISION-REGISTER.md) (see `./phase-02-5-4/`, `./phase-02-5-6/`, `./phase-02-5-7/`, and `./phase-02-8/`). Runtime & CI verification gates remain `TEST_PENDING` / `TARGET_PENDING` / `UNVERIFIED`.
* **Deferred Decisions:** Items intentionally scoped to Phases 03–07 (`Q-005`, `Q-008`, `Q-018`, `Q-020`, `Q-021`, `FR-021`).

---

## 2. Phase 02 Deliverable Inventory (`EVRA-DOC-037`–`062` & `EVRA-ADR-001`–`011`)

| Doc ID | File | Domain / Milestone Focus | Status |
|---|---|---|---|
| `EVRA-DOC-037` | [01-PHASE-02-OVERVIEW.md](./01-PHASE-02-OVERVIEW.md) | Phase 02 baseline, question disposition & inventory (M0) | `APPROVED` |
| `EVRA-DOC-038` | [02-ARCHITECTURE-PRINCIPLES.md](./02-ARCHITECTURE-PRINCIPLES.md) | Twelve cross-platform engineering principles (M1) | `APPROVED` |
| `EVRA-DOC-039` | [03-SYSTEM-CONTEXT-AND-BOUNDARIES.md](./03-SYSTEM-CONTEXT-AND-BOUNDARIES.md) | Consumers, runtimes, toolchain & app boundaries (M1) | `APPROVED` |
| `EVRA-DOC-040` | [04-HIGH-LEVEL-SYSTEM-ARCHITECTURE.md](./04-HIGH-LEVEL-SYSTEM-ARCHITECTURE.md) | Runtime vs. build-time layered architecture (M1) | `APPROVED` |
| `EVRA-DOC-041` | [05-MONOREPO-AND-TOOLING-ARCHITECTURE.md](./05-MONOREPO-AND-TOOLING-ARCHITECTURE.md) | `pnpm` workspace, `Turborepo` DAG & CI orchestration (M1) | `APPROVED` |
| `EVRA-DOC-042` | [06-PACKAGE-ARCHITECTURE.md](./06-PACKAGE-ARCHITECTURE.md) | Consolidated 7-package layout (`@evra-ui/native/headless`), exports & internal modules (M1) | `APPROVED` |
| `EVRA-DOC-043` | [07-PACKAGE-DEPENDENCY-AND-BOUNDARY-RULES.md](./07-PACKAGE-DEPENDENCY-AND-BOUNDARY-RULES.md) | Acyclic dependency rules & isolation enforcement (M1) | `APPROVED` |
| `EVRA-DOC-044` | [08-SHARED-FOUNDATION-ARCHITECTURE.md](./08-SHARED-FOUNDATION-ARCHITECTURE.md) | Platform-independent contracts, state models & utilities (M2) | `APPROVED` |
| `EVRA-DOC-045` | [09-WEB-PLATFORM-ARCHITECTURE.md](./09-WEB-PLATFORM-ARCHITECTURE.md) | React DOM, Next.js RSC/SSR boundaries & adapters (M2) | `APPROVED` |
| `EVRA-DOC-046` | [10-NATIVE-PLATFORM-ARCHITECTURE.md](./10-NATIVE-PLATFORM-ARCHITECTURE.md) | React Native primitives, Expo & `StyleSheet` adapters (M2) | `APPROVED` |
| `EVRA-DOC-047` | [11-SELECTIVE-HYBRID-COMPONENT-ARCHITECTURE.md](./11-SELECTIVE-HYBRID-COMPONENT-ARCHITECTURE.md) | 3-tier classification rules, trade-offs & obligations (M2) | `APPROVED` |
| `EVRA-DOC-048` | [12-COMPONENT-CONTRACT-AND-COMPOSITION-ARCHITECTURE.md](./12-COMPONENT-CONTRACT-AND-COMPOSITION-ARCHITECTURE.md) | Props, slots, refs, polymorphism & generic contracts (M2) | `APPROVED` |
| `EVRA-DOC-049` | [13-STYLING-ARCHITECTURE.md](./13-STYLING-ARCHITECTURE.md) | Web CSS Modules/Vars vs. Native `StyleSheet` & no-`sx` rule (M3) | `APPROVED` |
| `EVRA-DOC-050` | [14-DESIGN-TOKEN-ARCHITECTURE.md](./14-DESIGN-TOKEN-ARCHITECTURE.md) | Raw/semantic/component token layers & platform emitters (M3) | `APPROVED` |
| `EVRA-DOC-051` | [15-THEME-ARCHITECTURE.md](./15-THEME-ARCHITECTURE.md) | Schema, merging, light/dark modes, nested providers & SSR/RN delivery (M3) | `APPROVED` |
| `EVRA-DOC-052` | [16-ACCESSIBILITY-ARCHITECTURE.md](./16-ACCESSIBILITY-ARCHITECTURE.md) | Web `WCAG 2.2 AA` + APG vs. Native VoiceOver/TalkBack (M4) | `APPROVED` |
| `EVRA-DOC-053` | [17-INTERACTION-AND-STATE-ARCHITECTURE.md](./17-INTERACTION-AND-STATE-ARCHITECTURE.md) | Controlled/uncontrolled models, keyboard, touch, focus & overlays (M2) | `APPROVED` |
| `EVRA-DOC-054` | [18-BUILD-AND-DISTRIBUTION-ARCHITECTURE.md](./18-BUILD-AND-DISTRIBUTION-ARCHITECTURE.md) | Dual ESM/CJS, `.d.mts`/`.d.cts`, CSS exports, bundler isolation & publish pipeline (M5) | `APPROVED` |
| `EVRA-DOC-055` | [19-TESTING-ARCHITECTURE.md](./19-TESTING-ARCHITECTURE.md) | Multi-layer testing pyramid, tooling candidates & `TARGET_PENDING` gate (M4) | `APPROVED` |
| `EVRA-DOC-056` | [20-DOCUMENTATION-ARCHITECTURE.md](./20-DOCUMENTATION-ARCHITECTURE.md) | Component docs, synced API tables, examples & portals (M4) | `APPROVED` |
| `EVRA-DOC-057` | [21-VERSIONING-AND-COMPATIBILITY-ARCHITECTURE.md](./21-VERSIONING-AND-COMPATIBILITY-ARCHITECTURE.md) | SemVer, deprecation windows, migrations & version compatibility (M5) | `APPROVED` |
| `EVRA-DOC-058` | [22-ARCHITECTURE-SECURITY-AND-RISK-REVIEW.md](./22-ARCHITECTURE-SECURITY-AND-RISK-REVIEW.md) | Supply-chain, XSS/theme hygiene, bundler & API surface risks (M4) | `APPROVED` |
| `EVRA-DOC-059` | [23-ARCHITECTURE-REQUIREMENTS-TRACEABILITY.md](./23-ARCHITECTURE-REQUIREMENTS-TRACEABILITY.md) | Bidirectional mapping of all `186` requirements to arch docs & ADRs (M6) | `APPROVED` |
| `EVRA-DOC-060` | [24-ARCHITECTURE-VALIDATION-AND-ACCEPTANCE.md](./24-ARCHITECTURE-VALIDATION-AND-ACCEPTANCE.md) | Architectural invariant checks, DAG/boundary proofs & acceptance gates (M7) | `APPROVED` |
| `EVRA-DOC-061` | [25-PHASE-02-COMPLETION-AND-REVIEW-REPORT.md](./25-PHASE-02-COMPLETION-AND-REVIEW-REPORT.md) | Consolidated Phase 02 completion & formal approval record (M7) | `APPROVED` |
| `EVRA-DOC-062` | [26-ARCHITECTURE-DECISION-RECORDS.md](./26-ARCHITECTURE-DECISION-RECORDS.md) | Master ADR index (`EVRA-ADR-001`–`011`), evaluations & open question ledger (M6) | `APPROVED` |

Individual ADRs under `./adr/` (`EVRA-ADR-001`–`011`: **`11` `ACCEPTED`, `0` `PROPOSED`** — including `ADR-002` `v1.4.1`, `ADR-005`/`009`/`011` `v1.5.0`) are indexed in [26-ARCHITECTURE-DECISION-RECORDS.md](./26-ARCHITECTURE-DECISION-RECORDS.md) and tracked in [37-ADR-MAINTAINER-DECISION-REGISTER.md](./37-ADR-MAINTAINER-DECISION-REGISTER.md).

---

## 3. Phase 00 Open Questions (`Q-001`–`Q-021`) Disposition Summary

Phase 02 addresses all `16` Phase 02-targeted questions (`Q-001`–`Q-004`, `Q-006`–`Q-007`, `Q-009`–`Q-017`, `Q-019`) via formal `ACCEPTED` ADRs (`11` `ACCEPTED`, `0` `PROPOSED`) without modifying approved `EVRA-DOC-006`:

| Question ID | Architectural Concern | Authoritative ADR / Phase 02 Target | Phase 02 Disposition |
|---|---|---|---|
| `Q-001` | Minimum React and React Native versions | [ADR-002](./adr/ADR-002-runtime-compatibility-floors-and-peer-dependencies.md) (`EVRA-ADR-002`) | `DESIGN_ACCEPTED_PENDING_EXECUTION` (`ADR-002` `v1.4.1` `ACCEPTED`; `VERIFIED = NONE`, CI smoke pending) |
| `Q-002` | Workspace package scope & naming (`@evra-ui/*`) | [ADR-001](./adr/ADR-001-monorepo-package-naming-and-topology.md) (`EVRA-ADR-001`) | `ACCEPTED` (`@evra-ui/*`, rejecting `@ez-ui/*`; `DESIGN_ACCEPTED_PENDING_EXECUTION`) |
| `Q-003` | Package boundaries & shared/headless/platform split | [ADR-001](./adr/ADR-001-monorepo-package-naming-and-topology.md) & [ADR-003](./adr/ADR-003-selective-hybrid-component-architecture.md) | `ACCEPTED` 7-package `@evra-ui/*` topology (`@evra-ui/native/headless`) + 3-tier boundary (`DESIGN_ACCEPTED_PENDING_EXECUTION`) |
| `Q-004` | Triage of `SRC-002` web-only proposals | [ADR-001](./adr/ADR-001-monorepo-package-naming-and-topology.md), [ADR-007](./adr/ADR-007-component-api-composition-events-and-polymorphism.md), [ADR-009](./adr/ADR-009-build-distribution-esm-cjs-and-package-exports.md) | `DESIGN_ACCEPTED_PENDING_EXECUTION` (`ADR-001`/`007`/`009` `v1.5.0`/`010` `ACCEPTED`; `SMK-01`–`12` pending) |
| `Q-005` | 50 individual category names & descriptions | [05-ASSUMPTIONS-AND-CONSTRAINTS.md](../00-overview/05-ASSUMPTIONS-AND-CONSTRAINTS.md) | `APPROVED` deferral to Phase 03 `M1` (`EVRA-DOC-013` `BLOCKED`) |
| `Q-006` | CI/CD & automated validation pipeline | [ADR-010](./adr/ADR-010-testing-documentation-and-ci-verification-architecture.md) (`EVRA-ADR-010`) | `DESIGN_ACCEPTED_PENDING_EXECUTION` (`ADR-010` `ACCEPTED`; CI workflows built in Phase 06) |
| `Q-007` | Adoption of OSS patterns (MUI/Radix/Base/Aria/RN Paper/Tamagui) | [ADR-007](./adr/ADR-007-component-api-composition-events-and-polymorphism.md) (`EVRA-ADR-007`) | `DESIGN_ACCEPTED_PENDING_EXECUTION` (`ADR-007` `ACCEPTED`; Phase 04 `CBR-011`/`015` docs pending) |
| `Q-008` | Local `.flowpilot/` workflow manifests | `docs/07-planning/` (deferred) | `DEFERRED` to Phase 06 / Phase 07 |
| `Q-009` | Third-party dependency & MIT license policy | [ADR-011](./adr/ADR-011-versioning-compatibility-and-supply-chain-governance.md) (`EVRA-ADR-011`) | `DESIGN_ACCEPTED_PENDING_EXECUTION` (`ADR-011` `v1.5.0` `ACCEPTED`; CI fixtures & Gates 1–3 pending) |
| `Q-010` | Public export strategy (root barrel + subpath exports) | [ADR-009](./adr/ADR-009-build-distribution-esm-cjs-and-package-exports.md) (`EVRA-ADR-009`) | `DESIGN_ACCEPTED_PENDING_EXECUTION` (`ADR-009` `v1.5.0` `ACCEPTED`; format-native `.d.mts`/`.d.cts` + `_shared/*.types.d.cts` & Web-first `@evra-ui/icons` smoke pending) |
| `Q-011` | Minimum supported Node.js LTS floor | [ADR-002](./adr/ADR-002-runtime-compatibility-floors-and-peer-dependencies.md) (`EVRA-ADR-002`) | `DESIGN_ACCEPTED_PENDING_EXECUTION` (`ADR-002` `v1.4.1` `ACCEPTED`; Node.js `>=20.11.0`, smoke-gated) |
| `Q-012` | Next.js (App/Pages Router) & Expo SDK compatibility | [ADR-002](./adr/ADR-002-runtime-compatibility-floors-and-peer-dependencies.md) & [09-WEB-PLATFORM-ARCHITECTURE.md](./09-WEB-PLATFORM-ARCHITECTURE.md) | `DESIGN_ACCEPTED_PENDING_EXECUTION` (`ADR-002` `v1.4.1` `ACCEPTED`; per-cell smoke promotion pending) |
| `Q-013` | ESM vs. CommonJS dual distribution | [ADR-009](./adr/ADR-009-build-distribution-esm-cjs-and-package-exports.md) (`EVRA-ADR-009`) | `DESIGN_ACCEPTED_PENDING_EXECUTION` (`ADR-009` `v1.5.0` `ACCEPTED`; `Strict-ESM Edge: UNVERIFIED`) |
| `Q-014` | CSS Modules & CSS Variables distribution strategy | [ADR-004](./adr/ADR-004-web-styling-and-css-distribution.md) (`EVRA-ADR-004`) | `DESIGN_ACCEPTED_PENDING_EXECUTION` (`ADR-004` & `009` `ACCEPTED`; `SMK-09` CSS build verification pending) |
| `Q-015` | Separated web/native theme resolution & compilation | [ADR-005](./adr/ADR-005-native-styling-and-theme-resolution-engine.md) & [15-THEME-ARCHITECTURE.md](./15-THEME-ARCHITECTURE.md) | `DESIGN_ACCEPTED_PENDING_EXECUTION` (`ADR-005` `v1.5.0` `ACCEPTED`; SSR/AX/`NFR-002` benchmarks pending) |
| `Q-016` | Build/transpilation tools inside Turborepo | [ADR-009](./adr/ADR-009-build-distribution-esm-cjs-and-package-exports.md) (`EVRA-ADR-009`) | `DESIGN_ACCEPTED_PENDING_EXECUTION` (`ADR-009` `v1.5.0` `ACCEPTED`; Hybrid `Rollup + PostCSS + tsc` & Vite subpath pre-bundling config pending) |
| `Q-017` | Testing frameworks & a11y/cross-platform runners | [ADR-010](./adr/ADR-010-testing-documentation-and-ci-verification-architecture.md) (`EVRA-ADR-010`) | `DESIGN_ACCEPTED_PENDING_EXECUTION` (`ADR-010` `ACCEPTED`; runners & benchmarks executed in Phase 05–06) |
| `Q-018` | `dev/*` -> `main` CI branch protection rules | `docs/06-engineering-process/` / `07-planning/` | `DEFERRED` to Phase 06 / Phase 07 |
| `Q-019` | `sx` exclusion & `onPress` vs. `onClick` event contract | [ADR-007](./adr/ADR-007-component-api-composition-events-and-polymorphism.md) (`EVRA-ADR-007`) | `DESIGN_ACCEPTED_PENDING_EXECUTION` (`ADR-007` `ACCEPTED`; pending Phase 04 `CBR-015` difference tables) |
| `Q-020` | `ComponentLayer` slug vs. 3-tier classification alignment | [ADR-003](./adr/ADR-003-selective-hybrid-component-architecture.md) & [11-SELECTIVE-HYBRID-COMPONENT-ARCHITECTURE.md](./11-SELECTIVE-HYBRID-COMPONENT-ARCHITECTURE.md) | `DEFERRED` to Phase 03/05 registry with Phase 02 normalization advice |
| `Q-021` | Exclusion of `ProductCard`; scope of complex widgets | [03-SYSTEM-CONTEXT-AND-BOUNDARIES.md](./03-SYSTEM-CONTEXT-AND-BOUNDARIES.md) & [EVRA-DOC-018 FR-021](../01-requirements/05-FUNCTIONAL-REQUIREMENTS.md) | `DEFERRED` to Phase 03 (`FR-021` `DEFERRED`, domain widgets excluded) |
