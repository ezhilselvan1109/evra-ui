# Phase 04 M2.3 — Component Specification Governance Overview

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-387` |
| **Title** | Phase 04 M2.3 — Component Specification Governance Overview |
| **Version** | `1.0.0` |
| **Status** | `READY_FOR_REVIEW` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Software Architect & Specification Governance Lead |
| **Reviewer** | `Ezhil` *(Maintainer Review Gate)* |
| **Scope** | Operational governance for Phase 04 Milestone M2.3 covering `155` canonical EVRA UI components (`EVRA-COMP-001`–`155`) across `8` taxonomy domains without initiating runtime implementation. |
| **Purpose** | Anchor M2.3 strictly to the frozen Phase 03 canonical inventory baseline (`dbf2832`), accepted ADRs (`EVRA-ADR-001`–`011`), and approved M2.1 specification standards (`EVRA-DOC-147`–`172`). |
| **Source References** | [04-M2-2-5-FINAL-CANONICAL-COMPONENT-REGISTRY.md](../../02-component-inventory/05-frozen-inventory-baseline/04-M2-2-5-FINAL-CANONICAL-COMPONENT-REGISTRY.md) (`EVRA-DOC-368`), [01-M2-1-SPECIFICATION-GOVERNANCE-OVERVIEW.md](../../01-governance/01-M2-1-SPECIFICATION-GOVERNANCE-OVERVIEW.md) (`EVRA-DOC-147`), `EVRA-ADR-001`–`011` |
| **Related Documents** | [02-M2-3-SPECIFICATION-AUTHORING-PROCEDURE.md](./02-M2-3-SPECIFICATION-AUTHORING-PROCEDURE.md), [03-M2-3-VALIDATED-SPECIFICATION-TEMPLATE.md](./03-M2-3-VALIDATED-SPECIFICATION-TEMPLATE.md), [04-M2-3-DIRECTORY-AND-NAMING-STANDARD.md](./04-M2-3-DIRECTORY-AND-NAMING-STANDARD.md) |

---

## 1. Milestone Scope & Authorization Boundary

Phase 04 Milestone **M2.3 (Complete Component Specification Catalogue)** translates the frozen **v1.0.0 EVRA UI Component Inventory Baseline** (`dbf283276b5b3946e3669a4f9c7f7313d4eff2f3` on `dev/create-document`) into **`155` individual, implementation-ready Markdown specifications** — enforcing the invariant **one canonical component = one Markdown file**.

**Documentation-Only Boundary:** During M2.3, authors and auditors are strictly prohibited from creating TypeScript package source files, React/React Native components, CSS Modules, build configurations, CI workflows, or executable unit tests. M2.3 terminates cleanly ahead of **M3 (TypeScript Component Registry)** and Phase 05 runtime implementation.

---

## 2. Preserved Frozen Baseline Invariants (`dbf2832`)

Every deliverable in M2.3 must preserve these frozen repository facts without modification:

| Baseline Dimension | Frozen Phase 03 / Phase 01 / Phase 02 Value | Source Authority |
|---|---|---|
| **Canonical Components (`IN_SCOPE`)** | `155` (`EVRA-COMP-001` through `EVRA-COMP-155`) | `EVRA-DOC-368` |
| **Approved Taxonomy Categories** | `50` (`CAT-001`–`CAT-050`) across `8` fixed domains | `EVRA-DOC-121`, `EVRA-DOC-366` |
| **Architecture Classifications (`ADR-003`)** | `35` `STYLED_ONLY`, `33` `STYLED_WITH_BASIC_BEHAVIOR`, `87` `HEADLESS_AND_STYLED` | `EVRA-DOC-372`, `EVRA-ADR-003` |
| **Platform Coverage (`DOC-151`)** | `136` `SHARED_CONTRACT_WEB_NATIVE`, `15` `WEB_PRIMARY_NATIVE_ADAPTED`, `4` `WEB_ONLY`, `0` `NATIVE_ONLY` | `EVRA-DOC-373`, `EVRA-DOC-151` |
| **Consolidated Aliases & Pre-v1 Synonyms** | `26` `MERGE_AS_ALIAS` + `10` `RETIRED_PRE_V1_ALIAS` (`0` runtime v1 shims) | `EVRA-DOC-369` |
| **Parent-Owned Compound Subcomponents** | `9` subcomponents owned across `7` canonical parents (`0` standalone `EVRA-COMP` IDs) | `EVRA-DOC-370` |
| **Excluded / Non-v1 Candidates** | `6` `DEFERRED` suites + `1` `OUT_OF_SCOPE` (`ProductCard`) | `EVRA-DOC-371`, `EVRA-DOC-009` |
| **Accepted ADRs** | `11` (`EVRA-ADR-001` through `EVRA-ADR-011`, all `ACCEPTED`) | `docs/02-architecture/adr/` |
| **Phase 01 Requirements Baseline** | `186` IDs (`165` `APPROVED`, `20` `PROPOSED`, `1` `DEFERRED` `FR-021`) | `EVRA-DOC-027`, `EVRA-DOC-035` |
| **Unverified Performance / Runtime Claims** | `8` benchmark metrics kept `TARGET_PENDING`; runtime compat floors kept `Verified = NONE` | `DEC-P1-002`, `EVRA-ADR-002` |

*(Clarification note on historical M1/M2.2 platform prose: frozen Phase 03 M2.2.5 registry counts in `EVRA-DOC-373` record `136` `SHARED_CONTRACT_WEB_NATIVE`, `15` `WEB_PRIMARY_NATIVE_ADAPTED`, and `4` `WEB_ONLY` totaling `155`, which all M2.3 files follow verbatim.)*

---

## 3. Deliverable Architecture (Deliverables A–F)

1. **Deliverable A (`00-governance/`, `EVRA-DOC-387`–`394`):** Operational governance, authoring procedure, validated `15`-section template, naming reconciliation, status governance, dependency/traceability rules, QA gates, and progress tracker.
2. **Deliverable B (`01-foundation/`–`08-infrastructure/`, `EVRA-DOC-395`–`549`):** `155` individual component specification files (`EVRA-COMP-001`–`155`).
3. **Deliverable C (`00-COMPONENT-SPECIFICATION-INDEX.md`, `EVRA-DOC-550`):** Authoritative master index linking all `155` specifications by ID, domain, category, tier, platform, package owner, and lifecycle status.
4. **Deliverable D (`99-registers/01-SPECIFICATION-DEPENDENCY-REGISTER.md`, `EVRA-DOC-551`):** Acyclic component-to-component (`EVRA-COMP` -> `EVRA-COMP`) and package-layer dependency DAG (`0` cycles).
5. **Deliverable E (`99-registers/02-M2-3-REQUIREMENTS-TRACEABILITY-MATRIX.md`, `EVRA-DOC-552`):** Bidirectional requirement crosswalk connecting all `186` `EVRA-DOC-027` requirements and all `155` component specs.
6. **Deliverable F (`99-registers/03-M2-3-VERIFICATION-AND-QA-REPORT.md` – `06-M2-3-COMPLETION-AND-HANDOVER-REPORT.md`, `EVRA-DOC-553`–`556`):** Independent QA verification against `M2-GATE-01`–`18`, updated document registry (`EVRA-DOC-001`–`556`), risks/non-executed gates, and the formal M2.3 completion & Maintainer approval handover package.

---

## 4. Document Lifecycle Ceiling

Per [06-SPECIFICATION-ACCEPTANCE-CHECKLIST.md](../../01-governance/06-SPECIFICATION-ACCEPTANCE-CHECKLIST.md) (`EVRA-DOC-152` Section 1), **`READY_FOR_REVIEW`** is the maximum status any M2.3 specification or governance document may hold prior to explicit Maintainer (`Ezhil`) approval. Setting `APPROVED` on any M2.3 artifact without Maintainer ratification is a blocking governance violation.
