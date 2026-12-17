# Phase 03 M2.2.1 — Canonical Component ID Allocation Standard

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-183` |
| **Title** | Phase 03 M2.2.1 — Canonical Component ID Allocation Standard |
| **Version** | `1.1.0` |
| **Status** | `APPROVED` |
| **Approved Date** | `2026-12-17` |
| **Approved By** | `Ezhil` *(Maintainer — `DEC-P3-M2-011` `ACCEPT_WITH_CONDITIONS` -> Conditions Verified Closed `M2.2.1.2`)* |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Software Architect & API Naming Lead |
| **Reviewer** | Maintainer (`Ezhil` — Approved `2026-12-17`) |
| **Purpose** | Define immutable `EVRA-COMP-NNN` identifier formatting, namespace independence, stage-gated allocation timing (`M2.2.4` only), rename/split/merge register procedures, M2.2/M3 registry consistency, reservation rules, and lifecycle non-reuse guarantees across M2.2. |
| **Scope** | Governs component ID allocation and registry consistency for M2.2–M2.12 and M3 (`EVRA-DOC-149` `v1.1.0`, `EVRA-DOC-168`); **zero actual component IDs are assigned in M2.2.1**. |
| **Related Documents** | [03-COMPONENT-IDENTITY-AND-NAMING-STANDARD.md](../../01-governance/03-COMPONENT-IDENTITY-AND-NAMING-STANDARD.md), [04-M2-1-2-COMPONENT-SPEC-LIFECYCLE-AND-VERSIONING-ADDENDUM.md](../../01-governance/ratification/04-M2-1-2-COMPONENT-SPEC-LIFECYCLE-AND-VERSIONING-ADDENDUM.md), [02-CANONICAL-COMPONENT-IDENTIFICATION-METHODOLOGY.md](./02-CANONICAL-COMPONENT-IDENTIFICATION-METHODOLOGY.md), [03-COMPONENT-INVENTORY-DATA-DICTIONARY.md](./03-COMPONENT-INVENTORY-DATA-DICTIONARY.md), [06-M2-2-1-2-COMPONENT-IDENTITY-AND-REGISTRY-ADDENDUM.md](./ratification/06-M2-2-1-2-COMPONENT-IDENTITY-AND-REGISTRY-ADDENDUM.md) |

---

## 1. Identifier Syntax & Namespace Isolation (`EVRA-DOC-149`)

* **Canonical Pattern:** `EVRA-COMP-NNN` (`EVRA-COMP-001` through `EVRA-COMP-999`, expanding sequentially to 4 digits if component count exceeds `999`).
* **Syntactic Pattern Examples Only (`M2.2.1`):** Examples such as `EVRA-COMP-001`, `EVRA-COMP-002`, and `EVRA-COMP-003` illustrate format rules only and **do not reserve or assign any component during `M2.2.1`**.
* **Strict Independence Rules:**
  1. Never derive `NNN` from taxonomy slots (`CAT-001`–`050` are category numbers, not component IDs).
  2. Never match or synchronize `EVRA-COMP-NNN` with `EVRA-DOC-NNN` (`Document ID` governs controlled Markdown artifacts).
  3. Never tie `EVRA-COMP-NNN` or spec SemVer to npm package versions (`EVRA-ADR-011`).

---

## 2. Stage-Gated Allocation Timing (`M2.2.4` Gate)

| Submilestone | ID Allocation Rule |
|---|---|
| **`M2.2.1` (Current)** | **`0` IDs allocated.** Establishes rules only. |
| **`M2.2.2` (Candidates)** | **`0` final IDs allocated.** Uses domain/candidate slugs while identifying entities across `CAT-001`–`050`. |
| **`M2.2.3` (Boundary & Ownership Review)** | **`0` final IDs allocated.** Resolves duplicates, compound vs. standalone boundaries, and single-owner assignments first. |
| **`M2.2.4` (Allocation Gate)** | Sequential `EVRA-COMP-NNN` IDs allocated **strictly after** `M2.2.3` boundary & ownership sign-off, ordered cleanly by taxonomy domain (`01 Foundation` -> `08 Infrastructure`) and category order (`CAT-001` -> `CAT-050`). |

---

## 3. Scope-Based Eligibility, Slugs & Non-Reuse Rules

| Inventory Outcome | Receives `EVRA-COMP-NNN` at `M2.2.4`? | Handling Rule |
|---|---|---|
| **`IN_SCOPE`** (Standalone / Compound Root / Eligible Provider or Infrastructure Primitive) | **Yes — 1 unique ID** | Permanent `EVRA-COMP-NNN` + globally unique `Canonical Slug` (`kebab-case`) + `1`-to-`1` `Primary Category ID` |
| **Compound Subcomponent** (`DialogTitle`, etc.) | **No** *(parent-owned)* | Inherits parent component scope unless independently promoted at `M2.2.3` |
| **Internal Helper / Variant / Token / Utility** | **No** | Never assigned standalone `EVRA-COMP-NNN` |
| **`PROPOSED` / `DEFERRED` / `NEEDS_DECISION`** | **No** | Tracked in candidate/open-decision tables only; assigned fresh sequential next ID ONLY if later promoted to `IN_SCOPE` by Maintainer ruling |
| **`OUT_OF_SCOPE`** (`ProductCard`, etc.) | **Never (`NONE`)** | Excluded permanently (`EVRA-DOC-009`, `DEC-P3-M1-003`) |

* **Reservation Policy (`EVRA-DOC-149` Sec. 5.3):** Pre-allocating sparse blank gaps is avoided; if any future ID slot is intentionally retired/deprecated/merged/split, that `EVRA-COMP-NNN` stays frozen permanently with an explicit register record and is **never reused**.

---

## 4. Operational Lifecycle, Split/Merge & Registry Consistency (`M2211-FND-003`)

### 4.1 Rename Behavior
When an already allocated canonical component is renamed while preserving its underlying component identity:
* **Stable ID Retention:** Keep the existing **`EVRA-COMP-NNN`** intact — **a rename MUST NEVER mint or assign a new `EVRA-COMP-NNN` ID** when component identity stays unchanged.
* **Name & Slug Update:** Update `Component Name` (`PascalCase`), `Canonical Slug` (`kebab-case`, verifying `0` collisions), and spec filename/path.
* **Historical Alias, Migration & History:** Preserve the prior name/slug inside an explicit `Historical Alias` field/note, migrate all inbound references (`M2.2` master/domain tables, `M2.3`–`M2.10` specs, `Dependencies`, `Composition Relationships`), log a Change History row, and obtain **Maintainer (`Ezhil`) approval**.

### 4.2 Split and Merge Handling
* **Component Splitting (`1` -> Many):**
  * Retain the original **`EVRA-COMP-NNN`** for the primary surviving component (or formally retire it via `DEPRECATED`/`SUPERSEDED` if decomposed completely into distinct siblings — **never reuse a retired ID**).
  * Allocate **fresh sequential `EVRA-COMP-NNN` IDs** in the Allocation Register strictly for newly extracted child components (`M2.2.4` rule).
  * Record explicit parent provenance (`Split From: EVRA-COMP-XXX`), verify 1-to-1 `Primary Category ID` ownership per component, update `Dependencies` & `Composition Relationships`, log Change History, and require **Maintainer (`Ezhil`) approval**.
* **Component Merging (Many -> `1`):**
  * Preserve the primary surviving **`EVRA-COMP-NNN`**.
  * Transition absorbed `EVRA-COMP-NNN` ID(s) permanently to retired archive state (`DEPRECATED` / `SUPERSEDED` with `Replaced By: EVRA-COMP-YYY`); **never reuse or reassign retired IDs**.
  * Record historical relationship lineage, migrate category ownership (if needed under Maintainer sign-off), redirect all inbound `Dependencies` & `Composition Relationships` to the survivor, log Change History, and require **Maintainer (`Ezhil`) approval**.

### 4.3 M2.2 / M3 Registry Consistency & Package Alignment
* **Authoritative Identity Hierarchy:** The ratified **M2.2 Canonical Component Inventory** (`02-component-inventory/`) is the **single source of truth** for canonical component identity (`EVRA-COMP-NNN`, `Component Name`, `Canonical Slug`, and `Primary Category ID`), governing:
  1. Subsequent Phase 03 **`M2.3`–`M2.10` component specification documents** (`EVRA-COMP-NNN-<slug>.md`);
  2. Milestone **`M3` TypeScript component registry** (`@evra-ui/component-registry` metadata — which **MUST NEVER independently invent, renumber, or reassign `EVRA-COMP-NNN` IDs**);
  3. Future **runtime package exports** (`@evra-ui/*`, whose subpath slugs match `Canonical Slug` cleanly while release versions remain independently governed by `EVRA-ADR-011`).
* **Synchronization & Validation Gate:** Any addition, rename, split, merge, deprecation, or retirement updated in `M2.2` requires synchronized parity validation across the ID Allocation Register, Master Inventory, 8 Domain Inventories, component specs, and (once built in `M3`) automated registry parity checks (`0` runtime code implemented in `M2.2`).

### 4.4 Allocation Lifecycle Confirmation
Reconfirming Section `2`: **`M2.2.1` and `M2.2.2` (Candidate Identification) MUST allocate `0` final `EVRA-COMP-NNN` IDs.** Boundary and canonical ownership review (`M2.2.3`) must precede every canonical ID allocation at **`M2.2.4`**.

---

## 5. Mandatory Identity Validation Gates (`M2.2.4` & `M2.2.7`)

1. Zero duplicate `EVRA-COMP-NNN` identifiers.
2. Zero duplicate `Canonical Slug` or `Component Name` values.
3. Zero `CAT-NNN` or `EVRA-DOC-NNN` strings in `Component ID`.
4. `100%` of `IN_SCOPE` records trace to one primary `CAT-001`–`050` owner, one `EVRA-ADR-003` tier, and one `EVRA-DOC-151` platform coverage label.
5. `0` `ProductCard` or `OUT_OF_SCOPE` entries hold an `EVRA-COMP-NNN` ID.
