# EVRA-ADR-009 — Build Pipeline, Dual ESM/CJS Distribution & Public Package Exports

| Field | Value |
|---|---|
| **ADR Identifier** | `EVRA-ADR-009` |
| **Title** | `tsup`/Rollup + `tsc` Build Pipeline, Dual ESM + CJS Output & Conditional Package Exports |
| **Status** | `PROPOSED` |
| **Date** | `2026-12-16` |
| **Related Requirements** | `FR-005`, `FR-037`–`039`, `FR-046`–`048`, `NFR-012`, `NFR-015` (`PROPOSED`), `NFR-017`–`018`, `NFR-025`, `PLR-005`, `PLR-012`, `PLR-015`, `PLR-017`, `DXR-002`–`004`, `RCR-007` |
| **Related Open Questions** | `Q-004`, `Q-010`, `Q-013`, `Q-016` |
| **Related Architecture Documents** | [05-MONOREPO-AND-TOOLING-ARCHITECTURE.md](../05-MONOREPO-AND-TOOLING-ARCHITECTURE.md), [06-PACKAGE-ARCHITECTURE.md](../06-PACKAGE-ARCHITECTURE.md), [18-BUILD-AND-DISTRIBUTION-ARCHITECTURE.md](../18-BUILD-AND-DISTRIBUTION-ARCHITECTURE.md) |

---

## 1. Context
`EVRA-DOC-005` established TypeScript source with compiled JS + `.d.ts` support for both TS and plain JS consumers. `SRC-002` (`L458`, `L510`, `L517`) suggested Vite/Rollup and `"For the first version, ESM is sufficient"`. Phase 00 logged `Q-004`, `Q-010`, `Q-013`, and `Q-016` to evaluate exports, dual ESM/CJS vs. ESM-only, and build tools across React, Next.js RSC, and React Native Metro.

## 2. Problem Statement
What module format(s), `"exports"` granularity, and build/transpilation tools should EVRA UI adopt across all `@evra-ui/*` packages to maximize tree-shaking, Next.js App Router `"use client"` integrity, `.d.ts` fidelity, and Metro bundler compatibility?

## 3. Decision Drivers
* Support plain JavaScript and strict TypeScript (`skipLibCheck: false`) consumers (`NFR-012`, `NFR-025`).
* Guarantee Metro bundler resolution (`PLR-012`) alongside modern ESM bundlers (Next.js, Vite) (`PLR-002`).
* Prevent deep private imports (`FR-005`, `DXR-002`) while enabling per-component/token tree-shaking (`FR-048`, `NFR-017`–`018`).
* Preserve `"use client"` banners accurately across split exports (`PLR-005`).

## 4. Considered Options
1. **Module Format (`Q-013`):**
   * *Option 1A — ESM-Only (`SRC-002` L517):* Risks CommonJS tooling incompatibilities in Jest/Metro setups and older Node CJS consumers.
   * *Option 1B — Dual ESM (`.mjs` / `.d.mts`) + CJS (`.cjs` / `.d.cts`):* Satisfies Vite, Next.js RSC/Webpack, Metro, Jest, and Node tools reliably.
2. **Build Tooling (`Q-016`):**
   * *Option 2A — Raw `tsc` Only:* Cannot compile/deduplicate CSS Modules (`ADR-004`) or dual-format bundles cleanly.
   * *Option 2B — `tsup` (esbuild) or `Rollup`/`Vite` Library Mode + `tsc --emitDeclarationOnly`:* Combines fast multi-format bundling, CSS Module / PostCSS integration, unbundled `preserveModules` chunking for `"use client"` directives, and compiler-accurate `.d.ts` files (`NFR-025`).
3. **Export Strategy (`Q-010`):**
   * *Option 3A — Single Root Barrel `"."` Only:* Works when tree-shaking holds, but forces `"use client"` risk onto static helpers if bundled monolithically.
   * *Option 3B — Root Barrel `"."` + Granular Subpath Exports (`"./<entry>"`, `"./styles.css"`, `"./tokens.css"`) + `"sideEffects": ["*.css"]` + Platform Conditions (`"react-native"` / `"default"` on `@evra-ui/icons`).*

## 5. Decision *(Proposed — Awaiting Maintainer Ruling)*
**Proposed Recommendation: Option 1B (Dual ESM + CJS), Option 2B (`tsup`/Rollup + `tsc` `.d.ts`), and Option 3B (Strict `"exports"` with Root + Subpath Entries + CSS Subpaths).**

*(Supersedes `SRC-002`'s ESM-only proposal cleanly under `Q-004` / `CONF-005` once accepted.)*

## 6. Rationale
Dual ESM + CJS with explicit `"types"`, `"import"`, and `"require"` conditional exports guarantees `attw` (`@arethetypeswrong/cli`) compliance across every consumer bundler (`Next.js`, `Vite`, `Metro`, Node CJS/ESM), while preserving `"use client"` directives and CSS isolation without inflating bundle payloads.

## 7. Advantages & Disadvantages
* **Advantages:** Seamless Metro + Jest + Next.js + Vite support; exact `tsc` `.d.ts` declarations (`skipLibCheck: false`); dead-code tree-shaking (`"sideEffects": ["*.css"]`); internal modules strictly hidden (`FR-005`).
* **Disadvantages:** Slightly larger published package size containing both `.mjs` and `.cjs` artifacts (mitigated cleanly by bundler tree-shaking; consumer bundle ceilings tracked via `DEC-P1-002` `TARGET_PENDING`).

## 8. Consequences
* CI release gates (`RCR-007`, `DTR-013`) must run tarball export verification (`attw`) and packed smoke builds on Next.js, Expo Metro, TS, and plain JS consumers.

## 9. Alternatives Rejected
* **Option 1A (ESM-only):** Elevated breakage risk on React Native Metro / Jest (`PLR-012`, `PLR-015`).
* **Option 2A (`tsc` alone):** Lacks CSS Module & asset distribution bundling.
* **Option 3A (Root barrel alone):** Conflicts with granular CSS exports and Next.js server/client separation.

## 10. Review / Supersession History
* `2026-12-16` — `1.0.0` (`PROPOSED`): Phase 02 build/distribution ADR resolving `Q-004`, `Q-010`, `Q-013`, and `Q-016`.
