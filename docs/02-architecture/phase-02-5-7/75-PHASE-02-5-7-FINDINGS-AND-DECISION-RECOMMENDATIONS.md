# Phase 02.5.7 Findings Register & Maintainer Decision Recommendations

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-111` |
| **Title** | Phase 02.5.7 Findings Register & Maintainer Decision Recommendations |
| **Version** | `1.0.0` |
| **Status** | `IN_REVIEW` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Software Architect & Maintainer Review Auditor |
| **Reviewer** | Maintainer (`Ezhil` — Awaiting Formal Decision) |
| **Purpose** | Consolidate all findings (`P257-FND-001`–`006`), severities, evidence, implementation-test vs. doc distinctions, and explicit decision recommendations across `EVRA-ADR-002`, `005`, `009`, and `011`. |
| **Scope** | Complete Phase 02.5.7 review outcomes feeding formal Maintainer decisions in [37-ADR-MAINTAINER-DECISION-REGISTER.md](../37-ADR-MAINTAINER-DECISION-REGISTER.md) without modifying any existing ADR or setting any approval status prematurely. |
| **Source References** | [70-PHASE-02-5-7-ADR-002-MAINTAINER-REVIEW.md](./70-PHASE-02-5-7-ADR-002-MAINTAINER-REVIEW.md)–[74-PHASE-02-5-7-CROSS-ADR-CONSISTENCY-REPORT.md](./74-PHASE-02-5-7-CROSS-ADR-CONSISTENCY-REPORT.md). |
| **Related ADRs** | `EVRA-ADR-002` (`v1.4.1`), `EVRA-ADR-005` (`v1.5.0`), `EVRA-ADR-009` (`v1.5.0`), `EVRA-ADR-011` (`v1.5.0`) (all `PROPOSED`), plus `7` `ACCEPTED` ADRs. |
| **Related Documents** | [69-PHASE-02-5-7-OVERVIEW.md](./69-PHASE-02-5-7-OVERVIEW.md), [76-PHASE-02-5-7-COMPLETION-AND-REVIEW-REPORT.md](./76-PHASE-02-5-7-COMPLETION-AND-REVIEW-REPORT.md). |
| **Related Requirements** | All `186` Phase 01 requirements (`23-ARCHITECTURE-REQUIREMENTS-TRACEABILITY.md`). |
| **Decisions and Unresolved Assumptions** | Zero maintainer decisions fabricated; acceptance stays gated behind explicit human approval and downstream Phases 05–07 CI smoke verification. |
| **Traceability** | `P257-FND-001`–`006` -> ADR severity rollups (`0` Critical, `0` High, `0` Medium, `4` Low, `2` Info) -> `4` `ACCEPT` recommendations. |
| **Review Requirements** | Explicit `MANUAL` maintainer vote on `EVRA-ADR-002`, `005`, `009`, and `011` plus Phase 02 authorization. |

---

## 1. Consolidated Findings Register (`P257-FND-001` – `P257-FND-006`)

| Finding ID | Affected ADR & Section | Severity | Summary & Evidence | Implementation Testing Necessary | Recommended Maintainer Decision |
|---|---|---|---|---|---|
| `P257-FND-001` | `ADR-002` `v1.4.1`, Sec. 4.2 & Sec. 8 (`GAP-002`) | `LOW` | Dual-React (`R19` Web + `R18` Native) workspace hoisting isolation for single-manifest `@evra-ui/icons` relies on `pnpm` `shamefully-hoist=false` | Yes (`TEST_PENDING` — `SMK-10`/`11` & workspace check) | **`ACCEPT` `ADR-002`** |
| `P257-FND-002` | `ADR-005` `v1.5.0`, Sec. 4.1 (`L29`) & Sec. 4.2 (`L38`) | `LOW` | Align Pages/Vite SSR ergonomics in Phase 04–05 by exporting both `getRootThemeProps` & `getThemeInitScript` cleanly from `@evra-ui/react/server` (primary) and compatibly from root `@evra-ui/react` | Yes (`TEST_PENDING` — `SMK-07`/`08`, `DVG-008`, `DVG-007`) | **`ACCEPT` `ADR-005`** |
| `P257-FND-003` | `ADR-009` `v1.5.0`, Sec. 4.2 & `EVRA-DOC-100` (`L35–36`) | `LOW` | Phase 05 declaration emit must compute per-subpath relative hops (`../` vs `../../`) to non-exported `dist/types/_shared/<pkg>.types.d.cts` cleanly under `nodenext` | Yes (`TEST_PENDING` — `SMK-02` `attw` & `SMK-03` `skipLibCheck: false`) | **`ACCEPT` `ADR-009`** |
| `P257-FND-004` | `ADR-011` `v1.5.0`, Sec. 4 (`Scenario 3`, `L43`) | `LOW` | Clarify in Phase 05–07 fixture assertions (`DTR-014`) that `linked` unification reads releasing members inside `releases` (Scenario `4`/`8`), while untouched unreleased siblings stay independent | Yes (`TEST_PENDING` — isolated `changeset version` fixture runner) | **`ACCEPT` `ADR-011`** |
| `P257-FND-005` | Cross-ADR (`001`–`011`) | `INFO` | Full Phase 02.5.5 defect closure (`P255-FND-001`–`010`) and zero conflicts across all `9` cross-ADR consistency axes | No (Static audit complete) | Preserve `7` `ACCEPTED` ADRs |
| `P257-FND-006` | Git Baseline Governance | `INFO` | Branch HEAD advanced cleanly `ea9b2c7` -> `01d47952f1a512754420d008b651ec6e486ec2c5` (Maintainer commit landing Phase 02.5.6 changes); protected Phase 00/01 baselines intact | No (Verified read-only) | Note in Phase 02 approval record |

---

## 2. Per-ADR Finding Counts & Formal Recommendations (`Accept` / `Revise` / `Reject`)

| ADR ID | Version | Current Status | Critical | High | Medium | Low | Info | Recommendation | Mandatory Implementation & CI Gates (`TEST_PENDING` / `UNVERIFIED`) |
|---|---|---|---:|---:|---:|---:|---:|---|---|
| `EVRA-ADR-002` | `1.4.1` | `PROPOSED` | `0` | `0` | `0` | `1` | `0` | **`ACCEPT`** | `Officially Supported = NONE`; per-cell `4`-gate CI smoke (`SMK-01`–`11`, dual-React workspace check, `Chromium`/`Firefox`/`WebKit`, bare RN & Expo `51`/`52` Metro) |
| `EVRA-ADR-005` | `1.5.0` | `PROPOSED` | `0` | `0` | `0` | `1` | `0` | **`ACCEPT`** | Pure Node 14-case serializer tests, Playwright SSR/FOUC/hydration/no-JS/`display: contents` AX checks (`SMK-07`/`08`, `DVG-008`), Native `DVG-007`/`NFR-002` profiling (`TARGET_PENDING`) |
| `EVRA-ADR-009` | `1.5.0` | `PROPOSED` | `0` | `0` | `0` | `1` | `0` | **`ACCEPT`** | **`Strict-ESM Edge = UNVERIFIED`** (`SMK-12`); packed `.tgz` `SMK-01`–`11` (`attw` `node16`/`esmOnly`/`bundler`, mixed `tsc`, Vite subpath pre-bundle, Next App/Pages, Metro `false`/`true`) |
| `EVRA-ADR-011` | `1.5.0` | `PROPOSED` | `0` | `0` | `0` | `1` | `0` | **`ACCEPT`** | Isolated temp `pnpm changeset version` fixture validation across all `10` scenarios (`DTR-014`) + negative CI failure tests for Gates 1–3 |

## 3. Clear Separation: Documentation Readiness vs. Runtime Verification
* **Documentation Decisions Ready for Maintainer (`NOW`):** Accept `EVRA-ADR-002` (`v1.4.1`), `EVRA-ADR-005` (`v1.5.0`), `EVRA-ADR-009` (`v1.5.0`), and `EVRA-ADR-011` (`v1.5.0`), formally approve Phase 02 (`EVRA-DOC-037`–`112`), and authorize entry into Phase 03 Milestone `M1` (`Q-005`).
* **Runtime & Compatibility Proof (`PHASES 05–07`, `NOT_YET_PROVEN`):** None of the runtime behaviors (`SMK-01`–`12`, FOUC, hydration, Metro resolution, Vite `optimizeDeps`, `attw`, or `changeset version` execution) are verified in Phase 02 and remain strictly gated behind downstream CI execution.
