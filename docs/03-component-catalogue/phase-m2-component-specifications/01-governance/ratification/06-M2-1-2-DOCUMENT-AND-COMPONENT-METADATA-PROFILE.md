# Phase 03 M2.1.2 — Document Governance & Component Identity Metadata Profile

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-170` |
| **Title** | Phase 03 M2.1.2 — Document Governance & Component Identity Metadata Profile |
| **Version** | `1.0.0` |
| **Status** | `APPROVED` |
| **Approved Date** | `2026-12-17` |
| **Approved By** | `Ezhil` *(Maintainer — `DEC-P3-M2-002` & `M211-FND-002`/`004` Ratified)* |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Software Architect & Specification Standards Lead |
| **Reviewer** | Maintainer (`Ezhil` — Approved `2026-12-17`) |
| **Purpose** | Define the binding two-layer metadata architecture separating `EVRA-DOC-008` controlled-document governance fields from `EVRA-COMP-NNN` engineering identity fields inside `EVRA-DOC-148` (`v1.1.0`) (`M211-FND-002`, `M211-FND-004`, `M211-FND-005`). |
| **Scope** | All canonical `EVRA-COMP-NNN` specifications authored in `M2.3`–`M2.10` under `03-component-specifications/`. |
| **Related Documents** | [02-COMPONENT-SPECIFICATION-TEMPLATE.md](../02-COMPONENT-SPECIFICATION-TEMPLATE.md), [03-COMPONENT-IDENTITY-AND-NAMING-STANDARD.md](../03-COMPONENT-IDENTITY-AND-NAMING-STANDARD.md), [06-SPECIFICATION-ACCEPTANCE-CHECKLIST.md](../06-SPECIFICATION-ACCEPTANCE-CHECKLIST.md), [07-DOCUMENTATION-GOVERNANCE.md](../../../../00-overview/07-DOCUMENTATION-GOVERNANCE.md) |

---

## 1. Namespace Separation Principle

Every EVRA UI component specification file serves two distinct governance functions cleanly represented by two non-overlapping metadata tables:
1. **`EVRA-DOC-XXX` (Document Identity):** Identifies the controlled Markdown artifact inside the `docs/` documentation registry (`EVRA-DOC-008`).
2. **`EVRA-COMP-NNN` (Component Identity):** Identifies the canonical UI component entity across M2 domain specs, M2.2 inventory, M3 TypeScript registry, and M2.10 traceability (`EVRA-DOC-149`).

**Mandatory Rule:** Never conflate `EVRA-DOC-XXX` with `EVRA-COMP-NNN`, and never duplicate governance fields across both layers.

---

## 2. Layer A — Document Governance Metadata (`EVRA-DOC-008` Compliance)

Placed directly beneath the `# \`EVRA-COMP-NNN\` — <ComponentName>` top-level Markdown heading:

| Required Field | Source Standard | Allowed Values / Format |
|---|---|---|
| `Document ID` | `EVRA-DOC-008` Sec. `3` | Unique sequential `EVRA-DOC-NNN` |
| `Title` | `EVRA-DOC-008` Sec. `3` | Matches `#` document heading (`EVRA-COMP-NNN — <ComponentName>`) |
| `Version` | `EVRA-DOC-008` Sec. `4` | Semantic document version (`1.0.0`, `1.1.0`, etc.) |
| `Status` | `EVRA-DOC-152` Sec. `1` (`M211-FND-002`) | Strictly one of: `DRAFT`, `IN_REVIEW`, `READY_FOR_REVIEW`, `APPROVED`, `BLOCKED`, `DEFERRED` *(no extra statuses permitted without Maintainer approval)* |
| `Owner` | M2 Spec Standard | Assigned component specification owner role |
| `Author / Maintainer` | `EVRA-DOC-008` & M2 Standard | Spec author alongside Maintainer approval role (`Ezhil`) |
| `Approval Information` | `EVRA-DOC-008` Sec. `5` | `Pending Maintainer Review` or `Approved YYYY-MM-DD by Ezhil` *(recorded only upon explicit approval)* |
| `Created Date` | `EVRA-DOC-008` Sec. `3` | `YYYY-MM-DD` |
| `Updated Date` | `EVRA-DOC-008` Sec. `3` | `YYYY-MM-DD` |
| `Purpose` | `EVRA-DOC-008` Sec. `3` | Single-sentence summary of why the specification artifact exists |
| `Scope` | `EVRA-DOC-008` Sec. `3` | Platforms, packages, and category scope covered by the file |
| `Related Documents` | `EVRA-DOC-008` Sec. `3` | Relative Markdown links to M1 category doc, M2.2 inventory, and governing ADRs |

---

## 3. Layer B — Component Specification Identity Metadata (`EVRA-DOC-148` Sec. 1)

Placed inside `## 1. Component Identity` without repeating Layer A governance rows:

| Required Field | Source Standard | Allowed Values / Format |
|---|---|---|
| `Component ID` | `EVRA-DOC-149` Sec. `1` | Immutable `EVRA-COMP-NNN` (`001`–`999`) |
| `Component Name` | `EVRA-DOC-149` Sec. `3` | Canonical `PascalCase` JSX export identifier |
| `Slug` | `EVRA-DOC-149` Sec. `3` | Lowercase `kebab-case` file/subpath slug |
| `Package / Subpath Proposal` | `EVRA-ADR-001`, `ADR-009` | Target exports across `@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/react`, `@evra-ui/native`, `@evra-ui/icons` |
| `Canonical Category ID` | `EVRA-DOC-121` | Exactly one `CAT-001`–`CAT-050` |
| `Canonical Category Name` | `EVRA-DOC-121` | Exact approved name matching `Canonical Category ID` |
| `Domain` | `EVRA-DOC-121` | Exact match from the `8` ratified domains |
| `Architecture Classification` | `EVRA-DOC-150`, `ADR-003` | `STYLED_ONLY` \| `STYLED_WITH_BASIC_BEHAVIOR` \| `HEADLESS_AND_STYLED` *(referenced, not re-declared, in Sec. `3`)* |
| `Platform Coverage` | `EVRA-DOC-151` | `SHARED_CONTRACT_WEB_NATIVE` \| `WEB_PRIMARY_NATIVE_ADAPTED` \| `WEB_ONLY` \| `NATIVE_ONLY` *(referenced, not re-declared, in Sec. `3`)* |
| `Component Specification Version` | `EVRA-DOC-149` Sec. `5` | `MAJOR.MINOR.PATCH` contract version (distinct from Layer A doc version & `ADR-011` npm version) |
| `Provenance` | `EVRA-DOC-149` Sec. `2` | `SOURCE_DERIVED` \| `SOURCE_ADAPTED` \| `NEW_CANONICAL` *(with citation)* |
| `Related Components` | `EVRA-DOC-130` | Sibling or composed `EVRA-COMP-NNN` IDs or `None` |
