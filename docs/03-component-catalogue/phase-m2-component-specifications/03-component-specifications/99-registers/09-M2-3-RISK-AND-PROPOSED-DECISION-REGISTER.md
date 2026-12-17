# Phase 04 M2.3 — Risks & Proposed API Decision Register

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-561` |
| **Title** | Phase 04 M2.3 — Risks & Proposed API Decision Register |
| **Version** | `1.0.0` |
| **Status** | `READY_FOR_REVIEW` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal UI Library Architect & Governance Auditor |
| **Reviewer** | `Ezhil` *(Maintainer Review Gate)* |
| **Purpose** | Isolate every `PROPOSED` enhancement convention, unresolved Phase 01/02 dependency, and external non-executed verification gate so zero proposals masquerade as approved decisions. |
| **Scope** | All enhancement proposals introduced during M2.3 `0.1.0 -> 0.2.0` upgrade plus preserved baseline risks (`EVRA-DOC-555`). |
| **Related Documents** | [09-M2-3-ENHANCEMENT-GOVERNANCE-AND-METHODOLOGY.md](../00-governance/09-M2-3-ENHANCEMENT-GOVERNANCE-AND-METHODOLOGY.md), [05-M2-3-RISKS-AND-NON-EXECUTED-GATES.md](./05-M2-3-RISKS-AND-NON-EXECUTED-GATES.md) |

---

## 1. Proposed Engineering Conventions (Pending Maintainer Ratification)

| Proposal ID | Scope | Proposed Contract / Clarification | Rationale | Compatibility Impact | Status |
|---|---|---|---|---|---|
| **`PROP-M23-001`** | Global Metadata | Add `C1`–`C5` engineering complexity tiers (`35` `C1`, `31` `C2`, `15` `C3`, `49` `C4`, `25` `C5`) cleanly alongside immutable `EVRA-ADR-003` architecture classifications | Scales documentation & QA rigor proportionally to interactive/data complexity without altering `EVRA-ADR-003` | Non-breaking documentation metadata | **`PROPOSED`** |
| **`PROP-M23-002`** | `EVRA-COMP-026` (`TextField`) & Polymorphism | Preserve bounded `asChild` / `render` slot delegation (`CBR-011`) as `PROPOSED` across composite triggers | Matches `EVRA-DOC-027` where `CBR-011` & `CBR-016` remain Phase 01 `PROPOSED` | Pre-v1 additive ergonomics | **`PROPOSED`** |
| **`PROP-M23-003`** | Compound TS Contracts (`24` Composites) | Require explicit exported TS prop interfaces (`SelectTriggerProps`, `DialogContentProps`, `TabsTabProps`, etc.) matching dual `Parent.Subpart` & `ParentSubpart` exports | Fixes missing compound sub-part TypeScript contracts identified during Stage 2 audit (`EVRA-DOC-558`) | Required pre-implementation TS clarity | **`PROPOSED`** |
| **`PROP-M23-004`** | `EVRA-DOC-389` (`v1.1.0`) Subsections | Standardize expanded engineering subsections inside existing mandatory headings `## 1.`–`## 15.` cleanly without creating unratified top-level headings | Complies with `EVRA-DOC-148` `M2-GATE-02` while delivering Section `8.1`–`8.18` engineering depth | Zero breaking change to `M2-GATE-02` | **`PROPOSED`** |
| **`PROP-M23-005`** | Unverified External Floors & Benchmarks | Keep all `8` performance budgets `TARGET_PENDING` (`DEC-P1-002`), all `EVRA-ADR-002` runtime matrix cells `Verified = NONE`, and `20` Phase 01 reqs `PROPOSED` + `FR-021` `DEFERRED` | Prevents fabricated runtime/compliance claims inside pre-implementation specs | Preserves baseline honesty | **`ACTIVE_BASELINE`** |
