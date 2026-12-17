# Phase 04 M2.3-D — Visual Anatomy Standards

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-567` |
| **Title** | Phase 04 M2.3-D — Visual Anatomy Standards |
| **Version** | `1.0.0` |
| **Status** | `READY_FOR_REVIEW` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Design Systems Architect |
| **Reviewer** | `Ezhil` *(Maintainer Review Gate)* |
| **Purpose** | Enforce uniform 14-attribute part specifications and labeled `DESIGN SPECIFICATION DIAGRAM — NOT RUNTIME RENDER` structural trees. |
| **Scope** | Binding M2.3-D design governance across `EVRA-COMP-001`–`155` (`Status: READY_FOR_REVIEW`). |
| **Related Documents** | [01-M2-3D-DESIGN-ENHANCEMENT-OVERVIEW.md](./01-M2-3D-DESIGN-ENHANCEMENT-OVERVIEW.md), [03-M2-3D-COMPONENT-DESIGN-TEMPLATE.md](./03-M2-3D-COMPONENT-DESIGN-TEMPLATE.md) |

## Change History

| Version | Date | Author | Summary of Change | Approval Status |
|---|---|---|---|---|
| `1.0.0` | `2026-12-17` | Principal Design Systems Architect | Initial M2.3-D design governance artifact atop `a835680e` (`EVRA-DOC-050` / `EVRA-ADR-006` compliant). | `READY_FOR_REVIEW` |

---
## 1. Standard Specification

All visual parts declare unique `P01..PNN` identifiers, parent containment, exact conditional visibility rules (`e.g. LoadingIndicator replaces icon slot cleanly without shifting adjacent label width`), ARIA/`importantForAccessibility` isolation for decorative graphics, and zero phantom wrapper parts on simple `C1` components.
