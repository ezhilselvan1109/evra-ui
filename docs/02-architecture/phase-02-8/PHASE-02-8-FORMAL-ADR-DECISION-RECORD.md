# Phase 02.8 Formal ADR Decision Record (`EVRA-ADR-001` – `EVRA-ADR-011`)

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-114` |
| **Title** | Phase 02.8 Formal ADR Decision Record (`EVRA-ADR-001` – `EVRA-ADR-011`) |
| **Version** | `1.0.0` |
| **Status** | `APPROVED` |
| **Approved Date** | `2026-12-17` |
| **Approved By** | `Ezhil` *(Maintainer)* |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Maintainer Governance & Principal Software Architect |
| **Reviewer** | Maintainer (`Ezhil` — Approved `2026-12-17`) |
| **Purpose** | Record explicit Maintainer (`Ezhil`) acceptance rulings on `EVRA-ADR-002` (`v1.4.1`), `EVRA-ADR-005` (`v1.5.0`), `EVRA-ADR-009` (`v1.5.0`), and `EVRA-ADR-011` (`v1.5.0`), preserving the seven previously accepted ADRs and retaining all non-blocking findings and downstream CI verification gates. |
| **Scope** | Complete `11`-ADR portfolio under `docs/02-architecture/adr/` (`11` `ACCEPTED`, `0` `PROPOSED`, `0` version increments on status change). |
| **Source References** | Explicit Maintainer Phase 02.8 rulings (`2026-12-17`); [EVRA-DOC-105](../phase-02-5-7/69-PHASE-02-5-7-OVERVIEW.md)–[EVRA-DOC-112](../phase-02-5-7/76-PHASE-02-5-7-COMPLETION-AND-REVIEW-REPORT.md); [37-ADR-MAINTAINER-DECISION-REGISTER.md](../37-ADR-MAINTAINER-DECISION-REGISTER.md). |
| **Related ADRs** | All `11` ADRs (`EVRA-ADR-001`–`011`). |
| **Related Documents** | [PHASE-02-8-OVERVIEW.md](./PHASE-02-8-OVERVIEW.md), [PHASE-02-8-DECISION-REGISTER-RECONCILIATION.md](./PHASE-02-8-DECISION-REGISTER-RECONCILIATION.md), [PHASE-02-8-IMPLEMENTATION-GATES-AND-OPEN-RISKS.md](./PHASE-02-8-IMPLEMENTATION-GATES-AND-OPEN-RISKS.md). |
| **Related Requirements** | `FR-001`–`048`, `CBR-001`–`016`, `TSR-001`–`016`, `NFR-001`–`030`, `PLR-001`–`018`, `A11Y-001`–`020`, `DXR-001`–`014`, `DTR-001`–`014`, `RCR-001`–`010`. |
| **Decisions and Unresolved Assumptions** | Acceptance ratifies architectural design only — `Officially Supported = NONE`, `Strict-ESM Edge = UNVERIFIED`, and all smoke/fixture/profiling gates remain `TEST_PENDING` / `TARGET_PENDING`. |
| **Traceability** | Phase 02.5.7 recommendations (`4` `ACCEPT`) -> Phase 02.8 explicit Maintainer `ACCEPT` rulings -> [ADR-002](../adr/ADR-002-runtime-compatibility-floors-and-peer-dependencies.md), [ADR-005](../adr/ADR-005-native-styling-and-theme-resolution-engine.md), [ADR-009](../adr/ADR-009-build-distribution-esm-cjs-and-package-exports.md), [ADR-011](../adr/ADR-011-versioning-compatibility-and-supply-chain-governance.md). |
| **Review Requirements** | Complete architectural decision ledger synchronized with [37-ADR-MAINTAINER-DECISION-REGISTER.md](../37-ADR-MAINTAINER-DECISION-REGISTER.md). |

---

## 1. Four Formal Phase 02.8 Acceptance Decisions (`2026-12-17`)

### 1.1 `EVRA-ADR-002` — Runtime Compatibility Floors and Peer Dependencies (`v1.4.1`)
* **Decision / Status:** **`ACCEPT`** -> **`ACCEPTED`** (`2026-12-17`, Maintainer: `Ezhil`; version preserved unchanged at `1.4.1`)
* **Decision Basis:** Phase 02.5.7 review ([EVRA-DOC-106](../phase-02-5-7/70-PHASE-02-5-7-ADR-002-MAINTAINER-REVIEW.md)); `0` blocking findings (`0` `CRITICAL`, `0` `HIGH`, `0` `MEDIUM`).
* **Non-Blocking Finding Retained:** `P257-FND-001` (`LOW` — dual-React `18` Native / `19` Web workspace `@evra-ui/icons` install isolation under `pnpm` `shamefully-hoist=false`).
* **Accepted Architecture & Mandatory Downstream Gates:** Platform-split Web (`react`/`react-dom: ^18.2.0 || ^19.0.0`, `Next.js 14/15`, `Chromium`/`Firefox`/`WebKit`) vs. Native (`react: ^18.2.0`, `react-native >=0.74.0 <0.78.0`, Bare RN vs. `Expo 51`/`52`), unified `@evra-ui/icons` (`"browser"` -> `"react-native"` -> `"import"` -> `"require"` -> `"default"` + `./native`, optional `react-native-svg >=15.0.0`), `Node >=20.11.0`, `TS 5.x`, and Per-Cell 4-Gate Promotion. **`Officially Supported (VERIFIED) = NONE`** until per-cell CI smoke tests pass (`SMK-01`–`11`, `RCR-008`).

### 1.2 `EVRA-ADR-005` — Native Styling and Theme Resolution Engine (`v1.5.0`)
* **Decision / Status:** **`ACCEPT`** -> **`ACCEPTED`** (`2026-12-17`, Maintainer: `Ezhil`; version preserved unchanged at `1.5.0`)
* **Decision Basis:** Phase 02.5.7 review ([EVRA-DOC-107](../phase-02-5-7/71-PHASE-02-5-7-ADR-005-MAINTAINER-REVIEW.md)); `0` blocking findings (`0` `CRITICAL`, `0` `HIGH`, `0` `MEDIUM`).
* **Non-Blocking Finding Retained:** `P257-FND-002` (`LOW` — align hookless `getRootThemeProps` & `getThemeInitScript` exports across `@evra-ui/react/server` primary and root compatibility in Phases 04–05).
* **Accepted Architecture & Mandatory Downstream Gates:** Server-safe `getRootThemeProps(mode, theme?)` (static `"light" | "dark"`, rejects `"system"`), consumer-owned `<script nonce dangerouslySetInnerHTML>` / Next `<Script strategy="beforeInteractive">` + deterministic CSS no-JS fallback, strict closed allowlist `{ children, theme, mode, target, defaultMode }` on inert Web `display: contents` fallback (`NODE_ENV` warn + unconditional strip), and 14-case `serializeThemeKey()` throwing synchronous `TypeError` on BOTH sparse array holes `!(i in arr)` and dense explicit `undefined` elements + JSON tuple LRU (`TEST_PENDING` pure Node serializer, Playwright SSR/FOUC/hydration/AX checks `SMK-07`/`08`, `DVG-008`; `NFR-002` `TARGET_PENDING` / `DVG-007`).

### 1.3 `EVRA-ADR-009` — Build, Distribution, ESM/CJS and Package Exports (`v1.5.0`)
* **Decision / Status:** **`ACCEPT`** -> **`ACCEPTED`** (`2026-12-17`, Maintainer: `Ezhil`; version preserved unchanged at `1.5.0`)
* **Decision Basis:** Phase 02.5.7 review ([EVRA-DOC-108](../phase-02-5-7/72-PHASE-02-5-7-ADR-009-MAINTAINER-REVIEW.md)); `0` blocking findings (`0` `CRITICAL`, `0` `HIGH`, `0` `MEDIUM`).
* **Non-Blocking Finding Retained:** `P257-FND-003` (`LOW` — per-subpath relative depth computation from `dist/types/esm/<subpath>/...` to non-exported `dist/types/_shared/<pkg>.types.d.cts` in Phase 05 `tooling/` builds).
* **Accepted Architecture & Mandatory Downstream Gates:** Hybrid `Rollup + PostCSS + tsc`, format-native `.d.mts`/`.d.cts` + neutral `_shared/*.types.d.cts` (`0` `.js` cross-format `TS1479`), dynamic chunk-relative Rollup `external` `_internal/context.cjs` (`makeAbsoluteExternalsRelative: true`, `preserveModules: true`), cohesive Vite subpath pre-bundling (rejecting raw `.cjs` `optimizeDeps.exclude`), Web-first `@evra-ui/icons` exports (`"browser"` -> `"react-native"` -> `"import"` -> `"require"` -> `"default"`) + Metro `resolverMainFields` fallbacks, `./server` vs. `'use client'`, **`Strict-ESM Edge = UNVERIFIED`** (`Decision B`, `SMK-12`), and packed tarball `SMK-01`–`11` verification gates (`TEST_PENDING`).

### 1.4 `EVRA-ADR-011` — Versioning, Compatibility and Supply-Chain Governance (`v1.5.0`)
* **Decision / Status:** **`ACCEPT`** -> **`ACCEPTED`** (`2026-12-17`, Maintainer: `Ezhil`; version preserved unchanged at `1.5.0`)
* **Decision Basis:** Phase 02.5.7 review ([EVRA-DOC-109](../phase-02-5-7/73-PHASE-02-5-7-ADR-011-MAINTAINER-REVIEW.md)); `0` blocking findings (`0` `CRITICAL`, `0` `HIGH`, `0` `MEDIUM`).
* **Non-Blocking Finding Retained:** `P257-FND-004` (`LOW` — verify trailing-sibling behavior on `Scenario 3` inside the Phase 05–07 isolated `changeset version` fixture runner `DTR-014`).
* **Accepted Architecture & Mandatory Downstream Gates:** Decision A `Changesets` grouping (`fixed` Foundation, Web `linked`, independent `native` & `icons` w/ `0` Foundation runtime deps), binding `"updateInternalDependencies": "minor"` + `0.1.0+`, authoritative unified `10`-scenario matrix (`ADR-011` == `55-` == `66-`), `4`-tier SPDX/`THIRD_PARTY_NOTICES`/optional-peer rules, and Gates 1–3 with isolated OIDC `id-token: write`. Isolated `changeset version` fixture & Gate 1–3 CI negative tests stay `TEST_PENDING`.

## 2. Full Portfolio Verification (`11`/`11` `ACCEPTED`)
* **Previously Accepted (`2026-12-16`, Phase 02.3):** `EVRA-ADR-001` (`v1.1.0`), `003` (`v1.1.0`), `004` (`v1.1.0`), `006` (`v1.1.0`), `007` (`v1.1.0`), `008` (`v1.1.0`), `010` (`v1.1.0`).
* **Newly Accepted (`2026-12-17`, Phase 02.8):** `EVRA-ADR-002` (`v1.4.1`), `005` (`v1.5.0`), `009` (`v1.5.0`), `011` (`v1.5.0`).
* **Total:** **`11` `ACCEPTED`, `0` `PROPOSED`, `0` `REJECTED`**.
