# EVRA UI — Phase 02.8: Implementation Gates and Open Risks

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-117` |
| **Title** | Phase 02.8 Implementation Gates and Open Risks |
| **Version** | `1.0.0` |
| **Status** | `APPROVED` |
| **Approved Date** | `2026-12-17` |
| **Approved By** | `Ezhil` *(Maintainer)* |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Software Architect / Governance Lead |
| **Reviewer** | Maintainer (`Ezhil` — Approved `2026-12-17`) |
| **Purpose** | Consolidate every preserved compatibility boundary, `TEST_PENDING` / `NOT_EXECUTED` downstream gate, `TARGET_PENDING` benchmark metric, non-blocking Phase 02.5.7 finding, and deferred governance item at formal Phase 02 approval. |
| **Scope** | Covers post-approval Phase 02 downstream verification commitments (`EVRA-ADR-001`–`011`, `EVRA-DOC-037`–`062`, `073`, `113`–`119`) without claiming runtime execution or benchmark validation. |
| **Source References** | [ADR-002](../adr/ADR-002-runtime-compatibility-floors-and-peer-dependencies.md), [ADR-005](../adr/ADR-005-native-styling-and-theme-resolution-engine.md), [ADR-009](../adr/ADR-009-build-distribution-esm-cjs-and-package-exports.md), [ADR-011](../adr/ADR-011-versioning-compatibility-and-supply-chain-governance.md), [37-ADR-MAINTAINER-DECISION-REGISTER.md](../37-ADR-MAINTAINER-DECISION-REGISTER.md), [69-PHASE-02-5-7-OVERVIEW.md](../phase-02-5-7/69-PHASE-02-5-7-OVERVIEW.md)–[76-PHASE-02-5-7-COMPLETION-AND-REVIEW-REPORT.md](../phase-02-5-7/76-PHASE-02-5-7-COMPLETION-AND-REVIEW-REPORT.md). |
| **Related ADRs** | `EVRA-ADR-002` (`v1.4.1`, `ACCEPTED`), `EVRA-ADR-005` (`v1.5.0`, `ACCEPTED`), `EVRA-ADR-009` (`v1.5.0`, `ACCEPTED`), `EVRA-ADR-011` (`v1.5.0`, `ACCEPTED`). |
| **Related Documents** | [PHASE-02-8-OVERVIEW.md](./PHASE-02-8-OVERVIEW.md), [PHASE-02-8-FORMAL-ADR-DECISION-RECORD.md](./PHASE-02-8-FORMAL-ADR-DECISION-RECORD.md), [PHASE-02-8-PHASE-02-APPROVAL-ASSESSMENT.md](./PHASE-02-8-PHASE-02-APPROVAL-ASSESSMENT.md). |
| **Related Requirements** | `186` Phase 01 requirements (`165` `APPROVED`, `20` `PROPOSED`, `1` `DEFERRED` — unmodified); `8` `TARGET_PENDING` metrics per `DEC-P1-002`. |
| **Decisions and Unresolved Assumptions** | `Officially Supported (VERIFIED) = NONE`; `Strict-ESM Edge = UNVERIFIED`; `SMK-01`–`12 = TEST_PENDING`; `DVG-001`–`008 = NOT_EXECUTED`; `Q-005` 50-category taxonomy = deferred to Phase 03 M1 (`EVRA-DOC-013` remains `BLOCKED`). |
| **Traceability** | Preserves every Phase 02.5.7 conditional verification requirement across implementation Phases 03–06+. |
| **Review Requirements** | Maintainer review and empirical CI evidence required before promoting any `TARGETED` / `UNVERIFIED` matrix cell or numeric benchmark gate. |

---

## 1. Preserved Compatibility & Distribution Status

### 1.1 Officially Supported Versions (`EVRA-ADR-002` `v1.4.1`)

- **Officially Supported (`VERIFIED`):** **`NONE`**.
- All compatibility matrix cells across React, React Native, Next.js, Expo, Metro, TypeScript, and Node.js remain **`TARGETED`** or **`UNVERIFIED`** until downstream CI passes all **Per-Cell 4-Gate** promotion criteria (`typecheck/build`, `module-resolution`, `runtime render/smoke`, and `SSR/hydration` where applicable).
- Non-blocking finding **`P257-FND-001`** (`ADR-002` peer dependency floor tracking and cell promotion evidence) remains tracked for workspace manifest implementation.

### 1.2 `Strict-ESM Edge` & Module Exports (`EVRA-ADR-009` `v1.5.0`)

- **`Strict-ESM Edge`:** **`UNVERIFIED`** under Decision B; remains gated by `SMK-12` execution prior to strict ESM consumer support claims.
- Non-blocking finding **`P257-FND-003`** (dual-package ESM/CJS shared React Context singleton identity and subpath resolution parity) remains tracked for bundler smoke validation.

---

## 2. Downstream Smoke & Runtime Matrix (`SMK-01` – `SMK-12`)

All twelve smoke gates across `EVRA-ADR-002` and `EVRA-ADR-009` remain **`TEST_PENDING`** until package builds are created:

| Gate Range | Scope | Current Status |
|---|---|---|
| `SMK-01` – `SMK-04` | `attw` (`@arethetypeswrong/cli`) export verification, mixed `.mjs` + `.cjs` consumer `tsc --skipLibCheck: false`, declaration resolution | `TEST_PENDING` |
| `SMK-05` – `SMK-08` | Vite multi-subpath `optimizeDeps.include` + `resolve.dedupe`, Next.js App Router (RSC / client boundary) & Pages Router SSR/hydration checks | `TEST_PENDING` |
| `SMK-09` – `SMK-11` | Metro `packageExports: false` and `packageExports: true` dual-mode resolution, Expo / React Native runtime smoke | `TEST_PENDING` |
| `SMK-12` | `Strict-ESM Edge` Node/edge strict ESM verification | `TEST_PENDING` |

---

## 3. Downstream Validation Gates (`DVG-001` – `DVG-008`)

All eight downstream validation gates remain **`NOT_EXECUTED`** at Phase 02 closeout:

| Gate ID | Verification Domain | Current Status | Notes |
|---|---|---|---|
| `DVG-001` | Monorepo workspace topology, acyclic package graph (`core` -> `tokens` -> `theme` -> platform layers) & CI boundary lint checks | `NOT_EXECUTED` | Enforced once `package.json` manifests are authored |
| `DVG-002` | Browser SSR, FOUC-free pre-hydration theme script & Playwright accessibility (`display: contents` subtree wrapper semantics, WCAG 2.2 Level AA) | `NOT_EXECUTED` | Covers `EVRA-ADR-005` web parity & `DEC-P1-001` |
| `DVG-003` | Native structural theme cache & 14-case serializer determinism + edge-case suite (`P257-FND-002`) | `NOT_EXECUTED` | Covers dense/sparse array & unsupported value serialization under `ADR-005` `v1.5.0` |
| `DVG-004` | Native styling / theme resolution `NFR-002` runtime performance profiling | `NOT_EXECUTED` | Baseline PR required prior to blocking threshold ratification |
| `DVG-005` | Quantitative benchmark gate for all 8 metrics (`DEC-P1-002`) | `NOT_EXECUTED` | All 8 metrics remain **`TARGET_PENDING`** |
| `DVG-006` | `SMK-01`–`SMK-12` module export, bundler & `Strict-ESM Edge` matrix | `NOT_EXECUTED` | Reconciles `ADR-009` `v1.5.0` & `P257-FND-003` |
| `DVG-007` | Isolated temporary `pnpm changeset version` 10-scenario fixture + negative CI Gates 1–3 tests (`DTR-014`, `P257-FND-004`) | `NOT_EXECUTED` | Verifies Foundation fixed group, Web-linked group, independent Native/Icons, and Scenario 3 trailing-sibling propagation |
| `DVG-008` | Supply-chain provenance, OIDC / Trusted Publishing & lockfile integrity CI checks (`ADR-011` `v1.5.0`) | `NOT_EXECUTED` | Executed during release pipeline setup |

---

## 4. `TARGET_PENDING` Benchmark Policy (`DEC-P1-002`)

Per approved Phase 01 governance (`DEC-P1-002`), **all 8 quantitative performance and bundle-size benchmark metrics remain `TARGET_PENDING`**. No metric may be enforced as a blocking release criterion until:

1. A baseline benchmark PR is submitted under documented test conditions.
2. Measurements are collected and recorded in repository artifacts.
3. The Maintainer (`Ezhil`) formally approves the numeric threshold.

---

## 5. Changesets & Supply-Chain Verification Gate (`DTR-014`, `P257-FND-004`)

Under `EVRA-ADR-011` (`v1.5.0`, `ACCEPTED`), the **10-scenario Changesets propagation matrix** (matching `ADR-011`, `phase-02-5-6` doc `55-`, and `phase-02-5-7` doc `66-`) retains downstream execution gating:

- Foundation fixed group: `@evra-ui/tokens`, `@evra-ui/theme`, `@evra-ui/core`.
- Web-linked group: `@evra-ui/headless-web`, `@evra-ui/react`.
- Independent versioning: `@evra-ui/native`, `@evra-ui/icons`.
- Scenario 3 trailing-sibling propagation (`P257-FND-004`) and negative tests for CI Release Gates 1–3 must be validated inside an isolated temporary `pnpm changeset version` fixture (`DTR-014`) prior to first package publication.

---

## 6. Non-Blocking Phase 02.5.7 Findings Carried Forward

| Finding ID | Target ADR | Classification | Required Downstream Verification |
|---|---|---|---|
| `P257-FND-001` | `EVRA-ADR-002` (`v1.4.1`) | Non-blocking | Validate peer dependency ranges & Per-Cell 4-Gate CI coverage when manifests exist |
| `P257-FND-002` | `EVRA-ADR-005` (`v1.5.0`) | Non-blocking | Run 14-case serializer suite, SSR pre-hydration Playwright checks & Native cache profiling |
| `P257-FND-003` | `EVRA-ADR-009` (`v1.5.0`) | Non-blocking | Run `SMK-01`–`SMK-12` (`attw`, ESM/CJS Context singleton, Vite dedupe, Metro modes, `Strict-ESM Edge`) |
| `P257-FND-004` | `EVRA-ADR-011` (`v1.5.0`) | Non-blocking | Run `DTR-014` isolated Changesets fixture across all 10 scenarios + CI Gates 1–3 negative tests |

---

## 7. Deferred Questions & Preserved Phase 00/01 Governance Boundaries

- **`Q-005` (`APPROVED` deferral to Phase 03 M1):** Authoring and validating the 50 component category names and descriptions remain deferred to `Phase 03 → Milestone M1 → docs/03-component-catalogue/`. [50-CATEGORY-TAXONOMY-VALIDATION.md](../../00-overview/50-CATEGORY-TAXONOMY-VALIDATION.md) (`EVRA-DOC-013`) remains `BLOCKED` / not validated; only the 8 domain ranges (`01–06` through `44–50`) are verified.
- **Deferred Phase 00 open questions:** `Q-008`, `Q-018`, `Q-020`, and `Q-021` remain deferred per [37-ADR-MAINTAINER-DECISION-REGISTER.md](../37-ADR-MAINTAINER-DECISION-REGISTER.md) Section 4.
- **Phase 01 requirement distribution (`186` total):** `165` `APPROVED`, `20` `PROPOSED`, `1` `DEFERRED` (`FR-021`) — unmodified.
