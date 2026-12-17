# Phase 03 M2.1.2 — Post-Approval Specification Change Control & Amendment Workflow

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-169` |
| **Title** | Phase 03 M2.1.2 — Post-Approval Specification Change Control & Amendment Workflow |
| **Version** | `1.0.0` |
| **Status** | `APPROVED` |
| **Approved Date** | `2026-12-17` |
| **Approved By** | `Ezhil` *(Maintainer — `DEC-P3-M2-001` & `M211-FND-003` Ratified)* |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Software Architect & Component Specification Lead |
| **Reviewer** | Maintainer (`Ezhil` — Approved `2026-12-17`) |
| **Purpose** | Codify the authoritative 5-class change taxonomy and 15-step amendment workflow governing all post-approval updates to EVRA UI component specifications (`M211-FND-003` / `DEC-P3-M2-001`). |
| **Scope** | All ratified component specification artifacts (`EVRA-COMP-NNN`, `EVRA-DOC-XXX`) across `M2.2`–`M2.12` and Phase 04–07 engineering evolution, paired cleanly with `EVRA-DOC-147` (`v1.1.0`) Sec. `5` and `EVRA-DOC-008` Sec. `8`. |
| **Related Documents** | [01-M2-1-SPECIFICATION-GOVERNANCE-OVERVIEW.md](../01-M2-1-SPECIFICATION-GOVERNANCE-OVERVIEW.md), [04-M2-1-2-COMPONENT-SPEC-LIFECYCLE-AND-VERSIONING-ADDENDUM.md](./04-M2-1-2-COMPONENT-SPEC-LIFECYCLE-AND-VERSIONING-ADDENDUM.md), [06-SPECIFICATION-ACCEPTANCE-CHECKLIST.md](../06-SPECIFICATION-ACCEPTANCE-CHECKLIST.md), [07-DOCUMENTATION-GOVERNANCE.md](../../../../00-overview/07-DOCUMENTATION-GOVERNANCE.md) |

---

## 1. Fundamental Governance Rule

> **No `APPROVED` component specification (`EVRA-COMP-NNN`) may ever be silently overwritten.** Any post-approval modification—whether an editorial fix, non-breaking addition, breaking contract change, deprecation, or retirement—must follow this change-control workflow, record explicit impact verification, increment document/specification versions cleanly, and receive Maintainer approval (`Ezhil`).

---

## 2. Five-Class Change Taxonomy (`EVRA-DOC-147` Sec. 5.1)

| Change Class | Semantic Scope & Boundary | Version Effect | Required Approval Authority |
|---|---|---|---|
| **1. Editorial Correction** | Typo repairs, relative Markdown link fixes, spacing/formatting cleanup; zero impact on props, state, accessibility, compatibility, or traceability | `PATCH` (`0.0.X`) | Document QA + Maintainer confirmation |
| **2. Non-Breaking Specification Amendment** | Additive backward-compatible contracts: optional props, visual variants, slots, new test criteria, edge-case clarifications, or non-breaking aliases | `MINOR` (`0.X.0`) | Maintainer (`Ezhil`) |
| **3. Breaking Specification Amendment** | Modifying or removing required props/exports, altering controlled/uncontrolled state invariants, shifting `ADR-003` tier/packages, or changing accessibility/interaction contracts | `MAJOR` (`X.0.0`) | Maintainer (`Ezhil`) |
| **4. Deprecation** | Retaining specification readability while marking component or prop contract `DEPRECATED` with explicit migration target ahead of retirement | `MINOR` or `MAJOR` *(+ banner)* | Maintainer (`Ezhil`) |
| **5. Retirement** | Permanently terminating future implementation scope (`DEPRECATED`/`SUPERSEDED` closed archive per `EVRA-DOC-008` Sec. `8.3`); `EVRA-COMP-NNN` ID stays permanently locked | Terminal lifecycle state | Maintainer (`Ezhil`) |

---

## 3. Mandatory 15-Step Post-Approval Amendment Procedure

| Step | Activity | Required Output & Governance Evidence |
|---:|---|---|
| **1** | **Change Request Initiation** | Open revision request citing triggering review finding, M2.3–M2.12 wave discovery, or Phase 04+ issue; transition `Status`: `APPROVED` -> `IN_REVIEW` |
| **2** | **Change Classification** | Assign one unambiguous class from Section `2` (`Editorial`, `Non-Breaking`, `Breaking`, `Deprecation`, or `Retirement`) |
| **3** | **Impact Analysis** | Assess technical effect across public TypeScript contracts, state reducers, tokens, styling, and slots |
| **4** | **Affected Component & Document Identification** | Enumerate every affected `EVRA-COMP-NNN`, `EVRA-DOC-XXX`, parent/child compound spec, and `M2.2` inventory row |
| **5** | **Requirement Traceability Impact** | Re-check verbatim Phase 01 req IDs (`EVRA-DOC-027`, `186` baseline IDs); preserve `PROPOSED`/`DEFERRED`/`TARGET_PENDING` discipline |
| **6** | **Architecture & ADR Impact** | Verify zero contradiction against all `11` accepted ADRs (`EVRA-ADR-001`–`011`); trigger `EVRA-DOC-152` Sec. `3` 7-step conflict protocol if any conflict emerges |
| **7** | **Web & Native Compatibility Impact** | Verify `EVRA-ADR-002` / `004` / `005` / `009` separation (`Officially Supported = NONE`, `Strict-ESM Edge = UNVERIFIED`, `'use client'` vs. `./server`, CSS Modules vs. `StyleSheet` + LRU) |
| **8** | **Accessibility Impact** | Verify `DEC-P1-001` (`WCAG 2.2 AA`, `SC 2.4.11` / `2.5.7` / `2.5.8`), keyboard/focus flow, and React Native `AccessibilityInfo` / `hitSlop` / `allowFontScaling` (`EVRA-ADR-008`) |
| **9** | **Dependency & Composition Impact** | Audit acyclic package boundaries (`EVRA-ADR-001`), compound context failure guards, `@evra-ui/icons` optional peer bounds (`ADR-002`), and `M2.11` cross-component alignment |
| **10** | **Review & Approval Authority** | Present amendment evidence for formal Maintainer adjudication (**`Ezhil` sole approval authority**; AI agents may not self-approve) |
| **11** | **Version Increment** | Update Document Governance `Version` (`EVRA-DOC-008`), `Component Specification Version` (`EVRA-DOC-149` Sec. `5`), and `Updated Date` |
| **12** | **Change History** | Append concise row (`Date`, `Doc Version`, `Spec Version`, `Change Class`, `Summary`, `Approver`) |
| **13** | **Cross-Reference Updates** | Synchronize `02-component-inventory/` (`M2.2`), `M2.10` traceability matrices, `M2.11` cross-component contracts, and sibling `Related Components` fields |
| **14** | **Revalidation** | Pass all `18` `M2-GATE-01`–`18` acceptance criteria (`EVRA-DOC-152`) plus link, Markdown fence, metadata, and table QA checks |
| **15** | **Release & Implementation Implications** | Record handoff impact on M3 (`@evra-ui/component-registry`), FlowPilot tasks (`EVRA-TASK-NNN`), and future `Changesets` planning (`ADR-011`) without auto-bumping npm packages |
