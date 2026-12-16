# Phase 02.5.2 Architecture Reconciliation Report (`P251-COR-001`–`P251-COR-012`)

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-085` |
| **Title** | Phase 02.5.2 Architecture Reconciliation Report (`P251-COR-001`–`P251-COR-012`) |
| **Version** | `1.0.0` |
| **Status** | `IN_REVIEW` |
| **Owner** | Principal Software Architect & Documentation Governance Lead |
| **Reviewer** | Maintainer (`Ezhil` — Pending Final Phase 02 Acceptance) |
| **Created Date** | `2026-12-16` |
| **Updated Date** | `2026-12-16` |
| **Purpose** | Record exact implementation details for all `12` Phase 02.5.1 corrections (`P251-COR-001`–`012`), Maintainer Decisions A & B, revisions to `EVRA-ADR-002`, `005`, `009`, and `011` (`v1.3.0`), and cross-document architecture/register reconciliation across `docs/02-architecture/`. |
| **Scope** | Workstreams A (`ADR-002`), B (`ADR-005`), C (`ADR-009` + Decision B), D (`ADR-011` + Decision A), and E (`EVRA-DOC-073`, `EVRA-DOC-066`, and Phase 02 architecture/summary docs). |
| **Related ADRs** | [ADR-002](../adr/ADR-002-runtime-compatibility-floors-and-peer-dependencies.md), [ADR-005](../adr/ADR-005-native-styling-and-theme-resolution-engine.md), [ADR-009](../adr/ADR-009-build-distribution-esm-cjs-and-package-exports.md), [ADR-011](../adr/ADR-011-versioning-compatibility-and-supply-chain-governance.md), plus `ACCEPTED` `ADR-001`, `003`, `004`, `006`, `007`, `008`, `010` |
| **Related Documents** | [45-PHASE-02-5-1-CORRECTION-PLAN.md](../phase-02-5-1/45-PHASE-02-5-1-CORRECTION-PLAN.md), [48-PHASE-02-5-2-OVERVIEW.md](./48-PHASE-02-5-2-OVERVIEW.md), [50-PHASE-02-5-2-CROSS-DOCUMENT-CONSISTENCY-REPORT.md](./50-PHASE-02-5-2-CROSS-DOCUMENT-CONSISTENCY-REPORT.md), [37-ADR-MAINTAINER-DECISION-REGISTER.md](../37-ADR-MAINTAINER-DECISION-REGISTER.md), [30-ARCHITECTURE-RISK-AND-ISSUE-REGISTER.md](../30-ARCHITECTURE-RISK-AND-ISSUE-REGISTER.md) |
| **Related Requirements** | `FR-005`, `FR-028`–`032`, `FR-037`–`039`, `FR-046`–`048`, `CBR-009`, `TSR-003`–`009`, `NFR-002`, `NFR-011`–`018`, `NFR-025`, `NFR-029`–`030`, `PLR-001`–`018`, `A11Y-001`, `DXR-001`–`004`, `DTR-013`–`014`, `RCR-001`–`010` |

---

## 1. Correction Execution Summary (`P251-COR-001`–`P251-COR-012`)

| Correction ID | Finding ID | Workstream | Primary ADR / Docs Updated | Key Architectural Resolution Implemented | Disposition |
|---|---|---|---|---|---|
| `P251-COR-001` | `P251-FND-001` | A (`ADR-002`) | `ADR-002` `v1.3.0`, `10-`, `21-`, `37-` | Bounded Native peer `react-native: ">=0.74.0 <0.78.0"` alongside `react: "^18.2.0"`, separated bare RN `0.74–0.77` CLI from Expo `51`/`52`, added mixed Web (`R19`) + Native (`R18`) `pnpm` isolation rules (`shamefully-hoist=false`). | **`APPLIED` (Docs Verified)** |
| `P251-COR-002` | `P251-FND-002` | A (`ADR-002`) | `ADR-002` `v1.3.0`, `09-`, `21-`, `37-` | Maintained `Officially Supported = NONE`; split `Next.js 14 (R18)` vs. `Next.js 15 (R18 Pages / R19 App)`, added `Chromium`/`Firefox`/`WebKit` Playwright verification in Gate 3, locked strict per-cell promotion. | **`APPLIED` (Docs Verified)** |
| `P251-COR-003` | `P251-FND-003` | B1 (`ADR-005`) | `ADR-005` `v1.3.0`, `15-`, `22-`, `37-` | Ranked `target="document"` & `getThemeProps()` above constrained `display: contents` fallback; added TypeScript/runtime prohibition on `role`, `aria-*`, `tabIndex`, `id`, and box/bg `className` props on fallback div + MDN AX/box notes + `DVG-008` parity check. | **`APPLIED` (Docs Verified)** |
| `P251-COR-004` | `P251-FND-004` | B2 (`ADR-005`) | `ADR-005` `v1.3.0`, `09-`, `15-`, `22-`, `37-` | Established Two-Phase SSR Contract (Phase 1 pre-hydration DOM `data-evra-theme` via `<head>` `getThemeInitScript` with allowlisted `defaultMode`, `JSON.stringify` `storageKey`, CSP `<script nonce>`, `<html suppressHydrationWarning>`, app-owned storage -> Phase 2 deterministic `defaultMode` hydration pass + post-mount `useSyncExternalStore`); disambiguated nested `mode="system"` (OS media query); avoided proving FOUC/hydration absent browser runs. | **`APPLIED` (Docs Verified)** |
| `P251-COR-005` | `P251-FND-005` | B3 (`ADR-005`) | `ADR-005` `v1.3.0`, `10-`, `15-`, `22-`, `37-` | Replaced fixed-width hash `"zero collisions"` claim with exact bijective sorted-key canonical serialization `themeCacheKey` (lexicographic keys, preserved array order, `-0`->`0`, omitted `undefined`, unambiguous framing, `TypeError` on functions/`Symbol`/`NaN`/`Infinity`/cycles); preserved pinned `light`/`dark` + bounded LRU + RN style-ID growth note (`DVG-007`). | **`APPLIED` (Docs Verified)** |
| `P251-COR-006` | `P251-FND-006` | C1/C4 (`ADR-009`, **Decision B**) | `ADR-009` `v1.3.0`, `09-`, `18-`, `22-`, `37-` | Separated Node CJS, Node ESM, Vite `optimizeDeps`, Next App Router (`'use client'`), Metro, multi-copy `node_modules` (`globalThis` diagnostic counter only — never `Symbol.for()` sharing), and explicitly classified **`Strict-ESM Edge` as `UNVERIFIED`** (`SMK-12`). | **`APPLIED` (Docs Verified)** |
| `P251-COR-007` | `P251-FND-007` | C2/C3 (`ADR-009`) | `ADR-009` `v1.3.0`, `07-`, `10-`, `18-`, `37-` | Required matched per-condition `"types"` inside `"import"`, `"require"`, and `"react-native"` exports verified by `attw` (`node16`, `esmOnly`, `bundler`) & `tsc` (`skipLibCheck: false`); fixed Metro legacy resolution (`resolverMainFields: ['react-native', 'browser', 'main']` ignores `"module"`) + ordered `"exports"` `"react-native"` before `"import"`. | **`APPLIED` (Docs Verified)** |
| `P251-COR-008` | `P251-FND-008` | C5 (`ADR-009`) | `ADR-009` `v1.3.0`, `09-`, `18-`, `37-` | Explicit RSC boundary recommending `@evra-ui/react/server` for zero-hook Server Components vs. `preserveModules` `'use client'` root `"."`/subpaths, `"sideEffects": ["./dist/**/*.css"]`, and mandatory `SMK-01`–`SMK-12` smoke suite (keeping `SMK-12` `Strict-ESM Edge` outside supported claims). | **`APPLIED` (Docs Verified)** |
| `P251-COR-009` | `P251-FND-009` | D1 (`ADR-011`, **Decision A**) | `ADR-011` `v1.3.0`, `21-`, `22-`, `37-` | Implemented binding **Decision A** backed by official Changesets docs: `fixed` `[tokens, theme, core]`, Web-only `linked` `[headless-web, react]`, independent `@evra-ui/native` & `@evra-ui/icons` with `workspace:^` + `updateInternalDependencies` propagation, and verified all `8` concrete release scenarios. | **`APPLIED` (Docs Verified)** |
| `P251-COR-010` | `P251-FND-010` | D2 (`ADR-011`) | `ADR-011` `v1.3.0`, `21-`, `22-`, `37-` | Partitioned `4`-tier dependency attribution: bundled inlined code (`THIRD_PARTY_NOTICES` inside EVRA tarballs), external transitive runtime deps, consumer-installed optional peer `react-native-svg`, and non-bundled `devDependencies`; preserved SPDX allowlist, ambiguous `BLOCK`, & legal non-counsel disclaimer. | **`APPLIED` (Docs Verified)** |
| `P251-COR-011` | `P251-FND-011` | D3 (`ADR-011`) | `ADR-011` `v1.3.0`, `21-`, `22-`, `37-` | Hardened separated Gates 1–3 with runtime vs. `devDependencies` CVE triage, expiry-bound signed waivers (zero silent bypass), Gate 2 `.tgz` allowlist + SHA-512 digest, and Gate 3 least-privilege release-job isolated `id-token: write` for both production and canary `--tag next` tags. | **`APPLIED` (Docs Verified)** |
| `P251-COR-012` | `P251-FND-012`–`014` | E (Cross-Doc Sync) | `01-`, `03-`–`05-`, `07-`, `19-`–`20-`, `23-`–`26-`, `30-`, `37-` | Qualified `Q-002`, `Q-003`, `Q-019` in `EVRA-DOC-073` as `DESIGN_ACCEPTED_PENDING_EXECUTION` with explicit downstream deps; removed conflicting `8-package`, `tsup`, `Storybook`, and `headless-native` primary wording from `01-`–`20-`; bumped reconciled doc versions and synced `23-`–`37-` cleanly (`EVRA-DOC-063`–`072` historical audit logs & `078`–`083` untouched). | **`APPLIED` (Docs Verified)** |

---

## 2. Modified Documentation Inventory

| Document ID | File | Previous Ver | New Ver | Summary of Reconciliation |
|---|---|---|---|---|
| `EVRA-ADR-002` | [ADR-002](../adr/ADR-002-runtime-compatibility-floors-and-peer-dependencies.md) | `1.2.0` | `1.3.0` | Bounded Native `>=0.74 <0.78`, `Verified: NONE`, bare RN vs. Expo `51`/`52`, Next `14`/`15`, multi-engine Playwright, per-cell promotion. |
| `EVRA-ADR-005` | [ADR-005](../adr/ADR-005-native-styling-and-theme-resolution-engine.md) | `1.2.0` | `1.3.0` | Inert `display: contents` fallback bans, two-phase SSR pre-hydration (`useSyncExternalStore`/CSP/`JSON.stringify`), bijective `themeCacheKey`. |
| `EVRA-ADR-009` | [ADR-009](../adr/ADR-009-build-distribution-esm-cjs-and-package-exports.md) | `1.2.0` | `1.3.0` | Retained Rollup+PostCSS+`tsc`, matched `"types"`, Metro `react-native`/`main` CJS fallbacks, `Strict-ESM Edge: UNVERIFIED`, `SMK-01`–`12`. |
| `EVRA-ADR-011` | [ADR-011](../adr/ADR-011-versioning-compatibility-and-supply-chain-governance.md) | `1.2.0` | `1.3.0` | Decision A `Changesets` grouping + `8` scenarios, `4`-tier `THIRD_PARTY_NOTICES`/peers, hardened Gates 1–3 (`id-token: write` isolation). |
| `EVRA-DOC-037` | [01-PHASE-02-OVERVIEW.md](../01-PHASE-02-OVERVIEW.md) | `1.0.0` | `1.1.0` | Updated inventory/ledger stale `8-package` & `tsup` wording; preserved entry provenance. |
| `EVRA-DOC-039` | [03-SYSTEM-CONTEXT-AND-BOUNDARIES.md](../03-SYSTEM-CONTEXT-AND-BOUNDARIES.md) | `1.0.0` | `1.1.0` | Replaced `Docs/Storybook` with `apps/docs` (Storybook excluded per `EVRA-ADR-010` `ACCEPTED`). |
| `EVRA-DOC-040` | [04-HIGH-LEVEL-SYSTEM-ARCHITECTURE.md](../04-HIGH-LEVEL-SYSTEM-ARCHITECTURE.md) | `1.0.0` | `1.1.0` | Replaced `@evra-ui/headless-native` & `core -> theme` diagram arrow with `0`-EVRA-dep `core` & `@evra-ui/native/headless`. |
| `EVRA-DOC-041` | [05-MONOREPO-AND-TOOLING-ARCHITECTURE.md](../05-MONOREPO-AND-TOOLING-ARCHITECTURE.md) | `1.0.0` | `1.1.0` | Aligned tree and Mermaid DAG to accepted `7`-package layout (`@evra-ui/native/headless`, zero `headless-native/`). |
| `EVRA-DOC-043` | [07-PACKAGE-DEPENDENCY-AND-BOUNDARY-RULES.md](../07-PACKAGE-DEPENDENCY-AND-BOUNDARY-RULES.md) | `1.2.0` | `1.3.0` | Matched per-condition `"types"`, Metro `resolverMainFields`, `Strict-ESM Edge: UNVERIFIED`, removed stale `headless-native` ESLint note. |
| `EVRA-DOC-045` | [09-WEB-PLATFORM-ARCHITECTURE.md](../09-WEB-PLATFORM-ARCHITECTURE.md) | `1.2.0` | `1.3.0` | Split `Next 14`/`15` & browser engines, `Strict-ESM Edge: UNVERIFIED`, two-phase SSR pre-hydration sync. |
| `EVRA-DOC-046` | [10-NATIVE-PLATFORM-ARCHITECTURE.md](../10-NATIVE-PLATFORM-ARCHITECTURE.md) | `1.2.0` | `1.3.0` | Bounded `>=0.74 <0.78`, bare RN vs. Expo `51`/`52`, Metro `resolverMainFields`, bijective canonical `StyleSheet` key. |
| `EVRA-DOC-051` | [15-THEME-ARCHITECTURE.md](../15-THEME-ARCHITECTURE.md) | `1.2.0` | `1.3.0` | Inert `display: contents` guardrails, two-phase SSR pre-hydration (`useSyncExternalStore`, `nonce`), bijective `themeCacheKey`. |
| `EVRA-DOC-054` | [18-BUILD-AND-DISTRIBUTION-ARCHITECTURE.md](../18-BUILD-AND-DISTRIBUTION-ARCHITECTURE.md) | `1.2.0` | `1.3.0` | Matched `"types"` table, Metro fallback precision, CJS singleton scope vs. `Strict-ESM Edge: UNVERIFIED`, `SMK-01`–`12`. |
| `EVRA-DOC-055` | [19-TESTING-ARCHITECTURE.md](../19-TESTING-ARCHITECTURE.md) | `1.0.0` | `1.1.0` | Updated Native test scope (`@evra-ui/native/headless`) & ratified `EVRA-ADR-010` (`ACCEPTED`). |
| `EVRA-DOC-056` | [20-DOCUMENTATION-ARCHITECTURE.md](../20-DOCUMENTATION-ARCHITECTURE.md) | `1.1.0` | `1.2.0` | Updated `EVRA-ADR-010` status reference from `PROPOSED` to `ACCEPTED`. |
| `EVRA-DOC-057` | [21-VERSIONING-AND-COMPATIBILITY-ARCHITECTURE.md](../21-VERSIONING-AND-COMPATIBILITY-ARCHITECTURE.md) | `1.2.0` | `1.3.0` | Implemented Decision A Changesets groups, `4`-tier attribution, hardened Gates 1–3, & bounded per-cell compatibility. |
| `EVRA-DOC-058` | [22-ARCHITECTURE-SECURITY-AND-RISK-REVIEW.md](../22-ARCHITECTURE-SECURITY-AND-RISK-REVIEW.md) | `1.1.0` | `1.2.0` | Aligned `ARSK-001`–`008` and supply-chain/provenance controls to `v1.3.0` ADRs & Decision A/B. |
| `EVRA-DOC-059` | [23-ARCHITECTURE-REQUIREMENTS-TRACEABILITY.md](../23-ARCHITECTURE-REQUIREMENTS-TRACEABILITY.md) | `1.1.0` | `1.2.0` | Referenced `SMK-01`–`12` (`Strict-ESM Edge: UNVERIFIED`) while preserving `186`/`186` statuses verbatim. |
| `EVRA-DOC-060` | [24-ARCHITECTURE-VALIDATION-AND-ACCEPTANCE.md](../24-ARCHITECTURE-VALIDATION-AND-ACCEPTANCE.md) | `1.2.0` | `1.3.0` | Revalidated `AVA-006` and `AVA-008` for Phase 02.5.2 `v1.3.0` deliverables. |
| `EVRA-DOC-061` | [25-PHASE-02-COMPLETION-AND-REVIEW-REPORT.md](../25-PHASE-02-COMPLETION-AND-REVIEW-REPORT.md) | `1.2.0` | `1.3.0` | Synchronized ADR summaries (`v1.3.0`) & `Q-002`/`003`/`019` downstream pending wording. |
| `EVRA-DOC-062` | [26-ARCHITECTURE-DECISION-RECORDS.md](../26-ARCHITECTURE-DECISION-RECORDS.md) | `1.2.0` | `1.3.0` | Synchronized Master ADR Index entries & `SRC-002` `L517` supersession row to `v1.3.0`. |
| `EVRA-DOC-066` | [30-ARCHITECTURE-RISK-AND-ISSUE-REGISTER.md](../30-ARCHITECTURE-RISK-AND-ISSUE-REGISTER.md) | `1.2.0` | `1.3.0` | Updated inherited `ARSK-001`–`008` row for `v1.3.0` ADRs & `Strict-ESM Edge: UNVERIFIED`. |
| `EVRA-DOC-073` | [37-ADR-MAINTAINER-DECISION-REGISTER.md](../37-ADR-MAINTAINER-DECISION-REGISTER.md) | `1.1.0` | `1.2.0` | Updated register, history log, `Q-001`–`021` ledger (`Q-002`/`003`/`019` qualified), `DVG-002`–`008`, and Briefs `02`, `05`, `09`, `11` (`Status: PROPOSED`). |

---

## 3. Review History
* `2026-12-16` — `1.0.0` (`IN_REVIEW`): Authored complete `P251-COR-001`–`012` reconciliation record.
