# Phase 04 M2.3-D — Visual State Design Standards

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-570` |
| **Title** | Phase 04 M2.3-D — Visual State Design Standards |
| **Version** | `1.0.0` |
| **Status** | `READY_FOR_REVIEW` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Design Systems Architect |
| **Reviewer** | `Ezhil` *(Maintainer Review Gate)* |
| **Purpose** | Standardize hover, focus-visible, pressed, active/selected, disabled, read-only, loading, error, open, and empty state visuals. |
| **Scope** | Binding M2.3-D design governance across `EVRA-COMP-001`–`155` (`Status: READY_FOR_REVIEW`). |
| **Related Documents** | [01-M2-3D-DESIGN-ENHANCEMENT-OVERVIEW.md](./01-M2-3D-DESIGN-ENHANCEMENT-OVERVIEW.md), [03-M2-3D-COMPONENT-DESIGN-TEMPLATE.md](./03-M2-3D-COMPONENT-DESIGN-TEMPLATE.md) |

## Change History

| Version | Date | Author | Summary of Change | Approval Status |
|---|---|---|---|---|
| `1.0.0` | `2026-12-17` | Principal Design Systems Architect | Initial M2.3-D design governance artifact atop `a835680e` (`EVRA-DOC-050` / `EVRA-ADR-006` compliant). | `READY_FOR_REVIEW` |

---
## 1. Standard Specification

Interactive states differentiate **layout-preserving visuals** (opacity, border tint, focus ring `box-shadow`/`outline` avoiding jitter!) cleanly from **explicit layout changes** (`Accordion` height, inline validation banner mounting). Focus rings ALWAYS enforce `>= 3:1` contrast & non-obscured visibility (`SC 2.4.11`); disabled states communicate inertness without falling below recognizable affordance (`opacity.disabled` + non-clickable cursor); error states ALWAYS pair color with icon/text cues (`A11Y-002`).
