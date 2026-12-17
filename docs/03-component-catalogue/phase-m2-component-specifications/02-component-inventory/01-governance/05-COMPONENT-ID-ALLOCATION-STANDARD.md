# Phase 03 M2.2.1 — Canonical Component ID Allocation Standard

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-183` |
| **Title** | Phase 03 M2.2.1 — Canonical Component ID Allocation Standard |
| **Version** | `1.0.0` |
| **Status** | `READY_FOR_REVIEW` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Software Architect & API Naming Lead |
| **Reviewer** | Maintainer (`Ezhil` — Pending M2.2.1 Review) |
| **Purpose** | Define immutable `EVRA-COMP-NNN` identifier formatting, namespace independence, stage-gated allocation timing (`M2.2.4` only), duplicate-free slug invariants, reservation rules, and lifecycle non-reuse guarantees across M2.2. |
| **Scope** | Governs component ID allocation rules for M2.2–M2.12 (`EVRA-DOC-149` `v1.1.0`, `EVRA-DOC-168`); **zero actual component IDs are assigned in M2.2.1**. |
| **Related Documents** | [03-COMPONENT-IDENTITY-AND-NAMING-STANDARD.md](../../01-governance/03-COMPONENT-IDENTITY-AND-NAMING-STANDARD.md), [04-M2-1-2-COMPONENT-SPEC-LIFECYCLE-AND-VERSIONING-ADDENDUM.md](../../01-governance/ratification/04-M2-1-2-COMPONENT-SPEC-LIFECYCLE-AND-VERSIONING-ADDENDUM.md), [02-CANONICAL-COMPONENT-IDENTIFICATION-METHODOLOGY.md](./02-CANONICAL-COMPONENT-IDENTIFICATION-METHODOLOGY.md), [03-COMPONENT-INVENTORY-DATA-DICTIONARY.md](./03-COMPONENT-INVENTORY-DATA-DICTIONARY.md) |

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

## 4. Mandatory Identity Validation Gates (`M2.2.4` & `M2.2.7`)

1. Zero duplicate `EVRA-COMP-NNN` identifiers.
2. Zero duplicate `Canonical Slug` or `Component Name` values.
3. Zero `CAT-NNN` or `EVRA-DOC-NNN` strings in `Component ID`.
4. `100%` of `IN_SCOPE` records trace to one primary `CAT-001`–`050` owner, one `EVRA-ADR-003` tier, and one `EVRA-DOC-151` platform coverage label.
5. `0` `ProductCard` or `OUT_OF_SCOPE` entries hold an `EVRA-COMP-NNN` ID.
