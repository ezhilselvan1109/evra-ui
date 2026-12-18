# EVRA UI — Figma Design Phase Plan and Sequential Task Roadmap

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-630` |
| **Title** | EVRA UI — Figma Design Phase Plan and Sequential Task Roadmap |
| **Version** | `0.2.0` |
| **Status** | `IN_REVIEW` *(Updated under `DEC-FP-006` for Figma-Free Local Visual UI/UX Workbench execution)* |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-18` |
| **Owner** | Principal Design Systems Architect / FLOWPILOT Task Planner |
| **Reviewer** | Project Maintainer |
| **Purpose** | Define the staged UI/UX design programme and task-level roadmap (`TASK-1000`–`1026`) for all 155 canonical EVRA UI components using a Figma-free Local Visual UI/UX Workbench (SVG artboards, interactive HTML/CSS/JS showcase & prototypes, browser-rendered PNGs), Antigravity CLI, and external FLOWPILOT orchestration. |
| **Scope** | Design-only activity on `dev/figma-design`; all EVRA tasks, generated assets, evidence and project configuration remain in the EVRA UI repository. FLOWPILOT is an external executable. |
| **Related Documents** | [Feasibility Analysis](./00-EVRA-FIGMA-ANTIGRAVITY-ANALYSIS.md), [Project Brief](./01-EVRA-UI-PROJECT-BRIEF.md), [Existing Execution Plan](./02-EVRA-FLOWPILOT-EXECUTION-PLAN.md), [Phase 05 Governance](../05-foundation/00-PHASE-05-DESIGN-FOUNDATION-GOVERNANCE.md), [Runtime Gates](../05-foundation/14-RUNTIME-VERIFICATION-GATE-REGISTER.md) |

| `0.1.0` | `2026-12-17` | Principal Design Systems Architect | Authored initial Figma Free roadmap (`EVRA-DOC-630`). | `DRAFT` |
| `0.2.0` | `2026-12-18` | Principal Design Systems Architect *(DEC-FP-006)* | Transitioned roadmap execution (`TASK-1002`–`1026`) from manual Figma Free GUI to Figma-Free Local Visual UI/UX Workbench (`SVG` artboards, interactive `HTML/CSS/JS` showcase & prototypes, `W3C` token JSON, browser-rendered `PNG` proofs) while preserving `TASK-1000`–`1026` IDs, `155` canonical components, `8` Pilots, and `M05.9 = NOT AUTHORIZED`. | `IN_REVIEW` |

## 1. Executive Summary

This document defines the staged UI/UX design execution programme for EVRA UI under **`DEC-FP-006`** (Figma-Free Local Visual UI/UX Design Workbench). Approved engineering and visual specifications remain the authoritative design inputs; the local SVG/HTML Visual Workbench serves as the visual design source of truth (with all generated SVG and token artifacts remaining clean and importable into Figma optionally in the future).

The programme covers 155 canonical components across eight domains. Work is split into 27 bounded tasks (`TASK-1000`–`1026`) with a strict sequential DAG, automated SVG/HTML/JSON asset generation and verification, browser-rendered PNG visual evidence capture, and mandatory Maintainer review checkpoints before advancing gates.

Figma Free GUI usage, Figma MCP, and live Figma account quotas are not required (`GAP-DES-009` superseded under `DEC-FP-006`). Runtime `M05.9` package code remains strictly `NOT AUTHORIZED`.

## 2. Repository and Tool Boundaries

- EVRA UI repository: `ezhilselvan1109/evra-ui`, branch `dev/figma-design`.
- External orchestrator: `ezhilselvan1109/flowpilot`, branch `dev`; invoke its CLI with EVRA UI as the workspace.
- FLOWPILOT repository configuration, Java code, workflows and tasks must not be changed for this project.
- EVRA tasks, project-specific configuration, generated SVG/JSON/CSV assets, evidence and reports belong inside EVRA UI.
- Do not use Figma MCP or the experimental Antigravity IDE UI adapter.
- Prefer the verified Antigravity CLI adapter; live inference depends on the locally authenticated `agy` environment.

## 3. Immutable Design Baseline

- 155 canonical components: `EVRA-COMP-001`–`EVRA-COMP-155`.
- Domains: Foundation 18; Forms 34; Navigation 11; Data Display 24; Feedback 14; Advanced Layout 13; Specialized 18; Infrastructure 23.
- Platform classifications: 136 shared-contract Web/Native, 15 Web-primary/Native-adapted, four Web-only.
- Preserve approved component architecture classifications and Phase 05 design decisions.
- Phase 05 documentation governance is closed. Runtime gates `M057-RUN-01`–`04` remain `NOT_TESTED`.
- M05.9 remains `NOT AUTHORIZED`; this plan grants no runtime implementation authority.
- Frozen Phase 03 inventory remains immutable.

## 4. Design Principles

1. Engineering specifications govern component structure, behaviour, accessibility and platform contract.
2. Approved Phase 05 values govern visual design.
3. Visual UI/UX boards (SVG artboards, Light/Dark interactive HTML showcase previews, variants, tokens, and prototype flows) are authored cleanly inside the `docs/06-figma-design/` local workbench and reviewed by the Maintainer in Chrome.
4. Generated SVGs remain optional Figma-importable references, while interactive HTML/CSS/JS showcase artboards + browser-rendered PNGs provide full live visual and state fidelity locally.
5. All 155 canonical IDs receive exactly one design disposition.
6. Non-visual infrastructure items may receive justified `NOT_APPLICABLE` or architectural schematic frames; do not fabricate UI.
7. Only the Maintainer can approve.
8. Static visual workbench inspection (HTML/SVG/PNG) is not browser production runtime, React Native, TypeScript, or assistive-tech runtime verification (`M057-RUN-01`–`04 = NOT_TESTED`).

## 5. Visual Design Workbench Structure (Logical Sections `00`–`14`)

Under `DEC-FP-006`, the `15` logical design sections (`00`–`14`) are structured as browsable sections inside the local Visual UI/UX Showcase (`docs/06-figma-design/showcase/`), paired with modular SVG artboards (`docs/06-figma-design/assets/`) and clickable prototypes (`docs/06-figma-design/prototypes/`): `00 Cover & Governance`, `01 Foundations`, `02 Semantic Variables`, `03 Core Components` (Pilot + Foundation), `04 Forms & Navigation`, `05 Data Display`, `06 Feedback & Overlays`, `07 Advanced Layout`, `08 Specialized`, `09 Infrastructure`, `10 Web Adaptations`, `11 React Native Adaptations`, `12 Patterns & Templates`, `13 Prototypes`, and `14 Design QA & Evidence`. Optional future `.fig` import remains compatible via generated SVG + JSON assets.

## 6. Phase Roadmap

| Stage | Tasks | Focus | Gate |
|---|---|---|---|
| D00 — Intake/governance | TASK-1000–1002 | Sources, naming, local workbench capability audit | Maintainer review |
| D01 — Foundations | TASK-1003–1005 | Approved foundations, SVG/JSON/HTML studio, PNG proofs | Foundation sign-off |
| D02 — Pilot | TASK-1006–1008 | Eight pilot visual UI/UX boards & convention lock | Pilot sign-off |
| D03 — Component domains | TASK-1009–1017 | All 155 components (SVG + HTML + PNG evidence) | Coverage sign-off |
| D04 — Platform adaptations | TASK-1018–1019 | Web and React Native visual adaptations | Platform QA |
| D05 — Patterns/prototypes | TASK-1020–1021 | Application patterns & clickable UX prototypes | Prototype review |
| D06 — QA/closure | TASK-1022–1026 | Audit, evidence, reconciliation, Maintainer approval | Maintainer decision |

## 7. FLOWPILOT Compatibility

FLOWPILOT v1.0.1 accepts task IDs matching `TASK-\\d{3,4}`. Use `TASK-1000`–`TASK-1026`, not `D00` or `TASK-EVRA-*`. Use `PHASE-00` through `PHASE-06`, standard task frontmatter and sections from `.flowpilot/templates/task-template.md`. Every task must provide explicit `# Technical Requirements` to avoid generic Java/Maven fallback prose.

The sequential workflow enforces one task at a time, DAG validation, independent verification and intervention after exhausted retries. EVRA-specific configuration, scripts and task files are proposed deliverables; they are not yet initialized.

## 8. Sequential Dependency Graph

```mermaid
flowchart TD
  A[TASK-1000 Source baseline] --> B[TASK-1001 Governance]
  B --> C[TASK-1002 Figma Free audit]
  C --> D[TASK-1003 Foundation specification]
  D --> E[TASK-1004 Generate reference assets]
  E --> F[TASK-1005 Manual Figma foundations]
  F --> G[TASK-1006 Pilot specifications]
  G --> H[TASK-1007 Manual pilot construction]
  H --> I[TASK-1008 Pilot QA and approval]
  I --> J[TASK-1009 Foundation domain]
  J --> K[TASK-1010 Forms]
  K --> L[TASK-1011 Navigation]
  L --> M[TASK-1012 Data Display]
  M --> N[TASK-1013 Feedback]
  N --> O[TASK-1014 Advanced Layout]
  O --> P[TASK-1015 Specialized]
  P --> Q[TASK-1016 Infrastructure]
  Q --> R[TASK-1017 155-component audit]
  R --> S[TASK-1018 Web adaptations]
  S --> T[TASK-1019 React Native adaptations]
  T --> U[TASK-1020 Patterns]
  U --> V[TASK-1021 Prototypes]
  V --> W[TASK-1022 Accessibility and consistency QA]
  W --> X[TASK-1023 Evidence verification]
  X --> Y[TASK-1024 Documentation reconciliation]
  Y --> Z[TASK-1025 Maintainer approval]
  Z --> AA[TASK-1026 Design closure]
```

## 9. Task Register

| Task ID | Phase | Title | Dependencies | Mode | Priority |
|---|---|---|---|---|---|
| `TASK-1000` | `PHASE-00` | Design phase intake and source baseline | None | `MANUAL` | `HIGH` |
| `TASK-1001` | `PHASE-00` | Design governance, naming, and evidence contract | `TASK-1000` | `MANUAL` | `CRITICAL` |
| `TASK-1002` | `PHASE-00` | Figma Free account and workspace capability audit | `TASK-1001` | `MANUAL` | `HIGH` |
| `TASK-1003` | `PHASE-01` | Design foundation specification and source reconciliation | `TASK-1002` | `MANUAL` | `CRITICAL` |
| `TASK-1004` | `PHASE-01` | Generate foundation reference assets | `TASK-1003` | `AUTOMATIC` | `HIGH` |
| `TASK-1005` | `PHASE-01` | Manual Figma foundations construction and evidence | `TASK-1004` | `MANUAL` | `CRITICAL` |
| `TASK-1006` | `PHASE-02` | Pilot component design specifications | `TASK-1005` | `AUTOMATIC` | `HIGH` |
| `TASK-1007` | `PHASE-02` | Pilot Figma native component construction | `TASK-1006` | `MANUAL` | `CRITICAL` |
| `TASK-1008` | `PHASE-02` | Pilot design QA and reusable conventions lock | `TASK-1007` | `MANUAL` | `CRITICAL` |
| `TASK-1009` | `PHASE-03` | Foundation domain design (18 components) | `TASK-1008` | `HYBRID` | `HIGH` |
| `TASK-1010` | `PHASE-03` | Forms domain design (34 components) | `TASK-1009` | `HYBRID` | `HIGH` |
| `TASK-1011` | `PHASE-03` | Navigation domain design (11 components) | `TASK-1010` | `HYBRID` | `HIGH` |
| `TASK-1012` | `PHASE-03` | Data Display domain design (24 components) | `TASK-1011` | `HYBRID` | `HIGH` |
| `TASK-1013` | `PHASE-03` | Feedback domain design (14 components) | `TASK-1012` | `HYBRID` | `HIGH` |
| `TASK-1014` | `PHASE-03` | Advanced Layout domain design (13 components) | `TASK-1013` | `HYBRID` | `HIGH` |
| `TASK-1015` | `PHASE-03` | Specialized domain design (18 components) | `TASK-1014` | `HYBRID` | `HIGH` |
| `TASK-1016` | `PHASE-03` | Infrastructure domain design (23 components) | `TASK-1015` | `HYBRID` | `HIGH` |
| `TASK-1017` | `PHASE-03` | 155-component completeness and cross-domain audit | `TASK-1016` | `MANUAL` | `CRITICAL` |
| `TASK-1018` | `PHASE-04` | Web platform adaptations | `TASK-1017` | `HYBRID` | `HIGH` |
| `TASK-1019` | `PHASE-04` | React Native platform adaptations | `TASK-1018` | `HYBRID` | `HIGH` |
| `TASK-1020` | `PHASE-05` | Application patterns and composition templates | `TASK-1019` | `HYBRID` | `MEDIUM` |
| `TASK-1021` | `PHASE-05` | Interactive prototype flows | `TASK-1020` | `MANUAL` | `HIGH` |
| `TASK-1022` | `PHASE-06` | Accessibility and visual consistency audit | `TASK-1021` | `MANUAL` | `CRITICAL` |
| `TASK-1023` | `PHASE-06` | Figma evidence and design artifact audit | `TASK-1022` | `AUTOMATIC` | `HIGH` |
| `TASK-1024` | `PHASE-06` | Final design documentation reconciliation | `TASK-1023` | `MANUAL` | `HIGH` |
| `TASK-1025` | `PHASE-06` | Maintainer design review and approval gate | `TASK-1024` | `MANUAL` | `CRITICAL` |
| `TASK-1026` | `PHASE-06` | Design phase closure and implementation handover boundary | `TASK-1025` | `MANUAL` | `CRITICAL` |

### TASK-1000 — Design phase intake and source baseline

- **Phase:** `PHASE-00`
- **Dependencies:** None
- **Execution mode:** `MANUAL`
- **Priority:** `HIGH`
- **Objective:** Establish the exact approved input baseline for the Figma design phase.
- **Instructions:** Inspect EVRA-DOC-627 through EVRA-DOC-629, approved Phase 05 foundation and mapping documents, frozen 155-component inventory, and component specifications v0.3.0. Record source SHA, IDs, versions, statuses, and gaps. Do not edit approved sources.
- **Expected artifacts:**
  - `docs/06-figma-design/03-DESIGN-SOURCE-INVENTORY.md`
  - `docs/06-figma-design/04-DESIGN-GAP-REGISTER.md`
- **Acceptance criteria:** All sources identified; 155 unique component IDs and eight domains reconciled; frozen baseline and M05.9 boundary recorded; gaps explicit.
- **Verification command:** `python scripts/verify_figma_plan.py --source-inventory docs/06-figma-design/03-DESIGN-SOURCE-INVENTORY.md`
- **Failure conditions:** Missing/conflicting approved source or inventory mismatch.
- **Completion requirements:** Source inventory and gap register exist and independently pass.
- **Next task:** TASK-1001

### TASK-1001 — Design governance, naming, and evidence contract

- **Phase:** `PHASE-00`
- **Dependencies:** `TASK-1000`
- **Execution mode:** `MANUAL`
- **Priority:** `CRITICAL`
- **Objective:** Define governance and naming rules for the EVRA UI Figma project.
- **Instructions:** Define Figma file/page/frame/component naming, canonical IDs, variable naming, variant/property conventions, evidence naming, state coverage, versioning, review statuses and human checkpoints. Preserve existing decisions; new choices stay PROPOSED.
- **Expected artifacts:**
  - `docs/06-figma-design/05-FIGMA-DESIGN-GOVERNANCE.md`
  - `docs/06-figma-design/templates/FIGMA-COMPONENT-EVIDENCE-TEMPLATE.md`
- **Acceptance criteria:** Naming unambiguous; IDs unchanged; lifecycle states and evidence template defined.
- **Verification command:** `python scripts/verify_figma_plan.py --governance docs/06-figma-design/05-FIGMA-DESIGN-GOVERNANCE.md`
- **Failure conditions:** Governance conflicts with approved specifications or approval authority unclear.
- **Completion requirements:** Maintainer reviews governance and evidence template.
- **Next task:** TASK-1002

### TASK-1002 — Local visual UI/UX workbench capability and rendering audit *(legacy audit path preserved)*

- **Phase:** `PHASE-00`
- **Dependencies:** `TASK-1001`
- **Execution mode:** `MANUAL`
- **Priority:** `HIGH`
- **Objective:** Empirically audit the local browser/SVG/PNG rendering environment and lock the Figma-free Light/Dark visual workbench topology (`DEC-FP-006`).
- **Instructions:** Inspect local HTML/CSS/SVG rendering (Chromium/Edge/Python) and valid PNG screenshot export workflow; document Light/Dark theme switcher & Web/Native frame workspace topology (`showcase/`, `assets/`, `prototypes/`, `evidence/`) into `06-FIGMA-FREE-CAPABILITY-AUDIT.md` (preserving filename for validator continuity). Record notes/screenshots; zero Figma SaaS account limits required.
- **Expected artifacts:**
  - `docs/06-figma-design/06-FIGMA-FREE-CAPABILITY-AUDIT.md`
  - `docs/06-figma-design/evidence/figma-free-capability-audit/README.md`
- **Acceptance criteria:** Observed local rendering/export capabilities recorded; Light/Dark & Web/Native workbench topology locked; zero Figma SaaS dependencies assumed.
- **Verification command:** `python scripts/verify_figma_plan.py --check-audit`
- **Failure conditions:** Local rendering/PNG capture blocker unresolved or missing audit evidence.
- **Completion requirements:** Maintainer confirms local workbench audit and visual studio structure.
- **Next task:** TASK-1003

### TASK-1003 — Design foundation specification and source reconciliation

- **Phase:** `PHASE-01`
- **Dependencies:** `TASK-1002`
- **Execution mode:** `MANUAL`
- **Priority:** `CRITICAL`
- **Objective:** Translate approved Phase 05 foundations into visual workbench construction instructions.
- **Instructions:** Extract approved primitives, Light/Dark semantic roles, typography, spacing, geometry, elevation, motion, focus and accessibility rules. Reconcile M05.6 mapping. Do not invent values or promote Layer 3 proposals.
- **Expected artifacts:**
  - `docs/06-figma-design/foundations/01-DESIGN-FOUNDATION-SPECIFICATION.md`
  - `docs/06-figma-design/foundations/02-DESIGN-FOUNDATION-TRACEABILITY.csv`
- **Acceptance criteria:** All values trace to approved sources; unresolved items remain flagged; semantic and component token layers distinct.
- **Verification command:** `python scripts/verify_foundation_spec.py`
- **Failure conditions:** Untraceable or conflicting visual values.
- **Completion requirements:** Maintainer approves foundation construction specification.
- **Next task:** TASK-1004

### TASK-1004 — Generate foundation reference assets and interactive showcase

- **Phase:** `PHASE-01`
- **Dependencies:** `TASK-1003`
- **Execution mode:** `AUTOMATIC`
- **Priority:** `HIGH`
- **Objective:** Generate SVG foundation artboards, W3C token JSON, interactive HTML Foundations Showcase, and QA manifest.
- **Instructions:** Generate repository-side SVG swatches, typography specimens, spacing/geometry/elevation/focus/chart diagrams, W3C token JSON, CSV traceability, and interactive `showcase/foundations.html` preview from approved values. No runtime `packages/` source files (`M05.9` remains `NOT AUTHORIZED`).
- **Expected artifacts:**
  - `docs/06-figma-design/assets/foundations/README.md`
  - `docs/06-figma-design/foundations/03-FOUNDATION-ASSET-MANIFEST.json`
- **Acceptance criteria:** SVG parses; colours match approved palette; JSON matches semantic keys; manifest indexes all assets.
- **Verification command:** `python scripts/verify_assets.py --manifest docs/06-figma-design/foundations/03-FOUNDATION-ASSET-MANIFEST.json`
- **Failure conditions:** Asset differs from approved source or unsafe SVG feature found.
- **Completion requirements:** Deterministic asset QA passes.
- **Next task:** TASK-1005

### TASK-1005 — Foundation visual review boards and PNG evidence capture

- **Phase:** `PHASE-01`
- **Dependencies:** `TASK-1004`
- **Execution mode:** `MANUAL`
- **Priority:** `CRITICAL`
- **Objective:** Finalize and visually inspect the interactive Light/Dark Foundations boards and capture rendered PNG proofs.
- **Instructions:** Verify interactive `showcase/` Light/Dark foundation pages and SVG artboards in browser, render compressed Light/Dark PNG proofs into `evidence/foundations/`, and complete `FOUNDATIONS-REVIEW.md`.
- **Expected artifacts:**
  - `docs/06-figma-design/evidence/foundations/FOUNDATIONS-REVIEW.md`
- **Acceptance criteria:** Evidence shows valid browser-rendered Light/Dark PNGs, interactive showcase routes, and 100% Phase 05 token parity.
- **Verification command:** `python scripts/verify_figma_evidence.py --phase foundations`
- **Failure conditions:** Visual defect, token mismatch, or missing rendered PNG proof.
- **Completion requirements:** Maintainer visually reviews foundation studio boards and approves `FOUNDATIONS-REVIEW.md`.
- **Next task:** TASK-1006

### TASK-1006 — Pilot component design specifications

- **Phase:** `PHASE-02`
- **Dependencies:** `TASK-1005`
- **Execution mode:** `AUTOMATIC`
- **Priority:** `HIGH`
- **Objective:** Prepare Figma build specifications for eight canonical pilot components.
- **Instructions:** Generate individual build specs for Box 001, Button 011, Input 025, Select 039, Table 077, Dialog 096, Calendar 115 and Portal 137. Include anatomy, properties, variants, sizes, states, themes, responsiveness, platform differences, accessibility and traceability. Do not invent APIs.
- **Expected artifacts:**
  - `docs/06-figma-design/components/pilot/`
  - `docs/06-figma-design/evidence/pilot/README.md`
- **Acceptance criteria:** Eight specs match M2.3-D contracts and introduce no unapproved API.
- **Verification command:** `python scripts/verify_component_design_specs.py --group pilot`
- **Failure conditions:** Missing engineering traceability or novel unapproved API.
- **Completion requirements:** All eight build specs pass review.
- **Next task:** TASK-1007

### TASK-1007 — Pilot visual UI/UX boards and interactive showcase

- **Phase:** `PHASE-02`
- **Dependencies:** `TASK-1006`
- **Execution mode:** `MANUAL`
- **Priority:** `CRITICAL`
- **Objective:** Construct full visual SVG artboards, interactive Light/Dark HTML showcase previews, and PNG proofs for the eight pilot components.
- **Instructions:** Build Box, Button, Input, Select, Table, Dialog, Calendar and Portal SVG artboards + interactive showcase states (`Default`, `Hover`, `FocusVisible`, `Active`, `Disabled`, `Error`, `Loading`, `Selected`) across Light/Dark and Web/Native, render PNG proofs, and record `PILOT-COMPONENT-REVIEW.md`.
- **Expected artifacts:**
  - `docs/06-figma-design/evidence/pilot/PILOT-COMPONENT-REVIEW.md`
- **Acceptance criteria:** Eight complete visual pilot components exist locally; IDs, states, variants, interactive previews, and rendered PNGs evidenced.
- **Verification command:** `python scripts/verify_figma_evidence.py --phase pilot`
- **Failure conditions:** Placeholder artboard without states/tokens or critical states missing.
- **Completion requirements:** Maintainer signs off pilot design language and reusable workbench conventions.
- **Next task:** TASK-1008

### TASK-1008 — Pilot design QA and reusable conventions lock

- **Phase:** `PHASE-02`
- **Dependencies:** `TASK-1007`
- **Execution mode:** `MANUAL`
- **Priority:** `CRITICAL`
- **Objective:** Audit pilot designs and lock reusable visual construction conventions.
- **Instructions:** Review eight components for consistency, accessibility, semantic variables, platform accuracy, naming, Auto Layout and variant structure. Record defects and approved conventions.
- **Expected artifacts:**
  - `docs/06-figma-design/qa/01-PILOT-DESIGN-QA-REPORT.md`
  - `docs/06-figma-design/05-FIGMA-DESIGN-GOVERNANCE.md`
- **Acceptance criteria:** Every pilot has QA status; blocking defects closed; conventions have Maintainer decision.
- **Verification command:** `python scripts/verify_figma_plan.py --pilot-qa docs/06-figma-design/qa/01-PILOT-DESIGN-QA-REPORT.md`
- **Failure conditions:** Critical accessibility/spec mismatch unresolved.
- **Completion requirements:** Maintainer approves pilot before scaling.
- **Next task:** TASK-1009

### TASK-1009 — Foundation domain design (18 components)

- **Phase:** `PHASE-03`
- **Dependencies:** `TASK-1008`
- **Execution mode:** `HYBRID`
- **Priority:** `HIGH`
- **Objective:** Design the 18 Foundation domain components.
- **Instructions:** Use canonical IDs EVRA-COMP-001–018 and v0.3.0 specifications. Generate build sheets/references; manually build native Figma components and evidence; execute one bounded component group at a time.
- **Expected artifacts:**
  - `docs/06-figma-design/components/01-foundation/`
  - `docs/06-figma-design/evidence/01-foundation/`
- **Acceptance criteria:** 18 unique IDs represented; specs linked; required states/themes and platform differences evidenced.
- **Verification command:** `python scripts/verify_component_domain.py --domain 01-foundation --expected-count 18`
- **Failure conditions:** ID duplicate/omission or specification mismatch.
- **Completion requirements:** Domain tracker, QA and evidence accepted.
- **Next task:** TASK-1010

### TASK-1010 — Forms domain design (34 components)

- **Phase:** `PHASE-03`
- **Dependencies:** `TASK-1009`
- **Execution mode:** `HYBRID`
- **Priority:** `HIGH`
- **Objective:** Design the 34 Forms domain components.
- **Instructions:** Use EVRA-COMP-019–052. Generate build specs in focused sub-batches; manually construct native components and variants; record evidence; do not change APIs.
- **Expected artifacts:**
  - `docs/06-figma-design/components/02-forms/`
  - `docs/06-figma-design/evidence/02-forms/`
- **Acceptance criteria:** 34 unique IDs accounted; required validation, focus, invalid, disabled and interaction states covered.
- **Verification command:** `python scripts/verify_component_domain.py --domain 02-forms --expected-count 34`
- **Failure conditions:** Missing states or API/token/accessibility mismatch.
- **Completion requirements:** Forms QA accepted.
- **Next task:** TASK-1011

### TASK-1011 — Navigation domain design (11 components)

- **Phase:** `PHASE-03`
- **Dependencies:** `TASK-1010`
- **Execution mode:** `HYBRID`
- **Priority:** `HIGH`
- **Objective:** Design the 11 Navigation domain components.
- **Instructions:** Use EVRA-COMP-053–063. Generate build sheets, construct components, document responsive and keyboard/focus behaviour, capture evidence.
- **Expected artifacts:**
  - `docs/06-figma-design/components/03-navigation/`
  - `docs/06-figma-design/evidence/03-navigation/`
- **Acceptance criteria:** 11 IDs accounted; focus, selected, expanded/collapsed and responsive states covered where specified.
- **Verification command:** `python scripts/verify_component_domain.py --domain 03-navigation --expected-count 11`
- **Failure conditions:** Keyboard/responsive behaviour contradicts specs.
- **Completion requirements:** Navigation QA accepted.
- **Next task:** TASK-1012

### TASK-1012 — Data Display domain design (24 components)

- **Phase:** `PHASE-03`
- **Dependencies:** `TASK-1011`
- **Execution mode:** `HYBRID`
- **Priority:** `HIGH`
- **Objective:** Design the 24 Data Display domain components.
- **Instructions:** Use EVRA-COMP-064–087. Generate specs and references; create native Figma components; include density, empty/loading/error states and responsive behaviour where specified.
- **Expected artifacts:**
  - `docs/06-figma-design/components/04-data-display/`
  - `docs/06-figma-design/evidence/04-data-display/`
- **Acceptance criteria:** 24 IDs represented; data states, density, truncation and accessibility content covered as required.
- **Verification command:** `python scripts/verify_component_domain.py --domain 04-data-display --expected-count 24`
- **Failure conditions:** Data-state coverage or API mismatch.
- **Completion requirements:** Data Display QA accepted.
- **Next task:** TASK-1013

### TASK-1013 — Feedback domain design (14 components)

- **Phase:** `PHASE-03`
- **Dependencies:** `TASK-1012`
- **Execution mode:** `HYBRID`
- **Priority:** `HIGH`
- **Objective:** Design the 14 Feedback domain components.
- **Instructions:** Use EVRA-COMP-088–101. Generate specs/references and native components; demonstrate notification, status, progress, confirmation, error/success states as relevant.
- **Expected artifacts:**
  - `docs/06-figma-design/components/05-feedback/`
  - `docs/06-figma-design/evidence/05-feedback/`
- **Acceptance criteria:** 14 IDs accounted; severity, status and motion match specs.
- **Verification command:** `python scripts/verify_component_domain.py --domain 05-feedback --expected-count 14`
- **Failure conditions:** Feedback semantics, contrast or motion requirements violated.
- **Completion requirements:** Feedback QA accepted.
- **Next task:** TASK-1014

### TASK-1014 — Advanced Layout domain design (13 components)

- **Phase:** `PHASE-03`
- **Dependencies:** `TASK-1013`
- **Execution mode:** `HYBRID`
- **Priority:** `HIGH`
- **Objective:** Design the 13 Advanced Layout domain components.
- **Instructions:** Use EVRA-COMP-102–114. Produce build specs/references; manually construct Auto Layout patterns and responsive variants.
- **Expected artifacts:**
  - `docs/06-figma-design/components/06-advanced-layout/`
  - `docs/06-figma-design/evidence/06-advanced-layout/`
- **Acceptance criteria:** 13 IDs represented; layout constraints and responsive behaviour evidenced.
- **Verification command:** `python scripts/verify_component_domain.py --domain 06-advanced-layout --expected-count 13`
- **Failure conditions:** Figma cannot represent required contract without approved workaround.
- **Completion requirements:** Advanced Layout QA accepted.
- **Next task:** TASK-1015

### TASK-1015 — Specialized domain design (18 components)

- **Phase:** `PHASE-03`
- **Dependencies:** `TASK-1014`
- **Execution mode:** `HYBRID`
- **Priority:** `HIGH`
- **Objective:** Design the 18 Specialized domain components.
- **Instructions:** Use EVRA-COMP-115–132. Generate build specs/references, construct components and avoid unsupported interactions.
- **Expected artifacts:**
  - `docs/06-figma-design/components/07-specialized/`
  - `docs/06-figma-design/evidence/07-specialized/`
- **Acceptance criteria:** 18 IDs represented; specialized visuals and platform constraints documented.
- **Verification command:** `python scripts/verify_component_domain.py --domain 07-specialized --expected-count 18`
- **Failure conditions:** Unsupported interaction or missing platform qualification.
- **Completion requirements:** Specialized QA accepted.
- **Next task:** TASK-1016

### TASK-1016 — Infrastructure domain design (23 components)

- **Phase:** `PHASE-03`
- **Dependencies:** `TASK-1015`
- **Execution mode:** `HYBRID`
- **Priority:** `HIGH`
- **Objective:** Design the 23 Infrastructure domain components.
- **Instructions:** Use EVRA-COMP-133–155. Represent provider/portal/theme and non-visual items appropriately. Use justified NOT_APPLICABLE for no standalone visual representation; do not fabricate UI.
- **Expected artifacts:**
  - `docs/06-figma-design/components/08-infrastructure/`
  - `docs/06-figma-design/evidence/08-infrastructure/`
- **Acceptance criteria:** 23 IDs have design disposition; non-visual rationale justified; no fictitious visual components.
- **Verification command:** `python scripts/verify_component_domain.py --domain 08-infrastructure --expected-count 23`
- **Failure conditions:** Fabricated visuals or modified canonical inventory.
- **Completion requirements:** Infrastructure QA accepted.
- **Next task:** TASK-1017

### TASK-1017 — 155-component completeness and cross-domain audit

- **Phase:** `PHASE-03`
- **Dependencies:** `TASK-1016`
- **Execution mode:** `MANUAL`
- **Priority:** `CRITICAL`
- **Objective:** Reconcile design tracker with frozen canonical inventory.
- **Instructions:** Audit all IDs, category mappings, domain ownership, architecture classifications, platform statuses, specs, Figma links, evidence and review status. Resolve omissions/duplicates without modifying baseline.
- **Expected artifacts:**
  - `docs/06-figma-design/qa/02-155-COMPONENT-COVERAGE-REPORT.md`
  - `docs/06-figma-design/traceability/155-COMPONENT-DESIGN-TRACEABILITY.csv`
- **Acceptance criteria:** Exactly 155 unique IDs; domain counts 18/34/11/24/14/13/18/23; each row has design disposition/evidence or approved N/A.
- **Verification command:** `python scripts/verify_component_inventory.py --inventory docs/06-figma-design/traceability/155-COMPONENT-DESIGN-TRACEABILITY.csv`
- **Failure conditions:** Missing, duplicated or reclassified component.
- **Completion requirements:** Maintainer accepts coverage matrix.
- **Next task:** TASK-1018

### TASK-1018 — Web platform adaptations

- **Phase:** `PHASE-04`
- **Dependencies:** `TASK-1017`
- **Execution mode:** `HYBRID`
- **Priority:** `HIGH`
- **Objective:** Design Web-specific adaptations.
- **Instructions:** Use platform classifications/specs. Document desktop/tablet/mobile, responsive behaviour, focus/hover, Web treatments and Web-only components. Do not create Native designs for WEB_ONLY.
- **Expected artifacts:**
  - `docs/06-figma-design/platform/01-WEB-ADAPTATIONS.md`
  - `docs/06-figma-design/evidence/platform/web/`
- **Acceptance criteria:** Web treatment for applicable shared/adapted and Web-only components; traceability and screenshots.
- **Verification command:** `python scripts/verify_platform_design.py --platform web`
- **Failure conditions:** Platform classification conflict or omissions.
- **Completion requirements:** Web adaptation QA accepted.
- **Next task:** TASK-1019

### TASK-1019 — React Native platform adaptations

- **Phase:** `PHASE-04`
- **Dependencies:** `TASK-1018`
- **Execution mode:** `HYBRID`
- **Priority:** `HIGH`
- **Objective:** Design React Native iOS and Android adaptations.
- **Instructions:** Follow shared/adapted classifications and specs. Show hit targets, elevation, safe areas, text scaling, native selection and platform conventions. Exclude four WEB_ONLY components from Native.
- **Expected artifacts:**
  - `docs/06-figma-design/platform/02-REACT-NATIVE-ADAPTATIONS.md`
  - `docs/06-figma-design/evidence/platform/native/`
- **Acceptance criteria:** Native dispositions reconciled; four WEB_ONLY items NOT_APPLICABLE; iOS/Android deltas documented.
- **Verification command:** `python scripts/verify_platform_design.py --platform native`
- **Failure conditions:** Native CSS concepts introduced or platform/accessibility contract omitted.
- **Completion requirements:** Native adaptation QA accepted.
- **Next task:** TASK-1020

### TASK-1020 — Application patterns and composition templates

- **Phase:** `PHASE-05`
- **Dependencies:** `TASK-1019`
- **Execution mode:** `HYBRID`
- **Priority:** `MEDIUM`
- **Objective:** Create application-level patterns from approved components.
- **Instructions:** Create authentication, forms, navigation, data tables, dashboard, dialog, empty/loading/error and responsive shell patterns. These are compositions, not new canonical components.
- **Expected artifacts:**
  - `docs/06-figma-design/patterns/`
  - `docs/06-figma-design/evidence/patterns/`
- **Acceptance criteria:** Patterns reference canonical IDs only; no new component IDs; applicability documented.
- **Verification command:** `python scripts/verify_design_patterns.py`
- **Failure conditions:** Pattern depends on unapproved component semantics.
- **Completion requirements:** Pattern set reviewed.
- **Next task:** TASK-1021

### TASK-1021 — Interactive prototype flows

- **Phase:** `PHASE-05`
- **Dependencies:** `TASK-1020`
- **Execution mode:** `MANUAL`
- **Priority:** `HIGH`
- **Objective:** Build clickable local HTML/JS interactive UI/UX prototype flows (`DEC-FP-006`).
- **Instructions:** Build browser-clickable prototype flows for Button/Input/Select/Dialog/Calendar/navigation and representative data display/feedback journeys under `docs/06-figma-design/prototypes/`, record `PROTOTYPE-INDEX.md` and PNG captures. Only model interactions supported by specifications; document limitations.
- **Expected artifacts:**
  - `docs/06-figma-design/prototypes/PROTOTYPE-INDEX.md`
  - `docs/06-figma-design/evidence/prototypes/REVIEW.md`
- **Acceptance criteria:** Local prototype routes, flow coverage, screenshots and limitations documented.
- **Verification command:** `python scripts/verify_figma_evidence.py --phase prototypes`
- **Failure conditions:** Unsupported behaviour or missing evidence.
- **Completion requirements:** Maintainer approves representative interactive flows in browser.
- **Next task:** TASK-1022

### TASK-1022 — Accessibility and visual consistency audit

- **Phase:** `PHASE-06`
- **Dependencies:** `TASK-1021`
- **Execution mode:** `MANUAL`
- **Priority:** `CRITICAL`
- **Objective:** Perform independent visual and accessibility audit.
- **Instructions:** Inspect contrast against approved matrix, focus visibility, semantic states, target geometry, typography scaling, reduced motion representation, platform adaptations and consistency. Separate Figma inspection from runtime accessibility tests.
- **Expected artifacts:**
  - `docs/06-figma-design/qa/03-ACCESSIBILITY-AND-VISUAL-CONSISTENCY-AUDIT.md`
  - `docs/06-figma-design/qa/04-DESIGN-DEFECT-REGISTER.md`
- **Acceptance criteria:** Findings severity/evidence recorded; blockers closed or accepted; runtime accessibility remains NOT_TESTED.
- **Verification command:** `python scripts/verify_figma_plan.py --a11y-audit docs/06-figma-design/qa/03-ACCESSIBILITY-AND-VISUAL-CONSISTENCY-AUDIT.md`
- **Failure conditions:** Critical visual defect or runtime claim without test.
- **Completion requirements:** Independent review completed and Maintainer signs critical findings.
- **Next task:** TASK-1023

### TASK-1023 — Figma evidence and design artifact audit

- **Phase:** `PHASE-06`
- **Dependencies:** `TASK-1022`
- **Execution mode:** `AUTOMATIC`
- **Priority:** `HIGH`
- **Objective:** Validate design evidence and generated artifacts.
- **Instructions:** Validate Markdown, SVG safety, approved hexes, JSON token parity, 155-ID traceability, evidence references and PNG signatures. Check Figma links/evidence metadata; do not claim direct Figma API inspection.
- **Expected artifacts:**
  - `docs/06-figma-design/qa/05-DESIGN-EVIDENCE-VERIFICATION-REPORT.md`
  - `docs/06-figma-design/assets/ASSET-MANIFEST.json`
- **Acceptance criteria:** Automated checks honestly PASS/FAIL/NOT_RUN; 155 IDs reconcile; artifacts parse and manual inspection evidence exists.
- **Verification command:** `python scripts/verify_design_assets.py --all`
- **Failure conditions:** Invalid asset, broken evidence reference or fabricated proof.
- **Completion requirements:** Independent verification report ready for review.
- **Next task:** TASK-1024

### TASK-1024 — Final design documentation reconciliation

- **Phase:** `PHASE-06`
- **Dependencies:** `TASK-1023`
- **Execution mode:** `MANUAL`
- **Priority:** `HIGH`
- **Objective:** Reconcile design plan, task statuses, Figma structure, traceability and open decisions.
- **Instructions:** Index all Figma pages, native components, assets, variants, evidence and platform adaptations. Reconcile risks and decisions.
- **Expected artifacts:**
  - `docs/06-figma-design/06-DESIGN-DELIVERABLE-REGISTER.md`
  - `docs/06-figma-design/qa/06-DESIGN-CLOSURE-READINESS-REPORT.md`
- **Acceptance criteria:** All deliverables indexed, all 155 IDs accounted, unresolved items explicit, Figma master file link recorded.
- **Verification command:** `python scripts/verify_figma_plan.py --closure-readiness docs/06-figma-design/qa/06-DESIGN-CLOSURE-READINESS-REPORT.md`
- **Failure conditions:** Missing component/evidence or unowned decision.
- **Completion requirements:** Closure readiness report accepted.
- **Next task:** TASK-1025

### TASK-1025 — Maintainer design review and approval gate

- **Phase:** `PHASE-06`
- **Dependencies:** `TASK-1024`
- **Execution mode:** `MANUAL`
- **Priority:** `CRITICAL`
- **Objective:** Obtain explicit Maintainer approval of completed Figma design system.
- **Instructions:** Present Figma master file, 155 coverage, foundation, domain QA, adaptations, prototypes, accessibility audit and limitations. Record APPROVED, APPROVED_WITH_CONDITIONS or RETURN_FOR_REWORK. Never self-approve.
- **Expected artifacts:**
  - `docs/06-figma-design/07-MAINTAINER-DESIGN-APPROVAL-RECORD.md`
- **Acceptance criteria:** Decision, reviewer, date, evidence and conditions recorded; approval only after Maintainer decision.
- **Verification command:** `python scripts/verify_figma_plan.py --approval docs/06-figma-design/07-MAINTAINER-DESIGN-APPROVAL-RECORD.md`
- **Failure conditions:** Agent self-approves or hides critical issues.
- **Completion requirements:** Maintainer decision formally recorded.
- **Next task:** TASK-1026

### TASK-1026 — Design phase closure and implementation handover boundary

- **Phase:** `PHASE-06`
- **Dependencies:** `TASK-1025`
- **Execution mode:** `MANUAL`
- **Priority:** `CRITICAL`
- **Objective:** Close the design phase and prepare handover without authorizing implementation.
- **Instructions:** Summarize actual design state, approvals, deferred work, limitations and traceability. Keep M05.9 NOT AUTHORIZED unless separate Maintainer decision exists.
- **Expected artifacts:**
  - `docs/06-figma-design/08-DESIGN-PHASE-CLOSURE-REPORT.md`
- **Acceptance criteria:** Closure reflects actual approval; runtime gates remain NOT_TESTED; production readiness NOT ESTABLISHED; M05.9 NOT AUTHORIZED.
- **Verification command:** `python scripts/verify_figma_plan.py --final-closure docs/06-figma-design/08-DESIGN-PHASE-CLOSURE-REPORT.md`
- **Failure conditions:** Runtime source created or design sign-off implied as implementation approval.
- **Completion requirements:** Closure report committed; implementation remains separately authorized.
- **Next task:** END

## 10. Human and Automation Responsibilities

| Activity | Antigravity / FLOWPILOT | Maintainer |
|---|---|---|
| Inspect engineering specs | Generate traceability/summaries | Review interpretation |
| Generate SVG/JSON/CSV/HTML UI/UX boards | Generate full visual assets & showcase | Review visually in browser |
| Validate repository assets | Python validators via FLOWPILOT | Review report |
| Build Light/Dark & Web/Native visual matrices | Author HTML/SVG visual components & prototypes | Inspect & request UI/UX refinements |
| Capture visual evidence | Render PNG snapshots & complete checklists | Verify visual fidelity |
| Approve foundation, pilot and final design | Cannot self-approve | Explicit Maintainer approval |

## 11. Verification Strategy

Use deterministic Python validators in the EVRA workspace (`scripts/verify_*.py`). Verify Markdown metadata/links, component IDs, SVG XML/safety/approved hexes, JSON semantic parity, CSV completeness, platform classifications, evidence manifests, interactive showcase link integrity, and PNG signatures. Missing validators must be `NOT_RUN`, not `PASS`.

## 12. Risks and Controls

| Risk | Control |
|---|---|
| Broken SVG/CSS rendering in workbench | Verify local Chromium/Edge rendering & asset XML in `TASK-1002` and `TASK-1004` |
| Static showcase mistaken for `M05.9` runtime package | Isolate HTML/CSS/SVG showcase strictly inside `docs/06-figma-design/`; `M05.9` stays `NOT AUTHORIZED` |
| Token drift | Generate SVG/CSS/JSON directly from approved Phase 05 CSV data and validate |
| Missing visual proof | Render deterministic compressed `.png` snapshots per board alongside interactive HTML/SVG |
| 155 component inconsistency | Pilot gate (`TASK-1008`) and domain review (`TASK-1009`–`1017`) |
| Non-visual infrastructure | Justified schematic annotation or `NOT_APPLICABLE` disposition |
| False runtime/accessibility claims | Keep `M057-RUN-01`–`04 = NOT_TESTED` separately from visual static QA |

## 13. Approval Gates

Maintainer approval is required before initializing EVRA-specific FlowPilot workspace/task files; locking new visual conventions; moving foundation to pilot; scaling beyond pilot; accepting platform adaptations; and closing the design phase.

## 14. Explicit Exclusions

No M05.9 runtime implementation, React/React Native source, TypeScript packages, monorepo bootstrap, CSS/token source, runtime-test claims, modifications to frozen inventory/specifications, Figma MCP or unsupported IDE automation.

## 15. Definition of Completion

Complete only when all 155 components have an approved design or justified NOT_APPLICABLE disposition; Web/Native adaptations are reconciled; evidence and QA are accepted; and the Maintainer explicitly approves TASK-1025 and TASK-1026. M05.9 remains `NOT AUTHORIZED`; runtime gates remain `NOT_TESTED`; production readiness remains `NOT ESTABLISHED`.
