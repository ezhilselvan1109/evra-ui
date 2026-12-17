# Phase 05 — Layer 3 and Component Sub-Scale Proposals

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-591` |
| **Title** | Phase 05 — Layer 3 and Component Sub-Scale Proposals |
| **Version** | `1.0.0` |
| **Status** | `IN_REVIEW` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Purpose** | Evaluate DES-PROP-001–006 and additional sub-scale gaps while preserving the accepted three-layer token ownership model. |
| **Scope** | Component-local variables, icon/avatar sizing, overlays, navigation indicators, floating arrows, chart categorical colors and Native detents/springs. |
| **Related Documents** | [Governance](./00-PHASE-05-DESIGN-FOUNDATION-GOVERNANCE.md), [Token architecture](../02-architecture/14-DESIGN-TOKEN-ARCHITECTURE.md), [Global token coverage](../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/99-registers/15-M2-3D-GLOBAL-TOKEN-COVERAGE-MATRIX.md), [Decision register](../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/99-registers/20-M2-3D-DESIGN-DECISIONS-AND-PROPOSALS-REGISTER.md) |

## 1. Decision Status

All recommendations below are proposals for Maintainer review. None is ratified by this document. Layer ownership remains exactly as accepted in `EVRA-ADR-006`.

## 2. DES-PROP-001 — Layer 3 Component Variables

**Original scope:** component-local Web custom properties following `--evra-<slug>-*`, with Native local component token maps, defaulting to Layer 2.

**Recommendation:** adopt the strict grammar as a proposal, with constraints:
- Layer 3 is owned by `@evra-ui/react` and `@evra-ui/native`, never by `@evra-ui/tokens`.
- Web variables are scoped under `@layer evra` and component CSS Modules.
- Native uses typed local style-resolver maps, not CSS custom properties.
- Every override has a Layer 2 fallback.
- Public override hooks must be intentionally documented; internal variables are not automatically public API.
- No arbitrary `--evra-<slug>-*` variables without a registry entry and owning component.

Candidate grammar:
`--evra-<component-slug>-<role>`, where role is a bounded semantic role such as `bg`, `fg`, `border`, `radius`, `gap`, `icon-size`. Avoid mixing shorthand and long-form aliases.

Decision: `PROPOSED`; requires explicit Maintainer ratification.

## 3. DES-PROP-002 — Icon Sizing Scale

**Recommendation:** add a dedicated semantic icon sizing namespace `icon.size.xs|sm|md|lg|xl` rather than overloading generic spacing. Candidate values are listed in EVRA-DOC-589.

Requirements:
- icon size must align optically with adjacent text;
- decorative and informative icons must remain distinguishable;
- hit target is independent from glyph dimensions;
- components may use a documented optical correction without changing the canonical scale.

Decision: `PROPOSED`; schema extension and value ratification required.

## 4. DES-PROP-003 — Dialog / Drawer Widths and BottomSheet Detents

**Recommendation:** define `dialog.maxWidth.xs|sm|md|lg|xl|full` as semantic container constraints. On Native, define BottomSheet detents as normalized fractions of available safe content height, with a stable keyboard/safe-area policy.

Candidate detent presets: `0.25`, `0.50`, `0.90` of available height. These are candidate ratios, not fixed pixel heights. The implementation must define whether ratios represent visible sheet height or snap position and how content-height detents interact.

Decision: `PROPOSED`; requires overlay and gesture-engine review.

## 5. DES-PROP-004 — Navigation Active Indicator

**Recommendation:** define a shared `nav.indicator.thickness` semantic sizing role and a separate optical offset role. The original proposal's 2px/3px candidate must be validated against Tabs, NavBar, NavRail and BottomNavBar designs.

Web can use border/pseudo-element geometry; Native can use positioned views and `StyleSheet.hairlineWidth` where appropriate. Do not force identical physical stroke rendering across platforms.

Decision: `PROPOSED`; validate non-text contrast >= 3:1 where applicable.

## 6. DES-PROP-005 — Floating Arrow Geometry

**Recommendation:** define `overlay.arrowSize` with width/height and border alignment/offset as a structured geometry contract, rather than a single ambiguous scalar.

The contract must define:
- arrow base width;
- arrow height;
- border thickness alignment;
- corner-radius clearance;
- placement middleware interaction;
- Native coordinate adaptation.

Decision: `PROPOSED`; validate against Tooltip, Popover, Tour and any other actual consumers.

## 7. DES-PROP-006 — Chart Categorical Ramp

**Recommendation:** define `chart.1`–`chart.8` semantic roles for categorical data, paired with non-color discriminators. Light and Dark ramps require independent contrast and visual-distinguishability review.

Do not reuse success/warning/error/info colors as the entire categorical ramp. Chart patterns/markers must remain accessible in monochrome and forced-colors contexts.

Decision: `PROPOSED`; requires data visualization review and A11Y-011 decision.

## 8. Additional EVRA-DOC-579 Gaps

| Gap | Recommendation | Status |
|---|---|---|
| `avatar.size.xs..xl` | Dedicated semantic avatar scale; candidate values in EVRA-DOC-589 | PROPOSED |
| `typography.badge.xs` | Compact badge typography role; validate legibility | PROPOSED |
| BottomSheet spring presets | Named engine-specific presets; numeric values depend on selected engine | PROPOSED |
| Overlay z-index sublayers | Define portal and nested overlay order; reconcile with existing approved strata | NEEDS_REVIEW |
| Dark elevation tint | Add surface tint/luminance roles, not only black shadows | PROPOSED |

## 9. Required Ratification Record

| Proposal | Recommendation | Maintainer decision | Status |
|---|---|---|---|
| DES-PROP-001 | Adopt with bounded grammar and Layer 2 fallback | Pending | PROPOSED |
| DES-PROP-002 | Adopt dedicated icon scale | Pending | PROPOSED |
| DES-PROP-003 | Adopt width presets and normalized detents | Pending | PROPOSED |
| DES-PROP-004 | Adopt indicator thickness + optical offset | Pending | PROPOSED |
| DES-PROP-005 | Adopt structured arrow geometry | Pending | PROPOSED |
| DES-PROP-006 | Adopt 8-role ramp + redundant encodings | Pending | PROPOSED |

No Maintainer decision is inferred from authorization to evaluate these proposals.
