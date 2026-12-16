# EVRA-ADR-010 — Testing, Documentation & CI Verification Architecture

| Field | Value |
|---|---|
| **ADR Identifier** | `EVRA-ADR-010` |
| **Title** | Multi-Layer Verification Stack (`Vitest`, `RNTL`, `vitest-axe`, `Playwright`), Unified `apps/docs` Portal & CI Pipeline |
| **Status** | `ACCEPTED` |
| **Date** | `2026-12-16` |
| **Version** | `1.1.0` *(Phase 02.2 Refinement)* |

---

## 1. Context
`SRC-002` (`L511–513`) proposed `Vitest`, `Storybook`, and `Playwright` for web testing/docs. `EVRA-DOC-006` deferred CI implementation (`Q-006`) and cross-platform Web + Native test framework selection (`Q-017`) to Phase 02/06, while `DEC-P1-002` (`APPROVED`) requires a 4-step baseline PR process before enforcing numeric coverage thresholds (`NFR-027`, `DTR-009`). Phase 02.1 audit (`FND-012`, `COR-009` Part B) flagged lingering ambiguity around whether Storybook remained part of core workspace infrastructure alongside `apps/docs`.

## 2. Problem Statement
Which testing frameworks, accessibility runners, consumer documentation/showcase architecture (`apps/docs` vs. Storybook), and CI pipeline stages satisfy EVRA UI's Web, Native, pure Node, and documentation-parity requirements without redundant tooling sprawl?

## 3. Decision Drivers
* Execute pure shared unit tests (`@evra-ui/tokens`, `@evra-ui/theme`, `@evra-ui/core`) in Node with zero DOM/RN simulation (`NFR-027`).
* Test React Web (`@evra-ui/react`) and React Native (`@evra-ui/native`) natively using idiomatic harnesses (`NFR-028`, `DTR-010`).
* Verify `WCAG 2.2 Level AA` (`DEC-P1-001`, `DTR-011`) and real Next.js/Expo bundle builds (`DTR-013`).
* Sync documentation API prop tables and runnable examples cleanly from TypeScript ASTs without un-synced Storybook drift (`NFR-024`, `DTR-002`–`003`, `COR-009`).

## 4. Considered Options
* **Option A — Jest Everywhere + Mandatory Storybook Workspace App (`SRC-002` style):** Slower ESM/Vite interop for Web/Node unit tests and creates parallel un-synced showcase files alongside Next.js docs/smoke apps.
* **Option B — Purpose-Fit Verification Stack + Single Core `apps/docs` Portal (Excluding Core Storybook) (`PROPOSED` Recommendation):**
  * **Shared Node & Web Unit/Type Tests:** `Vitest` (Node env for `tokens`/`theme`/`core`; `jsdom` + `@testing-library/react` + `vitest-axe` for Web; `tsc --noEmit` with `skipLibCheck: false`).
  * **Native Component Tests:** `Jest` (`jest-expo` / React Native preset) + `@testing-library/react-native` (`RNTL`) matching real Metro/RN transforms.
  * **Browser, Next.js & `WCAG 2.2 AA` E2E:** `Playwright` running against `apps/nextjs-demo` (hydration, keyboard, `2.4.11` unobscured focus, `2.5.8` target sizing, plus `DTR-012` `PROPOSED` visual regression).
  * **Single Core Docs & Smoke Platform (`COR-009` / `FND-012`):** Consolidate consumer docs & interactive previews in **`apps/docs` (Next.js/MDX driven by TS AST extraction)** backed by `apps/nextjs-demo` and `apps/expo-demo`. **Storybook is excluded from mandatory core workspace infrastructure** (reconciling `REC-007`).
  * **CI Orchestration (`Q-006`):** `GitHub Actions` running Turborepo affected pipelines (`docs:validate`, `build`, `typecheck`, `lint:boundaries`, `test`, `smoke:consumers`, `pack:verify`).

## 5. Accepted Decision *(Maintainer Approved — `Ezhil`, `2026-12-16`)*
**Accepted Decision: Option B — Adopt Vitest (Shared/Web) + Jest/`jest-expo`/RNTL (Native) + Playwright (Browser/Next.js/2.2 A11y) + single core `apps/docs` Portal (no mandatory Storybook infrastructure) orchestrated by GitHub Actions + Turborepo, preserving `DEC-P1-002` pending benchmark thresholds and requiring real consumer smoke tests.**

## 6. Rationale
Matching Vitest to Node/Web ESM packages and Jest/RNTL to React Native's Metro transformer avoids brittle Jest ESM shims on Web while using Native's standard test runtime. Standardizing on `apps/docs` (paired with real Next.js and Expo smoke apps) eliminates double maintenance and drift compared to maintaining Storybook inside the core monorepo (`FND-012`).

## 7. Advantages
* Fast Node unit feedback (`DXR-012`) and authentic RN Metro test transforms.
* Real Next.js RSC and Expo Metro smoke coverage directly tied to consumer guides (`DTR-003`, `DTR-013`).
* Playwright enforces WCAG 2.2 visual/focus geometry (`2.4.11`, `2.5.8`).
* Zero dual-maintenance burden from an un-synced Storybook workspace.

## 8. Disadvantages
* Dual test runners (`Vitest` vs. `Jest`) across packages (abstracted uniformly behind `pnpm test` via Turborepo `FR-047`).
* Minimum coverage thresholds (`NFR-027`, `DTR-009`) remain `TARGET_PENDING` under `DEC-P1-002` until baseline PR calibration.

## 9. Consequences
* Package `test` scripts expose consistent CLI semantics under Turborepo (`FR-047`).
* Workspace layout `apps/` contains `apps/docs`, `apps/nextjs-demo`, and `apps/expo-demo` — with no mandatory core Storybook workspace package.

## 10. Alternatives Rejected
* **Option A (Forced single runner + core Storybook):** Introduces Metro/ESM friction and redundant documentation maintenance (`FND-012`, `REC-007`).

## 11. Related Requirements
* **Directly Addressed:** `NFR-024` (`APPROVED`), `NFR-028` (`APPROVED`), `DTR-001`–`DTR-007` (`APPROVED`), `DTR-010`–`DTR-011` (`APPROVED`), `DTR-013`–`DTR-014` (`APPROVED`).
* **Supporting:** `FR-044` (`APPROVED`), `FR-047` (`APPROVED`), `NFR-019`–`020` (`APPROVED`), `NFR-023` (`APPROVED`), `DXR-006`–`007` (`APPROVED`), `DXR-011`–`012` (`APPROVED`), `RCR-009` (`APPROVED`).
* **Related (`TARGET_PENDING` / `PROPOSED`):** `NFR-009` (`TARGET_PENDING`), `NFR-027` (`TARGET_PENDING`), `DTR-009` (`TARGET_PENDING`), `DTR-012` (`PROPOSED`).

## 12. Related Open Questions
* `Q-004` (Workspace structure), `Q-006` (CI automation workflow), `Q-017` (Testing framework choice across Web & Native).

## 13. Related Architecture Documents
* [05-MONOREPO-AND-TOOLING-ARCHITECTURE.md](../05-MONOREPO-AND-TOOLING-ARCHITECTURE.md) (`EVRA-DOC-041`)
* [19-TESTING-ARCHITECTURE.md](../19-TESTING-ARCHITECTURE.md) (`EVRA-DOC-055`)
* [20-DOCUMENTATION-ARCHITECTURE.md](../20-DOCUMENTATION-ARCHITECTURE.md) (`EVRA-DOC-056`)

## 14. Validation Criteria
* CI verifies every `EVRA-DOC` / `EVRA-COMP` snippet typechecks cleanly against built packages (`DTR-003`), Node unit tests execute without DOM/RN globals (`NFR-027`), and `nextjs-demo` / `expo-demo` smoke tests pass (`DTR-013`).

## 15. Review History
* `2026-12-16` — `1.0.0` (`PROPOSED`): Initial Phase 02 testing, docs & CI ADR.
* `2026-12-16` — `1.1.0` (`PROPOSED`): Clarified `apps/docs` as sole core documentation showcase excluding core Storybook (`COR-009` / `FND-012`), separated `TARGET_PENDING` / `PROPOSED` statuses cleanly, and standardized 20-element ADR template (`COR-007`).
* `2026-12-16` — `1.1.0` (`ACCEPTED`): Explicitly **`ACCEPTED`** by Maintainer (`Ezhil`, Phase 02.3 ruling), locking Vitest, Jest/`jest-expo`/RNTL, Playwright, `apps/docs` without mandatory Storybook, `DEC-P1-002` pending benchmarks, and real consumer smoke tests.

## 16. Supersession Information
* Supersedes `SRC-002` `L512` (Storybook showcase recommendation). Status: `ACCEPTED` (`2026-12-16` — `Ezhil`).
