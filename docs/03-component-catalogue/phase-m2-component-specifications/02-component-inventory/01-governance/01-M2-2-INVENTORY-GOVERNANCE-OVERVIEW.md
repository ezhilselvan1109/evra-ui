# Phase 03 M2.2.1 — Component Inventory Governance Overview

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-179` |
| **Title** | Phase 03 M2.2.1 — Component Inventory Governance Overview |
| **Version** | `1.1.0` |
| **Status** | `APPROVED` |
| **Approved Date** | `2026-12-17` |
| **Approved By** | `Ezhil` *(Maintainer — `DEC-P3-M2-007` `ACCEPT_WITH_CONDITIONS` -> Conditions Verified Closed `M2.2.1.2`)* |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Software Architect & Component Inventory Lead |
| **Reviewer** | Maintainer (`Ezhil` — Approved `2026-12-17`) |
| **Purpose** | Establish the binding governance framework, baseline locks, incremental execution sequence (`M2.2.1`–`M2.2.7`), post-allocation change control, Maintainer approval authority, traceability obligations, and non-allocation standards governing Phase 03 Milestone M2.2. |
| **Scope** | Covers M2.2.1 Inventory Governance under `docs/03-component-catalogue/phase-m2-component-specifications/02-component-inventory/01-governance/` (`EVRA-DOC-179`–`185`, reviewed in `EVRA-DOC-186`–`195`, ratified in `EVRA-DOC-196`–`204`); excludes component candidate identification (`M2.2.2`), canonical ID assignment (`M2.2.4`), `M2.3` component specifications, code implementation, and Git commits. |
| **Related Documents** | [01-M2-1-SPECIFICATION-GOVERNANCE-OVERVIEW.md](../../01-governance/01-M2-1-SPECIFICATION-GOVERNANCE-OVERVIEW.md), [03-COMPONENT-IDENTITY-AND-NAMING-STANDARD.md](../../01-governance/03-COMPONENT-IDENTITY-AND-NAMING-STANDARD.md), [05-M2-1-3-FORMAL-M2-1-APPROVAL-RECORD.md](../../01-governance/final-approval/05-M2-1-3-FORMAL-M2-1-APPROVAL-RECORD.md), [07-M2-2-1-COMPLETION-AND-HANDOVER-REPORT.md](./07-M2-2-1-COMPLETION-AND-HANDOVER-REPORT.md), [04-M2-2-1-2-INVENTORY-CHANGE-CONTROL-AND-LIFECYCLE-ADDENDUM.md](./ratification/04-M2-2-1-2-INVENTORY-CHANGE-CONTROL-AND-LIFECYCLE-ADDENDUM.md) |

---

## 1. Objective & Foundational Principle

Phase 03 Milestone **M2.2 (Canonical Component Inventory)** transforms EVRA UI's formally approved **50-category taxonomy** (`CAT-001`–`CAT-050`, `EVRA-DOC-121`) into an evidence-based, ownership-validated inventory of canonical EVRA UI components prior to authoring individual component specifications (`M2.3`–`M2.10`).

> **Core Counting Rule:** **Fifty taxonomy categories (`CAT-001`–`CAT-050`) do NOT equal fifty canonical components.** Any single category may yield zero public components, one component, multiple components, or a compound family based strictly on boundary, responsibility, accessibility, and composition evidence.

---

## 2. Authoritative Input Baselines (`d51680f0`)

| Baseline Phase | Verified Reference | Immutable Rules Enforced Across M2.2 |
|---|---|---|
| **Phase 00** | `EVRA-DOC-001`–`013` (`APPROVED`; `EVRA-DOC-008` `v1.3.1`, `EVRA-DOC-009` `v1.2.1`, `EVRA-DOC-013` `v1.4.0`) | Sequential unique `EVRA-DOC-NNN`; `ProductCard` permanently excluded; strict platform/domain-agnostic library boundaries |
| **Phase 01** | `EVRA-DOC-014`–`036` (`EVRA-DOC-027` Traceability; `186` reqs: `165` `APPROVED`, `20` `PROPOSED`, `1` `DEFERRED`) | Exact Phase 01 req IDs only; `DEC-P1-001` (`WCAG 2.2 AA`); `DEC-P1-002` (`8` benchmarks retained `TARGET_PENDING`) |
| **Phase 02** | `EVRA-ADR-001`–`011` (`11`/`11` `ACCEPTED`), `EVRA-DOC-045` (`Web`), `EVRA-DOC-046` (`Native`) | 7-pkg `@evra-ui/*` topology (`ADR-001`), `Verified = NONE` (`ADR-002`), 3-tier hybrid (`ADR-003`), Web CSS Modules/`--evra-*` + `@layer evra` vs. Native `StyleSheet` + LRU (`ADR-004`/`005`), no Tailwind/CSS-in-JS/`sx` (`ADR-004`/`007`) |
| **Phase 03 M1** | `EVRA-DOC-120`–`146` (`APPROVED` `7e549a2d`); `DEC-P3-M1-001`–`003` (`Q-005`, `Q-020`, `Q-021`) | `50` unmodified categories (`6`, `8`, `3`, `6`, `6`, `6`, `8`, `7` across `8` domains); `Q-020` per-component `ADR-003` tiering; `Q-021` taxonomy != Wave-1 priority & permanent `ProductCard` exclusion |
| **Phase 03 M2.1** | `EVRA-DOC-147`–`178` (`32`/`32` `APPROVED` `d51680f0`; `M2.1 = APPROVED` `2026-12-17`) | Dual-layer metadata (`EVRA-DOC-148` `v1.1.0`), `EVRA-COMP-NNN` naming & lifecycle (`EVRA-DOC-149` `v1.1.0`), classification standard (`EVRA-DOC-150`), platform coverage (`EVRA-DOC-151`), `18` QA gates (`EVRA-DOC-152`) |

---

## 3. Incremental M2.2 Execution Sequence (`M2.2.1` – `M2.2.7`)

Execution proceeds **strictly stage-by-stage** behind explicit Maintainer review gates:

| Submilestone | Stage Scope | Gate Status | Entry Prerequisite |
|---|---|---|---|
| **`M2.2.1`** | **Inventory Governance (`01-governance/`, `EVRA-DOC-179`–`204`)** | **`APPROVED`** *(Ratified Baseline `2026-12-17`)* | `M2.1 = APPROVED` (`d51680f0`); M2.2.1.1 review & M2.2.1.2 ratification passed |
| `M2.2.2` | Component Candidate Identification across all `50` categories *(zero final IDs allocated)* | `NOT_STARTED` | Explicit Maintainer review & `M2.2.2` authorization |
| `M2.2.3` | Canonical Boundary & Ownership Review *(resolve duplicates, internal elements, compounds)* | `NOT_STARTED` | `M2.2.2` candidate review complete |
| `M2.2.4` | Canonical ID Allocation (`EVRA-COMP-NNN` for accepted `IN_SCOPE` components) | `NOT_STARTED` | `M2.2.3` boundary & ownership sign-off |
| `M2.2.5` | Eight Domain Component Inventories (`Foundation`..`Infrastructure`) | `NOT_STARTED` | `M2.2.4` IDs allocated cleanly |
| `M2.2.6` | Master Inventory & Cross-Domain Matrices (`Ownership`, `Tier`, `Platform`, `Deps`, `Composition`, `Scope/Provenance`) | `NOT_STARTED` | `M2.2.5` domain inventories synchronized |
| `M2.2.7` | Validation & Formal Maintainer Review (`17` M2.2 completion criteria) | `NOT_STARTED` | `M2.2.6` cross-domain matrices complete |

---

## 4. Target M2.2 Directory Architecture (`02-component-inventory/`)

```text
docs/03-component-catalogue/phase-m2-component-specifications/02-component-inventory/
├── 01-governance/         (M2.2.1 — Active deliverable: EVRA-DOC-179–185)
├── 02-master-inventory/   (M2.2.4 / M2.2.6 — NOT_STARTED)
├── 03-domain-inventories/ (M2.2.5 — 8 domain files — NOT_STARTED)
└── 04-validation-review/  (M2.2.2–M2.2.7 audits & closeout — NOT_STARTED)
```

---

## 5. Strict Non-Implementation & Non-Allocation Boundaries (`M2.2.1`)

During **M2.2.1**:
* `0` actual canonical component inventories are created.
* `0` actual `EVRA-COMP-NNN` component IDs are assigned (`EVRA-COMP-001`–`003` appear purely as syntactic pattern examples).
* `0` M2.3 component specs, React/React Native code, TypeScript registries, package manifests, lockfiles, CI edits, ADR changes, requirement changes, taxonomy changes, or Git stages/commits/pushes are permitted.

---

## 6. Post-Allocation Inventory Change Control, Approval Authority & Traceability (`M2211-FND-001`)

### 6.1 Prohibition on Silent Inventory Mutation & Maintainer Approval Authority

* **Zero Silent Overwrites:** Once an inventory stage (`M2.2.4` ID register, `M2.2.5`–`M2.2.6` domain/master matrices, or `M2.2.7` approved inventory) is ratified `APPROVED`, **no record may ever be silently edited, overwritten, deleted, or reassigned**.
* **Sole Approval Authority:** The EVRA UI Maintainer (**`Ezhil`**) holds exclusive approval authority (`EVRA-DOC-008` Sec. `5`) over any change to **canonical component identity (`EVRA-COMP-NNN`)**, **primary category ownership (`CAT-NNN`)**, **inventory scope status (`IN_SCOPE` / `DEFERRED` / `OUT_OF_SCOPE`)**, or **lifecycle state (`DEPRECATED` / `SUPERSEDED` / split / merge / rename)**.

### 6.2 Four-Plane Versioning & Identity Separation (Aligned with `EVRA-ADR-011`)

| Plane | Governing Artifact | Controlled Version / Identifier | Isolation Rule |
|---|---|---|---|
| **1. Inventory Document Version** | `02-component-inventory/` `.md` files | `EVRA-DOC-XXX` `Version` (`MAJOR.MINOR.PATCH`, `EVRA-DOC-008`) | Tracks revisions to inventory governance, master, & domain tables |
| **2. Canonical Component Identity** | Master Inventory & ID Register | Immutable `EVRA-COMP-NNN` (`EVRA-DOC-183`) | Never changes on editorial/amendment updates; never reused if retired |
| **3. Component Specification Version** | `03-component-specifications/` `.md` specs | `Component Specification Version` (`EVRA-DOC-149` Sec. `5`) | Tracks API/contract evolution per component independently of inventory doc version |
| **4. Future Runtime Package Version** | `@evra-ui/*` published packages | npm SemVer via Changesets (`EVRA-ADR-011` `v1.5.0`) | Driven solely by actual shipped code changesets — **inventory/spec updates never alter `ADR-011` package-version policies or force package bumps** |

### 6.3 Mandatory Post-Allocation Inventory Amendment & Traceability Workflow

Every proposed post-allocation inventory change must execute all mandatory impact checks and governance steps before Maintainer restoration to `APPROVED`:

1. **Inventory Amendment Initiation:** Log an amendment request referencing the triggering finding (`M22-FND-NNN`), wave discovery (`M2.3`–`M2.12`), or Maintainer directive; transition affected inventory artifact `APPROVED` -> `IN_REVIEW`.
2. **Change Classification:** Classify as `Editorial` (`PATCH`), `Non-Breaking Inventory Addition / Scope Clarification` (`MINOR`), `Breaking Identity / Ownership / Dependency / Lifecycle Change` (`MAJOR`), `Deprecation`, or `Retirement`.
3. **Ten-Dimension Impact Analysis:** Explicitly evaluate and document impact across:
   * **Component identity impact** (`EVRA-COMP-NNN` retention, split minting, or merge retirement);
   * **Category ownership impact** (`CAT-001`–`050` single canonical owner check);
   * **Dependency impact** (acyclic graph check under `EVRA-ADR-001` & peer bounds under `EVRA-ADR-002`/`011`);
   * **Composition impact** (parent/compound/slot/infrastructure primitive edges in `M2.2.6`);
   * **Provenance impact** (evidence check & `EVRA-DOC-148` crosswalk consistency);
   * **Requirement traceability impact** (exact `EVRA-DOC-027` `186` req IDs without silent promotion);
   * **Architecture classification impact** (`EVRA-ADR-003` & `DEC-P3-M1-002` per-component tier check);
   * **Platform coverage impact** (`EVRA-DOC-151` label & Web/Native runtime boundary check);
   * **Cross-document reference updates** (master `02-master-inventory/`, all `8` domain inventories `03-domain-inventories/`, and affected `03-component-specifications/` files);
   * **M2.2 and M3 registry consistency** (verifying `M2.2` remains the sole canonical identity source feeding future Milestone `M3` `@evra-ui/component-registry` contracts with `0` orphan/divergent IDs).
4. **Inventory Versioning & Change History:** Increment the inventory `Version` per `EVRA-DOC-008` Sec. `4`, update `Updated Date`, and append a Change History row recording date, version bump, change class, affected `EVRA-COMP-NNN` IDs, summary, and Maintainer sign-off.
5. **Review, Revalidation & Approval Workflow:** Re-run full M2.2 validation checks (duplicate ID/slug check, `50`/`50` category coverage, master-vs-domain parity, link/fence/table checks, ADR/M1/Phase 01 immutability) and submit for Maintainer (**`Ezhil`**) `APPROVED` sign-off. *(Detailed operational addendum codified in `EVRA-DOC-199`.)*
