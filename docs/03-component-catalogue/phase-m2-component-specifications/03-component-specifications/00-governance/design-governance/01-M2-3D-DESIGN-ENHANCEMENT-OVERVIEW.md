# Phase 04 M2.3-D — Deep Component Design Specification Overview

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-564` |
| **Title** | Phase 04 M2.3-D — Deep Component Design Specification Overview |
| **Version** | `1.0.0` |
| **Status** | `READY_FOR_REVIEW` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Design Systems Architect |
| **Reviewer** | `Ezhil` *(Maintainer Review Gate)* |
| **Purpose** | Define principles, scope, decision classification taxonomy, and lifecycle ceiling for upgrading all 155 EVRA UI specifications from `v0.2.0` to `v0.3.0` (`Engineering + Design`). |
| **Scope** | Additive `## 16. Component Design Specification` across `EVRA-COMP-001`–`155` plus cross-component design governance. |
| **Related Documents** | [02-M2-3D-DESIGN-SPECIFICATION-METHODOLOGY.md](./02-M2-3D-DESIGN-SPECIFICATION-METHODOLOGY.md), [03-M2-3D-COMPONENT-DESIGN-TEMPLATE.md](./03-M2-3D-COMPONENT-DESIGN-TEMPLATE.md), [14-DESIGN-TOKEN-ARCHITECTURE.md](../../../../../02-architecture/14-DESIGN-TOKEN-ARCHITECTURE.md) |

## Change History

| Version | Date | Author | Summary of Change | Approval Status |
|---|---|---|---|---|
| `1.0.0` | `2026-12-17` | Principal Design Systems Architect | Initial M2.3-D design governance artifact atop `a835680e` (`EVRA-DOC-050` / `EVRA-ADR-006` compliant). | `READY_FOR_REVIEW` |

---
## 1. Milestone Intent & Non-Invasive Enhancement Boundary

**Milestone `M2.3-D`** extends EVRA UI's `v0.2.0` engineering specifications (`EVRA-COMP-001`–`155`) into unified **`v0.3.0` Engineering + Design Specifications** without altering frozen Phase 00–03 baselines (`dbf28327`), canonical component identities (`155`), architecture tiers (`35` / `33` / `87`), platform splits (`136` / `15` / `4`), RSC boundaries (`35` / `120`), or Phase 01 requirements (`186` IDs).

## 2. Fifteen Binding Design Specification Principles

1. **Explicit Design Intent:** Clarify what the component represents visually and when alternative components win.
2. **Component-Specific Visual Anatomy:** Every visual part (`Root`, `Trigger`, `Track`, `Indicator`, `Label`, `Content`) carries exact structural, alignment, spacing, and visibility duties (`0` decorative fake parts).
3. **Deterministic Layout & Geometry:** Define flex/grid flow, sizing bounds, clipping, and overflow via approved `EVRA-DOC-050` semantic tokens.
4. **Meaningful Variant Distinctions:** Omit variants when a component needs only one structural surface (`Box`, `Portal`, `FocusScope`).
5. **Domain-Accurate Sizing Models:** Apply component-appropriate scaling (input control heights vs `Avatar` diameters vs `Table` density vs `Dialog` max-widths vs non-sized infrastructure).
6. **Complete Visual State Coverage:** Document only truly applicable interactive/lifecycle visual states (`12`-column state contract).
7. **Responsive Clarity:** Map layout mutations cleanly across approved `xs`–`xl` breakpoints (`EVRA-DOC-050`).
8. **Authentic Cross-Platform Adaptation:** Web CSS Modules + `@layer evra` vars vs Native `StyleSheet`, touch ripples, iOS `shadow*`/Android `elevation`, and `SafeAreaContainer` insets — never force CSS rules onto Native.
9. **Zero Arbitrary Values:** Flag every unapproved spacing/ratio/dimension cleanly as `DESIGN_PROPOSAL` instead of inventing hardcoded hex colors or pixel magic numbers.
10. **Strict Decision Attribution (`Section 5.3`):** Classify every visual choice using only:
    * `EXISTING_APPROVED_TOKEN` (`EVRA-DOC-050`, `EVRA-ADR-006`)
    * `EXISTING_APPROVED_CONTRACT` (`EVRA-ADR-001`–`011`, `EVRA-DOC-147`–`386`)
    * `SOURCE_DERIVED` (`SRC-002`, `SRC-003`)
    * `DESIGN_PROPOSAL` *(pending Maintainer visual token/design sign-off)*
    * `UNRESOLVED` *(open design question blocking final visual lock)*
11. **Integrated Accessibility:** Embed WCAG `2.2 AA`, SC `2.4.11`/`2.5.7`/`2.5.8`, `A11Y-002` non-color pairs, and `A11Y-016`/`018` touch/scaling inside anatomy and states.
12. **Compound Preservation:** Honor all `9` frozen parent-owned subcomponents (`EVRA-DOC-370`) without creating spurious package exports.
13. **Accurate Visual Diagrams:** Label every Mermaid/ASCII diagram `DESIGN SPECIFICATION DIAGRAM — NOT RUNTIME RENDER`.
14. **Aligned Examples:** Every Section `16.15` JSX example must compile cleanly against Section `4` props without invented attributes.
15. **Maintainer Status Ceiling:** Maximum lifecycle status remains **`READY_FOR_REVIEW`** (`EVRA-DOC-152`).
