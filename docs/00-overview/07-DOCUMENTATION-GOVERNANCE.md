# Documentation Governance

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-008` |
| **Title** | Documentation Governance |
| **Version** | `1.3.1` |
| **Status** | `APPROVED` |
| **Approved Date** | `2026-12-16` |
| **Approved By** | Maintainer (`MANUAL` approval) |
| **Created Date** | `2026-12-16` |
| **Updated Date** | `2026-12-16` |
| **Purpose** | Establish mandatory identification, metadata, versioning, traceability, authoring, verification, and lifecycle approval rules for all EVRA UI documentation. |
| **Scope** | All specification, architecture, process, planning, component, and audit documents under `docs/` and repository-level governance documentation. |
| **Related Documents** | [00-PROJECT-OVERVIEW.md](./00-PROJECT-OVERVIEW.md), [03-SOURCE-INPUT-REGISTER.md](./03-SOURCE-INPUT-REGISTER.md), [06-GLOSSARY.md](./06-GLOSSARY.md), [PHASE-00-COMPLETION-REPORT.md](./PHASE-00-COMPLETION-REPORT.md), [PHASE-00-REVIEW-REPORT.md](./PHASE-00-REVIEW-REPORT.md), [PHASE-00.2-SOURCE-RECONCILIATION-REPORT.md](./PHASE-00.2-SOURCE-RECONCILIATION-REPORT.md), [50-CATEGORY-TAXONOMY-VALIDATION.md](./50-CATEGORY-TAXONOMY-VALIDATION.md) |

---

## 1. Governance Principle

EVRA UI follows a **specification-first, documentation-driven engineering model**. Every architectural choice, requirement, component API contract, engineering task, and verification gate must be documented and reviewed before implementation begins. Documentation is the single source of truth across human maintainers and AI engineering agents.

---

## 2. Document Identification Standard

Every controlled document in EVRA UI must have a globally unique, immutable identifier across its lifecycle:

| Artifact Category | Identifier Format | Example | Authoritative Location |
|---|---|---|---|
| Controlled Documentation | `EVRA-DOC-NNN` | `EVRA-DOC-001` | `docs/**` |
| Architecture Decision Record | `EVRA-ADR-NNN` | `EVRA-ADR-001` | `docs/02-architecture/` (reserved for Phase 02) |
| Requirement | `EVRA-REQ-NNN` | `EVRA-REQ-001` | `docs/01-requirements/` (reserved for Phase 01) |
| Component Specification | `EVRA-COMP-NNN` | `EVRA-COMP-001` | `docs/04-component-specifications/` (reserved for Phase 04) |
| Engineering Task | `EVRA-TASK-NNN` | `EVRA-TASK-001` | `docs/07-planning/` / FlowPilot task files |

Rules:
1. Identifiers are never reused, even if a document is `DEPRECATED` or `SUPERSEDED`.
2. Numeric suffixes use zero-padded three-digit sequences (`001`–`999`), expanding to four digits if exceeded.
3. Phase 00 documents occupy `EVRA-DOC-001` through `EVRA-DOC-013` (superseding the unnumbered `docs/architecture/`, `docs/specifications/`, `docs/component-catalogue/` folder suggestion in `SRC-003` lines 817–820):
   * `EVRA-DOC-001`: [00-PROJECT-OVERVIEW.md](./00-PROJECT-OVERVIEW.md)
   * `EVRA-DOC-002`: [01-PROJECT-VISION-AND-MISSION.md](./01-PROJECT-VISION-AND-MISSION.md)
   * `EVRA-DOC-003`: [02-PRODUCT-SCOPE-AND-GOALS.md](./02-PRODUCT-SCOPE-AND-GOALS.md)
   * `EVRA-DOC-004`: [03-SOURCE-INPUT-REGISTER.md](./03-SOURCE-INPUT-REGISTER.md)
   * `EVRA-DOC-005`: [04-ARCHITECTURE-BASELINE.md](./04-ARCHITECTURE-BASELINE.md)
   * `EVRA-DOC-006`: [05-ASSUMPTIONS-AND-CONSTRAINTS.md](./05-ASSUMPTIONS-AND-CONSTRAINTS.md)
   * `EVRA-DOC-007`: [06-GLOSSARY.md](./06-GLOSSARY.md)
   * `EVRA-DOC-008`: [07-DOCUMENTATION-GOVERNANCE.md](./07-DOCUMENTATION-GOVERNANCE.md)
   * `EVRA-DOC-009`: [08-PROJECT-BOUNDARIES.md](./08-PROJECT-BOUNDARIES.md)
   * `EVRA-DOC-010`: [PHASE-00-COMPLETION-REPORT.md](./PHASE-00-COMPLETION-REPORT.md)
   * `EVRA-DOC-011`: [PHASE-00-REVIEW-REPORT.md](./PHASE-00-REVIEW-REPORT.md)
   * `EVRA-DOC-012`: [PHASE-00.2-SOURCE-RECONCILIATION-REPORT.md](./PHASE-00.2-SOURCE-RECONCILIATION-REPORT.md)
   * `EVRA-DOC-013`: [50-CATEGORY-TAXONOMY-VALIDATION.md](./50-CATEGORY-TAXONOMY-VALIDATION.md)

---

## 3. Mandatory Document Metadata

Every controlled Markdown document must begin with a title (`# ...`) followed immediately by a metadata table containing all nine mandatory fields:

| Field | Requirement | Format / Allowed Values |
|---|---|---|
| **Document ID** | Unique immutable identifier | `EVRA-DOC-NNN` |
| **Title** | Concise descriptive document title | Plain English title matching `#` heading |
| **Version** | Semantic document version | `MAJOR.MINOR.PATCH` (e.g., `1.0.0`, `1.1.0`) |
| **Status** | Current lifecycle state | `DRAFT`, `IN_REVIEW`, `APPROVED`, `DEPRECATED`, `SUPERSEDED` |
| **Created Date** | Initial creation date | `YYYY-MM-DD` |
| **Updated Date** | Last meaningful revision date | `YYYY-MM-DD` |
| **Purpose** | Single-sentence summary of why the document exists | Clear, unambiguous statement |
| **Scope** | Explicit boundaries of what the document covers | Topics, layers, or phases covered |
| **Related Documents** | Relative Markdown links to authoritative peer/parent docs | `[Filename](./Filename.md)` |

---

## 4. Semantic Versioning for Documents

Documents use `MAJOR.MINOR.PATCH` semantic versioning:

| Increment | Trigger | Examples |
|---|---|---|
| **MAJOR** (`X.0.0`) | Breaking architectural or governance change, scope redefinition, or replacement of previously approved contracts | Changing approved monorepo tooling or platform stack |
| **MINOR** (`0.X.0`) | Backward-compatible additions or substantive review corrections: new sections, refined architecture classifications, newly resolved open questions, new glossary terms | Phase 00.1 review refinements (`1.0.0` -> `1.1.0`) |
| **PATCH** (`0.0.X`) | Minor clarifications, typo fixes, formatting updates, or broken-link corrections that do not alter meaning | Fixing a typo or relative link |

Initial baseline creation uses version `1.0.0` with status `IN_REVIEW` (or `DRAFT` while incomplete). Any revised document must increment `Version`, update `Updated Date`, and remain `IN_REVIEW` until maintainer approval.

---

## 5. Document Lifecycle & Status Definitions

| Status | Meaning | Transition Authority |
|---|---|---|
| `DRAFT` | Work in progress; incomplete or awaiting internal cross-review | Author / AI agent |
| `IN_REVIEW` | Complete for the target phase/revision and submitted for maintainer review; **not yet approved** | Author / AI agent |
| `APPROVED` | Reviewed and explicitly accepted by the project maintainer as authoritative baseline | **Maintainer only (MANUAL approval)** |
| `DEPRECATED` | No longer recommended for new work; retained for historical auditability | Maintainer |
| `SUPERSEDED` | Replaced by a newer document or ADR (must link to replacement ID) | Maintainer |

```mermaid
stateDiagram-v2
    [*] --> DRAFT: Create document
    DRAFT --> IN_REVIEW: Cross-review complete
    IN_REVIEW --> DRAFT: Changes requested
    IN_REVIEW --> APPROVED: Explicit maintainer approval
    APPROVED --> IN_REVIEW: Revision proposed
    APPROVED --> DEPRECATED: Retired without replacement
    APPROVED --> SUPERSEDED: Replaced by newer doc or ADR
```

**Critical Governance Rule:** Neither an author nor an AI agent may self-promote a document or phase to `APPROVED`. Downstream phases cannot begin until the prerequisite phase receives explicit `MANUAL` maintainer approval.

---

## 6. Writing and Structural Standards

1. **Language:** Write in clear, precise technical English.
2. **Terminology:** Use terms strictly as defined in [06-GLOSSARY.md](./06-GLOSSARY.md). Do not invent synonyms for defined architectural concepts.
3. **Truthfulness & Evidence:**
   * Distinguish clearly between `APPROVED`, `PROPOSED`, `UNVERIFIED`, `DEFERRED`, `CONFLICT`, and `MISSING` items, and record independent `PROJECT_AVAILABILITY`, `AGENT_AVAILABILITY`, and `INSPECTION_STATUS` (`INSPECTED`, `PARTIALLY_INSPECTED`, `NOT_INSPECTED`, `DEFERRED`) per [03-SOURCE-INPUT-REGISTER.md](./03-SOURCE-INPUT-REGISTER.md). A source present in project attachments but inaccessible to the coding agent must be requested for transfer rather than reported as un-supplied or inspected.
   * Never describe planned or proposed capabilities as already implemented.
   * Never fabricate quotes, file contents, test outputs, or inspection results.
4. **No Duplication (Single Source of Truth):**
   * Do not copy deep architectural explanations across multiple documents.
   * Authoritative content lives in one primary document; other documents summarize briefly and link to the authoritative document using relative Markdown links.
5. **Formatting Conventions:**
   * Use consistent Markdown heading hierarchy (`#` for document title, `##` for top-level sections, `###` for subsections).
   * Use Markdown tables for structured comparisons, inventories, and registers.
   * Use valid Mermaid fenced blocks (`mermaid`) for architecture, dependency, and state diagrams; quote node labels containing parentheses or special characters and avoid raw HTML tags.
   * Use TypeScript code blocks when illustrating future API concepts (only in architecture/specification phases; never create actual `.ts` implementation files during documentation phases).
   * Use relative links (`./...` or `../...`) for all repository documents so links work offline and across Git branches.

---

## 7. End-to-End Traceability Rules

EVRA UI documentation enforces forward and backward traceability across phases:

```mermaid
flowchart LR
    SRC["Source Inputs (SRC-xxx)"] --> REQ["Requirements (EVRA-REQ-xxx)"]
    REQ --> ADR["Architecture & ADRs (EVRA-ADR-xxx)"]
    ADR --> COMP["Component Specs (EVRA-COMP-xxx)"]
    COMP --> TASK["Engineering Tasks (EVRA-TASK-xxx)"]
    TASK --> IMPL["Implementation Code"]
    IMPL --> TEST["Verification & Tests"]
    TEST --> REL["Release"]
```

Mandatory traceability requirements per artifact type:
1. **Source Traceability (`SRC-xxx`):** Every architectural decision, requirement, and taxonomy claim must cite its `SRC-xxx` origin and inspection status (`INSPECTED` vs. `UNAVAILABLE`) in [03-SOURCE-INPUT-REGISTER.md](./03-SOURCE-INPUT-REGISTER.md).
2. **Requirement Traceability (`EVRA-REQ-xxx`, Phase 01+):** Every requirement must trace upward to at least one `SRC-xxx` or approved scope goal and downward to architecture (`EVRA-ADR-xxx` / `EVRA-DOC-xxx`) and verification criteria. Do not invent requirements during Phase 00.
3. **ADR Traceability (`EVRA-ADR-xxx`, Phase 02+):** Every significant architectural choice or change to an `APPROVED` baseline decision must cite impacted requirements/sources, evaluate alternatives, and record consequences and affected components/packages.
4. **Component Specification Traceability (`EVRA-COMP-xxx`, Phase 04+):** Every component specification must trace to its Phase 03 catalogue category, architectural classification (`STYLED_ONLY`, `STYLED_WITH_BASIC_BEHAVIOR`, or `HEADLESS_AND_STYLED`), applicable requirements, and platform differences.
5. **Task Traceability (`EVRA-TASK-xxx`, Phase 05–07+):** Every engineering task must link to the upstream specification (`EVRA-COMP-xxx` / `EVRA-ADR-xxx` / `EVRA-DOC-xxx`), declare expected files, define measurable acceptance criteria, and list independent verification commands following FlowPilot's task schema.

---

## 8. Change, Review, Deprecation, and Phase Completion Rules

### 8.1 Proposing a Change
1. Work on a dedicated documentation or feature branch (currently `dev/create-document` for Phase 00).
2. Identify impacted `EVRA-DOC-xxx` and `EVRA-ADR-xxx` artifacts.
3. Update content, increment `Version` per Section 4, update `Updated Date`, and set `Status` to `IN_REVIEW`.
4. If altering a previously `APPROVED` architectural baseline decision, author an ADR explaining: decision, necessity, problem solved, alternatives, rejection rationale, advantages, disadvantages, future consequences, and affected areas.

### 8.2 Reviewing and Approving
1. Execute independent documentation validation checks (see Section 9.2).
2. Produce a phase completion or review report summarizing actual verified evidence.
3. Submit to the maintainer for `MANUAL` approval. Only upon explicit maintainer approval may `Status` change to `APPROVED`.

### 8.3 Deprecating or Superseding
1. Mark the older document's `Status` as `DEPRECATED` or `SUPERSEDED`.
2. Add a prominent notice at the top of the document linking to the successor `EVRA-DOC-xxx` or `EVRA-ADR-xxx`.
3. Update cross-references in active documents to point to the successor.

### 8.4 Phase Completion Requirements
A phase may transition to `READY_FOR_REVIEW` only when:
1. All required phase deliverables exist, carry unique IDs, and have complete metadata.
2. All cross-document references, scope statements, and glossary terms are reconciled with zero known contradictions.
3. Missing or unavailable inputs are explicitly disclosed without fabrication.
4. All phase-boundary restrictions (such as Phase 00's strict no-code rule) are verified clean.
5. A completion/review report records reproducible validation commands and exact outcomes.
6. Explicit maintainer approval is requested (`MANUAL` gate) before any work starts on the next phase.

---

## 9. FlowPilot Alignment & Independent Verification Requirements

### 9.1 FlowPilot Execution Rules
1. Tasks execute sequentially; unfinished prerequisites block downstream phases.
2. Critical phase gates require `MANUAL` maintainer approval.
3. FlowPilot-specific configuration for EVRA UI (when created in later planning/process phases) must reside inside the `evra-ui` workspace and must never modify FlowPilot's own Java/Maven workspace (`D:\learning\flowpilot`).
4. During **Phase 00**, implementation files (`package.json`, `pnpm-workspace.yaml`, `turbo.json`, `tsconfig.json`, `.ts`, `.tsx`, `.js`, `.css`, scripts, or code registries) are strictly prohibited.

### 9.2 Independent Verification Requirements
1. No task, correction pass, or phase may be reported complete solely on author or AI assertion.
2. Every validation check (branch/commit inspection, metadata completeness, unique IDs, relative link resolution, Mermaid fence/syntax hygiene, reserved-directory emptiness, and no-code enforcement) must be executed via reproducible commands after the final edit.
3. Any check that could not be executed must be reported transparently as `NOT_VERIFIED` rather than assumed passing.
