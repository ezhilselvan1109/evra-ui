# Phase 02.5.7 Cross-ADR Consistency Report

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-110` |
| **Title** | Phase 02.5.7 Cross-ADR Consistency Report |
| **Version** | `1.0.0` |
| **Status** | `IN_REVIEW` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Software Architect & Maintainer Review Auditor |
| **Reviewer** | Maintainer (`Ezhil` — Awaiting Formal Decision) |
| **Purpose** | Audit mutual consistency across all four revised ADRs (`EVRA-ADR-002` `v1.4.1`, `EVRA-ADR-005` `v1.5.0`, `EVRA-ADR-009` `v1.5.0`, `EVRA-ADR-011` `v1.5.0`) and against the seven previously `ACCEPTED` ADRs (`001`, `003`, `004`, `006`, `007`, `008`, `010`). |
| **Scope** | Complete Sec. 6 cross-ADR verification matrix covering exports, peer ranges, release versioning, SSR/RSC server entries, theme runtime isolation, TS declarations, `sx`/event APIs (`ADR-007`), and accessibility (`ADR-008`). |
| **Source References** | Live repo commit `01d47952f1a512754420d008b651ec6e486ec2c5`; all `11` ADRs under `docs/02-architecture/adr/`. |
| **Related ADRs** | `EVRA-ADR-001` through `EVRA-ADR-011`. |
| **Related Documents** | [69-PHASE-02-5-7-OVERVIEW.md](./69-PHASE-02-5-7-OVERVIEW.md)–[73-PHASE-02-5-7-ADR-011-MAINTAINER-REVIEW.md](./73-PHASE-02-5-7-ADR-011-MAINTAINER-REVIEW.md), [75-PHASE-02-5-7-FINDINGS-AND-DECISION-RECOMMENDATIONS.md](./75-PHASE-02-5-7-FINDINGS-AND-DECISION-RECOMMENDATIONS.md). |
| **Related Requirements** | `FR-005`, `FR-028`–`039`, `FR-046`–`048`, `CBR-005`–`015`, `TSR-003`–`010`, `A11Y-001`–`020`, `NFR-001`–`030`, `PLR-001`–`018`, `RCR-001`–`010`. |
| **Decisions and Unresolved Assumptions** | Zero accepted ADR rulings are reopened; all `7` `ACCEPTED` ADRs remain unaltered and uncontradicted (`P257-FND-005`). |
| **Traceability** | Sec. 6 `9`-edge cross-ADR checklist -> verified `0` `CRITICAL` / `HIGH` / `MEDIUM` contradictions. |
| **Review Requirements** | Maintainer verification of cross-portfolio alignment prior to approving the four revised ADRs and Phase 02 baseline. |

---

## 1. Complete Cross-ADR Verification Matrix (`9` Mandatory Alignment Axes)

| Alignment Axis | ADRs Audited | Consistency Verdict | Technical Alignment Evidence |
|---|---|---|---|
| **1. Conditional Exports** | `ADR-002` `v1.4.1` <-> `ADR-009` `v1.5.0` | `CONSISTENT` | Both specify exact Web-first root `"."` order on `@evra-ui/icons` (`"browser"` -> `"react-native"` -> `"import"` -> `"require"` -> `"default"`), explicit `"./native"`, `"react-native"` -> `"require"` -> `"import"` on `@evra-ui/native`, and legacy Metro `resolverMainFields` fallbacks. |
| **2. Peer Deps vs. Versioning** | `ADR-002` `v1.4.1` <-> `ADR-011` `v1.5.0` | `CONSISTENT` | Optional `react-native-svg >=15.0.0` in `@evra-ui/icons` maps cleanly to `ADR-011`'s Tier 3 optional consumer peer boundary (`0` `THIRD_PARTY_NOTICES` bundling in tarball, independent icon releases never churn UI/Foundation `^` constraints). |
| **3. SSR Root vs. RSC Exports** | `ADR-005` `v1.5.0` <-> `ADR-009` `v1.5.0` | `CONSISTENT` | `getRootThemeProps(mode, theme?)` and `getThemeInitScript()` are hookless/contextless pure server helpers placed in `@evra-ui/react/server` (satisfying `ADR-009`'s AST-hookless RSC gate and keeping `"use client"` strictly inside `ThemeProvider`). Minor re-export clarity logged as `P257-FND-002` (`LOW`). |
| **4. Theme Runtime vs. Platforms** | `ADR-005` `v1.5.0` <-> `09-`, `10-`, `15-` | `CONSISTENT` | Web uses DOM attributes + delta CSS vars + closed-allowlist `display: contents` fallback (`0` runtime CSS-in-JS, matching `ADR-004` `ACCEPTED`); Native uses `StyleSheet` LRU + `serializeThemeKey()` throwing `TypeError` on sparse holes/dense `undefined` (zero DOM fallback). |
| **5. Declarations vs. Exports** | `ADR-009` `v1.5.0` <-> `06-`, `07-`, `18-` | `CONSISTENT` | Every dual package maps `"import"` -> `.d.mts` and `"require"` -> `.d.cts` backed by non-exported `_shared/*.types.d.cts` (`0` `.js` `TS1479` hazards). Per-subpath nesting depth noted as `P257-FND-003` (`LOW`). |
| **6. Build Outputs vs. Releases** | `ADR-009` `v1.5.0` <-> `ADR-011` `v1.5.0` | `CONSISTENT` | All `7` npm tarballs align exact allowed contents (`dist/`, `package.json`, `README.md`, `MIT LICENSE`, conditional `THIRD_PARTY_NOTICES`; `0` `src/`/`__tests__/`; `attw` clean check in `SMK-02` & Gate 2). |
| **7. Release Groups vs. Topology** | `ADR-011` `v1.5.0` <-> `ADR-001` (`ACCEPTED`) | `CONSISTENT` | Changesets `fixed` (`tokens`, `theme`, `core`), Web `linked` (`headless-web`, `react`), independent `native` (containing `./headless`), and independent `icons` (`0` Foundation runtime deps) map `1:1` to the accepted 7-package topology (`P255-FND-010`). |
| **8. Component API Invariants** | `ADR-002/005/009/011` <-> `ADR-007` (`ACCEPTED`) | `CONSISTENT` | `sx` remains strictly rejected (`P255-FND-008` fixed stale text in `26-`), Web `onClick` / Native `onPress` invariant preserved (`17-`), and `ThemeProvider` closed prop allowlist prevents `display: contents` event/ref leakage cleanly. |
| **9. Accessibility Architecture** | `ADR-002/005/009/011` <-> `ADR-008` (`ACCEPTED`) | `CONSISTENT` | Closed allowlist strips `role`, `aria-*`, `tabIndex`, `id`, `inert`, `hidden` from inert `display: contents` wrappers without harming `WCAG 2.2 AA` semantic landmarks (`DVG-008` Playwright AX-tree check `TEST_PENDING`); icon Web (`aria-hidden`) vs. Native (`accessibilityLabel`) contract preserved cleanly. |

## 2. Governance Escalation Check
* **Conflicts Requiring Escalation:** **Zero (`0`).** No contradiction exists with `EVRA-ADR-001`, `003`, `004`, `006`, `007`, `008`, or `010`, and no Phase 00/01 baseline invariant is altered (`P257-FND-005`).
* **Remaining Maintainer Decisions:** Explicit `MANUAL` rulings (`ACCEPT` / `REVISE` / `REJECT`) on `EVRA-ADR-002` (`v1.4.1`), `EVRA-ADR-005` (`v1.5.0`), `EVRA-ADR-009` (`v1.5.0`), and `EVRA-ADR-011` (`v1.5.0`), plus formal Phase 02 approval (`IN_REVIEW` -> `APPROVED`) and separate Phase 03 entry authorization.
