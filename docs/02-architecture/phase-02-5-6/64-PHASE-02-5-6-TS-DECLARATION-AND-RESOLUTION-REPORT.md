# Phase 02.5.6 TypeScript Declarations & `@evra-ui/icons` Resolution Report

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-100` |
| **Title** | Phase 02.5.6 TypeScript Declarations & `@evra-ui/icons` Resolution Report |
| **Version** | `1.0.0` |
| **Status** | `IN_REVIEW` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | TypeScript Package & Build Distribution Architect |
| **Reviewer** | Maintainer (`Ezhil` — Pending Review) |
| **Purpose** | Document the `NodeNext`-compliant format-native declaration architecture eliminating `TS1479` (`P255-FND-004`) and Web-first `@evra-ui/icons` `"exports"` ordering (`P255-FND-006`, preserving `P255-FND-010`). |
| **Scope** | `EVRA-ADR-002` (`v1.4.1`), `EVRA-ADR-009` (`v1.5.0`), `@evra-ui/*` declaration layout, and `@evra-ui/icons` export map + Metro resolution fallback. |
| **Source References** | [ADR-002](../adr/ADR-002-runtime-compatibility-floors-and-peer-dependencies.md) (`v1.4.1`), [ADR-009](../adr/ADR-009-build-distribution-esm-cjs-and-package-exports.md) (`v1.5.0`), [06-PACKAGE-ARCHITECTURE.md](../06-PACKAGE-ARCHITECTURE.md), [07-PACKAGE-DEPENDENCY-AND-BOUNDARY-RULES.md](../07-PACKAGE-DEPENDENCY-AND-BOUNDARY-RULES.md), [18-BUILD-AND-DISTRIBUTION-ARCHITECTURE.md](../18-BUILD-AND-DISTRIBUTION-ARCHITECTURE.md), [56-PHASE-02-5-4-PACKAGE-AND-COMPATIBILITY-RECONCILIATION.md](../phase-02-5-4/56-PHASE-02-5-4-PACKAGE-AND-COMPATIBILITY-RECONCILIATION.md). |
| **Related ADRs** | `EVRA-ADR-002` (`v1.4.1`, `PROPOSED`), `EVRA-ADR-009` (`v1.5.0`, `PROPOSED`). |
| **Related Documents** | [62-PHASE-02-5-6-FINDINGS-CORRECTION-REPORT.md](./62-PHASE-02-5-6-FINDINGS-CORRECTION-REPORT.md), [65-PHASE-02-5-6-ROLLUP-VITE-CONTEXT-RECONCILIATION.md](./65-PHASE-02-5-6-ROLLUP-VITE-CONTEXT-RECONCILIATION.md). |
| **Related Requirements** | `FR-005`, `FR-037`, `FR-039`, `FR-047`, `TSR-008`, `PLR-005`, `PLR-012`, `PLR-015`, `DXR-002`, `NFR-025`. |
| **Decisions and Unresolved Assumptions** | Verification checks `SMK-02` (`attw --profile node16 / esmOnly / bundler`), `SMK-03` (mixed `.mjs`+`.cjs` `tsc --skipLibCheck: false`), `SMK-10`, and `SMK-11` remain strictly **`TEST_PENDING`** until Phase 05–06 execution; officially verified frameworks/bundlers remain `NONE`. |
| **Traceability** | `P255-FND-004`, `P255-FND-006`, `P255-FND-010` -> `ADR-002` `v1.4.1`, `ADR-009` `v1.5.0` -> `06-`, `07-`, `10-`, `18-`, `56-`. |
| **Review Requirements** | Verify zero `.js` re-export instructions remain from `.d.mts`/`.d.cts` files and `"browser"` precedes `"react-native"` across all `@evra-ui/icons` documentation. |

---

## 1. Format-Native Declarations Backed by Neutral `_shared/*.types.d.cts` (`P255-FND-004`)
### Defect Identified in Phase 02.5.5
`ADR-009` `v1.4.0` described `.d.mts`/`.d.cts` files re-exporting shared runtime `.d.ts` files (or `./<entry>.js`). Under TypeScript `"moduleResolution": "nodenext"` (`moduleResolution: "node16"`/`"nodenext"`), an ESM-context `.d.mts` referencing a neutral `.d.ts` whose nearest `package.json` resolves as CommonJS, OR a `.d.cts` file issuing `export * from './<entry>.js'` to an ESM `.js`/`.d.ts` target, fails with **`TS1479` ("The current file is a CommonJS module whose imports will produce `require` calls; however, the referenced file is an ECMAScript module...")** (`typescriptlang.org` specification).

### Reconciled Declaration Architecture (`ADR-009` `v1.5.0`)
1. **Separate Format-Native Declaration Trees:**
   * ESM `"import"` -> `"types"` points strictly to `./dist/types/esm/<entry>.d.mts` (format-matching `import ... from './chunk.mjs'`).
   * CJS `"require"` -> `"types"` points strictly to `./dist/types/cjs/<entry>.d.cts` (format-matching `export =` / `.cjs` resolution).
   * **Banned Pattern:** Neither `.d.mts` nor `.d.cts` may emit cross-format `export * from './<entry>.js'`!
2. **Non-Exported Neutral Shared CJS Contract Declarations:**
   * Shared opaque brands, `unique symbol` tags, `ThemeSchema` types, and public prop/hook interfaces live inside a non-exported internal declaration file: **`./dist/types/_shared/<pkg>.types.d.cts`** (omitted from public `"exports"`).
   * Both `./dist/types/esm/*.d.mts` and `./dist/types/cjs/*.d.cts` use `import type` / `export type` referencing **`'../_shared/<pkg>.types.cjs'`** (`nodenext` explicitly permits `.d.mts` files to import types from `.d.cts` CJS modules without `TS1479`, because `.cjs` carries unambiguous CJS file-level module classification rather than ambient `.js`/`.d.ts` inference, and TypeScript evaluates `import type` cleanly).
3. **Why This Preserves Nominal / `unique symbol` Identity:**
   * `unique symbol` declarations (e.g., branded `ThemeCacheKey`, opaque internal token handles) reside once inside `./dist/types/_shared/<pkg>.types.d.cts`, guaranteeing identical symbol identity when a single monorepo project imports ESM in one file (`index.mts`) and CJS in another (`legacy.cts`) under `strict: true, skipLibCheck: false`.
4. **Honest Validation Gate (`TEST_PENDING`):**
   * Declared clean by specification ONLY; formal verification awaits **`SMK-02`** (`attw --profile node16 / esmOnly / bundler`) and **`SMK-03`** (`tsc --noEmit --strict --skipLibCheck: false` mixed-format brand fixture) against packed `.tgz` tarballs.

## 2. Web-First `@evra-ui/icons` `"exports"` & Metro Resolution Precedence (`P255-FND-006`)
### Reordered Root `"."` Export Map
In `ADR-009` `v1.4.0` and `ADR-002` `v1.4.0`, `@evra-ui/icons` placed `"react-native"` ahead of `"browser"`, risking Web bundlers with custom condition sets selecting RN-SVG code. Reconciled precedence:
```jsonc
{
  "main": "./dist/cjs/index.cjs",
  "module": "./dist/esm/index.mjs",
  "browser": "./dist/esm/index.mjs",
  "react-native": "./dist/native/index.cjs",
  "types": "./dist/types/esm/index.d.mts",
  "exports": {
    ".": {
      "browser": {
        "types": "./dist/types/esm/index.d.mts",
        "default": "./dist/esm/index.mjs"
      },
      "react-native": {
        "types": "./dist/types/native/index.d.cts",
        "default": "./dist/native/index.cjs"
      },
      "import": {
        "types": "./dist/types/esm/index.d.mts",
        "default": "./dist/esm/index.mjs"
      },
      "require": {
        "types": "./dist/types/cjs/index.d.cts",
        "default": "./dist/cjs/index.cjs"
      },
      "default": {
        "types": "./dist/types/cjs/index.d.cts",
        "default": "./dist/cjs/index.cjs"
      }
    },
    "./native": {
      "react-native": { "types": "./dist/types/native/index.d.cts", "default": "./dist/native/index.cjs" },
      "require": { "types": "./dist/types/native/index.d.cts", "default": "./dist/native/index.cjs" },
      "import": { "types": "./dist/types/native/index.d.mts", "default": "./dist/native/index.mjs" },
      "default": { "types": "./dist/types/native/index.d.cts", "default": "./dist/native/index.cjs" }
    }
  }
}
```
### Resolution Semantics & Legacy Metro Caveat
* **Vite / Next.js / Webpack Web / Expo Web (`packageExports: true` + `unstable_conditionsByPlatform: { web: ['browser'] }`):** Matches `"browser"` FIRST -> Web DOM `<svg>` (`0` `react-native` or `react-native-svg` imports).
* **React Native / Expo Native (`packageExports: true`):** Drops `"browser"`, hits `"react-native"` SECOND -> compiled RN-SVG entry.
* **SSR Node.js (`import` / `require`):** Hits `"import"` or `"require"` -> Web DOM `<svg>` SSR entry cleanly without Node hitting `react-native`.
* **Legacy Metro Web (`packageExports: false` Caveat):** Legacy Metro defaults to `resolverMainFields: ['react-native', 'browser', 'main']` (`metrobundler.dev`) and reads `"react-native"` before `"browser"`. Therefore, legacy Expo/RN Web apps disabling `"exports"` MUST either configure Metro Web `resolverMainFields: ['browser', 'module', 'main']`, use Metro platform extensions (`*.web.*`), or enable `unstable_enablePackageExports: true`. Native `@evra-ui/native` keeps `"react-native"` first because it is an exclusively Native package.
* **Preserved Boundary (`P255-FND-010`):** `@evra-ui/icons` retains **`0` runtime dependencies on `@evra-ui/tokens`** (`dev/type`-only if ever needed).
