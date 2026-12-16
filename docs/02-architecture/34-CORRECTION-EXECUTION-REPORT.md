# Phase 02.2 Correction Execution Report (`COR-001`–`COR-009`)

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-070` |
| **Title** | Phase 02.2 Correction Execution Report (`COR-001`–`COR-009`) |
| **Version** | `1.0.0` |
| **Status** | `IN_REVIEW` |
| **Owner** | Principal Software Architect & Engineering Remediation Lead |
| **Reviewer** | Maintainer (Pending Review) |
| **Created Date** | `2026-12-16` |
| **Updated Date** | `2026-12-16` |
| **Purpose** | Document exact per-correction evidence, modified documents, SemVer `1.0.0 -> 1.1.0` transitions, verified external citations (`2026-12-16`), and resolution status for all Phase 02.1 findings (`FND-001`–`FND-013`). |
| **Scope** | Complete execution record of `COR-001`–`COR-009` across both `EVRA-DOC-067` and Master Prompt Sec. 5 mappings. |
| **Related Documents** | [30-ARCHITECTURE-RISK-AND-ISSUE-REGISTER.md](./30-ARCHITECTURE-RISK-AND-ISSUE-REGISTER.md), [31-PHASE-02-1-CORRECTION-PLAN.md](./31-PHASE-02-1-CORRECTION-PLAN.md), [33-PHASE-02-2-OVERVIEW.md](./33-PHASE-02-2-OVERVIEW.md), [35-REVISED-ARCHITECTURE-VALIDATION-REPORT.md](./35-REVISED-ARCHITECTURE-VALIDATION-REPORT.md) |
| **Related Requirements** | `FR-005`, `FR-037`–`042`, `TSR-006`–`009`, `NFR-001`–`030`, `PLR-001`–`018`, `A11Y-005`, `A11Y-012`–`020`, `DXR-001`–`002` |

---

## 1. Execution Register Across `FND-001`–`FND-013`

*(Note: Doc-level status `RESOLVED (Docs Phase 02.2)` confirms documentation contradictions are eliminated; runtime CI/smoke verification (`ARSK-001`–`008`) and Maintainer ADR acceptance (`PROPOSED -> ACCEPTED`) remain explicitly `OPEN` for Phases 02.3 & 05–07 as recorded in [30-ARCHITECTURE-RISK-AND-ISSUE-REGISTER.md](./30-ARCHITECTURE-RISK-AND-ISSUE-REGISTER.md).)*

| Finding(s) | Correction Coverage (`DOC-067` / Prompt Sec. 5) | Exact Changes Executed | Modified Files | Resulting Status |
|---|---|---|---|---|
| `FND-001`, `FND-008` | `COR-001` + Prompt `COR-008` | Standardized build toolchain on **Hybrid `Rollup + PostCSS (postcss-modules + lightningcss) + tsc --emitDeclarationOnly`**, replacing `tsup`/esbuild ambiguity; defined simultaneous unified deduplicated `styles.css` + per-component `.css` inside `@layer evra`; added explicit `@evra-ui/react/server` vs. `'use client'` RSC boundary split and React Context dual-package singleton guard. | `09-` (`v1.1.0`), `13-` (`v1.1.0`), `18-` (`v1.1.0`), `ADR-004` (`v1.1.0`), `ADR-009` (`v1.1.0`) | **`RESOLVED` (Docs Phase 02.2)**; runtime CI pending Phase 05–06 (`ARSK-002`/`003`) |
| `FND-002` | `COR-002` | Separated Web (`react`/`react-dom` `^18.2.0 \|\| ^19.0.0`, Next.js `14.x`/`15.x`) from Native (`react` `^18.2.0`, `react-native >= 0.74.0`, Expo SDK `51`/`52`) `peerDependencies`; mandated top-level legacy fields (`"main"`, `"module"`, `"types"`, `"react-native"`) alongside `"exports"` for RN `0.74`/`0.76` Metro (`unstable_enablePackageExports: false` default); cited `2026-12-16` official Next.js, Expo, and React Native docs. | `07-` (`v1.1.0`), `10-` (`v1.1.0`), `18-` (`v1.1.0`), `21-` (`v1.1.0`), `ADR-002` (`v1.1.0`), `ADR-009` (`v1.1.0`) | **`RESOLVED` (Docs Phase 02.2)**; Maintainer `ADR-002`/`009` & Metro smoke build pending (`ARSK-001`/`002`) |
| `FND-003` | `COR-003` | Replaced block wrapper `<div data-evra-theme>` & `asChild` reliance in Web `ThemeProvider` with Root `<html>` binding (`applyToDocumentRoot` / `getThemeRootProps()`), Subtree `<div style={{ display: "contents", ...deltaVars }}>` / `getRootProps()`, OS `mode="system"` (`prefers-color-scheme` SSR + `matchMedia` effect), and automatic `Portal` theme propagation. | `09-` (`v1.1.0`), `15-` (`v1.1.0`), `ADR-005` (`v1.1.0`), `ADR-007` (`v1.1.0`) | **`RESOLVED` (Docs Phase 02.2)**; hydration Playwright suite pending Phase 06 (`ARSK-003`) |
| `FND-004`, `FND-010` | `COR-004` | Removed all internal EVRA deps from `@evra-ui/core` (`0` deps on `tokens`/`theme`, preserving `FR-042` `PROPOSED` zero-theme behavioral hook weight); evaluated Option C (7-package `@evra-ui/native/headless` subpath) vs. Option D (8-pkg standalone); added 6-column Edge-by-Edge Dependency Register (`dependencies`, `peerDependencies`, `optional`, `devDependencies` `@types/react` isolation) and `react-native-svg` optional `peerDependenciesMeta`. | `06-` (`v1.1.0`), `07-` (`v1.1.0`), `08-` (`v1.1.0`), `10-` (`v1.1.0`), `11-` (`v1.1.0`), `17-` (`v1.1.0`), `ADR-001` (`v1.1.0`), `ADR-003` (`v1.1.0`) | **`RESOLVED` (Docs Phase 02.2)**; `ADR-001` ruling & manifest lint pending |
| `FND-005` | `COR-005` | Replaced object-identity `WeakMap<ResolvedTheme>` caching claim in Native `StyleSheet` engine with canonical `createTheme()` structural `themeCacheKey` + shallow Context stability + bounded per-component LRU `Map<string, StyleSheetStyles>` cache while keeping `NFR-002` render metrics `TARGET_PENDING` (`DEC-P1-002`). | `10-` (`v1.1.0`), `13-` (`v1.1.0`), `15-` (`v1.1.0`), `ADR-005` (`v1.1.0`) | **`RESOLVED` (Docs Phase 02.2)**; RN benchmark PR pending Phase 06 (`ARSK-004`) |
| `FND-006` | `DOC-067` `COR-007` / Prompt `COR-006` | Corrected all `FR-040`–`042`, `TSR-009`, `A11Y-012`–`020`, and `NFR-001`–`030` rows in `EVRA-DOC-059` (`186`/`186` exact semantics, preserving `165` `APPROVED` / `20` `PROPOSED` / `1` `DEFERRED`); added explicit `FR-041` (`PROPOSED`) `declare module "@evra-ui/theme"` design note (`15-`) and `FR-042` (`PROPOSED`) zero-theme hook contract (`08-`). | `08-` (`v1.1.0`), `15-` (`v1.1.0`), `23-` (`v1.1.0`) | **`RESOLVED` (Phase 02.2)** |
| `FND-007` | `DOC-067` `COR-008` / Prompt `COR-007` | Upgraded all `11` ADRs (`EVRA-ADR-001`–`011`) to uniform 20-element structure (`Advantages` & `Disadvantages` separated, `Directly Addressed` vs. `Supporting` vs. `Related` reqs, `Open Questions`, `Architecture Docs`, `Validation Criteria`, `Review History`, `Supersession Info`) keeping all ADRs `Status: PROPOSED`; revalidated `EVRA-DOC-060`. | `ADR-001`–`011` (`v1.1.0`, `PROPOSED`), `24-` (`v1.1.0`), `29-` (`v1.1.0`) | **`RESOLVED` (Phase 02.2)** |
| `FND-009` | `DOC-067` `COR-006` / Prompt `COR-009` | Designated `@evra-ui/theme` as single canonical owner of contrast-ratio math (`calculateContrastRatio`, `A11Y-009`) removing duplicate `@evra-ui/tokens` claim; updated `EVRA-DOC-050` Fig. 1 & text to locate Layer 3 component `--evra-<comp>-*` overrides strictly inside `@evra-ui/react`/`native`. | `06-` (`v1.1.0`), `08-` (`v1.1.0`), `13-` (`v1.1.0`), `14-` (`v1.1.0`), `ADR-006` (`v1.1.0`) | **`RESOLVED` (Phase 02.2)** |
| `FND-011` | `COR-009` | Documented `WCAG 2.2 SC 2.4.11` (`scroll-margin`/`scroll-padding`, non-obscuring overlays) and `SC 2.5.8` (`24x24 CSS px` OR `24 CSS px` spacing circle + `Inline`/`Equivalent`/`User Agent Control`/`Essential` exceptions) citing `https://www.w3.org/TR/WCAG22/` (`2026-12-16`); preserved explicit `A11Y-017`, `A11Y-011`, `A11Y-019` `PROPOSED` boundaries. | `16-` (`v1.1.0`), `17-` (`v1.1.0`), `ADR-008` (`v1.1.0`) | **`RESOLVED` (Phase 02.2)** |
| `FND-012` | `COR-009` | Clarified `apps/docs` (Next.js/MDX) + `apps/nextjs-demo` + `apps/expo-demo` as single core workspace platform, excluding Storybook (`SRC-002` L512) from mandatory core infrastructure (`REC-007`). | `20-` (`v1.1.0`), `26-` (`v1.1.0`), `ADR-010` (`v1.1.0`) | **`RESOLVED` (Phase 02.2)** |
| `FND-013` | `COR-009` | Recorded exact provenance chain (`cd4f829` Phase 00 -> `99a53ab` Phase 01 -> `4b34440` Phase 02 -> `3b53c2d` Phase 02.1) across `EVRA-DOC-061` (`25-`) and Phase 02.2 deliverables (`33-`–`36-`). | `25-` (`v1.1.0`), `30-` (`v1.1.0`), `31-` (`v1.1.0`), `33-`–`36-` (`v1.0.0`) | **`RESOLVED` (Phase 02.2)** |

---

## 2. Verified External Official Sources (`2026-12-16`)

| Subject | Verified Reference Source | Retrieval Date | Key Verified Fact Anchored in Architecture |
|---|---|---|---|
| **Next.js `14`/`15`** | Next.js Documentation (`https://nextjs.org/docs`) | `2026-12-16` | Next.js `14` pairs with React `18` (`Node >= 18.17.0`); Next.js `15` requires `Node >= 18.18.0`, supports React `18`/`19` on Pages Router and ships React `19` support on App Router. |
| **Expo SDK `51`/`52` & RN** | Expo Documentation (`https://docs.expo.dev`) & React Native Docs (`https://reactnative.dev`) | `2026-12-16` | Expo SDK `51` targets `React Native 0.74` (`React 18.2`/`18.3`); Expo SDK `52` targets `React Native 0.76` (New Architecture default on new projects). Metro `unstable_enablePackageExports` remains `false` by default in `0.74`/`0.76` (enabled by default in `Expo SDK 53` / `RN 0.79`). |
| **WCAG 2.2 AA** | W3C WCAG 2.2 Specification (`https://www.w3.org/TR/WCAG22/`) | `2026-12-16` | `SC 2.4.11 Focus Not Obscured (Minimum)` forbids complete hiding of keyboard-focused components; `SC 2.5.8 Target Size (Minimum)` enforces `24x24 CSS px` or `24 CSS px` non-intersecting spacing circles alongside `Inline`, `Equivalent`, `User Agent Control`, and `Essential` exceptions. |
