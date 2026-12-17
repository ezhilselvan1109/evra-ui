# Phase 02.5.7 ADR-009 Maintainer Review (`v1.5.0`)

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-108` |
| **Title** | Phase 02.5.7 ADR-009 Maintainer Review (`v1.5.0`) |
| **Version** | `1.0.0` |
| **Status** | `IN_REVIEW` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Software Architect & Maintainer Review Auditor |
| **Reviewer** | Maintainer (`Ezhil` — Awaiting Formal Decision) |
| **Purpose** | Independently audit [ADR-009](../adr/ADR-009-build-distribution-esm-cjs-and-package-exports.md) (`v1.5.0`, `PROPOSED`) across format-native declarations + `_shared/*.types.d.cts`, dynamic Rollup `preserveModules` Context externalization, Vite multi-subpath pre-bundling, Web-first `@evra-ui/icons` exports, RSC boundaries, Metro fallbacks, and `Strict-ESM Edge: UNVERIFIED`. |
| **Scope** | `EVRA-ADR-009` `v1.5.0`, Brief `09` in [37-ADR-MAINTAINER-DECISION-REGISTER.md](../37-ADR-MAINTAINER-DECISION-REGISTER.md), and [06-](../06-PACKAGE-ARCHITECTURE.md), [07-](../07-PACKAGE-DEPENDENCY-AND-BOUNDARY-RULES.md), [09-](../09-WEB-PLATFORM-ARCHITECTURE.md), [10-](../10-NATIVE-PLATFORM-ARCHITECTURE.md), [18-](../18-BUILD-AND-DISTRIBUTION-ARCHITECTURE.md), [56-](../phase-02-5-4/56-PHASE-02-5-4-PACKAGE-AND-COMPATIBILITY-RECONCILIATION.md), [64-](../phase-02-5-6/64-PHASE-02-5-6-TS-DECLARATION-AND-RESOLUTION-REPORT.md), [65-](../phase-02-5-6/65-PHASE-02-5-6-ROLLUP-VITE-CONTEXT-RECONCILIATION.md). |
| **Source References** | Live repo commit `01d47952f1a512754420d008b651ec6e486ec2c5`; official TypeScript `nodenext` specification (`typescriptlang.org`), Rollup `makeAbsoluteExternalsRelative` & `preserveModules` docs, Vite `optimizeDeps`, Metro docs (`metrobundler.dev`). |
| **Related ADRs** | `EVRA-ADR-009` (`v1.5.0`, `PROPOSED`), `EVRA-ADR-002` (`v1.4.1`, `PROPOSED`), `EVRA-ADR-004` (`ACCEPTED`), `EVRA-ADR-005` (`v1.5.0`, `PROPOSED`), `EVRA-ADR-011` (`v1.5.0`, `PROPOSED`). |
| **Related Documents** | [69-PHASE-02-5-7-OVERVIEW.md](./69-PHASE-02-5-7-OVERVIEW.md), [74-PHASE-02-5-7-CROSS-ADR-CONSISTENCY-REPORT.md](./74-PHASE-02-5-7-CROSS-ADR-CONSISTENCY-REPORT.md), [75-PHASE-02-5-7-FINDINGS-AND-DECISION-RECOMMENDATIONS.md](./75-PHASE-02-5-7-FINDINGS-AND-DECISION-RECOMMENDATIONS.md). |
| **Related Requirements** | `FR-005`, `FR-037`–`039`, `FR-046`–`048`, `TSR-008`, `NFR-012`, `NFR-015`–`017` (`TARGET_PENDING`), `NFR-018`, `NFR-025`, `PLR-005`, `PLR-012`, `PLR-015`, `PLR-017`, `DXR-002`–`004`, `RCR-007`–`008`. |
| **Decisions and Unresolved Assumptions** | `SMK-01`–`11` remain **`TEST_PENDING`**; **`Strict-ESM Edge`** remains strictly **`UNVERIFIED`** (`Decision B`, `SMK-12`). |
| **Traceability** | `Q-004`, `Q-010`, `Q-013`, `Q-014`, `Q-016` -> `EVRA-ADR-009` `v1.5.0` -> `P257-FND-003` -> **`ACCEPT`** recommendation with packed `.tgz` smoke gates. |
| **Review Requirements** | Record explicit Maintainer (`Ezhil`) decision (`ACCEPT` / `REVISE` / `REJECT`) in [37-ADR-MAINTAINER-DECISION-REGISTER.md](../37-ADR-MAINTAINER-DECISION-REGISTER.md). |

---

## 1. Critical Technical Assessment (`EVRA-ADR-009` `v1.5.0`)

| Review Dimension | Assessment Result | Verification Notes |
|---|---|---|
| **TypeScript `NodeNext` Declarations** | `COHERENT` | Eliminates broken cross-format `export * from './<entry>.js'` (`TS1479`). Mandates format-native `.d.mts` (`"import"`) and `.d.cts` (`"require"`) emits referencing non-exported neutral `./dist/types/_shared/<pkg>.types.d.cts` contracts via `import type` / `export type`, preserving single-definition `unique symbol` & nominal brands (`SMK-02` `attw` & `SMK-03` `skipLibCheck: false` strictly `TEST_PENDING`; `P255-FND-004` resolved). |
| **Dynamic Rollup Externalization** | `COHERENT` | Retains `Rollup + PostCSS + tsc`, drops hardcoded `../../cjs/_internal/context.cjs` depth under `preserveModules: true`, mandates `makeAbsoluteExternalsRelative: true` + dynamic per-chunk `path.relative` computation to `dist/cjs/_internal/context.cjs` alongside `"use client"` preservation (`P255-FND-005` resolved). |
| **Vite Dev Subpath Pre-Bundling** | `COHERENT` | Explicitly rejects unsafe `optimizeDeps.exclude` on raw `.cjs` internals (which breaks native browser ESM); directs cohesive `optimizeDeps.include` + `resolve.dedupe` across root and subpath imports, gated by packed `.tgz` `SMK-06` fixtures (`P255-FND-005` resolved). |
| **`@evra-ui/icons` & Metro Exports** | `COHERENT` | Orders root `"."` Web-first (`"browser"` -> `"react-native"` -> `"import"` -> `"require"` -> `"default"`) + explicit `"./native"`, preserving `0` runtime Foundation deps (`P255-FND-006`/`010`) and Metro `resolverMainFields` caveats (`SMK-10`/`11` `TEST_PENDING`). |
| **Context Bounds & `Strict-ESM Edge`** | `STRICTLY_BOUNDED` | Enumerates all `10` runtime environments & `8` invariants honestly (acknowledging physical duplicate installs, un-deduped symlinks, and multi-version `1.x`+`2.x` stay unshared); preserves **`Strict-ESM Edge: UNVERIFIED`** (`Decision B`, `SMK-12`). |
| **Next.js RSC / `./server` Contract** | `COHERENT` | AST-verified hookless `@evra-ui/react/server` (hosting `getRootThemeProps` / `getThemeInitScript`) cleanly separated from `"use client"` entries (`SMK-07`/`08` `TEST_PENDING`). |

## 2. Findings Recorded

### Finding `P257-FND-003`
* **Finding ID:** `P257-FND-003`
* **Affected ADR & Section:** `EVRA-ADR-009` `v1.5.0`, Sec. 4.2 (`Exports` table) & [64-](../phase-02-5-6/64-PHASE-02-5-6-TS-DECLARATION-AND-RESOLUTION-REPORT.md) Sec. 1 (`L35–36`)
* **Severity:** **`LOW`** *(Non-blocking Phase 05 tooling implementation precision note)*
* **Exact Evidence:** `EVRA-DOC-100` (`64-`, `L35–36`) summarizes `"Both ./dist/types/esm/*.d.mts and ./dist/types/cjs/*.d.cts use import type / export type referencing '../_shared/<pkg>.types.cjs'"`, while `ADR-009` (`L36`) defines multi-depth subpaths (`./<comp>`) and `preserveModules: true`.
* **Technical Explanation:** Just as Rollup JS chunks under `preserveModules: true` vary in depth (`dist/esm/index.mjs` vs `dist/esm/button/index.mjs`), subpath declaration files under `./dist/types/esm/<subpath>/index.d.mts` reside two (or more) directories below `dist/types/`, requiring per-file depth-relative specifiers (`../../_shared/<pkg>.types.cjs`) rather than a fixed single `../_shared/` hop. In addition, Phase 05 `tooling/` must ensure `.d.mts` relative runtime re-exports use `.mjs` specifiers and `.d.cts` use `.cjs` specifiers cleanly under `nodenext`.
* **Impact on EVRA UI:** Zero contradiction inside `ADR-009` `v1.5.0`; serves as a precise checklist item when authoring Phase 05 `tooling/` TypeScript declaration pipelines tested by `SMK-02`/`03`.
* **Required Correction:** None blocking for Phase 02 acceptance. Enforce per-file `path.relative` specifier computation to `_shared/<pkg>.types.cjs` during Phase 05 declaration emit and verify via `attw` (`SMK-02`) and mixed `.mjs`+`.cjs` strict `tsc` (`SMK-03`).
* **Implementation Testing Necessary:** **Yes (`TEST_PENDING`)** — `SMK-01`–`11` from packed `.tgz` (`attw` `node16`/`esmOnly`/`bundler`, mixed `.mjs`+`.cjs` `unique symbol` identity with `skipLibCheck: false`, Vite subpath dev/build, Next App/Pages, Metro `packageExports: false`/`true`); `SMK-12` stays `UNVERIFIED`.
* **Recommended Maintainer Decision:** **`ACCEPT` `EVRA-ADR-009` (`v1.5.0`)**.

## 3. Formal Maintainer Recommendation
* **Recommendation:** **`ACCEPT`** (`EVRA-ADR-009` `v1.5.0`), subject to keeping **`Strict-ESM Edge = UNVERIFIED`** (`Decision B`, `SMK-12`) and enforcing packed `.tgz` smoke checks `SMK-01`–`11` (`attw`, mixed `nodenext` nominal check, Vite multi-subpath Context, Next App/Pages, CSS deduplication, Metro) prior to runtime support claims.
