# Phase 04 M2.3-D — Variant and Size Standards

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-569` |
| **Title** | Phase 04 M2.3-D — Variant and Size Standards |
| **Version** | `1.0.0` |
| **Status** | `READY_FOR_REVIEW` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Design Systems Architect |
| **Reviewer** | `Ezhil` *(Maintainer Review Gate)* |
| **Purpose** | Align visual hierarchy variants and domain-appropriate size/density matrices across all 155 EVRA UI components. |
| **Scope** | Binding M2.3-D design governance across `EVRA-COMP-001`–`155` (`Status: READY_FOR_REVIEW`). |
| **Related Documents** | [01-M2-3D-DESIGN-ENHANCEMENT-OVERVIEW.md](./01-M2-3D-DESIGN-ENHANCEMENT-OVERVIEW.md), [03-M2-3D-COMPONENT-DESIGN-TEMPLATE.md](./03-M2-3D-COMPONENT-DESIGN-TEMPLATE.md) |

## Change History

| Version | Date | Author | Summary of Change | Approval Status |
|---|---|---|---|---|
| `1.0.0` | `2026-12-17` | Principal Design Systems Architect | Initial M2.3-D design governance artifact atop `a835680e` (`EVRA-DOC-050` / `EVRA-ADR-006` compliant). | `READY_FOR_REVIEW` |

---
## 1. Standard Specification

Action & interactive triggers share unified visual hierarchy weights (`solid` = primary CTA, `soft` = balanced secondary emphasis, `outline` = bordered alternate, `ghost` = low-noise inline/toolbar trigger). Sizes separate **Interactive Control Heights** (`control.height.sm|md|lg`), **Container/Dialog Widths** (`sm|md|lg|xl|full`), **Collection Density** (`compact|normal|comfortable`), **Icon/Avatar Diameters** (`xs..xl`), and **Size-Agnostic Infra** (`None`).
