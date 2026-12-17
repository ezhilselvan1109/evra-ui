# Phase 03 M2.2.5 — Final Deferred & Out-of-Scope Registry

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-371` |
| **Title** | Phase 03 M2.2.5 — Final Deferred & Out-of-Scope Registry |
| **Version** | `1.0.0` |
| **Status** | `APPROVED` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Approved Date** | `2026-12-17` |
| **Approved By** | `Ezhil` *(Maintainer — `APPROVE_M2_2_5` / `APPROVED — ALL REMAINING PHASE 03 MILESTONES`)* |
| **Owner** | Governance & Scope Auditor |
| **Reviewer** | `Ezhil` *(Maintainer)* |
| **Approval Status** | `APPROVED` |
| **Baseline State** | `FROZEN` *(v1.0.0 Canonical Inventory Baseline)* |
| **Source References** | `EVRA-DOC-316`, `EVRA-DOC-027` (`FR-021` `DEFERRED`), `DEC-P3-M1-003` |
| **Related Documents** | [04-M2-2-5-FINAL-CANONICAL-COMPONENT-REGISTRY.md](./04-M2-2-5-FINAL-CANONICAL-COMPONENT-REGISTRY.md) |
| **Scope** | Frozen register of `6` `DEFERRED` post-v1 suites and `1` permanently `OUT_OF_SCOPE` candidate (`CAND-092 ProductCard`, `NONE` ID). |
| **Purpose** | Confirm `0` deferred/excluded ID allocations. |

## Change History

| Version | Date | Author | Summary of Change | Approval Status |
|---|---|---|---|---|
| `1.0.0` | `2026-12-17` | Governance & Scope Auditor | Established frozen v1.0.0 canonical component inventory baseline atop M2.2.4 SHA `3c1a7673fc0c2f6b4e92733adf2f178d52f9601e`. | `APPROVED` |

---

## 1. Frozen Deferred Heavy Suites (`6` — Zero Canonical IDs)

| Cand ID | Name | Category | Status | Evidence Basis | Re-entry Policy |
|---|---|---|---|---|---|
| `CAND-144` | `VirtualGrid` | `CAT-034` `Scroll Areas & Virtualization` | **`DEFERRED`** (`0` IDs) | `FR-021` (`DEFERRED`) / `DEC-P3-M1-003` (`Q-021`) | Eligible ONLY under future controlled change request |
| `CAND-157` | `ResourceTimeline` | `CAT-037` `Scheduling` | **`DEFERRED`** (`0` IDs) | `FR-021` (`DEFERRED`) / `DEC-P3-M1-003` (`Q-021`) | Eligible ONLY under future controlled change request |
| `CAND-162` | `RichTextEditor` | `CAT-039` `Rich Text & Markdown` | **`DEFERRED`** (`0` IDs) | `FR-021` (`DEFERRED`) / `DEC-P3-M1-003` (`Q-021`) | Eligible ONLY under future controlled change request |
| `CAND-168` | `TerminalLogViewer` | `CAT-040` `Code & Technical Content` | **`DEFERRED`** (`0` IDs) | `FR-021` (`DEFERRED`) / `DEC-P3-M1-003` (`Q-021`) | Eligible ONLY under future controlled change request |
| `CAND-170` | `SortableGrid` | `CAT-041` `Sortable & Drag-Reorder` | **`DEFERRED`** (`0` IDs) | `FR-021` (`DEFERRED`) / `DEC-P3-M1-003` (`Q-021`) | Eligible ONLY under future controlled change request |
| `CAND-173` | `QueryBuilder` | `CAT-042` `Search, Filter & Query Builders` | **`DEFERRED`** (`0` IDs) | `FR-021` (`DEFERRED`) / `DEC-P3-M1-003` (`Q-021`) | Eligible ONLY under future controlled change request |

---

## 2. Permanently Excluded (`OUT_OF_SCOPE` — `1`)

| Cand ID | Name | Category | Canonical ID | Decision Ref | Basis |
|---|---|---|---|---|---|
| `CAND-092` | `ProductCard` | `CAT-019` | **`NONE`** *(Permanent Exclusion)* | `DEC-P3-M1-003` | Domain-specific business widget excluded per `EVRA-DOC-009` Sec. 4. |
