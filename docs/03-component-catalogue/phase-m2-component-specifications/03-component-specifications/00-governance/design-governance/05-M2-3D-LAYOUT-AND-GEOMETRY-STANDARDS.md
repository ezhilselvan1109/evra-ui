# Phase 04 M2.3-D — Layout and Geometry Standards

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-568` |
| **Title** | Phase 04 M2.3-D — Layout and Geometry Standards |
| **Version** | `1.0.0` |
| **Status** | `READY_FOR_REVIEW` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Design Systems Architect |
| **Reviewer** | `Ezhil` *(Maintainer Review Gate)* |
| **Purpose** | Define cross-platform CSS box-model, React Native Yoga flex defaults, overflow clipping, and `zIndex` stacking conventions. |
| **Scope** | Binding M2.3-D design governance across `EVRA-COMP-001`–`155` (`Status: READY_FOR_REVIEW`). |
| **Related Documents** | [01-M2-3D-DESIGN-ENHANCEMENT-OVERVIEW.md](./01-M2-3D-DESIGN-ENHANCEMENT-OVERVIEW.md), [03-M2-3D-COMPONENT-DESIGN-TEMPLATE.md](./03-M2-3D-COMPONENT-DESIGN-TEMPLATE.md) |

## Change History

| Version | Date | Author | Summary of Change | Approval Status |
|---|---|---|---|---|
| `1.0.0` | `2026-12-17` | Principal Design Systems Architect | Initial M2.3-D design governance artifact atop `a835680e` (`EVRA-DOC-050` / `EVRA-ADR-006` compliant). | `READY_FOR_REVIEW` |

---
## 1. Standard Specification

Root layout surfaces use CSS Flexbox/Grid on Web inside `@layer evra` and Yoga `View` flex rules on React Native (notably `flexDirection: 'column'` default awareness!). Intrinsic sizing prevents horizontal page overflow (`>= 320px` compact mobile reflow), optical padding keeps icons vertically centered (`leading/trailing` icon symmetry), and floating overlays layer exclusively via `EVRA-DOC-050` `zIndex` roles (`sticky < dropdown < overlay < modal < toast`).
