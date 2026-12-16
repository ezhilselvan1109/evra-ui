# Source Input Register

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-004` |
| **Title** | Source Input Register |
| **Version** | `1.1.0` |
| **Status** | `IN_REVIEW` |
| **Created Date** | `2026-12-16` |
| **Updated Date** | `2026-12-16` |
| **Purpose** | Inventory every referenced and available project input for Phase 00, classify source availability and extracted statements accurately, preserve traceability, and disclose missing inputs and unresolved taxonomy dependencies. |
| **Scope** | All project source documents, repository artifacts, external engineering references, and maintainer baseline instructions evaluated during Phase 00 and Phase 00.1 review. |
| **Related Documents** | [00-PROJECT-OVERVIEW.md](./00-PROJECT-OVERVIEW.md), [02-PRODUCT-SCOPE-AND-GOALS.md](./02-PRODUCT-SCOPE-AND-GOALS.md), [04-ARCHITECTURE-BASELINE.md](./04-ARCHITECTURE-BASELINE.md), [05-ASSUMPTIONS-AND-CONSTRAINTS.md](./05-ASSUMPTIONS-AND-CONSTRAINTS.md), [07-DOCUMENTATION-GOVERNANCE.md](./07-DOCUMENTATION-GOVERNANCE.md), [PHASE-00-COMPLETION-REPORT.md](./PHASE-00-COMPLETION-REPORT.md), [PHASE-00-REVIEW-REPORT.md](./PHASE-00-REVIEW-REPORT.md) |

---

## 1. Classification Taxonomies

### 1.1 Source Availability & Inspection Classifications

Every referenced source document or artifact is assigned an explicit inspection status based solely on what the reviewer genuinely accessed and read:

| Classification | Definition |
|---|---|
| **AVAILABLE** | Source file or input exists in an environment accessible to the reviewer. |
| **INSPECTED** | Full contents of the available source were genuinely read and analyzed. |
| **PARTIALLY_INSPECTED** | Only part of an available source was read or only scope metadata was reviewed. |
| **UNAVAILABLE** | Source cannot be accessed in the repository, workspace, attachments, or supported file interface (even if possessed separately by the project owner). |
| **DEFERRED** | Source evaluation intentionally postponed to a subsequent phase. |
| **SUPERSEDED** | Source input replaced by a newer authoritative instruction or document. |

### 1.2 Extracted Statement Governance Classifications

Every architectural decision, requirement, or claim extracted from inspected sources is classified as:

| Classification | Definition |
|---|---|
| **APPROVED** | Explicitly confirmed project decision or constraint in authoritative maintainer input. |
| **PROPOSED** | Candidate design or architectural pattern not yet approved via an ADR or maintainer sign-off. |
| **UNVERIFIED** | Claim or technical behavior requiring investigation or empirical verification in later phases. |
| **DEFERRED** | Decision intentionally postponed to a subsequent phase (`docs/01-requirements/` through `docs/08-audit/`). |
| **CONFLICT** | Contradiction or mismatch identified between two or more source inputs. |
| **MISSING** | Information unavailable because its underlying source is `UNAVAILABLE`. |

---

## 2. Source Input Inventory

The table below reflects actual availability and inspection status verified during the Phase 00.1 review on branch `dev/create-document` (commit `890f8a3`):

| Source ID | File name | Version | Availability | Inspection status | Source type | Authority | Key decisions | Related documents |
|---|---|---|---|---|---|---|---|---|
| `SRC-001` | `MASTER PROMPT 00 — EVRA UI` (Maintainer Phase 00 specification input) | `Phase 00` | `AVAILABLE` | `INSPECTED` | Architecture / Governance / Scope | `APPROVED` | Confirmed project identity, baseline technology decisions, cross-platform separation principle, Phase 00 doc layout, governance standards, and strict no-code restriction | `EVRA-DOC-001`, `EVRA-DOC-005`, `EVRA-DOC-008` |
| `SRC-002` | `Creating a UI Library.txt` | Unknown | `UNAVAILABLE` | Not inspected (`UNAVAILABLE`) | Architecture / Guidance | Pending (`MISSING`) | Inaccessible to the coding agent across repository, git history, `D:\learning`, `D:\learning\flowpilot`, `Desktop`, `Documents`, `Downloads`, and attachments; requested via project workflow (`Q-004`) | `EVRA-DOC-006`, `EVRA-DOC-010`, `EVRA-DOC-011` |
| `SRC-003` | `UI Component Categories.txt` | Unknown | `UNAVAILABLE` | Not inspected (`UNAVAILABLE`) | Taxonomy / 50-Category Catalogue | Pending (`MISSING`) | Inaccessible to the coding agent in all searched locations and attachments. **50-category component taxonomy remains unvalidated**; blocks Phase 03 taxonomy finalization until supplied (`Q-005`) | `EVRA-DOC-001`, `EVRA-DOC-003`, `EVRA-DOC-006`, `EVRA-DOC-010`, `EVRA-DOC-011` |
| `SRC-004` | `README.md` | `9561d39` | `AVAILABLE` | `INSPECTED` | Repository Metadata | Reference | Contains single heading `# evra-ui`; preserved unchanged across Phase 00 and Phase 00.1 | `EVRA-DOC-001`, `EVRA-DOC-010`, `EVRA-DOC-011` |
| `SRC-005` | `LICENSE` | `9561d39` | `AVAILABLE` | `INSPECTED` | Legal / Licensing | `APPROVED` | MIT License (`Copyright (c) 2026 Ezhil Selvan P`); preserved unchanged | `EVRA-DOC-001`, `EVRA-DOC-006`, `EVRA-DOC-011` |
| `SRC-006` | Architectural Reference Ecosystems (MUI, Radix UI, Base UI, React Aria, React Native Paper, Tamagui) | Public OSS | `AVAILABLE` (External Strategy) | `PARTIALLY_INSPECTED` (Scope & roles only; deep code review `DEFERRED`) | Reference Architecture | `PROPOSED` / Reference | Defines architectural study areas per reference repository; ADR evaluations deferred to Phase 02 | `EVRA-DOC-005` |
| `SRC-007` | FlowPilot Workspace Task Schema (`D:\learning\flowpilot\tasks\phase-00\TASK-001.md`, `.flowpilot\project.yaml`) | `1.0.1` | `AVAILABLE` (External Workspace) | `INSPECTED` | Engineering Process | Reference | Confirms sequential execution, task YAML schema, verification commands, and manual phase gates; FlowPilot repo untouched | `EVRA-DOC-008`, `EVRA-DOC-009` |
| `SRC-008` | `MASTER PROMPT 00.1 — EVRA UI Phase 00 Review, Source Reconciliation & Documentation Corrections` | `Phase 00.1` | `AVAILABLE` | `INSPECTED` | Review / Architecture / Governance | `APPROVED` | Confirms 50-category planned ecosystem dependency, shared-contract vs. platform-interaction separation, 3-tier component classification (`STYLED_ONLY`, `STYLED_WITH_BASIC_BEHAVIOR`, `HEADLESS_AND_STYLED`), expanded open-question schema, and `PHASE-00-REVIEW-REPORT.md` deliverable | `EVRA-DOC-001`, `EVRA-DOC-003`, `EVRA-DOC-004`, `EVRA-DOC-005`, `EVRA-DOC-006`, `EVRA-DOC-007`, `EVRA-DOC-008`, `EVRA-DOC-009`, `EVRA-DOC-010`, `EVRA-DOC-011` |

---

## 3. Source Inspection Evidence & Missing Inputs Disclosure

### 3.1 Repository and Workspace Search Results
* Checked repository `d:\learning\evra-ui` on branch `dev/create-document` at commit `890f8a34a4d498679fbed531db620552699ab1d0` (`890f8a3`, ahead of initial commit `9561d39`).
* Verified `README.md` (`9` bytes) and `LICENSE` (`1092` bytes) remain identical to `9561d39`.
* Verified `docs/01-requirements/` through `docs/08-audit/` remain empty reserved directories (no Phase 01+ artifacts exist).
* Searched `d:\learning\evra-ui`, `D:\learning`, `D:\learning\flowpilot`, and user `Desktop`, `Documents`, and `Downloads` directories for `*.txt` / `Creating a UI Library.txt` / `UI Component Categories.txt`, and checked conversation attachments. Neither `SRC-002` nor `SRC-003` is accessible to the agent.

### 3.2 Owner-Supplied vs. Agent-Accessible Distinction
Even if `Creating a UI Library.txt` (`SRC-002`) or `UI Component Categories.txt` (`SRC-003`) exists on the project owner's machine outside the inspected paths or was referenced conceptually by the owner, **neither file is accessible to the coding agent**. Per EVRA UI truthfulness rules:
1. Both sources remain classified `UNAVAILABLE` and are **not** marked `INSPECTED`.
2. Neither file's contents are fabricated, inferred, or treated as verified.
3. Both files are formally requested from the maintainer through the project workflow prior to Phase 01/03 dependency gates (`Q-004`, `Q-005`).

---

## 4. Planned 50-Category Component Taxonomy Reconciliation Status

* `SRC-008` confirms EVRA UI has a **planned 50-category component ecosystem** whose authoritative definition belongs in `UI Component Categories.txt` (`SRC-003`), subject to explicit maintainer approval.
* **Validation Outcome:** **UNRESOLVED / NOT VALIDATED.** Because `SRC-003` is `UNAVAILABLE`, the 50 category names, definitions, numbering, ordering, potential duplicates, and boundary overlaps could not be inspected or verified.
* **Governance Action:** Phase 00 does **not** invent category names, create a substitute taxonomy, or build the component registry. Finalizing and validating the 50-category catalogue is recorded as an unresolved dependency blocking Phase 03 (`docs/03-component-catalogue/`) until `SRC-003` is supplied or explicitly replaced by maintainer approval.

---

## 5. Source Traceability Matrix

| Source ID | Source Section | Original Decision / Requirement | Normalized Interpretation | Status | Related Documents | Open Questions |
|---|---|---|---|---|---|---|
| `SRC-001` | Sec. 2 (Project Vision) | Support React, Next.js, React Native, Expo; JS and TS consumers | EVRA UI targets dual web + native ecosystems and ships JS-usable + TS-typed outputs | `APPROVED` | `EVRA-DOC-001`, `EVRA-DOC-002`, `EVRA-DOC-003`, `EVRA-DOC-005` | `Q-001`, `Q-011`, `Q-012` |
| `SRC-001` | Sec. 3 (Confirmed Project Decisions) | TypeScript; Monorepo (`pnpm` + Turborepo); CSS Modules + CSS Variables (web); RN `StyleSheet` (native); Hybrid Headless + Styled; Shared tokens and theme contracts | Approved technical baseline; changes require an ADR | `APPROVED` | `EVRA-DOC-001`, `EVRA-DOC-005`, `EVRA-DOC-006` | `Q-002`, `Q-013`, `Q-014`, `Q-015` |
| `SRC-001` / `SRC-008` | `SRC-001` Sec. 3 & `SRC-008` Sec. 7 | Share platform-independent contracts, state models, tokens, theme schemas, and pure logic; keep DOM/keyboard/focus/ARIA on web and touch/press/native accessibility on native | Clear separation between shared foundations/state contracts and platform-specific interaction adapters & rendering | `APPROVED` | `EVRA-DOC-005`, `EVRA-DOC-007`, `EVRA-DOC-009` | `Q-003` |
| `SRC-008` | Sec. 7.5 (Component Classification) | Hybrid architecture supports `STYLED_ONLY`, `STYLED_WITH_BASIC_BEHAVIOR`, and `HEADLESS_AND_STYLED` decided per component spec | Not every component requires a standalone headless primitive; avoids over-engineering simple components | `APPROVED` | `EVRA-DOC-001`, `EVRA-DOC-003`, `EVRA-DOC-005`, `EVRA-DOC-007` | `Q-003` |
| `SRC-008` | Sec. 6 (Component Taxonomy) | Planned 50-category component ecosystem from `UI Component Categories.txt` | 50-category count recorded as planned scope; taxonomy remains unvalidated while `SRC-003` is `UNAVAILABLE` | `UNVERIFIED` / `MISSING` | `EVRA-DOC-003`, `EVRA-DOC-004`, `EVRA-DOC-010`, `EVRA-DOC-011` | `Q-005` |
| `SRC-001` / `SRC-008` | Source Inspection | Inspect `Creating a UI Library.txt` and `UI Component Categories.txt` | Both remain `UNAVAILABLE` across repo, workspace, and attachments; formally requested | `MISSING` | `EVRA-DOC-004`, `EVRA-DOC-006`, `EVRA-DOC-010`, `EVRA-DOC-011` | `Q-004`, `Q-005` |
| `SRC-001` / `SRC-008` | Governance & Traceability | `EVRA-DOC/ADR/REQ/COMP/TASK-xxx` IDs, SemVer docs, mandatory metadata, full traceability chain, manual approval | Enforced across `docs/`; `EVRA-DOC-011` added for review report | `APPROVED` | `EVRA-DOC-008`, `EVRA-DOC-011` | `Q-006` |
| `SRC-001` | Sec. 8 (Reference Research) | Study MUI, Radix, Base UI, React Aria, RN Paper, Tamagui without blind copying | Reference research strategy established; specific pattern selections remain `PROPOSED` until Phase 02 ADRs | `PROPOSED` | `EVRA-DOC-005` | `Q-007` |
| `SRC-001` | Sec. 11 (FlowPilot Rules) | Sequential execution, manual gates, independent verification, never touch FlowPilot's own repo config | Governance model aligned with FlowPilot without modifying `D:\learning\flowpilot` | `APPROVED` | `EVRA-DOC-008`, `EVRA-DOC-009` | `Q-008` |
| `SRC-005` | Root `LICENSE` | MIT License (2026 Ezhil Selvan P) | EVRA UI distribution is governed under MIT license | `APPROVED` | `EVRA-DOC-001`, `EVRA-DOC-006` | `Q-009` |

---

## 6. Source Conflict Register

| Conflict ID | Involved Sources | Description | Resolution Status | Notes |
|---|---|---|---|---|
| `CONF-001` | `SRC-001` / `SRC-008` vs. `SRC-002` / `SRC-003` | `SRC-001` and `SRC-008` require extracting guidance and validating the 50-category taxonomy from `Creating a UI Library.txt` (`SRC-002`) and `UI Component Categories.txt` (`SRC-003`), both of which are `UNAVAILABLE` to the coding agent. | `UNRESOLVED` (`MISSING`) | Formally disclosed; no contents invented. Must be reconciled when `SRC-002` and `SRC-003` are supplied prior to Phase 01/03 gates. |
| `CONF-002` | Phase 00 initial `EVRA-DOC-001` / `005` / `007` / `009` (`v1.0.0`) vs. `SRC-008` Sec. 7 | Initial Phase 00 drafts grouped keyboard/pointer interaction and ARIA state derivation too broadly under shared headless layers and implied a uniform two-tier headless+styled model for every component. | `RESOLVED` (in `v1.1.0`) | Corrected across `EVRA-DOC-001`, `002`, `003`, `005`, `006`, `007`, and `009` to separate shared state/contracts from platform interaction adapters and document the 3-tier component classification (`STYLED_ONLY`, `STYLED_WITH_BASIC_BEHAVIOR`, `HEADLESS_AND_STYLED`). |
