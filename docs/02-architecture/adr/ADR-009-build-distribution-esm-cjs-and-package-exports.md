# EVRA-ADR-009 — Build Pipeline, Dual ESM/CJS Distribution & Public Package Exports

| Field | Value |
|---|---|
| **ADR Identifier** | `EVRA-ADR-009` |
| **Title** | Hybrid `Rollup + PostCSS + tsc` Pipeline, Dual ESM/CJS, RSC Entry Split, Context Singleton Guard & Metro Fallback Exports |
| **Status** | `PROPOSED` |
| **Date** | `2026-12-16` |
| **Version** | `1.1.0` *(Phase 02.2 Refinement)* |

---

## 1. Context
`EVRA-DOC-005` established TypeScript source with compiled JS + `.d.ts` support for both TS and plain JS consumers. `SRC-002` (`L458`, `L510`, `L517`) suggested Vite/Rollup and ESM-only. Phase 02.1 audit revealed three critical build/distribution gaps (`FND-001`, `FND-002`, `FND-008`):
1. `tsup`/esbuild CSS bundling conflicts with simultaneous generation of deduplicated `dist/styles.css`, per-component CSS files, and preserved `"use client"` banners (`COR-001`).
2. Relying solely on `package.json` `"exports"` fails default Metro configurations in Expo SDK 51 (`RN 0.74`) and SDK 52 (`RN 0.76`) where `unstable_enablePackageExports` defaults to `false` (`COR-002`).
3. Dual ESM + CJS output without explicit RSC server/client split and React Context singleton isolation risks `createContext()` split-brain bugs and accidental `"use client"` leakage (`COR-008`).

## 2. Problem Statement
What exact build toolchain, module formats, `package.json` export + fallback fields, RSC boundary strategy, and Context singleton protection should EVRA UI adopt across all `@evra-ui/*` packages?

## 3. Decision Drivers
* Support plain JavaScript and strict TypeScript (`skipLibCheck: false`) consumers (`NFR-012`, `NFR-025`).
* Emit **both** deduplicated `dist/styles.css` and per-component CSS files cleanly without `tsup` CSS limitations (`COR-001` / `FND-001`).
* Guarantee Metro compatibility on RN `0.74`/`0.76` (Expo `51`/`52` defaults) alongside modern ESM bundlers (`COR-002` / `FND-002`, `PLR-012`).
* Prevent ESM/CJS Dual-Package React Context split bugs (`COR-008` / `FND-008`) and preserve `"use client"` vs. server-safe `@evra-ui/react/server` boundaries (`FR-037`, `PLR-005`).
* Enforce internal encapsulation (`FR-005`, `DXR-002`) and tree-shaking (`FR-048`, `NFR-017`–`018`).

## 4. Considered Options
1. **Module Format & Dual-Package Guard (`Q-013`, `COR-008`):**
   * *Option 1A — ESM-Only (`SRC-002` L517):* Breaks CommonJS Node/Jest setups and older Metro configs.
   * *Option 1B — Dual ESM (`.mjs`/`.d.mts`) + CJS (`.cjs`/`.d.cts`) + React Context Singleton Guard:* Serves Vite, Next.js, Metro, Jest, and Node tools cleanly while protecting `ThemeContext` against ESM/CJS duplication (`Symbol.for` / shared state module isolation + `attw`/`pnpm pack` interop smoke checks).
2. **Build Tooling (`Q-016`, `COR-001`):**
   * *Option 2A — Raw `tsc` Only:* Lacks CSS Modules / `styles.css` bundling.
   * *Option 2B — `tsup` (esbuild) Alone:* Struggles to emit unified deduplicated `@layer evra` `styles.css`, per-component CSS files, and preserved per-entry `"use client"` chunks simultaneously.
   * *Option 2C — Hybrid `Rollup + PostCSS (postcss-modules + lightningcss) + tsc --emitDeclarationOnly` (`PROPOSED` Recommendation):* Emits unbundled/split ESM+CJS chunks with preserved `"use client"` banners, compiles both `styles.css` and per-component `.css`, and preserves exact `tsc` declarations (`NFR-025`).
3. **Exports, Metro Fallbacks & RSC Entry Split (`Q-010`, `COR-002`, `COR-008`):**
   * *Option 3A — `"exports"` Only Without Legacy Fields:* Fails Expo SDK 51/52 (`RN 0.74`/`0.76`) Metro defaults (`unstable_enablePackageExports: false`, verified `2026-12-16` at `https://docs.expo.dev` & `https://reactnative.dev`).
   * *Option 3B — Strict `"exports"` (`"."`, `"./server"`, `"./<comp>"`, `"./headless"`, `"./styles.css"`, `"./tokens.css"`, `"./reset.css"`) + Top-Level Legacy Fallback Fields (`"main"`, `"module"`, `"types"`, `"react-native"`) + `"sideEffects": ["*.css"]` (`PROPOSED` Recommendation).*

## 5. Proposed Decision *(Awaiting Maintainer Ruling)*
**Proposed Recommendation: Option 1B (Dual ESM + CJS with React Context guard), Option 2C (Hybrid Rollup + PostCSS + `tsc`), and Option 3B (Strict `"exports"` + RSC `./server` split + Metro legacy fallback fields).**

*(Supersedes `SRC-002`'s ESM-only guidance cleanly upon Maintainer approval; `NFR-015`, `NFR-016`, and `NFR-017` numeric budgets remain `TARGET_PENDING` per `DEC-P1-002`.)*

## 6. Rationale
Hybrid Rollup + PostCSS + `tsc` resolves `FND-001` cleanly by separating JS chunking (with verbatim `"use client"` banners and `@evra-ui/react/server` purity) from deterministic CSS extraction (`styles.css` + `<comp>.css`) and compiler-accurate `.d.ts` emission. Adding top-level `"main"`/`"module"`/`"types"`/`"react-native"` alongside `"exports"` fixes RN `0.74`/`0.76` Metro resolution (`FND-002`), while isolating Context singletons prevents mixed-format Context bugs (`FND-008`).

## 7. Advantages
* Eliminates `tsup` CSS/RSC bundling contradictions cleanly (`FND-001`).
* Guaranteed compatibility across Expo `51`/`52` Metro defaults, Next.js `14`/`15` App/Pages Router RSC, Vite, Jest, and plain `.js` consumers (`FND-002`, `FND-008`).
* Strict `tsc --emitDeclarationOnly` (`skipLibCheck: false`) fidelity (`NFR-025`).
* Supports both unified `styles.css` and per-component CSS tree-shaking.

## 8. Disadvantages
* Custom Rollup + PostCSS configuration is slightly more verbose to maintain in `tooling/` than zero-config `tsup`.
* Publishing both `.mjs` and `.cjs` increases unpacked `node_modules` footprint (runtime consumer bundles still tree-shake cleanly via ESM + `"sideEffects": ["*.css"]`).

## 9. Consequences
* Shared Rollup + PostCSS build presets live in workspace-private `tooling/` orchestrated by Turborepo (`EVRA-DOC-041`).
* CI release gates (`RCR-007`, `DTR-013`) must execute `attw` export validation, dual-format `ThemeContext` interop tests, and `pnpm pack` smoke tests across Next.js App Router, Expo Metro, TS, and plain JS consumers.

## 10. Alternatives Rejected
* **Option 1A (ESM-only):** Elevated Metro/Jest/CJS breakage risk (`PLR-012`, `PLR-015`).
* **Option 2A (`tsc` alone) & Option 2B (`tsup` alone):** Fail CSS Module extraction (`styles.css` + `<comp>.css`) and multi-entry `"use client"` requirements (`FND-001`).
* **Option 3A (`"exports"` without legacy fields):** Breaks RN `0.74`/`0.76` Metro defaults (`FND-002`).

## 11. Related Requirements
* **Directly Addressed:** `FR-005` (`APPROVED`), `FR-037` (`APPROVED`), `FR-039` (`APPROVED`), `FR-048` (`APPROVED`), `TSR-008` (`APPROVED`), `PLR-005` (`APPROVED`), `PLR-012` (`APPROVED`), `PLR-015` (`APPROVED`), `DXR-002` (`APPROVED`).
* **Supporting:** `FR-038` (`APPROVED`), `FR-046` (`APPROVED`), `FR-047` (`APPROVED`), `NFR-012` (`APPROVED`), `NFR-018` (`APPROVED`), `NFR-025` (`APPROVED`), `PLR-017` (`APPROVED`), `DXR-003`–`004` (`APPROVED`), `RCR-007` (`APPROVED`).
* **Related (`TARGET_PENDING` per `DEC-P1-002`):** `NFR-015` (`TARGET_PENDING`), `NFR-016` (`TARGET_PENDING`), `NFR-017` (`TARGET_PENDING`).

## 12. Related Open Questions
* `Q-004` (Package export topology), `Q-010` (Root vs. subpath export granularity), `Q-013` (Dual ESM/CJS vs. ESM-only), `Q-014` (CSS bundle distribution), `Q-016` (Build toolchain).

## 13. Related Architecture Documents
* [05-MONOREPO-AND-TOOLING-ARCHITECTURE.md](../05-MONOREPO-AND-TOOLING-ARCHITECTURE.md) (`EVRA-DOC-041`)
* [06-PACKAGE-ARCHITECTURE.md](../06-PACKAGE-ARCHITECTURE.md) (`EVRA-DOC-042`)
* [07-PACKAGE-DEPENDENCY-AND-BOUNDARY-RULES.md](../07-PACKAGE-DEPENDENCY-AND-BOUNDARY-RULES.md) (`EVRA-DOC-043`)
* [09-WEB-PLATFORM-ARCHITECTURE.md](../09-WEB-PLATFORM-ARCHITECTURE.md) (`EVRA-DOC-045`)
* [10-NATIVE-PLATFORM-ARCHITECTURE.md](../10-NATIVE-PLATFORM-ARCHITECTURE.md) (`EVRA-DOC-046`)
* [13-STYLING-ARCHITECTURE.md](../13-STYLING-ARCHITECTURE.md) (`EVRA-DOC-049`)
* [18-BUILD-AND-DISTRIBUTION-ARCHITECTURE.md](../18-BUILD-AND-DISTRIBUTION-ARCHITECTURE.md) (`EVRA-DOC-054`)

## 14. Validation Criteria
* Pre-publish CI (`pnpm pack` + `@arethetypeswrong/cli` + smoke apps) passes on Next.js RSC (`@evra-ui/react/server` vs. client), Expo SDK `51`/`52` Metro defaults, mixed ESM/CJS `ThemeContext`, and plain `.js` + strict `skipLibCheck: false` TS consumers.

## 15. Review History
* `2026-12-16` — `1.0.0` (`PROPOSED`): Initial Phase 02 build/distribution ADR.
* `2026-12-16` — `1.1.0` (`PROPOSED`): Standardized Hybrid `Rollup + PostCSS + tsc` (`COR-001`), added Metro legacy fallbacks (`COR-002` with `2026-12-16` verified Expo/RN refs), added RSC `./server` entry + Context singleton guard (`COR-008`), corrected `NFR-015`–`017` status, and standardized 20-element ADR template (`COR-007`).

## 16. Supersession Information
* Supersedes `SRC-002` `L517` (ESM-only) upon Maintainer approval. Remains `PROPOSED`.
