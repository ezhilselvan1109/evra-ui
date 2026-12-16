# Source Input Register

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-004` |
| **Title** | Source Input Register |
| **Version** | `1.2.0` |
| **Status** | `IN_REVIEW` |
| **Created Date** | `2026-12-16` |
| **Updated Date** | `2026-12-16` |
| **Purpose** | Inventory every referenced and available project input for Phase 00, track independent project vs. agent availability and inspection status, reconcile historical proposals against approved architecture, and disclose unresolved taxonomy dependencies. |
| **Scope** | All project source documents, repository artifacts, external engineering references, and maintainer baseline instructions evaluated across Phase 00, Phase 00.1, and Phase 00.2. |
| **Related Documents** | [00-PROJECT-OVERVIEW.md](./00-PROJECT-OVERVIEW.md), [02-PRODUCT-SCOPE-AND-GOALS.md](./02-PRODUCT-SCOPE-AND-GOALS.md), [04-ARCHITECTURE-BASELINE.md](./04-ARCHITECTURE-BASELINE.md), [05-ASSUMPTIONS-AND-CONSTRAINTS.md](./05-ASSUMPTIONS-AND-CONSTRAINTS.md), [07-DOCUMENTATION-GOVERNANCE.md](./07-DOCUMENTATION-GOVERNANCE.md), [PHASE-00-COMPLETION-REPORT.md](./PHASE-00-COMPLETION-REPORT.md), [PHASE-00-REVIEW-REPORT.md](./PHASE-00-REVIEW-REPORT.md), [PHASE-00.2-SOURCE-RECONCILIATION-REPORT.md](./PHASE-00.2-SOURCE-RECONCILIATION-REPORT.md) |

---

## 1. Classification Taxonomies

### 1.1 Independent Availability & Inspection Attributes

Phase 00.2 tracks **project availability** and **coding-agent availability** separately from **inspection status**:

* **`PROJECT_AVAILABILITY`:** Whether the source exists in the project materials accessible to the overall workflow (including maintainer-held/attachment inputs).
* **`AGENT_AVAILABILITY`:** Whether the coding agent can genuinely read the source inside its execution environment.

| Availability Status | Meaning |
|---|---|
| **`AVAILABLE`** | Present and readable within the evaluated scope. |
| **`PARTIALLY_AVAILABLE`** | Present only via partial extracts/summaries or external metadata rather than the full source artifact. |
| **`UNAVAILABLE`** | Cannot be read in the evaluated environment (filesystem, git history, or delivered session attachments). |
| **`NOT_APPLICABLE`** | Dimension does not apply to the entry. |

| Inspection Status | Meaning |
|---|---|
| **`INSPECTED`** | Full contents were genuinely read and analyzed by the agent. |
| **`PARTIALLY_INSPECTED`** | Only scope/reference roles or prompt-level summaries were inspected. |
| **`NOT_INSPECTED`** | Contents could not be read (`AGENT_AVAILABILITY: UNAVAILABLE`). |
| **`DEFERRED`** | Full source evaluation intentionally postponed to a subsequent phase. |

### 1.2 Reconciliation & Governance Classifications

* **Statement Governance Status:** `APPROVED`, `PROPOSED`, `UNVERIFIED`, `DEFERRED`, `CONFLICT`, `MISSING`.
* **Source Reconciliation Outcome:** `ALIGNED`, `CONFLICT`, `OUTDATED`, `SUPERSEDED`, `REQUIRES_CLARIFICATION`, `DEFERRED`, `NOT_APPLICABLE`.

---

## 2. Source Input Inventory

Verified on branch `dev/create-document` at commit `dc00c264acbc1254eaf69d74030e230353a21a67` (`dc00c26`):

| Source ID | File / Input Name | Location / Context | Project Availability | Agent Availability | Inspection Status | Authority | Key Extracted / Reconciled Notes | Related Documents |
|---|---|---|---|---|---|---|---|---|
| `SRC-001` | `MASTER PROMPT 00 — EVRA UI` | Session instruction | `AVAILABLE` | `AVAILABLE` | `INSPECTED` | `APPROVED` | Baseline project identity, 18 technology decisions, cross-platform separation, Phase 00 structure, governance, strict no-code rule | `EVRA-DOC-001`, `EVRA-DOC-005`, `EVRA-DOC-008` |
| `SRC-002` | `Creating a UI Library.txt` | Project materials / attachments outside agent workspace (absent from repo & local searched paths) | `AVAILABLE` (workflow/owner materials attested by `SRC-009`) | **`UNAVAILABLE`** | **`NOT_INSPECTED`** | Pending transfer | Full `.txt` file inaccessible to agent. Prompt-disclosed proposals (`@ez-ui/*` naming, Vite/Rollup/ESM/CJS/Metro/npm build notes, package boundaries, theme engine) reconciled as `SUPERSEDED`/`DEFERRED` pending transfer (`Q-002`, `Q-004`, `Q-013`–`Q-016`) | `EVRA-DOC-006`, `EVRA-DOC-010`, `EVRA-DOC-012` |
| `SRC-003` | `UI Component Categories.txt` | Project materials / attachments outside agent workspace (absent from repo & local searched paths) | `AVAILABLE` (workflow/owner materials attested by `SRC-009`) | **`UNAVAILABLE`** | **`NOT_INSPECTED`** | Pending transfer | Full `.txt` file inaccessible to agent. Contains planned 50-category blueprint across 8 domain ranges (`01–50`); **taxonomy validation `BLOCKED`** until transferred (`Q-005`) | `EVRA-DOC-001`, `EVRA-DOC-003`, `EVRA-DOC-006`, `EVRA-DOC-010`, `EVRA-DOC-012` |
| `SRC-004` | `README.md` | `d:\learning\evra-ui\README.md` (`9561d39`) | `AVAILABLE` | `AVAILABLE` | `INSPECTED` | Reference | Contains single heading `# evra-ui`; preserved unchanged | `EVRA-DOC-001`, `EVRA-DOC-010`, `EVRA-DOC-011`, `EVRA-DOC-012` |
| `SRC-005` | `LICENSE` | `d:\learning\evra-ui\LICENSE` (`9561d39`) | `AVAILABLE` | `AVAILABLE` | `INSPECTED` | `APPROVED` | MIT License (`Copyright (c) 2026 Ezhil Selvan P`); preserved unchanged | `EVRA-DOC-001`, `EVRA-DOC-006`, `EVRA-DOC-011` |
| `SRC-006` | Reference OSS Ecosystems (MUI, Radix, Base UI, React Aria, RN Paper, Tamagui) | Public GitHub URLs (`SRC-001` Sec. 8) | `AVAILABLE` | `PARTIALLY_AVAILABLE` (Scope & URLs only; deep code review deferred) | `PARTIALLY_INSPECTED` (`DEFERRED` to Phase 02) | `PROPOSED` / Reference | Defines architectural reference study scope without blind copying; ADR evaluations deferred to Phase 02 | `EVRA-DOC-005` |
| `SRC-007` | FlowPilot Workspace Task Schema | `D:\learning\flowpilot\tasks\phase-00\TASK-001.md`, `.flowpilot\project.yaml` | `AVAILABLE` | `AVAILABLE` | `INSPECTED` | Reference | Sequential execution, task YAML schema, verification commands, manual gates; external repo untouched | `EVRA-DOC-008`, `EVRA-DOC-009` |
| `SRC-008` | `MASTER PROMPT 00.1 — Phase 00 Review & Corrections` | Session instruction (`dc00c26`) | `AVAILABLE` | `AVAILABLE` | `INSPECTED` | `APPROVED` | Shared-contract vs. platform-interaction separation, 3-tier component classification (`STYLED_ONLY`, `STYLED_WITH_BASIC_BEHAVIOR`, `HEADLESS_AND_STYLED`), 7-column open questions, `EVRA-DOC-011` | `EVRA-DOC-001`–`011` |
| `SRC-009` | `MASTER PROMPT 00.2 — Source Reconciliation & Taxonomy Validation` | Session instruction | `AVAILABLE` | `AVAILABLE` | `INSPECTED` | `APPROVED` | Separates `PROJECT_AVAILABILITY` vs. `AGENT_AVAILABILITY`, discloses `@ez-ui/*` & Vite/Rollup/ESM/CJS/Metro references for reconciliation, specifies 8 taxonomy domain ranges (`01–50`), and defines `EVRA-DOC-012`/`013` rules | `EVRA-DOC-001`, `004`, `006`, `007`, `008`, `010`, `011`, `012` |

---

## 3. Source Inspection Evidence & Transfer Request

### 3.1 Workspace & Filesystem Search Results
* **Repository Check:** Inspected `d:\learning\evra-ui` on `dev/create-document` at commit `dc00c264acbc1254eaf69d74030e230353a21a67` (`dc00c26`, authored `2026-12-16 18:11:21 +0530`), ahead of `890f8a3` and `9561d39`.
* **Filesystem Walk:** Recursively searched `D:\learning` (excluding `node_modules`/`.git`, covering `evra-ui` and `flowpilot`), `D:\` root, `%USERPROFILE%\Desktop`, `%USERPROFILE%\Documents`, `%USERPROFILE%\Downloads`, and `%USERPROFILE%\OneDrive` (where present) for `Creating a UI Library.txt`, `UI Component Categories.txt`, and related `*.txt` filenames. Returned `0` matches.
* **Session Attachments:** Neither `.txt` file is attached or mounted in the coding agent's active session.

### 3.2 Explicit Transfer Request
Because `SRC-009` confirms `Creating a UI Library.txt` and `UI Component Categories.txt` exist in project materials/attachments outside the coding agent's environment:
* The agent explicitly does **not** claim the project owner failed to supply them.
* The agent **requests that both files be transferred into the agent's accessible workspace** (or attached directly into the active session) so full line-by-line inspection and 50-category taxonomy validation can execute without fabrication.

---

## 4. Planned 50-Category Taxonomy & Domain Reference Status

`SRC-009` provides the following 8 expected domain ranges as a **starting reference** for validating `UI Component Categories.txt` (`SRC-003`):

| Domain | Expected Category Range | Validation Status |
|---|---|---|
| Foundation | `01–06` | `UNVERIFIED` / `BLOCKED` (`SRC-003` `UNAVAILABLE` to agent) |
| Forms | `07–14` | `UNVERIFIED` / `BLOCKED` (`SRC-003` `UNAVAILABLE` to agent) |
| Navigation | `15–17` | `UNVERIFIED` / `BLOCKED` (`SRC-003` `UNAVAILABLE` to agent) |
| Data display | `18–23` | `UNVERIFIED` / `BLOCKED` (`SRC-003` `UNAVAILABLE` to agent) |
| Feedback | `24–29` | `UNVERIFIED` / `BLOCKED` (`SRC-003` `UNAVAILABLE` to agent) |
| Advanced layout | `30–35` | `UNVERIFIED` / `BLOCKED` (`SRC-003` `UNAVAILABLE` to agent) |
| Specialized | `36–43` | `UNVERIFIED` / `BLOCKED` (`SRC-003` `UNAVAILABLE` to agent) |
| Infrastructure | `44–50` | `UNVERIFIED` / `BLOCKED` (`SRC-003` `UNAVAILABLE` to agent) |

* **Taxonomy Validation Outcome:** **`BLOCKED` (`0` of `50` categories extracted/validated).** Because `SRC-003` is `UNAVAILABLE` to the agent, `50-CATEGORY-TAXONOMY-VALIDATION.md` (`EVRA-DOC-013`) is **intentionally not created yet** per the rule *"Create the taxonomy validation document if source evidence permits"* and *"must not contain invented category names or component membership"*.

---

## 5. Source Reconciliation & Traceability Summary

Detailed item-by-item reconciliation of historical `SRC-002` and `SRC-003` proposals (as referenced in `SRC-009`) against the approved EVRA UI baseline is documented in [PHASE-00.2-SOURCE-RECONCILIATION-REPORT.md](./PHASE-00.2-SOURCE-RECONCILIATION-REPORT.md) (`EVRA-DOC-012`), covering:
* **Package naming (`@ez-ui/*`):** `SUPERSEDED` / `REQUIRES_CLARIFICATION` (`DEFERRED` to Phase 02 ADR `Q-002`).
* **Package boundaries & build/distribution (Vite, Rollup, ESM, CommonJS, TS `.d.ts`, CSS, Metro, npm):** `DEFERRED` to Phase 02 ADRs (`Q-003`, `Q-010`, `Q-013`, `Q-014`, `Q-016`); no premature ESM-only or ESM-first decision.
* **Theme architecture (web CSS Variables vs. native `StyleSheet` resolution):** `ALIGNED` conceptually (`EVRA-DOC-005`); concrete theme resolution `DEFERRED` (`Q-015`).
* **Selective 3-tier component architecture & platform boundaries:** `ALIGNED` (`EVRA-DOC-005`, `EVRA-DOC-009`).

---

## 6. Source Conflict Register

| Conflict ID | Involved Sources | Description | Resolution Status | Notes |
|---|---|---|---|---|
| `CONF-001` | `SRC-001` / `SRC-008` / `SRC-009` vs. `SRC-002` / `SRC-003` | `SRC-002` and `SRC-003` exist in project materials (`PROJECT_AVAILABILITY: AVAILABLE`) but remain `UNAVAILABLE` inside the coding agent's workspace/session (`NOT_INSPECTED`). | `UNRESOLVED` (`BLOCKED` pending transfer) | No contents invented; transfer requested before full reconciliation and 50-category validation. |
| `CONF-002` | Phase 00 `v1.0.0` docs vs. `SRC-008` Sec. 7 | Initial drafts blurred platform interaction adapters into shared headless layers and omitted 3-tier component classification. | `RESOLVED` (in `v1.1.0`) | Corrected across `EVRA-DOC-001`–`009`. |
| `CONF-003` | Historical `SRC-002` provisional `@ez-ui/*` naming (`SRC-009` Sec. 5.A) vs. `EVRA UI` identity | `Creating a UI Library.txt` used provisional `@ez-ui/*` package names prior to `EVRA UI` project branding. | `SUPERSEDED` / `DEFERRED` | `@ez-ui/*` rejected for automatic adoption; official `@evra-ui/*` or alternative package naming deferred to Phase 02 ADR (`Q-002`). |
