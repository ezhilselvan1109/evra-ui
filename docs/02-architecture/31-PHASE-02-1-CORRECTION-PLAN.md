# Phase 02.1 Correction Plan

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-067` |
| **Title** | Phase 02.1 Correction Plan |
| **Version** | `1.1.0` |
| **Status** | `IN_REVIEW` |
| **Owner** | Principal Technical Architecture Auditor |
| **Reviewer** | Maintainer (Pending Review) |
| **Created Date** | `2026-12-16` |
| **Updated Date** | `2026-12-16` |
| **Purpose** | Define the prioritized, dependency-ordered Phase 02.2 remediation plan addressing all findings (`FND-001`–`FND-012`) uncovered during Phase 02.1 audit before submitting Phase 02 for Maintainer ADR approval. |
| **Scope** | Targeted revisions to `EVRA-DOC-041`–`062` and `EVRA-ADR-001`–`011`; preserves Phase 00 (`EVRA-DOC-001`–`013`), Phase 01 (`EVRA-DOC-014`–`036`), and all `11` ADR `Status: PROPOSED` states intact. |
| **Related Documents** | [27-PHASE-02-1-OVERVIEW.md](./27-PHASE-02-1-OVERVIEW.md), [28-ARCHITECTURE-QUALITY-AUDIT.md](./28-ARCHITECTURE-QUALITY-AUDIT.md), [29-ADR-REVIEW-AND-DECISION-MATRIX.md](./29-ADR-REVIEW-AND-DECISION-MATRIX.md), [30-ARCHITECTURE-RISK-AND-ISSUE-REGISTER.md](./30-ARCHITECTURE-RISK-AND-ISSUE-REGISTER.md), [32-PHASE-02-1-COMPLETION-AND-REVIEW-REPORT.md](./32-PHASE-02-1-COMPLETION-AND-REVIEW-REPORT.md) |
| **Related Requirements** | `FR-005`, `FR-037`–`042`, `TSR-006`–`009`, `NFR-002`, `NFR-005`, `NFR-011`, `NFR-016`, `NFR-018`, `PLR-001`–`018`, `A11Y-005`, `A11Y-016`–`017`, `RCR-007` |

---

## 1. Execution Governance Rule & Phase 02.2 Numbering Reconciliation

Per audit governance (Phase 02.1 Sec. 21), substantive architecture & ADR changes were **not** applied unilaterally during Phase 02.1. Instead, Phase 02.2 executed **100% of both `EVRA-DOC-067` (`COR-001`–`COR-009` below) and the Phase 02.2 Master Prompt Sec. 5 numbering** (`COR-006` = `FND-006` Traceability, `COR-007` = `FND-007` 20-Element ADRs, `COR-008` = `FND-001`/`008` RSC & Dual-Pkg Guard, `COR-009` = `FND-009`/`011`/`012` Tokens/A11y/Docs), incremented revised document versions cleanly (`1.0.0` -> `1.1.0`, `Status: IN_REVIEW`), kept all ADRs `Status: PROPOSED`, and recorded complete execution evidence in [33-PHASE-02-2-OVERVIEW.md](./33-PHASE-02-2-OVERVIEW.md) and [34-CORRECTION-EXECUTION-REPORT.md](./34-CORRECTION-EXECUTION-REPORT.md).

---

## 2. Prioritized Correction Plan (`COR-001`–`COR-009`)

| Corr ID | Priority | Finding(s) | Exact Correction Required | Affected Documents & ADRs | Dependencies | Objective Acceptance Criteria |
|---|---|---|---|---|---|---|
| **`COR-001`** | **P0 (`HIGH`)** | `FND-001`, `FND-008` | Standardize JS/CSS compilation in `ADR-009` & `ADR-004` on **Rollup / Vite Library Mode (`preserveModules: true` + directive preservation) + PostCSS extractor + `tsc --emitDeclarationOnly`**, separate RSC server-safe vs. `'use client'` entry boundaries cleanly in `09-` & `18-`, and add Dual-Package Context singleton protection (`ADR-009`). | `EVRA-DOC-045`, `049`, `054`, `EVRA-ADR-004`, `EVRA-ADR-009` | None | Clear non-contradictory bundler/CSS pipeline, explicit RSC entry separation, and dual-package hazard control verified by inspection. |
| **`COR-002`** | **P0 (`HIGH`)** | `FND-002` | Update `ADR-002`, `ADR-009`, `07-`, `10-`, `21-` to mandate legacy `"main"` / `"module"` / `"types"` / `"react-native"` package fields alongside `"exports"` for Expo SDK 51/52 Metro defaults (`unstable_enablePackageExports = false`), separate Web (`React ^18.2 \|\| ^19`) vs. Native (`RN 0.74/0.76 -> React 18` track) peer ranges, and record verified `2026-12-16` ecosystem references. | `EVRA-DOC-043`, `046`, `054`, `057`, `EVRA-ADR-002`, `EVRA-ADR-009` | `COR-001` (shared `ADR-009` edit) | `ADR-002` & `009` carry platform-accurate peers, legacy Metro fallback fields, and verified `2026-12-16` sources; all options remain `PROPOSED`. |
| **`COR-003`** | **P0 (`HIGH`)** | `FND-003` | Update Web `ThemeProvider` design in `EVRA-DOC-045`, `051`, and `ADR-005` to eliminate bare `<div>` Flex/Grid disruption (`display: contents` vs. target root `<html>` mode), remove reliance on unapproved `asChild` (`CBR-011` `PROPOSED`), and specify SSR dark-mode attribute initialization (`PLR-006`). | `EVRA-DOC-045`, `051`, `EVRA-ADR-005` | None | Web `ThemeProvider` avoids Flex/Grid breakage without depending on `CBR-011` `PROPOSED` polymorphism. |
| **`COR-004`** | **P1 (`MEDIUM`)** | `FND-004`, `FND-010` | Remove `@evra-ui/core -> @evra-ui/theme` and `core -> tokens` dependencies (`core` stays zero-internal-dep); explicitly evaluate 7-package (`headless-native` subpath inside `@evra-ui/native`) vs. 8-package option in `ADR-001`; add edge-by-edge dependency taxonomy (`dependencies`, `peerDependencies`, `optional`, `devDependencies` `@types/react` rules) & `@evra-ui/icons` fallback rules to `06-` & `07-`. | `EVRA-DOC-042`, `043`, `044`, `EVRA-ADR-001` | None | `core` has `0` EVRA internal dependencies; every edge & dep type in `07-` has explicit rationale and `0` cycles. |
| **`COR-005`** | **P1 (`MEDIUM`)** | `FND-005` | Revise Native style caching design in `10-`, `15-`, and `ADR-005` from fragile object-identity `WeakMap<ResolvedTheme>` to `ThemeProvider` structural `useMemo` + per-state memoized `StyleSheet` rules paired honestly with `DEC-P1-002` `TARGET_PENDING` profiling. | `EVRA-DOC-046`, `051`, `EVRA-ADR-005` | `COR-003` (shared `051`/`ADR-005` edit) | Zero overclaimed zero-allocation guarantees for inline `createTheme()` calls. |
| **`COR-006`** | **P1 (`MEDIUM`)** | `FND-009` | Assign single authoritative owner for contrast-ratio math (`A11Y-009`) across `06-` and `08-`, and update `EVRA-DOC-050` Sec. 1 diagram to explicitly locate Layer-3 component CSS/RN vars inside `@evra-ui/react` & `@evra-ui/native` matching `ADR-006`. | `EVRA-DOC-042`, `044`, `050`, `EVRA-ADR-006` | `COR-004` | Single source of truth for contrast math & Layer-3 token ownership (`0` diagram/ADR conflict). |
| **`COR-007`** | **P1 (`MEDIUM`)** | `FND-006` | Re-author inaccurate bucket rows in `EVRA-DOC-059` (`FR-040`–`042`, `A11Y-012`–`020`, `NFR-001`–`030`) with exact per-requirement `Architecture Document(s)`, `ADR Reference`, and `Architectural Responsibility`; add explicit `PROPOSED` `FR-041` TypeScript augmentation hook design note (`declare module`) to `EVRA-DOC-051`. | `EVRA-DOC-051`, `059` | `COR-004`, `COR-005`, `COR-006` | `186`/`186` rows accurately reflect exact Phase 01 requirement meanings & statuses without bucket misrepresentation. |
| **`COR-008`** | **P1 (`MEDIUM`)** | `FND-007` | Update all `11` ADR files (`EVRA-ADR-001`–`011`) to separate `Advantages`, `Disadvantages`, `Alternatives Rejected`, and explicit traceability sections per Phase 02 Sec. 8 while keeping all ADRs `Status: PROPOSED`. | `EVRA-ADR-001`–`011` | `COR-001`–`006` | `11`/`11` ADRs contain all 18 distinct required elements cleanly. |
| **`COR-009`** | **P2 (`LOW` / `INFO`)** | `FND-011`, `FND-012`, `FND-013` | Clarify `WCAG 2.2 SC 2.5.8` spacing exception, sticky/overlay `2.4.11` obligations & `A11Y-017` `PROPOSED` boundary (`16-`, `ADR-008`); align `apps/docs` vs. optional Storybook wording (`05-`, `20-`, `ADR-010`); re-run validation & publish clean Phase 02.2 validation/completion reports (`24-`, `25-`, `26-`) referencing `4b34440`. | `EVRA-DOC-041`, `052`, `056`, `060`–`062`, `ADR-008`, `ADR-010` | `COR-001`–`008` | Zero broken links, unique IDs, valid SemVer (`1.1.0` on updated Phase 02 docs), `0` audit defects. |

---

## 3. Recommended Phase 02.2 Correction Sequence
1. **Batch 1 (Packages, Dependencies & Token Ownership):** Execute `COR-004` & `COR-006` across `06-`, `07-`, `08-`, `14-`, `ADR-001`, `ADR-006`.
2. **Batch 2 (Runtime Floors, Build/CSS & Web/Native Theme Delivery):** Execute `COR-001`, `COR-002`, `COR-003`, `COR-005` across `09-`, `10-`, `13-`, `15-`, `18-`, `21-`, `ADR-002`, `ADR-004`, `ADR-005`, `ADR-009`.
3. **Batch 3 (Accessibility, Docs & All-11 ADR Structure):** Execute `COR-008` & `COR-009` across `16-`, `20-`, and `ADR-001`–`011`.
4. **Batch 4 (Traceability Sync, Revalidation & Maintainer Submission):** Execute `COR-007`, update `24-`, `25-`, `26-`, verify all checks pass cleanly, and re-submit Phase 02 (`Status: IN_REVIEW`, ADRs `PROPOSED`) for **Maintainer Decisions**.

---

## 4. Explicit Maintainer Decisions Required After Phase 02.2

No ADR may turn `ACCEPTED` without explicit `MANUAL` Maintainer rulings across:
1. **`EVRA-ADR-001` (`Q-002`, `Q-003`, `Q-004`):** `@evra-ui/*` scope + final package split (`7` vs. `8` packages).
2. **`EVRA-ADR-002` (`Q-001`, `Q-011`, `Q-012`):** Platform-split React/RN/Expo/Next.js/Node.js minimum floors.
3. **`EVRA-ADR-003` (`Q-003`, `Q-020`):** Hybrid tier enforcement & `ComponentLayer` classification alignment.
4. **`EVRA-ADR-004` (`Q-014`):** Precompiled CSS Modules + `@layer evra` + `styles.css` / `tokens.css` distribution.
5. **`EVRA-ADR-005` (`Q-015`):** Web delta CSS-var provider vs. Native memoized `StyleSheet` resolver.
6. **`EVRA-ADR-006`:** 3-layer token schema & single-source contrast check architecture.
7. **`EVRA-ADR-007` (`Q-004`, `Q-007`, `Q-019`):** Reject `sx`, Web `onClick` / Native `onPress`, bounded `asChild`/slot composition (`FR-002`, `CBR-008`, `CBR-011`, `CBR-016` disposition).
8. **`EVRA-ADR-008` (`DEC-P1-001`):** Separated accessibility adapters & 3-stage `WCAG 2.2 AA` / Native verification.
9. **`EVRA-ADR-009` (`Q-004`, `Q-010`, `Q-013`, `Q-016`):** Rollup/Vite-lib + `tsc` `.d.ts` pipeline, Dual ESM+CJS + legacy Metro fallbacks & subpath exports.
10. **`EVRA-ADR-010` (`Q-004`, `Q-006`, `Q-017`):** Vitest + Jest/RNTL + Playwright + `axe` + `apps/docs` MDX/TS-AST + GitHub Actions CI.
11. **`EVRA-ADR-011` (`Q-009`):** Permissive SPDX allowlist, minimal runtime dep budget & synchronized `Changesets`.
