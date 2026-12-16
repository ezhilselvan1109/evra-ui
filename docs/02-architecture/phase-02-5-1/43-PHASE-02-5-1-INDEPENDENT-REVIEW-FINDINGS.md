# Phase 02.5.1 Independent Review Findings (`P251-FND-001`–`P251-FND-014`)

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-079` |
| **Title** | Phase 02.5.1 Independent Review Findings (`P251-FND-001`–`P251-FND-014`) |
| **Version** | `1.0.0` |
| **Status** | `IN_REVIEW` |
| **Owner** | Principal Software Architect & Independent Quality Auditor |
| **Reviewer** | Maintainer (`Ezhil` — Pending Phase 02.5.1 Review) |
| **Created Date** | `2026-12-16` |
| **Updated Date** | `2026-12-16` |
| **Purpose** | Document all independent technical review findings discovered across `EVRA-ADR-002`, `005`, `009`, and `011` (`v1.2.0`), their cross-cutting architecture specifications, the Question Reconciliation Ledger (`EVRA-DOC-073`), and legacy Phase 02 documentation prior to Phase 02.5.2 correction execution. |
| **Scope** | Workstreams A (`ADR-002`), B (`ADR-005`), C (`ADR-009`), D (`ADR-011`), Question Ledger integrity (`Q-001`–`Q-021`), and cross-document synchronization against repository baseline `ab50cb65ca3b555063ea1559a34d88a90e365bc5`. |
| **Related Documents** | [42-PHASE-02-5-1-OVERVIEW.md](./42-PHASE-02-5-1-OVERVIEW.md), [44-PHASE-02-5-1-TECHNICAL-VALIDATION-MATRICES.md](./44-PHASE-02-5-1-TECHNICAL-VALIDATION-MATRICES.md), [45-PHASE-02-5-1-CORRECTION-PLAN.md](./45-PHASE-02-5-1-CORRECTION-PLAN.md), [ADR-002](../adr/ADR-002-runtime-compatibility-floors-and-peer-dependencies.md), [ADR-005](../adr/ADR-005-native-styling-and-theme-resolution-engine.md), [ADR-009](../adr/ADR-009-build-distribution-esm-cjs-and-package-exports.md), [ADR-011](../adr/ADR-011-versioning-compatibility-and-supply-chain-governance.md), [37-ADR-MAINTAINER-DECISION-REGISTER.md](../37-ADR-MAINTAINER-DECISION-REGISTER.md) |
| **Related Requirements** | `FR-005`, `FR-028`–`032`, `FR-037`–`039`, `FR-046`–`048`, `CBR-009`, `TSR-003`–`009`, `NFR-002`, `NFR-011`–`018`, `NFR-025`, `NFR-029`–`030`, `PLR-001`–`018`, `A11Y-001`, `DXR-001`–`004`, `DTR-013`–`014`, `RCR-001`–`010` |

---

## 1. Findings Summary Overview

| Workstream | Finding ID(s) | Highest Severity | High-Level Audit Assessment |
|---|---|---|---|
| **A — `EVRA-ADR-002` Compatibility Tiers** | `P251-FND-001` (`LOW`), `P251-FND-002` (`MEDIUM`) | **`MEDIUM`** | Core separation (`Verified: NONE` vs. `Targeted` vs. `Unverified` vs. `Excluded`) and `4`-gate promotion rule are structurally solid; remaining gaps involve unbounded RN upper peer ranges with `react: "^18.2.0"` and browser/framework CI promotion matrix completeness. |
| **B — `EVRA-ADR-005` Styling & Theme Engine** | `P251-FND-003` (`HIGH`), `P251-FND-004` (`HIGH`), `P251-FND-005` (`MEDIUM`) | **`HIGH`** | Real technical gaps remain in `display: contents` semantic/accessibility guardrails, `ThemeContext` hydration JS/CSS state skew + CSP `nonce` + nested `mode="system"` semantics, and claiming `"zero collisions"` on a hash instead of canonical serialization. |
| **C — `EVRA-ADR-009` Build, Singleton & Exports** | `P251-FND-006` (`HIGH`), `P251-FND-007` (`HIGH`), `P251-FND-008` (`MEDIUM`) | **`HIGH`** | Cross-format `.mjs -> ../../cjs/_internal/context.cjs` wrapper creates strict ESM/Edge, Vite pre-bundle, and RSC `'use client'` hazards; `.d.ts` + `.d.cts` split risks TS nominal mismatch; Metro ignores top-level `"module"` by default; `"."` RSC edge needs explicit tightening. |
| **D — `EVRA-ADR-011` Versioning & Supply Chain** | `P251-FND-009` (`HIGH`), `P251-FND-010` (`MEDIUM`), `P251-FND-011` (`MEDIUM`) | **`HIGH`** | **Critical tool semantic defect:** placing `headless-web`, `react`, and `native` into a single `Changesets` `linked` array forces shared version pacing across Web and Native rather than independent Native releases; `NOTICE` peer-vs-bundled boundaries and Gate 1–3 failure specs need tightening. |
| **E — Governance Ledger & Stale `v1.0.0` Docs** | `P251-FND-012` (`MEDIUM`), `P251-FND-013` (`MEDIUM`), `P251-FND-014` (`LOW`) | **`MEDIUM`** | `EVRA-DOC-073` `RESOLVED_IN_ADR` entries (`Q-002`, `Q-003`, `Q-019`) need clearer separation from pending Phase 03–06 validation; `6` legacy `v1.0.0` docs (`01-`, `03-`, `04-`, `05-`, `19-`, `20-`) retain pre-02.2 `8-package`/`tsup`/`Storybook` wording. |

---

## 2. Workstream A Findings — `EVRA-ADR-002` (Compatibility Floors & Peer Dependencies)

### `P251-FND-001` — Unbounded Native Upper `react-native: ">=0.74.0"` Paired with `react: "^18.2.0"` Risks False Peer Conflict in Unverified Expo `53+` / RN `0.78+` Workspaces
* **Severity:** `LOW`
* **Location & Evidence:** [ADR-002](../adr/ADR-002-runtime-compatibility-floors-and-peer-dependencies.md) Sec. 4 Option A.2 (`L31`, `L33`), [21-VERSIONING-AND-COMPATIBILITY-ARCHITECTURE.md](../21-VERSIONING-AND-COMPATIBILITY-ARCHITECTURE.md) Sec. 3 (`L52`).
* **Technical Analysis:** `@evra-ui/native` specifies `peerDependencies: { "react": "^18.2.0", "react-native": ">=0.74.0" }` while classifying Expo SDK `53+` / `RN 0.79+` and Native `React 19` (`RN >=0.78+`) as `Unverified`. Because `>=0.74.0` has no upper cap (`<0.78` or scoped `0.74–0.77` warning), a consumer installing `@evra-ui/native` on an unverified React Native `0.78+` / React `19` app satisfies `react-native: >=0.74.0` cleanly while failing `react: ^18.2.0` (`ERR_PNPM_PEER_DEP_ISSUES`), whereas `@evra-ui/core` accepts `^18.2.0 || ^19.0.0`. Simultaneously, monorepos combining Web (`React 19`) and Native (`React 18`) apps require isolated `pnpm` workspace/catalog peer boundaries rather than hoisted root React conflicts.
* **Affected ADRs & Requirements:** `EVRA-ADR-002` (`Q-001`, `Q-012`); `PLR-008`, `PLR-009`, `NFR-011`, `DXR-001`, `RCR-008`.
* **Required Fix (`P251-COR-001`):** Document exact `0.x` Native candidate ceiling clarity (either document explicit tested RN minor ceiling vs. intentional `>=0.74.0` upper-open peer behavior when Native React 19 upgrade is verified via `ADR-002`), and document dual-React `pnpm` monorepo isolation rules (`pnpm` non-hoisted / workspace React isolation) prior to claiming multi-app monorepo compatibility.

### `P251-FND-002` — Promotion Gate `4`-Step Policy Omits Multi-Engine Browser Coverage & Framework/Router Matrix Edge Cases (`Next.js 14` vs. `15`, `PLR-003`)
* **Severity:** `MEDIUM`
* **Location & Evidence:** [ADR-002](../adr/ADR-002-runtime-compatibility-floors-and-peer-dependencies.md) Sec. 4–5 (`L32`, `L44`–`L50`), [09-WEB-PLATFORM-ARCHITECTURE.md](../09-WEB-PLATFORM-ARCHITECTURE.md) Sec. 2 (`L37`) & Sec. 5 (`L63`).
* **Technical Analysis:** `EVRA-ADR-002` `v1.2.0` cleanly sets `Officially Supported (Verified)` = `NONE` (`0` versions) and separates the `4`-gate CI promotion rule. However:
  1. Sec. 3 cites evergreen Chromium/Firefox/Safari (`PLR-003`), yet Gate 2/3 (`L46`–`L49`) neither specifies whether Chromium-only Playwright passes a version row or whether Firefox/WebKit (`Playwright` Safari engine) is required for Web component promotion.
  2. Next.js `15.x` App Router vs. Pages Router parity needs explicit smoke verification under **both** `React 19` (App Router default) and `React 18` (Pages Router option) plus explicit capture of exact upstream Node.js toolchain floor (`Node >=20.11.0` EVRA CI floor vs. Next.js upstream `>=18.17`/`18.18`).
  3. Promotion granularity (per-combination matrix cells vs. package-wide stamp) is underspecified: passing Next.js `15` App Router MUST NOT auto-promote untested `Next.js 14` or `Vite 6`.
* **Affected ADRs & Requirements:** `EVRA-ADR-002`, `EVRA-ADR-010` (smoke scope alignment — note `ADR-010` stays `ACCEPTED`); `PLR-001`, `PLR-002`, `PLR-003`, `PLR-018`, `RCR-008`.
* **Required Fix (`P251-COR-002`):** Bind promotion strictly **per verified matrix cell** (exact framework version + React version + bundler + browser engine suite + CI run SHA), include WebKit/Firefox/Chromium Playwright matrix rules under Gate 3, and split `Next.js 14 (React 18)` vs. `Next.js 15 (React 18 Pages / React 19 App)` explicitly in the `Targeted` matrix.

---

## 3. Workstream B Findings — `EVRA-ADR-005` (Subtree Rendering, Pre-Hydration & Native Structural Cache)

### `P251-FND-003` — `display: contents` Fallback Wrapper Carries Browser Accessibility-Tree & Styling Hazards Unless Strictly Inert
* **Severity:** `HIGH`
* **Location & Evidence:** [ADR-005](../adr/ADR-005-native-styling-and-theme-resolution-engine.md) Sec. 4 Option C.1 (`L32`–`L33`), [15-THEME-ARCHITECTURE.md](../15-THEME-ARCHITECTURE.md) Sec. 2.1 (`L47`–`L48`).
* **Technical Analysis:** In `EVRA-ADR-005` `v1.2.0`, when a consumer uses a subtree `<ThemeProvider>` without `getThemeProps()`, Web `ThemeProvider` still renders `<div data-evra-theme={resolved.mode} style={{ ...deltaCssVars, display: "contents" }}>`. Per **MDN Web Docs (`<display-box>` / `display: contents`, verified `2026-12-16`)**:
  1. `display: contents` suppresses principal layout box generation — eliminating `background`, `border`, `padding`, `margin`, `width`/`height`, and scroll containers if any style or box behavior is expected on the host.
  2. Historically and across browser accessibility-tree implementations, `display: contents` caused browsers/screen readers to strip semantic elements or break wrapper roles/focus exposure if ARIA roles, landmarks, `tabIndex`, or semantic props were applied to that wrapper.
  * While an *inert*, attribute-minimal `<div>` with no semantic role generally hides the div without corrupting child roles, the current ADR omits explicit **API invariants forbidding semantic/styling props (`className`, `role`, `aria-*`, `tabIndex`) on the `display: contents` fallback** and allows consumers to discover box-loss bugs late.
* **Affected ADRs & Requirements:** `EVRA-ADR-005`; `FR-030`, `TSR-006`, `NFR-006`, `A11Y-001`.
* **Required Fix (`P251-COR-003`):** Upgrade `ADR-005` and `15-THEME-ARCHITECTURE.md` to: (a) enforce strict TypeScript/runtime prohibition against `role`, `aria-*`, `tabIndex`, or visual box props on the transparent `display: contents` fallback element, (b) document concrete code/render patterns positioning `target="document"` (`<html>`) and `getThemeProps()` (consumer-owned real layout box) as mandatory whenever backgrounds/landmarks/overflow apply, and (c) require Playwright accessibility-tree + screen-reader parity testing of the `display: contents` subtree case in `DVG-008`.

### `P251-FND-004` — SSR Pre-Hydration `mode="system"` Leaves `useTheme().mode` Client Hydration Skew, CSP `nonce` Rules & Nested Subtree Behavior Ambiguous
* **Severity:** `HIGH`
* **Location & Evidence:** [ADR-005](../adr/ADR-005-native-styling-and-theme-resolution-engine.md) Sec. 4 Option C.2 (`L36`–`L37`) & Sec. 8 (`L56`), [15-THEME-ARCHITECTURE.md](../15-THEME-ARCHITECTURE.md) Sec. 2.1 (`L50`–`L51`), [22-ARCHITECTURE-SECURITY-AND-RISK-REVIEW.md](../22-ARCHITECTURE-SECURITY-AND-RISK-REVIEW.md) Sec. 1 (`L24`–`L25`).
* **Technical Analysis:** Three subtle gaps exist in the `v1.2.0` pre-hydration design:
  1. **CSS-First vs. React JS State Hydration Split:** `getThemeInitScript()` sets `data-evra-theme` on `<html>` pre-paint so CSS tokens render without visual flash (`0` FOUC). However, `ThemeProvider` React Context state (`useTheme().resolvedMode`) **cannot** read `<html>` / `matchMedia` synchronously during initial hydration render if the server rendered fallback (`"light"`) — otherwise any React child rendering JSX conditional on `useTheme().resolvedMode` (e.g., sun/moon toggle icon text/aria-label) will throw a **React hydration mismatch (`#418` / `#425`)**! Therefore, the ADR MUST explicitly contract that: (i) initial client hydration pass matches SSR fallback `defaultMode` in React state and updates post-mount in `useEffect` (accepting a post-mount icon/JS sync unless CSS-driven icon visibility `[data-evra-theme="dark"]` is used), AND (ii) **never** reads `window`/`document.documentElement.dataset` during render!
  2. **CSP Strict `script-src` & Argument Escaping (`NFR-013`):** Returning a generated inline JS string from `getThemeInitScript({ storageKey?, defaultMode? })` conflicts with strict `script-src` CSP unless consumer apps attach `<script nonce={nonce}>` (without EVRA using `dangerouslySetInnerHTML` inside library components). Moreover, `storageKey` and `defaultMode` interpolated into generated JS MUST be serialized safely via strict regex/allowlist + `JSON.stringify` (never raw template interpolation) to eliminate XSS risk (`NFR-013`).
  3. **Nested `mode="system"` Under Explicit Parent Theme:** Parenthesized note (`L37`: *"Nested `mode="system"` subtrees inherit resolved root mode cleanly"*) is ambiguous when an explicit dark parent (`<ThemeProvider mode="dark">`) wraps `<ThemeProvider mode="system">`: does `"system"` mean **OS `prefers-color-scheme`** (via `matchMedia`) or **"inherit parent"** (`mode="inherit"` vs `"system"`)? Both SSR/Pages Router `_document.tsx` `<Head>` and App Router `app/layout.tsx` `<head>` wiring also need explicit specification.
* **Affected ADRs & Requirements:** `EVRA-ADR-005`; `FR-030`, `PLR-004`, `PLR-006`, `NFR-013`, `DXR-014`.
* **Required Fix (`P251-COR-004`):** Specify exact two-phase hydration contract (CSS attribute pre-paint vs. deterministic SSR-matched first render + post-mount JS sync, plus CSS-driven icon avoidance pattern), mandate safe `JSON.stringify` + `defaultMode` enum guard inside `getThemeInitScript()`, document `<script nonce={...}>` CSP ownership (`App Router` & `Pages Router`), and disambiguate `mode="system"` (always OS `prefers-color-scheme`) vs. parent theme inheritance.

### `P251-FND-005` — Native `themeCacheKey` Claims `"0 Key Collisions"` on a Hash Function & Underspecifies Structural Serialization Edges
* **Severity:** `MEDIUM`
* **Location & Evidence:** [ADR-005](../adr/ADR-005-native-styling-and-theme-resolution-engine.md) Sec. 4 Option C.3 (`L39`, `L41`) & Sec. 14 (`L85`), [15-THEME-ARCHITECTURE.md](../15-THEME-ARCHITECTURE.md) Sec. 2.2 (`L56`–`L57`).
* **Technical Analysis:**
  1. **Hash Collision Fallacy:** `EVRA-ADR-005` (`L39`) describes `themeCacheKey` as a *"canonical structural hash"* and Sec. 14 (`L85`) asserts *"`0` key collisions on token changes"*. Any fixed-width non-bijective hash (32-bit FNV-1a, DJB2, Murmur, etc.) has non-zero collision probability — AND because JavaScript `Map<string, StyleSheetStyles>` keys in React Native only compare keys once per `ThemeProvider` change or cached lookup, **either** `themeCacheKey` MUST be a **exact bijective canonical serialization string** (with canonical structural format, guaranteeing mathematical `0` collisions!) OR a cryptographic-grade digest (e.g., deterministic canonical string + structural comparison fallback in dev / 128-bit collision note) — never claiming "zero collisions" for an unspecified non-cryptographic hash!
  2. **Serialization Edge Cases:** Spec does not define canonical serialization rules for array tokens (`shadowOffset`, `fontFamily` fallback lists), nested custom extension tokens (`FR-041` `PROPOSED`), explicit `{ a: undefined }` vs omitted keys, `NaN`/`Infinity` floats, or non-JSON-serializable values (functions, Symbols, circular references passed accidentally to `createTheme()`).
  3. **RN Native Bridge Allocation Note:** Per-component bounded JS `Map` eviction (`maxEntries = 16`) limits JS memory, while `StyleSheet.create(...)` internals in React Native historically registered immutable style IDs if unbounded dynamic themes thrash — validating both hit rate AND style ID growth during `DVG-007` profiling (`NFR-002` stays `TARGET_PENDING`) is necessary.
* **Affected ADRs & Requirements:** `EVRA-ADR-005`; `FR-029`, `FR-041` (`PROPOSED`), `TSR-005`, `TSR-009`, `NFR-002` (`TARGET_PENDING`), `NFR-004`.
* **Required Fix (`P251-COR-005`):** Define canonical structural `themeCacheKey` as a **deterministic canonical JSON-like sorted-key serialization** (sorted keys, length-delimited strings/arrays, omitted `undefined` keys, dev/runtime `throw` on functions/`Symbol`/circular refs/`NaN`), drop unsupported "hash has 0 collisions" phrasing in favor of exact bijective key identity (or cryptographic hash + dev collision guard), and note RN `StyleSheet.create` style-registration churn guardrails under `DVG-007`.

---

## 4. Workstream C Findings — `EVRA-ADR-009` (Build Pipeline, Context Singleton, RSC & Smoke Matrix)

### `P251-FND-006` — `dist/esm/*` Importing `dist/cjs/_internal/context.cjs` Breaks Strict ESM Edge Runtimes, Vite Pre-Bundling & RSC `'use client'` Tracking
* **Severity:** `HIGH`
* **Location & Evidence:** [ADR-009](../adr/ADR-009-build-distribution-esm-cjs-and-package-exports.md) Sec. 4.3 (`L44`–`L45`), [18-BUILD-AND-DISTRIBUTION-ARCHITECTURE.md](../18-BUILD-AND-DISTRIBUTION-ARCHITECTURE.md) Sec. 2.2 (`L51`–`L52`).
* **Technical Analysis:** `EVRA-ADR-009` (`v1.2.0`) proposes fixing same-package ESM/CJS React Context splitting by emitting stateful Contexts once inside `dist/cjs/_internal/theme-context.cjs` and making **both `dist/cjs/*` and `dist/esm/*` import that `.cjs` file directly**. While that works inside desktop Node.js `import` + `require` (via CJS interop), it creates three serious cross-bundler/runtime risks:
  1. **Strict ESM-Only / Edge / Custom Bundler Environments:** Runtimes that lack CommonJS `createRequire` or ship pure ESM-only execution fail when ESM bundles statically `import` a `.cjs` file that expects Node `module.exports` / `require("react")`!
  2. **Vite `optimizeDeps` & Dual Pre-Bundling:** In Vite dev mode (`resolve.dedupe`), `.mjs` files importing relative `../cjs/_internal/context.cjs` can cause Vite's esbuild pre-bundler vs. SSR externalization to wrap CJS `module.exports` differently from source ESM unless explicitly configured and verified.
  3. **Next.js App Router `"use client"` Boundary Loss:** Rollup static chunks splitting `ThemeContext` into `_internal/context.cjs` outside `"use client"`-preserved entry chunks risk dropping React Server Component client-module boundaries or triggering CJS-require warnings in Next.js Turbopack/Edge!
  4. **Scope of Claim Precision:** Even when fixed within one installed package copy, **multiple installed copies in `node_modules`** (`pnpm` peer mismatch / hoisted duplicate) STILL break Context identity unless package-manager peer deduplication holds — which dev diagnostics detect rather than solve automatically.
* **Affected ADRs & Requirements:** `EVRA-ADR-009`; `FR-030`, `FR-037`, `PLR-004`, `PLR-005`, `PLR-015`, `DXR-001`.
* **Required Fix (`P251-COR-006`):** Refine `ADR-009` Sec. 4.3 & `EVRA-DOC-054` to: (a) explicitly evaluate standard **CJS-state-wrapper caveats** (pure-ESM edge compatibility, Vite `optimizeDeps`, `"use client"` banner retention on internal context chunks) vs. alternative pure-ESM primary + CJS wrapper or Node `module-sync` condition (`Node >=22.12` / fallback evaluation), (b) define exact failure diagnostics when multi-copy `node_modules` duplicates occur (`globalThis` **diagnostic warning counter ONLY**, NOT pretending `Symbol.for()` merges isolated bundles!), and (c) require explicit **Next.js App Router + Pages SSR + Vite + Node dual `import`/`require` interop smoke pass** (`DVG-006`) before claiming singleton safety.

### `P251-FND-007` — Separate `.d.ts` / `.d.cts` Declarations Risk Type-Identity Mismatch & Metro Default Ignores `"module"` Field
* **Severity:** `HIGH`
* **Location & Evidence:** [ADR-009](../adr/ADR-009-build-distribution-esm-cjs-and-package-exports.md) Sec. 4.2 (`L34`–`L39`) & Sec. 4.5 (`L51`–`L52`), [18-BUILD-AND-DISTRIBUTION-ARCHITECTURE.md](../18-BUILD-AND-DISTRIBUTION-ARCHITECTURE.md) Sec. 1 Fig. (`L26`: `dist/types/*.d.ts + .d.cts`), [07-PACKAGE-DEPENDENCY-AND-BOUNDARY-RULES.md](../07-PACKAGE-DEPENDENCY-AND-BOUNDARY-RULES.md) Sec. 4 (`L114`).
* **Technical Analysis:**
  1. **TypeScript Declaration Topology (`@arethetypeswrong/cli`):** `EVRA-DOC-054` Fig. 1 emits `.d.ts + .d.cts`, while `ADR-009` Sec. 4.5 places a single top-level `"types"` condition before `"import"` and `"require"`. Under TypeScript `"moduleResolution": "nodenext"`, referencing a single `.d.ts` file from inside `"require": { "default": "./dist/cjs/index.cjs" }` **without** per-condition `"types"` (`.d.cts` matching `.cjs` and `.d.mts` matching `.mjs`) causes `attw` **`Masquerading as CJS` / `False ESM`** failures! Conversely, duplicating unrelated `.d.mts` and `.d.cts` files across ESM and CJS imports in the same TS project causes **brand/unique-symbol nominal mismatches (`TS2345`)** unless `.d.cts`/`.d.mts` declare shared types or export clean matched conditions tested directly by `attw --profile node16,esmOnly,bundler`!
  2. **Metro Resolution Order (`metrobundler.dev`, verified `2026-12-16`):** Standard React Native Metro with `unstable_enablePackageExports: false` evaluates `resolverMainFields: ['react-native', 'browser', 'main']` — it **never inspects `"module"`** by default! Meanwhile, when `unstable_enablePackageExports: true` (Expo `53+` / RN `0.79+` or opt-in Metro config), Metro **completely bypasses `resolverMainFields`** and evaluates `"exports"` using `unstable_conditionNames` (recommending `['react-native', 'require', 'import']`). Consequently:
     - Top-level `"react-native"` and `"main"` on `@evra-ui/native` & `@evra-ui/icons` MUST point strictly to compiled Metro-compatible CJS `.cjs`/`.js` builds (never `.mjs`), while `"exports"` `"react-native"` condition MUST precede `"import"` so ESM-enabled Metro never loads DOM `<svg>` or Web chunks!
     - `@evra-ui/tokens` and `@evra-ui/theme` dual `.mjs`/`.cjs` justification must also clarify whether pure-ESM `.mjs` breaks React Native `Jest` (`jest-expo` runs Node `require()` by default, justifying `.cjs` on `tokens`, `theme`, and `core` cleanly).
* **Affected ADRs & Requirements:** `EVRA-ADR-009`, `EVRA-ADR-002`; `FR-046`, `NFR-012`, `NFR-025`, `PLR-012`, `PLR-015`, `DXR-003`–`004`.
* **Required Fix (`P251-COR-007`):** Specify matched `"import": { "types": ..., "default": ... }` and `"require": { "types": ..., "default": ... }` (plus `"types"` inside `"react-native"`) in `package.json` `"exports"`, verify zero TS nominal brand mismatch via `tsc --moduleResolution nodenext` + `attw`, document exact Metro `resolverMainFields` (`['react-native', 'browser', 'main']`) vs. `unstable_enablePackageExports: true` precedence, and remove ambiguity over `./tokens.css` CSS export rules on `@evra-ui/tokens`.

### `P251-FND-008` — `@evra-ui/react` Root Barrel `"."` vs. `./server` RSC Contract & `"sideEffects"` CSS Tree-Shaking Precision
* **Severity:** `MEDIUM`
* **Location & Evidence:** [ADR-009](../adr/ADR-009-build-distribution-esm-cjs-and-package-exports.md) Sec. 4.4–4.5 (`L47`–`L50`), [09-WEB-PLATFORM-ARCHITECTURE.md](../09-WEB-PLATFORM-ARCHITECTURE.md) Sec. 2 (`L38`–`L40`).
* **Technical Analysis:** Marking `@evra-ui/react` root `"."` as a client entry (`L48`) creates an implicit edge case: if root `dist/esm/index.mjs` carries `"use client"`, then importing even a `STYLED_ONLY` badge from `@evra-ui/react` converts an RSC subtree into a Client Component unless consumers import `@evra-ui/react/server`; conversely, if root `index.mjs` omits `"use client"` and re-exports `"use client"` submodules under Rollup `preserveModules: true`, Next.js/Turbopack barrel optimization (`optimizePackageImports`) or `import *` namespace access in a Server Component can trigger runtime errors when evaluating interactive exports without module-level separation! Additionally, `"sideEffects": ["*.css"]` (root glob) vs. `"sideEffects": ["./dist/**/*.css"]` (explicit package-relative CSS paths) affects whether bundlers safely tree-shake unused component JS subpaths without dropping component CSS imports.
* **Affected ADRs & Requirements:** `EVRA-ADR-009`, `EVRA-ADR-004` (`ACCEPTED`, verify downstream `DVG-005` alignment); `FR-037`, `FR-048`, `PLR-005`, `NFR-015`–`016` (`TARGET_PENDING`).
* **Required Fix (`P251-COR-008`):** Require `@evra-ui/react` root `"."` to explicitly document its RSC contract (either client-marked root recommending `@evra-ui/react/server` + per-component `./<comp>` imports for Server Components, verified against Next.js `14`/`15` RSC tree-shaking smoke tests), specify explicit `"sideEffects": ["./dist/**/*.css"]`, and link all `11` consumer smoke-test scenarios defined in `EVRA-DOC-080`.

---

## 5. Workstream D Findings — `EVRA-ADR-011` (Changesets Grouping, Transitive Licenses & Release Gates)

### `P251-FND-009` — CRITICAL TOOL MISCONCEPTION: Changesets `linked` Array Forces Shared Version Pacing Across `@evra-ui/headless-web`, `@evra-ui/react`, and `@evra-ui/native`
* **Severity:** `HIGH`
* **Location & Evidence:** [ADR-011](../adr/ADR-011-versioning-compatibility-and-supply-chain-governance.md) Sec. 4.1 (`L31`) & Sec. 5 (`L46`) & Sec. 9 (`L63`), [21-VERSIONING-AND-COMPATIBILITY-ARCHITECTURE.md](../21-VERSIONING-AND-COMPATIBILITY-ARCHITECTURE.md) Sec. 1 (`L25`).
* **Technical Analysis:** Both `ADR-011` (`v1.2.0`) and `EVRA-DOC-057` configure:
  > *"`linked` / dependency-driven `workspace:^`: `@evra-ui/headless-web`, `@evra-ui/react`, and `@evra-ui/native` bump independently for platform-local fixes (`@evra-ui/native` bugfix does not bump `@evra-ui/react`!)..."*
  Per **official Changesets documentation (`github.com/changesets/changesets` — `fixed-packages.md` & `linked-packages.md`, verified `2026-12-16`)**:
  1. **`fixed`:** Forces every package in the array to bump and publish at the exact same highest calculated version on every release touching any member — even untouched packages.
  2. **`linked`:** Does NOT force untouched packages to publish immediately, **HOWEVER**, when any member package receives a changeset and is published, **Changesets synchronizes its version progression with the highest current version across ALL members of the `linked` array**! For example, if Web `@evra-ui/react` advances to `2.0.0` (e.g., DOM breaking change) while `@evra-ui/native` is at `1.1.0`, the next tiny patch on `@evra-ui/native` inside a shared `linked` group jumps `@evra-ui/native` straight to `2.0.0` alongside `@evra-ui/react`!
  3. **Truly Independent + Dependency Propagation (Omitting from `fixed` & `linked`):** Leaving `@evra-ui/native` **outside** both `fixed` and `linked` (with `workspace:^` on `@evra-ui/tokens`/`theme`/`core`) is how Changesets natively keeps `@evra-ui/native` completely independent of `@evra-ui/react` / `@evra-ui/headless-web` version numbers while **still automatically updating dependent package manifests/ranges** whenever shared foundation packages publish a breaking/minor change!
  4. **Pre-`1.0.0` Foundation Cascade:** Furthermore, in `0.x` SemVer, minor bumps on `fixed` `tokens`/`theme`/`core` break caret `^0.x.y` ranges, automatically triggering patch/minor updates on `react`, `native`, and `headless-web` — meaning `linked` across Web & Native adds cross-platform version jump risk for zero benefit unless Maintainer explicitly *wants* Web and Native version tracks tied together!
* **Affected ADRs & Requirements:** `EVRA-ADR-011`; `RCR-001`–`RCR-003`, `RCR-006`, `NFR-029`, `Q-009` scope alignment.
* **Required Fix (`P251-COR-009`):** Remove the false equivalence between `linked` and independent versioning in `EVRA-ADR-011` and `EVRA-DOC-057`. Present Maintainer (`Ezhil`) with an explicit choice in `ADR-011` `v1.3.0`:
  * **Recommended Refinement:** Keep `fixed` for pre-`1.0.0` shared foundation `["@evra-ui/tokens", "@evra-ui/theme", "@evra-ui/core"]` (re-evaluated post-`1.0`), optionally `linked` (or independent) ONLY for Web pair `["@evra-ui/headless-web", "@evra-ui/react"]`, and **completely ungrouped (independent + `workspace:^` cascade)** for `@evra-ui/native` and `@evra-ui/icons` — eliminating cross-platform Web/Native version number lockstep!

### `P251-FND-010` — Transitive `NOTICE` Attribution Scope (`dependencies` vs. Optional `peerDependencies`), Dual-License Policy & Legal Non-Advice Boundary
* **Severity:** `MEDIUM`
* **Location & Evidence:** [ADR-011](../adr/ADR-011-versioning-compatibility-and-supply-chain-governance.md) Sec. 4.2 (`L36`–`L39`), [21-VERSIONING-AND-COMPATIBILITY-ARCHITECTURE.md](../21-VERSIONING-AND-COMPATIBILITY-ARCHITECTURE.md) Sec. 2 (`L34`–`L37`), [22-ARCHITECTURE-SECURITY-AND-RISK-REVIEW.md](../22-ARCHITECTURE-SECURITY-AND-RISK-REVIEW.md) Sec. 1 (`L26`).
* **Technical Analysis:**
  1. **Tarball Attribution Scope:** `ADR-011` (`L38`) mandates collecting Apache-2.0 `NOTICE` and BSD attributions for transitive dependencies shipped inside npm tarballs/bundled output, while (`L36`) checks `devDependencies` against accidental runtime bundling. It does not explicitly distinguish **bundled/inlined dependencies** (where upstream `NOTICE`/LICENSE MUST travel inside EVRA's published npm tarball `THIRD_PARTY_NOTICES`) vs. **externalized runtime `dependencies`** vs. **optional `peerDependencies`** (`react-native-svg` in `@evra-ui/icons`, installed directly by the consumer app rather than shipped inside EVRA tarballs).
  2. **Disjunctive License Expressions & Exception Expiry:** `(GPL-3.0 OR MIT)` or `(Apache-2.0 OR BSD-3-Clause)` handling lacks a deterministic exception ledger format (requiring explicit Maintainer decision record + SPDX choice before release gate pass) and omits an explicit statement clarifying that automated SPDX/NOTICE governance enforces engineering supply-chain policy rather than substituting for formal legal counsel.
* **Affected ADRs & Requirements:** `EVRA-ADR-011`; `NFR-014`, `RCR-007`, `Q-009`, `ASM-003` (`MIT`).
* **Required Fix (`P251-COR-010`):** Partition license/NOTICE enforcement cleanly across (i) external runtime `dependencies`, (ii) bundled/re-exported third-party code (mandatory tarball `THIRD_PARTY_NOTICES`), (iii) `peerDependencies` (documented consumer graph obligation), and (iv) `devDependencies` (non-bundled verification); define formal disjunctive-SPDX exception record format and explicit engineering-policy vs. legal-counsel disclaimer.

### `P251-FND-011` — Release-Gate Negative Paths, Dev-Dependency CVE Exceptions & OIDC Provenance Details Need Concrete Criteria
* **Severity:** `MEDIUM`
* **Location & Evidence:** [ADR-011](../adr/ADR-011-versioning-compatibility-and-supply-chain-governance.md) Sec. 4.3 (`L40`–`L43`) & Sec. 14 (`L85`), [21-VERSIONING-AND-COMPATIBILITY-ARCHITECTURE.md](../21-VERSIONING-AND-COMPATIBILITY-ARCHITECTURE.md) Sec. 2.3 (`L38`–`L41`).
* **Technical Analysis:** Gate 1 (Vulnerability), Gate 2 (Package Integrity), and Gate 3 (Provenance & Signing) are properly separated in concept, but fail to specify:
  1. Exact behavior for **`devDependencies` / CI-tooling CVEs** in `pnpm audit` (e.g., whether a build-only `Critical` CVE affecting Rollup/Vitest tooling is scoped differently from runtime `dependencies`, and mandatory time-bounded expiry on any approved CVE waiver).
  2. Exact **Tarball Integrity** verification artifacts in Gate 2 (requiring `README.md`, `LICENSE`, conditional `THIRD_PARTY_NOTICES`/`NOTICE`, `SHA-512` tarball integrity hash + `npm publish --dry-run` file allowlist matching `"files"` / `.npmignore`).
  3. Exact **OIDC Provenance (`Sigstore` transparency log)** behavior in Gate 3 when releasing canary/prerelease builds (`--tag next`) vs. production tags (`latest`), including branch protection + required workflow identity (`id-token: write` permission restricted strictly to release job!).
* **Affected ADRs & Requirements:** `EVRA-ADR-011`, `EVRA-ADR-010` (CI pipeline handoff); `NFR-013`, `NFR-014`, `RCR-007`, `RCR-009`, `DTR-014`.
* **Required Fix (`P251-COR-011`):** Tighten Gate 1–3 blocking conditions, time-bounded CVE waiver rules, Gate 2 unpacked tarball verification checklist, and Gate 3 least-privilege GitHub Actions OIDC release workflow boundaries (`id-token: write` isolated from PR build jobs).

---

## 6. Workstream E Findings — Question Ledger & Cross-Document Synchronization

### `P251-FND-012` — `EVRA-DOC-073` `RESOLVED_IN_ADR` Labeling (`Q-002`, `Q-003`, `Q-019`) Can Misread as Implementation Completion
* **Severity:** `MEDIUM`
* **Location & Evidence:** [37-ADR-MAINTAINER-DECISION-REGISTER.md](../37-ADR-MAINTAINER-DECISION-REGISTER.md) Sec. 4 (`L68`, `L69`, `L85`) & [25-PHASE-02-COMPLETION-AND-REVIEW-REPORT.md](../25-PHASE-02-COMPLETION-AND-REVIEW-REPORT.md) Sec. 4 (`L53`).
* **Technical Analysis:** In `EVRA-DOC-073` Sec. 4, `Q-002` (`@evra-ui/*` scope), `Q-003` (package boundaries & headless granularity), and `Q-019` (exclude `sx`, Web `onClick` / Native `onPress`) carry status `RESOLVED_IN_ADR` because `ADR-001`/`003`/`006`/`007`/`008` were `ACCEPTED` by `Ezhil` on `2026-12-16`. However:
  * `Q-002` architectural scope choice is accepted, yet npm registry scope ownership/availability check (`@evra-ui/*`) and `package.json` manifest publication remain unverified until Phase 05–07.
  * `Q-003` boundary model (`7` packages + `@evra-ui/native/headless` + `3`-tier classification) is accepted, yet Phase 03 M1 component cataloguing (`Q-005`/`Q-020`) and Phase 05 TypeScript/ESLint DAG enforcement (`DVG-002`) remain pending.
  * `Q-019` prop model (`onClick`/`onPress`, no `sx`) is accepted, yet Phase 04 `CBR-015` component API diff specs remain pending.
* **Affected Docs & Questions:** `EVRA-DOC-073` (`37-`), `EVRA-DOC-061` (`25-`); `Q-002`, `Q-003`, `Q-019` *(plus verifying all `21` questions preserve Phase 00–01 constraints)*.
* **Required Fix (`P251-COR-012`):** Preserve `ACCEPTED` ADR status while renaming or qualifying `RESOLVED_IN_ADR` in `EVRA-DOC-073` (e.g., `DESIGN_ACCEPTED_PENDING_EXECUTION` or adding an explicit **`Remaining Downstream Dependency`** column) so no audit mistakes architecture decision closure for runtime/npm/spec verification.

### `P251-FND-013` — Legacy Pre-02.2 / Pre-02.4 Baseline Phrasing Persists Across Six Unmodified `v1.0.0` Phase 02 Documents
* **Severity:** `MEDIUM`
* **Location & Evidence (Directly Verified Lines):**
  * [01-PHASE-02-OVERVIEW.md](../01-PHASE-02-OVERVIEW.md) (`EVRA-DOC-037`, `v1.0.0`): `L43` (`"Logical 8-package layout"`), `L77` (`"PROPOSED 8-package topology"`), `L90` (`"tsup / Rollup + tsc"`).
  * [03-SYSTEM-CONTEXT-AND-BOUNDARIES.md](../03-SYSTEM-CONTEXT-AND-BOUNDARIES.md) (`EVRA-DOC-039`, `v1.0.0`): `L98` (`"Docs/Storybook"`, conflicting with `EVRA-ADR-010` `ACCEPTED` excluding Storybook from core workspace).
  * [04-HIGH-LEVEL-SYSTEM-ARCHITECTURE.md](../04-HIGH-LEVEL-SYSTEM-ARCHITECTURE.md) (`EVRA-DOC-040`): `L95` (`"@evra-ui/headless-native"` standalone without Option C `@evra-ui/native/headless` note).
  * [05-MONOREPO-AND-TOOLING-ARCHITECTURE.md](../05-MONOREPO-AND-TOOLING-ARCHITECTURE.md) (`EVRA-DOC-041`, `v1.0.0`): `L23` (`"8-package + private tooling layout"`), `L37` (`headless-native/` directory), `L75` (`T_HN["headless-native:build"]`).
  * [07-PACKAGE-DEPENDENCY-AND-BOUNDARY-RULES.md](../07-PACKAGE-DEPENDENCY-AND-BOUNDARY-RULES.md) (`EVRA-DOC-043`, `v1.2.0`): `L124` (`"in native/headless-native"`).
  * [19-TESTING-ARCHITECTURE.md](../19-TESTING-ARCHITECTURE.md) (`EVRA-DOC-055`) & [20-DOCUMENTATION-ARCHITECTURE.md](../20-DOCUMENTATION-ARCHITECTURE.md) (`EVRA-DOC-056`): `19-` `L45` cites `@evra-ui/headless-native`; `20-` `L49` cites `EVRA-ADR-010 PROPOSED` despite Phase 02.3 `ACCEPT`.
* **Technical Analysis:** Because Phase 02.2 and Phase 02.4 updated primarily downstream/register documents (`06-`, `09-`, `10-`, `13-`–`15-`, `18-`, `21-`–`22-`, `24-`–`26-`, `29-`–`30-`, `37-`), foundational `v1.0.0` documents (`01-`, `03-`, `04-`, `05-`) still depict pre-acceptance `8-package`, `headless-native`, `tsup`, and `Storybook` baselines that directly contradict `ACCEPTED` `EVRA-ADR-001` (`7` packages + `@evra-ui/native/headless`), `ACCEPTED` `EVRA-ADR-010` (no Storybook, `Vitest` + `Jest` + `apps/docs`), and `PROPOSED` `v1.2.0` `EVRA-ADR-009` (`Rollup + PostCSS + tsc`).
* **Affected Docs:** `EVRA-DOC-037`, `039`, `040`, `041`, `043` (`L124`), `055`, `056`.
* **Required Fix (`P251-COR-012`):** Synchronize all stale legacy baseline phrasing across those `7` documents to match the Maintainer-accepted architecture (`7` packages `@evra-ui/native/headless`, `Rollup + PostCSS + tsc`, `apps/docs` without core Storybook) in Phase 02.5.2.

### `P251-FND-014` — Summary Completion & Traceability Documents (`EVRA-DOC-059`, `060`, `061`) Need Combined Phase 02.5.2 Version & ADR Status Sync
* **Severity:** `LOW`
* **Location & Evidence:** [23-ARCHITECTURE-REQUIREMENTS-TRACEABILITY.md](../23-ARCHITECTURE-REQUIREMENTS-TRACEABILITY.md) (`EVRA-DOC-059`, `v1.1.0`), [25-PHASE-02-COMPLETION-AND-REVIEW-REPORT.md](../25-PHASE-02-COMPLETION-AND-REVIEW-REPORT.md) (`EVRA-DOC-061`, `v1.2.0`, `L38`, `L41`, `L45`).
* **Technical Analysis:** In `EVRA-DOC-061` Sec. 3 (`L38`, `L41`, `L45`), short ADR bullet summaries still compress `v1.1.0` phrasing (`"Ratify platform-split candidate floors"`, `"Adopt Dual ESM + CJS"`) alongside `v1.2.0` header wording, and `EVRA-DOC-059` (`v1.1.0`) was not bumped when `ADR-002`/`005`/`009`/`011` moved to `v1.2.0`. Meanwhile, `EVRA-DOC-059` **correctly** preserves all `186` requirement rows (`165` `APPROVED`, `20` `PROPOSED`, `1` `DEFERRED`).
* **Affected Docs:** `EVRA-DOC-059`, `EVRA-DOC-060`, `EVRA-DOC-061`.
* **Required Fix (`P251-COR-012`):** Re-sync `EVRA-DOC-059`–`061` summaries once the Phase 02.5.2 edits to `ADR-002`, `005`, `009`, `011` (`v1.3.0`) and `01-`..`21-` are applied, while preserving `186`/`186` requirement statuses and `EVRA-DOC-013` `BLOCKED` untouched.
