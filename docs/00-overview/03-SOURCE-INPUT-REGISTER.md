# Source Input Register

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-004` |
| **Title** | Source Input Register |
| **Version** | `1.0.0` |
| **Status** | `IN_REVIEW` |
| **Created Date** | `2026-12-16` |
| **Updated Date** | `2026-12-16` |
| **Purpose** | Inventory every referenced and available project input for Phase 00, classify extracted statements by authority status, preserve traceability, and disclose missing or conflicting information. |
| **Scope** | All project source documents, repository artifacts, external engineering references, and maintainer baseline instructions evaluated during Phase 00. |
| **Related Documents** | [00-PROJECT-OVERVIEW.md](./00-PROJECT-OVERVIEW.md), [04-ARCHITECTURE-BASELINE.md](./04-ARCHITECTURE-BASELINE.md), [05-ASSUMPTIONS-AND-CONSTRAINTS.md](./05-ASSUMPTIONS-AND-CONSTRAINTS.md), [07-DOCUMENTATION-GOVERNANCE.md](./07-DOCUMENTATION-GOVERNANCE.md), [PHASE-00-COMPLETION-REPORT.md](./PHASE-00-COMPLETION-REPORT.md) |

---

## 1. Classification Taxonomy

Every piece of information extracted from project sources is classified into one of six governance states:

| Classification | Definition |
|---|---|
| **APPROVED** | Explicitly confirmed project decision or constraint in authoritative maintainer input. |
| **PROPOSED** | Candidate design or architectural pattern not yet approved via an ADR or maintainer sign-off. |
| **UNVERIFIED** | Claim or technical behavior requiring investigation or empirical verification in later phases. |
| **DEFERRED** | Decision intentionally postponed to a subsequent phase (`docs/01-requirements/` through `docs/08-audit/`). |
| **CONFLICT** | Contradiction or mismatch identified between two or more source inputs. |
| **MISSING** | Required or referenced source material that could not be located or accessed during inspection. |

---

## 2. Source Input Inventory

The table below records all known Phase 00 inputs and their exact availability and inspection status as of `2026-12-16`:

| Source ID | File name | Version | Availability | Inspection status | Source type | Authority | Key decisions | Related documents |
|---|---|---|---|---|---|---|---|---|
| `SRC-001` | `MASTER PROMPT 00 — EVRA UI` (Maintainer Phase 00 specification input) | `Phase 00` | Available | Inspected | Architecture / Governance / Scope | Approved | Confirmed project identity, 18 baseline technology decisions, cross-platform separation principle, Phase 00 doc layout, governance standards, and strict no-code restriction | [00-PROJECT-OVERVIEW.md](./00-PROJECT-OVERVIEW.md), [04-ARCHITECTURE-BASELINE.md](./04-ARCHITECTURE-BASELINE.md), [07-DOCUMENTATION-GOVERNANCE.md](./07-DOCUMENTATION-GOVERNANCE.md) |
| `SRC-002` | `Creating a UI Library.txt` | Unknown | **Missing** | **Not inspected** | Architecture / Guidance | Pending (`MISSING`) | Cannot be extracted; file not found in repository, git history, or accessible workspace folders | [05-ASSUMPTIONS-AND-CONSTRAINTS.md](./05-ASSUMPTIONS-AND-CONSTRAINTS.md), [PHASE-00-COMPLETION-REPORT.md](./PHASE-00-COMPLETION-REPORT.md) |
| `SRC-003` | `UI Component Categories.txt` | Unknown | **Missing** | **Not inspected** | Taxonomy / Component Catalogue | Pending (`MISSING`) | Cannot be extracted; file not found in repository, git history, or accessible workspace folders. Blocks Phase 03 component taxonomy finalization until supplied | [02-PRODUCT-SCOPE-AND-GOALS.md](./02-PRODUCT-SCOPE-AND-GOALS.md), [05-ASSUMPTIONS-AND-CONSTRAINTS.md](./05-ASSUMPTIONS-AND-CONSTRAINTS.md), [PHASE-00-COMPLETION-REPORT.md](./PHASE-00-COMPLETION-REPORT.md) |
| `SRC-004` | `README.md` | `9561d39` | Available | Inspected | Repository Metadata | Reference | Contains single heading `# evra-ui`; must be preserved until updated in an approved documentation step | [00-PROJECT-OVERVIEW.md](./00-PROJECT-OVERVIEW.md), [PHASE-00-COMPLETION-REPORT.md](./PHASE-00-COMPLETION-REPORT.md) |
| `SRC-005` | `LICENSE` | `9561d39` | Available | Inspected | Legal / Licensing | Approved | MIT License (`Copyright (c) 2026 Ezhil Selvan P`); defines open-source licensing baseline | [00-PROJECT-OVERVIEW.md](./00-PROJECT-OVERVIEW.md), [05-ASSUMPTIONS-AND-CONSTRAINTS.md](./05-ASSUMPTIONS-AND-CONSTRAINTS.md) |
| `SRC-006` | Architectural Reference Ecosystems (MUI, Radix UI, Base UI, React Aria, React Native Paper, Tamagui) | Public OSS | Available (External Strategy) | Inspected (Scope & Roles only) | Reference Architecture | Proposed / Reference | Defines which architectural concerns are studied from each reference repository; detailed code/API evaluations deferred to Phase 02 ADRs | [04-ARCHITECTURE-BASELINE.md](./04-ARCHITECTURE-BASELINE.md) |
| `SRC-007` | FlowPilot Workspace Task Schema (`D:\learning\flowpilot\tasks\phase-00\TASK-001.md`, `.flowpilot\project.yaml`) | `1.0.1` | Available (External Workspace) | Inspected | Engineering Process | Reference | Confirms sequential execution, YAML task frontmatter (`id`, `title`, `phase`, `priority`, `status`, `dependencies`, `execution_mode`, `max_retries`), verification commands, and manual phase gate discipline | [07-DOCUMENTATION-GOVERNANCE.md](./07-DOCUMENTATION-GOVERNANCE.md), [08-PROJECT-BOUNDARIES.md](./08-PROJECT-BOUNDARIES.md) |

---

## 3. Source Inspection Evidence & Missing Inputs Disclosure

### 3.1 Repository and Workspace Search Results
* Checked repository `d:\learning\evra-ui` on branch `dev/create-document` (commit `9561d39`, matching `main` and `dev/implementation`). Only `.git/`, `LICENSE`, and `README.md` existed prior to Phase 00 documentation creation.
* Searched `D:\learning` (depth 3), `D:\learning\flowpilot`, and user folders (`Desktop`, `Documents`, `Downloads`) for `Creating a UI Library.txt` and `UI Component Categories.txt`. Neither file was present.

### 3.2 Impact of Missing Sources
1. **`SRC-002` (`Creating a UI Library.txt`):** Any library authoring principles, packaging conventions, or design methodology notes contained in this file are currently unknown (`MISSING`) and cannot be cited or assumed.
2. **`SRC-003` (`UI Component Categories.txt`):** The authoritative EVRA UI component category taxonomy and initial component inventory are unavailable (`MISSING`). Phase 00 deliberately avoids inventing component categories or a component catalogue; these belong to Phase 03 (`docs/03-component-catalogue/`) once `SRC-003` is provided or newly authored and approved.

---

## 4. Source Traceability Matrix

| Source ID | Source Section | Original Decision / Requirement | Normalized Interpretation | Status | Related Documents | Open Questions |
|---|---|---|---|---|---|---|
| `SRC-001` | Sec. 2 (Project Vision) | Support React, Next.js, React Native, Expo; JS and TS consumers | EVRA UI targets dual web + native ecosystems and ships JS-usable + TS-typed outputs | `APPROVED` | `EVRA-DOC-001`, `EVRA-DOC-002`, `EVRA-DOC-003`, `EVRA-DOC-005` | Exact minimum supported React / React Native / Next.js / Expo versions (`Q-001`) |
| `SRC-001` | Sec. 3 (Confirmed Project Decisions) | TypeScript; Monorepo (`pnpm` + Turborepo); CSS Modules + CSS Variables (web); RN `StyleSheet` (native); Hybrid Headless + Styled; Shared tokens and theme contracts | Approved technical baseline; changes require an ADR | `APPROVED` | `EVRA-DOC-001`, `EVRA-DOC-005`, `EVRA-DOC-006` | Exact workspace package layout and naming (`Q-002`, deferred to Phase 02) |
| `SRC-001` | Sec. 3 (Architectural Principle) | Share platform-independent contracts, tokens, theme models, reusable logic; separate web and native implementations where needed | Strict boundary between shared foundation and platform runtime adapters/components | `APPROVED` | `EVRA-DOC-005`, `EVRA-DOC-009` | Granularity of shared headless hooks vs. platform primitives (`Q-003`) |
| `SRC-001` | Sec. 4 (Source Inspection) | Inspect `Creating a UI Library.txt` and `UI Component Categories.txt` | Both files searched and confirmed inaccessible; registered as `MISSING` | `MISSING` | `EVRA-DOC-004`, `EVRA-DOC-010` | Maintainer to provide both files or waive them before Phase 01/03 (`Q-004`, `Q-005`) |
| `SRC-001` | Sec. 7.8 & Sec. 10 (Governance & Traceability) | `EVRA-DOC/ADR/REQ/COMP/TASK-xxx` IDs, SemVer docs, mandatory metadata, `Source -> ... -> Release` chain | Formal documentation governance enforced across `docs/` | `APPROVED` | `EVRA-DOC-008` | Automated CI doc-linter selection (`Q-006`, deferred to Phase 06) |
| `SRC-001` | Sec. 8 (Reference Research) | Study MUI, Radix, Base UI, React Aria, RN Paper, Tamagui without blind copying | Reference research strategy established; specific pattern selections remain `PROPOSED` until Phase 02 ADRs | `PROPOSED` | `EVRA-DOC-005` | Which specific composition/a11y patterns to adopt per ADR (`Q-007`) |
| `SRC-001` | Sec. 11 (FlowPilot Rules) | Sequential execution, manual gates, independent verification, do not touch FlowPilot's own repo config | Governance model aligned with FlowPilot without modifying `D:\learning\flowpilot` | `APPROVED` | `EVRA-DOC-008`, `EVRA-DOC-009` | Whether to add EVRA-local `.flowpilot/` task manifests in Phase 07 (`Q-008`) |
| `SRC-001` | Sec. 12 (Phase 00 Restrictions) | Documentation-only phase; no `package.json`, `tsconfig.json`, `.ts`, `.tsx`, `.css`, or scripts | Phase 00 creates only `docs/00-overview/` and reserves `docs/01..08/` directories | `APPROVED` | `EVRA-DOC-008`, `EVRA-DOC-010` | None |
| `SRC-005` | Root `LICENSE` | MIT License (2026 Ezhil Selvan P) | EVRA UI distribution is governed under the MIT open-source license | `APPROVED` | `EVRA-DOC-001`, `EVRA-DOC-006` | Confirm compatible licenses for any future vendored/adapted reference ideas (`Q-009`) |

---

## 5. Source Conflict Register

| Conflict ID | Involved Sources | Description | Resolution Status | Notes |
|---|---|---|---|---|
| `CONF-001` | `SRC-001` vs. `SRC-002` / `SRC-003` | `SRC-001` requires extracting architectural/taxonomy inputs from `Creating a UI Library.txt` and `UI Component Categories.txt`, which are absent from the repository and accessible workspace. | `UNRESOLVED` (`MISSING`) | No contradictions detected among accessible sources (`SRC-001`, `SRC-004`, `SRC-005`, `SRC-007`). Once `SRC-002` and `SRC-003` are supplied, they must be cross-checked against `SRC-001` Section 3, and any discrepancies logged here before Phase 01/03 approval. |
