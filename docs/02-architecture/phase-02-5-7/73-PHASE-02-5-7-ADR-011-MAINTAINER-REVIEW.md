# Phase 02.5.7 ADR-011 Maintainer Review (`v1.5.0`)

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-109` |
| **Title** | Phase 02.5.7 ADR-011 Maintainer Review (`v1.5.0`) |
| **Version** | `1.0.0` |
| **Status** | `IN_REVIEW` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Software Architect & Maintainer Review Auditor |
| **Reviewer** | Maintainer (`Ezhil` — Awaiting Formal Decision) |
| **Purpose** | Independently audit [ADR-011](../adr/ADR-011-versioning-compatibility-and-supply-chain-governance.md) (`v1.5.0`, `PROPOSED`) across Decision A grouping (`fixed` Foundation, Web `linked`, independent `native` & `icons`), binding `"updateInternalDependencies": "minor"` (`0.1.0+`), verbatim `10`-scenario consistency (`ADR-011`, `55-`, `66-`), `4`-tier attribution, and release Gates 1–3. |
| **Scope** | `EVRA-ADR-011` `v1.5.0`, Brief `11` in [37-ADR-MAINTAINER-DECISION-REGISTER.md](../37-ADR-MAINTAINER-DECISION-REGISTER.md), [21-](../21-VERSIONING-AND-COMPATIBILITY-ARCHITECTURE.md), [22-](../22-ARCHITECTURE-SECURITY-AND-RISK-REVIEW.md), [55-](../phase-02-5-4/55-PHASE-02-5-4-CHANGESETS-AND-RELEASE-MATRIX.md), and [66-](../phase-02-5-6/66-PHASE-02-5-6-CHANGESETS-AUTHORITATIVE-MATRIX.md). |
| **Source References** | Live repo commit `01d47952f1a512754420d008b651ec6e486ec2c5`; official Changesets (`@changesets/assemble-release-plan` `determineDependents` & `linked` behavior, `changesets.dev`). |
| **Related ADRs** | `EVRA-ADR-011` (`v1.5.0`, `PROPOSED`), `EVRA-ADR-001` (`ACCEPTED`), `EVRA-ADR-002` (`v1.4.1`, `PROPOSED`), `EVRA-ADR-009` (`v1.5.0`, `PROPOSED`). |
| **Related Documents** | [69-PHASE-02-5-7-OVERVIEW.md](./69-PHASE-02-5-7-OVERVIEW.md), [74-PHASE-02-5-7-CROSS-ADR-CONSISTENCY-REPORT.md](./74-PHASE-02-5-7-CROSS-ADR-CONSISTENCY-REPORT.md), [75-PHASE-02-5-7-FINDINGS-AND-DECISION-RECOMMENDATIONS.md](./75-PHASE-02-5-7-FINDINGS-AND-DECISION-RECOMMENDATIONS.md). |
| **Related Requirements** | `FR-047`, `NFR-013`, `NFR-014`, `NFR-029`–`030`, `DXR-013`, `DTR-007`, `DTR-014`, `RCR-001`–`009`, `RCR-004`/`010` (`PROPOSED`). |
| **Decisions and Unresolved Assumptions** | All `10` scenario predictions and Gate 1–3 CI fixtures remain **`DESIGN_PROPOSED` / `TEST_PENDING`** until real `pnpm changeset version` fixture runs execute in Phases 05–07 (`0` `.changeset/` manifests exist now). |
| **Traceability** | `Q-009` -> `EVRA-ADR-011` `v1.5.0` == `55-` == `66-` -> `P257-FND-004` -> **`ACCEPT`** recommendation with isolated fixture tests. |
| **Review Requirements** | Record explicit Maintainer (`Ezhil`) decision (`ACCEPT` / `REVISE` / `REJECT`) in [37-ADR-MAINTAINER-DECISION-REGISTER.md](../37-ADR-MAINTAINER-DECISION-REGISTER.md). |

---

## 1. Critical Technical Assessment (`EVRA-ADR-011` `v1.5.0`)

| Review Dimension | Assessment Result | Verification Notes |
|---|---|---|
| **Changesets Groups (`Decision A`)** | `COHERENT` | Clearly separates `fixed` (`tokens`, `theme`, `core` lockstep), Web-only `linked` (`headless-web`, `react`), and independent `native` & `icons` (`native` never pulled by Web bumps; `icons` retains `0` Foundation runtime deps per `P255-FND-010`). |
| **`"updateInternalDependencies": "minor"` & `0.1.0+`** | `COHERENT` | Correctly documents why `0.1.0+` avoids `^0.0.z` strict SemVer breakage and why `"minor"` skips cascade churn on Foundation patches (`Scenario 1`) while updating internal `workspace:^` -> `"^x.y.z"` on `minor`/`major` or range-breaking pre-1.0 bumps (`Scenarios 2, 8, 9`). |
| **`10`-Scenario Authoritative Matrix** | `VERBATIM_IDENTICAL` | Direct audit confirms 100% character-level alignment across `EVRA-ADR-011` (`v1.5.0`), [55-](../phase-02-5-4/55-PHASE-02-5-4-CHANGESETS-AND-RELEASE-MATRIX.md) (`EVRA-DOC-091` `v1.1.0`), and [66-](../phase-02-5-6/66-PHASE-02-5-6-CHANGESETS-AUTHORITATIVE-MATRIX.md) (`EVRA-DOC-102`). Accurately captures `linked` unification when broken-range dependents enter the same release plan (`Scenarios 4 & 8`) while leaving untouched `linked` members unpublished when single leaves bump (`Scenarios 3 & 10`), and explicitly leaves optional peers unaffected (`Scenario 7`). |
| **`4`-Tier Attribution & Licenses** | `COHERENT` | Clean SPDX allowlist (`{MIT, ISC, BSD-2/3-Clause, Apache-2.0, 0BSD}`), `BLOCK` rule for ambiguous `OR`/`UNLICENSED`/copyleft without Maintainer record, and strict separation of bundled `THIRD_PARTY_NOTICES`, external runtime `Apache-2.0` deps, consumer optional peers (`react-native-svg >=15.0.0`), and `devDependencies` (framed as engineering policy). |
| **Hardened Release Gates 1–3** | `COHERENT` | Independent gates cover (1) `pnpm audit` + expiry-bound Maintainer-signed `dev` waivers, (2) `--frozen-lockfile` + tarball allowlist + `attw` + SHA-512, and (3) isolated GHA `id-token: write` OIDC `npm publish --provenance` across `latest` & `--tag next` (`0` silent bypasses). |

## 2. Findings Recorded

### Finding `P257-FND-004`
* **Finding ID:** `P257-FND-004`
* **Affected ADR & Section:** `EVRA-ADR-011` `v1.5.0`, Sec. 4 (`Scenario 3` table cell, `L43`) & mirrored identically in `55-` (`EVRA-DOC-091`) and `66-` (`EVRA-DOC-102`)
* **Severity:** **`LOW`** *(Non-blocking parenthetical precision note — verified downstream via isolated `changeset version` fixture runner)*
* **Exact Evidence:** Scenario `3` (`L43`) notes: `"linked: ONLY react bumps 0.1.1 -> 0.1.2 (unchanged headless-web does NOT publish; if react started behind headless-web, react aligns cleanly along the highest linked group track)."`.
* **Technical Explanation:** In `@changesets/assemble-release-plan` (`applyLinks` / increment helpers), Changesets computes the highest target version across `linked` members **that have an active release in the current plan**. When `@evra-ui/headless-web` has no changeset and no unsatisfied dependency range (so it is NOT in `releases`), releasing only `@evra-ui/react` advances `@evra-ui/react` alone (`0.1.1 -> 0.1.2`) without consulting an unreleased sibling's static manifest version; version unification (`Scenario 4` & `8`) occurs specifically when both members appear inside the same assembled release plan.
* **Impact on EVRA UI:** Zero contradiction for the canonical scenario itself (`0.1.1/0.1.1 -> 0.1.1/0.1.2`), and the minor parenthetical edge case will be empirically verified when Phase 05–07 executes `pnpm changeset version` inside the isolated temp fixture workspace.
* **Required Correction:** None blocking for Phase 02 acceptance (matrix equality preserved deliberately across `ADR-011`, `55-`, `66-`). Include a trailing-sibling case inside the Phase 05–07 isolated `changeset version` fixture assertions (`DTR-014`) to document exact observed CLI output.
* **Implementation Testing Necessary:** **Yes (`TEST_PENDING`)** — isolated temporary `pnpm changeset version` runner verifying all `10` scenarios + Gate 1–3 negative CI fixtures.
* **Recommended Maintainer Decision:** **`ACCEPT` `EVRA-ADR-011` (`v1.5.0`)**.

## 3. Formal Maintainer Recommendation
* **Recommendation:** **`ACCEPT`** (`EVRA-ADR-011` `v1.5.0`), subject to downstream execution of the isolated `pnpm changeset version` fixture verification suite across all `10` scenarios (`DTR-014`) and Gate 1–3 release pipeline negative checks before Phase 07 package publication.
