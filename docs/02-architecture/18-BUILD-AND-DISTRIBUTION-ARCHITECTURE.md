# Build and Distribution Architecture

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-054` |
| **Title** | Build and Distribution Architecture |
| **Version** | `1.0.0` |
| **Status** | `IN_REVIEW` |
| **Owner** | Build & Release Architect |
| **Reviewer** | Maintainer (Pending Review) |
| **Created Date** | `2026-12-16` |
| **Updated Date** | `2026-12-16` |
| **Purpose** | Define the package compilation pipeline, TypeScript declaration emission, Dual ESM + CJS distribution strategy, CSS bundling, `"exports"` map design, tree-shaking rules, and npm pack/publish validation. |
| **Scope** | Compilation, module format (`Q-013`), public entry points (`Q-010`), CSS distribution (`Q-014`), and build tools (`Q-016`) across all 8 `@evra-ui/*` packages (`ADR-009`). |
| **Related Documents** | [05-MONOREPO-AND-TOOLING-ARCHITECTURE.md](./05-MONOREPO-AND-TOOLING-ARCHITECTURE.md), [06-PACKAGE-ARCHITECTURE.md](./06-PACKAGE-ARCHITECTURE.md), [13-STYLING-ARCHITECTURE.md](./13-STYLING-ARCHITECTURE.md), [21-VERSIONING-AND-COMPATIBILITY-ARCHITECTURE.md](./21-VERSIONING-AND-COMPATIBILITY-ARCHITECTURE.md), [ADR-009](./adr/ADR-009-build-distribution-esm-cjs-and-package-exports.md) |
| **Related Requirements** | `FR-005`, `FR-037`–`FR-039`, `FR-046`–`FR-048`, `TSR-008`, `NFR-012`, `NFR-015`–`NFR-018`, `NFR-025`, `PLR-005`, `PLR-012`, `PLR-015`, `PLR-017`, `DXR-002`–`004`, `RCR-007` |

---

## 1. End-to-End Package Build Pipeline (`ADR-009` `PROPOSED`)

```mermaid
flowchart LR
    SRC["Strict TS Source + *.module.css (src/)"] --> TOK_EMIT["1. Token CSS Var & TS Schema Build (@evra-ui/tokens)"]
    TOK_EMIT --> JS_BLD["2. Bundler Compilation (tsup/esbuild or Rollup/Vite Lib Mode -> dist/esm/*.mjs + dist/cjs/*.cjs)"]
    SRC --> DTS_BLD["3. TypeScript Emitter (tsc --emitDeclarationOnly -> dist/types/*.d.ts + .d.cts)"]
    SRC --> CSS_BLD["4. Web CSS Modules PostCSS/LightningCSS Pipeline -> dist/styles.css + scoped component CSS"]
    JS_BLD --> MAN["5. package.json 'exports', 'sideEffects', 'peerDependencies', MIT LICENSE"]
    DTS_BLD --> MAN
    CSS_BLD --> MAN
    MAN --> PACK["6. Pre-Publish Verification (pnpm pack + Next.js/Expo/JS/TS consumer smoke tests)"]
```

---

## 2. Key Architectural Decisions & Rationale (`PROPOSED` via `ADR-009`)

### 2.1 Dual ESM + CJS Distribution (`Q-013`, Superseding `SRC-002` L517)
* `SRC-002` (`L517`) suggested `"For the first version, ESM is sufficient"` for a web-only React guide. Across EVRA UI's wider target surface — plain JavaScript Node/React tooling (`PLR-015`), React Native **Metro** configurations (`PLR-012`), and Next.js SSR/RSC (`PLR-002`) — shipping ESM-only introduces avoidable `ERR_REQUIRE_ESM` or Metro `unstable_enablePackageExports` friction.
* **`PROPOSED` Solution:** Emit **both** standard ESM (`import` -> `.mjs` / `.d.mts`) and CommonJS (`require` -> `.cjs` / `.d.cts`) alongside accurate Node/TypeScript conditional `exports` (`"types"`, `"import"`, `"require"`).

### 2.2 Public Package Exports & Tree-Shaking (`Q-010`, `FR-005`, `FR-048`, `NFR-017`–`018`)
* **Strict `"exports"` Encapsulation (`FR-005`, `DXR-002`):** Exposes root barrel (`"."`), domain/component subpaths where applicable (e.g., `"./button"`), and static stylesheets (`"./styles.css"`, `"./tokens.css"`), blocking unexported internal `src/`/`dist/` imports.
* **Preserve `"use client"` Directives (`PLR-005`):** Bundler output keeps `"use client"` module banners at the top of split client entry chunks rather than merging server-safe token helpers into client-only barrels (`FR-037`).
* **Tree-Shaking (`NFR-017` `TARGET_PENDING`):** Root packages declare `"sideEffects": ["*.css"]` (so unused JS components eliminate cleanly without stripping imported CSS files) and avoid top-level module execution side effects.

### 2.3 Build Tooling Pipeline (`Q-016`)
* Evaluates **`tsup` (esbuild) + `tsc` (`--declaration --emitDeclarationOnly`) + PostCSS/LightningCSS CSS Module plugin** against pure `Vite/Rollup` library mode (`SRC-002`) vs. raw `tsc`.
* Proposes **`tsup` / Rollup-based bundler + `tsc` strict declaration emission** orchestrated by `Turborepo`, keeping `.d.ts` fidelity (`skipLibCheck: false` per `NFR-025`) exact while supporting CSS Module bundling and banner preservation cleanly.

### 2.4 Web CSS Distribution (`Q-014`, `TSR-008`, `NFR-016` `PROPOSED`)
* Emit precompiled deduplicated CSS (`@evra-ui/react/styles.css` + `@evra-ui/tokens/tokens.css`) alongside scoped JS component imports so consumers with Vite/Next.js or custom setups import one deterministic stylesheet cleanly with zero runtime CSS-in-JS (`NFR-001`) and zero duplicate CSS rules (`NFR-016`).

---

## 3. Published Tarball Hygiene (`RCR-007`, `RCR-009`)

Every published tarball MUST include strictly:
* `dist/` compiled ESM/CJS JS, strict `.d.ts`/`.d.cts` declarations, and Web compiled `.css` artifacts (`@evra-ui/react` / `@evra-ui/tokens` only).
* Clean `package.json` (`"exports"`, `"peerDependencies"` for `react` / `react-dom` / `react-native`, `"engines"` matching `Q-011`), `README.md`, and root `MIT LICENSE`.
* Zero `src/`, `__tests__/`, `*.stories.*`, or internal workspace mock files inside packed tarballs (`RCR-007`).
* Note: Numeric JS gzipped KB, CSS payload KB, and tree-shaking percentage targets (`NFR-015`, `NFR-016`, `NFR-017`) remain **`TARGET_PENDING`** under **`DEC-P1-002`** until measured in baseline benchmark PRs.
