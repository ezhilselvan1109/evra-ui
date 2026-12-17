# Phase 03 M2.1.2 — Component Specification Lifecycle & Versioning Addendum

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-168` |
| **Title** | Phase 03 M2.1.2 — Component Specification Lifecycle & Versioning Addendum |
| **Version** | `1.0.0` |
| **Status** | `APPROVED` |
| **Approved Date** | `2026-12-17` |
| **Approved By** | `Ezhil` *(Maintainer — `DEC-P3-M2-003` & `M211-FND-001` Ratified)* |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Software Architect & API Naming Lead |
| **Reviewer** | Maintainer (`Ezhil` — Approved `2026-12-17`) |
| **Purpose** | Codify binding specification SemVer semantics, identity isolation rules, and lifecycle governance for renaming, splitting, merging, deprecating, and retiring component specifications (`M211-FND-001` / `DEC-P3-M2-003`). |
| **Scope** | All canonical `EVRA-COMP-NNN` component specifications authored in `M2.2`–`M2.12`, operating cleanly alongside `EVRA-DOC-149` (`v1.1.0`) Section `5` and `EVRA-ADR-011` (`v1.5.0`). |
| **Related Documents** | [03-COMPONENT-IDENTITY-AND-NAMING-STANDARD.md](../03-COMPONENT-IDENTITY-AND-NAMING-STANDARD.md), [01-M2-1-SPECIFICATION-GOVERNANCE-OVERVIEW.md](../01-M2-1-SPECIFICATION-GOVERNANCE-OVERVIEW.md), [07-DOCUMENTATION-GOVERNANCE.md](../../../../00-overview/07-DOCUMENTATION-GOVERNANCE.md), [ADR-011-versioning-compatibility-and-supply-chain-governance.md](../../../../02-architecture/adr/ADR-011-versioning-compatibility-and-supply-chain-governance.md) |

---

## 1. Three-Plane Identity & Versioning Isolation

| Plane | Identifier / Field | Governing Authority | Core Boundary Rule |
|---|---|---|---|
| **Plane 1: Controlled Document Governance** | `EVRA-DOC-XXX` + `Version` | `EVRA-DOC-008` Sec. `3`–`4` | Governs the Markdown document artifact in the repository documentation ledger |
| **Plane 2: Canonical Component Specification** | `EVRA-COMP-NNN` + `Component Specification Version` | `EVRA-DOC-149` (`v1.1.0`) Sec. `1` & `5` | Immutable component identity slot + semantic version of the component engineering contract |
| **Plane 3: Runtime Published Package Version** | `@evra-ui/<pkg>` SemVer (`0.1.0+` / `1.0.0+`) | `EVRA-ADR-011` (`v1.5.0` — `fixed`, Web `linked`, independent `native`/`icons`) | Published npm release version triggered solely by actual shipped code changesets |

> **Binding Rule:** A specification version increment (`Component Specification Version` or document `Version`) **never** automatically implies, forces, or synchronizes a published runtime npm package SemVer bump. Runtime releases remain governed strictly by `EVRA-ADR-011`.

---

## 2. Semantic Versioning Policy for Component Specifications (`MAJOR.MINOR.PATCH`)

| Version State / Bump | Authoritative Trigger | Required Verification & Approval |
|---|---|---|
| **Pre-Approval Authoring (`0.1.0`)** | Initial M2.3–M2.10 draft or active review prior to first Maintainer sign-off | Passes `M2-GATE-01`–`18` ahead of `READY_FOR_REVIEW` |
| **Initial Baseline Ratification (`1.0.0`)** | First formal Maintainer `APPROVED` baseline for the `EVRA-COMP-NNN` contract | Maintainer (`Ezhil`) sign-off |
| **`MAJOR` (`X.0.0`)** | Breaking change to public export name, required prop contract, controlled/uncontrolled state guarantee, package placement (`ADR-001`/`003`), or binding accessibility semantics | Full 15-step amendment workflow (`EVRA-DOC-147` Sec. `5`) + Maintainer (`Ezhil`) sign-off |
| **`MINOR` (`0.X.0`)** | Backward-compatible additions: new optional props, additive visual variants/slots, new edge-case coverage, testing additions, non-breaking alias, or deprecation notice | 15-step amendment workflow (`EVRA-DOC-147` Sec. `5`) + Maintainer (`Ezhil`) sign-off |
| **`PATCH` (`0.0.X`)** | Editorial clarification, typo fix, link repair, or formatting fix that alters **zero** API, behavioral, traceability, compatibility, or accessibility semantics | Link/table/fence QA + Maintainer confirmation |

---

## 3. Lifecycle Transitions & Immutable ID Preservation Matrix

| Transition Event | Canonical `EVRA-COMP-NNN` Rule | Category & File Impact | Cross-Reference & Approval Obligations |
|---|---|---|---|
| **Component Renaming** | **Keep the same `EVRA-COMP-NNN`** (never allocate a second ID solely for a rename unless splitting responsibilities) | Update `Component Name` / slug filename; keep primary `CAT-NNN` unless separately re-routed; retain old name in `Deprecated Alias` metadata note | Bump Spec `MAJOR` (breaking export change) or `MINOR` (compatibility alias retained); update `M2.2` inventory, `M2.10` traceability, cross-component refs, Change History; Maintainer approval (`Ezhil`) mandatory |
| **Component Splitting** | **Retain original `EVRA-COMP-NNN`** for primary surviving component (or deprecate parent cleanly) + **mint fresh sequential `EVRA-COMP-NNN` IDs** for extracted child components | Verify single-canonical ownership (`M2-GATE-02`/`03`) across split entities; cite parent `EVRA-COMP-NNN` in child provenance | Update parent & children, `M2.2` inventory, `M2.10`, `M2.11`, Change History; Maintainer approval (`Ezhil`) mandatory |
| **Component Merging** | **Keep surviving primary `EVRA-COMP-NNN`**; transition absorbed `EVRA-COMP-NNN` -> `DEPRECATED` / `SUPERSEDED` (**never delete or reuse absorbed ID**) | Absorbed file stays on disk with prominent successor banner (`Replaced By: EVRA-COMP-YYY`) | Merge unique props/a11y guarantees into survivor (`MINOR`/`MAJOR` bump); update all inbound links to survivor; update `M2.2` inventory & Change History; Maintainer approval (`Ezhil`) mandatory |
| **Component Deprecation** | **Keep `EVRA-COMP-NNN` locked**; apply Maintainer-approved deprecation warning (`Status: DEPRECATED` / top deprecation notice per `EVRA-DOC-008` Sec. `8.3` once released) | Retain full specification readable for active consumers & transition planning | Document successor component, rationale, and consumer migration steps; update `M2.2` inventory & Change History; Maintainer approval (`Ezhil`) mandatory |
| **Component Retirement** | **Freeze `EVRA-COMP-NNN` permanently (`DEPRECATED` / `SUPERSEDED` closed archive)** — ID is **never** assignable to any future component | Remove from active implementation backlog while preserving historical traceability file | Confirm `0` remaining active composition/parent dependencies (`M2.11`), log final Change History entry, & obtain Maintainer sign-off (`Ezhil`) |

---

## 4. Mandatory Migration, Cross-Reference & Change-History Standard

Every specification undergoing any change under Sections `2` or `3` must:
1. Never leave `EVRA-DOC-XXX` `Version`, `Component Specification Version`, or `Updated Date` stale.
2. Append a concise row to the specification's **Change History** section documenting `Date`, `Doc Version`, `Spec Version`, `Change Classification`, `Summary`, and `Approver (Ezhil)`.
3. Synchronize `02-component-inventory/` (`M2.2`), `M2.10` traceability matrices, `04-cross-component-standards/` (`M2.11`), and any dependent component's `Related Components` / `Composition` section cleanly before QA re-validation passes.
