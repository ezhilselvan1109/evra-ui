# EVRA-ADR-009 — Build Pipeline, ESM/CJS Policy, Exports & Smoke Verification

| Field | Value |
|---|---|
| **ADR Identifier** | `EVRA-ADR-009` |
| **Title** | Retained `Rollup + PostCSS + tsc`, Dynamic Chunk-Relative `_internal/context.cjs` Externalization, Shared Neutral `.d.cts` Contract Types, Web-First `@evra-ui/icons` Exports & `Strict-ESM Edge: UNVERIFIED` |
| **Status** | `ACCEPTED` *(Formal Maintainer Acceptance — `Ezhil`, `2026-12-17`, Phase 02.8; `Strict-ESM Edge: UNVERIFIED` & Packed Smoke Gates Retained)* |
| **Date** | `2026-12-17` |
| **Version** | `1.5.0` *(Phase 02.5.6 Revision — Resolves `P255-FND-004`, `P255-FND-005` & `P255-FND-006`)* |

---

## 1. Context
During Phase 02.3 (`Ezhil`, `2026-12-16`), the Maintainer issued **`REVISE`** on `EVRA-ADR-009`. Across Phase 02.4 (`v1.2.0`), Phase 02.5.2 (`v1.3.0`, Decision B), and Phase 02.5.4 (`v1.4.0`), EVRA UI refined per-package exports, Context boundaries, and Metro fallbacks. Phase 02.5.5 independent maintainer review identified three remaining technical defects (**`P255-FND-004`**, **`P255-FND-005`**, **`P255-FND-006`**): (1) emitting `.d.mts`/`.d.cts` files that `export * from './<entry>.js'` fails under TypeScript `nodenext` (`TS1479`), requiring dual format-native declarations referencing a shared non-exported neutral `.d.cts` contract module; (2) Rollup `preserveModules: true` emits files at arbitrary directory depths (`dist/esm/index.mjs` vs. `dist/esm/components/...`), breaking a hardcoded `../../cjs/_internal/context.cjs` relative path, while Vite dev requires multi-subpath pre-bundling rather than excluding raw `.cjs` internals from `optimizeDeps`; and (3) `@evra-ui/icons` `"."` exports must prioritize `"browser"` before `"react-native"` to avoid Web bundlers hitting native code when `"react-native"` is enabled.

## 2. Problem Statement
How should EVRA UI's retained `Rollup + PostCSS + tsc` pipeline emit `nodenext`-clean declarations preserving `unique symbol` / nominal brands, compute per-chunk relative Rollup externals for `_internal/context.cjs` across `preserveModules: true`, guide Vite dev multi-subpath pre-bundling safely, enforce Web-first `@evra-ui/icons` `"."` export conditions + Metro fallbacks, bound Context singleton expectations honestly across all `10` runtimes (**`Strict-ESM Edge: UNVERIFIED`**), and keep all smoke claims `TEST_PENDING` on `SMK-01`–`12`?

## 3. Decision Drivers
* Retain **Hybrid `Rollup + PostCSS (postcss-modules + lightningcss) + tsc --emitDeclarationOnly`** (`EVRA-ADR-004` `ACCEPTED`), `@evra-ui/react/server` AST hookless split, `'use client'` boundaries, and Metro fallbacks.
* Eliminate `TS1479` hazards via dual format-native declarations (`.d.mts` / `.d.cts`) referencing a non-exported neutral shared `.d.cts` contract module via `import type` / `export type` (`P255-FND-004`).
* Externalize `_internal/context.cjs` in Rollup using dynamic per-chunk relative paths under `preserveModules: true` (`makeAbsoluteExternalsRelative: true`), and require cohesive Vite subpath `optimizeDeps` pre-bundling instead of `optimizeDeps.exclude` on raw `.cjs` internals (`P255-FND-005`).
* Prioritize `"browser"` before `"react-native"` on `@evra-ui/icons` `"."` exports (`"browser"` -> `"react-native"` -> `"import"` -> `"require"` -> `"default"`) while retaining `"./native"` and documenting legacy Metro `resolverMainFields` behavior (`P255-FND-006`).
* Classify **`Strict-ESM Edge` strictly as `UNVERIFIED`** (`Decision B`) and prohibit unverified compatibility claims ahead of packed `.tgz` CI runs (`SMK-01`–`12`).

## 4. Considered Options
1. **Build Pipeline (Retained):** **Option 2C — Hybrid `Rollup + PostCSS + tsc --emitDeclarationOnly`**.
2. **Per-Package Module Formats, Shared-Backing Conditional Declarations & Metro Fields (`P253-FND-009`, `P253-FND-001`):**

| Package | Outputs | Legacy Fallbacks (`"exports"` Fallback Only) | Exact `"exports"` Conditions Order & Anti-Brand-Drift Declarations |
|---|---|---|---|
| `@evra-ui/tokens` | Dual **ESM (`.mjs`)** + **CJS (`.cjs`)** + `./tokens.css` | `main` (`.cjs`), `module` (`.mjs`), `types` | `.`: `{ "import": { "types": "./dist/types/esm/index.d.mts", "default": "./dist/esm/index.mjs" }, "require": { "types": "./dist/types/cjs/index.d.cts", "default": "./dist/cjs/index.cjs" } }`, `./tokens.css`. Format-native `.d.mts`/`.d.cts` emit importing shared contracts from non-exported `./dist/types/_shared/tokens.types.d.cts` (`0` `.js` re-export `TS1479` errors; `0` duplicate nominal brands). |
| `@evra-ui/theme` | Dual **ESM (`.mjs`)** + **CJS (`.cjs`)** | `main`, `module`, `types` | `.`: matched `"import"` (`dist/types/esm/index.d.mts`) / `"require"` (`dist/types/cjs/index.d.cts`) referencing non-exported `./dist/types/_shared/theme.types.d.cts` so `unique symbol` / `ThemeSchema` / `ThemeCacheKey` identity stays invariant in mixed `nodenext` workspaces (`TS1479`-free). |
| `@evra-ui/core` | Dual **ESM (`.mjs`)** + **CJS (`.cjs`)** | `main`, `module`, `types` | `.`: matched `"import"`/`"require"` format-native `"types"` referencing `./dist/types/_shared/core.types.d.cts`; pending `attw` (`node16`, `esmOnly`, `bundler`) and `skipLibCheck: false` smoke verification (`SMK-02`/`03`). |
| `@evra-ui/headless-web` | Dual **ESM (`.mjs`)** + **CJS (`.cjs`)** (all `'use client'`) | `main`, `module`, `types` | `.`: matched `"import"`/`"require"` format-native `"types"` + shared `./dist/types/_shared/headless-web.types.d.cts`; Rollup `preserveModules: true` preserves `'use client'` per chunk. |
| `@evra-ui/react` | Dual **ESM (`.mjs`)** + **CJS (`.cjs`)** + static `.css` (`@layer evra`) | `main`, `module`, `types` | `.`, `./server`, `./<comp>`, `./styles.css`, `./<comp>.css`, `./reset.css` — matched `"import"` & `"require"` format-native `"types"` referencing `./dist/types/_shared/react.types.d.cts`; `"sideEffects": ["./dist/**/*.css"]`. |
| `@evra-ui/native` | **CJS-first JS (`.cjs`/`.js`)** + **Conditioned ESM (`.mjs`)** | `react-native` & `main` (**both -> compiled RN CJS**), `types` *(legacy Metro `resolverMainFields` ignores `"module"`)* | `.`, `./headless`, `./<comp>`: **`"react-native"` -> `"require"` -> `"import"` -> `"default"`**, each nesting format-native `"types"` first so Metro `packageExports: true` picks RN entry before `"import"`. |
| `@evra-ui/icons` (`P255-FND-006`) | **Platform-Split:** Web DOM `<svg>` (`.mjs`/`.cjs`), RN-SVG JS (`./native` & `"react-native"`) | `react-native` (-> RN SVG CJS), `browser` & `module` & `main` (-> Web DOM `<svg>`), `types` | `.`: **`"browser"` -> `"react-native"` -> `"import"` -> `"require"` -> `"default"`** (every JS condition nesting matched `"types"` first); plus explicit `"./native"` subpath (`"react-native"` / `"require"` / `"import"` / `"default"` -> RN SVG JS). Web DOM entries contain `0` imports of `react-native`/`react-native-svg`; legacy Metro `packageExports: false` Web apps must override `resolverMainFields` (`['browser', 'module', 'main']`) or use `*.web.*` / `packageExports: true` + `unstable_conditionsByPlatform: { web: ['browser'] }`. Zero runtime dependency on `@evra-ui/tokens` (`P255-FND-010`). |

3. **ESM/CJS React Context Singleton Contract (`8` Invariants + `10`-Environment Matrix — `P255-FND-005` & `Decision B`):**
   * *8 Core Technical Invariants (`Section 6` Items `1–8`):*
     1. **Owning Module:** A single compiled internal CJS Context state module (`./dist/cjs/_internal/context.cjs`, present on disk inside `dist/`, omitted from public `"exports"`, and annotated with top-level `"use client"` where consumed by Web client components) owns every shared `React.createContext()` call (`ThemeContext`, `PortalStackContext`, compound contexts).
     2. **ESM -> CJS Import Behavior:** Every compiled ESM module (`dist/esm/...`) imports `React.createContext()` wrappers from that shared CJS artifact using its exact chunk-relative path (e.g., `../cjs/_internal/context.cjs` from `dist/esm/index.mjs`, `../../cjs/_internal/context.cjs` from `dist/esm/button/index.mjs`, `../../../cjs/_internal/context.cjs` from deeper chunks) rather than calling `React.createContext()` independently inside `dist/esm/`.
     3. **Mandatory Dynamic Rollup Externalization (`preserveModules: true`):** Package Rollup configurations (`tooling/`) **MUST mark internal `_internal/context` imports strictly `external`**, enable `output.preserveModules: true` + `makeAbsoluteExternalsRelative: true`, and resolve per-chunk output paths dynamically (`path.relative(path.dirname(chunkFile), distCjsContextFile)`) — forbidding both inline duplication into `dist/esm/` and any hardcoded fixed `../` depth assumption.
     4. **Symmetric Output Layout & Non-Exported Shared Contracts:** Output layout pairs `dist/esm/...` with `dist/cjs/_internal/context.cjs` inside the single package tarball (and `dist/types/esm/*.d.mts` + `dist/types/cjs/*.d.cts` referencing non-exported `dist/types/_shared/<pkg>.types.d.cts`), zero deep `"exports"` self-import hacks.
     5. **Duplicate Package Installations:** Two physical copies inside `node_modules` (e.g., nested peer mismatch) **CANNOT share Context** via CJS wrappers — each installed copy instantiates its own Context (`node_modules` hoisting + `pnpm` peer discipline required).
     6. **Symlinked Monorepo Dependencies:** Realpath vs. symlinked module paths without `pnpm` workspace dedupe / Vite `resolve.dedupe` / Metro symlink resolution **CAN break module identity** if bundlers cache both paths separately (`DEV_ONLY` `globalThis` mismatch counter detects multiple active providers diagnostically without trying to share state via `Symbol.for()`).
     7. **Two Versions in One App:** Loading `@evra-ui/react@1.x` and `@evra-ui/react@2.x` in the same app intentionally creates **two independent Contexts**; EVRA emits a dev warning if nested duplicate providers conflict (`TEST_PENDING`) and does NOT fake cross-version Context sharing.
     8. **Supported vs. Unverified vs. Excluded Scope:** Exact per-runtime classification:

| Environment | Context Singleton & Resolution Behavior (`DESIGN_PROPOSED` / `TEST_PENDING` / `UNVERIFIED`) | Classification |
|---|---|---|
| **1. Node.js CommonJS (`require`)** | Resolves `dist/cjs/*` -> `dist/cjs/_internal/context.cjs` directly (`1` Context within one copy). | `TEST_PENDING` (`SMK-05`) |
| **2. Node.js ESM (`import`)** | Resolves `dist/esm/*` -> CJS interop `dist/cjs/_internal/context.cjs` (`1` Context within one copy). | `TEST_PENDING` (`SMK-04`) |
| **3. Mixed ESM + CJS in Same Node Graph** | Both `import` and `require` hit cached `dist/cjs/_internal/context.cjs` in Node module cache (verified ONLY once `SMK-06` passes; `node_modules` duplicates remain unshared). | `TEST_PENDING` (`SMK-06`) |
| **4. Vite (`optimizeDeps` & Multi-Subpath Dev)** | Pre-bundles all EVRA Web entries/subpaths cohesively (`optimizeDeps.include: ['@evra-ui/react', '@evra-ui/react/<subpath>']` as needed) + `resolve.dedupe: ['@evra-ui/react', 'react', 'react-dom']`. Raw `.cjs` internals MUST NOT be placed in `optimizeDeps.exclude` (untransformed CJS breaks native browser ESM); packed `.tgz` multi-subpath fixture proves single Context in `SMK-06`. | `TEST_PENDING` (`SMK-06`) |
| **5. Next.js App Router (RSC + Client)** | `./server` omits Context entirely (`AST` hookless check + exports server-safe `getRootThemeProps`); client components retain `'use client'` and resolve client Context inside client bundle — `SMK-07` proof mandatory (`cjs` import inside `'use client'` ESM chunk unproven before CI!). | `TEST_PENDING` (`SMK-07`) |
| **6. Next.js Pages Router (SSR + CSR)** | Ignores `'use client'` cleanly; SSR Node CJS/ESM + browser bundle share expected tree — `SMK-08` Playwright verification required. | `TEST_PENDING` (`SMK-08`) |
| **7. RN Metro (`packageExports: false`)** | Uses `resolverMainFields: ['react-native', 'browser', 'main']` -> compiled CJS (`"module"` ignored) -> single CJS tree (`Jest`/`Expo`). *(Web-target Metro with `packageExports: false` must configure Web `resolverMainFields` or platform extensions so `@evra-ui/icons` resolves Web `<svg>`.)* | `TEST_PENDING` (`SMK-10`) |
| **8. RN Metro (`packageExports: true`)** | Native picks `"react-native"` before `"require"`/`"import"`; Expo Web (`unstable_conditionsByPlatform: { web: ['browser'] }`) hits `"browser"` first on `@evra-ui/icons`. | `TEST_PENDING` (`SMK-11`) |
| **9. RN Bare vs. Expo Managed (`@evra-ui/native`)** | Single CJS RN entry inside Metro prevents dual ESM/CJS Context locally when monorepo symlinks are deduplicated. | `TEST_PENDING` (`SMK-10`/`11`) |
| **10. Strict-ESM Edge Runtimes (No Node `require()`)** | Importing `_internal/context.cjs` from `.mjs` is **incompatible** with CJS-free Edge workers (`Cloudflare Workers`, `Next Edge` without Node compat, Deno/ESM isolates). Kept strictly outside support claims (`Decision B`). | **`UNVERIFIED`** (`SMK-12`) |

4. **RSC-Safe vs. Client-Only Entry Contract & `"sideEffects"` (`@evra-ui/react`):** `@evra-ui/react/server` contains strictly AST-verified hookless/contextless `STYLED_ONLY` components + `getRootThemeProps` / `getThemeInitScript` server helpers (`EVRA-ADR-005` `v1.5.0`); root `"."` and interactive subpaths retain `'use client'` via Rollup `preserveModules: true`; `"sideEffects": ["./dist/**/*.css"]`.
5. **Packed-Package Consumer Smoke Verification (`SMK-01`–`SMK-12` — all `TEST_PENDING`, `SMK-12` `UNVERIFIED`):** `SMK-01` Tarball allowlist, `SMK-02` `attw` (`node16`/`esmOnly`/`bundler`), `SMK-03` strict `tsc` (`skipLibCheck: false`, mixed ESM+CJS `unique symbol` / brand identity + `TS1479`-free `.d.mts`/`.d.cts`), `SMK-04` `.mjs`, `SMK-05` `.cjs`, `SMK-06` mixed ESM+CJS Context (Node + Vite multi-subpath, packed `.tgz`), `SMK-07` Next App Router, `SMK-08` Next Pages + hydration/AX, `SMK-09` CSS deduplication (`DVG-005`), `SMK-10` Metro `packageExports: false`, `SMK-11` Metro `packageExports: true` (+ Expo Web `'browser'`), and **`SMK-12` Strict-ESM Edge (`UNVERIFIED` gate)**.

## 5. Accepted Decision *(Maintainer Approved — `Ezhil`, `2026-12-17`)*
**Accepted Decision: Retain `Rollup + PostCSS + tsc`, mandate dynamic per-chunk Rollup externalization + cohesive Vite multi-subpath pre-bundling for `_internal/context.cjs` (`Strict-ESM Edge: UNVERIFIED` per Decision B), enforce format-native `.d.mts`/`.d.cts` declarations referencing per-subpath relative `_shared/*.types.d.cts` contracts (`P257-FND-003` tooling depth precision noted; zero `.js` cross-format `TS1479` hazards), reorder `@evra-ui/icons` `"."` exports Web-first (`"browser"` -> `"react-native"` -> `"import"` -> `"require"` -> `"default"`) alongside `"./native"` and Metro fallbacks, lock `./server` vs. `'use client'`, and gate all claims on packed `SMK-01`–`SMK-12` (`TEST_PENDING`).**

## 6. Rationale
Dynamic chunk-relative Rollup externalization fixes arbitrary nesting depths under `preserveModules: true`; cohesive Vite `optimizeDeps` pre-bundling avoids untransformed CJS browser errors; format-native `.d.mts`/`.d.cts` backed by neutral `_shared/*.types.d.cts` preserves `unique symbol` / branded types without triggering `TS1479`; and `"browser"`-first exports on `@evra-ui/icons` stop Web bundlers from accidentally importing RN SVG code while preserving Expo Web/Native clarity.

## 7. Advantages
* Eliminates `P255-FND-004` (`TS1479` declaration hazard) while preserving cross-format nominal type equality.
* Eliminates `P255-FND-005` (`preserveModules: true` relative path mismatch and unsafe Vite `optimizeDeps.exclude` CJS guidance).
* Eliminates `P255-FND-006` (`@evra-ui/icons` `"react-native"` shadowing Web bundlers).

## 8. Disadvantages
* Dynamic per-chunk Rollup external resolution and dual format-native declaration emitters + shared `.d.cts` contract layout add non-trivial `tooling/` configuration complexity tested later in Phase 05–06.
* Strict-ESM Edge workers remain `UNVERIFIED` (`SMK-12`), and legacy Metro `packageExports: false` Web consumers require explicit Metro `resolverMainFields` or platform extensions.

## 9. Consequences
* Phase 05–06 `tooling/` presets implement dynamic chunk-relative `_internal/context.cjs` externalization and format-native + `_shared/*.types.d.cts` `tsc` pipelines (`0` build config created in Phase 02.5.6).
* Packed `.tgz` smoke suite (`SMK-01`–`SMK-11`, especially `SMK-02`, `SMK-03`, `SMK-06`, `SMK-10`, `SMK-11`) validates all unverified resolution/type/singleton behaviors before support claims.

## 10. Alternatives Rejected
* **`tsc`-only / `tsup`-only / Top-level `"types"` alone / Cross-format `export * from './entry.js'` in `.d.mts`/`.d.cts` / Hardcoded `../../cjs/` depth / `optimizeDeps.exclude` on raw `.cjs` internals / Icon `"react-native"` before `"browser"` / Claiming universal Context or Strict-ESM Edge support:** Rejected (`Decision B`, `P255-FND-004`, `005`, `006`).

## 11. Related Requirements
* **Directly Addressed:** `FR-005`, `FR-037`, `FR-039`, `FR-048`, `TSR-008`, `PLR-005`, `PLR-012`, `PLR-015`, `DXR-002`.
* **Supporting:** `FR-038`, `FR-046`–`047`, `NFR-012`, `NFR-018`, `NFR-025`, `PLR-017`, `DXR-003`–`004`, `RCR-007`, `RCR-008`.
* **Related (`TARGET_PENDING` per `DEC-P1-002`):** `NFR-015` (`PROPOSED`), `NFR-016` (`PROPOSED`), `NFR-017`.

## 12. Related Open Questions
* `Q-004`, `Q-010`, `Q-013`, `Q-014` (`ADR-004` `ACCEPTED`), `Q-016` *(Design `ACCEPTED` in `ADR-009` `v1.5.0` on `2026-12-17`; Phase 05–06 `attw`, mixed `tsc`, Vite/Next/Metro & `SMK-01`–`12` verification remain pending, with `Strict-ESM Edge: UNVERIFIED`.)*

## 13. Related Architecture Documents
* [06-PACKAGE-ARCHITECTURE.md](../06-PACKAGE-ARCHITECTURE.md) (`EVRA-DOC-042`)
* [07-PACKAGE-DEPENDENCY-AND-BOUNDARY-RULES.md](../07-PACKAGE-DEPENDENCY-AND-BOUNDARY-RULES.md) (`EVRA-DOC-043`)
* [09-WEB-PLATFORM-ARCHITECTURE.md](../09-WEB-PLATFORM-ARCHITECTURE.md) (`EVRA-DOC-045`)
* [10-NATIVE-PLATFORM-ARCHITECTURE.md](../10-NATIVE-PLATFORM-ARCHITECTURE.md) (`EVRA-DOC-046`)
* [18-BUILD-AND-DISTRIBUTION-ARCHITECTURE.md](../18-BUILD-AND-DISTRIBUTION-ARCHITECTURE.md) (`EVRA-DOC-054`)

## 14. Validation Criteria
* CI (`TEST_PENDING`) executes `SMK-01`–`SMK-11` from packed `.tgz` tarballs (`attw` `node16`/`esmOnly`/`bundler`, mixed `.mjs`+`.cjs` `tsc` `TS1479` & brand check, Vite multi-subpath + Node SSR `SMK-06`, Next App/Pages `SMK-07`/`08`, CSS `SMK-09`, Metro `false`/`true` + Expo Web `'browser'` `SMK-10`/`11`), while `SMK-12` keeps **`Strict-ESM Edge: UNVERIFIED`**.

## 15. Review History
* `2026-12-16` — `1.0.0` (`PROPOSED`): Initial Phase 02 build/distribution ADR.
* `2026-12-16` — `1.1.0` (`PROPOSED`): Standardized `Rollup + PostCSS + tsc`, Metro fallbacks, Context guard.
* `2026-12-16` — `1.2.0` (`PROPOSED`): Phase 02.4 revision (`REVISE` by `Ezhil`).
* `2026-12-16` — `1.3.0` (`PROPOSED`): Phase 02.5.2 revision (`Decision B`: `Strict-ESM Edge: UNVERIFIED`, matched `"types"`, Metro `resolverMainFields`, `SMK-01`–`12`).
* `2026-12-16` — `1.4.0` (`PROPOSED`): Phase 02.5.4 revision (`P253-FND-003`, `009`).
* `2026-12-17` — `1.5.0` (`PROPOSED`): Phase 02.5.6 Revision (`P255-FND-004`, `005`, `006`): Replaced `.js` declaration re-exports with dual format-native `.d.mts`/`.d.cts` + `_shared/*.types.d.cts`; mandated dynamic chunk-relative `_internal/context.cjs` externalization & cohesive Vite subpath pre-bundling; reordered `@evra-ui/icons` Web-first; kept `SMK-01`–`11` `TEST_PENDING` & `Strict-ESM Edge: UNVERIFIED`.
* `2026-12-17` — `1.5.0` (`ACCEPTED`): Explicitly **`ACCEPTED`** by Maintainer (`Ezhil`, Phase 02.8 ruling following Phase 02.5.7 review [EVRA-DOC-108](../phase-02-5-7/72-PHASE-02-5-7-ADR-009-MAINTAINER-REVIEW.md)); `0` blocking findings, `P257-FND-003` (`LOW`) + `Strict-ESM Edge: UNVERIFIED` (`SMK-12`) & `SMK-01`–`11` gates retained.

## 16. Supersession Information
* Internally revises `v1.4.0` TS declaration strategy, dynamic Rollup externalization, Vite multi-subpath dev guidance, and `@evra-ui/icons` condition ordering. Status: **`ACCEPTED`** (`2026-12-17` — `Ezhil`).
