# Phase 05 — Final Risk & Open Technical Item Register

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-624` |
| **Title** | Phase 05 — Final Risk & Open Technical Item Register |
| **Version** | `1.0.1` |
| **Status** | `APPROVED` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Independent Documentation QA Engineer & Principal Design Systems Architect |
| **Reviewer** | `Ezhil` *(Maintainer Risk Acceptance Gate)* |
| **Purpose** | Consolidate all carried Phase 05 pre-implementation technical risks (`RISK-P5-001`–`005`), unresolved scalar locks (`EVRA-DOC-614`), closed defects (`M057-DEF-001`), and carried cross-phase compatibility/performance gaps cleanly ahead of Phase 05 closure and future `M05.9` implementation. |
| **Scope** | All risks, non-color scalar locks, and unverified runtime dependencies remaining open at completion of Phase 05 (`M05.8`). |
| **Related Documents** | [16-UNRESOLVED-MAPPING-REGISTER.md](./component-token-mapping/16-UNRESOLVED-MAPPING-REGISTER.md), [03-M05-7-DEFECT-AND-RISK-REGISTER.md](./qa-m05-7/03-M05-7-DEFECT-AND-RISK-REGISTER.md), [12-M05-8-FINAL-MAINTAINER-ACCEPTANCE-REPORT.md](./12-M05-8-FINAL-MAINTAINER-ACCEPTANCE-REPORT.md), [14-RUNTIME-VERIFICATION-GATE-REGISTER.md](./14-RUNTIME-VERIFICATION-GATE-REGISTER.md) |

## Change History

| Version | Date | Author | Summary of Change | Approval Status |
|---|---|---|---|---|
| `1.0.0` | `2026-12-17` | Independent Documentation QA Engineer & Principal Design Systems Architect | Consolidated `M05.7` risk register, `M05.6` non-color scalar locks (`EVRA-DOC-614`), closed defect status, and carried Phase 01/02 verification gaps into the formal Phase 05 closure risk baseline. | `IN_REVIEW` |
| `1.0.1` | `2026-12-17` | Documentation Governance Engineer *(Maintainer Authority: Ezhil)* | Promoted `IN_REVIEW` -> `APPROVED` under `DEC-P5-M058-001` (`ACCEPT_M05_8_CLOSURE`, [`EVRA-DOC-625`](./16-PHASE-05-MAINTAINER-FINAL-DECISION-RECORD.md)); technical content, carried scalar notes, technical risks, and `NOT_TESTED` runtime gates preserved. | `APPROVED` |

---

## 1. Documentation Defect Summary

* **`M057-DEF-001` (`CLOSED`):** Omission of `DES-PROP-010` subtle-surface contrast prohibition (`color.text.muted` on Light `color.surface.subtle` = `4.35:1` < `4.5:1`) across `46` co-occurring component records (`EVRA-DOC-601`, `603`, `606`, `613`). Resolved and re-verified (`0` remaining violations) under `M057-A11-01`.
* **Open Documentation Defects at Closure:** **`0`**.

---

## 2. Carried Phase 05 Final Risk Register (`RISK-P5-001`–`005`)

| Risk ID | Category | Severity | Impact Summary & Linked Artifacts | Owner & Trigger Gate | Concrete Mitigation & Closure Condition |
|---|---|---|---|---|---|
| **`RISK-P5-001`** | Unexecuted Runtime Verification (`NOT_TESTED`) | **High** *(Pre-Release Blocker)* | TypeScript builds (`@evra-ui/tokens`, `@evra-ui/theme`), Rollup + PostCSS `tokens.css` emission, `DVG-005` CSS dedup, Playwright SSR/`SMK-07`/`08`/`axe-core`/`forced-colors`, RN `StyleSheet`/`serializeThemeKey()`, and Tailwind v4 asset provenance remain `NOT_TESTED` ([`EVRA-DOC-623`](./14-RUNTIME-VERIFICATION-GATE-REGISTER.md)). | `M05.9` Implementation Lead (`M057-RUN-01`–`04`) | Keep all `4` runtime gates marked `NOT_TESTED` until built workspace tests pass in CI upon `dev/implementation` kickoff; forbid production-readiness claims beforehand. |
| **`RISK-P5-002`** | Non-Color Scalar Constant Lock (`EVRA-DOC-614`) | **Medium** | [`EVRA-DOC-614`](./component-token-mapping/16-UNRESOLVED-MAPPING-REGISTER.md) carries non-color scalar constants across `M05.6`: `opacity.disabled`/`scrim` floats (`70` comps), numeric `zIndex` strata (`18` comps), `space.0_5` fractional key alignment (`6` comps), RN `BottomSheet` engine spring constants (`EVRA-COMP-107`), and `breakpoint.2xl` schema inclusion (`EVRA-COMP-112`, `152`). | `@evra-ui/tokens` Lead (`M05.9` Token Lock) | Lock exact TypeScript literal values and publish `tokens` schema unit tests prior to emitting CSS or Native theme bundles (`M057-RUN-01`). |
| **`RISK-P5-003`** | Legacy Alias Shorthand in `v0.3.0` Component Specs | **Low** | Historical M2.3-D sections (`16.4`/`16.6`/`16.10`) in upstream `READY_FOR_REVIEW` files (`EVRA-COMP-001`–`155`) retain pre-Phase-05 shorthand (`surface.*`, `action.*.hover`, `--evra-button-bg`, `status.error`). | Component Spec Maintainer (Future M2.3-D Pass) | Keep M2.3-D files preserved cleanly per baseline rules; treat `M05.6` (`EVRA-DOC-598`–`615`) and `EVRA-DOC-588` / `591` / `592` (`DES-PROP-008`) as authoritative normalized token contracts during implementation. |
| **`RISK-P5-004`** | `EVRA-ADR-002` & `DEC-P1-002` Open Runtime Baselines | **Medium** | Runtime compatibility matrix (`EVRA-ADR-002` `Verified = NONE`) and `8` performance/size budgets (`DEC-P1-002`: `NFR-002`, `NFR-016` = `TARGET_PENDING`) are external to Phase 05 docs and remain unverified. | Release Engineering Lead (Phase 06 CI Gate) | Execute per-cell compatibility tests and bundle/render benchmarks in `dev/implementation` CI before promoting cells or claiming NFR compliance (`M057-RUN-04`). |
| **`RISK-P5-005`** | Native Enlarged-Font Clipping & Switch/Hardware Accessibility | **Medium** | Scaled typography (`allowFontScaling`, `A11Y-018`) across fixed-height Native controls and external keyboard/switch navigation (`A11Y-017`) cannot be mathematically proven by documentation contrast checks alone. | `@evra-ui/native` Lead (`M057-RUN-03`) | Enforce layout-reflow RNTL tests plus physical iOS VoiceOver / Android TalkBack device checklists (`EVRA-DOC-052`) prior to marking Native controls implementation-complete. |

---

## 3. Closure Risk Acceptance Boundary

Phase 05 documentation closure (`M05.8`) does **not** waive `RISK-P5-001`–`005`. All five risks carry forward explicitly into `dev/implementation` and must be tracked to documented closure before any `v1.0.0` library release.
