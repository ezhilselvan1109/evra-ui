# Phase 02.5.4 Package, Context, SSR & Cache Reconciliation (`ADR-002`, `005`, `009` `v1.4.0`)

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-092` |
| **Title** | Phase 02.5.4 Package, Context, SSR & Cache Reconciliation (`ADR-002`, `005`, `009` `v1.4.0`) |
| **Version** | `1.0.0` |
| **Status** | `IN_REVIEW` |
| **Owner** | Cross-Platform Build & Platform Architecture Lead |
| **Reviewer** | Maintainer (`Ezhil` — Pending Re-Review) |
| **Created Date** | `2026-12-16` |
| **Updated Date** | `2026-12-16` |
| **Purpose** | Consolidate the normative Phase 02.5.4 contracts for unified single-manifest `@evra-ui/icons`, canonical `.d.ts` declaration aliasing, Rollup `external` `_internal/context.cjs` across `10` runtimes and `8` singleton cases, `7`-layer Web SSR pre-hydration ownership + plain-JS `display: contents` runtime guard, and `14`-case bijective `serializeThemeKey()` caching. |
| **Scope** | Authoritative reference view aligning `EVRA-ADR-002`, `005`, `009` (`v1.4.0` `PROPOSED`) with `06-`, `07-`, `09-`, `10-`, `13-`, `15-`, `18-`, and `21-`. |
| **Related Documents** | [ADR-002](../adr/ADR-002-runtime-compatibility-floors-and-peer-dependencies.md), [ADR-005](../adr/ADR-005-native-styling-and-theme-resolution-engine.md), [ADR-009](../adr/ADR-009-build-distribution-esm-cjs-and-package-exports.md), [06-PACKAGE-ARCHITECTURE.md](../06-PACKAGE-ARCHITECTURE.md), [15-THEME-ARCHITECTURE.md](../15-THEME-ARCHITECTURE.md), [18-BUILD-AND-DISTRIBUTION-ARCHITECTURE.md](../18-BUILD-AND-DISTRIBUTION-ARCHITECTURE.md) |
| **Related Requirements** | `FR-005`, `FR-028`–`032`, `FR-037`–`039`, `CBR-013`, `TSR-003`–`009`, `NFR-001`–`002`, `NFR-012`–`018`, `NFR-025`, `PLR-001`–`018` |

---

## 1. Unified `@evra-ui/icons` Single-Manifest & Compatibility Contract (`P253-FND-001`, `009`)

1. **Single npm `package.json` Manifest (`ADR-002` `v1.4.0`):**
   * `"peerDependencies"`: `{ "react": "^18.2.0 || ^19.0.0", "react-native-svg": ">=15.0.0" }`.
   * `"peerDependenciesMeta"`: `{ "react-native-svg": { "optional": true } }` (Web consumers run `npm install @evra-ui/icons` without pulling Native SVG packages; zero hard `"react-native"` peer dependency).
2. **Entry-Level Export Condition Order & Metro Legacy Fields (`ADR-009` `v1.4.0`):**
   * `"exports"` root `"."`: **`"react-native"` -> `"browser"` -> `"import"` -> `"require"` -> `"default"`**, each nesting its matching canonical `.d.ts` `"types"` path. Explicit `"./native"` exposes native SVG icon components directly (requiring `react-native-svg >=15.0.0` + `React ^18.2.0` + `RN >=0.74 <0.78`).
   * Top-level fallback fields for bundlers with `packageExports: false` (`Expo 51`/`52` Metro default `resolverMainFields: ['react-native', 'browser', 'main']`): `"react-native"` -> Native CJS; `"browser"` -> Web ESM; `"module"` -> Web ESM; `"main"` -> Web CJS.
3. **Canonical `.d.ts` Anti-Nominal-Drift Pattern (`P253-FND-009`):** For every dual-published subpath, `tsc --emitDeclarationOnly` produces **one canonical `<entry>.d.ts`**, while sibling `<entry>.d.mts` and `<entry>.d.cts` files re-export types from that shared `.d.ts` (`SMK-02` verified via `@arethetypeswrong/cli` + `tsc --skipLibCheck` false).

---

## 2. Rollup `external` `_internal/context.cjs` Singleton Analysis (`P253-FND-003`, `ADR-009`)

### 2.1 Eight Architectural Invariants
1. **Why Rollup `external` is mandatory:** If Rollup inlines `_internal/context.ts` into both `dist/esm/*.mjs` and `dist/cjs/*.cjs`, two separate `createContext()` objects exist at runtime even within Node. Marking `../_internal/context.cjs` **external** (`preserveModules: true`, exact symmetric relative specifier) guarantees Node's CJS loader shares one evaluated module cache record.
2. **Symmetric Path Rule:** Both `dist/esm/<pkg>/context-consumer.mjs` and `dist/cjs/<pkg>/context-consumer.cjs` resolve the identical relative path to `dist/cjs/_internal/context.cjs`.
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
| **5. Vite Dev & Rollup Prod (`optimizeDeps`)** | `resolve.dedupe` + Vite pre-bundler CJS interop | Single bundled chunk instance | `TEST_PENDING` (`SMK-06`) |
| **6. Webpack / Next.js Pages Router** | Webpack module graph deduplicates canonical `context.cjs` | Single client/SSR module entry per build | `TEST_PENDING` (`SMK-07`/`08`) |
| **7. Next.js App Router (RSC / Client)** | `@evra-ui/react/server` hookless; `'use client'` entries share Context | Next bundler boundary separation (`./server` isolated) | `TEST_PENDING` (`SMK-07`/`08`) |
| **8. Metro Default (`packageExports: false`)** | Top-level `"react-native"` / `"main"` CJS -> Context singleton | Single RN Metro CJS bundle instance | `TEST_PENDING` (`SMK-10`/`11`) |
| **9. Metro Exports Enabled (`true`)** | `"react-native"` export condition -> RN CJS | Single RN Metro CJS bundle instance | `TEST_PENDING` (`SMK-10`/`11`) |
| **10. Strict-ESM Edge Workers** | No Node CJS `require()` | **`UNVERIFIED`** (`Decision B` exclusion) | **`UNVERIFIED`** (`SMK-12`) |

---

## 3. Seven-Layer Web SSR Ownership & `14`-Case Native Cache Specification (`ADR-005` `v1.4.0`)

### 3.1 Seven-Layer Web SSR & Pre-Hydration Ownership (`P253-FND-002`, `007`)
1. **Layer 1 (`tokens.css` Default Static Root):** `:root` CSS variables load before or with initial HTML (`0` JS needed for `defaultLightTheme`).
2. **Layer 2 (Static `mode="light" | "dark"` SSR `<ThemeProvider target="document">`):** Renders fixed `data-evra-theme` and delta inline `--evra-*` directly cleanly in SSR HTML.
3. **Layer 3 (`mode="system"` `<html suppressHydrationWarning>` SSR Rule):** React SSR markup **omits** a hardcoded `data-evra-theme` JSX prop on `<html>` so hydration never clobbers pre-paint state set by Layer 4.
4. **Layer 4 (`getThemeInitScript({ storageKey?, defaultMode? })`):** Optional pre-hydration helper inside consumer `<head>` `<script nonce={...}>` computes dark vs. light from allowlisted `defaultMode`, `JSON.stringify`-escaped `storageKey`, defensive `try { localStorage.getItem(...) } catch {}`, and `matchMedia` (`0` EVRA `dangerouslySetInnerHTML`).
5. **Layer 5 (Deterministic Client Hydration Pass):** On render #1, React `ThemeProvider` sets initial Context state deterministically to `defaultMode` (`0` render-time `window`/`matchMedia` reads) and syncs post-mount via `useSyncExternalStore` / `useEffect`.
6. **Layer 6 (Nested Subtrees — `getThemeProps()` vs. Inert Fallback):** `getThemeProps()` merges onto semantic elements (`0` extra DOM wrappers); box-less `display: contents` fallback executes TS omission **plus runtime plain-JS rest-prop stripping + dev warning** for `role`, `aria-*`, `tabIndex`, `id`, and layout `className`.
7. **Layer 7 (Overlays & Portals):** Overlay `Portal` containers mirror active Context `data-evra-theme` + delta `--evra-*` onto `document.body`.

### 3.2 `14`-Case Canonical `serializeThemeKey()` & Tuple Key (`P253-FND-008`)
1. Primitive cases `(1–5)`: `"null"`, boolean `"b:true|false"`, finite number `"n:<canonical>"` with `-0 -> 0` normalization (`Object.is(v, -0)`), length-framed string `"s:<len>:<utf16>"`, explicit `"undefined"` only inside sparse arrays (omitted as object properties).
2. Container & deterministic order `(6–8)`: arrays `"a:[<elem0>,...]"` preserving element order; plain objects `"o:{<k>:<v>}"` sorted strictly by UTF-16 code unit lexicographic key order omitting `undefined`-valued keys; explicit empty `"{}"` vs. `"[]"` distinction.
3. Unsupported / non-deterministic fail-fast `(9–14)`: synchronous `TypeError` with explicit diagnostic field path on (9) `function`, (10) `symbol`, (11) `bigint`, (12) `NaN` / `Infinity` / `-Infinity`, (13) non-plain host prototypes (`Date`/`Map`/`Set`/`RegExp`/DOM/class instances), and (14) circular object references.
4. **Per-Component Cache Key:** `JSON.stringify([themeCacheKey, variant, size, !!disabled, !!pressed])` (guarantees delimiter collision freedom across any string literals, and mandates retained exact-equality verification should a hash shortcut ever be added).

---

## Clear Decision Authority

* **Technical Reconciliation Authoring:** Cross-Platform Build & Platform Architecture Lead (Phase 02.5.4).
* **Approval Authority:** Maintainer (`Ezhil` — pending `MANUAL` acceptance of `EVRA-ADR-002`, `005`, and `009` `v1.4.0`).

## Review History

| Revision | Date | Author | Reviewer | Notes |
|---|---|---|---|---|
| `1.0.0` | `2026-12-16` | Architect (`Phase 02.5.4`) | `Ezhil` (`Pending`) | Consolidated `P253-FND-001`–`003`, `007`–`009` normative specifications for Maintainer re-review. |
