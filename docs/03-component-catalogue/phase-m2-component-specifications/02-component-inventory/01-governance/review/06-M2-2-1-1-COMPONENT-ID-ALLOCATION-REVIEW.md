# Phase 03 M2.2.1.1 — Component ID Allocation Standard Review (Dimension E)

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-191` |
| **Title** | Phase 03 M2.2.1.1 — Component ID Allocation Standard Review (Dimension E) |
| **Version** | `1.0.0` |
| **Status** | `APPROVED` |
| **Approved Date** | `2026-12-17` |
| **Approved By** | `Ezhil` *(Maintainer — Historical M2.2.1.1 Review Record Ratified `M2.2.1.2`)* |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Independent Technical & Governance Reviewer |
| **Reviewer** | Maintainer (`Ezhil` — Formally Reviewed & Ratified `2026-12-17`) |
| **Purpose** | Independently verify Dimension E (Component ID Allocation Standard) on `EVRA-DOC-183` (`05-COMPONENT-ID-ALLOCATION-STANDARD.md`, `L1`–`61`). |
| **Scope** | Validate `EVRA-COMP-NNN` formatting, namespace isolation, `M2.2.4` allocation timing, eligibility, stable identity, non-reuse, rename/split/merge rules, reservation policy, duplicate prevention, and registry consistency. |
| **Related Documents** | [05-COMPONENT-ID-ALLOCATION-STANDARD.md](../05-COMPONENT-ID-ALLOCATION-STANDARD.md), [03-COMPONENT-IDENTITY-AND-NAMING-STANDARD.md](../../../01-governance/03-COMPONENT-IDENTITY-AND-NAMING-STANDARD.md), [04-M2-1-2-COMPONENT-SPEC-LIFECYCLE-AND-VERSIONING-ADDENDUM.md](../../../01-governance/ratification/04-M2-1-2-COMPONENT-SPEC-LIFECYCLE-AND-VERSIONING-ADDENDUM.md) |

---

## 1. Dimension E Verification Matrix (`EVRA-DOC-183`)

| Dimension E Requirement | Verified Evidence (`EVRA-DOC-183` Lines) | Verdict |
|---|---|---|
| **`EVRA-COMP-NNN` Format & Examples Only** | `L21`–`22`: Zero-padded `EVRA-COMP-001`–`999` (4-digit overflow cleanly defined); confirms `EVRA-COMP-001`–`003` are illustrative only (`0` actual IDs allocated) | `PASS` |
| **Namespace Separation** | `L23`–`26`: Separates `EVRA-COMP-NNN`, `CAT-001`–`050`, `EVRA-DOC-NNN`, and `@evra-ui/*` runtime package versions (`EVRA-ADR-011`) | `PASS` |
| **ID Allocation Timing (`M2.2.4` Gate)** | `L32`–`37`: Explicitly locks `0` IDs during `M2.2.1`, `M2.2.2`, and `M2.2.3`; allocates strictly at `M2.2.4` after boundary sign-off | `PASS` |
| **Scope Eligibility Matrix** | `L43`–`49`: Restricts `EVRA-COMP-NNN` strictly to accepted `IN_SCOPE` entries; keeps compound subcomponents, internal helpers, variants, tokens, utilities, `PROPOSED`, `DEFERRED`, `NEEDS_DECISION`, and `OUT_OF_SCOPE` (`ProductCard`) unallocated | `PASS` |
| **Stable Identity, Non-Reuse & Reservation Policy** | `L51`: Bars pre-allocating blank gaps and locks frozen/deprecated slots permanently (`never reused`) | `PASS` |
| **Duplicate Prevention & Validation Gates** | `L55`–`61`: Requires zero duplicate `EVRA-COMP-NNN`, zero duplicate slugs/names, zero `CAT`/`DOC` ID leakage, `100%` owner/tier/coverage trace, `0` `ProductCard` allocations | `PASS` |
| **Rename Behavior, Split/Merge Handling & Registry Consistency** | **Missing explicit operational subsections inside `EVRA-DOC-183` (`L1`–`61`)** — `L51` only references `retired/deprecated/merged/split` in passing without detailing rename ID preservation, split child ID minting, merge successor pointers, or synchronization with M2.2 inventory register & future `M3` `@evra-ui/component-registry` | **`GAP_FOUND` (`M2211-FND-003`)** |

---

## 2. Dimension E Finding Record

### `M2211-FND-003` — Missing Operational Rename, Split/Merge, and M2.2/M3 Registry Consistency Subsections in `EVRA-DOC-183`

| Field | Detail |
|---|---|
| **Finding ID** | `M2211-FND-003` |
| **Severity** | `MEDIUM` |
| **Target document** | `EVRA-DOC-183` (`05-COMPONENT-ID-ALLOCATION-STANDARD.md`) |
| **Section reference** | Sections `3`–`4` (`L41`–`61`) |
| **Description** | Although `EVRA-DOC-183` references `EVRA-DOC-149` (`v1.1.0`) and `EVRA-DOC-168` in `Related Documents` and summarizes `retired/deprecated/merged/split` non-reuse in one line (`L51`), `EVRA-DOC-183` omits dedicated subsections specifying how the **M2.2 Component ID Allocation Standard** executes: (1) **Component Rename behavior** (retaining the same `EVRA-COMP-NNN`, updating slug/`Component Name`, logging previous alias, Maintainer sign-off); (2) **Component Split and Merge handling** inside the allocation register (parent ID retention vs. fresh sequential child ID minting on splits; absorbed ID transition to frozen `DEPRECATED`/`SUPERSEDED` on merges); and (3) **Registry Consistency** ensuring the planned `M2.2.4` ID register, master/domain inventories (`M2.2.5`–`M2.2.6`), `EVRA-COMP-NNN` domain spec filenames (`M2.3`–`M2.10`), and future Milestone `M3` (`@evra-ui/component-registry`) stay synchronized 1-to-1 with zero orphan or drifted IDs. |
| **Evidence** | Full inspection of `EVRA-DOC-183` (`L1`–`61`): Sections present are `1. Identifier Syntax & Namespace Isolation` (`L19`–`26`), `2. Stage-Gated Allocation Timing` (`L30`–`37`), `3. Scope-Based Eligibility, Slugs & Non-Reuse Rules` (`L41`–`51`), and `4. Mandatory Identity Validation Gates` (`L55`–`61`). Explicit operational rules for Rename, Split, Merge, and M2.2/M3 Registry Synchronization are absent from the document body. |
| **Impact** | During `M2.2.4` ID allocation and `M2.2.5`–`M2.2.7` master/domain matrix cross-checks (and later `M3` TypeScript registry generation), implementers must piece together allocation-register lifecycle handling across separate M2.1 files rather than following one authoritative ID Allocation Standard, raising the risk of ID churn or stale register rows if candidates split or merge during review. |
| **Recommendation** | Add dedicated subsections inside `EVRA-DOC-183`: (a) **Rename, Split & Merge Allocation Rules** explicitly mirroring `EVRA-DOC-149` Sec. `5.3` / `EVRA-DOC-168` Sec. `3` inside the `M2.2` Allocation Register; and (b) **Cross-Milestone Registry Consistency** requiring strict 1-to-1 ID/slug parity across the `M2.2` Component ID Allocation Register, Master Inventory (`M2.2.6`), Domain Inventories (`M2.2.5`), Component Spec filenames (`M2.3`–`M2.10`), and future Milestone `M3` registry contracts. |
| **Blocking status** | `NON_BLOCKING` *(Condition for `DEC-P3-M2-011` — `ACCEPT_WITH_CONDITIONS` ahead of `M2.2.4` ID allocation)* |

---

## 3. Dimension E Recommendation

* **Dimension E Assessment:** `CONDITIONAL_PASS` (`0` `CRITICAL`, `0` `HIGH`, `1` `MEDIUM`, `0` `LOW`).
* **Recommendation for `DEC-P3-M2-011`:** **`ACCEPT_WITH_CONDITIONS`** — resolve `M2211-FND-003` cleanly ahead of `M2.2.4` allocation (preferably during M2.2.1 ratification).
