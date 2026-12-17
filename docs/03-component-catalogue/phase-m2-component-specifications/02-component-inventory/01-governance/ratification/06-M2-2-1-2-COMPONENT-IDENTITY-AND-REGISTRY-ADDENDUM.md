# Phase 03 M2.2.1.2 — Component Identity, Lifecycle & M2.2/M3 Registry Addendum

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-201` |
| **Title** | Phase 03 M2.2.1.2 — Component Identity, Lifecycle & M2.2/M3 Registry Addendum |
| **Version** | `1.0.0` |
| **Status** | `APPROVED` |
| **Approved Date** | `2026-12-17` |
| **Approved By** | `Ezhil` *(Maintainer — `DEC-P3-M2-011` & `M2211-FND-003` Ratified)* |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Software Architect & API Naming Lead |
| **Reviewer** | Maintainer (`Ezhil` — Approved `2026-12-17`) |
| **Purpose** | Codify operational rules for component Rename behavior, Split/Merge register handling, authoritative M2.2 -> M3 registry consistency, and `M2.2.4`-gated allocation timing resolved in `EVRA-DOC-183` (`v1.1.0`) (`M2211-FND-003` / `DEC-P3-M2-011`). |
| **Scope** | Applies across `M2.2.2`–`M2.2.7` allocation registers, `M2.3`–`M2.10` component spec files, and Milestone `M3` TypeScript component registry contracts. |
| **Related Documents** | [05-COMPONENT-ID-ALLOCATION-STANDARD.md](../05-COMPONENT-ID-ALLOCATION-STANDARD.md), [03-COMPONENT-IDENTITY-AND-NAMING-STANDARD.md](../../../01-governance/03-COMPONENT-IDENTITY-AND-NAMING-STANDARD.md), [04-M2-1-2-COMPONENT-SPEC-LIFECYCLE-AND-VERSIONING-ADDENDUM.md](../../../01-governance/ratification/04-M2-1-2-COMPONENT-SPEC-LIFECYCLE-AND-VERSIONING-ADDENDUM.md) |

---

## 1. Operational Summary (`EVRA-DOC-183` `v1.1.0` Sec. `4`)

| Operational Rule | Authoritative Governance Requirement | Immutable Invariant |
|---|---|---|
| **A. Rename Behavior** (`Sec. 4.1`) | Preserve existing `EVRA-COMP-NNN`; update `Component Name`, `Canonical Slug`, & file path; retain `Historical Alias`; migrate inbound links/deps; log Change History; Maintainer (`Ezhil`) sign-off | **Renames NEVER mint a new ID** when identity stays unchanged |
| **B. Split Handling** (`Sec. 4.2`) | Retain surviving parent `EVRA-COMP-NNN` (or formally retire parent); allocate fresh sequential `EVRA-COMP-NNN` IDs to new child components; record parent lineage & 1-to-1 `CAT-NNN` owners; update deps/composition; Maintainer sign-off | Retired IDs **never** reused |
| **B. Merge Handling** (`Sec. 4.2`) | Keep primary surviving `EVRA-COMP-NNN`; freeze absorbed ID(s) (`DEPRECATED`/`SUPERSEDED` + `Replaced By`); migrate ownership/deps/composition; log history; Maintainer sign-off | Absorbed IDs **never** reassigned |
| **C. M2.2 / M3 Registry Consistency** (`Sec. 4.3`) | Ratified **M2.2 Canonical Inventory is sole source of truth** -> governs `M2.3`–`M2.10` spec files, `M3` `@evra-ui/component-registry` TypeScript metadata, and future runtime package subpaths (`@evra-ui/*`) | **M3 must NEVER invent or reassign `EVRA-COMP-NNN` IDs** |
| **D. Allocation Lifecycle** (`Sec. 4.4`) | Candidate extraction (`M2.2.2`) and boundary/ownership review (`M2.2.3`) allocate `0` IDs; canonical `EVRA-COMP-NNN` allocation begins **strictly at `M2.2.4`** | Zero premature ID assignment |
