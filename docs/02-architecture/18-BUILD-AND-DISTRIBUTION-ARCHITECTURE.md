# Build and Distribution Architecture

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-054` |
| **Title** | Build and Distribution Architecture |
| **Version** | `1.1.0` |
| **Status** | `IN_REVIEW` |
| **Owner** | Build & Release Architect |
| **Reviewer** | Maintainer (Pending Review) |
| **Created Date** | `2026-12-16` |
| **Updated Date** | `2026-12-16` |
| **Purpose** | Define the package compilation pipeline, TypeScript declaration emission, Dual ESM + CJS distribution strategy, CSS bundling, `"exports"` map design, tree-shaking rules, and npm pack/publish validation. |
| **Scope** | Compilation, module format (`Q-013`), public entry points (`Q-010`), RSC server/client split, CSS distribution (`Q-014`), Dual-Package Context guards, and build tools (`Q-016`) across public `@evra-ui/*` packages (`ADR-001`, `ADR-009`). |
| **Related Documents** | [05-MONOREPO-AND-TOOLING-ARCHITECTURE.md](./05-MONOREPO-AND-TOOLING-ARCHITECTURE.md), [06-PACKAGE-ARCHITECTURE.md](./06-PACKAGE-ARCHITECTURE.md), [07-PACKAGE-DEPENDENCY-AND-BOUNDARY-RULES.md](./07-PACKAGE-DEPENDENCY-AND-BOUNDARY-RULES.md), [13-STYLING-ARCHITECTURE.md](./13-STYLING-ARCHITECTURE.md), [21-VERSIONING-AND-COMPATIBILITY-ARCHITECTURE.md](./21-VERSIONING-AND-COMPATIBILITY-ARCHITECTURE.md), [ADR-009](./adr/ADR-009-build-distribution-esm-cjs-and-package-exports.md) |
| **Related Requirements** | `FR-005`, `FR-037`–`FR-039`, `FR-046`–`FR-048`, `TSR-008`, `NFR-012`, `NFR-015` (`TARGET_PENDING`), `NFR-016` (`TARGET_PENDING`), `NFR-017` (`TARGET_PENDING`), `NFR-018`, `NFR-025`, `PLR-005`, `PLR-012`, `PLR-015`, `PLR-017`, `DXR-002`–`004`, `RCR-007` |

---

## 1. End-to-End Package Build Pipeline (`COR-001` / `FND-001`, `ADR-009` `PROPOSED`)

```mermaid
flowchart LR
    SRC["Strict TS Source + *.module.css (src/)"] --> TOK_EMIT["1. Token CSS Var & TS Schema Build (@evra-ui/tokens)"]
    TOK_EMIT --> JS_BLD["2. Rollup Compilation (ESM dist/esm/*.mjs + CJS dist/cjs/*.cjs + 'use client' banners)"]
    SRC --> DTS_BLD["3. TypeScript Emitter (tsc --emitDeclarationOnly -> dist/types/*.d.ts + .d.cts)"]
    SRC --> CSS_BLD["4. PostCSS + LightningCSS Web Pipeline -> dist/styles.css + per-component .css"]
    JS_BLD --> MAN["5. package.json 'exports' + legacy fallback fields + 'sideEffects' + MIT LICENSE"]
    DTS_BLD --> MAN
    CSS_BLD --> MAN
    MAN --> PACK["6. Pre-Publish Verification (pnpm pack + Next.js/Expo/JS/TS consumer smoke tests)"]
```

---

## 2. Key Architectural Decisions & Rationale (`PROPOSED` via `ADR-009`)

### 2.1 Dual ESM + CJS Distribution & Dual-Package Context Hazard Control (`Q-013`, `COR-008` / `FND-008`)
* `SRC-002` (`L517`) suggested `"For the first version, ESM is sufficient"` for a web-only React guide. Across EVRA UI's wider target surface — plain JavaScript Node/React tooling (`PLR-015`), React Native **Metro** configurations (`PLR-012`), and Next.js SSR/RSC (`PLR-002`) — shipping ESM-only introduces avoidable `ERR_REQUIRE_ESM` or Metro `unstable_enablePackageExports` friction.
* **`PROPOSED` Solution:** Emit **both** standard ESM (`import` -> `dist/esm/*.mjs` + `.d.mts`) and CommonJS (`require` -> `dist/cjs/*.cjs` + `.d.cts`) alongside conditional `"exports"` (`"types"`, `"react-native"` where applicable, `"import"`, `"require"`, `"default"`).
* **React Context Dual-Package Hazard Guard (`COR-008` / `FND-008`):** When ESM and CJS copies of `@evra-ui/react` or `@evra-ui/native` are both resolved inside a mixed bundler graph, `React.createContext()` would otherwise instantiate two disconnected `ThemeContext` singletons:
  * *Stateful Context Isolation:* Stateful `createContext()` instances (`ThemeContext`, portal registry) MUST use a dedicated shared internal state/context module guard or documented CJS wrapper pattern (routing `"import"` / `"require"` context lookups consistently or using a `Symbol.for("@evra-ui/theme-context")` registry guard in dev/runtime) alongside `pnpm pack` ESM/CJS cross-interop tests ensuring a `ThemeProvider` always propagates across mixed ESM/CJS imports.

### 2.2 Public Package Exports, Metro Legacy Fallbacks & RSC Boundaries (`COR-002`, `COR-008`, `Q-010`, `FR-005`)
* **Strict `"exports"` Encapsulation (`FR-005`, `DXR-002`):** Exposes root barrel (`"."`), explicit Server-Safe entry (`"./server"` on `@evra-ui/react`), domain/component subpaths (e.g., `"./button"`), `@evra-ui/native/headless`, and static stylesheets (`"./styles.css"`, `"./button.css"`, `"./tokens.css"`), blocking unexported internal `src/`/`dist/` imports.
* **Metro Legacy Resolution Fields (`COR-002` / `FND-002`):** Because Expo SDK 51 (`RN 0.74`) and Expo SDK 52 (`RN 0.76`) leave Metro `unstable_enablePackageExports` disabled (`false`) by default (`2026-12-16` verified), packages declare **both** `"exports"` and top-level legacy fields (`"main"`, `"module"`, `"types"`, and `"react-native"` for native/adapted packages) pointing to compiled `dist/` entry files so Metro resolves compiled modules reliably without importing TypeScript `src/`.
* **Preserve `"use client"` Directives & Server-Safe Split (`COR-008`, `PLR-005`):** Rollup build plugins preserve `"use client"` banners on compiled interactive client chunks (`ThemeProvider`, `@evra-ui/headless-web`, interactive `STYLED_WITH_BASIC_BEHAVIOR` / `HEADLESS_AND_STYLED` modules) while exporting stateless `STYLED_ONLY` components and tokens via hook-free `@evra-ui/react/server` chunks (`FR-037`).
* **Tree-Shaking (`NFR-017` `TARGET_PENDING`):** Packages declare `"sideEffects": ["*.css"]` (so unused JS components eliminate cleanly without stripping imported CSS files) and avoid top-level module execution side effects.

### 2.3 Build Tooling Pipeline (`COR-001` / `FND-001`, `Q-016`)
* **Resolved Tooling Selection — Hybrid Rollup + PostCSS + `tsc` (`EVRA-ADR-009`):** Resolves the previous `tsup`/esbuild vs. Rollup ambiguity by standardizing on **Rollup** (with `@rollup/plugin-typescript` / SWC or esbuild transform, `rollup-plugin-preserve-directives`, and `postcss` / `postcss-modules` + `lightningcss`) paired with **`tsc --declaration --emitDeclarationOnly`** orchestrated by `Turborepo`:
  * Unlike `tsup` (whose esbuild CSS bundling struggles to simultaneously emit scoped `*.module.css`, a single deduplicated `@layer evra` `dist/styles.css`, per-component CSS files, and multi-entry `"use client"` chunk preservation), Rollup emits deterministic unmangled multi-entry ESM/CJS chunks, clean CSS asset extraction, and verbatim `"use client"` banners while `tsc` enforces exact declaration graphs (`skipLibCheck: false` per `NFR-025`).

### 2.4 Web CSS Distribution (`Q-014`, `TSR-008`, `NFR-016` `TARGET_PENDING`)
* Emit precompiled deduplicated CSS (`@evra-ui/react/styles.css` + `@evra-ui/tokens/tokens.css`) AND per-component CSS subpaths (`@evra-ui/react/<component>.css`) wrapped cleanly in `@layer evra` so Vite, Next.js App/Pages Router, and custom bundlers import either unified or granular CSS cleanly with zero runtime CSS-in-JS (`NFR-001`) and zero duplicate CSS rules (`NFR-016`).

---

## 3. Published Tarball Hygiene (`RCR-007`, `RCR-009`)

Every published tarball MUST include strictly:
* `dist/` compiled ESM/CJS JS, strict `.d.ts`/`.d.cts` declarations, and Web compiled `.css` artifacts (`@evra-ui/react` / `@evra-ui/tokens` only).
* Clean `package.json` (`"exports"`, `"peerDependencies"` for `react` / `react-dom` / `react-native`, `"engines"` matching `Q-011`), `README.md`, and root `MIT LICENSE`.
* Zero `src/`, `__tests__/`, `*.stories.*`, or internal workspace mock files inside packed tarballs (`RCR-007`).
* Note: Numeric JS gzipped KB, CSS payload KB, and tree-shaking percentage targets (`NFR-015`, `NFR-016`, `NFR-017`) remain **`TARGET_PENDING`** under **`DEC-P1-002`** until measured in baseline benchmark PRs.
