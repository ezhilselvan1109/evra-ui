# Architecture Decision Records (Master Index)

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-062` |
| **Title** | Architecture Decision Records (Master Index) |
| **Version** | `1.6.0` |
| **Status** | `APPROVED` *(Formal Maintainer Approval — `Ezhil`, `2026-12-17`; All `11` ADRs `ACCEPTED`)* |
| **Owner** | Principal Software Architect & Governance Lead |
| **Reviewer** | Maintainer (`Ezhil` — Approved `2026-12-17`) |
| **Created Date** | `2026-12-16` |
| **Updated Date** | `2026-12-17` |
| **Purpose** | Index all Phase 02 Architecture Decision Records (`EVRA-ADR-001`–`011`, all `ACCEPTED`), summarize accepted technical rulings vs. approved project baselines, and track exact disposition of Phase 00 open questions `Q-001`–`Q-021`. |
| **Scope** | Complete ADR portfolio under `docs/02-architecture/adr/` (`11`/`11` formally `ACCEPTED`, subject to downstream CI/runtime verification gates). |
| **Related Documents** | [01-PHASE-02-OVERVIEW.md](./01-PHASE-02-OVERVIEW.md), [23-ARCHITECTURE-REQUIREMENTS-TRACEABILITY.md](./23-ARCHITECTURE-REQUIREMENTS-TRACEABILITY.md), [24-ARCHITECTURE-VALIDATION-AND-ACCEPTANCE.md](./24-ARCHITECTURE-VALIDATION-AND-ACCEPTANCE.md), [25-PHASE-02-COMPLETION-AND-REVIEW-REPORT.md](./25-PHASE-02-COMPLETION-AND-REVIEW-REPORT.md) |
| **Related Requirements** | `FR-001`–`048`, `CBR-001`–`016`, `TSR-001`–`016`, `NFR-001`–`030`, `PLR-001`–`018`, `A11Y-001`–`020`, `DXR-001`–`014`, `DTR-001`–`014`, `RCR-001`–`010` |

---

## 1. Governance Status Notice

Per Phase 00 governance (`EVRA-DOC-008` Sec. 5 & Phase 02 Sec. 8):
* **Existing `APPROVED` Baselines** (`EVRA-DOC-001`–`036`, including TypeScript, `pnpm` + `Turborepo`, React/Next.js + CSS Modules/Variables, React Native/Expo + `StyleSheet`, selective 3-tier hybrid, `WCAG 2.2 AA` Web target `DEC-P1-001`, `TARGET_PENDING` benchmark gate `DEC-P1-002`, and `Q-005` Phase 03 M1 deferral) remain binding and unaltered.
* **`7` ADRs `ACCEPTED` (`2026-12-16` — `Ezhil`, Phase 02.3):** `EVRA-ADR-001`, `003`, `004`, `006`, `007`, `008`, and `010` are explicitly **`ACCEPTED`** with all maintainer conditions preserved.
* **`4` Additional ADRs `ACCEPTED` (`2026-12-17` — `Ezhil`, Phase 02.8):** `EVRA-ADR-002` (`v1.4.1`), `EVRA-ADR-005` (`v1.5.0`), `EVRA-ADR-009` (`v1.5.0`), and `EVRA-ADR-011` (`v1.5.0`) are formally **`ACCEPTED`** following Phase 02.5.7 review (`EVRA-DOC-105`–`112`), bringing the portfolio total to **`11`/`11` `ACCEPTED` ADRs** (`0` `PROPOSED` ADRs remaining; runtime verification gates retained). See [37-ADR-MAINTAINER-DECISION-REGISTER.md](./37-ADR-MAINTAINER-DECISION-REGISTER.md).

---

## 2. Master ADR Portfolio (`EVRA-ADR-001`–`EVRA-ADR-011`)

| ADR ID | File | Decision Summary (`ACCEPTED` Architecture Direction) | Addressed Open Qs | Primary Architecture Docs | Status |
|---|---|---|---|---|---|
| `EVRA-ADR-001` | [ADR-001-monorepo-package-naming-and-topology.md](./adr/ADR-001-monorepo-package-naming-and-topology.md) | `@evra-ui/*` scope, zero-EVRA-dep `core` & 7-pkg layout (`@evra-ui/native/headless` isolation) | `Q-002`, `Q-003`, `Q-004` | `EVRA-DOC-041`, `042`, `043` | `ACCEPTED` |
| `EVRA-ADR-002` | [ADR-002-runtime-compatibility-floors-and-peer-dependencies.md](./adr/ADR-002-runtime-compatibility-floors-and-peer-dependencies.md) | `Verified` (`NONE`), unified `@evra-ui/icons` (`react` + optional `react-native-svg >=15.0.0`, `"browser"` before `"react-native"`), bounded `RN >=0.74 <0.78` (`React 18.2`), bare RN vs. Expo `51`/`52`, split `Next 14`/`15`, `Chromium`/`Firefox`/`WebKit`, per-cell 4-gate promotion (`v1.4.1`) | `Q-001`, `Q-011`, `Q-012` | `EVRA-DOC-045`, `046`, `057` | `ACCEPTED` (`v1.4.1`) |
| `EVRA-ADR-003` | [ADR-003-selective-hybrid-component-architecture.md](./adr/ADR-003-selective-hybrid-component-architecture.md) | 3-tier selective hybrid enforcement, spec classification rationale & `Q-020` registry enum | `Q-003`, `Q-020` | `EVRA-DOC-044`, `047`, `053` | `ACCEPTED` |
| `EVRA-ADR-004` | [ADR-004-web-styling-and-css-distribution.md](./adr/ADR-004-web-styling-and-css-distribution.md) | Precompiled CSS Modules (`Rollup + PostCSS`), unified + component CSS, `@layer evra`; deduplication verified downstream | `Q-014` | `EVRA-DOC-045`, `049`, `054` | `ACCEPTED` |
| `EVRA-ADR-005` | [ADR-005-native-styling-and-theme-resolution-engine.md](./adr/ADR-005-native-styling-and-theme-resolution-engine.md) | `@evra-ui/react/server` `getRootThemeProps()` + `getThemeProps()` + closed allowlist `{ children, theme, mode, target, defaultMode }` on `display:contents`, consumer `<script dangerouslySetInnerHTML>` + no-JS fallback, 14-case `serializeThemeKey()` (`TypeError` on sparse holes & dense `undefined`) + JSON tuple (`v1.5.0`) | `Q-015` | `EVRA-DOC-046`, `049`, `051` | `ACCEPTED` (`v1.5.0`) |
| `EVRA-ADR-006` | [ADR-006-design-token-architecture-and-layers.md](./adr/ADR-006-design-token-architecture-and-layers.md) | 3-layer token ownership & `@evra-ui/theme` contrast calculation (distinguishing calc, policy, CI & runtime validation) | `Q-003`, `Q-014`–`015` | `EVRA-DOC-050`, `051`, `052` | `ACCEPTED` |
| `EVRA-ADR-007` | [ADR-007-component-api-composition-events-and-polymorphism.md](./adr/ADR-007-component-api-composition-events-and-polymorphism.md) | Exclude `sx`; Web `onClick` / Native `onPress`; shared state callbacks; bounded composition + API/platform-diff docs | `Q-004`, `Q-007`, `Q-019` | `EVRA-DOC-048`, `049`, `053` | `ACCEPTED` |
| `EVRA-ADR-008` | [ADR-008-accessibility-architecture-wcag-2-2-aa-and-native.md](./adr/ADR-008-accessibility-architecture-wcag-2-2-aa-and-native.md) | Platform a11y adapters (`WCAG 2.2 AA` + Native), 3-stage verification + component specs/manual checks (`A11Y-011`/`017`/`019` `PROPOSED`) | `DEC-P1-001`, `Q-003`, `Q-017` | `EVRA-DOC-045`, `046`, `052` | `ACCEPTED` |
| `EVRA-ADR-009` | [ADR-009-build-distribution-esm-cjs-and-package-exports.md](./adr/ADR-009-build-distribution-esm-cjs-and-package-exports.md) | Retain Rollup+PostCSS+`tsc`; format-native `.d.mts`/`.d.cts` + `_shared/*.types.d.cts`; Web-first `@evra-ui/icons` + Metro `react-native`/`browser`/`main`; dynamic chunk-relative `_internal/context.cjs` + Vite subpath pre-bundling (`Strict-ESM Edge: UNVERIFIED`, `Decision B`); `./server` vs. `'use client'`; `SMK-01`–`12` (`v1.5.0`) | `Q-004`, `Q-010`, `Q-013`, `Q-016` | `EVRA-DOC-042`, `043`, `054` | `ACCEPTED` (`v1.5.0`) |
| `EVRA-ADR-010` | [ADR-010-testing-documentation-and-ci-verification-architecture.md](./adr/ADR-010-testing-documentation-and-ci-verification-architecture.md) | Vitest + Jest/`jest-expo`/RNTL + Playwright + `apps/docs` (no core Storybook); pending benchmarks (`DEC-P1-002`) + smoke tests | `Q-004`, `Q-006`, `Q-017` | `EVRA-DOC-041`, `055`, `056` | `ACCEPTED` |
| `EVRA-ADR-011` | [ADR-011-versioning-compatibility-and-supply-chain-governance.md](./adr/ADR-011-versioning-compatibility-and-supply-chain-governance.md) | **Decision A** Changesets (`fixed` core, Web `linked`, independent `native` & `icons` w/ `0` Foundation runtime deps, **`updateInternalDependencies: "minor"`**, `0.1.0+`, unified `10` scenarios), `4`-tier `THIRD_PARTY_NOTICES`/peers, Gates 1–3 (`v1.5.0`) | `Q-009` | `EVRA-DOC-057`, `058` | `ACCEPTED` (`v1.5.0`) |

---

## 3. Complete `SRC-002` Proposal Triage (`Q-004`)

| `SRC-002` Proposal | Section / Lines | EVRA UI Phase 02 Disposition | Authoritative ADR |
|---|---|---|---|
| TypeScript, pnpm, Turborepo, CSS Modules + CSS Vars, `createTheme`, controlled/uncontrolled | `Intro`, Sec. 5–8 | **Preserved** in `APPROVED` Baseline | `EVRA-DOC-005` |
| Web-only restriction & `@ez-ui/*` 4-pkg names (`--ez-*`) | Sec. 2–6 | **Rejected** (`CONF-003`, `CONF-005`; replaced by `@evra-ui/*` 7-pkg & `--evra-*`) | `EVRA-ADR-001`, `004` |
| Optional `sx` styling prop | Sec. 7 (`L422`) | **Rejected (`ACCEPTED` in `EVRA-ADR-007`)** (protects zero-runtime CSS Modules & `StyleSheet`) | `EVRA-ADR-007` |
| `"For the first version, ESM is sufficient"` | Sec. 8 (`L517`) | **Superseded (`ACCEPTED` in `EVRA-ADR-009`)** by per-package ESM/CJS (`Native CJS-first`, `Strict-ESM Edge: UNVERIFIED`) | `EVRA-ADR-009` |
| `Vite / Rollup` bundler & `Vitest` / `Playwright` | Sec. 8 (`L510–513`) | **Adapted** (Hybrid `Rollup + PostCSS + tsc`; `Vitest` + `Playwright` paired with RN `Jest/RNTL`) | `EVRA-ADR-009`, `010` |
| `Storybook` docs portal | Sec. 8 (`L512`) | **Adapted** (Consolidated `apps/docs` MDX + TS-AST single core portal; Storybook excluded from core workspace) | `EVRA-ADR-010` |
