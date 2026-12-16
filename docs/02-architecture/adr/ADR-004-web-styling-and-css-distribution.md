# EVRA-ADR-004 — Web Styling and CSS Distribution Strategy

| Field | Value |
|---|---|
| **ADR Identifier** | `EVRA-ADR-004` |
| **Title** | Web CSS Modules Compilation (`Rollup + PostCSS`), `--evra-*` Scoping, `@layer evra` & CSS Distribution |
| **Status** | `ACCEPTED` |
| **Date** | `2026-12-16` |
| **Version** | `1.1.0` *(Phase 02.2 Refinement)* |

---

## 1. Context
`EVRA-DOC-005` (`CON-003`) mandates CSS Modules + CSS Variables for Web with zero runtime CSS-in-JS. `EVRA-DOC-006` (`Q-014`) deferred how CSS Modules and `--evra-*` custom-property stylesheets are compiled and consumed across React SPAs, Next.js App/Pages Routers, and Tailwind/consumer CSS setups. Phase 02.1 audit (`FND-001`, `COR-001`) identified a conflict between `tsup`/esbuild CSS bundling and reliable unified `dist/styles.css` + per-component CSS extraction + RSC `"use client"` separation.

## 2. Problem Statement
How should `@evra-ui/tokens` and `@evra-ui/react` compile, scope, deduplicate, and distribute CSS styles so consumers experience deterministic cascade order (`@layer evra`), SSR hydration parity, granular or unified CSS imports, zero duplicate rules, and clean consumer overrides (`TSR-011`)?

## 3. Decision Drivers
* Enforce zero runtime style injection (`NFR-001`, `CON-003`).
* Emit **both** unified deduplicated `dist/styles.css` AND per-component CSS files cleanly via Rollup + PostCSS (`COR-001` / `FND-001`).
* Ensure SSR Next.js compatibility without forcing consumers to transpile CSS Modules inside `node_modules` (`PLR-002`, `TSR-008`).
* Avoid specificity battles (`!important`) when consumer `className` rules override component defaults (`TSR-011`).
* Replace `SRC-002`'s `--ez-*` custom-property names cleanly (`TSR-007`).

## 4. Considered Options
* **Option A — Require Consumer Bundlers to Compile Raw `.module.css` Inside `node_modules`:** Breaks Vite/Next/Rollup defaults where `node_modules` excludes CSS Module loader rules or generates mismatched hashed class names.
* **Option B — Precompile CSS Modules via `Rollup + PostCSS` (`postcss-modules` + `lightningcss`) + Emit Deduplicated `dist/styles.css` (+ Per-Component `.css`, `tokens.css`, Optional `reset.css`) Inside `@layer evra`:** Build pipeline compiles `.module.css` into deterministic scoped class tokens in JS alongside both `@evra-ui/react/styles.css` (comprising tokens + component CSS in deterministic cascade order) and per-component subpaths (`@evra-ui/react/<comp>.css`), wrapping library defaults cleanly inside `@layer evra`.

## 5. Accepted Decision *(Maintainer Approved — `Ezhil`, `2026-12-16`)*
**Accepted Decision: Option B — Precompile Web CSS Modules via Rollup + PostCSS (`postcss-modules` + `lightningcss`) inside `@layer evra`, emitting unified deduplicated `styles.css`, component-level CSS subpaths, `tokens.css`, and opt-in `reset.css`. CSS deduplication and import behavior MUST be verified downstream (`DVG-005`).**

## 6. Rationale
Precompiling CSS Modules through Rollup + PostCSS removes fragile consumer bundler coupling (`TSR-008`), solves `tsup`/esbuild CSS fragmentation cleanly (`FND-001`), preserves unlayered consumer CSS / Tailwind priority via `@layer evra` (`TSR-011`), and works out-of-the-box with a single CSS import in Next.js App Router RootLayout or granular per-component imports (`PLR-002`, `PLR-006`).

## 7. Advantages
* Universal bundler compatibility (Next.js App/Pages Router, Vite, Webpack, Remix).
* Supports both all-in-one (`@evra-ui/react/styles.css`) and granular per-component (`@evra-ui/react/button.css`) consumption with zero duplicate base CSS.
* Deterministic cascade override precedence via `@layer evra` (no `!important` needed by consumers).
* Clean opt-in `reset.css` policy prevents global stylesheet pollution.

## 8. Disadvantages
* Consumers must import `@evra-ui/react/styles.css` (or per-component `.css`) cleanly once at entry, documented in `DXR-014`.
* Target gzipped CSS KB budget (`NFR-016`) remains `TARGET_PENDING` until baseline build calibration (`DEC-P1-002`).

## 9. Consequences
* `@evra-ui/react` package `"exports"` MUST expose `"./styles.css"`, `"./<component>.css"`, `"./tokens.css"`, and `"./reset.css"`.
* Custom properties use strictly `--evra-*` naming (`TSR-007`), with Layer 3 overrides owned inside `@evra-ui/react` (`EVRA-ADR-006`).

## 10. Alternatives Rejected
* **Option A (Raw uncompiled `.module.css` in `node_modules`):** Fragile across heterogeneous Next.js/Vite/bundler setups.
* *(`tsup`-only CSS bundling is rejected per `COR-001` / `EVRA-ADR-009`.)*

## 11. Related Requirements
* **Directly Addressed:** `FR-031` (`APPROVED`), `TSR-007` (`APPROVED`), `TSR-008` (`APPROVED`), `TSR-011` (`APPROVED`), `NFR-001` (`APPROVED`).
* **Supporting:** `FR-033` (`APPROVED`), `TSR-010` (`APPROVED`), `PLR-002` (`APPROVED`), `PLR-003` (`APPROVED`), `A11Y-005` (`APPROVED`), `A11Y-010` (`APPROVED`).
* **Related:** `NFR-016` (`TARGET_PENDING`), `A11Y-011` (`PROPOSED`), `DXR-014` (`APPROVED`).

## 12. Related Open Questions
* `Q-014` (Web CSS & token CSS distribution mechanism).

## 13. Related Architecture Documents
* [09-WEB-PLATFORM-ARCHITECTURE.md](../09-WEB-PLATFORM-ARCHITECTURE.md) (`EVRA-DOC-045`)
* [13-STYLING-ARCHITECTURE.md](../13-STYLING-ARCHITECTURE.md) (`EVRA-DOC-049`)
* [18-BUILD-AND-DISTRIBUTION-ARCHITECTURE.md](../18-BUILD-AND-DISTRIBUTION-ARCHITECTURE.md) (`EVRA-DOC-054`)

## 14. Validation Criteria
* Post-build CSS check confirms `dist/styles.css` contains zero duplicate selector blocks, valid `@layer evra` wrapping, and matches emitted JS CSS-Module class hashes.
* Next.js SSR + Vite smoke builds render styled components with zero runtime CSS-in-JS `<style>` injection.

## 15. Review History
* `2026-12-16` — `1.0.0` (`PROPOSED`): Initial Phase 02 Web CSS distribution ADR addressing `Q-014`.
* `2026-12-16` — `1.1.0` (`PROPOSED`): Aligned with Rollup + PostCSS pipeline (`COR-001` / `FND-001`), clarified `NFR-016` `TARGET_PENDING` status, and standardized 20-element ADR template (`COR-007`).
* `2026-12-16` — `1.1.0` (`ACCEPTED`): Explicitly **`ACCEPTED`** by Maintainer (`Ezhil`, Phase 02.3 ruling), with mandatory downstream verification of CSS deduplication and import behavior (`DVG-005`).

## 16. Supersession Information
* Supersedes `SRC-002`'s `--ez-*` CSS prefix. Status: `ACCEPTED` (`2026-12-16` — `Ezhil`).
