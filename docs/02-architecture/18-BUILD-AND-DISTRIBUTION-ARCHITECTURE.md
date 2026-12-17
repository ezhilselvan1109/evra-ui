# Build and Distribution Architecture

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-054` |
| **Title** | Build and Distribution Architecture |
| **Version** | `1.6.0` |
| **Status** | `APPROVED` |
| **Owner** | Build & Release Architect |
| **Reviewer** | Maintainer (`Ezhil` — Approved `2026-12-17`) |
| **Created Date** | `2026-12-16` |
| **Updated Date** | `2026-12-17` |
| **Purpose** | Define the retained `Rollup + PostCSS + tsc` compilation pipeline, per-package ESM/CJS module format justification, dynamic per-chunk Context singleton externalization, RSC server vs. client boundary contracts, Web-first `"exports"` + legacy Metro fallback fields, tree-shaking, and smoke-gated compatibility verification. |
| **Scope** | Compilation, module format (`Q-013`), public entry points (`Q-010`), RSC contracts, CSS distribution (`ADR-004` `ACCEPTED`), dynamic chunk-relative `_internal/context.cjs` externalization, and build tools (`Q-016`) across the accepted 7 `@evra-ui/*` packages (`ADR-001` & `ADR-009` `v1.5.0` `ACCEPTED`; `SMK-01`–`12` verification pending). |
| **Related Documents** | [05-MONOREPO-AND-TOOLING-ARCHITECTURE.md](./05-MONOREPO-AND-TOOLING-ARCHITECTURE.md), [06-PACKAGE-ARCHITECTURE.md](./06-PACKAGE-ARCHITECTURE.md), [07-PACKAGE-DEPENDENCY-AND-BOUNDARY-RULES.md](./07-PACKAGE-DEPENDENCY-AND-BOUNDARY-RULES.md), [13-STYLING-ARCHITECTURE.md](./13-STYLING-ARCHITECTURE.md), [21-VERSIONING-AND-COMPATIBILITY-ARCHITECTURE.md](./21-VERSIONING-AND-COMPATIBILITY-ARCHITECTURE.md), [ADR-009](./adr/ADR-009-build-distribution-esm-cjs-and-package-exports.md) |
| **Related Requirements** | `FR-005`, `FR-037`–`FR-039`, `FR-046`–`FR-048`, `TSR-008`, `NFR-012`, `NFR-015` (`TARGET_PENDING`), `NFR-016` (`TARGET_PENDING`), `NFR-017` (`TARGET_PENDING`), `NFR-018`, `NFR-025`, `PLR-005`, `PLR-012`, `PLR-015`, `PLR-017`, `DXR-002`–`004`, `RCR-007`–`008` |

---

## 1. Retained Build Pipeline: Hybrid Rollup + PostCSS + `tsc` (`ADR-004` & `ADR-009` `v1.5.0` `ACCEPTED`)

```mermaid
flowchart LR
    SRC["Strict TS Source + *.module.css (src/)"] --> TOK_EMIT["1. Token CSS Var & TS Schema Build (@evra-ui/tokens)"]
    TOK_EMIT --> JS_BLD["2. Rollup Compilation (Per-Package ESM/CJS + preserveModules + dynamic external _internal/context.cjs)"]
    SRC --> DTS_BLD["3. TypeScript Emitter (Format-native .d.mts/.d.cts + non-exported _shared/*.types.d.cts)"]
    SRC --> CSS_BLD["4. PostCSS + LightningCSS Web Pipeline -> dist/styles.css + component .css (@layer evra)"]
    JS_BLD --> MAN["5. package.json 'exports' (Web-first icons, matched 'types') + Metro 'react-native'/'main' + 'sideEffects'"]
    DTS_BLD --> MAN
    CSS_BLD --> MAN
    MAN --> PACK["6. Tarball + 12-Scenario Smoke Gate (SMK-01..11 TEST_PENDING; Strict-ESM Edge SMK-12 UNVERIFIED)"]
```

---

## 2. Architecture Decisions (`ADR-009` `ACCEPTED` `v1.5.0`; Runtime Smoke `TEST_PENDING`)

### 2.1 Per-Package Module Formats, Format-Native Types & Metro Resolution (`Q-013`, `P255-FND-004`, `P255-FND-006`)
Each of the `7` public `@evra-ui/*` packages justifies ESM vs. CJS independently, emits **format-native `.d.mts` and `.d.cts` declaration trees importing shared opaque types and `unique symbol` brands from non-exported `./dist/types/_shared/<pkg>.types.d.cts`** (`0` cross-format `.js` re-exports that trigger `TS1479` under `nodenext`; verification via `attw` and `tsc --skipLibCheck: false` remains `TEST_PENDING` in `SMK-02`/`03`), and honors Metro `resolverMainFields: ['react-native', 'browser', 'main']`:

| Package (`ADR-001` `ACCEPTED`) | Planned Output Format(s) | Export Conditions & Matched Format-Native Types + Legacy Fields |
|---|---|---|
| `@evra-ui/tokens`, `@evra-ui/theme`, `@evra-ui/core` | **Dual ESM (`.mjs`) + CJS (`.cjs`)** (`+ ./tokens.css`) | Matched `"import"` (`.d.mts`) + `"require"` (`.d.cts`) referencing `_shared/<pkg>.types.d.cts`; root `"main"`/`.cjs`, `"module"`/`.mjs`, `"types"`. |
| `@evra-ui/headless-web`, `@evra-ui/react` | **Dual ESM (`.mjs`) + CJS (`.cjs`)** + static `.css` | Matched per-subpath `"import"` & `"require"` format-native `"types"`; `"."`, `"./server"`, `"./<comp>"`, `.css` entries; `"sideEffects": ["./dist/**/*.css"]`. |
| `@evra-ui/native` | **CJS-first JS (`.cjs`/`.js`) + Conditioned ESM (`.mjs`)** | `"exports"` orders **`"react-native"` -> `"require"` -> `"import"` -> `"default"`** (with matched `"types"`); root `"react-native"` & `"main"` point to RN CJS (Metro legacy `resolverMainFields` ignores `"module"`). |
| `@evra-ui/icons` | **Single Manifest (`react: "^18.2.0 \|\| ^19.0.0"`, optional `react-native-svg >=15.0.0`, `0` Foundation runtime deps)** | `"."` orders Web-first **`"browser"` -> `"react-native"` -> `"import"` -> `"require"` -> `"default"`** + explicit `./native` entry (splitting Web SVG vs. RN-SVG `.d.mts`/`.d.cts`; `"browser"`, `"react-native"`, `"main"`, `"module"` legacy fallbacks; legacy Metro `packageExports: false` Web apps require Web `resolverMainFields` or `*.web.*`). |

### 2.2 Dynamic Chunk-Relative Externalized Context Singleton (`Strict-ESM Edge: UNVERIFIED`, `P255-FND-005`)
* **Dynamic Rollup `external` & Limit of `Symbol.for()`:** `Symbol.for()` on `globalThis` does **NOT** isolate versions cleanly or resolve different `node_modules` copies. Instead, Rollup (`makeAbsoluteExternalsRelative: true` + chunk output `path.relative`) dynamically externalizes every chunk's exact relative path under `preserveModules: true` to **`dist/cjs/_internal/context.cjs`** (`../cjs/...` or `../../cjs/...` or `../../../cjs/...` depending on chunk depth, zero hardcoded depth assumption; omitted from `./server`, `"use client"` preserved on client chunks).
* **Environment-Specific Guarantees & Verification Boundaries:**
  1. **Node CJS / Node ESM (Single Copy, Including Symlinked `pnpm`) & Metro:** Both `import` and `require` resolve `dist/cjs/_internal/context.cjs` through `realpath`-resolved physical package copies (`SMK-06` `TEST_PENDING`); **2 physical copies / 2 incompatible versions** stay isolated rather than silently sharing state and emit dev diagnostic alerts.
  2. **Vite `optimizeDeps`, Webpack/Next.js Pages & Next.js App Router:** Vite consumers **never** place raw `.cjs` internals in `optimizeDeps.exclude`; multi-subpath dev apps pre-bundle root and subpath entries cohesively (`optimizeDeps.include` + `resolve.dedupe`) verified in `SMK-06` packed `.tgz` fixtures (`SMK-07`/`08` Next checks `TEST_PENDING`).
  3. **Strict-ESM Edge Runtimes (`Decision B` — `UNVERIFIED`):** Pure-ESM Edge environments lacking CJS `require()` cannot load `dist/cjs/_internal/context.cjs` (`SMK-12` `UNVERIFIED`) and remain outside all support claims until a dedicated Edge build & smoke pass succeeds.

### 2.3 Server-Safe vs. Client-Only RSC Contract & 12-Scenario Smoke Gate (`P251-COR-008`)
* **Hookless `@evra-ui/react/server` vs. Client Entries:** `@evra-ui/react/server` exposes strictly AST-verified hookless/effectless/contextless `STYLED_ONLY` components + server-safe `getRootThemeProps(mode, theme?)` & `getThemeInitScript()` (`EVRA-ADR-005` `v1.5.0`, zero `"use client"`, `FR-037`, `PLR-004`). Pure RSC consumers import from `./server`; `@evra-ui/react` root `"."` and interactive subpaths (`./button`, `ThemeProvider`, `@evra-ui/headless-web`) preserve verbatim `"use client"` directives via Rollup `preserveModules: true`.
* **Retained Pipeline & `SMK-01`–`SMK-12` Smoke Gate:** Hybrid `Rollup + PostCSS + tsc` (`EVRA-ADR-004` `ACCEPTED`, `DVG-005`) remains unverified for runtime compatibility until `SMK-01`–`SMK-11` pass from packed `.tgz` tarballs (`SMK-12` keeps Strict-ESM Edge `UNVERIFIED`).

---

## 3. Published Tarball Hygiene (`RCR-007`, `RCR-009`, `ADR-011` `ACCEPTED` `v1.5.0`)

Every published tarball MUST include strictly compiled `dist/` outputs, `"exports"` + legacy fallbacks, `README.md`, root `MIT LICENSE`, and collected third-party `NOTICE` attributions where required — with zero `src/`, `__tests__/`, or workspace scripts (`Gate 2 Integrity`). Quantitative budgets (`NFR-015`–`017`) remain `TARGET_PENDING` (`DEC-P1-002`).
