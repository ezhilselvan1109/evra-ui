# Build and Distribution Architecture

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-054` |
| **Title** | Build and Distribution Architecture |
| **Version** | `1.4.0` |
| **Status** | `IN_REVIEW` |
| **Owner** | Build & Release Architect |
| **Reviewer** | Maintainer (Pending Review) |
| **Created Date** | `2026-12-16` |
| **Updated Date** | `2026-12-16` |
| **Purpose** | Define the retained `Rollup + PostCSS + tsc` compilation pipeline, per-package ESM/CJS module format justification, Context singleton protection, RSC server vs. client boundary contracts, `"exports"` + legacy Metro fallback fields, tree-shaking, and smoke-gated compatibility verification. |
| **Scope** | Compilation, module format (`Q-013`), public entry points (`Q-010`), RSC contracts, CSS distribution (`ADR-004` `ACCEPTED`), externalized `_internal/context.cjs` singleton protection, and build tools (`Q-016`) across the accepted 7 `@evra-ui/*` packages (`ADR-001` `ACCEPTED`, `ADR-009` `PROPOSED` `v1.4.0`). |
| **Related Documents** | [05-MONOREPO-AND-TOOLING-ARCHITECTURE.md](./05-MONOREPO-AND-TOOLING-ARCHITECTURE.md), [06-PACKAGE-ARCHITECTURE.md](./06-PACKAGE-ARCHITECTURE.md), [07-PACKAGE-DEPENDENCY-AND-BOUNDARY-RULES.md](./07-PACKAGE-DEPENDENCY-AND-BOUNDARY-RULES.md), [13-STYLING-ARCHITECTURE.md](./13-STYLING-ARCHITECTURE.md), [21-VERSIONING-AND-COMPATIBILITY-ARCHITECTURE.md](./21-VERSIONING-AND-COMPATIBILITY-ARCHITECTURE.md), [ADR-009](./adr/ADR-009-build-distribution-esm-cjs-and-package-exports.md) |
| **Related Requirements** | `FR-005`, `FR-037`–`FR-039`, `FR-046`–`FR-048`, `TSR-008`, `NFR-012`, `NFR-015` (`TARGET_PENDING`), `NFR-016` (`TARGET_PENDING`), `NFR-017` (`TARGET_PENDING`), `NFR-018`, `NFR-025`, `PLR-005`, `PLR-012`, `PLR-015`, `PLR-017`, `DXR-002`–`004`, `RCR-007`–`008` |

---

## 1. Retained Build Pipeline: Hybrid Rollup + PostCSS + `tsc` (`ADR-004` `ACCEPTED` / `ADR-009` `PROPOSED` `v1.4.0`)

```mermaid
flowchart LR
    SRC["Strict TS Source + *.module.css (src/)"] --> TOK_EMIT["1. Token CSS Var & TS Schema Build (@evra-ui/tokens)"]
    TOK_EMIT --> JS_BLD["2. Rollup Compilation (Per-Package ESM/CJS + preserveModules + 'use client' banners)"]
    SRC --> DTS_BLD["3. TypeScript Emitter (tsc --emitDeclarationOnly -> canonical .d.ts + re-export .d.mts / .d.cts)"]
    SRC --> CSS_BLD["4. PostCSS + LightningCSS Web Pipeline -> dist/styles.css + component .css (@layer evra)"]
    JS_BLD --> MAN["5. package.json 'exports' (per-condition 'types') + Metro 'react-native'/'main' + 'sideEffects'"]
    DTS_BLD --> MAN
    CSS_BLD --> MAN
    MAN --> PACK["6. Tarball + 12-Scenario Smoke Gate (SMK-01..11 Pass; Strict-ESM Edge SMK-12 UNVERIFIED)"]
```

---

## 2. Architecture Decisions (`ADR-009` `PROPOSED` `v1.4.0`)

### 2.1 Per-Package Module Formats, Canonical Types & Metro Resolution (`Q-013`, `P253-FND-009`, `P251-COR-007`)
Each of the `7` public `@evra-ui/*` packages justifies ESM vs. CJS independently, backs dual `"import"` / `"require"` conditions with **one canonical `.d.ts` per subpath** (thin `.d.mts`/`.d.cts` wrapper re-exports preventing `tsc` private-brand drift across mixed imports, validated by `attw` and `tsc` `skipLibCheck: false`), and aligns Metro `resolverMainFields: ['react-native', 'browser', 'main']`:

| Package (`ADR-001` `ACCEPTED`) | Planned Output Format(s) | Export Conditions & Matched Types + Legacy Fields |
|---|---|---|
| `@evra-ui/tokens`, `@evra-ui/theme`, `@evra-ui/core` | **Dual ESM (`.mjs`) + CJS (`.cjs`)** (`+ ./tokens.css`) | Matched `"import"` + `"require"` conditional `"types"` (sharing canonical `.d.ts`), root `"main"`/`.cjs`, `"module"`/`.mjs`, `"types"` (used across Vite/Next ESM, Node scripts, and RN CJS `Jest` `require`). |
| `@evra-ui/headless-web`, `@evra-ui/react` | **Dual ESM (`.mjs`) + CJS (`.cjs`)** + static `.css` | Matched per-subpath `"import"` & `"require"` `"types"`; `"."`, `"./server"`, `"./<comp>"`, `.css` entries; `"sideEffects": ["./dist/**/*.css"]`. |
| `@evra-ui/native` | **CJS-first JS (`.cjs`/`.js`) + Conditioned ESM (`.mjs`)** | `"exports"` orders **`"react-native"` → `"require"` → `"import"` → `"default"`** (with matched `"types"`); root `"react-native"` & `"main"` point to RN CJS (Metro legacy `resolverMainFields` ignores `"module"`). |
| `@evra-ui/icons` | **Single Manifest (`react: "^18.2.0 \|\| ^19.0.0"`, optional `react-native-svg >=15.0.0`)** | `"."` orders **`"react-native"` → `"browser"` → `"import"` → `"require"` → `"default"`** + explicit `./native` entry (splitting Web SVG vs. Native `react-native-svg` `.d.ts` cleanly; `"react-native"`, `"browser"`, `"main"`, `"module"` Metro/bundler fallbacks). |

### 2.2 Externalized Context Singleton Boundaries Across 10 Runtimes (`Strict-ESM Edge: UNVERIFIED`, `P253-FND-003`)
* **Rollup `external` & Limit of `Symbol.for()`:** `Symbol.for()` on `globalThis` does **NOT** isolate versions cleanly or resolve different `node_modules` copies. Instead, both `dist/esm/` and `dist/cjs/` externalize a symmetric relative path to **`dist/cjs/_internal/context.cjs`** (tagged `"use client"` on Web-bound modules, omitted from `./server`, with dev-only single-version/missing-provider sentinel checks — verified across all 10 runtimes and 8 invariants in [EVRA-ADR-009](./adr/ADR-009-build-distribution-esm-cjs-and-package-exports.md)).
* **Environment-Specific Guarantees & Verification Boundaries:**
  1. **Node CJS / Node ESM (Single Copy, Including Symlinked `pnpm`) & Metro:** Both `import` and `require` resolve `dist/cjs/_internal/context.cjs` through `realpath`-resolved physical package copies (`SMK-06` `TEST_PENDING`); **2 physical copies / 2 incompatible versions** stay isolated rather than silently sharing state and emit dev diagnostic alerts.
  2. **Vite `optimizeDeps`, Webpack/Next.js Pages & Next.js App Router:** Require explicit `resolve.dedupe` (Vite), bundler module canonicalization, and Rollup `"use client"` directive retention (`SMK-06`, `SMK-07` `TEST_PENDING`).
  3. **Strict-ESM Edge Runtimes (`Decision B` — `UNVERIFIED`):** Pure-ESM Edge environments lacking CJS `require()` cannot load `dist/cjs/_internal/context.cjs` (`SMK-12` `UNVERIFIED`) and remain outside all support claims until a dedicated Edge build & smoke pass succeeds.

### 2.3 Server-Safe vs. Client-Only RSC Contract & 12-Scenario Smoke Gate (`P251-COR-008`)
* **Hookless `@evra-ui/react/server` vs. Client Entries:** `@evra-ui/react/server` exposes strictly AST-verified hookless/effectless/contextless `STYLED_ONLY` components (zero `"use client"`, `FR-037`, `PLR-004`). Pure RSC consumers MUST import from `./server`; `@evra-ui/react` root `"."` and interactive subpaths (`./button`, `ThemeProvider`, `@evra-ui/headless-web`) preserve verbatim `"use client"` directives via Rollup `preserveModules: true`.
* **Retained Pipeline & `SMK-01`–`SMK-12` Smoke Gate:** Hybrid `Rollup + PostCSS + tsc` (`EVRA-ADR-004` `ACCEPTED`, `DVG-005`) remains unverified for runtime compatibility until `SMK-01`–`SMK-11` pass from packed `.tgz` tarballs (`SMK-12` keeps Strict-ESM Edge `UNVERIFIED`).

---

## 3. Published Tarball Hygiene (`RCR-007`, `RCR-009`, `ADR-011` `PROPOSED` `v1.4.0`)

Every published tarball MUST include strictly compiled `dist/` outputs, `"exports"` + legacy fallbacks, `README.md`, root `MIT LICENSE`, and collected third-party `NOTICE` attributions where required — with zero `src/`, `__tests__/`, or workspace scripts (`Gate 2 Integrity`). Quantitative budgets (`NFR-015`–`017`) remain `TARGET_PENDING` (`DEC-P1-002`).
