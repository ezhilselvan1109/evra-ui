# Phase 02.5.6 Rollup Dynamic Externalization & Vite Multi-Subpath Context Reconciliation

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-101` |
| **Title** | Phase 02.5.6 Rollup Dynamic Externalization & Vite Multi-Subpath Context Reconciliation |
| **Version** | `1.0.0` |
| **Status** | `IN_REVIEW` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Build & Browser Runtime Architect |
| **Reviewer** | Maintainer (`Ezhil` — Pending Review) |
| **Purpose** | Specify dynamic per-chunk Rollup external path computation under `preserveModules: true` and safe Vite multi-subpath `optimizeDeps` Context pre-bundling resolving `P255-FND-005`. |
| **Scope** | `EVRA-ADR-009` (`v1.5.0`), `@evra-ui/react` + `@evra-ui/headless-web` Rollup externalization rules, Vite dev `optimizeDeps` contract, and bounded 10-runtime Context singleton behavior (`Strict-ESM Edge: UNVERIFIED`). |
| **Source References** | [ADR-009](../adr/ADR-009-build-distribution-esm-cjs-and-package-exports.md) (`v1.5.0`), [06-PACKAGE-ARCHITECTURE.md](../06-PACKAGE-ARCHITECTURE.md), [09-WEB-PLATFORM-ARCHITECTURE.md](../09-WEB-PLATFORM-ARCHITECTURE.md), [18-BUILD-AND-DISTRIBUTION-ARCHITECTURE.md](../18-BUILD-AND-DISTRIBUTION-ARCHITECTURE.md), [56-PHASE-02-5-4-PACKAGE-AND-COMPATIBILITY-RECONCILIATION.md](../phase-02-5-4/56-PHASE-02-5-4-PACKAGE-AND-COMPATIBILITY-RECONCILIATION.md). |
| **Related ADRs** | `EVRA-ADR-009` (`v1.5.0`, `PROPOSED`), `EVRA-ADR-004` (`ACCEPTED`). |
| **Related Documents** | [62-PHASE-02-5-6-FINDINGS-CORRECTION-REPORT.md](./62-PHASE-02-5-6-FINDINGS-CORRECTION-REPORT.md), [64-PHASE-02-5-6-TS-DECLARATION-AND-RESOLUTION-REPORT.md](./64-PHASE-02-5-6-TS-DECLARATION-AND-RESOLUTION-REPORT.md). |
| **Related Requirements** | `FR-005`, `FR-037`, `FR-039`, `FR-047`, `TSR-008`, `PLR-005`, `PLR-012`, `DXR-002`, `NFR-012`, `NFR-025`. |
| **Decisions and Unresolved Assumptions** | Mixed Node + Vite packed `.tgz` multi-subpath verification (`SMK-06`) and Next App/Pages Context checks (`SMK-07`/`08`) stay strictly **`TEST_PENDING`**; **`Strict-ESM Edge` remains `UNVERIFIED`** (`Decision B`, `SMK-12`). |
| **Traceability** | `P255-FND-005` -> `ADR-009` `v1.5.0` -> `06-`, `09-`, `18-`, `56-`. |
| **Review Requirements** | Confirm zero hardcoded `../../cjs/_internal/context.cjs` depth assumptions and zero `optimizeDeps.exclude` on raw `.cjs` remain anywhere in Phase 02 documentation. |

---

## 1. Rollup Dynamic Per-Chunk Externalization Under `preserveModules: true` (`P255-FND-005`)
### Defect Identified in Phase 02.5.5
`ADR-009` `v1.4.0` hardcoded `../../cjs/_internal/context.cjs` as a static import path across all emitted ESM chunks while simultaneously enabling Rollup `output.preserveModules: true` on `@evra-ui/react`. Because `preserveModules: true` emits modules across variable folder depths:
* `dist/esm/index.mjs` needs `../cjs/_internal/context.cjs` (1 hop up — NOT `../../`!).
* `dist/esm/button/index.mjs` needs `../../cjs/_internal/context.cjs` (2 hops up).
* `dist/esm/components/dialog/Dialog.mjs` needs `../../../cjs/_internal/context.cjs` (3 hops up).
* CJS modules (`dist/cjs/index.cjs` vs `dist/cjs/button/index.cjs`) similarly resolve `./_internal/context.cjs` vs `../_internal/context.cjs`.

### Reconciled Rollup Strategy (`ADR-009` `v1.5.0` — Design Spec Only)
1. **Normalized External Predicate:** Package Rollup ESM & CJS passes match the canonical internal source path (`src/_internal/context.ts` -> compiled `dist/cjs/_internal/context.cjs`) via Rollup `external` returning `true`.
2. **Dynamic Per-Chunk Output Path Computation:** Using `output.makeAbsoluteExternalsRelative: true` paired with Rollup's chunk output-relative resolution (`paths` / chunk-aware resolution computing `path.relative(path.dirname(absoluteChunkOutputPath), absoluteDistCjsContextPath)`), every chunk inside `dist/esm/...` emits the exact POSIX-normalized relative path to `dist/cjs/_internal/context.cjs` regardless of subtree nesting depth, while `dist/cjs/...` chunks emit exact relative `require(...)` calls to the same single file.
3. **`"use client"` Directive Preservation:** Rollup directive preservation (`preserveModules: true` + `rollup-preserve-directives`) retains `"use client"` cleanly on `dist/cjs/_internal/context.cjs` and every Web client component chunk, while `@evra-ui/react/server` stays hookless/contextless (`AST` check) and imports `0` modules from `_internal/context`.

## 2. Vite Dev Pre-Bundling & Multi-Subpath Context Safety (`P255-FND-005`)
### Why `optimizeDeps.exclude` on Raw `.cjs` Fails
In Vite development mode, dependencies imported directly into browser ES module graphs must be converted to ESM by esbuild (`optimizeDeps`). Advising consumers to put raw `.cjs` modules (`_internal/context.cjs`) into `optimizeDeps.exclude` causes Vite to serve raw CommonJS (`require`, `exports`, `module`) straight to the browser, breaking runtime execution! Conversely, if `@evra-ui/react` root is pre-bundled separately from a deep subpath `@evra-ui/react/button`, Vite can generate separate esbuild dependency chunks unless the entry points share one pre-bundled optimization graph.

### Reconciled Vite Guidance (`TEST_PENDING` — `SMK-06`)
* **Never exclude raw `.cjs` internals from `optimizeDeps`.**
* **Cohesive Subpath Pre-Bundling:** Consumer Vite dev apps using multiple `@evra-ui/react` subpaths pre-bundle EVRA entry points together (`optimizeDeps.include: ['@evra-ui/react', '@evra-ui/react/button', ...]` where dynamically imported or non-root subpaths appear) alongside `resolve.dedupe: ['@evra-ui/react', '@evra-ui/headless-web', 'react', 'react-dom']`.
* **Verification Gate (`SMK-06` `TEST_PENDING`):** Packed `.tgz` Vite dev-server + production-build fixtures MUST test both root (`@evra-ui/react`) and subpath (`@evra-ui/react/button`, `@evra-ui/react/dialog`) sharing one `ThemeProvider` Context before any browser runtime guarantee is claimed.

## 3. Bounded Scope Reminder (`Decision B`)
* Physical duplicate installs (`node_modules`), un-deduped workspace symlinks, and multi-version packages (`1.x` + `2.x`) do **not** magically merge Context (`EVRA-DOC-054`, `ADR-009` Invariants `5–7`).
* **Strict-ESM Edge Runtimes (`Cloudflare Workers`, `Next Edge` without Node compat, Deno/ESM isolates):** Incompatible with `_internal/context.cjs`; classified strictly **`UNVERIFIED`** (`SMK-12`, `Decision B`).
