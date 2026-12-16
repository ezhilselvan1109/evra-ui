# EVRA-ADR-010 — Testing, Documentation & CI Verification Architecture

| Field | Value |
|---|---|
| **ADR Identifier** | `EVRA-ADR-010` |
| **Title** | Multi-Layer Verification Stack (`Vitest`, Testing Library, `RNTL`, `axe-core`, `Playwright`), Docs Portal & CI Pipeline |
| **Status** | `PROPOSED` |
| **Date** | `2026-12-16` |
| **Related Requirements** | `FR-044`, `FR-047`, `NFR-009`, `NFR-019`–`020`, `NFR-023`–`028`, `DXR-006`–`007`, `DXR-011`–`012`, `DTR-001`–`014`, `RCR-009` |
| **Related Open Questions** | `Q-004`, `Q-006`, `Q-017` |
| **Related Architecture Documents** | [19-TESTING-ARCHITECTURE.md](../19-TESTING-ARCHITECTURE.md), [20-DOCUMENTATION-ARCHITECTURE.md](../20-DOCUMENTATION-ARCHITECTURE.md), [05-MONOREPO-AND-TOOLING-ARCHITECTURE.md](../05-MONOREPO-AND-TOOLING-ARCHITECTURE.md) |

---

## 1. Context
`SRC-002` (`L511–513`) proposed `Vitest`, `Storybook`, and `Playwright` for web testing/docs. `EVRA-DOC-006` deferred CI implementation (`Q-006`) and cross-platform Web + Native test framework selection (`Q-017`) to Phase 02/06, while `DEC-P1-002` (`APPROVED`) requires a 4-step baseline PR process before enforcing numeric coverage thresholds (`NFR-027`, `DTR-009`).

## 2. Problem Statement
Which testing frameworks, accessibility runners, documentation showcase architecture, and CI pipeline stages satisfy EVRA UI's Web, Native, pure Node, and documentation-parity requirements without premature benchmark fabrication or unnecessary tooling sprawl?

## 3. Decision Drivers
* Execute pure shared unit tests in Node with zero DOM/RN simulation (`NFR-027`).
* Test React Web (`@evra-ui/react`) and React Native (`@evra-ui/native`) natively using idiomatic harnesses (`NFR-028`, `DTR-010`).
* Verify `WCAG 2.2 Level AA` (`DEC-P1-001`, `DTR-011`) and Next.js/Expo bundle builds (`DTR-013`).
* Sync documentation API prop tables and runnable examples with TS types (`NFR-024`, `DTR-002`–`003`).

## 4. Considered Options
* **Option A — Jest Everywhere Including Pure Node & Web:** Slower ESM/TS setup for shared/web Vite/Next stacks than Vitest, though Jest remains standard for React Native Metro presets.
* **Option B — Unified Purpose-Fit Verification & Docs Stack (`PROPOSED`):**
  * **Shared Node & Web Unit/Component/Type Tests:** `Vitest` (Node env for `tokens`/`theme`/`core`; `jsdom` + `@testing-library/react` + `vitest-axe` for Web; `expectTypeOf` / `tsc --noEmit` with `skipLibCheck: false`).
  * **Native Component Tests:** `Jest` (`jest-expo` / React Native preset) + `@testing-library/react-native` (`RNTL`) for full RN Metro/host transform fidelity.
  * **Browser, Next.js & `WCAG 2.2 AA` E2E:** `Playwright` running against `apps/nextjs-demo` (hydration, keyboard, `2.4.11` unobscured focus, `2.5.8` target sizing, optional visual regression `DTR-012` `PROPOSED`).
  * **Expo Smoke & Docs Portal:** `apps/expo-demo` Metro bundle test + integrated `apps/docs` MDX/TS-AST synced documentation site (optional Storybook dev sandbox if added later without replacing `apps/docs` as single source of truth).
  * **CI Orchestration (`Q-006`):** `GitHub Actions` executing Turborepo affected pipelines (`docs:validate`, `build`, `typecheck`, `lint:boundaries`, `test`, `smoke:consumers`, `pack:verify`).

## 5. Decision *(Proposed — Awaiting Maintainer Ruling)*
**Proposed Recommendation: Option B — Adopt Vitest (Shared/Web) + Jest/RNTL (Native) + Playwright (Browser/Next.js/2.2 A11y) + MDX/TS-AST Docs Portal orchestrated by GitHub Actions + Turborepo.**

## 6. Rationale
Matching Vitest to Node/Web ESM packages and Jest/RNTL to React Native's Metro transformer avoids brittle custom Jest ESM shims on Web while leveraging React Native's official testing ecosystem on Native. Consolidating consumer API docs inside `apps/docs` driven by TS AST extraction prevents documentation drift (`NFR-024`) better than standalone un-synced Storybook files alone.

## 7. Advantages & Disadvantages
* **Advantages:** Fast Node unit feedback (`DXR-012`); authentic RN Metro transforms; Playwright covers real browser SSR & WCAG 2.2 geometry (`DTR-011`); doc snippets compile directly in CI (`DTR-003`).
* **Disadvantages:** Dual test runners (`Vitest` vs. `Jest` for RN) across packages — isolated cleanly behind standardized `pnpm test` package scripts inside `Turborepo`.

## 8. Consequences
* Package `test` scripts expose consistent CLI behavior regardless of whether a package uses Vitest or RN Jest (`FR-047`).
* Minimum coverage percentages (`NFR-027`, `DTR-009`) remain `TARGET_PENDING` until calibrated under `DEC-P1-002`'s 4-step PR process.

## 9. Alternatives Rejected
* **Option A (Single runner forced across RN & ESM Web):** Creates recurring Metro vs. Vite/ESM transform conflicts.

## 10. Review / Supersession History
* `2026-12-16` — `1.0.0` (`PROPOSED`): Phase 02 testing, docs & CI ADR addressing `Q-004`, `Q-006`, and `Q-017`.
