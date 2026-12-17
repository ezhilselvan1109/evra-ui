# Phase 03 M2.1 — Specification Governance Overview

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-147` |
| **Title** | Phase 03 M2.1 — Specification Governance Overview |
| **Version** | `1.1.0` |
| **Status** | `APPROVED` |
| **Approved Date** | `2026-12-17` |
| **Approved By** | `Ezhil` *(Maintainer — `DEC-P3-M2-001` `ACCEPT_WITH_CONDITIONS` -> Conditions Verified Closed `M2.1.2`)* |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Software Architect & Component Specification Lead |
| **Reviewer** | Maintainer (`Ezhil` — Approved `2026-12-17`) |
| **Purpose** | Establish scope, objectives, authoritative inputs, binding architectural rules, post-approval change control & amendment workflow, incremental M2.1–M2.12 execution roadmap, directory conventions, and exit criteria for Phase 03 Milestone M2 (Component Specifications). |
| **Scope** | Governance framework under `docs/03-component-catalogue/phase-m2-component-specifications/01-governance/` (`EVRA-DOC-147`–`154`, reviewed in `EVRA-DOC-155`–`164`, ratified in `EVRA-DOC-165`–`172`); governs subsequent M2.2–M2.12 work without starting M2.2 inventory, M3 registry code, or component implementation. |
| **Related Documents** | [02-COMPONENT-SPECIFICATION-TEMPLATE.md](./02-COMPONENT-SPECIFICATION-TEMPLATE.md), [03-COMPONENT-IDENTITY-AND-NAMING-STANDARD.md](./03-COMPONENT-IDENTITY-AND-NAMING-STANDARD.md), [04-ARCHITECTURE-CLASSIFICATION-STANDARD.md](./04-ARCHITECTURE-CLASSIFICATION-STANDARD.md), [05-PLATFORM-COVERAGE-STANDARD.md](./05-PLATFORM-COVERAGE-STANDARD.md), [06-SPECIFICATION-ACCEPTANCE-CHECKLIST.md](./06-SPECIFICATION-ACCEPTANCE-CHECKLIST.md), [07-M2-1-VALIDATION-REPORT.md](./07-M2-1-VALIDATION-REPORT.md), [08-M2-1-COMPLETION-AND-HANDOVER-REPORT.md](./08-M2-1-COMPLETION-AND-HANDOVER-REPORT.md), [05-M2-1-2-CHANGE-CONTROL-AND-AMENDMENT-WORKFLOW.md](./ratification/05-M2-1-2-CHANGE-CONTROL-AND-AMENDMENT-WORKFLOW.md) |
| **Source References** | `HEAD` `7e549a2d79ecc770a64af9f841ab2ab4d8ab4eb6` (`dev/create-document`); [02-50-CATEGORY-MASTER-CATALOGUE.md](../../02-50-CATEGORY-MASTER-CATALOGUE.md) (`EVRA-DOC-121`); [02-M1-2-FORMAL-M1-DECISION-RECORD.md](../../phase-m1-2-ratification/02-M1-2-FORMAL-M1-DECISION-RECORD.md) (`EVRA-DOC-141`); `EVRA-ADR-001`–`011`. |

---

## 1. Objective and Architectural Mandate

Phase 03 Milestone **M2 (Component Specifications)** translates EVRA UI's formally ratified **50-category taxonomy** (`CAT-001`–`CAT-050`, `EVRA-DOC-120`–`146`, `EVRA-DOC-013` `v1.4.0` `APPROVED`) into consistent, implementation-ready component engineering specifications before Milestone **M3 (TypeScript Component Registry)** or Phase 04–05 implementation begins.

**M2 is strictly documentation and specification only.** Implementing React or React Native components, editing `package.json`/lockfiles, modifying Turborepo/CI configuration, or writing executable `@evra-ui/component-registry` source files is prohibited throughout M2.

---

## 2. Authoritative Input Baseline (`7e549a2d`)

| Phase | Authoritative Baseline | Key Immutable Constraints Preserved |
|---|---|---|
| **Phase 00** | `EVRA-DOC-001`–`013` (`APPROVED`; `EVRA-DOC-013` `v1.4.0` `APPROVED`; `Q-005` `RESOLVED — M1 APPROVED`) | Project vision, glossary (`EVRA-DOC-007`), governance (`EVRA-DOC-008`), domain-agnostic `EVRA-DOC-009` excluding `ProductCard` |
| **Phase 01** | `EVRA-DOC-014`–`036` (`APPROVED`; `186` requirements: `165` `APPROVED`, `20` `PROPOSED`, `1` `DEFERRED`) | `WCAG 2.2 Level AA` (`DEC-P1-001`), `8` benchmark metrics kept `TARGET_PENDING` (`DEC-P1-002`), verbatim Phase 01 req IDs only |
| **Phase 02** | `EVRA-DOC-037`–`073`, `113`–`119`, **`11`/`11` `ACCEPTED` ADRs** (`EVRA-ADR-001`–`011`) | 7-package `@evra-ui/*` topology (`ADR-001`), compat floors `Verified = NONE` (`ADR-002`), 3-tier hybrid (`ADR-003`), Rollup CSS Modules + `@layer evra` (`ADR-004`), SSR root helper & Native 14-case LRU (`ADR-005`), Layer 1–3 tokens & `@evra-ui/theme` contrast owner (`ADR-006`), `onClick`/`onPress` & no-`sx` (`ADR-007`), `2.4.11`/`2.5.7`/`2.5.8` & VoiceOver/TalkBack (`ADR-008`), format-native `.d.mts`/`.d.cts` (`ADR-009`), Vitest/Jest/Playwright/`apps/docs` (`ADR-010`), Changesets `Decision A` (`ADR-011`) |
| **Phase 03 M1** | `EVRA-DOC-120`–`146` (`APPROVED` `2026-12-17`); `DEC-P3-M1-001`–`003` (`ACCEPT`) | `50` canonical categories `CAT-001`–`CAT-050` across `8` fixed domains; `Q-020` per-component tier rule; `Q-021` taxonomy != Wave-1 priority & `ProductCard` `OUT_OF_SCOPE` |

---

## 3. Binding Engineering Rules Governing Every M2 Deliverable

1. **Category vs. Component Separation:** Category count (`50`) != component count. Each category may specify one component, multiple components, or a cohesive family (`M2.2` establishes exact canonical component identities without changing `CAT-001`–`CAT-050`).
2. **Per-Component 3-Tier Classification (`ADR-003`, `DEC-P3-M1-002`):** Every canonical component receives exactly one classification (`STYLED_ONLY`, `STYLED_WITH_BASIC_BEHAVIOR`, or `HEADLESS_AND_STYLED`) justified on component complexity—no fourth tier allowed.
3. **Platform Coverage vs. Architecture Tier (`Section 7`):** Every component also receives one platform coverage label (`SHARED_CONTRACT_WEB_NATIVE`, `WEB_PRIMARY_NATIVE_ADAPTED`, `WEB_ONLY`, or `NATIVE_ONLY`) and documents explicit `Shared | Web | Native` separations.
4. **Heavy-Widget & Priority Decoupling (`DEC-P3-M1-003`, `Q-021`):** Specialized and high-complexity categories still receive valid specifications in M2 scope without implying Wave-1 implementation priority or release dates.
5. **Styling & Technology Invariants:** TypeScript source, JS+TS consumer outputs (`pnpm`, Turborepo, monorepo), Web CSS Modules + `--evra-*` CSS Variables, Native React Native `StyleSheet`. Tailwind, CSS-in-JS, and runtime `sx` props are strictly forbidden (`ADR-004`, `ADR-007`).

---

## 4. Structured M2 Directory Hierarchy & Incremental Submilestones

```text
docs/03-component-catalogue/phase-m2-component-specifications/
├── 01-governance/                  (M2.1 — Specification Governance: EVRA-DOC-147–154)
├── 02-component-inventory/         (M2.2 — Canonical Inventory & Traceability Matrices)
├── 03-component-specifications/    (M2.3–M2.10 — Organized into 8 domain subdirectories)
│   ├── 01-foundation/
│   ├── 02-forms/
│   ├── 03-navigation/
│   ├── 04-data-display/
│   ├── 05-feedback/
│   ├── 06-advanced-layout/
│   ├── 07-specialized/
│   └── 08-infrastructure/
├── 04-cross-component-standards/   (M2.11 — Cross-component contracts: props, refs, events, a11y, styling)
└── 05-validation-and-review/       (M2.11–M2.12 — Completeness, ADR consistency, traceability & sign-off)
```

### Incremental Submilestone Sequence (`M2.1` – `M2.12`)

| Submilestone | Scope | Entry Gate | Status |
|---|---|---|---|
| **`M2.1`** | **Specification Governance (`01-governance/`, `EVRA-DOC-147`–`172`)** | M1 formally `APPROVED` (`7e549a2d`); M2.1.1 review & M2.1.2 ratification completed | **`APPROVED`** *(Ratified Baseline `2026-12-17`)* |
| `M2.2` | Canonical Component Inventory (`02-component-inventory/`) | Explicit Maintainer authorization after `M2.1` | `NOT_STARTED` |
| `M2.3` – `M2.10` | Per-domain Component Specifications (`03-component-specifications/01-foundation`..`08-infrastructure`) | `M2.2` Canonical Inventory reviewed | `NOT_STARTED` |
| `M2.11` | Cross-Component Standards & Consistency Review (`04-` & `05-`) | Domain specs authored | `NOT_STARTED` |
| `M2.12` | Formal M2 Completion & Maintainer Review | All 19 M2 completion criteria checked | `NOT_STARTED` |

---

## 5. Post-Approval Specification Change Control & Amendment Workflow (`M211-FND-003`)

**No `APPROVED` component specification (`EVRA-COMP-NNN`) may ever be silently overwritten.** Any post-approval change requires explicit change classification, impact verification, version increment, change history logging, and Maintainer re-approval (`Ezhil`) per `EVRA-DOC-008` Section 8.

### 5.1 Change Classifications

| Change Type | Definition & Semantic Boundary | Spec Version Trigger | Approval Gate |
|---|---|---|---|
| **Editorial Correction** | Typo fixes, broken relative links, or non-semantic formatting fixes preserving API, behavior, requirements, and compatibility identically | `PATCH` (`x.y.Z`) | Maintainer / Reviewed PR |
| **Non-Breaking Specification Amendment** | Additive backward-compatible clarifications, optional props/slots, additional tests, or newly scoped edge-case documentation without breaking existing contracts | `MINOR` (`x.Y.0`) | Maintainer (`Ezhil`) |
| **Breaking Specification Amendment** | Renaming/removing required props or exports, changing state-machine guarantees, shifting `ADR-003` tier or package placement, or altering a11y contracts | `MAJOR` (`X.0.0`) | Maintainer (`Ezhil`) |
| **Deprecation** | Marking a component spec or prop contract `DEPRECATED` while retaining canonical spec & migration guidance ahead of retirement/replacement | `MINOR` or `MAJOR` *(plus banner)* | Maintainer (`Ezhil`) |
| **Retirement** | Permanently withdrawing future implementation eligibility (`DEPRECATED` / `SUPERSEDED` archival per `EVRA-DOC-008`); `EVRA-COMP-NNN` ID stays permanently reserved | Terminal lifecycle state | Maintainer (`Ezhil`) |

### 5.2 Mandatory 15-Step Amendment Workflow

Every proposed revision to an `APPROVED` specification executes all `15` steps sequentially before restoration to `APPROVED`:

1. **Change Request Initiation:** Open a documented revision request citing the triggering defect, downstream wave discovery (`M2.3`–`M2.12`), or Maintainer directive; transition `Status` from `APPROVED` -> `IN_REVIEW`.
2. **Change Classification:** Classify the edit strictly into one of the five categories in Section `5.1`.
3. **Impact Analysis:** Evaluate technical scope across API shape, state machines, tokens, compound children, and build/packaging boundaries.
4. **Affected Component & Document Identification:** Enumerate every impacted `EVRA-COMP-NNN` specification, `EVRA-DOC-XXX` artifact, and `M2.2` inventory entry.
5. **Requirement Traceability Impact:** Verify affected Phase 01 requirement IDs (`EVRA-DOC-027`, `186` baseline IDs) without fabricating requirements or promoting `PROPOSED` / `DEFERRED` / `TARGET_PENDING` gates silently.
6. **Architecture & ADR Impact:** Audit compliance against all `11` accepted ADRs (`EVRA-ADR-001`–`011`); if any conflict arises, **halt and trigger the 7-step ADR Conflict Protocol** (`EVRA-DOC-152` Sec. 3).
7. **Web & Native Compatibility Impact:** Verify `EVRA-ADR-002` / `004` / `005` / `009` separation (`Verified = NONE`, `Strict-ESM Edge = UNVERIFIED`, `'use client'` vs. `./server`, CSS Modules vs. `StyleSheet` + LRU cache).
8. **Accessibility Impact:** Re-verify `DEC-P1-001` (`WCAG 2.2 Level AA`, `SC 2.4.11` / `2.5.7` / `2.5.8`), keyboard focus/roving order, and React Native `AccessibilityInfo` / `hitSlop` / `allowFontScaling` parity (`EVRA-ADR-008`).
9. **Dependency & Composition Impact:** Check internal package acyclicity (`ADR-001`), compound context invariants, `@evra-ui/icons` optional peer bounds (`ADR-002`, `ADR-011`), and `M2.11` cross-component contracts.
10. **Review & Approval Authority:** Submit completed amendment diff + gate evidence to the Maintainer (**`Ezhil`**); AI agents and authors cannot self-approve.
11. **Version Increment:** Increment both Document Governance `Version` (`EVRA-DOC-008` Sec. 4) and `Component Specification Version` (`EVRA-DOC-149` Sec. 5) cleanly, updating `Updated Date`.
12. **Change History Entry:** Record concise date, author, version bump, change type, summary, and Maintainer approval reference in the specification's Change History.
13. **Cross-Reference Updates:** Synchronize dependent component specs, `M2.2` Canonical Component Inventory (`02-component-inventory/`), `M2.10` traceability matrices, and `M2.11` cross-component standards.
14. **Revalidation:** Re-run all `18` specification gates (`EVRA-DOC-152` `M2-GATE-01`–`18`) plus automated link, fence, metadata, and table checks after final edits.
15. **Release & Implementation Implications:** Record downstream impact on Milestone M3 (`@evra-ui/component-registry`), Phase 04–07 engineering tasks, and future `Changesets` package planning—explicitly preserving `EVRA-ADR-011`'s rule that specification versioning never directly triggers or overrides runtime package SemVer releases.

---

## 6. Immediate Execution Boundary

Only **M2.1** (`EVRA-DOC-147`–`154`, reviewed in `EVRA-DOC-155`–`164`, ratified in `EVRA-DOC-165`–`172`) is covered within M2.1 governance. **M2.2–M2.12** remain **`NOT_STARTED`** until explicit Maintainer authorization.
