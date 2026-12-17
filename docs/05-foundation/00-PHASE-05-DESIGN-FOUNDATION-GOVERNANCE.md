# Phase 05 — Design Foundation Governance

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-587` |
| **Title** | Phase 05 — Design Foundation Governance |
| **Version** | `1.1.0` |
| **Status** | `APPROVED` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Purpose** | Govern Phase 05 design-system specification, decisions, validation, approval gates, and implementation boundaries, updated for the 13-family Tailwind CSS v4.x multi-hue color architecture. |
| **Scope** | M05.1–M05.8 documentation and QA (`EVRA-DOC-587`–`596`); M05.9 runtime implementation is excluded pending separate authorization. |
| **Related Documents** | [Design-token architecture](../02-architecture/14-DESIGN-TOKEN-ARCHITECTURE.md), [Theme architecture](../02-architecture/15-THEME-ARCHITECTURE.md), [Accessibility architecture](../02-architecture/16-ACCESSIBILITY-ARCHITECTURE.md), [Color Palette & Semantic Tokens](./01-COLOR-PALETTE-AND-SEMANTIC-TOKENS.md), [Visual Color Swatches](./07-VISUAL-COLOR-SWATCH-REFERENCE.md), [WCAG Contrast Matrix](./08-WCAG-CONTRAST-VALIDATION-MATRIX.md), [Proposal & Traceability Register](./09-PHASE-05-PROPOSAL-AND-TRACEABILITY-REGISTER.md), [M2.3-D decision register](../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/99-registers/20-M2-3D-DESIGN-DECISIONS-AND-PROPOSALS-REGISTER.md) |

## Change History

| Version | Date | Author | Summary of Change | Approval Status |
|---|---|---|---|---|
| `1.0.0` | `2026-12-17` | Principal Design Systems Architect | Initial Phase 05 governance package (`eef0165`) covering M05.1–M05.8 bounds and `EVRA-DOC-587`–`593`. | `IN_REVIEW` |
| `1.1.0` | `2026-12-17` | Principal Design Systems Architect | Reconciled deliverable register to incorporate Tailwind CSS v4.x 13-family multi-hue color system (`EVRA-DOC-588` `v1.1.0`, `591` `v1.1.0`, `592` `v1.1.0`, `593` `v1.1.0`) and supporting deliverables `EVRA-DOC-594`–`596` while preserving `EVRA-DOC-589` & `590` intact. | `IN_REVIEW` |

## 1. Maintainer Authorization and Decision

The Maintainer explicitly approved the Phase 05 design direction and proposals enumerated in [EVRA-DOC-597](./10-PHASE-05-MAINTAINER-APPROVAL-RECORD.md), including `DES-UNRES-001`, `DES-PROP-001`–`010`, `TSR-016`, `FR-041`, and `A11Y-011`, `A11Y-017`, `A11Y-019`. The formal decision record is authoritative.

Documentation, component mapping and QA through M05.8 are authorized. Runtime package implementation, source token files, CSS output and component implementation remain excluded pending separate M05.9 authorization.

## 2. Verified Baseline

- Repository: `ezhilselvan1109/evra-ui`
- Branch: `dev/create-document`
- Starting HEAD: `9230f9cf2a5f260ec473632f281f23343e46b353`
- Frozen Phase 03 baseline: `dbf283276b5b3946e3669a4f9c7f7313d4eff2f3`
- Canonical component inventory: 155 components, IDs `EVRA-COMP-001`–`EVRA-COMP-155`.
- M2.3 and M2.3-D documentation is `READY_FOR_REVIEW`, not `APPROVED`.
- Architecture ADRs 001–011 remain accepted and must not be reopened by this phase.

Repository paths are authoritative. The Phase 05 directory is created by these documentation files; earlier audit notes about empty directories are not treated as proof that empty directories exist in Git.

## 3. Non-Negotiable Architecture

Preserve `EVRA-ADR-006`:
- Layer 1 Primitive and Layer 2 Semantic tokens belong to `@evra-ui/tokens`.
- Layer 3 Component tokens remain local to `@evra-ui/react` and `@evra-ui/native`.
- Layer 3 defaults must resolve through Layer 2; no component-local raw palette literals.
- Contrast calculation belongs exclusively to `@evra-ui/theme`.
- Static CSS token output uses `[data-evra-theme="light"]` and `[data-evra-theme="dark"]`.
- Web styling remains CSS Modules, CSS Variables and `@layer evra`; Native styling remains `StyleSheet.create`.
- No runtime CSS-in-JS and no `sx` prop.

## 4. Lifecycle and Evidence Rules

Use the repository's document lifecycle: `DRAFT`, `IN_REVIEW`, `APPROVED`, `DEPRECATED`, `SUPERSEDED`. Only the Maintainer may assign `APPROVED`.

For design proposals use their existing classification and decision register. A recommendation is not an approval. Candidate token values in Phase 05 documents are explicitly `PROPOSED` until manually ratified.

Never claim:
- a contrast pair passed unless the ratio was computed from the exact proposed values;
- browser/native rendering was verified without rendered output;
- TypeScript, unit, integration, or CI tests ran when no runtime workspace exists;
- 155 component mappings are complete without a spec-by-spec mapping artifact.

## 5. Milestones and Gates

| Milestone | Scope | Output | Gate |
|---|---|---|---|
| M05.1 | Repository and governance audit | Baseline, architecture and gap audit | Completed; Maintainer authorized continuation |
| M05.2 | Visual direction and primitive/semantic candidate values | Color and visual direction proposal | Maintainer brand/aesthetic sign-off |
| M05.3 | Six proposals and missing sub-scales | Decision recommendations and Layer 3 contract proposal | Maintainer ratifies each proposal |
| M05.4 | Contrast, focus, target geometry and motion policy | Mathematical candidate contrast matrix and accessibility specification | Review findings; no automatic approval |
| M05.5 | Theme schema and pending requirements | Draft `TSR-016` / `FR-041` decision packages and pipeline contract | Maintainer decision |
| M05.6 | Component bindings | 155-component mapping plan and traceability register | Complete spec-by-spec reconciliation |
| M05.7 | Independent documentation and design QA | QA report with verified/unverified distinctions | All blocking findings resolved or accepted |
| M05.8 | Ratification and handover | Approval checklist and handover | Manual Maintainer approval |
| M05.9 | Runtime package implementation | Tokens/theme packages and CI | **Not authorized by this request** |

## 6. Phase 05 Deliverable Register

| ID | Artifact | Link | Version | Status |
|---|---|---|---|---|
| `EVRA-DOC-587` | Governance and execution boundary | [00-PHASE-05-DESIGN-FOUNDATION-GOVERNANCE.md](./00-PHASE-05-DESIGN-FOUNDATION-GOVERNANCE.md) | `1.1.0` | `IN_REVIEW` |
| `EVRA-DOC-588` | Multi-hue color palette (`145` hexes) & Light/Dark semantics | [01-COLOR-PALETTE-AND-SEMANTIC-TOKENS.md](./01-COLOR-PALETTE-AND-SEMANTIC-TOKENS.md) | `1.1.0` | `IN_REVIEW` |
| `EVRA-DOC-589` | Typography, spacing, geometry and responsive scales | [02-TYPOGRAPHY-SPACING-AND-LAYOUT-SCALES.md](./02-TYPOGRAPHY-SPACING-AND-LAYOUT-SCALES.md) | `1.0.0` | `IN_REVIEW` |
| `EVRA-DOC-590` | Elevation, motion and accessibility matrix | [03-ELEVATION-MOTION-AND-ACCESSIBILITY-MATRIX.md](./03-ELEVATION-MOTION-AND-ACCESSIBILITY-MATRIX.md) | `1.0.0` | `IN_REVIEW` |
| `EVRA-DOC-591` | Layer 3 (`19` families) and component sub-scale proposals | [04-LAYER-3-AND-COMPONENT-SUBSCALES.md](./04-LAYER-3-AND-COMPONENT-SUBSCALES.md) | `1.1.0` | `IN_REVIEW` |
| `EVRA-DOC-592` | Theme schema, naming grammar & pipeline contract | [05-THEME-SCHEMA-AND-PIPELINE-CONTRACT.md](./05-THEME-SCHEMA-AND-PIPELINE-CONTRACT.md) | `1.1.0` | `IN_REVIEW` |
| `EVRA-DOC-593` | Phase 05 QA and handover | [06-PHASE-05-QA-AND-HANDOVER-REPORT.md](./06-PHASE-05-QA-AND-HANDOVER-REPORT.md) | `1.1.0` | `IN_REVIEW` |
| `EVRA-DOC-594` | Complete visual color reference & swatch grids | [07-VISUAL-COLOR-SWATCH-REFERENCE.md](./07-VISUAL-COLOR-SWATCH-REFERENCE.md) | `1.0.0` | `IN_REVIEW` |
| `EVRA-DOC-595` | Reproducible WCAG 2.2 AA contrast validation matrix | [08-WCAG-CONTRAST-VALIDATION-MATRIX.md](./08-WCAG-CONTRAST-VALIDATION-MATRIX.md) | `1.0.0` | `IN_REVIEW` |
| `EVRA-DOC-596` | Phase 05 proposal & traceability register | [09-PHASE-05-PROPOSAL-AND-TRACEABILITY-REGISTER.md](./09-PHASE-05-PROPOSAL-AND-TRACEABILITY-REGISTER.md) | `1.0.0` | `APPROVED` |
| `EVRA-DOC-597` | Maintainer approval and decision record | [10-PHASE-05-MAINTAINER-APPROVAL-RECORD.md](./10-PHASE-05-MAINTAINER-APPROVAL-RECORD.md) | `1.0.0` | `APPROVED` |

## 7. Explicit Exclusions

No `package.json`, TypeScript source, CSS/SCSS, token JSON source, build configuration, tests, or runtime package files may be created or changed under this authorization. Do not edit the frozen Phase 03 baseline or rewrite the 155 component specs. Any future reconciliation must be separately reviewed and approved.

## 8. Approval Checklist

- [x] Visual direction, primitive palette and Light/Dark semantic mappings approved — EVRA-DOC-597.
- [x] Typography, geometry, elevation and motion design direction approved — EVRA-DOC-597.
- [x] DES-PROP-001–010 ratified — EVRA-DOC-597.
- [x] Icon/avatar/badge/overlay/chart scales ratified — EVRA-DOC-597.
- [x] TSR-016 and FR-041 approved — EVRA-DOC-597.
- [x] A11Y-011, A11Y-017 and A11Y-019 design contracts approved — EVRA-DOC-597.
- [ ] Component-level token mapping reviewed.
- [ ] Independent QA accepted.
- [ ] M05.8 formal Maintainer approval recorded.
- [ ] Separate M05.9 implementation authorization received.
