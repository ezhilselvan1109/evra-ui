# Phase 04 M2.3 — Directory Structure, Naming & Case Normalization Standard

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-390` |
| **Title** | Phase 04 M2.3 — Directory Structure, Naming & Case Normalization Standard |
| **Version** | `1.0.0` |
| **Status** | `READY_FOR_REVIEW` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Documentation Governance Engineer & Monorepo Architect |
| **Reviewer** | `Ezhil` *(Maintainer Review Gate)* |
| **Scope** | Authoritative filesystem hierarchy, `EVRA-DOC` sequential allocation (`387`+), and filename convention for `03-component-specifications/`. |
| **Purpose** | Resolve the uppercase/lowercase filename prefix difference between `EVRA-DOC-149` and `EVRA-DOC-368` cleanly without altering frozen Phase 03 records. |
| **Source References** | [03-COMPONENT-IDENTITY-AND-NAMING-STANDARD.md](../../01-governance/03-COMPONENT-IDENTITY-AND-NAMING-STANDARD.md) (`EVRA-DOC-149`), [04-M2-2-5-FINAL-CANONICAL-COMPONENT-REGISTRY.md](../../02-component-inventory/05-frozen-inventory-baseline/04-M2-2-5-FINAL-CANONICAL-COMPONENT-REGISTRY.md) (`EVRA-DOC-368`) |
| **Related Documents** | [01-M2-3-SPECIFICATION-GOVERNANCE-OVERVIEW.md](./01-M2-3-SPECIFICATION-GOVERNANCE-OVERVIEW.md), [00-COMPONENT-SPECIFICATION-INDEX.md](../00-COMPONENT-SPECIFICATION-INDEX.md) |

---

## 1. Directory Hierarchy Under `03-component-specifications/`

```text
docs/03-component-catalogue/phase-m2-component-specifications/03-component-specifications/
├── 00-COMPONENT-SPECIFICATION-INDEX.md   (EVRA-DOC-550 — Central 155-Component Index)
├── 00-governance/                        (EVRA-DOC-387..394 — Deliverable A)
├── 01-foundation/                        (EVRA-COMP-001..018 — 18 specs; EVRA-DOC-395..412)
├── 02-forms/                             (EVRA-COMP-019..052 — 34 specs; EVRA-DOC-413..446)
├── 03-navigation/                        (EVRA-COMP-053..063 — 11 specs; EVRA-DOC-447..457)
├── 04-data-display/                      (EVRA-COMP-064..087 — 24 specs; EVRA-DOC-458..481)
├── 05-feedback/                          (EVRA-COMP-088..101 — 14 specs; EVRA-DOC-482..495)
├── 06-advanced-layout/                   (EVRA-COMP-102..114 — 13 specs; EVRA-DOC-496..508)
├── 07-specialized/                       (EVRA-COMP-115..132 — 18 specs; EVRA-DOC-509..526)
├── 08-infrastructure/                    (EVRA-COMP-133..155 — 23 specs; EVRA-DOC-527..549)
└── 99-registers/                         (EVRA-DOC-551..556 — Deliverables D, E, F)
```

---

## 2. Specification Filename Standard & `EVRA-DOC-368` Reconciliation

`EVRA-DOC-149` Section 3 (`APPROVED`) mandates the canonical specification file pattern:

`docs/03-component-catalogue/phase-m2-component-specifications/03-component-specifications/<domain-dir>/EVRA-COMP-<NNN>-<slug>.md`

In the frozen inventory table of `EVRA-DOC-368`, the `Spec Target` column displayed lowercase placeholders (`<domain-dir>/evra-comp-<nnn>-<slug>.md *(M2.3+ Pending)*`). Because Linux/CI filesystems and Git trees are case-sensitive:
1. All M2.3 specification files on disk use the binding `EVRA-DOC-149` canonical casing: **`EVRA-COMP-<NNN>-<slug>.md`** (e.g. `01-foundation/EVRA-COMP-001-box.md`).
2. Frozen `EVRA-DOC-368` is NOT modified; [00-COMPONENT-SPECIFICATION-INDEX.md](../00-COMPONENT-SPECIFICATION-INDEX.md) documents this exact one-to-one mapping cleanly.

---

## 3. Sequential `EVRA-DOC` Identifier Allocation (`387`+)

* Frozen Phase 03 baseline concluded at `EVRA-DOC-386` (with `11` ADRs `EVRA-ADR-001`–`011`).
* **Deliverable A Governance:** `EVRA-DOC-387` through `EVRA-DOC-394` (`8` documents).
* **Deliverable B Component Specifications:** Deterministic formula **`EVRA-DOC-(394 + N)`** for `EVRA-COMP-<NNN>` (`N = 1..155`), assigning `EVRA-DOC-395` (`Box`) through `EVRA-DOC-549` (`OutsidePressDetector`).
* **Deliverables C–F Registers & QA Package:** `EVRA-DOC-550` onwards.
