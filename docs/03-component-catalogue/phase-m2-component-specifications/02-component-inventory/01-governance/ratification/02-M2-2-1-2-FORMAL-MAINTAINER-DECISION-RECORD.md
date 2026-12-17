# Phase 03 M2.2.1.2 — Formal Maintainer Decision Record (`DEC-P3-M2-007` – `011`)

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-197` |
| **Title** | Phase 03 M2.2.1.2 — Formal Maintainer Decision Record (`DEC-P3-M2-007` – `011`) |
| **Version** | `1.0.0` |
| **Status** | `APPROVED` |
| **Approved Date** | `2026-12-17` |
| **Approved By** | `Ezhil` *(Maintainer — Decision Authority, `DEC-P3-M2-007`–`011`)* |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Component Inventory Lead & Governance Auditor |
| **Reviewer** | Maintainer (`Ezhil` — Approved `2026-12-17`) |
| **Purpose** | Permanently record the formal Maintainer rulings on `DEC-P3-M2-007` through `DEC-P3-M2-011`, preserving original `ACCEPT_WITH_CONDITIONS` / `ACCEPT` rulings separately from verified condition closure (`2026-12-17`) and resulting `APPROVED` status. |
| **Scope** | Authoritative decision ledger for Phase 03 Milestone M2.2.1 and downstream `M2.2.2`–`M2.2.7` execution. |
| **Related Documents** | [09-M2-2-1-1-FORMAL-DECISION-RECOMMENDATIONS.md](../review/09-M2-2-1-1-FORMAL-DECISION-RECOMMENDATIONS.md), [03-M2-2-1-2-FINDING-RECONCILIATION-REPORT.md](./03-M2-2-1-2-FINDING-RECONCILIATION-REPORT.md), [08-M2-2-1-2-M2-2-1-APPROVAL-ASSESSMENT.md](./08-M2-2-1-2-M2-2-1-APPROVAL-ASSESSMENT.md) |

---

## 1. Decision Ledger Summary (`2026-12-17`)

| Decision ID | Scope | Original Maintainer Ruling | Condition Closure Recorded Separately | Final Document Approval Status |
|---|---|---|---|---|
| `DEC-P3-M2-007` | Inventory Governance (`EVRA-DOC-179`) | **`ACCEPT_WITH_CONDITIONS`** | `M2211-FND-001` verified closed (`2026-12-17`, `EVRA-DOC-179` `v1.1.0` Sec. `6`) | **`APPROVED`** |
| `DEC-P3-M2-008` | Identification Methodology (`EVRA-DOC-180`) | **`ACCEPT`** | `N/A` (No conditions) | **`APPROVED`** |
| `DEC-P3-M2-009` | Inventory Data Dictionary (`EVRA-DOC-181`) | **`ACCEPT_WITH_CONDITIONS`** | `M2211-FND-002` verified closed (`2026-12-17`, `EVRA-DOC-181` `v1.1.0` Sec. `1`–`2`) | **`APPROVED`** |
| `DEC-P3-M2-010` | Scope and Provenance (`EVRA-DOC-182`) | **`ACCEPT_WITH_CONDITIONS`** | `M2211-FND-004` verified closed (`2026-12-17`, `EVRA-DOC-182` `v1.1.0` Sec. `2.3`) | **`APPROVED`** |
| `DEC-P3-M2-011` | Component ID Allocation (`EVRA-DOC-183`) | **`ACCEPT_WITH_CONDITIONS`** | `M2211-FND-003` verified closed (`2026-12-17`, `EVRA-DOC-183` `v1.1.0` Sec. `4`) | **`APPROVED`** |

---

## 2. Detailed Authoritative Decision Records

### `DEC-P3-M2-007` — Inventory Governance

| Field | Authoritative Record |
|---|---|
| **Decision ID** | `DEC-P3-M2-007` |
| **Title** | M2.2 Inventory Governance Framework & Post-Allocation Change Control |
| **Maintainer ruling** | **`ACCEPT_WITH_CONDITIONS`** *(Original conditional ruling preserved verbatim)* |
| **Date** | `2026-12-17` |
| **Decision authority** | EVRA UI Maintainer (`Ezhil`) |
| **Rationale** | `EVRA-DOC-179` defines M2.2 objectives, counting invariants (`50` categories != `50` components), approved baselines, incremental `M2.2.1`–`M2.2.7` sequence, and non-allocation boundaries cleanly, conditioned on adding explicit post-allocation inventory change control, Maintainer authority, 4-plane separation, and traceability rules. |
| **Review evidence** | [02-M2-2-1-1-INDEPENDENT-GOVERNANCE-REVIEW.md](../review/02-M2-2-1-1-INDEPENDENT-GOVERNANCE-REVIEW.md) (`EVRA-DOC-187`), [09-M2-2-1-1-FORMAL-DECISION-RECOMMENDATIONS.md](../review/09-M2-2-1-1-FORMAL-DECISION-RECOMMENDATIONS.md) (`EVRA-DOC-194`), [03-M2-2-1-2-FINDING-RECONCILIATION-REPORT.md](./03-M2-2-1-2-FINDING-RECONCILIATION-REPORT.md) (`EVRA-DOC-198`). |
| **Conditions** | Close `M2211-FND-001` in `EVRA-DOC-179` (`v1.1.0`): add post-allocation change control, 10-dimension impact checks, silent-overwrite ban, Maintainer authority, 4-plane versioning separation compatible with `EVRA-ADR-011`, and M2.2/M3 registry consistency (`Condition Closure Status: VERIFIED_CLOSED 2026-12-17`). |
| **Finding references** | `M2211-FND-001` (`LOW`) |
| **Affected documents** | `EVRA-DOC-179` (`v1.1.0`), `EVRA-DOC-199` |
| **Downstream consequences** | Governs every post-allocation amendment across `M2.2.2`–`M2.2.7` and ensures `M2.2` inventory entries remain Maintainer-gated single sources of truth for `M2.3` and `M3`. |

### `DEC-P3-M2-008` — Identification Methodology

| Field | Authoritative Record |
|---|---|
| **Decision ID** | `DEC-P3-M2-008` |
| **Title** | 7-Step Evidence-Driven Canonical Component Identification Methodology |
| **Maintainer ruling** | **`ACCEPT`** *(Unconditional Maintainer ruling)* |
| **Date** | `2026-12-17` |
| **Decision authority** | EVRA UI Maintainer (`Ezhil`) |
| **Rationale** | `EVRA-DOC-180` faithfully codifies all `7` steps, all `10` entity distinctions, all `8` component-boundary criteria, duplicate resolution, `NEEDS_DECISION` escalation, valid zero/one/multiple per-category coverage across all `8` domains, and the strict `M2.2.4` ID allocation gate with zero defects. |
| **Review evidence** | [03-M2-2-1-1-IDENTIFICATION-METHODOLOGY-REVIEW.md](../review/03-M2-2-1-1-IDENTIFICATION-METHODOLOGY-REVIEW.md) (`EVRA-DOC-188`), [09-M2-2-1-1-FORMAL-DECISION-RECOMMENDATIONS.md](../review/09-M2-2-1-1-FORMAL-DECISION-RECOMMENDATIONS.md) (`EVRA-DOC-194`). |
| **Conditions** | `NONE` |
| **Finding references** | `NONE` (`0` findings) |
| **Affected documents** | `EVRA-DOC-180` (`v1.0.0`, technically unchanged) |
| **Downstream consequences** | Binding methodology immediately governing `M2.2.2` candidate extraction and `M2.2.3` boundary review across all `50` taxonomy categories. |

### `DEC-P3-M2-009` — Inventory Data Dictionary

| Field | Authoritative Record |
|---|---|
| **Decision ID** | `DEC-P3-M2-009` |
| **Title** | Precision 26-Field Component Inventory Data Dictionary |
| **Maintainer ruling** | **`ACCEPT_WITH_CONDITIONS`** *(Original conditional ruling preserved verbatim)* |
| **Date** | `2026-12-17` |
| **Decision authority** | EVRA UI Maintainer (`Ezhil`) |
| **Rationale** | `EVRA-DOC-181` enforces all `26` fields cleanly without conflating scope, architecture tier, platform coverage, or spec status, conditioned on adding explicit `Data Type` and `Required / Optional` columns and clarifying `#13` (`Non-Component Helper` vs. canonical components) and `#26` (`NOT_STARTED` pre-spec state vs. M2.3+ authoring states). |
| **Review evidence** | [04-M2-2-1-1-DATA-DICTIONARY-REVIEW.md](../review/04-M2-2-1-1-DATA-DICTIONARY-REVIEW.md) (`EVRA-DOC-189`), [09-M2-2-1-1-FORMAL-DECISION-RECOMMENDATIONS.md](../review/09-M2-2-1-1-FORMAL-DECISION-RECOMMENDATIONS.md) (`EVRA-DOC-194`), [03-M2-2-1-2-FINDING-RECONCILIATION-REPORT.md](./03-M2-2-1-2-FINDING-RECONCILIATION-REPORT.md) (`EVRA-DOC-198`). |
| **Conditions** | Close `M2211-FND-002` in `EVRA-DOC-181` (`v1.1.0`): add dedicated `Data Type` and `Required / Optional` columns for all `26` fields, clarify Field `#13` non-component pure utility separation, and define all `7` Field `#26` `Specification Status` values distinguishing `M2.2` vs. `M2.3`+ usage (`Condition Closure Status: VERIFIED_CLOSED 2026-12-17`). |
| **Finding references** | `M2211-FND-002` (`LOW`) |
| **Affected documents** | `EVRA-DOC-181` (`v1.1.0`), `EVRA-DOC-200` |
| **Downstream consequences** | Guarantees strict machine-verifiable schema discipline across `M2.2.2`–`M2.2.7` master and domain inventory tables. |

### `DEC-P3-M2-010` — Scope and Provenance Rules

| Field | Authoritative Record |
|---|---|
| **Decision ID** | `DEC-P3-M2-010` |
| **Title** | Inventory Scope Status, Provenance Evidence & `EVRA-DOC-148` Crosswalk Standard |
| **Maintainer ruling** | **`ACCEPT_WITH_CONDITIONS`** *(Original conditional ruling preserved verbatim)* |
| **Date** | `2026-12-17` |
| **Decision authority** | EVRA UI Maintainer (`Ezhil`) |
| **Rationale** | `EVRA-DOC-182` locks the five scope statuses, M1 `6`/`2`/`42` preservation, component provenance evidence checks, permanent `ProductCard` exclusion, `Q-021` decoupling, and the 9-field M2.2 review finding schema, conditioned on adding a formal M2.2-to-M2.1 (`EVRA-DOC-148` `v1.1.0`) provenance crosswalk and non-inheritance guard. |
| **Review evidence** | [05-M2-2-1-1-SCOPE-AND-PROVENANCE-REVIEW.md](../review/05-M2-2-1-1-SCOPE-AND-PROVENANCE-REVIEW.md) (`EVRA-DOC-190`), [09-M2-2-1-1-FORMAL-DECISION-RECOMMENDATIONS.md](../review/09-M2-2-1-1-FORMAL-DECISION-RECOMMENDATIONS.md) (`EVRA-DOC-194`), [03-M2-2-1-2-FINDING-RECONCILIATION-REPORT.md](./03-M2-2-1-2-FINDING-RECONCILIATION-REPORT.md) (`EVRA-DOC-198`). |
| **Conditions** | Close `M2211-FND-004` in `EVRA-DOC-182` (`v1.1.0`): add formal Inventory-to-Spec Provenance Crosswalk aligned verbatim with `EVRA-DOC-148` (`SOURCE_DERIVED \| SOURCE_ADAPTED \| NEW_CANONICAL`) and enforce non-inheritance of category provenance (`Condition Closure Status: VERIFIED_CLOSED 2026-12-17`). |
| **Finding references** | `M2211-FND-004` (`LOW`) |
| **Affected documents** | `EVRA-DOC-182` (`v1.1.0`), `EVRA-DOC-202` |
| **Downstream consequences** | Eliminates provenance terminology friction across `M2.2.2` candidate tables, `M2.2.6` scope/provenance matrices, and `M2.3` component specifications. |

### `DEC-P3-M2-011` — Component ID Allocation Standard

| Field | Authoritative Record |
|---|---|
| **Decision ID** | `DEC-P3-M2-011` |
| **Title** | Immutable `EVRA-COMP-NNN` Allocation, Rename/Split/Merge Lifecycle & M2.2/M3 Registry Standard |
| **Maintainer ruling** | **`ACCEPT_WITH_CONDITIONS`** *(Original conditional ruling preserved verbatim)* |
| **Date** | `2026-12-17` |
| **Decision authority** | EVRA UI Maintainer (`Ezhil`) |
| **Rationale** | `EVRA-DOC-183` sets `EVRA-COMP-NNN` format rules, namespace separation, the `M2.2.4` timing gate, eligibility rules, and non-reuse invariants, conditioned on adding dedicated operational subsections for Rename behavior, Split/Merge register handling, M2.2/M3 registry consistency, and `M2.2.4` lifecycle confirmation. |
| **Review evidence** | [06-M2-2-1-1-COMPONENT-ID-ALLOCATION-REVIEW.md](../review/06-M2-2-1-1-COMPONENT-ID-ALLOCATION-REVIEW.md) (`EVRA-DOC-191`), [09-M2-2-1-1-FORMAL-DECISION-RECOMMENDATIONS.md](../review/09-M2-2-1-1-FORMAL-DECISION-RECOMMENDATIONS.md) (`EVRA-DOC-194`), [03-M2-2-1-2-FINDING-RECONCILIATION-REPORT.md](./03-M2-2-1-2-FINDING-RECONCILIATION-REPORT.md) (`EVRA-DOC-198`). |
| **Conditions** | Close `M2211-FND-003` in `EVRA-DOC-183` (`v1.1.0`): add dedicated Subsections `4.1` Rename, `4.2` Split & Merge, `4.3` M2.2/M3 Registry Consistency (`M2.2` sole canonical ID authority), and `4.4` `M2.2.4` allocation timing lock (`Condition Closure Status: VERIFIED_CLOSED 2026-12-17`). |
| **Finding references** | `M2211-FND-003` (`MEDIUM`) |
| **Affected documents** | `EVRA-DOC-183` (`v1.1.0`), `EVRA-DOC-201` |
| **Downstream consequences** | Protects canonical ID permanence across `M2.2.2`–`M2.2.7` and establishes M2.2 as binding identity input to Milestone M3 (`@evra-ui/component-registry`). |
