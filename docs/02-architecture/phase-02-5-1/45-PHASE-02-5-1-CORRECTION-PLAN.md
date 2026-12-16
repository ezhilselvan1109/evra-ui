# Phase 02.5.1 Targeted Correction Plan (`P251-COR-001`–`P251-COR-012`)

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-081` |
| **Title** | Phase 02.5.1 Targeted Correction Plan (`P251-COR-001`–`P251-COR-012`) |
| **Version** | `1.0.0` |
| **Status** | `IN_REVIEW` |
| **Owner** | Principal Software Architect & Correction Governance Lead |
| **Reviewer** | Maintainer (`Ezhil` — Pending Authorization for Phase 02.5.2 Execution) |
| **Created Date** | `2026-12-16` |
| **Updated Date** | `2026-12-16` |
| **Purpose** | Provide an actionable, audit-traceable correction plan addressing all `14` Phase 02.5.1 findings (`P251-FND-001`–`014`) across `EVRA-ADR-002`, `005`, `009`, and `011`, the Question Reconciliation Ledger (`EVRA-DOC-073`), and legacy `v1.0.0` Phase 02 documents — ready for Phase 02.5.2 execution once authorized by the Maintainer. |
| **Scope** | Targeted revisions planned for Phase 02.5.2 across `EVRA-ADR-002` (`v1.3.0`), `005` (`v1.3.0`), `009` (`v1.3.0`), `011` (`v1.3.0`), and synchronized Phase 02 architecture documents (`01-`, `03-`–`05-`, `07-`, `15-`, `18-`–`21-`, `23-`–`25-`, `30-`, `37-`). Does **not** alter `7` `ACCEPTED` ADR rulings, Phase 00/01 baselines, or `186` requirement statuses. |
| **Related Documents** | [42-PHASE-02-5-1-OVERVIEW.md](./42-PHASE-02-5-1-OVERVIEW.md), [43-PHASE-02-5-1-INDEPENDENT-REVIEW-FINDINGS.md](./43-PHASE-02-5-1-INDEPENDENT-REVIEW-FINDINGS.md), [44-PHASE-02-5-1-TECHNICAL-VALIDATION-MATRICES.md](./44-PHASE-02-5-1-TECHNICAL-VALIDATION-MATRICES.md), [47-PHASE-02-5-1-COMPLETION-AND-REVIEW-REPORT.md](./47-PHASE-02-5-1-COMPLETION-AND-REVIEW-REPORT.md) |
| **Related Requirements** | `FR-005`, `FR-028`–`032`, `FR-037`–`039`, `FR-046`–`048`, `CBR-009`, `TSR-003`–`009`, `NFR-002`, `NFR-011`–`018`, `NFR-025`, `NFR-029`–`030`, `PLR-001`–`018`, `A11Y-001`, `DXR-001`–`004`, `DTR-013`–`014`, `RCR-001`–`010` |

---

## 1. Execution Dependency & Authority Rule

No modifications are applied directly to `EVRA-ADR-002`, `005`, `009`, or `011` during Phase 02.5.1. Upon Maintainer authorization for **Phase 02.5.2**, items `P251-COR-001` through `P251-COR-012` execute in dependency order (`Workstreams A–D` ADR corrections first, followed by synchronized updates in `EVRA-DOC-073` and architecture/summary documents). Accepted rulings (`EVRA-ADR-001`, `003`, `004`, `006`, `007`, `008`, `010`) and Phase 00/01 baselines remain strictly untouched.

---

## 2. Targeted Correction Specifications (`P251-COR-001`–`P251-COR-012`)

### `P251-COR-001` — Native Peer Range Ceiling & Dual-React Monorepo Isolation Rules
* **Related Finding ID:** `P251-FND-001` (`LOW`)
* **Affected ADR / Document(s):** `EVRA-ADR-002` (`v1.2.0` -> `v1.3.0`), [21-VERSIONING-AND-COMPATIBILITY-ARCHITECTURE.md](../21-VERSIONING-AND-COMPATIBILITY-ARCHITECTURE.md), [10-NATIVE-PLATFORM-ARCHITECTURE.md](../10-NATIVE-PLATFORM-ARCHITECTURE.md)
* **Current Problem:** `@evra-ui/native` specifies unbounded `react-native: ">=0.74.0"` paired with `react: "^18.2.0"`, creating peer conflict in unverified `RN 0.78+` / `React 19` environments and omitting dual-React monorepo (`pnpm`) peer isolation guidance.
* **Required Change:** Explicitly scope targeted RN minor window (`0.74.x`–`0.77.x` verified against `React 18.2/18.3` once CI passes) vs. unbounded `>=0.74.0`, document why `RN 0.78+`/`Expo 53+` (`React 19`) remains `Unverified` until a dedicated peer/smoke update passes, and add `pnpm` non-hoisted / workspace isolation notes for multi-app Web (`React 19`) + Native (`React 18`) monorepos.
* **Proposed Wording / Architectural Direction:** *"Candidate Native peers target `React ^18.2.0` + `React Native >=0.74.0` (targeting Expo `51`/`RN 0.74` & Expo `52`/`RN 0.76`); RN `0.78+`/`Expo 53+` (`React 19`) remains `Unverified` and explicitly outside candidate claims until dedicated CI smoke runs validate peer resolution. Mixed Web (`React 19`) + Native (`React 18`) monorepos must isolate peer resolution per workspace (`shamefully-hoist=false`)."*
* **Risk If Not Corrected:** Consumers testing `Expo 53+` encounter unexpected `ERR_PNPM_PEER_DEP_ISSUES` while believing `>=0.74.0` implies forward Native compatibility.
* **Acceptance Criteria:** `EVRA-ADR-002` and `EVRA-DOC-057` cleanly clarify Native RN/React 18 pairing boundaries and monorepo isolation rules with `0` unsupported forward-support claims.
* **Verification Evidence Required:** Inspection of `EVRA-ADR-002` Sec. 4 & `EVRA-DOC-057` Sec. 3, plus Phase 05–06 `pnpm` mixed-workspace resolution smoke fixture (`SMK-10`/`SMK-11`).
* **Maintainer Approval Required:** Yes (`EVRA-ADR-002` revision & re-acceptance by `Ezhil`).

### `P251-COR-002` — Per-Cell Compatibility Promotion Matrix & Multi-Engine Web Gate
* **Related Finding ID:** `P251-FND-002` (`MEDIUM`)
* **Affected ADR / Document(s):** `EVRA-ADR-002` (`v1.2.0` -> `v1.3.0`), [21-VERSIONING-AND-COMPATIBILITY-ARCHITECTURE.md](../21-VERSIONING-AND-COMPATIBILITY-ARCHITECTURE.md), [09-WEB-PLATFORM-ARCHITECTURE.md](../09-WEB-PLATFORM-ARCHITECTURE.md)
* **Current Problem:** Gate 2/3 under the `4`-gate promotion policy does not state per-cell promotion granularity or multi-engine browser verification (`Chromium`, `Firefox`, `WebKit` per `PLR-003`) or distinct `Next.js 14 (React 18)` vs. `Next.js 15 (React 18 Pages / React 19 App)` test matrix cells.
* **Required Change:** Define promotion granularity strictly **per matrix cell** (exact framework version + React version + bundler + browser engines + CI run SHA), add Firefox/WebKit Playwright coverage alongside Chromium under Gate 3, and split `Next.js 14` vs. `15` App/Pages verification pairs cleanly.
* **Proposed Wording / Architectural Direction:** *"Support promotion applies strictly per tested version pair cell (`e.g., Next.js 15 App + React 19 + Chromium/Firefox/WebKit`), never package-wide by extrapolation. Gate 3 Web promotion requires green Playwright runs across Chromium, Firefox, and WebKit."*
* **Risk If Not Corrected:** Passing Next.js `15` Chromium smoke could wrongly mark untested Next.js `14` or Safari/WebKit combinations "Officially Supported".
* **Acceptance Criteria:** `EVRA-ADR-002` Sec. 4–5 and `EVRA-DOC-057` explicitly match the per-cell matrix rules in [44-PHASE-02-5-1-TECHNICAL-VALIDATION-MATRICES.md](./44-PHASE-02-5-1-TECHNICAL-VALIDATION-MATRICES.md) Sec. 1.
* **Verification Evidence Required:** Document inspection + Phase 05–07 CI matrix configuration referencing exact tested cells (`RCR-008`).
* **Maintainer Approval Required:** Yes (`EVRA-ADR-002` revision & re-acceptance by `Ezhil`).

### `P251-COR-003` — `display: contents` Fallback Semantic/Layout Guardrails & Inert Wrapper Invariant
* **Related Finding ID:** `P251-FND-003` (`HIGH`)
* **Affected ADR / Document(s):** `EVRA-ADR-005` (`v1.2.0` -> `v1.3.0`), [15-THEME-ARCHITECTURE.md](../15-THEME-ARCHITECTURE.md)
* **Current Problem:** Transparent `<div data-evra-theme style={{ ...deltaCssVars, display: "contents" }}>` fallback lacks explicit TypeScript/runtime prohibition against attaching `role`, `aria-*`, `tabIndex`, or visual box `className` styles, risking MDN-documented `display: contents` accessibility-tree and box-loss bugs.
* **Required Change:** Explicitly forbid attaching `role`, `aria-*`, `tabIndex`, `id`, or layout/background `className` onto the fallback wrapper; position `target="document"` (`<html>`) and `getThemeProps()` on a real consumer box as mandatory whenever surface boxes, landmarks, or scroll regions apply; add cross-browser Playwright accessibility-tree parity verification (`DVG-008`).
* **Proposed Wording / Architectural Direction:** *"When `getThemeProps()` is omitted in nested subtrees, `ThemeProvider` emits a strictly inert `<div data-evra-theme={resolved.mode} style={{ ...deltaCssVars, display: 'contents' }}>` permitting zero semantic (`role`, `aria-*`, `tabIndex`) or visual box props. Any themed section carrying background, padding, scroll overflow, or ARIA landmark semantics MUST use `getThemeProps()` on a concrete layout container or an inner surface child."*
* **Risk If Not Corrected:** Screen readers or Safari/Chromium accessibility trees strip landmark/wrapper roles or drop expected card backgrounds without compile/dev warnings.
* **Acceptance Criteria:** `EVRA-ADR-005` and `EVRA-DOC-051` document exact inert-wrapper API constraints and `getThemeProps()` precedence.
* **Verification Evidence Required:** TypeScript `ThemeProviderProps` contract check (omitting DOM/ARIA attrs on fallback wrapper) + cross-engine Playwright DOM/AX-tree smoke test (`SMK-08` / `DVG-008`).
* **Maintainer Approval Required:** Yes (`EVRA-ADR-005` revision & re-acceptance by `Ezhil`).

### `P251-COR-004` — SSR Pre-Hydration Two-Phase Sync, Safe `getThemeInitScript()`, CSP `nonce` & Nested `mode="system"`
* **Related Finding ID:** `P251-FND-004` (`HIGH`)
* **Affected ADR / Document(s):** `EVRA-ADR-005` (`v1.2.0` -> `v1.3.0`), [15-THEME-ARCHITECTURE.md](../15-THEME-ARCHITECTURE.md), [09-WEB-PLATFORM-ARCHITECTURE.md](../09-WEB-PLATFORM-ARCHITECTURE.md), [22-ARCHITECTURE-SECURITY-AND-RISK-REVIEW.md](../22-ARCHITECTURE-SECURITY-AND-RISK-REVIEW.md)
* **Current Problem:** `getThemeInitScript()` leaves React Context hydration JS state (`useTheme().resolvedMode`) vs. DOM `data-evra-theme` attribute skew underexplained, omits `nonce` CSP guidance and `storageKey` injection sanitization (`NFR-013`), leaves Pages vs. App Router placement implicit, and leaves nested `<ThemeProvider mode="system">` inside an explicit dark/light parent ambiguous.
* **Required Change:** Define exact two-phase hydration contract (CSS `--evra-*` renders pre-paint via `<html data-evra-theme>` with zero FOUC, while React Context JS `resolvedMode` preserves deterministic SSR `defaultMode` during hydration and syncs cleanly post-mount without render-time `window`/`document` reads); enforce strict `storageKey` string serialization (`JSON.stringify`) + `defaultMode` allowlist (`"light" | "dark"`) in `getThemeInitScript()`; document `<script nonce={nonce}>` consumer CSP usage across Next.js App Router (`app/layout.tsx`) and Pages Router (`pages/_document.tsx`); clarify `mode="system"` always tracks OS `prefers-color-scheme` rather than inheriting parent theme overrides (separate from default parent inheritance).
* **Proposed Wording / Architectural Direction:** *"During SSR hydration, `ThemeProvider` initializes React Context `resolvedMode` deterministically to `defaultMode` matching server HTML (reading zero DOM/storage state during render) and synchronizes post-mount via `useEffect`/`matchMedia`, while `<html>` `data-evra-theme` written pre-paint by consumer-hosted `<script nonce={...}>{getThemeInitScript(...)}</script>` ensures zero visual FOUC and zero `#418`/`#425` hydration errors."*
* **Risk If Not Corrected:** Consumers branching JSX icons/labels on `useTheme().mode` trigger React hydration mismatches in Next.js, or strict CSP apps block un-nonced init scripts.
* **Acceptance Criteria:** All SSR/pre-hydration invariants, CSP `nonce`, argument validation, and nested `mode="system"` rules appear consistently in `EVRA-ADR-005`, `09-`, `15-`, and `22-`.
* **Verification Evidence Required:** Unit test verifying `getThemeInitScript` escaping against malicious `storageKey` strings + Playwright SSR `apps/nextjs-demo` App & Pages Router zero-warning console hydration test (`SMK-07`, `SMK-08`).
* **Maintainer Approval Required:** Yes (`EVRA-ADR-005` revision & re-acceptance by `Ezhil`).

### `P251-COR-005` — Exact Canonical Serialization `themeCacheKey` Spec & RN Bridge Churn Notes
* **Related Finding ID:** `P251-FND-005` (`MEDIUM`)
* **Affected ADR / Document(s):** `EVRA-ADR-005` (`v1.2.0` -> `v1.3.0`), [15-THEME-ARCHITECTURE.md](../15-THEME-ARCHITECTURE.md), [10-NATIVE-PLATFORM-ARCHITECTURE.md](../10-NATIVE-PLATFORM-ARCHITECTURE.md)
* **Current Problem:** `EVRA-ADR-005` calls `themeCacheKey` a *"structural hash"* while claiming *"zero collisions"*, and omits canonical serialization rules for arrays, nested objects, `undefined`/`null`, `NaN`, functions, and RN `StyleSheet.create` style-ID growth.
* **Required Change:** Define `themeCacheKey` as a **bijective deterministic canonical structural serialization string** (sorted keys recursively, explicit array encoding preserving sequence order, omitted `undefined` keys, `JSON`-escaped scalar values, explicit runtime `TypeError` in `createTheme()` if passed functions/`Symbol`/`NaN`/`Infinity`/circular graphs), remove unsupported `"hash has zero collisions"` language, and note RN native style-ID allocation awareness under `DVG-007` profiling (`NFR-002` remains `TARGET_PENDING`).
* **Proposed Wording / Architectural Direction:** *"`createTheme()` produces an exact bijective sorted-key canonical serialization `themeCacheKey` (omitting `undefined`, preserving array order, rejecting functions/Symbols/circular objects/non-finite numbers), guaranteeing mathematical `0` structural key collisions inside per-component `Map<string, StyleSheetStyles>` caches."*
* **Risk If Not Corrected:** Non-cryptographic hashes cause silent wrong-theme cache collisions across similar custom themes; array/function inputs corrupt keys.
* **Acceptance Criteria:** Exact canonical key grammar and invalid-input behavior documented identically in `EVRA-ADR-005`, `10-`, and `15-`.
* **Verification Evidence Required:** Pure Node unit tests verifying reordered keys, arrays, `undefined` stripping, `Symbol`/cycle error throws, and LRU cap eviction preserving pinned defaults (`DVG-007`).
* **Maintainer Approval Required:** Yes (`EVRA-ADR-005` revision & re-acceptance by `Ezhil`).

### `P251-COR-006` — Harden React Context Singleton Protection Scope & Cross-Bundler Edge/Vite/RSC Spec
* **Related Finding ID:** `P251-FND-006` (`HIGH`)
* **Affected ADR / Document(s):** `EVRA-ADR-009` (`v1.2.0` -> `v1.3.0`), [18-BUILD-AND-DISTRIBUTION-ARCHITECTURE.md](../18-BUILD-AND-DISTRIBUTION-ARCHITECTURE.md)
* **Current Problem:** Having `dist/esm/*` statically `import` `dist/cjs/_internal/context.cjs` threatens strict ESM-only Edge runtimes (lacking CJS `require()`), Vite `optimizeDeps` CJS-ESM wrapping, and Next.js RSC `"use client"` chunk boundaries without bounding claims or documenting multi-copy `node_modules` limits.
* **Required Change:** Bound singleton guarantees honestly across runtimes (referencing [44-PHASE-02-5-1-TECHNICAL-VALIDATION-MATRICES.md](./44-PHASE-02-5-1-TECHNICAL-VALIDATION-MATRICES.md) Sec. 3): mandate `"use client"` prologue on internal Context modules, evaluate pure-ESM shared sync / CJS wrapper compatibility vs. `CJS-first` Edge constraints (or explicitly bound strict-ESM Edge support as `Unverified` until tested!), separate **diagnostic-only** `globalThis` duplicate-provider counter from true Context sharing, and gate claims on Vite + Next.js App Router + Node dual `import`/`require` smoke runs (`SMK-06` / `DVG-006`).
* **Proposed Wording / Architectural Direction:** *"Same-copy ESM/CJS Context sharing relies on compiled shared Context initialization tested explicitly across Node (`import`+`require`), Next.js App Router (`'use client'`), and Vite dev/build (`SMK-06`), while cross-copy duplication in `node_modules` relies strictly on peer deduplication (`pnpm`/bundler `dedupe`) paired with a `globalThis` dev-only duplicate-provider diagnostic warning — never `Symbol.for()` state bridging. Pure-ESM CJS-free Edge runtimes remain `Unverified` until explicit Edge runtime smoke validation passes."*
* **Risk If Not Corrected:** Edge/Turbopack/Vite consumers encounter broken `useTheme()` Context reads or CJS import errors despite ADR assurance.
* **Acceptance Criteria:** `ADR-009` Sec. 4.3 & `EVRA-DOC-054` Sec. 2.2 document exact bundler limits, `'use client'` chunk annotation, and strict-ESM Edge unverified status.
* **Verification Evidence Required:** Green execution of `SMK-06` + `SMK-07` in Phase 05–06 (`DVG-006`).
* **Maintainer Approval Required:** Yes (`EVRA-ADR-009` revision & re-acceptance by `Ezhil`).

### `P251-COR-007` — Align TypeScript Declaration Conditions (`attw`), Per-Package Justification & Metro Resolution Fields
* **Related Finding ID:** `P251-FND-007` (`HIGH`)
* **Affected ADR / Document(s):** `EVRA-ADR-009` (`v1.2.0` -> `v1.3.0`), [18-BUILD-AND-DISTRIBUTION-ARCHITECTURE.md](../18-BUILD-AND-DISTRIBUTION-ARCHITECTURE.md), [07-PACKAGE-DEPENDENCY-AND-BOUNDARY-RULES.md](../07-PACKAGE-DEPENDENCY-AND-BOUNDARY-RULES.md), [10-NATIVE-PLATFORM-ARCHITECTURE.md](../10-NATIVE-PLATFORM-ARCHITECTURE.md)
* **Current Problem:** Single top-level `"types"` paired with `.d.ts + .d.cts` emits risks `attw` masquerading errors or TS `nodenext` nominal brand mismatches; root `"module"` is wrongly relied on for Metro default fallback (`resolverMainFields` inspects `['react-native', 'browser', 'main']`, ignoring `"module"`).
* **Required Change:** Define matched per-condition `"types"` inside `"react-native"`, `"import"`, and `"require"` exports entries (checked by `attw --profile node16,esmOnly,bundler` + `skipLibCheck: false`), clarify why `tokens`/`theme`/`core` ship `.cjs` alongside `.mjs` (`jest-expo`/Node CJS scripts), ensure `@evra-ui/native` & `@evra-ui/icons` point root `"react-native"` and `"main"` to CJS RN-ready JS and place `"react-native"` before `"import"` inside `"exports"`.
* **Proposed Wording / Architectural Direction:** *"Each export entry supplies matched conditional `"types"` declarations tested via `@arethetypeswrong/cli` (`node16`, `esmOnly`, `bundler`) and `skipLibCheck: false` without emitting conflicting branded type definitions. Native legacy Metro resolution relies on root `"react-native"` -> `"main"` (both compiled CJS RN entries, because Metro default `resolverMainFields: ['react-native', 'browser', 'main']` ignores `"module"`), while `"exports"` places `"react-native"` ahead of `"import"` for `unstable_enablePackageExports: true`."*
* **Risk If Not Corrected:** `@arethetypeswrong/cli` fails CI or `Expo 51–53+` Metro resolves ESM web/untranspiled files unexpectedly.
* **Acceptance Criteria:** `ADR-009`, `07-`, `10-`, and `18-` export matrices match EVRA-DOC-080 Sec. 2 cleanly.
* **Verification Evidence Required:** Green `SMK-02`, `SMK-03`, `SMK-10`, and `SMK-11` (`DVG-002`, `DVG-003`).
* **Maintainer Approval Required:** Yes (`EVRA-ADR-009` revision & re-acceptance by `Ezhil`).

### `P251-COR-008` — Clarify `@evra-ui/react` Root `"."` RSC Boundary, `"sideEffects"` CSS Path & Link `11`-Scenario Smoke Spec
* **Related Finding ID:** `P251-FND-008` (`MEDIUM`)
* **Affected ADR / Document(s):** `EVRA-ADR-009` (`v1.2.0` -> `v1.3.0`), [18-BUILD-AND-DISTRIBUTION-ARCHITECTURE.md](../18-BUILD-AND-DISTRIBUTION-ARCHITECTURE.md), [09-WEB-PLATFORM-ARCHITECTURE.md](../09-WEB-PLATFORM-ARCHITECTURE.md)
* **Current Problem:** `@evra-ui/react` root `"."` RSC behavior (`"use client"` barrel vs. mixed re-exports) and `"sideEffects": ["*.css"]` specificity are slightly loose, and `ADR-009` does not yet enumerate all `11` mandatory consumer smoke-test scenarios (`SMK-01`–`SMK-11`).
* **Required Change:** Define root `"."` barrel behavior unambiguously (recommend `@evra-ui/react/server` or per-component subpaths for pure RSC routes while interactive exports preserve `'use client'` via `preserveModules`), tighten `"sideEffects": ["./dist/**/*.css"]`, and link all `11` smoke scenarios (`SMK-01`–`SMK-11`) explicitly under Sec. 14 Validation Criteria.
* **Proposed Wording / Architectural Direction:** *"Server Components requiring zero client JS boundaries import from `@evra-ui/react/server` (AST-verified hookless/contextless); interactive subpaths and `@evra-ui/react` root exports retain per-module `"use client"` banners under Rollup `preserveModules: true`. CSS preservation uses `"sideEffects": ["./dist/**/*.css"]` and requires all `11` smoke tests (`SMK-01`–`SMK-11`) to pass prior to compatibility claims."*
* **Risk If Not Corrected:** App Router Server Components drag accidental client boundaries or bundlers mis-prune component stylesheets.
* **Acceptance Criteria:** Explicit root `"."` vs. `"./server"` guidance, scoped `"sideEffects"`, and `11` smoke references documented cleanly across `ADR-009`, `09-`, and `18-`.
* **Verification Evidence Required:** Green `SMK-07`, `SMK-08`, and `SMK-09` (`DVG-004`, `DVG-005`).
* **Maintainer Approval Required:** Yes (`EVRA-ADR-009` revision & re-acceptance by `Ezhil`).

### `P251-COR-009` — Fix `Changesets` `linked` Semantic Error Across `@evra-ui/headless-web`, `@evra-ui/react` & `@evra-ui/native`
* **Related Finding ID:** `P251-FND-009` (`HIGH`)
* **Affected ADR / Document(s):** `EVRA-ADR-011` (`v1.2.0` -> `v1.3.0`), [21-VERSIONING-AND-COMPATIBILITY-ARCHITECTURE.md](../21-VERSIONING-AND-COMPATIBILITY-ARCHITECTURE.md)
* **Current Problem:** Placing `@evra-ui/headless-web`, `@evra-ui/react`, and `@evra-ui/native` in a single `Changesets` `linked` group contradicts the stated goal of keeping Native releases independent from Web releases: official `Changesets` `linked` semantics jump lagging packages up to the group's highest published version and bump shared simultaneous releases to the highest bump tier!
* **Required Change:** Remove Web + Native from a shared `linked` array. Specify standard **Independent Versioning (`workspace:^` dependency propagation)** for `@evra-ui/native` (and `@evra-ui/icons`), keep `fixed` for pre-`1.0.0` shared foundation `["@evra-ui/tokens", "@evra-ui/theme", "@evra-ui/core"]` (re-evaluated post-`1.0`), and either mark `["@evra-ui/headless-web", "@evra-ui/react"]` Web-only `linked` (or independent with `workspace:^` cascade) — presenting explicit Web+Native coupling vs. Native-independence choice to `Ezhil`.
* **Proposed Wording / Architectural Direction:** *"Pre-`1.0.0` shared foundation packages (`tokens`, `theme`, `core`) use `Changesets` `fixed` grouping; `@evra-ui/native` and `@evra-ui/icons` are excluded from both `fixed` and `linked` groups so they version independently via `workspace:^` foundation dependency propagation without cross-platform Web/Native version jumps (evaluating optional Web-only `linked` `[headless-web, react]` independently)."*
* **Risk If Not Corrected:** A Web DOM breaking release (`2.0.0` on `@evra-ui/react`) silently forces `@evra-ui/native` from `1.0.x` to `2.0.0` on its next tiny Native bugfix.
* **Acceptance Criteria:** `EVRA-ADR-011` and `EVRA-DOC-057` accurately align with official `Changesets` `.changeset/config.json` behavior and the `5`-row scenario matrix in `EVRA-DOC-080` Sec. 5.
* **Verification Evidence Required:** Inspection of `EVRA-ADR-011` + Phase 05–07 `.changeset/config.json` dry-run fixture (`changeset version --snapshot`) proving Native stays at `1.0.x` across a Web `2.0.0` bump.
* **Maintainer Approval Required:** Yes (`EVRA-ADR-011` revision & Maintainer selection between Native independent vs. Web/Native coupled versioning by `Ezhil`).

### `P251-COR-010` — Clarify Bundled `NOTICE` vs. External/Optional `peerDependencies` & Disjunctive SPDX Ledger
* **Related Finding ID:** `P251-FND-010` (`MEDIUM`)
* **Affected ADR / Document(s):** `EVRA-ADR-011` (`v1.2.0` -> `v1.3.0`), [21-VERSIONING-AND-COMPATIBILITY-ARCHITECTURE.md](../21-VERSIONING-AND-COMPATIBILITY-ARCHITECTURE.md), [22-ARCHITECTURE-SECURITY-AND-RISK-REVIEW.md](../22-ARCHITECTURE-SECURITY-AND-RISK-REVIEW.md)
* **Current Problem:** `NOTICE` attribution rules blur bundled/distributed code with externalized dependencies and optional `peerDependencies` (`react-native-svg`), lack a formal disjunctive SPDX exception record schema, and omit an engineering-vs-legal-advice boundary note.
* **Required Change:** Distinguish external runtime `dependencies`, bundled/inlined third-party attributions (`THIRD_PARTY_NOTICES` inside `pnpm pack` tarball), optional `peerDependencies` (`react-native-svg` consumer-installed), and `devDependencies` (never runtime-bundled); define required exception metadata for resolved disjunctive expressions (`(A OR B)`); note that EVRA SPDX rules implement engineering governance rather than formal legal counsel.
* **Proposed Wording / Architectural Direction:** *"Published tarballs carry root `MIT LICENSE` and `THIRD_PARTY_NOTICES` covering all bundled or runtime-shipped `Apache-2.0`/`BSD` attributions; external optional peers (`react-native-svg`) remain consumer-installed and documented cleanly. Any disjunctive license metadata fails automated CI unless an explicit time-stamped Maintainer selection record exists. Governance checks enforce engineering policy, not formal legal advice."*
* **Risk If Not Corrected:** Missing attributions for bundled helpers or noisy false failures over optional peer `react-native-svg`.
* **Acceptance Criteria:** Clear `4`-tier dependency license/`NOTICE` distinction + exception log schema in `ADR-011`, `21-`, and `22-`.
* **Verification Evidence Required:** Phase 05–07 license-gate negative fixture test (`UNLICENSED`, `(GPL-3.0 OR MIT)` unapproved, bundled `Apache-2.0` missing `NOTICE`).
* **Maintainer Approval Required:** Yes (`EVRA-ADR-011` revision & re-acceptance by `Ezhil`).

### `P251-COR-011` — Define Gate 1 `devDependency` CVE Scope, Gate 2 Tarball Checksum & Gate 3 OIDC Canary Rules
* **Related Finding ID:** `P251-FND-011` (`MEDIUM`)
* **Affected ADR / Document(s):** `EVRA-ADR-011` (`v1.2.0` -> `v1.3.0`), [21-VERSIONING-AND-COMPATIBILITY-ARCHITECTURE.md](../21-VERSIONING-AND-COMPATIBILITY-ARCHITECTURE.md)
* **Current Problem:** Gates 1–3 omit explicit CVE waiver expiry & `devDependencies` triage rules, Gate 2 unpacked artifact verification list (`README.md`, `LICENSE`, `NOTICE`, SHA-512), and Gate 3 `id-token: write` permission isolation & `--tag next` prerelease OIDC handling.
* **Required Change:** Add concrete failure triggers, runtime vs. build-tooling CVE triage with mandatory exception expiry dates, full Gate 2 tarball checklist, and least-privilege GitHub Actions OIDC release job specification covering both `latest` and prerelease `--tag next` publishes.
* **Proposed Wording / Architectural Direction:** *"Gate 1 blocks on unresolved runtime `Critical`/`High` CVEs and expired dev-tooling waivers; Gate 2 verifies `--frozen-lockfile`, unpacked `.tgz` allowlist (`dist/`, `package.json`, `README.md`, `LICENSE`, required `NOTICE`), `attw`, and SHA-512 digest; Gate 3 runs `npm publish --provenance` via OIDC (`id-token: write` restricted strictly to tagged release jobs) for both `latest` and canary tags."*
* **Risk If Not Corrected:** Ad-hoc CVE bypasses linger indefinitely or OIDC permissions leak onto untrusted PR CI workflows.
* **Acceptance Criteria:** Explicit negative failure matrix documented identically in `EVRA-ADR-011` Sec. 4.3 & `21-` Sec. 2.3.
* **Verification Evidence Required:** Phase 06–07 CI release-workflow inspection & negative dry-run gate tests.
* **Maintainer Approval Required:** Yes (`EVRA-ADR-011` revision & re-acceptance by `Ezhil`).

### `P251-COR-012` — Reconcile Question Ledger Qualifications & Synchronize Stale `v1.0.0` Architecture Documents
* **Related Finding ID:** `P251-FND-012` (`MEDIUM`), `P251-FND-013` (`MEDIUM`), `P251-FND-014` (`LOW`)
* **Affected ADR / Document(s):** [37-ADR-MAINTAINER-DECISION-REGISTER.md](../37-ADR-MAINTAINER-DECISION-REGISTER.md), [01-PHASE-02-OVERVIEW.md](../01-PHASE-02-OVERVIEW.md), [03-SYSTEM-CONTEXT-AND-BOUNDARIES.md](../03-SYSTEM-CONTEXT-AND-BOUNDARIES.md), [04-HIGH-LEVEL-SYSTEM-ARCHITECTURE.md](../04-HIGH-LEVEL-SYSTEM-ARCHITECTURE.md), [05-MONOREPO-AND-TOOLING-ARCHITECTURE.md](../05-MONOREPO-AND-TOOLING-ARCHITECTURE.md), [07-PACKAGE-DEPENDENCY-AND-BOUNDARY-RULES.md](../07-PACKAGE-DEPENDENCY-AND-BOUNDARY-RULES.md), [19-TESTING-ARCHITECTURE.md](../19-TESTING-ARCHITECTURE.md), [20-DOCUMENTATION-ARCHITECTURE.md](../20-DOCUMENTATION-ARCHITECTURE.md), [23-ARCHITECTURE-REQUIREMENTS-TRACEABILITY.md](../23-ARCHITECTURE-REQUIREMENTS-TRACEABILITY.md), [24-ARCHITECTURE-VALIDATION-AND-ACCEPTANCE.md](../24-ARCHITECTURE-VALIDATION-AND-ACCEPTANCE.md), [25-PHASE-02-COMPLETION-AND-REVIEW-REPORT.md](../25-PHASE-02-COMPLETION-AND-REVIEW-REPORT.md)
* **Current Problem:** `EVRA-DOC-073` labels `Q-002`, `Q-003`, `Q-019` `RESOLVED_IN_ADR` without explicit remaining-execution column separation, while unmodified `v1.0.0` docs (`01-`, `03-`, `04-`, `05-`) and minor lines in `07-`/`19-`/`20-`/`25-` still mention `8-package`, `tsup`, `Docs/Storybook`, standalone `@evra-ui/headless-native`, and `ADR-010 PROPOSED`.
* **Required Change:** Update `EVRA-DOC-073` ledger clarity (`Design Decision Accepted — Downstream Spec/Runtime Execution Pending`), remove stale pre-02.2 `8-package` / `tsup` / `Storybook` / `headless-native` primary references from `01-`–`20-` to match accepted `EVRA-ADR-001` & `EVRA-ADR-010`, and sync `23-`–`25-` after `P251-COR-001`–`011` complete.
* **Proposed Wording / Architectural Direction:** All Phase 02 documents reference the accepted `7`-package `@evra-ui/*` topology (`@evra-ui/native/headless`, `8`-pkg alternative noted historically only), `Rollup + PostCSS + tsc`, `apps/docs` without Storybook, and `ACCEPTED` `7` + revised `4` `v1.3.0` ADRs consistently.
* **Risk If Not Corrected:** New contributors or automated checks reading `01-`, `03-`, or `05-` implement deprecated `8`-package / `tsup` / `Storybook` infrastructure.
* **Acceptance Criteria:** Zero conflicting stale references across `EVRA-DOC-037`–`083`, `186`/`186` requirement statuses preserved, and `EVRA-DOC-013` untouched (`BLOCKED`).
* **Verification Evidence Required:** Automated cross-document regex check & Phase 02.5.2 QA verification run.
* **Maintainer Approval Required:** Yes (Phase 02.5.2 execution authorization & final Phase 02 approval by `Ezhil`).
