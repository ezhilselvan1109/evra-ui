# Phase 02.5.4 Package, Context, SSR & Cache Reconciliation (`ADR-002`, `005`, `009` `v1.4.0`)

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-092` |
| **Title** | Phase 02.5.4 Package, Context, SSR & Cache Reconciliation (`ADR-002`, `005`, `009` `v1.4.0`) |
| **Version** | `1.1.0` |
| **Status** | `IN_REVIEW` |
| **Owner** | Cross-Platform Build & Platform Architecture Lead |
| **Reviewer** | Maintainer (`Ezhil` — Pending Re-Review) |
| **Created Date** | `2026-12-16` |
| **Updated Date** | `2026-12-17` |
| **Purpose** | Consolidate the reconciled reference contracts for unified single-manifest `@evra-ui/icons` (`"browser"`-first), format-native `.d.mts`/`.d.cts` + `_shared/*.types.d.cts` declarations, dynamic chunk-relative Rollup `external` `_internal/context.cjs` (`preserveModules: true`) + Vite multi-subpath pre-bundling, `getRootThemeProps()` + consumer pre-hydration SSR + strict closed prop allowlist, and unified `6`-case array `serializeThemeKey()` caching. |
| **Scope** | Authoritative reference view aligning `EVRA-ADR-002` (`v1.4.1`) & `005`, `009` (`v1.5.0` `PROPOSED`) with `06-`, `07-`, `09-`, `10-`, `13-`, `15-`, `18-`, `21-`, and `./phase-02-5-6/` (`EVRA-DOC-099`–`101`). |
| **Related Documents** | [ADR-002](../adr/ADR-002-runtime-compatibility-floors-and-peer-dependencies.md), [ADR-005](../adr/ADR-005-native-styling-and-theme-resolution-engine.md), [ADR-009](../adr/ADR-009-build-distribution-esm-cjs-and-package-exports.md), [06-PACKAGE-ARCHITECTURE.md](../06-PACKAGE-ARCHITECTURE.md), [15-THEME-ARCHITECTURE.md](../15-THEME-ARCHITECTURE.md), [18-BUILD-AND-DISTRIBUTION-ARCHITECTURE.md](../18-BUILD-AND-DISTRIBUTION-ARCHITECTURE.md) |
| **Related Requirements** | `FR-005`, `FR-028`–`032`, `FR-037`–`039`, `CBR-013`, `TSR-003`–`009`, `NFR-001`–`002`, `NFR-012`–`018`, `NFR-025`, `PLR-001`–`018` |

---

## 1. Unified `@evra-ui/icons` Single-Manifest & Compatibility Contract (`P253-FND-001`, `009`)

1. **Single npm `package.json` Manifest (`ADR-002` `v1.4.1`, `P255-FND-010`):**
   * `"peerDependencies"`: `{ "react": "^18.2.0 || ^19.0.0", "react-native-svg": ">=15.0.0" }` (`0` runtime Foundation dependency).
   * `"peerDependenciesMeta"`: `{ "react-native-svg": { "optional": true } }` (Web consumers run `npm install @evra-ui/icons` without pulling Native SVG packages; zero hard `"react-native"` peer dependency).
2. **Entry-Level Web-First Export Condition Order & Metro Legacy Fields (`ADR-009` `v1.5.0`, `P255-FND-006`):**
   * `"exports"` root `"."`: **`"browser"` -> `"react-native"` -> `"import"` -> `"require"` -> `"default"`**, each nesting its matching format-native `"types"` path. Explicit `"./native"` exposes native SVG icon components directly (requiring `react-native-svg >=15.0.0` + `React ^18.2.0` + `RN >=0.74 <0.78`).
   * Top-level fallback fields for bundlers with `packageExports: false` (`Expo 51`/`52` Metro default `resolverMainFields: ['react-native', 'browser', 'main']`): `"react-native"` -> Native CJS; `"browser"` -> Web ESM; `"module"` -> Web ESM; `"main"` -> Web CJS. *(Legacy Metro `packageExports: false` Web apps MUST configure Web `resolverMainFields` or platform `*.web.*` extensions, or enable `packageExports: true` + `unstable_conditionsByPlatform: { web: ['browser'] }`.)*
3. **Format-Native Declarations + Shared `_shared/*.types.d.cts` (`P255-FND-004`):** Both `.d.mts` (`"import"`) and `.d.cts` (`"require"`) are emitted format-natively (`0` cross-format `.js` re-exports avoiding `TS1479` under `nodenext`), importing opaque brands / `unique symbol` types via `import type`/`export type` from non-exported `./dist/types/_shared/<pkg>.types.d.cts` (`SMK-02` `attw` & `SMK-03` mixed `tsc --skipLibCheck: false` remain **`TEST_PENDING`**).

---

## 2. Dynamic Rollup `external` `_internal/context.cjs` Singleton Analysis (`P255-FND-005`, `ADR-009` `v1.5.0`)

### 2.1 Eight Architectural Invariants
1. **Why Dynamic Rollup `external` is Mandatory:** If Rollup inlines `_internal/context.ts` into both `dist/esm/*.mjs` and `dist/cjs/*.cjs`, two separate `createContext()` objects exist at runtime even within Node. Under `preserveModules: true`, emitted modules span arbitrary folder depths (`dist/esm/index.mjs` vs. `dist/esm/components/dialog/...`), so Rollup MUST NOT hardcode `../../cjs/_internal/context.cjs`. Instead, `makeAbsoluteExternalsRelative: true` + chunk-aware `path.relative(path.dirname(chunkFile), distCjsContextPath)` emits exact depth-relative specifiers to `dist/cjs/_internal/context.cjs`.
2. **Symmetric Target Module:** Every emitted ESM and CJS Context consumer resolves cleanly to the single on-disk `dist/cjs/_internal/context.cjs` file inside the package tarball (non-exported).
3. **Symlinked `pnpm` Store (`node_modules/.pnpm`):** Because Node's module loader resolves symlinks via `realpath` before caching `Module._cache`, a single symlinked workspace or pnpm copy yields one shared singleton (`SMK-06` `TEST_PENDING`).
4. **Physical Duplicate Copies (`node_modules/a/...` vs. `root/node_modules/...`):** Two separate filesystem copies do **NOT** bridge Context (nor should silent `globalThis[Symbol.for(...)]` mask incompatible builds); dev-mode sentinel counters warn loudly when >1 active EVRA Context module loads.
5. **Two Incompatible Major/Minor Versions:** Stay isolated safely without overwriting incompatible context schemas, emitting explicit version-skew dev diagnostics.
6. **`./server` Safety Rule:** `_internal/context.cjs` contains `"use client"` on Web interactive entries and is **strictly unreachable** from `@evra-ui/react/server`.
7. **Bundle Tree-Shaking & Type Safety:** Shared React contexts import lightweight internal contracts cleanly; `.d.ts` types remain unaffected by runtime `.cjs` helper indirection.
8. **Strict-ESM Edge Exclusion (`Decision B`):** Pure-ESM Edge workers without CJS `require()` support cannot execute `dist/cjs/_internal/context.cjs` and stay **`UNVERIFIED`** (`SMK-12`).

### 2.2 Ten-Runtime Environment Verification Matrix (`TEST_PENDING` / `UNVERIFIED`)

| Runtime / Bundler | Context Strategy | Supported / Expected Mechanism | Current Verification State |
|---|---|---|---|
| **1. Node CJS (`require`)** | `dist/cjs/` -> external `_internal/context.cjs` | Native CJS `require.cache` single instance | `TEST_PENDING` (`SMK-04`/`06`) |
| **2. Node ESM (`import`)** | `dist/esm/` -> CJS interop load of `_internal/context.cjs` | Node ESM->CJS Translator CJS module cache | `TEST_PENDING` (`SMK-04`/`06`) |
| **3. Node Mixed `import` + `require`** | Both resolve realpath `dist/cjs/_internal/context.cjs` | Unified CJS module record across ESM/CJS | `TEST_PENDING` (`SMK-06`) |
| **4. `pnpm` Symlinked Monorepo** | Realpath deduplication to `.pnpm` store copy | Single realpath CJS instance (`shamefully-hoist=false`) | `TEST_PENDING` (`SMK-06`) |
| **5. Vite Dev & Rollup Prod (`optimizeDeps`)** | Pre-bundles all EVRA entry points & subpaths (`optimizeDeps.include` + `resolve.dedupe`); raw `.cjs` never excluded in `optimizeDeps.exclude` | Single pre-bundled dev graph tested across root + subpaths | `TEST_PENDING` (`SMK-06`) |
| **6. Webpack / Next.js Pages Router** | Webpack module graph deduplicates canonical `context.cjs` | Single client/SSR module entry per build | `TEST_PENDING` (`SMK-07`/`08`) |
| **7. Next.js App Router (RSC / Client)** | `@evra-ui/react/server` hookless; `'use client'` entries share Context | Next bundler boundary separation (`./server` isolated) | `TEST_PENDING` (`SMK-07`/`08`) |
| **8. Metro Default (`packageExports: false`)** | Top-level `"react-native"` / `"main"` CJS -> Context singleton | Single RN Metro CJS bundle instance | `TEST_PENDING` (`SMK-10`/`11`) |
| **9. Metro Exports Enabled (`true`)** | `"react-native"` export condition -> RN CJS | Single RN Metro CJS bundle instance | `TEST_PENDING` (`SMK-10`/`11`) |
| **10. Strict-ESM Edge Workers** | No Node CJS `require()` | **`UNVERIFIED`** (`Decision B` exclusion) | **`UNVERIFIED`** (`SMK-12`) |

---

## 3. Seven-Layer Web SSR Ownership & `14`-Case Native Cache Specification (`ADR-005` `v1.5.0`)

### 3.1 Seven-Layer Web SSR, Static Root Props & Closed Allowlist (`P255-FND-003`, `007`)
1. **Layer 1 (`tokens.css` Default Static Root + No-JS Fallback):** `:root` CSS variables load before or with initial HTML (`defaultLightTheme` deterministic baseline with optional `@media (prefers-color-scheme: dark)` CSS layer when opted in).
2. **Layer 2 (Server-Safe `getRootThemeProps(mode, theme?)` — `@evra-ui/react/server`):** Accepts static `mode: "light" | "dark"` ONLY (rejects `"system"` with synchronous `Error`) and returns `{ "data-evra-theme": mode, style: deltaCssVars }` for server-owned spread onto `<html {...getRootThemeProps("dark", customTheme)}>` (`0` JS required).
3. **Layer 3 (`mode="system"` `<html suppressHydrationWarning>` SSR Rule):** React SSR markup **omits** `data-evra-theme` from `<html>` JSX props so hydration never clobbers pre-paint state set by Layer 4.
4. **Layer 4 (`getThemeInitScript({ storageKey?, defaultMode?, attribute? })`):** Pure server-safe string builder (`0` EVRA `dangerouslySetInnerHTML`, `JSON.stringify` args, `try/catch` `localStorage.getItem`, `matchMedia`). Consumers MUST inject via `<script nonce={nonce} dangerouslySetInnerHTML={{ __html: getThemeInitScript(...) }} />` or Next `<Script strategy="beforeInteractive" ...>` *(plain JSX `{str}` HTML-escapes quotes and fails)*.
5. **Layer 5 (Deterministic Client Hydration Pass):** On render #1, React `ThemeProvider` sets initial Context state deterministically to `defaultMode` (`0` render-time `window`/`matchMedia` reads) and syncs post-mount via `useSyncExternalStore` / `useEffect` (`SMK-07`/`08` `TEST_PENDING`).
6. **Layer 6 (Nested Subtrees — `getThemeProps()` vs. Closed-Allowlist Inert Fallback):** `getThemeProps()` merges onto semantic elements (`0` extra DOM wrappers); `display: contents` fallback enforces TS + runtime **closed prop allowlist `{ children, theme, mode, target, defaultMode }`**, stripping `role`, `aria-*`, `tabIndex`, `id`, `style`, `className`, `ref`, `hidden`, `inert`, `data-*`, handlers, & unknown props in dev and prod (`NODE_ENV` warns; Web-only; `DVG-008` `TEST_PENDING`).
7. **Layer 7 (Overlays & Portals):** Overlay `Portal` containers mirror active Context `data-evra-theme` + delta `--evra-*` onto `document.body`.

### 3.2 `14`-Case Canonical `serializeThemeKey()` & `6`-Case Array Rule (`P255-FND-002`)
1. Primitive cases `(1–4)`: `"null"`, boolean `"true|false"`, finite number (`-0 -> "0"` via `Object.is(v, -0)`), `JSON.stringify`-framed string (`"\"...\""`). *(Retracts `v1.4.0` `"explicit undefined inside sparse arrays"` phrasing cleanly.)*
2. Container, object omission & `6`-case array contract `(5–10)`:
   * **Objects:** Plain objects sorted strictly by UTF-16 code unit key order (`"o:{...}"`); **`undefined`-valued object properties are omitted deterministically** (`{ a: 1, b: undefined } === { a: 1 }`).
   * **Arrays (`6` explicit cases):** (1) dense supported arrays serialized strictly in ordinal order; (2) dense array with explicit `undefined` (`[1, undefined, 2]`) **throws synchronous `TypeError`**; (3) sparse array holes checked via `!(i in arr)` **throw synchronous `TypeError`** immediately; (4) unsupported elements inside arrays throw `TypeError`; (5) nested arrays checked/serialized recursively; (6) cyclic arrays/objects caught via ancestor `Set` throw `TypeError`.
3. Unsupported / non-deterministic fail-fast `(11–14)`: synchronous `TypeError` with explicit diagnostic field path on `function`, `symbol`, `bigint`, `NaN` / `Infinity` / `-Infinity`, non-plain host prototypes (`Date`/`Map`/`Set`/`RegExp`/class instances), and circular references.
4. **Per-Component Cache Key:** `JSON.stringify([themeCacheKey, variant, size, !!disabled, !!pressed])` (plus active state/variant tokens where branched; `NFR-002` `TARGET_PENDING`, implementation `TEST_PENDING`).

---

## Clear Decision Authority

* **Technical Reconciliation Authoring:** Cross-Platform Build & Platform Architecture Lead (Phase 02.5.4 / Reconciled Phase 02.5.6).
* **Approval Authority:** Maintainer (`Ezhil` — pending `MANUAL` acceptance of `EVRA-ADR-002` `v1.4.1`, `EVRA-ADR-005` `v1.5.0`, and `EVRA-ADR-009` `v1.5.0`).

## Review History

| Revision | Date | Author | Reviewer | Notes |
|---|---|---|---|---|
| `1.0.0` | `2026-12-16` | Architect (`Phase 02.5.4`) | `Ezhil` (`Pending`) | Consolidated `P253-FND-001`–`003`, `007`–`009` normative specifications for Maintainer re-review. |
| `1.1.0` | `2026-12-17` | Architect (`Phase 02.5.6`) | `Ezhil` (`Pending`) | Fixed sparse/dense array `TypeError` alignment (`P255-FND-002`), added `getRootThemeProps()` + consumer script/no-JS fallback (`P255-FND-003`), format-native `.d.mts`/`.d.cts` + `_shared/*.types.d.cts` (`P255-FND-004`), dynamic Rollup externals + Vite subpath pre-bundling (`P255-FND-005`), Web-first icons (`P255-FND-006`), and closed prop allowlist (`P255-FND-007`). |
