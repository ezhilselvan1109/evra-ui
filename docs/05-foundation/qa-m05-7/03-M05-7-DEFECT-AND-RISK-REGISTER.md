# M05.7 Defect & Risk Register

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-618` |
| **Title** | M05.7 Defect & Risk Register |
| **Version** | `1.0.1` |
| **Status** | `APPROVED` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Independent Documentation QA Engineer |
| **Reviewer** | `Ezhil` *(Maintainer Review Gate)* |
| **Purpose** | Record every documentation defect identified and closed during independent M05.7 QA alongside remaining Phase 05 / pre-implementation risks, severity classifications, and mitigation gates. |
| **Scope** | Defects & risks affecting Phase 05 deliverables (`EVRA-DOC-587`–`619`), compatibility floors, and future M05.9 execution. |
| **Related Documents** | [02-M05-7-CONSISTENCY-NAMING-AND-TRACEABILITY-AUDIT.md](./02-M05-7-CONSISTENCY-NAMING-AND-TRACEABILITY-AUDIT.md), [16-UNRESOLVED-MAPPING-REGISTER.md](../component-token-mapping/16-UNRESOLVED-MAPPING-REGISTER.md), [04-M05-7-INDEPENDENT-QA-FINAL-REPORT.md](./04-M05-7-INDEPENDENT-QA-FINAL-REPORT.md) |

## Change History

| Version | Date | Author | Summary of Change | Approval Status |
|---|---|---|---|---|
| `1.0.0` | `2026-12-17` | Independent Documentation QA Engineer | Logged closed defect `M057-DEF-001` and carried pre-runtime technical risks cleanly for Maintainer handover. | `IN_REVIEW` |
| `1.0.1` | `2026-12-17` | Documentation Governance Engineer *(Maintainer Authority: Ezhil)* | Promoted `IN_REVIEW` -> `APPROVED` under `DEC-P5-M058-001` (`ACCEPT_M05_8_CLOSURE`, [`EVRA-DOC-625`](../16-PHASE-05-MAINTAINER-FINAL-DECISION-RECORD.md)); technical content, carried scalar notes, technical risks, and `NOT_TESTED` runtime gates preserved. | `APPROVED` |

---

## 1. M05.7 Defect Register

| Defect ID | Severity | Location | Description | Resolution | Final Status |
|---|---|---|---|---|---|
| **`M057-DEF-001`** | **Medium (Accessibility Guard)** | `EVRA-DOC-601`, `603`, `606`, `613` (`46` component blocks) | Component records co-listing `color.surface.subtle` and `color.text.muted` omitted the explicit `DES-PROP-010` contrast prohibition (`4.35:1` < `4.5:1`) in Row `25` (`Contrast Requirements`). | Updated generator rule & regenerated `03-DOMAIN-02`, `05-DOMAIN-04`, `08-DOMAIN-07`, and `15-ACCESSIBILITY-AND-CONTRAST-TRACEABILITY-MATRIX.md`; verified `0` remaining occurrences via `M057-A11-01` re-run. | **`CLOSED`** |

*Zero open documentation defects remain (`Open Defects = 0`).*

---

## 2. Carried Technical & Pre-Implementation Risk Register

| Risk ID | Category | Severity | Description & Impact | Mitigation / Gate Required |
|---|---|---|---|---|
| **`RISK-P5-001`** | Unexecuted Runtime Gates (`NOT_TESTED`) | **High** *(Operational Pre-Release)* | TypeScript build (`@evra-ui/tokens`/`theme`), Rollup + PostCSS `tokens.css` emission, CSS dedup (`DVG-005`), Playwright SSR/no-JS (`SMK-07`/`08`), `axe-core`, and RN `StyleSheet` / `serializeThemeKey()` bench (`NFR-002`, `DVG-007`) have not executed (`M05.9` unauthorized). | Keep `M057-RUN-01..04` strictly marked `NOT_TESTED`; execute full automated CI suite once `ADR-001` workspace bootstrap & `M05.9` receive explicit authorization. |
| **`RISK-P5-002`** | Non-Color Scalar Finalization (`EVRA-DOC-614`) | **Medium** | Exact numeric floats/integers for `space.0_5` key naming (`EVRA-DOC-050`), `opacity.disabled`/`scrim`, `motion.easing.emphasized`, `BottomSheet` engine spring constants, and `zIndex` numeric strata integers remain to be locked as TypeScript constants. | Lock scalar constants during initial `@evra-ui/tokens` schema authoring cleanly before emitting runtime CSS/JS bundles. |
| **`RISK-P5-003`** | Legacy Alias Drift in `v0.3.0` Component Specs | **Low** | Some upstream `v0.3.0` M2.3-D sections (`EVRA-COMP-001`–`155`, `READY_FOR_REVIEW`) still show pre-Phase-05 shorthand (`action.*.hover`, `--evra-button-bg`, `status.error`). | Preserved untouched per baseline governance; M05.6 (`EVRA-DOC-598`–`615`) serves as the authoritative normalized token reference until any future M2.3-D editorial pass is authorized. |
| **`RISK-P5-004`** | `EVRA-ADR-002` & `DEC-P1-002` Baseline Unverified Cells | **Medium** | Runtime compatibility cells (`Verified = NONE`) and `8` performance budgets (`NFR-002`, `NFR-016` = `TARGET_PENDING`) stay pending external verification. | Do not claim runtime compatibility or KB compliance prior to benchmark execution in M05.9+. |
| **`RISK-P5-005`** | Native External Accessibility & Font Reflow | **Medium** | `allowFontScaling` enlarged-text clipping (`A11Y-018`) and external hardware keyboard / switch navigation (`A11Y-017`) require physical iOS/Android & TalkBack/VoiceOver verification. | Gate component release readiness on RNTL + manual VoiceOver/TalkBack checklists (`EVRA-DOC-052`). |
