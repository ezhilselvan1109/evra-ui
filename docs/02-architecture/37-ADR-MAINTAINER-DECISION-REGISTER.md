# ADR Maintainer Decision Register (Phase 02.3)

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-073` |
| **Title** | ADR Maintainer Decision Register (Phase 02.3) |
| **Version** | `1.5.0` |
| **Status** | `APPROVED` *(Maintainer Approved — `Ezhil`, `2026-12-17`; All `11` ADRs `ACCEPTED`)* |
| **Owner** | Principal Software Architect & Documentation Governance Lead |
| **Reviewer** | Maintainer (`Ezhil` — Approved `2026-12-17`) |
| **Created Date** | `2026-12-16` |
| **Updated Date** | `2026-12-17` |
| **Purpose** | Record explicit Maintainer (`Ezhil`) rulings (`ACCEPT`, `REVISE`, `REJECT`) across all `11` Architecture Decision Records (`EVRA-ADR-001`–`011`), track disposition of Phase 00 open questions `Q-001`–`Q-021`, log decision history, and preserve downstream runtime verification gates independently of ADR acceptance. |
| **Scope** | Complete ADR decision ledger, `Q-001`–`Q-021` question reconciliation, 20-element ADR decision briefs (`ADR-001`–`ADR-011`), and Section 15 downstream verification gates. |
| **Related Documents** | [26-ARCHITECTURE-DECISION-RECORDS.md](./26-ARCHITECTURE-DECISION-RECORDS.md), [29-ADR-REVIEW-AND-DECISION-MATRIX.md](./29-ADR-REVIEW-AND-DECISION-MATRIX.md), [30-ARCHITECTURE-RISK-AND-ISSUE-REGISTER.md](./30-ARCHITECTURE-RISK-AND-ISSUE-REGISTER.md), [36-PHASE-02-2-COMPLETION-AND-REVIEW-REPORT.md](./36-PHASE-02-2-COMPLETION-AND-REVIEW-REPORT.md), [05-ASSUMPTIONS-AND-CONSTRAINTS.md](../00-overview/05-ASSUMPTIONS-AND-CONSTRAINTS.md), [22-PHASE-01-FORMAL-APPROVAL-RECORD.md](../01-requirements/22-PHASE-01-FORMAL-APPROVAL-RECORD.md) |
| **Related Requirements** | `FR-001`–`048`, `CBR-001`–`016`, `TSR-001`–`016`, `NFR-001`–`030`, `PLR-001`–`018`, `A11Y-001`–`020`, `DXR-001`–`014`, `DTR-001`–`014`, `RCR-001`–`010` |

---

## 1. Governance Authority & Decision Protocol

* **Maintainer Decision Authority:** `Ezhil` (`MANUAL` gate). Agent recommendations below represent technical analysis only and carry **zero approval authority**.
* **Allowed Rulings:** `ACCEPT`, `REVISE`, or `REJECT`. Before explicit rulings are recorded, every ADR retains **`Status: PROPOSED`** and Maintainer Decision = **`PENDING`**.
* **Review Grouping (Section 7 Protocol):**
  * **Group 1 — Platform and Package Foundations:** `EVRA-ADR-001`, `EVRA-ADR-002`, `EVRA-ADR-003`
  * **Group 2 — Styling and Theme:** `EVRA-ADR-004`, `EVRA-ADR-005`, `EVRA-ADR-006`
  * **Group 3 — Public APIs and Accessibility:** `EVRA-ADR-007`, `EVRA-ADR-008`
  * **Group 4 — Build and Governance:** `EVRA-ADR-009`, `EVRA-ADR-010`, `EVRA-ADR-011`

---

## 2. Maintainer ADR Decision Register (`EVRA-ADR-001`–`011`)

| ADR | Title | Proposed decision | Maintainer decision | Rationale | Date | Status |
|---|---|---|---|---|---|---|
| [`EVRA-ADR-001`](./adr/ADR-001-monorepo-package-naming-and-topology.md) | Monorepo Package Naming (`@evra-ui/*`) and Consolidated 7-Package Topology (with 8-Package Alternative) | Option C: `@evra-ui/*` scope, zero-EVRA-dep `@evra-ui/core`, 7-pkg layout with `@evra-ui/native/headless` subpath (Option D standalone `headless-native` noted) | **`ACCEPT`** | 7-package architecture; Native headless isolation through `@evra-ui/native/headless`. | `2026-12-16` | **`ACCEPTED`** |
| [`EVRA-ADR-002`](./adr/ADR-002-runtime-compatibility-floors-and-peer-dependencies.md) | Platform-Split Runtime Compatibility Floors, Unified Icons Peer Contract & Per-Cell Promotion (`Node.js`, `React`, `Next.js`, `React Native`, `Expo`) | Option A (`v1.4.1`): Verified (`NONE`) vs. Unified `@evra-ui/icons` (`react: ^18.2.0 \|\| ^19.0.0` + optional `react-native-svg >=15.0.0`, `"browser"` before `"react-native"`) vs. Targeted (`Web 18.2\|\|19 / Next 14 [R18] & 15 [R18/19] / Chromium-Firefox-WebKit`; `Native 18.2 / RN >=0.74 <0.78 / bare RN vs. Expo 51–52`; `Node >=20.11`) vs. Unverified; per-cell 4-gate promotion | **`ACCEPT`** | Accepted `v1.4.1` per Phase 02.5.7 review ([EVRA-DOC-106](./phase-02-5-7/70-PHASE-02-5-7-ADR-002-MAINTAINER-REVIEW.md)); `0` blocking findings, `P257-FND-001` (`LOW`); `Officially Supported (VERIFIED) = NONE` & Per-Cell 4-Gate CI Smoke retained. | `2026-12-17` | **`ACCEPTED`** |
| [`EVRA-ADR-003`](./adr/ADR-003-selective-hybrid-component-architecture.md) | Selective Hybrid Component Classification Enforcement & Registry Normalization | Option B: Tier-bounded `@evra-ui/core` vs. `headless-web`/`native/headless` vs. styled shells + `Q-020` 3-tier registry enum | **`ACCEPT`** | 3-tier selective hybrid (`STYLED_ONLY`, `STYLED_WITH_BASIC_BEHAVIOR`, `HEADLESS_AND_STYLED`); every spec must document classification rationale. | `2026-12-16` | **`ACCEPTED`** |
| [`EVRA-ADR-004`](./adr/ADR-004-web-styling-and-css-distribution.md) | Web CSS Modules Compilation (`Rollup + PostCSS`), `--evra-*` Scoping, `@layer evra` & CSS Distribution | Option B: Precompiled `.module.css` inside `@layer evra` + deduplicated `dist/styles.css`, `<comp>.css`, `tokens.css`, opt-in `reset.css` | **`ACCEPT`** | Precompiled CSS Modules, Rollup + PostCSS, unified & component CSS exports, `@layer evra`; CSS deduplication/import must be verified downstream. | `2026-12-16` | **`ACCEPTED`** |
| [`EVRA-ADR-005`](./adr/ADR-005-native-styling-and-theme-resolution-engine.md) | Static Root SSR Helper, Consumer Pre-Hydration Script, Closed-Allowlist Subtree Fallback & Strict 6-Case Array Native Engine | Option C (`v1.5.0`): `@evra-ui/react/server` `getRootThemeProps(mode, theme?)` + `target="document"` / `getThemeProps()` + closed allowlist `{ children, theme, mode, target, defaultMode }` on `display:contents`; consumer `<script dangerouslySetInnerHTML>` + no-JS CSS fallback; 14-case `serializeThemeKey()` throwing `TypeError` on sparse holes `!(i in arr)` & dense `undefined` + JSON tuple | **`ACCEPT`** | Accepted `v1.5.0` per Phase 02.5.7 review ([EVRA-DOC-107](./phase-02-5-7/71-PHASE-02-5-7-ADR-005-MAINTAINER-REVIEW.md)); `0` blocking findings, `P257-FND-002` (`LOW`); serializer, SSR/hydration, AX & Native `NFR-002` `TARGET_PENDING` gates retained. | `2026-12-17` | **`ACCEPTED`** |
| [`EVRA-ADR-006`](./adr/ADR-006-design-token-architecture-and-layers.md) | Three-Layer Design-Token Hierarchy & Single-Owner Contrast Validation | Option C: Layer 1/2 in `@evra-ui/tokens`, Layer 3 `--evra-<comp>-*` local in `react`/`native`, canonical `calculateContrastRatio` in `@evra-ui/theme` | **`ACCEPT`** | 3-layer token ownership; contrast calc in `@evra-ui/theme`; clearly distinguish calculation, validation policy, CI checks & runtime custom-theme validation. | `2026-12-16` | **`ACCEPTED`** |
| [`EVRA-ADR-007`](./adr/ADR-007-component-api-composition-events-and-polymorphism.md) | Platform-Idiomatic Events (`onClick`/`onPress`), `sx` Exclusion, Compound/Slot Composition & Bounded Polymorphism | Option 1B/2B/3B: Reject `sx`, Web `onClick` / Native `onPress` + shared `onChange`/`onOpenChange`/`onValueChange`, bounded compound/slot composition | **`ACCEPT`** | Exclude `sx`; Web `onClick`, Native `onPress`, shared state callbacks; bounded compound/slot composition; require component API & platform-diff docs. | `2026-12-16` | **`ACCEPTED`** |
| [`EVRA-ADR-008`](./adr/ADR-008-accessibility-architecture-wcag-2-2-aa-and-native.md) | Cross-Platform Accessibility Adapter Architecture (`WCAG 2.2 Level AA` Web & VoiceOver/TalkBack Native) | Option B: Platform accessibility adapters (`2.4.11`/`2.5.7`/`2.5.8` Web + VoiceOver/TalkBack Native) & 3-stage verification (`DEC-P1-001`) | **`ACCEPT`** | Platform-separated a11y adapters, 3-stage verification, component-level a11y specs & manual verification; preserve `A11Y-011`, `A11Y-017`, `A11Y-019` as `PROPOSED`. | `2026-12-16` | **`ACCEPTED`** |
| [`EVRA-ADR-009`](./adr/ADR-009-build-distribution-esm-cjs-and-package-exports.md) | Build Pipeline, Format-Native `"types"`, Dynamic `_internal/context.cjs`, Web-First Icons & `Strict-ESM Edge: UNVERIFIED` | Option 1B/2C/3B (`v1.5.0`): Rollup+PostCSS+`tsc`, format-native `.d.mts`/`.d.cts` + `_shared/*.types.d.cts` (`TS1479`-free), Web-first `@evra-ui/icons` (`"browser"` before `"react-native"`) + Metro fallbacks, dynamic chunk-relative `_internal/context.cjs` + Vite subpath pre-bundling, **`Strict-ESM Edge: UNVERIFIED`** (`Decision B`), `./server` vs. `'use client'`, `SMK-01`–`12` | **`ACCEPT`** | Accepted `v1.5.0` per Phase 02.5.7 review ([EVRA-DOC-108](./phase-02-5-7/72-PHASE-02-5-7-ADR-009-MAINTAINER-REVIEW.md)); `0` blocking findings, `P257-FND-003` (`LOW`); `Strict-ESM Edge = UNVERIFIED` (`SMK-12`) & `SMK-01`–`11` tarball gates retained. | `2026-12-17` | **`ACCEPTED`** |
| [`EVRA-ADR-010`](./adr/ADR-010-testing-documentation-and-ci-verification-architecture.md) | Multi-Layer Verification Stack, Unified `apps/docs` Portal & CI Pipeline | Option B: `Vitest` (Node/Web) + `Jest/jest-expo/RNTL` (Native) + `Playwright` + `vitest-axe` + `apps/docs` (no core Storybook) + GitHub Actions CI | **`ACCEPT`** | Vitest, Jest+jest-expo+RNTL, Playwright, `apps/docs` core portal, no mandatory Storybook, pending benchmarks (`DEC-P1-002`), require consumer smoke tests. | `2026-12-16` | **`ACCEPTED`** |
| [`EVRA-ADR-011`](./adr/ADR-011-versioning-compatibility-and-supply-chain-governance.md) | Decision A `Changesets` Grouping (`updateInternalDependencies: "minor"`), Unified `10`-Scenario Matrix & Gates 1–3 | Option C (`v1.5.0`): `fixed` `[tokens, theme, core]`, Web `linked` `[headless-web, react]`, independent `native` & `icons` (`0` Foundation runtime deps, `workspace:^` + **`updateInternalDependencies: "minor"`** + `0.1.0+`, authoritative `10`-scenario matrix matching `EVRA-DOC-091` & `EVRA-DOC-102`), `THIRD_PARTY_NOTICES` vs. external deps/peers, Gates 1–3 | **`ACCEPT`** | Accepted `v1.5.0` per Phase 02.5.7 review ([EVRA-DOC-109](./phase-02-5-7/73-PHASE-02-5-7-ADR-011-MAINTAINER-REVIEW.md)); `0` blocking findings, `P257-FND-004` (`LOW`); isolated `changeset version` fixture & Gate 1–3 CI tests retained. | `2026-12-17` | **`ACCEPTED`** |

---

## 3. Decision History Log

| Timestamp / Revision | ADR(s) | Event | Authority | Notes |
|---|---|---|---|---|
| `2026-12-16` (`v1.0.0`) | `EVRA-ADR-001`–`011` | Initial ADR proposals authored (`PROPOSED`) | Architect | Phase 02 submission (`4b34440`). |
| `2026-12-16` (`v1.1.0`) | `EVRA-ADR-001`–`011` | Refined for `FND-001`–`013` and 20-element template (`PROPOSED`) | Architect | Phase 02.2 correction pass (`883c55f`). |
| `2026-12-16` (`Phase 02.3`) | `EVRA-ADR-001`–`011` | Register initialized at `PENDING` (`990bf76`); Maintainer `Ezhil` ruled **`7 ACCEPT`** (`ADR-001`, `003`, `004`, `006`, `007`, `008`, `010`) and **`4 REVISE`** (`ADR-002`, `005`, `009`, `011`) | `Ezhil` | Explicit Maintainer Phase 02.3 rulings recorded. |
| `2026-12-16` (`Phase 02.4`) | `ADR-002`, `005`, `009`, `011` | Revised to `v1.2.0` (`PROPOSED`) addressing Phase 02.3 `REVISE`; `7` accepted ADRs preserved as `ACCEPTED` (`ab50cb6`) | Architect (`Phase 02.4`) | Committed at `ab50cb6` before independent Phase 02.5.1 audit. |
| `2026-12-16` (`Phase 02.5.1` -> `02.5.2`) | `ADR-002`, `005`, `009`, `011` | Phase 02.5.1 audit logged `14` findings (`a975886`); Phase 02.5.2 applies Maintainer **Decision A** & **Decision B** (`v1.3.0`, `Status: PROPOSED`) (`93e8393`) | Architect + `Ezhil` Decisions A & B | Committed at `93e8393` before independent Phase 02.5.3 review. |
| `2026-12-16` (`Phase 02.5.3` -> `02.5.4`) | `ADR-002`, `005`, `009`, `011` + `EVRA-DOC-037`..`096` | Phase 02.5.3 external review ruled `CORRECTIONS_REQUIRED` (`P253-FND-001`–`011`); Phase 02.5.4 upgraded the `4` `REVISE` ADRs to **`v1.4.0` (`Status: PROPOSED`)** (`ea9b2c7`) | Architect (`Phase 02.5.4`) | Committed at `ea9b2c7` prior to Phase 02.5.5 independent maintainer review. |
| `2026-12-17` (`Phase 02.5.5` -> `02.5.6`) | `ADR-002` (`v1.4.1`), `ADR-005`/`009`/`011` (`v1.5.0`) + `EVRA-DOC-097`–`104` | Phase 02.5.5 maintainer review ruled `REQUIRES_CORRECTIONS` (`P255-FND-001`–`010`); Phase 02.5.6 applied all 10 fixes and reached `READY_FOR_MAINTAINER_REVIEW` (`01d4795`) | Architect (`Phase 02.5.6`) | Committed at `01d4795` prior to Phase 02.5.7 final review. |
| `2026-12-17` (`Phase 02.5.7`) | `ADR-002` (`v1.4.1`), `ADR-005`/`009`/`011` (`v1.5.0`) + `EVRA-DOC-105`–`112` | Independent final review logged `0` blocking findings (`4` `LOW`, `2` `INFO`) and recommended **`ACCEPT`** on all four revised ADRs (`READY_FOR_MAINTAINER_DECISIONS`) (`f471181`) | Review Auditor (`Phase 02.5.7`) | Committed at `f471181` prior to formal Phase 02.8 Maintainer rulings. |
| `2026-12-17` (`Phase 02.8`) | `ADR-002` (`v1.4.1`), `ADR-005` (`v1.5.0`), `ADR-009` (`v1.5.0`), `ADR-011` (`v1.5.0`) + Phase 02 Approval | Maintainer (`Ezhil`) issued **`ACCEPT`** on all `4` remaining ADRs (**`11`/`11` `ACCEPTED`**) and granted **formal Phase 02 Architecture Approval** (`EVRA-DOC-113`–`119`), preserving `Officially Supported = NONE`, `Strict-ESM Edge = UNVERIFIED`, `TEST_PENDING`/`TARGET_PENDING` gates, and Phase 03 M1 separate authorization checkpoint | `Ezhil` (`Maintainer`) | Local uncommitted approval records over `f471181` awaiting separate Git commit/push & Phase 03 M1 authorization. |

---

## 4. Open Question Reconciliation Ledger (`Q-001`–`Q-021`)

*(Preserves all decisions in [05-ASSUMPTIONS-AND-CONSTRAINTS.md](../00-overview/05-ASSUMPTIONS-AND-CONSTRAINTS.md) Sec. 5. Following `Phase 02.8` acceptance of all `11` ADRs, architectural design choices for ADR-linked questions are **`DESIGN_ACCEPTED_PENDING_EXECUTION`**, while downstream Phases 03–07 runtime, CI, and packaging execution remain pending.)*

| Question ID | Original Question Summary | Related ADR(s) | Related Requirement(s) | Current Status | Maintainer Decision | Architectural Disposition & Remaining Downstream Dependency | Deferred Phase (If Any) |
|---|---|---|---|---|---|---|---|
| `Q-001` | Minimum supported React & React Native versions | `EVRA-ADR-002` | `PLR-001`, `PLR-008`, `NFR-011` | `DESIGN_ACCEPTED_PENDING_EXECUTION` | **`ACCEPT`** (`ADR-002` `v1.4.1` `ACCEPTED`) | Unified `@evra-ui/icons` + bounded targeted ranges (`RN >=0.74 <0.78`, `React ^18.2`), `Officially Supported = NONE`; per-cell CI smoke (`SMK-01`–`11`) pending | Phases 06–07 (`RCR-008`) |
| `Q-002` | Official workspace package naming (`@evra-ui/*` replacing `@ez-ui/*`) | `EVRA-ADR-001` | `PLR-017`, `DXR-001`, `DXR-002` | `DESIGN_ACCEPTED_PENDING_EXECUTION` | **`ACCEPT`** (`ADR-001` `ACCEPTED`) | Architectural scope `@evra-ui/*` accepted (`Ezhil`, `2026-12-16`); npm registry ownership & Phase 05 `package.json` publication remain pending | Phases 05–07 |
| `Q-003` | Package boundaries & headless API granularity | `EVRA-ADR-001`, `003`, `006`, `008` | `FR-009`, `FR-039`, `NFR-005`, `NFR-008`, `NFR-018`, `PLR-014`, `PLR-017` | `DESIGN_ACCEPTED_PENDING_EXECUTION` | **`ACCEPT`** (`ADR-001`/`003`/`006`/`008` `ACCEPTED`) | Architectural design accepted (`7`-pkg + `@evra-ui/native/headless`, `3`-tier model, contrast owner); Phase 03 M1 catalogue & Phase 05 TS/ESLint boundary checks remain pending | Phases 03 & 05 |
| `Q-004` | Disposition of `SRC-002` web-only architecture proposals | `EVRA-ADR-001`, `007`, `009`, `010` | `FR-046`–`048`, `DXR-001`–`002` | `DESIGN_ACCEPTED_PENDING_EXECUTION` | **`ACCEPT`** (`001`/`007`/`009` `v1.5.0`/`010` `ACCEPTED`) | Packages/`sx`/Storybook/Vitest + `Rollup + PostCSS + tsc`, format-native `.d.mts`/`.d.cts` + `_shared/*.types.d.cts`, dynamic `_internal/context.cjs`, & `Strict-ESM Edge: UNVERIFIED` accepted; `SMK-01`–`12` pending | Phases 05–06 |
| `Q-005` | Defer authoring/validating 50 component categories (`01–50`) | `—` *(Approved Phase 00.8)* | `FR-043`, `NFR-007` | **`APPROVED_DEFERRAL`** | `APPROVED` (Option A, `2026-12-16`) | `EVRA-DOC-006` Sec. 6; `EVRA-DOC-013` remains `BLOCKED`; Phase 03 M1 unauthorized | **Phase 03 M1** (`docs/03-component-catalogue/`) |
| `Q-006` | CI/CD & automated validation pipeline implementation | `EVRA-ADR-010` | `NFR-023`, `NFR-028`, `DTR-014`, `RCR-009` | `DESIGN_ACCEPTED_PENDING_EXECUTION` | **`ACCEPT`** (`ADR-010` `ACCEPTED`) | Pipeline architecture accepted (`Ezhil`, `2026-12-16`); CI workflow implementation deferred to Phase 06 | **Phase 06** (`06-engineering-process/`) |
| `Q-007` | Reference OSS composition/polymorphism patterns (Radix/MUI/Base UI) | `EVRA-ADR-007` | `FR-002` (`PROPOSED`), `CBR-008` (`PROPOSED`), `CBR-011` (`PROPOSED`) | `DESIGN_ACCEPTED_PENDING_EXECUTION` | **`ACCEPT`** (`ADR-007` `ACCEPTED`) | Bounded compound/slot composition accepted (`Ezhil`, `2026-12-16`); `FR-002`/`CBR-008`/`CBR-011` stay `PROPOSED` until Phase 04 spec review | Phase 04 (spec application) |
| `Q-008` | Local `.flowpilot/` task manifest conventions | `—` | `—` | `DEFERRED` | `NOT_IN_PHASE_02_SCOPE` | Preserved untouched for planning phases | **Phases 06–07** |
| `Q-009` | Third-party dependency & SPDX license policy beyond MIT | `EVRA-ADR-011` | `NFR-014` | `DESIGN_ACCEPTED_PENDING_EXECUTION` | **`ACCEPT`** (`ADR-011` `v1.5.0` `ACCEPTED`) | Decision A, **`updateInternalDependencies: "minor"`** + `0.1.0+`, unified `10` scenarios, `4`-tier `THIRD_PARTY_NOTICES`/peers, & Gates 1–3 accepted; CI fixture & audit enforcement pending | Phase 05+ CI audit |
| `Q-010` | Public export granularity (root barrel vs. subpaths & platform entries) | `EVRA-ADR-009` | `FR-005`, `FR-048`, `PLR-012`, `PLR-017`, `DXR-002` | `DESIGN_ACCEPTED_PENDING_EXECUTION` | **`ACCEPT`** (`ADR-009` `v1.5.0` `ACCEPTED`) | Format-native `.d.mts`/`.d.cts` + `_shared/*.types.d.cts`, Web-first `"browser"` -> `"react-native"` + `./native` icons, root `"."` vs. `"./server"`, Metro fallbacks accepted; `SMK-01`–`12` pending | Phases 05–06 (`attw`/smoke) |
| `Q-011` | Minimum Node.js runtime baseline (`engines.node`) | `EVRA-ADR-002` | `PLR-018`, `NFR-011` | `DESIGN_ACCEPTED_PENDING_EXECUTION` | **`ACCEPT`** (`ADR-002` `v1.4.1` `ACCEPTED`) | Targeted `>=20.11.0` LTS (`Node 20`/`22` cells) separated from `Officially Supported = NONE` | Phase 05 setup |
| `Q-012` | Supported Next.js & Expo compatibility ranges | `EVRA-ADR-002` | `FR-037`–`038`, `PLR-002`, `PLR-005`, `PLR-009`, `DXR-014` | `DESIGN_ACCEPTED_PENDING_EXECUTION` | **`ACCEPT`** (`ADR-002` `v1.4.1` `ACCEPTED`) | Unified `@evra-ui/icons` (`"browser"`-first) + split `Next 14 (R18)` vs. `Next 15 (R18/R19)`, `Chromium`/`Firefox`/`WebKit`, bare RN `0.74–0.77` vs. `Expo 51`/`52` accepted; per-cell promotion pending | Phases 05–07 |
| `Q-013` | ESM vs. CommonJS distribution & Context protection | `EVRA-ADR-009` | `FR-046`, `NFR-012`, `NFR-017`, `PLR-012`, `PLR-015` | `DESIGN_ACCEPTED_PENDING_EXECUTION` | **`ACCEPT`** (`ADR-009` `v1.5.0` `ACCEPTED`) | Format-native `.d.mts`/`.d.cts` + `_shared/*.types.d.cts`, dynamic chunk-relative `_internal/context.cjs` (`preserveModules: true`) + Vite subpath pre-bundling, & **`Strict-ESM Edge: UNVERIFIED`** (`Decision B`) accepted; `SMK-04`–`12` pending | Phase 05–06 (`SMK-04`–`12`) |
| `Q-014` | CSS distribution & CSS Modules + CSS Variables consumption | `EVRA-ADR-004`, `006`, `009` | `FR-031`, `TSR-007`–`008`, `NFR-016` (`PROPOSED`) | `DESIGN_ACCEPTED_PENDING_EXECUTION` | **`ACCEPT`** (`004`, `006`, `009` `v1.5.0` `ACCEPTED`) | Precompiled CSS Modules + `@layer evra` + `"sideEffects": ["./dist/**/*.css"]` design accepted; CI deduplication verification (`DVG-005`, `SMK-09`) pending | Phases 05–06 (`DVG-005`) |
| `Q-015` | Separated Web CSS-var vs. Native `StyleSheet` theme delivery | `EVRA-ADR-005`, `006` | `FR-028`–`032`, `TSR-003`–`006`, `TSR-009`, `PLR-006`, `NFR-002` | `DESIGN_ACCEPTED_PENDING_EXECUTION` | **`ACCEPT`** (`ADR-005` `v1.5.0` & `006` `ACCEPTED`) | `getRootThemeProps()`, consumer `<script>` + no-JS fallback, strict closed allowlist `{ children, theme, mode, target, defaultMode }`, & 6-case array `serializeThemeKey()` + JSON tuple accepted; `DVG-004`/`007`/`008` pending | Phases 05–06 (`DVG-004`/`007`) |
| `Q-016` | Build & transpilation tools inside Turborepo | `EVRA-ADR-009` | `NFR-009`, `NFR-015` (`PROPOSED`), `NFR-017`, `PLR-012`, `DXR-012` | `DESIGN_ACCEPTED_PENDING_EXECUTION` | **`ACCEPT`** (`ADR-009` `v1.5.0` `ACCEPTED`) | `Rollup + PostCSS + tsc` retained, format-native declarations + `_shared/*.types.d.cts`, dynamic `_internal/context.cjs`, & `SMK-01`–`12` smoke specs accepted; `tooling/` implementation pending | **Phase 05** config setup |
| `Q-017` | Cross-platform & accessibility testing runner stack | `EVRA-ADR-008`, `010` | `NFR-019`–`020`, `NFR-027`–`028`, `DTR-008`–`012` | `DESIGN_ACCEPTED_PENDING_EXECUTION` | **`ACCEPT`** (`008`, `010`) | Vitest + Jest/`jest-expo`/RNTL + Playwright (`Chromium`/`Firefox`/`WebKit`) + manual a11y + `apps/docs` accepted (`Ezhil`, `2026-12-16`); runtime tests Phase 06 | **Phase 06** harness execution |
| `Q-018` | Git `dev/*` -> `main` branch protection & release automation rules | `—` | `—` | `DEFERRED` | `NOT_IN_PHASE_02_SCOPE` | Preserved untouched for process/release phases | **Phases 06–07** |
| `Q-019` | Exclude `SRC-002` `sx` prop & standardize Web `onClick` / Native `onPress` | `EVRA-ADR-007` | `TSR-010`, `CBR-005` | `DESIGN_ACCEPTED_PENDING_EXECUTION` | **`ACCEPT`** (`ADR-007` `ACCEPTED`) | Architectural rule (`no sx`, `onClick`/`onPress`, shared state callbacks) accepted (`Ezhil`, `2026-12-16`); Phase 04 `CBR-015` component API specs remain pending | Phase 04 `CBR-015` specs |
| `Q-020` | Replace `SRC-003` `ComponentLayer` enum with 3-tier classification | `EVRA-ADR-003` | `FR-001`, `FR-045` (`PROPOSED`) | `DESIGN_ACCEPTED_PENDING_EXECUTION` | **`ACCEPT`** (`ADR-003` `ACCEPTED`) | Classification model accepted; actual component registry authored downstream in Phase 03/05 | **Phase 03 / Phase 05** |
| `Q-021` | Exclude `ProductCard` (`EVRA-DOC-009`) & scope `FR-021` (`DEFERRED`) complex widgets | `—` *(Preserved)* | `FR-019`, `FR-021` (`DEFERRED`), `CBR-007` | `DEFERRED` | `NOT_IN_PHASE_02_SCOPE` | Preserved deferred per Phase 00–01 baseline | **Phase 03 M1+** (`03-component-catalogue/`) |

---

## 5. Downstream Verification Gates Independent of ADR Acceptance (Section 15)

Acceptance of an ADR authorizes its **architectural design direction** — it does **not** certify runtime compliance. The following 8 gates remain mandatory downstream verification items:

| Gate ID | Verification Item | Linked Docs / ADRs | Target Phase(s) | Current Verification Status |
|---|---|---|---|---|
| `DVG-001` | Eight `TARGET_PENDING` benchmark metrics (`NFR-001`, `002`, `009`, `015`–`017`, `027`, `DTR-009`) via `DEC-P1-002` 4-step PR process | `EVRA-DOC-021`, `055`, `ADR-004`, `005`, `009`, `010` | **Phases 05–06** | `NOT_EXECUTED` (`TARGET_PENDING`) |
| `DVG-002` | Runtime CI (`GitHub Actions` + `Turborepo`) and packed tarball smoke builds (`SMK-01`–`05`: `attw` `node16`/`esmOnly`/`bundler`, `.mjs`/`.cjs`, strict TS `skipLibCheck: false`, zero-source check) | `EVRA-DOC-041`, `054`, `055`, `080`, `ADR-009`, `010` | **Phases 05–06** | `NOT_EXECUTED` |
| `DVG-003` | Bare RN `0.74–0.77` + Expo SDK `51`/`52` Metro builds (`SMK-10`–`11`: `packageExports: false` & `true`, `"react-native"`/`"main"` CJS fallbacks) | `EVRA-DOC-046`, `057`, `080`, `ADR-002`, `009` | **Phases 05–07** | `NOT_EXECUTED` (Docs `2026-12-16` only) |
| `DVG-004` | Next.js `14` (`R18`) & `15` (`R18`/`19`) App RSC (`./server` vs. `'use client'`) + Pages SSR two-phase hydration + `Chromium`/`Firefox`/`WebKit` (`SMK-07`–`08`) | `EVRA-DOC-045`, `054`, `080`, `ADR-002`, `005`, `009` | **Phases 05–07** | `NOT_EXECUTED` (Docs `2026-12-16` only) |
| `DVG-005` | Precompiled CSS deduplication (`dist/styles.css`), per-component `.css`, `"sideEffects"`, and `@layer evra` override precedence (`SMK-09`) | `EVRA-DOC-049`, `054`, `080`, `ADR-004`, `009` | **Phases 05–06** | `NOT_EXECUTED` |
| `DVG-006` | React Context dual-package singleton verification across Node `import`/`require`, Vite `optimizeDeps`, Next App Router (`SMK-06`), & Strict-ESM Edge readiness (`SMK-12` **`UNVERIFIED`**) | `EVRA-DOC-054`, `080`, `ADR-009` | **Phases 05–06** | `NOT_EXECUTED` (**`Strict-ESM Edge: UNVERIFIED`**) |
| `DVG-007` | Native bijective `themeCacheKey`, bounded LRU `StyleSheet` allocation, RN style-ID growth, & memory profiling (`NFR-002` `TARGET_PENDING`) | `EVRA-DOC-046`, `051`, `ADR-005` | **Phase 06** | `NOT_EXECUTED` |
| `DVG-008` | Automated (`vitest-axe`, `RNTL`, multi-engine `Playwright` `2.4.11`/`2.5.8` + inert `display: contents` AX-tree) & manual NVDA/VoiceOver/TalkBack checks | `EVRA-DOC-052`, `055`, `ADR-005`, `008`, `010` | **Phases 04–06** | `NOT_EXECUTED` (No legal certification claimed) |

---

## 6. Structured ADR Decision Briefs (`ADR-001`–`ADR-011`, All 20 Mandatory Elements)

### Brief 01 — `EVRA-ADR-001` (Review Group 1)
1. **ADR identifier:** `EVRA-ADR-001`
2. **ADR title:** Monorepo Package Naming (`@evra-ui/*`) and Consolidated 7-Package Topology (with 8-Package Alternative)
3. **Current status:** `ACCEPTED`
4. **Problem being solved:** Select official npm scope (`@evra-ui/*` vs. rejected `@ez-ui/*` `CONF-003`), partition Shared vs. Web vs. Native code without the 13-package sprawl of `SRC-003` Sec. 11, isolate `@evra-ui/core` from `@evra-ui/theme`/`tokens` (`FND-004`), and decide whether Native headless utilities should live at `@evra-ui/native/headless` (7 packages) vs. a standalone `@evra-ui/headless-native` npm package (8 packages).
5. **Proposed decision:** Adopt `@evra-ui/*`, decouple `@evra-ui/core` (`0` internal EVRA dependencies), declare `react-native-svg` optional (`peerDependenciesMeta`) in `@evra-ui/icons`, and adopt **Option C (7-package topology consolidating native headless at `@evra-ui/native/headless`)** rather than Option D (8-package split).
6. **Architectural alternatives:** Option A (`SRC-002` 4 web-only `@ez-ui/*` packages — rejected); Option B (`SRC-003` Sec. 11 13-package split — rejected); Option C (7 public packages: `tokens`, `theme`, `core`, `headless-web`, `react`, `native` [with `./headless` subpath], `icons`); Option D (8 public packages adding standalone `@evra-ui/headless-native`).
7. **Advantages:** `pnpm`/TypeScript compiler isolation of DOM vs. RN; `core` carries `0` theme/CSS bloat (`FR-042` `PROPOSED` ready); avoids publishing a thin 8th manifest while `@evra-ui/native/headless` remains subpath-isolated and tree-shakeable; optional `react-native-svg` keeps Web icons lean (`CBR-013`).
8. **Disadvantages:** Unstyled-only Native consumers still install `@evra-ui/native` package metadata to reach `./headless` (mitigated via `"exports"` isolation; promotes cleanly to Option D pre-`1.0` if community demand warrants it); multi-package coordination uses `Changesets`.
9. **Technical risks:** Accidental relative imports bypassing `@evra-ui/native/headless` zero-style isolation; circular intra-monorepo imports if ESLint/TS rules are misconfigured (`ARSK-006`).
10. **Package impact:** Defines all public `packages/*` (`7` in Option C vs. `8` in Option D) and workspace-private `internal/testing` & `tooling/*`. Sets `core` internal EVRA deps = `0`.
11. **Web impact:** Web headless remains a dedicated `@evra-ui/headless-web` package for unstyled WAI-ARIA/FocusScope consumers; Web icons never require `react-native-svg`.
12. **Native impact:** Consolidates `Pressable`/`hitSlop`/`Modal`/`AccessibilityInfo` helpers at `@evra-ui/native/headless` (Option C) depending solely on `@evra-ui/core` + `react-native`, with Option D preserved as a clean fallback.
13. **Build and distribution impact:** Option C simplifies build/Changesets coordination by 1 package manifest while requiring clean subpath bundle isolation (`"./headless"` excluding `StyleSheet`/`theme` chunks) in `EVRA-ADR-009`.
14. **Affected requirements:** Directly: `FR-005`, `FR-046`, `FR-048`, `NFR-005`, `PLR-014`, `PLR-017`, `DXR-002`; Supporting: `FR-003`, `FR-009`, `FR-039`, `NFR-015` (`PROPOSED`/`TARGET_PENDING`), `NFR-017` (`TARGET_PENDING`), `NFR-018`, `DXR-001`; Related: `FR-042` (`PROPOSED`), `CBR-013`, `RCR-007`.
15. **Related open questions:** `Q-002`, `Q-003`, `Q-004`.
16. **Dependencies on other ADRs:** Upstream dependency for `EVRA-ADR-003`, `009`, `011`.
17. **Downstream consequences:** Phase 05 scaffolding materializes `packages/{tokens,theme,core,headless-web,react,native,icons}` (or `+headless-native` if Option D selected).
18. **Agent recommendation:** **`ACCEPT` Option C (`7`-package topology with `@evra-ui/native/headless` subpath and zero-EVRA-dep `@evra-ui/core`)** — minimizes manifest/release churn cleanly while keeping a clear split path to Option D if unstyled RN adoption demands it later. *(Maintainer may select Option D via `REVISE` if standalone `@evra-ui/headless-native` publication is preferred upfront.)*
19. **Maintainer decision:** `ACCEPT` (`2026-12-16` — `Ezhil`)
20. **Maintainer rationale:** Seven-package architecture; Native headless isolation through `@evra-ui/native/headless`.

---

### Brief 02 — `EVRA-ADR-002` (Review Group 1)
1. **ADR identifier:** `EVRA-ADR-002`
2. **ADR title:** Platform-Split Runtime Compatibility Floors & Peer Dependencies (`Node.js`, `React`, `Next.js`, `React Native`, `Expo`)
3. **Current status:** `ACCEPTED`
4. **Problem being solved:** Establish candidate `peerDependencies` and `engines.node` floors across Node.js, React Web, React DOM, Next.js, React Native, Expo SDK, and Metro without conflating Web's React `19` cadence with React Native `0.74`/`0.76`'s React `18` cadence (`FND-002`).
5. **Accepted decision (`v1.4.1`):** **Option A:** Maintain `Officially Supported (VERIFIED)` = `NONE` (`0` cells); unify `@evra-ui/icons` as a single package manifest (`react: "^18.2.0 || ^19.0.0"` + optional `react-native-svg >=15.0.0`, zero hard `react-native` peer, `"browser"`-first exports); `Node.js >=20.11.0` LTS; `TS 5.x`; `@evra-ui/core` `react: ^18.2.0 || ^19.0.0` (`pnpm` non-hoisted isolation); Web `react`/`react-dom: ^18.2.0 || ^19.0.0` with split `Next.js 14 (R18)` & `15 (R18 Pages / R19 App)` + `Chromium`/`Firefox`/`WebKit`; Native `react: ^18.2.0` + bounded `react-native: >=0.74.0 <0.78.0` distinguishing bare `RN 0.74–0.77` CLI from `Expo SDK 51/52`; Strict-ESM Edge & `RN 0.78+`/`Expo 53+` `UNVERIFIED`; per-cell `4`-gate promotion (`P257-FND-001` workspace check retained).
6. **Architectural alternatives:** Option A (Platform-split modern baseline above); Option B (`React 19` / `Next 15` / `RN 0.76` only — drops React 18/Next 14/Expo 51 too early); Option C (Legacy `React 17` / `RN 0.70` / EOL `Node 18` — forces `useId()` polyfills).
7. **Advantages:** Eliminates cross-platform React version mismatch (`FND-002`); removes `useId()` polyfills (`PLR-006`); grounded in `2026-12-16` official docs without fabricating runtime guarantees; keeps React/RN strictly as `peerDependencies`.
8. **Disadvantages:** Requires maintaining `React.forwardRef` wrappers across React 18 compatibility lifetime (`CBR-009`); doubles CI smoke surface across Next.js 14 (`React 18`) and Next.js 15 (`React 19`) plus Expo `51`/`52`.
9. **Technical risks:** Documentation inspection proves version pairing design only — actual runtime compatibility remains unverified until `nextjs-demo`, `expo-demo`, and Metro default (`unstable_enablePackageExports: false`) smoke suites run (`ARSK-001`, `RCR-008`). *(Unverified assumption: whether future RN `0.78+`/Expo `53+` shifts Native React peer to `^19.0.0` cleanly without major breakage.)*
10. **Package impact:** Platform-specific `peerDependencies` manifests per package rather than one copied block.
11. **Web impact:** Supports React `18.2+` and `19.x` apps, Next.js `14.x`/`15.x` App & Pages Routers, guaranteeing built-in `useId()` SSR stability.
12. **Native impact:** Aligns accurately with React `18.2`/`18.3` inside Expo `51` (`RN 0.74`) and `52` (`RN 0.76`), with optional `react-native-svg` isolated in `@evra-ui/icons/native`.
13. **Build and distribution impact:** Requires shipping Metro legacy resolution fallbacks (`"main"`, `"module"`, `"types"`, `"react-native"`) in `EVRA-ADR-009` because RN `0.74`/`0.76` keep `unstable_enablePackageExports` `false` by default.
14. **Affected requirements:** Directly: `PLR-001`, `PLR-002`, `PLR-008`, `PLR-009`, `PLR-018`, `DXR-001`, `RCR-008`; Supporting: `FR-037`, `FR-038`, `FR-047`, `NFR-011`, `PLR-006`, `CBR-009`, `CBR-010`, `CBR-013`; Related: `PLR-012`, `PLR-015`, `RCR-003`.
15. **Related open questions:** `Q-001`, `Q-011`, `Q-012`.
16. **Dependencies on other ADRs:** Tightly coupled with `EVRA-ADR-009` (Metro fallback fields & TS output targets).
17. **Downstream consequences:** `RCR-008` public compatibility tables must list ONLY combinations exercised by CI smoke fixtures.
18. **Agent recommendation:** **`ACCEPT` Option A (`v1.4.1`)** — per Phase 02.5.7 review ([EVRA-DOC-106](./phase-02-5-7/70-PHASE-02-5-7-ADR-002-MAINTAINER-REVIEW.md)): `0` blocking findings, `P257-FND-001` (`LOW`).
19. **Maintainer decision:** **`ACCEPT`** (`2026-12-17` — `Ezhil`, Phase 02.8; supersedes prior `2026-12-16` `REVISE`; Status = **`ACCEPTED`**)
20. **Maintainer rationale:** Formal Maintainer acceptance of `ADR-002` `v1.4.1` based on Phase 02.5.7 (`EVRA-DOC-105`–`112`). `Officially Supported (VERIFIED) = NONE`, `P257-FND-001` (`LOW` workspace check), and Per-Cell 4-Gate CI Smoke (`SMK-01`–`11`, `RCR-008`) remain mandatory downstream gates before claiming version compatibility.

---

### Brief 03 — `EVRA-ADR-003` (Review Group 1)
1. **ADR identifier:** `EVRA-ADR-003`
2. **ADR title:** Selective Hybrid Component Classification Enforcement (`STYLED_ONLY`, `STYLED_WITH_BASIC_BEHAVIOR`, `HEADLESS_AND_STYLED`) & Registry Normalization
3. **Current status:** `ACCEPTED`
4. **Problem being solved:** Enforce Phase 00's selective 3-tier classification operationally across Shared/Web/Native packages, eliminate `SRC-003` Sec. 8 leakage of DOM focus/keyboard into generic headless modules (`REC-013`), and replace `SRC-003` Sec. 4A's incompatible `ComponentLayer` enum (`"styled"|"headless"|"both"`) (`Q-020`).
5. **Proposed decision:** **Option B:** Enforce strict tier-bounded placement (`@evra-ui/core` pure state models `FR-042`; `@evra-ui/headless-web` DOM/ARIA/FocusScope; `@evra-ui/native/headless` RN/Press/Modal adapters **only** for `HEADLESS_AND_STYLED` widgets + reused internal helpers) and standardize Phase 03/05 registry definitions on `STYLED_ONLY | STYLED_WITH_BASIC_BEHAVIOR | HEADLESS_AND_STYLED`.
6. **Architectural alternatives:** Option A (Uniform headless wrappers on every component including static Typography/Dividers — contradicts `EVRA-DOC-005` Sec. 4); Option B (Tier-bounded selective split + `Q-020` normalization).
7. **Advantages:** Eliminates `REC-013` DOM leakage; enables zero-hook `STYLED_ONLY` components to stay Next.js RSC-safe (`@evra-ui/react/server`); aligns proportional testing scopes (`DTR-008`); reconciles `Q-020`.
8. **Disadvantages:** Requires explicit classification justification in every Phase 04 `EVRA-COMP-xxx` spec; adds boundary judgment for borderline controls (`Q-020` registry work still lives in Phase 03/05).
9. **Technical risks:** Spec authors misclassifying stateful widgets as `STYLED_WITH_BASIC_BEHAVIOR`, delaying headless extraction until later breaking changes (`NFR-008`).
10. **Package impact:** Locks separation across `@evra-ui/core` (state/types), `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/react`, and `@evra-ui/native`.
11. **Web impact:** Allows `STYLED_ONLY` components to execute hook-free inside React Server Components (`COR-008`) while isolating interactive ARIA/focus into client modules.
12. **Native impact:** Keeps touch geometry (`hitSlop`), `Pressable`, `Modal` `onRequestClose`, and `AccessibilityInfo` inside RN layers.
13. **Build and distribution impact:** Enables pure Node testing of `@evra-ui/core` without DOM/RN mocks and proportional tree-shaking across simple vs. complex components.
14. **Affected requirements:** Directly: `FR-001`, `FR-040`, `CBR-014`, `DTR-008`; Supporting: `FR-003`, `FR-009`, `FR-022`, `FR-035`, `NFR-007`, `NFR-008`; Related: `FR-042` (`PROPOSED`), `Q-020`.
15. **Related open questions:** `Q-003`, `Q-020` *(note: `Q-005` remains deferred to Phase 03 M1)*.
16. **Dependencies on other ADRs:** Builds on `EVRA-ADR-001` package topology; coordinates with `EVRA-ADR-007` and `010`.
17. **Downstream consequences:** Phase 04 spec templates must include a mandatory `Architectural Classification` rationale field; Phase 03 M1 category catalogue remains deferred under `Q-005`.
18. **Agent recommendation:** **`ACCEPT` Option B** — enforces the approved hybrid model cleanly without bloating simple components (`Q-020` actual registry authoring stays in Phase 03/05).
19. **Maintainer decision:** `ACCEPT` (`2026-12-16` — `Ezhil`)
20. **Maintainer rationale:** Three-tier selective hybrid (`STYLED_ONLY`, `STYLED_WITH_BASIC_BEHAVIOR`, `HEADLESS_AND_STYLED`); every component specification must document classification rationale.

---

### Brief 04 — `EVRA-ADR-004` (Review Group 2)
1. **ADR identifier:** `EVRA-ADR-004`
2. **ADR title:** Web CSS Modules Compilation (`Rollup + PostCSS`), `--evra-*` Scoping, `@layer evra` & CSS Distribution
3. **Current status:** `ACCEPTED`
4. **Problem being solved:** Determine how `@evra-ui/tokens` and `@evra-ui/react` compile, scope, deduplicate, and distribute CSS styles so Next.js, Vite, and custom apps consume deterministic styles with zero runtime CSS-in-JS (`CON-003`), zero `!important` override conflicts (`TSR-011`), and both unified and granular CSS import support (`COR-001` / `FND-001`).
5. **Proposed decision:** **Option B:** Precompile `.module.css` via `Rollup + PostCSS (postcss-modules + lightningcss)` during package builds, wrap defaults inside CSS `@layer evra`, rename `--ez-*` to `--evra-*`, and export deduplicated `dist/styles.css`, per-component `./<comp>.css`, `@evra-ui/tokens/tokens.css`, and opt-in `@evra-ui/react/reset.css`.
6. **Architectural alternatives:** Option A (Require consumer bundlers to compile raw `.module.css` inside `node_modules` — fails default Next.js/Vite `node_modules` exclusions); Option B (Precompiled Rollup + PostCSS CSS Modules + `@layer evra` + dual unified/per-component CSS exports).
7. **Advantages:** Universal bundler compatibility; supports unified `styles.css` or granular per-component `.css`; unlayered consumer/Tailwind styles override EVRA defaults without `!important`; zero global reset pollution.
8. **Disadvantages:** Consumers must explicitly import `@evra-ui/react/styles.css` (or component `.css`) in app entry (`DXR-014`); compiled CSS payload KB ceiling (`NFR-016` `PROPOSED`) stays `TARGET_PENDING` until baseline benchmark PR (`DEC-P1-002`).
9. **Technical risks:** Deterministic CSS ordering across multiple Rollup entries and `"sideEffects": ["*.css"]` chunk splitting requires Phase 05–06 bundler verification (`DVG-005`, `ARSK-003`).
10. **Package impact:** Adds CSS artifact exports to `@evra-ui/tokens` (`./tokens.css`) and `@evra-ui/react` (`./styles.css`, `./<comp>.css`, `./reset.css`).
11. **Web impact:** Eliminates runtime `<style>` injection (`NFR-001`) while supporting Next.js App Router RootLayout CSS imports cleanly.
12. **Native impact:** Zero Native impact (React Native never imports `.css`, `CON-006`).
13. **Build and distribution impact:** Depends directly on `EVRA-ADR-009` switching JS/CSS compilation from `tsup`-only to Hybrid `Rollup + PostCSS + tsc`.
14. **Affected requirements:** Directly: `FR-031`, `TSR-007`, `TSR-008`, `TSR-011`, `NFR-001`; Supporting: `FR-033`, `TSR-010`, `PLR-002`, `PLR-003`, `A11Y-005`, `A11Y-010`; Related: `NFR-016` (`TARGET_PENDING`), `A11Y-011` (`PROPOSED`), `DXR-014`.
15. **Related open questions:** `Q-014`.
16. **Dependencies on other ADRs:** Coupled directly with `EVRA-ADR-009` (build tooling) and `EVRA-ADR-006` (Layer 3 CSS var ownership).
17. **Downstream consequences:** Rollup + PostCSS plugins in `tooling/` emit deterministic CSS manifests checked by Phase 05–06 smoke apps.
18. **Agent recommendation:** **`ACCEPT` Option B** — cleanly solves `node_modules` CSS Module friction and specificity clashes without runtime style overhead.
19. **Maintainer decision:** `ACCEPT` (`2026-12-16` — `Ezhil`)
20. **Maintainer rationale:** Precompiled CSS Modules, Rollup + PostCSS, unified CSS and component-level CSS exports, `@layer evra`; CSS deduplication and import behavior must be verified downstream.

---

### Brief 05 — `EVRA-ADR-005` (Review Group 2)
1. **ADR identifier:** `EVRA-ADR-005`
2. **ADR title:** Subtree Inertness, Two-Phase SSR Pre-Hydration Web `ThemeProvider` & Bijective Canonical Native `StyleSheet` Cache
3. **Current status:** `ACCEPTED`
4. **Problem being solved:** Deliver light, dark, system, and nested custom themes on Web without Flex/Grid wrapper bugs, `display: contents` AX/box failures, or `asChild` reliance (`FND-003`), specify a two-phase SSR/client `mode="system"` contract without FOUC/hydration bugs or CSP issues, and guarantee mathematically collision-free Native `StyleSheet` caching (`FND-005`).
5. **Accepted decision (`v1.5.0`):** **Option C:** `@evra-ui/react/server` `getRootThemeProps(mode, theme?)` (static `light|dark` SSR `<html>`, rejects `"system"`; `P257-FND-002` ergonomics aligned across `./server` & root in Phases 04–05) + `target="document"` (omitting SSR `data-evra-theme` JSX prop under `mode="system"`) + preferred subtree `getThemeProps()` + strictly inert `display: contents` fallback enforcing **closed prop allowlist `{ children, theme, mode, target, defaultMode }`** (stripping `role`, `aria-*`, `tabIndex`, `id`, `style`, `className`, `ref`, `hidden`, `inert`, `data-*`, handlers & unknown props in dev & prod, `NODE_ENV` warning, Web-only); Portal mirroring; consumer `<script nonce dangerouslySetInnerHTML={{ __html: getThemeInitScript(...) }} />` + Next `<Script strategy="beforeInteractive">` + deterministic CSS `:root`/media no-JS fallback + post-mount `useSyncExternalStore`; Native 14-case `serializeThemeKey()` throwing `TypeError` on BOTH sparse array holes `!(i in arr)` and dense `undefined` elements + pinned `light`/`dark` + bounded `JSON.stringify` tuple LRU.
6. **Architectural alternatives:** Option A (JS style object Context on Web & Native — violates `CON-003`/`NFR-001`); Option B (CSS cascade polyfill on Native — violates `CON-006`); Prior v1.0.0 draft (Block wrapper `<div>` + object-identity `WeakMap` — rejected in `FND-003`/`005`).
7. **Advantages:** Preserves Flexbox/CSS Grid layout parity without needing `CBR-011` `asChild`; fixes Portaled modal dark/brand themes; avoids WeakMap cache misses on inline custom themes with capped memory retention (`NFR-002`); clean extension point for `FR-041` (`PROPOSED`).
8. **Disadvantages:** Dual provider implementations remain in `@evra-ui/react` and `@evra-ui/native`; structural hashing + LRU cache adds modest design complexity in `@evra-ui/theme`/`native`; `NFR-002` latency remains `TARGET_PENDING` until profiled (`DEC-P1-002`).
9. **Technical risks:** LRU cap tuning (e.g., 16 custom themes) and SSR `mode="system"` pre-hydration FOUC prevention require real fixture testing (`DVG-004`, `DVG-007`); `display: contents` semantics on older webviews require testing (`ARSK-003`). *(Unverified assumption: typical consumer apps mount a small bounded number of distinct runtime themes.)*
10. **Package impact:** `@evra-ui/theme` generates `themeCacheKey` (zero UI code); Web `ThemeProvider` lives in `@evra-ui/react`; Native `ThemeProvider` + LRU cache lives in `@evra-ui/native`.
11. **Web impact:** Wrapper-free `<html>` / `display: contents` scoping, delta inline `--evra-*` emission, SSR hydration safety (`PLR-006`), and Portal CSS var propagation.
12. **Native impact:** Zero CSS parsing (`CON-006`); bounded `StyleSheet.create` LRU cache avoids per-render allocations across `FlatList` scrolling (`NFR-002`).
13. **Build and distribution impact:** Keeps Web `ThemeProvider` cleanly marked `'use client'` while default static CSS works provider-free (`TSR-016` `PROPOSED`).
14. **Affected requirements:** Directly: `FR-028`, `FR-029`, `FR-030`, `TSR-003`–`006`, `TSR-009`; Supporting: `FR-031`, `FR-032`, `NFR-002`, `NFR-004`, `NFR-006`, `PLR-004`, `PLR-006`, `PLR-008`; Related: `FR-041` (`PROPOSED`), `TSR-016` (`PROPOSED`).
15. **Related open questions:** `Q-015`.
16. **Dependencies on other ADRs:** Depends on `EVRA-ADR-001`, `004`, `006`, `009`.
17. **Downstream consequences:** Web Portal primitives must read `ThemeContext` and mirror `data-evra-theme` + delta vars; Phase 06 profiling validates LRU cache behavior (`DVG-007`).
18. **Agent recommendation:** **`ACCEPT` Option C (`v1.5.0`)** — per Phase 02.5.7 review ([EVRA-DOC-107](./phase-02-5-7/71-PHASE-02-5-7-ADR-005-MAINTAINER-REVIEW.md)): `0` blocking findings, `P257-FND-002` (`LOW`).
19. **Maintainer decision:** **`ACCEPT`** (`2026-12-17` — `Ezhil`, Phase 02.8; supersedes prior `2026-12-16` `REVISE`; Status = **`ACCEPTED`**)
20. **Maintainer rationale:** Formal Maintainer acceptance of `ADR-005` `v1.5.0` based on Phase 02.5.7 (`EVRA-DOC-105`–`112`). `P257-FND-002` (`LOW` `./server`/root alignment in Phases 04–05), pure Node `14`-case serializer tests, Playwright SSR/FOUC/hydration/no-JS/`display: contents` AX checks (`SMK-07`/`08`, `DVG-008`), and Native `DVG-007`/`NFR-002` `TARGET_PENDING` profiling remain mandatory downstream gates.

---

### Brief 06 — `EVRA-ADR-006` (Review Group 2)
1. **ADR identifier:** `EVRA-ADR-006`
2. **ADR title:** Three-Layer Design-Token Hierarchy (`Primitive`/`Semantic` in `@evra-ui/tokens` -> Local `Component` Overrides) & Single-Owner Contrast Validation
3. **Current status:** `ACCEPTED`
4. **Problem being solved:** Assign exact package ownership for Primitive (Layer 1), Semantic (Layer 2), and Component (Layer 3) tokens plus canonical WCAG contrast-ratio calculation (`A11Y-009`) without coupling `@evra-ui/tokens` to 50 future widgets or duplicating contrast code (`FND-009`).
5. **Proposed decision:** **Option C:** `@evra-ui/tokens` owns strictly Layer 1 (Primitives) and Layer 2 (Semantic scales + `tokens.css`); Layer 3 (`--evra-<comp>-*` overrides / RN component style resolvers) lives locally inside `@evra-ui/react` and `@evra-ui/native` defaulting to Layer 2 semantic tokens; **`@evra-ui/theme` owns the single canonical `calculateContrastRatio` / relative luminance validator (`A11Y-009`)** run in pure Node CI over default `light`/`dark` token sets.
6. **Architectural alternatives:** Option A (Flat single-layer colors — breaks dark mode); Option B (Centralized Layer 3 component definitions inside `@evra-ui/tokens` — violates `NFR-007`); Option C (Split Layer 1/2 in `tokens`, local Layer 3 in `react`/`native`, canonical contrast math in `theme`).
7. **Advantages:** Zero core token schema breaking edits as 50 categories scale (`NFR-007`); zero duplicate contrast implementations (`FND-009`); aligns build-time token audit and runtime custom theme checks cleanly.
8. **Disadvantages:** Phase 04 component specs must strictly follow `--evra-<comp>-*` naming rules to prevent collisions; concrete brand hex/numeric values wait until Phase 05 visual design.
9. **Technical risks:** Inconsistent `--evra-<comp>-*` naming across 50 component packages if automated lint checks aren't added in Phase 05; custom consumer theme overrides bypassing contrast checks unless runtime/CI helpers warn (`A11Y-009`).
10. **Package impact:** Keeps `@evra-ui/tokens` lightweight (Layer 1+2 only, zero runtime dependencies) and centralizes `calculateContrastRatio` inside `@evra-ui/theme`.
11. **Web impact:** Emits `--evra-*` CSS variables (`tokens.css`) consumed by local `--evra-<comp>-*` vars in `@evra-ui/react` CSS Modules.
12. **Native impact:** Emits typed semantic scale contracts resolved cleanly via `@evra-ui/theme` & `@evra-ui/native` `StyleSheet` resolvers.
13. **Build and distribution impact:** Enables pure Node token-emission + contrast-validation build step prior to downstream UI compilation (`EVRA-DOC-041` Sec. 4).
14. **Affected requirements:** Directly: `TSR-001`, `TSR-002`, `TSR-004`, `NFR-007`, `A11Y-009`; Supporting: `FR-025`, `FR-028`, `TSR-007`, `TSR-012`–`015`, `NFR-006`, `NFR-018`, `A11Y-005`; Related: `A11Y-010`, `NFR-025`.
15. **Related open questions:** `Q-003`, `Q-014`, `Q-015`.
16. **Dependencies on other ADRs:** Supports `EVRA-ADR-004` (Web CSS), `EVRA-ADR-005` (Theme engine), `EVRA-ADR-008` (Contrast `A11Y-009`).
17. **Downstream consequences:** Concrete hex/spacing literals are authored and visually approved in Phase 05 Foundation M5 using this schema.
18. **Agent recommendation:** **`ACCEPT` Option C** — keeping Layer 3 local protects `@evra-ui/tokens` scalability, and placing `calculateContrastRatio` inside `@evra-ui/theme` fits runtime + CI reuse cleanly.
19. **Maintainer decision:** `ACCEPT` (`2026-12-16` — `Ezhil`)
20. **Maintainer rationale:** Three-layer token ownership; contrast calculation belongs in `@evra-ui/theme`; clearly distinguish calculation, validation policy, CI checks, and runtime custom-theme validation (`14-`).

---

### Brief 07 — `EVRA-ADR-007` (Review Group 3)
1. **ADR identifier:** `EVRA-ADR-007`
2. **ADR title:** Platform-Idiomatic Events (`onClick`/`onPress`), `sx` Exclusion, Compound/Slot Composition & Bounded Polymorphism
3. **Current status:** `ACCEPTED`
4. **Problem being solved:** Reconcile `SRC-002` `L422` (`sx` runtime styling prop), `SRC-003` `L517` (universal `onPress` on Web vs. DOM `onClick`), and competing OSS polymorphism patterns (`as` generic vs. `asChild`/`render` slots vs. compound sub-components) without degrading Web HTML ergonomics, TypeScript speed (`NFR-025`), or RN compatibility (`Q-007`, `Q-019`).
5. **Proposed decision:**
   * **Option 1B (`sx`):** Reject `sx` prop; use tokens, `--evra-*` + `className` (Web), and `StyleSheet`/`style` (Native).
   * **Option 2B (Events):** Use shared state callbacks (`onChange`, `onValueChange`, `onOpenChange`) across platforms, paired with **platform-idiomatic activation props**: `onClick` on Web and `onPress` on Native (`CBR-015`).
   * **Option 3B (Composition/Polymorphism):** Named slots (`startIcon`, `label`) on simple controls, compound sub-components (`Dialog`, `DialogTrigger`, `DialogContent`) with fail-fast Context checks (`CBR-012`), `tag` union on static `Typography`, and bounded `render` / opt-in `asChild` **strictly** on Web triggers where DOM tag composition is justified (decoupled from `ThemeProvider`).
6. **Architectural alternatives:** Option 1A (Adopt `sx` — violates `CON-003`/`NFR-001`); Option 2A (Universal `onPress` on Web — breaks standard React DOM HTML expectations); Option 3A (Universal generic `as` prop — hurts TS inference latency & ARIA guarantees).
7. **Advantages:** Zero CSS-in-JS runtime bloat; idiomatic TypeScript IntelliSense & host `ref` types (`CBR-009`–`010`); prevents TS `as`-prop compiler lag; transparent `CBR-015` platform diff tables.
8. **Disadvantages:** Cross-platform codebases translate `onClick`/`className` ↔ `onPress`/`style` explicitly at JSX call sites rather than sharing unified trigger prop names; `FR-002`, `CBR-008`, `CBR-011`, and `CBR-016` remain `PROPOSED` until separately authorized.
9. **Technical risks:** Overusing `asChild` in downstream Phase 04 specs could reintroduce merged-ref or ARIA breakage if not tightly bounded to triggers (`ARSK-005`); does NOT assume DOM `asChild` applies directly to Native primitives.
10. **Package impact:** Governs public contracts across `@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/react`, `@evra-ui/native`.
11. **Web impact:** Preserves native `HTMLButtonElement` / `HTMLAnchorElement` attributes, `MouseEvent` `onClick`, form submission semantics, and CSS `className` overrides.
12. **Native impact:** Preserves idiomatic `PressableProps` (`onPress`, `onPressIn`, `hitSlop`, `StyleProp`) without synthetic DOM `onClick` or Web `asChild` leaks.
13. **Build and distribution impact:** Eliminating complex global `as` generics simplifies `.d.ts` output and accelerates consumer `tsc` typechecking (`NFR-025`).
14. **Affected requirements:** Directly: `FR-004`, `FR-006`, `FR-033`, `CBR-005`, `CBR-012`, `CBR-015`, `TSR-010`, `TSR-011`; Supporting: `FR-010`–`012`, `CBR-002`, `CBR-009`–`010`, `NFR-001`, `NFR-025`; Related (`PROPOSED`): `FR-002`, `CBR-008`, `CBR-011`, `CBR-016`.
15. **Related open questions:** `Q-004`, `Q-007`, `Q-019`.
16. **Dependencies on other ADRs:** Coordinates with `EVRA-ADR-003` (hybrid composition), `EVRA-ADR-004` (`TSR-011` Web CSS overrides), `EVRA-ADR-005` (no `ThemeProvider` `asChild` reliance).
17. **Downstream consequences:** Phase 04 templates enforce `CBR-015` `Web vs. Native Differences` documentation; promoting `FR-002`/`CBR-008`/`CBR-011`/`CBR-016` from `PROPOSED` to `APPROVED` requires explicit maintainer confirmation if accepted.
18. **Agent recommendation:** **`ACCEPT` Options 1B, 2B, and 3B** — protects zero-runtime CSS and Web/Native ergonomics cleanly; confirm explicitly whether `FR-002`/`CBR-008`/`CBR-011`/`CBR-016` should also be promoted or kept `PROPOSED` until Phase 04.
19. **Maintainer decision:** `ACCEPT` (`2026-12-16` — `Ezhil`; `FR-002`/`CBR-008`/`CBR-011`/`CBR-016` remain `PROPOSED`)
20. **Maintainer rationale:** Exclude `sx`; Web `onClick`, Native `onPress`, shared state callbacks (`onChange`, `onOpenChange`, `onValueChange`); bounded compound/slot composition; require component-level API and platform-difference docs (`CBR-015`).

---

### Brief 08 — `EVRA-ADR-008` (Review Group 3)
1. **ADR identifier:** `EVRA-ADR-008`
2. **ADR title:** Cross-Platform Accessibility Adapter Architecture (`WCAG 2.2 Level AA` Web & VoiceOver/TalkBack Native)
3. **Current status:** `ACCEPTED`
4. **Problem being solved:** Operationalize the **already `APPROVED`** `DEC-P1-001` (`WCAG 2.2 Level AA` Web target) alongside VoiceOver/TalkBack Native accessibility without reducing compliance checks to `axe-core` alone, omitting `SC 2.4.11` / `SC 2.5.8` exceptions (`FND-011`), or mislabeling `PROPOSED` requirements (`A11Y-011`, `A11Y-017`, `A11Y-019`).
5. **Proposed decision:** **Option B:** Centralize DOM `FocusScope`, roving `tabIndex`, `aria-live`, `:focus-visible` (`>= 3:1`), `SC 2.4.11 Focus Not Obscured (Minimum)` (`scroll-margin`/`scroll-padding`, overlay placement), and `SC 2.5.8 Target Size (Minimum)` (`>= 24x24 CSS px` or `24 CSS px` spacing circle + `Inline`/`Equivalent`/`User Agent Control`/`Essential` exceptions, verified `2026-12-16` at `https://www.w3.org/TR/WCAG22/`) in Web packages; centralize `accessibilityRole`/`State`/`Label`/`Hint`, `hitSlop` (`44pt` iOS / `48dp` Android), `allowFontScaling`, and `AccessibilityInfo` in Native; enforce 3-stage verification (pure Node contrast math in `@evra-ui/theme`, `vitest-axe`/`RNTL` + `Playwright` `2.4.11`/`2.5.8` checks, and documented manual checklists).
6. **Architectural alternatives:** Option A (Automated `axe-core` only without centralized adapter contracts or layout/manual verification — misses `2.4.11`, `2.5.7`, `2.5.8`, keyboard traps, and mobile screen readers); Option B (Split adapters + 3-stage WCAG 2.2 AA / Native verification).
7. **Advantages:** Consistent WAI-ARIA APG keyboard/focus behavior; explicit `SC 2.4.11` & `SC 2.5.8` architectural design guardrails; single contrast owner (`@evra-ui/theme`); honest non-certification stance (`EVRA-DOC-023`).
8. **Disadvantages:** Manual screen-reader/keyboard checklists add verification effort before stabilizing interactive widgets (`DTR-011`); `A11Y-011`/`017`/`019` remain conditional `PROPOSED` hooks until separately authorized.
9. **Technical risks:** Automated Playwright geometry checks cannot replace human screen-reader/cognitive testing (`ARSK-007`); overlay z-index/sticky headers in consumer apps can still obscure focus if consumer CSS overrides `scroll-padding` without app-level review.
10. **Package impact:** Shared default contrast validation (`@evra-ui/theme` over `@evra-ui/tokens`), DOM a11y (`@evra-ui/headless-web` / `react`), RN a11y (`@evra-ui/native/headless` / `native`).
11. **Web impact:** Normative W3C `WCAG 2.2 AA` engineering target + WAI-ARIA 1.2/APG patterns without claiming legal certification.
12. **Native impact:** VoiceOver (iOS) and TalkBack (Android) parity via `hitSlop` (`A11Y-016`) and `allowFontScaling` (`A11Y-018`); `A11Y-017` (hardware keyboard/switch focus) & `A11Y-019` (native reduceMotion) stay cleanly `PROPOSED`.
13. **Build and distribution impact:** Adds pure Node token contrast check to build/CI and `vitest-axe`/`Playwright` suites to `apps/nextjs-demo`.
14. **Affected requirements:** Directly: `A11Y-001`–`010`, `A11Y-012`–`016`, `A11Y-018`, `A11Y-020`, `DTR-011`; Supporting: `FR-034`–`036`, `NFR-019`–`022`, `PLR-007`, `PLR-011`, `DTR-004`; Related (`PROPOSED`): `A11Y-011`, `A11Y-017`, `A11Y-019`.
15. **Related open questions:** `DEC-P1-001` (`APPROVED`), `Q-003`, `Q-017`.
16. **Dependencies on other ADRs:** Coordinates with `EVRA-ADR-006` (`A11Y-009` contrast owner) and `EVRA-ADR-010` (Playwright/axe/RNTL runners).
17. **Downstream consequences:** Phase 04 `EVRA-COMP-xxx` specs include dedicated Web ARIA/2.2 geometry and Native VoiceOver/TalkBack tables.
18. **Agent recommendation:** **`ACCEPT` Option B** — accurately realizes approved `DEC-P1-001` (`WCAG 2.2 AA`) across both platforms while keeping unapproved `A11Y-011`/`017`/`019` cleanly gated.
19. **Maintainer decision:** `ACCEPT` (`2026-12-16` — `Ezhil`)
20. **Maintainer rationale:** Platform-separated accessibility adapters, 3-stage verification, component-level accessibility specs and manual verification; preserve `A11Y-011`, `A11Y-017`, and `A11Y-019` as `PROPOSED`.

---

### Brief 09 — `EVRA-ADR-009` (Review Group 4)
1. **ADR identifier:** `EVRA-ADR-009`
2. **ADR title:** Retained `Rollup + PostCSS + tsc` Pipeline, Matched Condition Declarations, Metro `resolverMainFields`, Singleton Scope, `Strict-ESM Edge: UNVERIFIED` & 12-Scenario Smoke Contract
3. **Current status:** `ACCEPTED`
4. **Problem being solved:** Select per-package module formats (`Q-013`), build tooling (`Q-016`), and conditional declaration exports (`Q-010`) so EVRA UI emits `dist/styles.css` + per-component `.css`, preserves `"use client"` vs. `./server`, bounds React Context singleton scope honestly (**`Strict-ESM Edge: UNVERIFIED`** per Decision B), resolves Expo/Metro via `resolverMainFields` (`['react-native', 'browser', 'main']`), and enforces `SMK-01`–`12`.
5. **Accepted decision (`v1.5.0`):**
   * **Option 1B (`v1.5.0` Formats, Context & Edge):** Package-justified ESM/CJS (`Native CJS-first`); format-native `.d.mts`/`.d.cts` importing per-subpath relative `_shared/*.types.d.cts` (`P257-FND-003` tooling depth noted; `0` `.js` cross-format `TS1479` errors; `attw` + mixed `tsc` `SMK-02`/`03` `TEST_PENDING`); dynamic per-chunk Rollup `external` `_internal/context.cjs` (`makeAbsoluteExternalsRelative: true`, `preserveModules: true`) + cohesive Vite multi-subpath pre-bundling (never excluding raw `.cjs`); **`Strict-ESM Edge` strictly `UNVERIFIED`** (`SMK-12`).
   * **Option 2C (Build Pipeline Retained):** Hybrid **`Rollup + PostCSS (postcss-modules + lightningcss) + tsc --emitDeclarationOnly`**.
   * **Option 3B (`v1.5.0` Exports & Fallbacks):** Explicit `"exports"` (`"."`, `"./server"` AST-hookless, `"./<comp>"`, `"./headless"`, `"./native"` icons, `.css`), `"sideEffects": ["./dist/**/*.css"]`, Icons Web-first **`"browser"` -> `"react-native"` -> `"import"` -> `"require"` -> `"default"`** order + root `"browser"`/`"react-native"`/`"main"` fallbacks (legacy Metro Web `resolverMainFields` caveat) + mandatory `SMK-01`–`12`.
6. **Architectural alternatives:** Option 1A (ESM-only `SRC-002` `L517` — risks Metro/CJS breakage); Option 2A (`tsc` alone) & Option 2B (`tsup` alone — fail CSS extraction + `"use client"` banner split); Option 3A (`"exports"` without legacy fields — breaks RN `0.74`/`0.76` Metro defaults).
7. **Advantages:** Eliminates `tsup` CSS/RSC contradictions (`FND-001`); resolves reliably on Expo `51`/`52` Metro defaults (`FND-002`); isolates mixed ESM/CJS Context singletons (`FND-008`); strict `tsc` `.d.ts` fidelity (`skipLibCheck: false`, `NFR-025`).
8. **Disadvantages:** Custom Rollup + PostCSS preset in `tooling/` requires slightly higher upfront build-script craftsmanship than zero-config `tsup`; shipping both `.mjs` and `.cjs` increases unpacked `node_modules` artifact size.
9. **Technical risks:** Misconfigured Rollup chunk splitting could still hoist `"use client"` or break CJS/ESM `ThemeContext` identity unless `attw` and consumer smoke suites run in Phase 05–06 (`DVG-002`–`006`, `ARSK-002`).
10. **Package impact:** Defines standardized `package.json` export contracts and `dist/` layouts across all public `@evra-ui/*` packages.
11. **Web impact:** Explicit `@evra-ui/react/server` vs. `'use client'` entries prevent Next.js RSC hook crashes while exporting deduplicated CSS cleanly.
12. **Native impact:** Legacy `"main"`/`"module"`/`"react-native"` fallback fields ensure Expo `51`/`52` Metro (`unstable_enablePackageExports: false`) resolves compiled RN JS with zero CSS/DOM leaks.
13. **Build and distribution impact:** Core build architecture document (`EVRA-DOC-054`), creating zero actual build configs in Phase 02.3 (`Sec. 6`).
14. **Affected requirements:** Directly: `FR-005`, `FR-037`, `FR-039`, `FR-048`, `TSR-008`, `PLR-005`, `PLR-012`, `PLR-015`, `DXR-002`; Supporting: `FR-038`, `FR-046`–`047`, `NFR-012`, `NFR-018`, `NFR-025`, `PLR-017`, `DXR-003`–`004`, `RCR-007`; Related (`TARGET_PENDING`): `NFR-015`, `NFR-016`, `NFR-017`.
15. **Related open questions:** `Q-004`, `Q-010`, `Q-013`, `Q-014`, `Q-016`.
16. **Dependencies on other ADRs:** Directly enables `EVRA-ADR-002` (Metro compatibility) & `EVRA-ADR-004` (CSS distribution).
17. **Downstream consequences:** Build configs live in `tooling/` in Phase 05; `NFR-015`/`016`/`017` budgets calibrate via Phase 05–06 baseline PRs (`DEC-P1-002`).
18. **Agent recommendation:** **`ACCEPT` Options 1B, 2C, and 3B (`v1.5.0`)** — per Phase 02.5.7 review ([EVRA-DOC-108](./phase-02-5-7/72-PHASE-02-5-7-ADR-009-MAINTAINER-REVIEW.md)): `0` blocking findings, `P257-FND-003` (`LOW`).
19. **Maintainer decision:** **`ACCEPT`** (`2026-12-17` — `Ezhil`, Phase 02.8; supersedes prior `2026-12-16` `REVISE`; Status = **`ACCEPTED`**)
20. **Maintainer rationale:** Formal Maintainer acceptance of `ADR-009` `v1.5.0` based on Phase 02.5.7 (`EVRA-DOC-105`–`112`). `P257-FND-003` (`LOW` relative `_shared/` declaration depth precision), `Strict-ESM Edge = UNVERIFIED` (`Decision B`, `SMK-12`), and packed `.tgz` smoke checks `SMK-01`–`11` (`attw`, mixed `tsc`, Vite subpath pre-bundle, Next App/Pages, Metro) remain mandatory downstream gates.

---

### Brief 10 — `EVRA-ADR-010` (Review Group 4)
1. **ADR identifier:** `EVRA-ADR-010`
2. **ADR title:** Multi-Layer Verification Stack (`Vitest`, `RNTL`, `vitest-axe`, `Playwright`), Unified `apps/docs` Portal & CI Pipeline
3. **Current status:** `ACCEPTED`
4. **Problem being solved:** Choose testing runners (`Q-017`), consumer documentation portal architecture (`apps/docs` vs. `SRC-002` Storybook `L512`, `FND-012`), and CI verification stages (`Q-006`) across pure Node, React Web/Next.js, and React Native/Expo while honoring `DEC-P1-002` (`TARGET_PENDING`).
5. **Proposed decision:** **Option B:** `Vitest` (pure Node for `tokens`/`theme`/`core`; `jsdom` + RTL + `vitest-axe` for Web) + `Jest`/`RNTL` (`jest-expo`/RN preset for Native) + `Playwright` (`apps/nextjs-demo` SSR/WCAG 2.2 AA + optional `DTR-012` visual regression) + **`apps/docs` (Next.js/MDX + TS AST extraction) paired with `apps/nextjs-demo` and `apps/expo-demo` as single core workspace platform (Storybook excluded from core infrastructure)** + `GitHub Actions` + `Turborepo`.
6. **Architectural alternatives:** Option A (Force single Jest runner across all ESM Node/Web packages + maintain Storybook in core workspace — creates ESM/Metro transform clashes and parallel docs drift).
7. **Advantages:** Fast DOM-free Node unit execution (`NFR-027`); authentic RN Metro transforms; doc API tables and examples validated against real built TS packages (`DTR-002`–`003`); eliminates mandatory Storybook maintenance bloat (`FND-012`).
8. **Disadvantages:** Maintains two test runners (`Vitest` + `Jest`, unified under `pnpm test` script contracts `FR-047`); excludes out-of-the-box Storybook interactive workshop controls unless added separately outside core prerequisites; coverage % thresholds (`NFR-027`, `DTR-009`) stay `TARGET_PENDING` (`DEC-P1-002`).
9. **Technical risks:** Documentation portal + Playwright visual checks require active Phase 06 CI tuning (`DVG-002`, `DVG-008`); dual test configurations add minor contributor tooling familiarity needs (`ARSK-007`).
10. **Package impact:** Private `internal/testing`, workspace `tooling/scripts`, and private `apps/{docs,nextjs-demo,expo-demo}`.
11. **Web impact:** `Vitest` (`jsdom`/`axe`) + `Playwright` (`nextjs-demo`) + Next.js/MDX `apps/docs`.
12. **Native impact:** `Jest` (`RNTL`) unit/a11y suites + `apps/expo-demo` Metro smoke verification.
13. **Build and distribution impact:** Standardized `pnpm test`, `docs:validate`, `lint:boundaries`, `pack:verify`, and `smoke:consumers` Turborepo pipeline targets (`EVRA-DOC-041`).
14. **Affected requirements:** Directly: `NFR-024`, `NFR-028`, `DTR-001`–`007`, `DTR-010`–`011`, `DTR-013`–`014`; Supporting: `FR-044`, `FR-047`, `NFR-019`–`020`, `NFR-023`, `DXR-006`–`007`, `DXR-011`–`012`, `RCR-009`; Related (`TARGET_PENDING`/`PROPOSED`): `NFR-009`, `NFR-027`, `DTR-009`, `DTR-012`.
15. **Related open questions:** `Q-004`, `Q-006`, `Q-017`.
16. **Dependencies on other ADRs:** Realizes testing obligations of `EVRA-ADR-002`, `008`, `009`.
17. **Downstream consequences:** Phase 06 engineering process implements CI workflows & baseline coverage PRs under `DEC-P1-002`; Storybook stays excluded unless explicitly authorized.
18. **Agent recommendation:** **`ACCEPT` Option B** — purpose-fit runners (`Vitest` + `RNTL` + `Playwright`) and unified `apps/docs` minimize maintenance drift without pre-committing coverage numbers.
19. **Maintainer decision:** `ACCEPT` (`2026-12-16` — `Ezhil`)
20. **Maintainer rationale:** Vitest (shared/Web), Jest + `jest-expo` + RNTL (Native), Playwright (browser/Next.js), `apps/docs` core portal, no mandatory Storybook infrastructure, preserve pending benchmarks (`DEC-P1-002`), require real consumer smoke tests.

---

### Brief 11 — `EVRA-ADR-011` (Review Group 4)
1. **ADR identifier:** `EVRA-ADR-011`
2. **ADR title:** Changesets Grouping (`Fixed` Foundation, `Linked` Web, `Independent` Native & Icons), Transitive License/`NOTICE` Attribution & Three Hardened Security Gates
3. **Current status:** `ACCEPTED`
4. **Problem being solved:** Coordinate SemVer across the 7-package workspace under Maintainer **Decision A** (`fixed` Foundation, Web-only `linked`, independent `@evra-ui/native` & `@evra-ui/icons` preserving `workspace:^` cascade), enforce transitive SPDX/`THIRD_PARTY_NOTICES` vs. optional peer boundaries (`react-native-svg`), and enforce Gates 1–3 with expiry waivers & isolated OIDC `id-token: write`.
5. **Accepted decision (`v1.5.0`):** **Option C (`Decision A`):** `fixed`: `[["tokens", "theme", "core"]]`; `linked`: `[["headless-web", "react"]]` (unifying releasing siblings when broken deps enter the same plan); independent: `native` & `icons` (`0` Foundation runtime deps in `icons`, `workspace:^` + binding **`"updateInternalDependencies": "minor"`** + `0.1.0+` floor + authoritative unified `10` scenarios + isolated `changeset version` test workspace plan including `Scenario 3` trailing-sibling check `P257-FND-004`); `4`-tier attribution (`THIRD_PARTY_NOTICES` for bundled code vs. external runtime deps vs. consumer-installed optional peer `react-native-svg >=15.0.0` vs. `devDeps`); `{MIT, ISC, BSD-2/3-Clause, Apache-2.0, 0BSD}` allowlist + ambiguous `BLOCK`; separated Gates 1–3 (`pnpm audit` + expiry waivers, `pnpm pack` + SHA-512 + `attw`, isolated OIDC `--provenance`).
6. **Architectural alternatives:** Option A (Independent ad-hoc manual versioning and unchecked dependencies — invites internal contract skew and GPL/advisory exposure).
7. **Advantages:** Eliminates manual changelog drift and version skew across shared/platform packages (`FND-004` topology benefits cleanly); full MIT license safety (`ASM-003`); tamper-evident npm provenance.
8. **Disadvantages:** Every public PR requires a Changeset note; lockstep bumping may bump patch/minor versions of unchanged packages alongside modified core contracts; `RCR-004` & `RCR-010` remain `PROPOSED` policies pending confirmation.
9. **Technical risks:** Overly rigid synchronized versioning post-`1.0` if `@evra-ui/icons` expands independently (mitigable later via Changesets group adjustment after `1.0`); transitive dev/build vulnerabilities triggering CI blocks (`ARSK-008`).
10. **Package impact:** Governs `dependencies`, `LICENSE`, `CHANGELOG.md`, and npm publish workflows across all `7` (or `8`) public packages.
11. **Web impact:** Protects `@evra-ui/headless-web`, `@evra-ui/react`, and Web `@evra-ui/icons` consumers from copyleft or unvetted runtime dependencies.
12. **Native impact:** Keeps Native bundles aligned cleanly with shared `core`/`theme`/`tokens` contract versions (`RCR-002`) and protects Expo consumers.
13. **Build and distribution impact:** Adds `pnpm audit`, license-check, Changeset check, and `--provenance` release gates (`RCR-009`).
14. **Affected requirements:** Directly: `NFR-014`, `NFR-029`–`030`, `RCR-001`–`003`, `RCR-005`–`009`, `DTR-014`; Supporting: `FR-047`, `DXR-013`, `DTR-007`; Related (`PROPOSED`): `RCR-004`, `RCR-010`.
15. **Related open questions:** `Q-009`.
16. **Dependencies on other ADRs:** Governs releasing the package topology chosen in `EVRA-ADR-001`.
17. **Downstream consequences:** Phase 07 release automation configures `.changeset/` and provenance publishing; post-`1.0` independent icon cadence can be evaluated then.
18. **Agent recommendation:** **`ACCEPT` Option C (`v1.5.0`, Implementing Decision A)** — per Phase 02.5.7 review ([EVRA-DOC-109](./phase-02-5-7/73-PHASE-02-5-7-ADR-011-MAINTAINER-REVIEW.md)): `0` blocking findings, `P257-FND-004` (`LOW`).
19. **Maintainer decision:** **`ACCEPT`** (`2026-12-17` — `Ezhil`, Phase 02.8; supersedes prior `2026-12-16` `REVISE`; Status = **`ACCEPTED`**)
20. **Maintainer rationale:** Formal Maintainer acceptance of `ADR-011` `v1.5.0` based on Phase 02.5.7 (`EVRA-DOC-105`–`112`). `P257-FND-004` (`LOW` `Scenario 3` trailing-sibling assertion), isolated `pnpm changeset version` fixture verification across all `10` scenarios (`DTR-014`), and negative CI tests for Gates 1–3 remain mandatory downstream gates.
