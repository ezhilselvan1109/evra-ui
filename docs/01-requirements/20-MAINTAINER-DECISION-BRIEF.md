# Phase 01 Maintainer Decision Brief & Phase 02 Entry Package

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-033` |
| **Title** | Phase 01 Maintainer Decision Brief & Phase 02 Entry Package |
| **Version** | `1.1.0` |
| **Status** | `IN_REVIEW` |
| **Owner** | Principal Software Architect & Requirements Engineering Lead |
| **Created Date** | `2026-12-16` |
| **Updated Date** | `2026-12-16` |
| **Purpose** | Provide an independent Phase 01.2 maintainer review synthesis, decision-by-decision evaluation (`DEC-P1-001`–`DEC-P1-004`), Phase 02 entry checklist, outstanding risks, and explicit un-preselected maintainer sign-off fields. |
| **Scope** | All Phase 01 deliverables (`EVRA-DOC-014`–`033`, plus companion Phase 01.3 reconciliation report `EVRA-DOC-034`) and `186` requirements evaluated against Phase 00 commit `cd4f829`, Phase 01.2 review-base commit `0146e72`, and current remote `HEAD` `3040d23`. |
| **Related Documents** | [01-PHASE-01-OVERVIEW.md](./01-PHASE-01-OVERVIEW.md), [05-ASSUMPTIONS-AND-CONSTRAINTS.md](../00-overview/05-ASSUMPTIONS-AND-CONSTRAINTS.md), [14-REQUIREMENTS-TRACEABILITY-MATRIX.md](./14-REQUIREMENTS-TRACEABILITY-MATRIX.md), [15-REQUIREMENTS-ACCEPTANCE-CRITERIA.md](./15-REQUIREMENTS-ACCEPTANCE-CRITERIA.md), [16-PHASE-01-VALIDATION-REPORT.md](./16-PHASE-01-VALIDATION-REPORT.md), [17-PHASE-01-COMPLETION-AND-REVIEW-REPORT.md](./17-PHASE-01-COMPLETION-AND-REVIEW-REPORT.md), [18-REQUIREMENTS-QUALITY-AUDIT.md](./18-REQUIREMENTS-QUALITY-AUDIT.md), [19-REQUIREMENTS-DECISION-REGISTER.md](./19-REQUIREMENTS-DECISION-REGISTER.md), [21-PHASE-01-3-RECONCILIATION-REPORT.md](./21-PHASE-01-3-RECONCILIATION-REPORT.md) |

---

## 1. Purpose and Review Scope

This brief summarizes the independent **Phase 01.2 Final Maintainer Review** of EVRA UI Requirements Engineering (`docs/01-requirements/`). Its purpose is to equip the project maintainer with verified evidence, trade-off analyses, Phase 02 entry prerequisites, and explicit decision records (`PENDING` maintainer authorization).

> **Governance Guardrail:** Neither the review author nor any AI agent has approved Phase 01 documents, altered Phase 00 approved baselines (`EVRA-DOC-001`–`013`), invented 50-category names (`Q-005` deferral preserved), committed changes, or begun Phase 02 (`docs/02-architecture/`).

---

## 2. Repository Baseline (Verified Live State)

| Audit Attribute | Verified Live Value |
|---|---|
| **Repository** | `https://github.com/ezhilselvan1109/evra-ui.git` (`D:\learning\evra-ui`) |
| **Current Branch** | `dev/create-document` |
| **Phase 01.2 Review Base / Parent Commit** | `0146e722e2dee9b18d498dbd1a5ce5c114602810` (`docs: add Phase 01 requirements engineering documentation and deliverables`) |
| **Phase 01.2 Documentation Commit / Current Remote HEAD** | `3040d23727e0abfaf4bc7e4aca53d73138468f88` (`docs: add Phase 01 requirements engineering documentation and reports`) |
| **Prior Phase 00 Approved Commit** | `cd4f829da3cbc8a4b42b3d7b6a33f062b37c7195` (`docs: approve Phase 00 documentation`) |
| **Verification Date** | `2026-12-16` |
| **Phase 00 Baseline & Source Integrity** | `13` `APPROVED` docs (`docs/00-overview/`), `2` source files (`docs/resource/`), `README.md`, and `LICENSE` unchanged vs. `cd4f829` (`git diff --exit-code cd4f829` = `0`) |
| **Reserved Downstream Directories (`docs/02`–`08/`)** | All empty (`0` files); Phase 02 not started |
| **Implementation / Config Files** | Zero (`package.json`, `pnpm-workspace.yaml`, `turbo.json`, `tsconfig.json`, `packages/`, `apps/`, `src/` absent) |

---

## 3. Phase 01 Deliverable Inventory (`EVRA-DOC-014`–`033`, plus `EVRA-DOC-034`)

All Phase 01 deliverables in `docs/01-requirements/` hold `Status: IN_REVIEW`:
* **Foundation (Group A):** `EVRA-DOC-014` (`01-PHASE-01-OVERVIEW.md`, `v1.3.0`), `EVRA-DOC-015` (`02-STAKEHOLDER-AND-USER-ANALYSIS.md`, `v1.0.0`), `EVRA-DOC-016` (`03-USER-PERSONAS-AND-USE-CASES.md`, `v1.0.0`), `EVRA-DOC-017` (`04-PRODUCT-REQUIREMENTS-OVERVIEW.md`, `v1.0.0`).
* **Functional & Behavior (Group B):** `EVRA-DOC-018` (`05-FUNCTIONAL-REQUIREMENTS.md`, `v1.1.0`), `EVRA-DOC-019` (`06-COMPONENT-BEHAVIOR-AND-API-REQUIREMENTS.md`, `v1.1.0`), `EVRA-DOC-020` (`07-THEMING-AND-STYLING-REQUIREMENTS.md`, `v1.1.0`).
* **Quality, Platform & Accessibility (Group C):** `EVRA-DOC-021` (`08-NON-FUNCTIONAL-REQUIREMENTS.md`, `v1.1.0`), `EVRA-DOC-022` (`09-PLATFORM-AND-COMPATIBILITY-REQUIREMENTS.md`, `v1.1.0`), `EVRA-DOC-023` (`10-ACCESSIBILITY-REQUIREMENTS.md`, `v1.1.0`).
* **DX, Docs, Testing & Release (Group D):** `EVRA-DOC-024` (`11-DEVELOPER-EXPERIENCE-REQUIREMENTS.md`, `v1.1.0`), `EVRA-DOC-025` (`12-DOCUMENTATION-AND-TESTING-REQUIREMENTS.md`, `v1.1.0`), `EVRA-DOC-026` (`13-RELEASE-AND-COMPATIBILITY-REQUIREMENTS.md`, `v1.1.0`).
* **Traceability, Audit & Review Governance (Group E):** `EVRA-DOC-027` (`14-REQUIREMENTS-TRACEABILITY-MATRIX.md`, `v1.1.0`), `EVRA-DOC-028` (`15-REQUIREMENTS-ACCEPTANCE-CRITERIA.md`, `v1.2.0`), `EVRA-DOC-029` (`16-PHASE-01-VALIDATION-REPORT.md`, `v1.3.0`), `EVRA-DOC-030` (`17-PHASE-01-COMPLETION-AND-REVIEW-REPORT.md`, `v1.3.0`), `EVRA-DOC-031` (`18-REQUIREMENTS-QUALITY-AUDIT.md`, `v1.0.0`), `EVRA-DOC-032` (`19-REQUIREMENTS-DECISION-REGISTER.md`, `v1.2.0`), `EVRA-DOC-033` (`20-MAINTAINER-DECISION-BRIEF.md`, `v1.1.0`), plus Phase 01.3 reconciliation report `EVRA-DOC-034` (`21-PHASE-01-3-RECONCILIATION-REPORT.md`, `v1.0.0`).

---

## 4. Independent Requirements Quality Review Summary

Independent review of all `186` requirements originally evaluated at Phase 01.2 review-base commit `0146e72` (preserved unchanged in commit `3040d23`) confirms:
1. **Architecture & Platform Separation:** Approved baseline (`TypeScript`, `pnpm`, `Turborepo`, React/Next.js CSS Modules + CSS Variables, React Native/Expo `StyleSheet`, selective 3-tier Hybrid `STYLED_ONLY` / `STYLED_WITH_BASIC_BEHAVIOR` / `HEADLESS_AND_STYLED`, JS & TS consumers, MIT license) is intact. `SHARED` (`74`), `PLATFORM_ADAPTED` (`61`), `WEB_ONLY` (`29`), and `NATIVE_ONLY` (`22`) requirements preserve strict shared-vs-platform boundaries with zero DOM/CSS/`react-native` leakage in shared foundations.
2. **DAG, Priority & Normative Hygiene:** `0` dependency cycles, `0` priority inversions, `100%` origin traceability (`APPROVED_PROJECT_BASELINE`: `82`, `SOURCE_MATERIAL`: `50`, `ENGINEERING_RECOMMENDATION`: `31`, `EXTERNAL_STANDARD`: `23`), `0` `APPROVED` requirements (`UNDER_REVIEW`: `165`, `PROPOSED`: `20`, `DEFERRED`: `1`), and coherent normative strength (`MUST`/`SHOULD`/`MAY`) with documented `SHOULD` deviation rules.
3. **Implementation Non-Prescription:** Preserved open Phase 02 choices (`Q-002` package names, `Q-003` boundaries, `Q-010` exports, `Q-013` ESM/CJS, `Q-014` CSS distribution, `Q-015` theme resolution, `Q-016` bundlers, `Q-017` test runners, `Q-019` `onPress`/`onClick`/`sx`) without locking premature mechanics. Mentioned `--evra-*` custom properties align with `EVRA-DOC-005` Sec. 3.3, and `forwardRef`/`useId` appear solely as version-gated/illustrative compliance considerations pending `Q-001`.
4. **Traceability & Taxonomy Integrity:** `186`/`186` rows reconcile 1-to-1 in `EVRA-DOC-027`; `Q-005` (`APPROVED` Phase 03 M1 deferral) remains intact, `EVRA-DOC-013` taxonomy validation remains `BLOCKED`, and `0` category names were invented.
5. **Phase 01.2 / 01.3 Governance Observations:**
   * Commit history progressed from review-base `0146e72` to Phase 01.2 documentation commit `3040d23`; Phase 01.3 reconciliation ([21-PHASE-01-3-RECONCILIATION-REPORT.md](./21-PHASE-01-3-RECONCILIATION-REPORT.md), `EVRA-DOC-034`) aligns `DEC-P1-004` (`EVRA-DOC-014`–`033`), commit citations, and conditional approval language.
   * For `DEC-P1-002`, downstream Phase 02/05/06 benchmark ratification should require a recorded baseline benchmark PR + Maintainer/Lead sign-off (captured explicitly below and in Phase 02/06 specs) before any `TARGET_PENDING` cell becomes a blocking numeric release gate.

---

## 5. Maintainer Decision-by-Decision Analysis (`DEC-P1-001`–`DEC-P1-004`)

### `DEC-P1-001` — WCAG Target Edition (Web Accessibility Baseline)

| Field | Analysis |
|---|---|
| **Decision ID** | `DEC-P1-001` |
| **Problem Statement** | `EVRA-DOC-006` Sec. 4.2 left W3C WCAG 2.1 Level AA vs. WCAG 2.2 Level AA unselected. Phase 04 component specs and Phase 06 automated/manual test gates require a definite web WCAG baseline (`NFR-019`, `A11Y-005`, `A11Y-016`, `DTR-011`). |
| **Available Options** | **Option A:** Lock **WCAG 2.1 Level AA** as the minimum web target, treating WCAG 2.2 AA additions as optional `SHOULD` guidance.<br>**Option B:** Lock **WCAG 2.2 Level AA** (W3C Recommendation, Oct 2023) as EVRA UI's web component engineering target.<br>**Option C:** Defer exact WCAG 2.1 vs. 2.2 lock to the **Phase 02 Accessibility ADR** (`docs/02-architecture/`), allowing Phase 01 approval without blocking Phase 02 initiation. |
| **Recommended Option** | **Option B (`WCAG 2.2 Level AA`)** *(or **Option C** if maintainer prefers ADR evaluation alongside `Q-017` test tooling before locking 2.2 automated rule coverage)*. |
| **Technical Justification** | WCAG 2.2 is strictly backward-compatible with WCAG 2.1 and adds component-critical AA criteria directly relevant to overlays, compact controls, and custom widgets: **`2.4.11` Focus Not Obscured (Minimum)**, **`2.5.7` Dragging Movements**, and **`2.5.8` Target Size (Minimum: `24x24 CSS px`)** alongside `1.4.11` Non-Text Contrast (`>= 3:1`) and `2.4.7` Focus Visible (`A11Y-005`). Building on WCAG 2.2 AA up front prevents Phase 04/06 redesigns. Note: neither Option A nor Option B claims third-party legal certification (final app accessibility remains consumer-dependent). |
| **Consequences** | *If Option B:* Phase 04 `EVRA-COMP-xxx` specs and Phase 06 QA gates (`DTR-011`) must include `2.4.11`/`2.5.7`/`2.5.8` checks; because automated `axe` rulesets do not cover all 2.2 criteria identically, manual/custom layout assertions supplement CI (`Q-017`). *If Option A:* Slightly simpler initial CI tooling parity at the cost of trailing current W3C AA norms. |
| **Affected Documents** | [08-NON-FUNCTIONAL-REQUIREMENTS.md](./08-NON-FUNCTIONAL-REQUIREMENTS.md) (`NFR-019`), [10-ACCESSIBILITY-REQUIREMENTS.md](./10-ACCESSIBILITY-REQUIREMENTS.md) (Sec. 1, `A11Y-005`, `A11Y-016`), [12-DOCUMENTATION-AND-TESTING-REQUIREMENTS.md](./12-DOCUMENTATION-AND-TESTING-REQUIREMENTS.md) (`DTR-011`), [19-REQUIREMENTS-DECISION-REGISTER.md](./19-REQUIREMENTS-DECISION-REGISTER.md) |
| **Maintainer Decision** | `PENDING` *(Select: `[ ] Option A` / `[ ] Option B` / `[ ] Option C`)* |
| **Approval Authority** | `MAINTAINER` |

---

### `DEC-P1-002` — Retention & Governance of `TARGET_PENDING` Benchmarks

| Field | Analysis |
|---|---|
| **Decision ID** | `DEC-P1-002` |
| **Problem Statement** | Eight quantitative thresholds (`NFR-001` web render time, `NFR-002` RN frame/style resolution time, `NFR-009` Turborepo incremental CI duration, `NFR-015` per-component gzipped KB, `NFR-016` compiled CSS KB, `NFR-017` tree-shaking dead-code exclusion ratio, `NFR-027` & `DTR-009` shared unit coverage %) currently carry `TARGET_PENDING` rather than guessed numeric limits. |
| **Available Options** | **Option A:** Retain all `8` thresholds as `TARGET_PENDING` in Phase 01 under `EVRA-DOC-021` Sec. 3 governance, requiring recorded benchmark baseline measurements + Maintainer/QA Lead sign-off in Phase 02/05/06 before transitioning metrics to blocking CI thresholds.<br>**Option B:** Hold Phase 01 approval and assign provisional numeric targets before Phase 02 architecture (`Q-003`, `Q-010`, `Q-013`–`017`) is designed. |
| **Recommended Option** | **Option A (Retain `TARGET_PENDING` Governance + Downstream Benchmark Gate)** |
| **Technical Justification** | All 8 metrics already specify: (1) exact pending metric, (2) proposed measurement method, (3) owner role, (4) target phase (`Phase 02/05/06`), and (5) blocking Phase 02 ADR dependency (`Q-003`/`Q-010`/`Q-013`–`017`). Note `NFR-027` and `DTR-009` share one aligned shared-logic coverage threshold. Without a chosen bundler (`Q-016`), CSS strategy (`Q-014`), or test runner (`Q-017`), fixed ms/KB/% numbers would be fabricated estimates violating `EVRA-DOC-008` truthfulness rules. Releasing Phase 01 with explicit acceptance governance (Phase 02/05/06 baseline PR + Maintainer/Lead sign-off) keeps requirements honest and verifiable. |
| **Consequences** | Phase 01 closes cleanly without fabricated targets; Phase 02/05/06 engineering plans MUST include explicit benchmark calibration tasks to replace `TARGET_PENDING` prior to component `stable` promotion (`CBR-014`, `RCR-009`). |
| **Affected Documents** | [08-NON-FUNCTIONAL-REQUIREMENTS.md](./08-NON-FUNCTIONAL-REQUIREMENTS.md) (Sec. 1, Sec. 3, `NFR-001`/`002`/`009`/`015`/`016`/`017`/`027`), [12-DOCUMENTATION-AND-TESTING-REQUIREMENTS.md](./12-DOCUMENTATION-AND-TESTING-REQUIREMENTS.md) (`DTR-009`), [15-REQUIREMENTS-ACCEPTANCE-CRITERIA.md](./15-REQUIREMENTS-ACCEPTANCE-CRITERIA.md) (`AC-003`), [19-REQUIREMENTS-DECISION-REGISTER.md](./19-REQUIREMENTS-DECISION-REGISTER.md) |
| **Maintainer Decision** | `PENDING` *(Select: `[ ] Option A` / `[ ] Option B`)* |
| **Approval Authority** | `MAINTAINER` |

---

### `DEC-P1-003` — Priority Rebalance (`108` `P0` / `66` `P1` / `12` `P2` / `0` `P3`)

| Field | Analysis |
|---|---|
| **Decision ID** | `DEC-P1-003` |
| **Problem Statement** | Phase 01.1 reclassified `11` requirements from `P0` to `P1` (`A11Y-016`, `NFR-017`, `DXR-006`, `DXR-011`, `DXR-014`, `DTR-001`, `DTR-002`, `DTR-004`, `DTR-005`, `DTR-006`, `RCR-008`) to fix `27` priority inversions and align documentation/touch-target recommendations consistently, yielding `108` `P0`, `66` `P1`, `12` `P2`, `0` `P3`. |
| **Available Options** | **Option A:** Ratify the current **`108` `P0` / `66` `P1` / `12` `P2` / `0` `P3`** distribution.<br>**Option B:** Request targeted adjustments (e.g., elevate `DTR-001`/`002`/`004`–`006`, `RCR-008`, `FR-044`, `NFR-024`, `CBR-004`, and `PLR-018` together to `P0`, or trim any non-runtime `P0` governance rules).<br>**Option C:** Conduct a broader priority reassessment before Phase 02. |
| **Recommended Option** | **Option A (Ratify Current Priority Distribution)** |
| **Technical Justification** | Independent audit of all `108` `P0` items confirms each represents genuine core library operation, safety, platform isolation, core accessibility (`A11Y-001`–`005`, `007`–`009`, `012`–`015`), security (`NFR-013`–`014`), or mandatory spec/verification gates (`FR-043`, `NFR-023`, `DTR-008`–`011`/`013`/`014`, `RCR-001`–`003`, `007`, `009`). All `11` downgrades to `P1` resolved real contradictions (`A11Y-016` had `SHOULD` with compact exceptions; `NFR-017` now matches `FR-048`/`NFR-015`–`018`; consumer doc deliverables `DXR-006`/`011`/`014` and `DTR-001`/`002`/`004`–`006` match `FR-044`/`NFR-024`/`CBR-004`; release doc matrix `RCR-008` matches `PLR-018`). `0` priority inversions exist across `186` requirements. *(Note: `NFR-011` stays `P0` as the CI compatibility verification invariant while `RCR-008` `P1` is its published release-note artifact.)* |
| **Consequences** | Phase 02–07 task planning uses `P0` cleanly as strict release/viability blockers and `P1` as initial-product capability targets without forcing `100%` doc portal polish ahead of runtime verification. |
| **Affected Documents** | [08-NON-FUNCTIONAL-REQUIREMENTS.md](./08-NON-FUNCTIONAL-REQUIREMENTS.md), [10-ACCESSIBILITY-REQUIREMENTS.md](./10-ACCESSIBILITY-REQUIREMENTS.md), [11-DEVELOPER-EXPERIENCE-REQUIREMENTS.md](./11-DEVELOPER-EXPERIENCE-REQUIREMENTS.md), [12-DOCUMENTATION-AND-TESTING-REQUIREMENTS.md](./12-DOCUMENTATION-AND-TESTING-REQUIREMENTS.md), [13-RELEASE-AND-COMPATIBILITY-REQUIREMENTS.md](./13-RELEASE-AND-COMPATIBILITY-REQUIREMENTS.md), [14-REQUIREMENTS-TRACEABILITY-MATRIX.md](./14-REQUIREMENTS-TRACEABILITY-MATRIX.md), [17-PHASE-01-COMPLETION-AND-REVIEW-REPORT.md](./17-PHASE-01-COMPLETION-AND-REVIEW-REPORT.md), [18-REQUIREMENTS-QUALITY-AUDIT.md](./18-REQUIREMENTS-QUALITY-AUDIT.md) |
| **Maintainer Decision** | `PENDING` *(Select: `[ ] Option A` / `[ ] Option B` / `[ ] Option C`)* |
| **Approval Authority** | `MAINTAINER` |

---

### `DEC-P1-004` — Phase 01 Final Approval & Phase 02 Authorization

| Field | Analysis |
|---|---|
| **Decision ID** | `DEC-P1-004` |
| **Problem Statement** | Determine whether `EVRA-DOC-014` through `EVRA-DOC-033` pass all Phase 01 acceptance gates (`AC-001`–`AC-012`) for formal `MANUAL` promotion (`IN_REVIEW` -> `APPROVED`), final Git commit/push on `dev/create-document`, and opening Phase 02 (`docs/02-architecture/`). |
| **Available Options** | **Option A:** Approve Phase 01 (`EVRA-DOC-014`–`033` `IN_REVIEW` -> `APPROVED`), ratify decisions `DEC-P1-001`–`003`, authorize Git commit/push on `dev/create-document`, and authorize starting Phase 02 Architecture & ADRs.<br>**Option B:** Conditionally hold Phase 01 promotion until requested edits or ADR decisions are updated first. |
| **Recommended Option** | **Option A (Ready for Maintainer Approval upon ruling on `DEC-P1-001`–`003`)** |
| **Technical Justification** | All `18` semantic findings (`REV-001`–`018`) are resolved or cleanly escalated (`0` critical/high open defects), `186`/`186` requirements verify 1-to-1 in an acyclic DAG with `0` priority inversions, `0` broken citations, `0` broken links, untouched Phase 00 baselines (`EVRA-DOC-001`–`013`), `Q-005` M1 deferral intact, and zero code/config leakage. Note that once `DEC-P1-004` is approved, promoting document status (`IN_REVIEW` -> `APPROVED`) and recording approval metadata + Phase 00/01 handoff happens strictly under maintainer authorization (`EVRA-DOC-008` Sec. 5). |
| **Consequences** | Unlocks Phase 02 (`docs/02-architecture/` — `EVRA-ADR-xxx` authoring) while keeping `Q-005` 50-category enumeration deferred to Phase 03 `M1` and runtime code prohibited until Phase 05+. |
| **Affected Documents** | All Phase 01 deliverables (`EVRA-DOC-014`–`033`) and Phase 02 directory gate (`docs/02-architecture/`) |
| **Maintainer Decision** | `PENDING` *(Select: `[ ] Option A` / `[ ] Option B`)* |
| **Approval Authority** | `MAINTAINER` |

---

## 6. Phase 02 Entry Criteria & Decision Sequencing Checklist

| Prerequisite / Architectural Decision | Timing Category | Current State | Phase 02 Entry Gate / Impact |
|---|---|---|---|
| **Phase 01 Docs (`EVRA-DOC-014`–`033`) `APPROVED` (`DEC-P1-004`)** | **Required BEFORE Phase 02** | `IN_REVIEW` (`PENDING`) | Mandatory sequential FlowPilot / `EVRA-DOC-008` gate (`AC-011`) |
| **Priority Distribution (`DEC-P1-003`) & `TARGET_PENDING` Policy (`DEC-P1-002`)** | **Required BEFORE Phase 02** | `PROPOSED` (`PENDING`) | Fixes baseline severity tiers and benchmark calibration obligations |
| **WCAG Edition Lock (`DEC-P1-001`: 2.1 AA vs. 2.2 AA)** | **Before Phase 02 OR Early Phase 02 ADR** | `PROPOSED` (`PENDING`) | If Option C chosen, becomes first Accessibility ADR in Phase 02 |
| **Runtime Compatibility Floors (`Q-001`, `Q-011`, `Q-012`: React, RN, Node LTS, Next.js, Expo)** | **Must Resolve IN Phase 02 (`EVRA-ADR-xxx`)** | Open (`EVRA-DOC-006`) | High-priority initial ADR (`RSK-001`); resolves `ASM-005`/`006` & `CON-008` |
| **Package Naming (`Q-002`) & Monorepo Boundaries (`Q-003`)** | **Must Resolve IN Phase 02 (`EVRA-ADR-xxx`)** | Open (`EVRA-DOC-006`) | Defines workspace package map & shared/headless/platform split |
| **Public Export Strategy (`Q-010`) & ESM/CommonJS (`Q-013`)** | **Must Resolve IN Phase 02 (`EVRA-ADR-xxx`)** | Open (`EVRA-DOC-006`) | Governs Metro + Next.js RSC + tree-shaking compatibility (`RSK-003`) |
| **CSS Distribution (`Q-014`), Theme Resolution (`Q-015`), Build/Transpilation (`Q-016`)** | **Must Resolve IN Phase 02 (`EVRA-ADR-xxx`)** | Open (`EVRA-DOC-006`) | Defines CSS variable injection, SSR anti-flash, RN `StyleSheet` caching, build tools |
| **OSS Pattern Evaluation (`Q-007`), `SRC-002` Triage (`Q-004`), `onPress`/`onClick`/`sx` (`Q-019`), License Policy (`Q-009`), Next.js/Expo Boundaries** | **Must Resolve IN Phase 02 (`EVRA-ADR-xxx`)** | Open (`EVRA-DOC-006`) | Establishes API conventions and dependency guardrails prior to Phase 04/05 |
| **Test Runner Selection (`Q-017`) & CI Validation Pipeline (`Q-006`)** | **Phase 02 / Phase 06 (`EVRA-ADR-xxx`)** | Open (`EVRA-DOC-006`) | Can be selected in Phase 02 ADR and implemented in Phase 05/06 |
| **50-Category Enumeration (`Q-005` `APPROVED`) & `ComponentLayer` (`Q-020`) & `ProductCard`/Complex Widgets (`Q-021`)** | **Deferred to Phase 03–04** | `Q-005` `APPROVED`; `020`/`021` Open | Must NOT block Phase 02; resolved in Phase 03 Milestone `M1` |
| **FlowPilot Local Manifests (`Q-008`), Branch Protection (`Q-018`), Exact `TARGET_PENDING` Numerics** | **Deferred to Phase 05–07** | Open (`PROPOSED` governance) | Resolved during workspace scaffolding, benchmarking, and release setup |

---

## 7. Outstanding Risks Requiring Phase 02 Tracking

High-impact open risks from [01-PHASE-01-OVERVIEW.md](./01-PHASE-01-OVERVIEW.md) Section 6 (`RSK-001`–`RSK-010`):
* **`RSK-001` (`Q-001`, `Q-011`, `Q-012`):** Unresolved React/RN/Node/Next.js/Expo compatibility floors — must be prioritized as early Phase 02 ADR.
* **`RSK-003` (`Q-013`, `Q-014`, `Q-016`):** Metro vs. Next.js SSR resolution conflicts on ESM/CJS & CSS Modules — must be verified cleanly in Phase 02 architecture design.
* **`RSK-006` (`Q-015`):** Theme resolution mismatch causing Next.js SSR flicker or RN allocation overhead.
* **`RSK-008` (`A11Y-001`–`020`):** Accessibility parity drift between Web WAI-ARIA/keyboard and Native VoiceOver/TalkBack semantics.

---

## 8. Maintainer Approval Sign-Off Block (`MANUAL` Only)

| Approval Gate | Required Maintainer Ruling | Maintainer Status | Sign-Off Date |
|---|---|---|---|
| **`DEC-P1-001` (WCAG 2.1 vs. 2.2 AA)** | Select Option A / Option B / Option C | `PENDING` | `YYYY-MM-DD` |
| **`DEC-P1-002` (`TARGET_PENDING` Governance)** | Select Option A / Option B | `PENDING` | `YYYY-MM-DD` |
| **`DEC-P1-003` (Priority Distribution `108/66/12/0`)** | Select Option A / Option B / Option C | `PENDING` | `YYYY-MM-DD` |
| **`DEC-P1-004` (Phase 01 Approval & Phase 02 Gate)** | Select Option A / Option B + Authorize Commit/Push & Status Promotion | `PENDING` | `YYYY-MM-DD` |
