# Assumptions and Constraints

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-006` |
| **Title** | Assumptions and Constraints |
| **Version** | `1.5.0` |
| **Status** | `APPROVED` |
| **Approved Date** | `2026-12-16` |
| **Approved By** | Maintainer (`MANUAL` approval) |
| **Created Date** | `2026-12-16` |
| **Updated Date** | `2026-12-16` |
| **Purpose** | Record all confirmed and proposed project assumptions, technical/platform/architectural/documentation constraints, security and accessibility obligations, build considerations, and a fully specified register of unresolved technical questions. |
| **Scope** | Cross-cutting assumptions, constraints, deferred technical decisions, and open questions identified through Phase 00.6 source intake and reconciliation. |
| **Related Documents** | [03-SOURCE-INPUT-REGISTER.md](./03-SOURCE-INPUT-REGISTER.md), [04-ARCHITECTURE-BASELINE.md](./04-ARCHITECTURE-BASELINE.md), [07-DOCUMENTATION-GOVERNANCE.md](./07-DOCUMENTATION-GOVERNANCE.md), [08-PROJECT-BOUNDARIES.md](./08-PROJECT-BOUNDARIES.md), [PHASE-00-COMPLETION-REPORT.md](./PHASE-00-COMPLETION-REPORT.md), [PHASE-00-REVIEW-REPORT.md](./PHASE-00-REVIEW-REPORT.md), [PHASE-00.2-SOURCE-RECONCILIATION-REPORT.md](./PHASE-00.2-SOURCE-RECONCILIATION-REPORT.md), [50-CATEGORY-TAXONOMY-VALIDATION.md](./50-CATEGORY-TAXONOMY-VALIDATION.md) |

---

## 1. Confirmed Assumptions (`APPROVED`)

| ID | Assumption | Status | Source / Impact |
|---|---|---|---|
| `ASM-001` | EVRA UI targets both TypeScript and JavaScript consumer applications across web (React, Next.js) and native (React Native, Expo). | `APPROVED` | `SRC-001`; requires compiled JS outputs alongside `.d.ts` type declarations. |
| `ASM-002` | Core architectural baseline selections in [04-ARCHITECTURE-BASELINE.md](./04-ARCHITECTURE-BASELINE.md) (`pnpm`, Turborepo, TypeScript, CSS Modules + CSS Variables, RN `StyleSheet`, selective Hybrid Headless + Styled) remain authoritative unless changed by an ADR. | `APPROVED` | `SRC-001` Sec. 3, `SRC-008`. |
| `ASM-003` | EVRA UI is distributed under the MIT License as recorded in the repository root `LICENSE` file. | `APPROVED` | `SRC-005` (`LICENSE`). |
| `ASM-004` | Engineering execution follows sequential, specification-first, verification-gated phases aligned with FlowPilot discipline. | `APPROVED` | `SRC-001` Sec. 11; prevents premature code generation ahead of approved specs. |

---

## 2. Proposed Assumptions (`PROPOSED`)

These working assumptions **require explicit maintainer or ADR confirmation** before becoming binding:

| ID | Assumption | Status | Target Resolution Phase |
|---|---|---|---|
| `ASM-005` | Consumers will run modern actively supported LTS/current versions of Node.js, React, React Native, Next.js, and Expo (exact ranges remain deferred until Phase 01/02 analysis). | `PROPOSED` | Phase 01 (`docs/01-requirements/`) & Phase 02 (`docs/02-architecture/`) |
| `ASM-006` | Web consumers using Next.js App Router will use interactive EVRA UI components within Client Component boundaries (`'use client'`), while static tokens and pure TypeScript contracts remain server-safe. | `PROPOSED` | Phase 02 ADR |
| `ASM-007` | Shared design tokens, theme schemas, and genuinely platform-independent state models/algorithms can be authored without `react-dom` or `react-native` imports, while platform interaction adapters remain in web/native layers. | `PROPOSED` | Phase 02 ADR |
| `ASM-008` | Architectural patterns from reference OSS libraries (`SRC-006`) will be evaluated individually via ADRs rather than adopted wholesale. | `PROPOSED` | Phase 02 (`docs/02-architecture/`) |

---

## 3. Constraints

### 3.1 Technical Constraints
| ID | Constraint | Status | Impact |
|---|---|---|---|
| `CON-001` | Implementation language for the library is strictly TypeScript. | `APPROVED` | Strict type modeling required for contracts, tokens, themes, and components. |
| `CON-002` | Monorepo orchestration is fixed to `pnpm` workspaces and `Turborepo`. | `APPROVED` | All build, lint, test, and package scripts (Phase 05+) must fit `pnpm` + `Turborepo` pipelines. |
| `CON-003` | Web styling is constrained to `CSS Modules + CSS Variables`; native styling is constrained to `React Native StyleSheet`. | `APPROVED` | Excludes runtime CSS-in-JS dependencies and requires separate styling pipelines per platform. |
| `CON-004` | Generated artifacts must remain usable by plain JavaScript consumers without requiring TypeScript compilation in consumer apps. | `APPROVED` | Packages must publish transpiled JS alongside `.d.ts` declarations (exact ESM/CJS details deferred to Phase 02). |

### 3.2 Platform Constraints
| ID | Constraint | Status | Impact |
|---|---|---|---|
| `CON-005` | Web DOM APIs (`window`, `document`, CSS selectors, `:hover`, `:focus-visible`, ARIA attributes) do not exist in React Native. | `APPROVED` | DOM focus, keyboard, pointer, and ARIA interaction adapters stay isolated in the web layer. |
| `CON-006` | React Native (`View`, `Text`, `Pressable`, `StyleSheet`, `AccessibilityInfo`) does not support CSS cascade, CSS Variables natively, or DOM events. | `APPROVED` | Native touch/press interactions, native accessibility props, and `StyleSheet` theme resolution stay isolated in the native layer. |
| `CON-007` | Next.js Server Components cannot execute React client hooks (`useState`, `useEffect`, `useContext`) or access browser globals. | `APPROVED` | Client-interactive components must respect Next.js client/server boundary rules. |
| `CON-008` | Expo managed workflow compatibility requires avoiding mandatory custom native C++/Swift/Kotlin modules for core UI components unless explicitly justified and isolated. | `PROPOSED` | Keeps core native components pure JS/TS + standard React Native primitives. |

### 3.3 Architectural & Process Constraints
| ID | Constraint | Status | Impact |
|---|---|---|---|
| `CON-009` | Platform-independent contracts, tokens, theme schemas, and genuinely platform-independent state/logic belong in shared foundations; platform-specific interaction behavior and rendering remain isolated in web or native layers. | `APPROVED` | Prevents forcing DOM or native interaction mechanics into shared packages and prohibits circular or cross-platform dependencies. |
| `CON-010` | Phase 00 is strictly documentation-only; creating `package.json`, `pnpm-workspace.yaml`, `turbo.json`, `tsconfig.json`, source files, or scripts is forbidden. | `APPROVED` | Prevents premature scaffolding before requirements and architecture phases are approved. |
| `CON-011` | FlowPilot's own Java/Maven repository (`D:\learning\flowpilot`) must never be altered by EVRA UI work. | `APPROVED` | Any future FlowPilot configuration for EVRA UI stays inside `evra-ui`. |

### 3.4 Documentation Constraints
| ID | Constraint | Status | Impact |
|---|---|---|---|
| `CON-012` | Only `docs/00-overview/` may be populated in Phase 00; `docs/01-requirements/` through `docs/08-audit/` must remain unpopulated until their phases. | `APPROVED` | Preserves sequential phase boundaries. |
| `CON-013` | Both `Creating a UI Library.txt` (`SRC-002`) and `UI Component Categories.txt` (`SRC-003`) in `docs/resource/` have now been inspected (`625` and `877` lines); because `SRC-003` references an upstream `turn0file2` baseline without enumerating the 50 individual categories `01`–`50`, the 50-category taxonomy must remain `BLOCKED` / `NOT_SPECIFIED_IN_SOURCE` in `EVRA-DOC-013` and must never be fabricated. Per `APPROVED` decision `Q-005` (`2026-12-16`), category enumeration is deferred to Phase 03 Milestone `M1`. | `APPROVED` | Component catalogue authoring (`docs/03-component-catalogue/`) executes in Phase 03 Milestone `M1`. |

---

## 4. Security, Accessibility & Build Considerations

### 4.1 Security Considerations
* **No Embedded Secrets or Telemetry:** A UI library runs inside consumer bundles and must never hardcode credentials, tokens, or unauthorized network telemetry.
* **XSS & Unsafe HTML Avoidance:** Web components must avoid unsafe raw HTML injection (`dangerouslySetInnerHTML`) by default and render text safely through React.
* **Supply-Chain Hygiene:** Minimal, audited third-party runtime dependencies governed by policies finalized in Phase 02 (`Q-009`).

### 4.2 Accessibility Requirements
* **Web:** Interactive components must target WAI-ARIA Authoring Practices (roles, states, keyboard navigation, DOM focus management, visible focus indicators, contrast-aware tokens).
* **Native:** Components must expose React Native accessibility props (`accessible`, `accessibilityRole`, `accessibilityLabel`, `accessibilityState`, `accessibilityHint`), respect touch-target minimums, and support platform accessibility scaling.
* Specific WCAG conformance targets (e.g., WCAG 2.1/2.2 AA) and verification tooling will be specified in Phase 01 (`docs/01-requirements/`).

### 4.3 Build & Distribution Considerations
* Packaging must support tree-shaking, clean web/native entry separation so bundlers (Next.js/Webpack/Vite vs. Metro) never pull incompatible runtime code, and deterministic Turborepo build caching.
* All specific bundler, module format, and CSS distribution mechanics remain deferred to Phase 02 ADRs.

---

## 5. Unresolved Technical Questions & Deferred Decisions

All technical decisions intentionally deferred out of Phase 00—plus source-availability blockers—are tracked below:

| Question ID | Description | Reason Unresolved | Impact on Project | Responsible Future Phase | Required Decision Authority | Blocks Next Phase? |
|---|---|---|---|---|---|---|
| `Q-001` | What are the minimum supported versions for React and React Native? | Requires ecosystem compatibility matrix analysis and maintainer target alignment | Determines JSX/hooks API floor, ref handling, and concurrent-rendering guarantees | Phase 01 (`01-requirements/`) & Phase 02 (`02-architecture/`) | Maintainer + Architect | No (must resolve in Phase 01) |
| `Q-002` | What will workspace package naming and scoping conventions be (replacing historical provisional `@ez-ui/*` naming referenced in `SRC-002` / `SRC-009`)? | Provisional `@ez-ui/*` naming does not align with EVRA UI branding; formal naming deferred to Phase 02 ADRs | Defines npm package names, import paths, and documentation examples | Phase 02 (`02-architecture/`) | Maintainer + Architect | No (blocks Phase 05 scaffolding) |
| `Q-003` | What are the exact package boundaries and headless API granularity (for example, shared state vs. platform-adapter split across packages)? | Requires formal ADR trade-off evaluation (`EVRA-ADR-xxx`) | Determines how consumers import headless hooks/contracts vs. styled components | Phase 02 (`02-architecture/`) | Architect + Maintainer | No (blocks Phase 04/05) |
| `Q-004` | **Resolved for availability/inspection (`SRC-002` inspected `625` lines):** Which web-only proposals from `Creating a UI Library.txt` (`@ez-ui/*` 4-pkg layout, `sx` prop, Vite/Rollup, ESM-first v1) should be rejected vs. adapted in Phase 02 ADRs? | `SRC-002` is now `INSPECTED`, and its proposals conflict with or predate EVRA UI's cross-platform ADR process | Governs package split, optional `sx` API rejection, and bundler selection | Phase 02 (`02-architecture/`) | Maintainer + Architect | No (tracked via `Q-002`, `Q-003`, `Q-013`, `Q-016`, `Q-019`) |
| `Q-005` | **Decision `APPROVED` (Option A — `2026-12-16`); Phase 03 M1 Outcome (`2026-12-17`):** Phase 03 Milestone `M1` authored and technically validated all 50 individual categories (`CAT-001`–`CAT-050`, `EVRA-DOC-120`–`132`, preserving all 8 verified domain ranges); M1 package is `READY_FOR_MAINTAINER_REVIEW` pending Maintainer M1 ratification. | Phase 00.8 `APPROVED` Option A deferral executed in Phase 03 `M1` (`2026-12-17`); historical `EVRA-DOC-013` Phase 00 `BLOCKED` trace preserved; M1 ratification pending Maintainer sign-off | Phase 00 proceeded with 8 verified domain ranges; `M1` produced full `50`-category catalogue (`6` source-derived, `2` source-adapted, `42` proposed) for Maintainer review prior to `M2` | Phase 03 (`03-component-catalogue/` `M1`) | Maintainer (`APPROVED` Phase 00.8 deferral `2026-12-16`; M1 ratification pending) | No for `M1` review; blocks `M2` until Maintainer approves `M1` |
| `Q-006` | What CI/CD implementation and automated doc/code validation pipeline will be used? | Tooling/CI implementation is deferred out of Phase 00 | Governs automated link, lint, typecheck, test, and build gates | Phase 02 & Phase 06 (`06-engineering-process/`) | Engineering Lead + Maintainer | No (blocks Phase 05/06 automation) |
| `Q-007` | Which specific architectural patterns from MUI, Radix, Base UI, React Aria, RN Paper, and Tamagui will be adopted? | Deep reference evaluation is scheduled for Phase 02 ADRs | Shapes composition patterns (`asChild`/slots), accessibility hooks, and theming APIs | Phase 02 (`02-architecture/`) | Architect + Maintainer | No (blocks Phase 04 specs) |
| `Q-008` | Will EVRA UI maintain local `.flowpilot/` task manifests inside `d:\learning\evra-ui` during planning phases? | Workflow manifest scaffolding belongs to planning/process setup | Determines how FlowPilot automates EVRA task execution | Phase 06 / Phase 07 (`07-planning/`) | Maintainer | No |
| `Q-009` | What third-party runtime/dev dependency and license compatibility policies apply beyond root MIT (`LICENSE`)? | Requires formal dependency/legal policy review | Prevents copyleft or heavy runtime dependency creep into consumer bundles | Phase 02 (`02-architecture/`) & Phase 06 | Maintainer | No (blocks Phase 05 installs) |
| `Q-010` | What will the public export strategy be (e.g., root barrel vs. subpath exports, platform-scoped entry points)? | Requires tree-shaking, Next.js RSC, and Metro bundler compatibility analysis | Directly affects consumer bundle size, tree-shaking, and import ergonomics | Phase 02 (`02-architecture/`) | Architect + Maintainer | No (blocks Phase 04/05) |
| `Q-011` | What is the minimum supported Node.js version for development, builds, and consumer tooling? | Deferred pending `pnpm`/Turborepo/Next.js/Expo compatibility matrix | Sets `engines.node` and CI runtime targets | Phase 01 / Phase 02 | Maintainer + Architect | No (blocks Phase 05 setup) |
| `Q-012` | What are the supported Next.js and Expo compatibility ranges (including App Router / RSC and Expo SDK versions)? | Deferred pending compatibility matrix & ADR analysis | Determines Next.js client boundary strategy and Expo SDK constraints | Phase 01 / Phase 02 | Maintainer + Architect | No (must resolve before Phase 04/05) |
| `Q-013` | What ESM / CommonJS distribution strategy will EVRA UI adopt (evaluating historical `SRC-002` references without prematurely locking ESM-only or ESM-first)? | Requires bundler evaluation across Next.js, Vite, Rollup, Node, and React Native Metro | Governs `exports` fields, module transpilation targets, and JS/TS compatibility | Phase 02 (`02-architecture/`) | Architect + Maintainer | No (blocks Phase 05 build setup) |
| `Q-014` | What CSS distribution and consumption strategy will be used for CSS Modules + CSS Variables? | Requires evaluation of pre-built CSS sheets vs. bundler CSS Module imports in Next.js/Vite | Determines how consumers load styles and token CSS custom properties | Phase 02 (`02-architecture/`) | Architect + Maintainer | No (blocks Phase 04/05) |
| `Q-015` | How will theme resolution and token compilation be implemented separately for web CSS Variables and native JS/`StyleSheet` objects? | Conceptual model approved in Phase 00; concrete implementation deferred to Phase 02 | Governs `ThemeProvider` API, SSR theme flashing prevention, and RN style caching | Phase 02 (`02-architecture/`) | Architect + Maintainer | No (blocks Phase 04/05) |
| `Q-016` | Which specific build/transpilation tools (evaluating historical Vite/Rollup references alongside `tsc`/`tsup`/Metro/npm publishing) will run inside Turborepo pipelines? | Deferred beyond approved `pnpm` + Turborepo + TypeScript baseline | Affects build speed, `.d.ts` bundling, and CSS Module output fidelity | Phase 02 (`02-architecture/`) & Phase 05 | Architect + Maintainer | No (blocks Phase 05) |
| `Q-017` | Which testing frameworks and accessibility/cross-platform test runners will be selected? | Testing framework selection deferred to architecture/process phases | Governs unit, React DOM, React Native, and a11y test authoring | Phase 02 & Phase 06 (`06-engineering-process/`) | Architect + Engineering Lead | No (blocks Phase 05/06) |
| `Q-018` | Should EVRA UI maintain a strict `dev/*` -> `main` promotion workflow alongside Phase 00 documentation branches? | Branching details partially established (`dev/create-document`, `dev/implementation`); formal CI branch rules deferred | Aligns FlowPilot gates with Git branch protection and release automation | Phase 06 / Phase 07 | Maintainer | No |
| `Q-019` | Should EVRA UI exclude `SRC-002`'s optional `sx` styling prop (`L422`) and reconcile `SRC-003`'s `onPress` universal callback (`L517`) vs. platform-idiomatic `onClick`/`onPress`? | Extracted from full inspection of `SRC-002` and `SRC-003`; touches public API & styling baseline | Shapes consumer API ergonomics across web and native | Phase 02 (`02-architecture/`) & Phase 04 | Architect + Maintainer | No (blocks Phase 04 specs) |
| `Q-020` | Should `SRC-003` Sec. 4A's `ComponentLayer` enum (`"styled" \| "headless" \| "both"`) be replaced by EVRA UI's approved 3-tier classification (`STYLED_ONLY`, `STYLED_WITH_BASIC_BEHAVIOR`, `HEADLESS_AND_STYLED`)? | Internal mismatch detected between `SRC-003` L273 and L648 | Keeps component registry schema aligned with approved architecture | Phase 03 / Phase 05 | Architect + Maintainer | No (blocks Phase 04/05 registry) |
| `Q-021` | Confirm `ProductCard` (`SRC-003` L576) belongs outside core library packages and clarify Phase 03 scope for `DataTable`, `ChartTooltip`, `EventCalendar`, `FileUpload`, and `Dropzone`. | `SRC-003` examples include domain-specific and complex deferred widgets | Preserves EVRA UI's domain-agnostic boundary (`EVRA-DOC-009`) | Phase 03 (`03-component-catalogue/`) | Maintainer + Architect | No (blocks Phase 03/04) |

---

## 6. Maintainer Decision Record — `Q-005` (`APPROVED`)

| Decision Field | Value |
|---|---|
| **Decision ID** | `Q-005` |
| **Decision Status** | **`APPROVED`** *(Option A — Approved by Maintainer in Phase 00.8)* |
| **Problem Statement** | `UI Component Categories.txt` (`SRC-003`) establishes a planned 50-category component ecosystem organized into 8 domains (`01–50`), yet does not enumerate the 50 individual category names or slot assignments (`01` through `50`). Phase 00 required an explicit maintainer ruling on whether to hold Phase 00 on recovering an upstream list (`<FileCite ref_id="turn0file2"/>`) or formally defer authoring and validating the 50 individual categories to Phase 03 Milestone `M1`. |
| **Evidence from `SRC-003`** | 1. Section 2 (`L87–100`) defines the 8 domain ranges (`Foundation 01–06`, `Forms 07–14`, `Navigation 15–17`, `Data display 18–23`, `Feedback 24–29`, `Advanced layout 30–35`, `Specialized 36–43`, `Infrastructure 44–50`; total = `50`).<br>2. Line 24 references an unattached upstream context `<FileCite ref_id="turn0file2"/>`.<br>3. Section 10 (`L755`), Section 12 (`L838`), and Section 13 (`L858`) explicitly assign `"Define all 50 component categories"` and `"50-category catalogue"` to Milestone `M1` (`docs/03-component-catalogue/`). |
| **Available Alternatives** | **Option A (Defer to Phase 03 `M1`):** Preserve the 8 verified domain ranges (`01–50`) in Phase 00, keep `EVRA-DOC-013` taxonomy enumeration `BLOCKED` / not validated (`0` of `50` enumerated), and formally assign authoring/validating all 50 individual category names and descriptions to `Phase 03 -> Milestone M1 -> docs/03-component-catalogue/`.<br>**Option B (Recover Upstream `turn0file2` in Phase 00):** Hold Phase 00 approval indefinitely until an external 50-category list from `turn0file2` is located and supplied.<br>**Option C (Synthesize 50 Categories Now):** Invent 50 category names during Phase 00 without source backing *(rejected as violating EVRA UI truthfulness governance)*. |
| **Approved Decision** | **Option A — Defer authoring and validating all 50 individual component category names and descriptions to `Phase 03 -> Milestone M1 -> docs/03-component-catalogue/`**, while preserving the 8 verified domain ranges (`Foundation 01–06`, `Forms 07–14`, `Navigation 15–17`, `Data Display 18–23`, `Feedback 24–29`, `Advanced Layout 30–35`, `Specialized 36–43`, `Infrastructure 44–50`) as the Phase 00 structural baseline. |
| **Scope & Ownership** | Target: `Phase 03 -> Milestone M1 -> docs/03-component-catalogue/`. Scope: Authoring and validation of all 50 component category names and descriptions. Historical Phase 00.8 approval was a **deferral, not taxonomy validation** (`EVRA-DOC-013` historically `BLOCKED`). |
| **Phase 03 M1 Resolution Outcome (`2026-12-17`)** | **Completed & Technically Validated (`READY_FOR_MAINTAINER_REVIEW`):** Phase 03 Milestone `M1` authored and validated all `50` component categories (`CAT-001`–`CAT-050`) across the `8` preserved domain ranges (`EVRA-DOC-120`–`132`), distinguishing `6` `SOURCE_DERIVED`, `2` `PROPOSED (Source-Adapted)`, and `42` `PROPOSED` categories. Formal `Q-005` transition to `RESOLVED_VALIDATED` awaits explicit Maintainer `M1` approval before `M2` starts. |
| **Consequences** | 1. Phase 00 transitioned cleanly to `APPROVED` (`2026-12-16`) without fabricating missing category names.<br>2. Phase 01 (requirements) and Phase 02 (architecture/ADRs) completed and received formal Maintainer approval (`2026-12-16`/`2026-12-17`).<br>3. Phase 03 `M1` (`docs/03-component-catalogue/`, `EVRA-DOC-120`–`132`) delivered the full `50`-category taxonomy for Maintainer ratification prior to `M2` specs and `M3` registry.<br>4. `Q-020` (`3`-tier enum alignment) and `Q-021` (`ProductCard` exclusion / heavy widget release waves) are queued in [13-M1-COMPLETION-AND-MAINTAINER-REVIEW.md](../03-component-catalogue/13-M1-COMPLETION-AND-MAINTAINER-REVIEW.md) (`EVRA-DOC-132`). |
| **Affected Documents** | [00-PROJECT-OVERVIEW.md](./00-PROJECT-OVERVIEW.md) (`EVRA-DOC-001`), [02-PRODUCT-SCOPE-AND-GOALS.md](./02-PRODUCT-SCOPE-AND-GOALS.md) (`EVRA-DOC-003`), [03-SOURCE-INPUT-REGISTER.md](./03-SOURCE-INPUT-REGISTER.md) (`EVRA-DOC-004`), [05-ASSUMPTIONS-AND-CONSTRAINTS.md](./05-ASSUMPTIONS-AND-CONSTRAINTS.md) (`EVRA-DOC-006`), [PHASE-00-COMPLETION-REPORT.md](./PHASE-00-COMPLETION-REPORT.md) (`EVRA-DOC-010`), [PHASE-00-REVIEW-REPORT.md](./PHASE-00-REVIEW-REPORT.md) (`EVRA-DOC-011`), [50-CATEGORY-TAXONOMY-VALIDATION.md](./50-CATEGORY-TAXONOMY-VALIDATION.md) (`EVRA-DOC-013`), [01-M1-COMPONENT-TAXONOMY-OVERVIEW.md](../03-component-catalogue/01-M1-COMPONENT-TAXONOMY-OVERVIEW.md)–[13-M1-COMPLETION-AND-MAINTAINER-REVIEW.md](../03-component-catalogue/13-M1-COMPLETION-AND-MAINTAINER-REVIEW.md) (`EVRA-DOC-120`–`132`) |
| **Maintainer Approval** | **`[x] APPROVED` (Phase 00.8 Option A Deferral, `2026-12-16`)** / **`[ ] PENDING M1 RATIFICATION` (Phase 03 M1 50-Category Catalogue `EVRA-DOC-120`–`132`)** |
| **Decision Date** | `2026-12-16` *(Deferral)* / `2026-12-17` *(M1 Resolution Submitted)* |
