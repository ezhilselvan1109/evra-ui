# M05.6 Unresolved Mapping Register

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-614` |
| **Title** | M05.6 Unresolved Mapping Register |
| **Version** | `1.0.1` |
| **Status** | `APPROVED` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Design Systems Architect & Token Mapping Lead |
| **Reviewer** | `Ezhil` *(Maintainer Review Gate; authoritative approvals via `EVRA-DOC-597`)* |
| **Purpose** | Isolate every open non-color constant, schema-grammar reconciliation item, and spec-level edge note surfaced during the 155-component mapping audit so zero gaps are hidden ahead of M05.7 QA and M05.9 implementation. |
| **Scope** | Non-color schema/emission details carried from `EVRA-DOC-589`, `590`, and `EVRA-COMP-001`–`155`. |
| **Related Documents** | [02-TYPOGRAPHY-SPACING-AND-LAYOUT-SCALES.md](../02-TYPOGRAPHY-SPACING-AND-LAYOUT-SCALES.md), [03-ELEVATION-MOTION-AND-ACCESSIBILITY-MATRIX.md](../03-ELEVATION-MOTION-AND-ACCESSIBILITY-MATRIX.md) |

## Change History

| Version | Date | Author | Summary of Change | Approval Status |
|---|---|---|---|---|
| `1.0.0` | `2026-12-17` | Principal Design Systems Architect | Authored M05.6 component token mapping deliverable atop `EVRA-DOC-597` (`db12c9f`). | `IN_REVIEW` |
| `1.0.1` | `2026-12-17` | Documentation Governance Engineer *(Maintainer Authority: Ezhil)* | Promoted `IN_REVIEW` -> `APPROVED` under `DEC-P5-M058-001` (`ACCEPT_M05_8_CLOSURE`, [`EVRA-DOC-625`](../16-PHASE-05-MAINTAINER-FINAL-DECISION-RECORD.md)); technical content, carried scalar notes, technical risks, and `NOT_TESTED` runtime gates preserved. | `APPROVED` |

---
## 1. Carried Technical Items Requiring Calibration Prior to / During M05.9

| Gap / Item | Affected Components Count | Sample Component IDs | Governance Note & Resolution Path |
|---|---:|---|---|
| Exact scalar floats for `opacity.disabled` (`~0.50`) and `opacity.scrim` (`0.50` L / `0.70` D) require schema emission constant lock in M05.9 | `70` | `EVRA-COMP-011`, `EVRA-COMP-012`, `EVRA-COMP-013`, `EVRA-COMP-014`, `EVRA-COMP-015`, `EVRA-COMP-019` *(+64 more)* | Non-blocking for M05.6 design mapping (`EVRA-DOC-597` ratified base structure); must lock before `@evra-ui/tokens` TS constant generation in M05.9. |
| Numeric `zIndex` strata integers deferred to M05.9 CSS scale lock (`EVRA-DOC-590` Sec. 6) | `18` | `EVRA-COMP-039`, `EVRA-COMP-040`, `EVRA-COMP-041`, `EVRA-COMP-042`, `EVRA-COMP-043`, `EVRA-COMP-044` *(+12 more)* | Non-blocking for M05.6 design mapping (`EVRA-DOC-597` ratified base structure); must lock before `@evra-ui/tokens` TS constant generation in M05.9. |
| `space.0_5` fractional key alignment with `EVRA-DOC-050` noted (`EVRA-DOC-589` Sec. 5) | `6` | `EVRA-COMP-008`, `EVRA-COMP-010`, `EVRA-COMP-066`, `EVRA-COMP-067`, `EVRA-COMP-068`, `EVRA-COMP-120` | Non-blocking for M05.6 design mapping (`EVRA-DOC-597` ratified base structure); must lock before `@evra-ui/tokens` TS constant generation in M05.9. |
| Confirm exact spring numeric stiffness/damping values after RN animation engine selection (`EVRA-DOC-590` Sec. 4) | `1` | `EVRA-COMP-107` | Non-blocking for M05.6 design mapping (`EVRA-DOC-597` ratified base structure); must lock before `@evra-ui/tokens` TS constant generation in M05.9. |
| Confirm `breakpoint.2xl` inclusion in `@evra-ui/tokens` schema | `1` | `EVRA-COMP-112` | Non-blocking for M05.6 design mapping (`EVRA-DOC-597` ratified base structure); must lock before `@evra-ui/tokens` TS constant generation in M05.9. |
| Confirm `breakpoint.2xl` schema extension noted in EVRA-DOC-589 Sec. 8 | `1` | `EVRA-COMP-152` | Non-blocking for M05.6 design mapping (`EVRA-DOC-597` ratified base structure); must lock before `@evra-ui/tokens` TS constant generation in M05.9. |

## 2. Historical Alias Reconciliation Inside Upstream `v0.3.0` Specs

* Older M2.3-D sections (`16.4`/`16.6`/`16.10`) in some component files reference shorthand aliases (`surface.*`, `action.*.hover`, `--evra-button-bg`, `status.error`) drafted prior to `EVRA-DOC-588` `v1.1.0` and `EVRA-DOC-597` (`DES-PROP-008`).
* Per Section `5` preservation rules, existing M2.3-D files (`READY_FOR_REVIEW`) were **NOT** edited during `M05.6`. Instead, `M05.6` authoritatively maps every component using canonical `EVRA-DOC-588` / `591` / `592` full-word identifiers and logs that downstream component engineering reads canonical keys from `@evra-ui/tokens`.
