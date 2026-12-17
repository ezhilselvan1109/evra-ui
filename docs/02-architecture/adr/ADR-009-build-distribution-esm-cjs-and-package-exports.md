# EVRA-ADR-009 — Build Pipeline, ESM/CJS Policy, Exports & Smoke Verification

| Field | Value |
|---|---|
| **ADR Identifier** | `EVRA-ADR-009` |
| **Title** | Retained `Rollup + PostCSS + tsc`, Rollup-Externalized `_internal/context.cjs` Singleton Boundaries, Canonical Shared Declarations, Metro `resolverMainFields` & `Strict-ESM Edge: UNVERIFIED` |
| **Status** | `PROPOSED` *(Revision Requested in Phase 02.3 — Updated v1.4.0 in Phase 02.5.4 awaiting re-review)* |
| **Date** | `2026-12-16` |
| **Version** | `1.4.0` *(Phase 02.5.4 Revision — Resolves `P253-FND-003`, `P253-FND-009` & Context Boundary Precision)* |

---

## 1. Context
During Phase 02.3 (`Ezhil`, `2026-12-16`), the Maintainer issued **`REVISE`** on `EVRA-ADR-009`. Phase 02.4 (`v1.2.0`) and Phase 02.5.2 (`v1.3.0` with **Decision B**: `Strict-ESM Edge = UNVERIFIED`) introduced per-package formats, matched `"types"`, Metro `resolverMainFields`, and `SMK-01`–`12`. Phase 02.5.3 independent audit uncovered **`P253-FND-003` (`HIGH`)** and **`P253-FND-009` (`MEDIUM`)**: (1) Rollup compiles ESM and CJS targets in separate output passes and naturally bundles relative imports unless configured explicitly to **`external`-ize `dist/cjs/_internal/context.cjs` with stable package-relative paths**, (2) per-runtime Context singleton behavior across all `10` exact consumer environments (plus duplicate copies, workspace symlinks, and multi-version graphs) needed explicit non-overclaiming precision, and (3) separate `.d.mts`/`.d.cts` emits risk TS `nodenext` nominal brand mismatches without shared canonical `.d.ts` backing, while `@evra-ui/icons` Expo Web Metro (`browser` vs. `react-native`) needed explicit export clarity.

## 2. Problem Statement
How should EVRA UI's retained `Rollup + PostCSS + tsc` build pipeline generate shared CJS Context modules safely across ESM/CJS outputs, avoid TypeScript `NodeNext`/`bundler` nominal declaration drift, satisfy Metro `resolverMainFields` vs. `unstable_enablePackageExports: true` (including Expo Web vs. Native `@evra-ui/icons`), bound Context singleton expectations honestly across all `10` runtimes (**`Strict-ESM Edge: UNVERIFIED`**), and gate all claims on `SMK-01`–`12`?

## 3. Decision Drivers
* Retain **Hybrid `Rollup + PostCSS (postcss-modules + lightningcss) + tsc --emitDeclarationOnly`** (`EVRA-ADR-004` `ACCEPTED`), `@evra-ui/react/server` AST hookless split, `'use client'` boundaries, and Metro fallbacks.
* Ensure Rollup externalizes `_internal/context.cjs` identically across CJS and ESM outputs via stable package-relative paths (`P253-FND-003`).
* Prevent TS `TS2345` nominal type drift between ESM and CJS declarations (`P253-FND-009`, `typescriptlang.org` `nodenext`, verified `2026-12-16`).
* Honor Metro default `resolverMainFields: ['react-native', 'browser', 'main']` vs. `unstable_enablePackageExports: true` (`metrobundler.dev`, verified `2026-12-16`), ensuring Web Metro never pulls `@evra-ui/icons/native`.
* Classify **`Strict-ESM Edge` strictly as `UNVERIFIED`** (`Decision B`) and prohibit universal singleton claims across physical copies, symlinks, or isolated runtimes.

## 4. Considered Options
1. **Build Pipeline (Retained):** **Option 2C — Hybrid `Rollup + PostCSS + tsc --emitDeclarationOnly`**.
2. **Per-Package Module Formats, Shared-Backing Conditional Declarations & Metro Fields (`P253-FND-009`, `P253-FND-001`):**

| Package | Outputs | Legacy Fallbacks (`"exports"` Fallback Only) | Exact `"exports"` Conditions Order & Anti-Brand-Drift Declarations |
|---|---|---|---|
| `@evra-ui/tokens` | Dual **ESM (`.mjs`)** + **CJS (`.cjs`)** + `./tokens.css` | `main` (`.cjs`), `module` (`.mjs`), `types` | `.`: `{ "import": { "types": "./dist/types/index.d.mts", "default": "./dist/esm/index.mjs" }, "require": { "types": "./dist/types/index.d.cts", "default": "./dist/cjs/index.cjs" } }`, `./tokens.css`. `.d.mts`/`.d.cts` re-export shared canonical `.d.ts` interfaces (`0` duplicate branded symbols). |
| `@evra-ui/theme` | Dual **ESM (`.mjs`)** + **CJS (`.cjs`)** | `main`, `module`, `types` | `.`: matched `"import"`/`"require"` `"types"` re-exporting single canonical `ThemeSchema`/`themeCacheKey` `.d.ts` definitions (`0` cross-format `TS2345` nominal drift in mixed `nodenext` workspaces). |
| `@evra-ui/core` | Dual **ESM (`.mjs`)** + **CJS (`.cjs`)** | `main`, `module`, `types` | `.`: matched `"import"`/`"require"` `"types"` verified via `attw` (`node16`, `esmOnly`, `bundler`) and `skipLibCheck: false`. |
| `@evra-ui/headless-web` | Dual **ESM (`.mjs`)** + **CJS (`.cjs`)** (all `'use client'`) | `main`, `module`, `types` | `.`: matched `"import"`/`"require"` `"types"`; Rollup `preserveModules: true` keeps `'use client'` per chunk. |
| `@evra-ui/react` | Dual **ESM (`.mjs`)** + **CJS (`.cjs`)** + static `.css` (`@layer evra`) | `main`, `module`, `types` | `.`, `./server`, `./<comp>`, `./styles.css`, `./<comp>.css`, `./reset.css` — every JS subpath declares matched `"import"` & `"require"` `"types"`, `"sideEffects": ["./dist/**/*.css"]`. |
| `@evra-ui/native` | **CJS-first JS (`.cjs`/`.js`)** + **Conditioned ESM (`.mjs`)** | `react-native` & `main` (**both -> compiled RN CJS**), `types` *(legacy Metro `resolverMainFields` ignores `"module"`)* | `.`, `./headless`, `./<comp>`: **`"react-native"` -> `"require"` -> `"import"` -> `"default"`**, each nesting `"types"` first so Metro `packageExports: true` picks RN entry before `"import"`. |
| `@evra-ui/icons` (`P253-FND-001`, `009`) | **Platform-Split:** Web DOM `<svg>` (`.mjs`/`.cjs`), Native RN-SVG JS (`./native`) | `react-native` (-> RN SVG CJS), `browser` & `module` & `main` (-> Web DOM `<svg>`), `types` | `.`: `"react-native"` (RN SVG + Native types) -> **`"browser"`** -> `"import"` -> `"require"`; plus explicit `./native` subpath (always RN SVG). Web DOM entries contain `0` imports of `react-native`/`react-native-svg`; Expo Web drops `'react-native'` (`unstable_conditionsByPlatform` / `browser`) so DOM `<svg>` resolves cleanly. |

3. **ESM/CJS React Context Singleton Contract (`8` Invariants + `10`-Environment Matrix — `P253-FND-003` & `Decision B`):**
   * *8 Core Technical Invariants (`Section 6` Items `1–8`):*
     1. **Owning Module:** A single compiled internal CJS Context state module (`./dist/cjs/_internal/context.cjs`, exported privately on disk inside `dist/`, omitted from public `"exports"`, and annotated with top-level `"use client"` where consumed by Web client components) owns every shared `React.createContext()` call (`ThemeContext`, `PortalStackContext`, compound contexts).
     2. **ESM -> CJS Import Behavior:** Compiled ESM modules (`dist/esm/*`) import `React.createContext()` wrappers from that shared CJS artifact (`import ctx from "../../cjs/_internal/context.cjs"`) rather than calling `React.createContext()` independently inside `dist/esm/`.
     3. **Mandatory Rollup Externalization:** Package Rollup configurations (`tooling/`) **MUST mark relative `_internal/context.cjs` paths strictly `external`** during ESM compilation and preserve exact output paths — forbidding Rollup from bundling or inlining a second Context instance into `dist/esm/`.
     4. **Stable Package-Relative Paths:** Output folder layout stays symmetric (`dist/esm/...` <-> `dist/cjs/_internal/context.cjs`) using deterministic `../../cjs/_internal/context.cjs` relative paths inside the single package tarball (zero deep `"exports"` self-import hacks).
     5. **Duplicate Package Installations:** Two physical copies inside `node_modules` (e.g., nested peer mismatch) **CANNOT share Context** via CJS wrappers — each installed copy instantiates its own Context (`node_modules` hoisting + `pnpm` peer discipline required).
     6. **Symlinked Monorepo Dependencies:** Realpath vs. symlinked module paths without `pnpm` workspace dedupe / Vite `resolve.dedupe` / Metro symlink resolution **CAN break module identity** if bundlers cache both paths separately (`DEV_ONLY` `globalThis` mismatch counter detects multiple active providers diagnostically without trying to share state via `Symbol.for()`).
     7. **Two Versions in One App:** Loading `@evra-ui/react@1.x` and `@evra-ui/react@2.x` in the same app intentionally creates **two independent Contexts**; EVRA emits a dev warning if nested duplicate providers conflict (`TEST_PENDING`) and does NOT fake cross-version Context sharing.
     8. **Supported vs. Unverified vs. Excluded Scope:** Exact per-runtime classification:

| Environment | Context Singleton & Resolution Behavior (`DESIGN_PROPOSED` / `TEST_PENDING` / `UNVERIFIED`) | Classification |
|---|---|---|
| **1. Node.js CommonJS (`require`)** | Resolves `dist/cjs/*` -> `dist/cjs/_internal/context.cjs` directly (`1` Context within one copy). | `TEST_PENDING` (`SMK-05`) |
| **2. Node.js ESM (`import`)** | Resolves `dist/esm/*` -> CJS interop `dist/cjs/_internal/context.cjs` (`1` Context within one copy). | `TEST_PENDING` (`SMK-04`) |
| **3. Mixed ESM + CJS in Same Node Graph** | Both `import` and `require` hit cached `dist/cjs/_internal/context.cjs` in Node module cache (verified ONLY once `SMK-06` passes; `node_modules` duplicates remain unshared). | `TEST_PENDING` (`SMK-06`) |
| **4. Vite (`optimizeDeps`)** | Relies on Vite `resolve.dedupe` + `SMK-06` Vite fixture testing mixed pre-bundle ESM/CJS transforms against unbundled `_internal/context.cjs`. | `TEST_PENDING` (`SMK-06`) |
| **5. Next.js App Router (RSC + Client)** | `./server` omits Context entirely (`AST` hookless check); client components retain `'use client'` and resolve client Context inside client bundle — `SMK-07` proof mandatory (`cjs` import inside `'use client'` ESM chunk unproven before CI!). | `TEST_PENDING` (`SMK-07`) |
| **6. Next.js Pages Router (SSR + CSR)** | Ignores `'use client'` cleanly; SSR Node CJS/ESM + browser bundle share expected tree — `SMK-08` Playwright verification required. | `TEST_PENDING` (`SMK-08`) |
| **7. RN Metro (`packageExports: false`)** | Uses `resolverMainFields: ['react-native', 'browser', 'main']` -> compiled CJS (`"module"` ignored) -> single CJS tree (`Jest`/`Expo`). | `TEST_PENDING` (`SMK-10`) |
| **8. RN Metro (`packageExports: true`)** | Evaluates `"react-native"` condition before `"require"`/`"import"` (`unstable_conditionsByPlatform` drops `'react-native'` on Expo Web). | `TEST_PENDING` (`SMK-11`) |
| **9. RN Bare vs. Expo Managed (`@evra-ui/native`)** | Single CJS RN entry inside Metro prevents dual ESM/CJS Context locally when monorepo symlinks are deduplicated. | `TEST_PENDING` (`SMK-10`/`11`) |
| **10. Strict-ESM Edge Runtimes (No Node `require()`)** | Importing `_internal/context.cjs` from `.mjs` is **incompatible** with CJS-free Edge workers (`Cloudflare Workers`, `Next Edge` without Node compat, Deno/ESM isolates). Kept strictly outside support claims (`Decision B`). | **`UNVERIFIED`** (`SMK-12`) |

4. **RSC-Safe vs. Client-Only Entry Contract & `"sideEffects"` (`@evra-ui/react`):** `@evra-ui/react/server` contains strictly AST-verified hookless/contextless `STYLED_ONLY` components; root `"."` and interactive subpaths retain `'use client'` via Rollup `preserveModules: true`; `"sideEffects": ["./dist/**/*.css"]`.
5. **Packed-Package Consumer Smoke Verification (`SMK-01`–`SMK-12`):** `SMK-01` Tarball allowlist, `SMK-02` `attw` (`node16`/`esmOnly`/`bundler`), `SMK-03` strict `tsc` (`skipLibCheck: false`, mixed ESM+CJS brand check), `SMK-04` `.mjs`, `SMK-05` `.cjs`, `SMK-06` mixed ESM+CJS Context (Node + Vite, packed `.tgz`), `SMK-07` Next App Router, `SMK-08` Next Pages + hydration/AX, `SMK-09` CSS deduplication (`DVG-005`), `SMK-10` Metro `packageExports: false`, `SMK-11` Metro `packageExports: true` (+ Expo Web `'browser'`), and **`SMK-12` Strict-ESM Edge (`UNVERIFIED` gate)**.

## 5. Proposed Decision *(Revised Proposal v1.4.0 — Awaiting Maintainer Re-Review)*
**Proposed Recommendation: Retain `Rollup + PostCSS + tsc`, mandate Rollup externalization + stable package-relative paths for `_internal/context.cjs` across `10` bounded runtime behaviors (**`Strict-ESM Edge: UNVERIFIED`** per Decision B), enforce canonical `.d.ts`-backed per-condition declarations (`attw` + mixed `nodenext`), enforce `@evra-ui/icons` `"react-native"` -> `"browser"` -> `"import"` -> `"require"` exports + Metro fallbacks, lock `./server` vs. `'use client'`, and gate all claims on packed `SMK-01`–`12`.**

## 6. Rationale
Mandating Rollup `external` on `_internal/context.cjs` eliminates silent duplicate bundling; canonical `.d.ts` backing prevents cross-format TS brand mismatches (`TS2345`); adding `"browser"` on `@evra-ui/icons` prevents Expo Web from grabbing RN SVG outputs; and classifying Strict-ESM Edge `UNVERIFIED` keeps runtime guarantees 100% honest.

## 7. Advantages
* Eliminates `P253-FND-003` Rollup bundling loophole cleanly without altering the retained `Rollup + PostCSS + tsc` stack.
* Eliminates `P253-FND-009` TS nominal-type drift and Expo Web Metro condition collisions.
* Preserves clear separation between `TEST_PENDING` consumer smoke checks and `UNVERIFIED` Strict-ESM Edge.

## 8. Disadvantages
* Enforcing shared canonical `.d.ts` re-exports in `.d.mts`/`.d.cts` and cross-build Rollup `external` rules adds non-trivial `tooling/` preset verification.
* Strict-ESM Edge workers stay `UNVERIFIED` until a future pure-ESM implementation passes `SMK-12`.

## 9. Consequences
* Phase 05–06 `tooling/` presets implement Rollup externalization for `_internal/context.cjs` and shared `.d.ts` wrapper generation (`0` build config created in Phase 02.5.4).
* Mixed-format Context verification runs strictly from packed `.tgz` tarballs (`SMK-06`).

## 10. Alternatives Rejected
* **`tsc`-only / `tsup`-only / Top-level `"types"` alone / Relying on Metro `"module"` / Claiming universal Context or Strict-ESM Edge support:** Rejected (`Decision B`, `P253-FND-003`, `009`).

## 11. Related Requirements
* **Directly Addressed:** `FR-005`, `FR-037`, `FR-039`, `FR-048`, `TSR-008`, `PLR-005`, `PLR-012`, `PLR-015`, `DXR-002`.
* **Supporting:** `FR-038`, `FR-046`–`047`, `NFR-012`, `NFR-018`, `NFR-025`, `PLR-017`, `DXR-003`–`004`, `RCR-007`, `RCR-008`.
* **Related (`TARGET_PENDING` per `DEC-P1-002`):** `NFR-015` (`PROPOSED`), `NFR-016` (`PROPOSED`), `NFR-017`.

## 12. Related Open Questions
* `Q-004`, `Q-010`, `Q-013`, `Q-014` (`ADR-004` `ACCEPTED`), `Q-016` *(Questions `Q-010`, `Q-013`, `Q-016` stay `OPEN` pending `ADR-009` v1.4.0 review & Phase 05–06 verification.)*

## 13. Related Architecture Documents
* [06-PACKAGE-ARCHITECTURE.md](../06-PACKAGE-ARCHITECTURE.md) (`EVRA-DOC-042`)
* [07-PACKAGE-DEPENDENCY-AND-BOUNDARY-RULES.md](../07-PACKAGE-DEPENDENCY-AND-BOUNDARY-RULES.md) (`EVRA-DOC-043`)
* [09-WEB-PLATFORM-ARCHITECTURE.md](../09-WEB-PLATFORM-ARCHITECTURE.md) (`EVRA-DOC-045`)
* [10-NATIVE-PLATFORM-ARCHITECTURE.md](../10-NATIVE-PLATFORM-ARCHITECTURE.md) (`EVRA-DOC-046`)
* [18-BUILD-AND-DISTRIBUTION-ARCHITECTURE.md](../18-BUILD-AND-DISTRIBUTION-ARCHITECTURE.md) (`EVRA-DOC-054`)

## 14. Validation Criteria
* CI (`TEST_PENDING`) executes `SMK-01`–`SMK-11` from packed `.tgz` tarballs (`attw` `node16`/`esmOnly`/`bundler`, mixed `.mjs`+`.cjs` `tsc` brand check, Vite + Node SSR `SMK-06`, Next App/Pages `SMK-07`/`08`, CSS `SMK-09`, Metro `false`/`true` + Expo Web `'browser'` `SMK-10`/`11`), while `SMK-12` keeps **`Strict-ESM Edge: UNVERIFIED`**.

## 15. Review History
* `2026-12-16` — `1.0.0` (`PROPOSED`): Initial Phase 02 build/distribution ADR.
* `2026-12-16` — `1.1.0` (`PROPOSED`): Standardized `Rollup + PostCSS + tsc`, Metro fallbacks, Context guard.
* `2026-12-16` — `1.2.0` (`PROPOSED`): Phase 02.4 revision (`REVISE` by `Ezhil`).
* `2026-12-16` — `1.3.0` (`PROPOSED`): Phase 02.5.2 revision (`Decision B`: `Strict-ESM Edge: UNVERIFIED`, matched `"types"`, Metro `resolverMainFields`, `SMK-01`–`12`).
* `2026-12-16` — `1.4.0` (`PROPOSED`): **Phase 02.5.4 Revision (`P253-FND-003`, `009`):** Mandated Rollup `external` + stable package-relative path invariants across `_internal/context.cjs`, enumerated all `10` runtime Context behaviors & `8` singleton answers, enforced canonical `.d.ts`-backed re-exports to prevent TS nominal drift, and added `"browser"` condition precedence on `@evra-ui/icons`.

## 16. Supersession Information
* Internally revises `v1.3.0` Rollup externalization, shared `.d.ts` identity, and Context runtime boundaries. Remains `PROPOSED` awaiting Maintainer re-review.
