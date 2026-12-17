# Phase 04 M2.3-D — Design Decisions & Unresolved Proposals Register

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-584` |
| **Title** | Phase 04 M2.3-D — Design Decisions & Unresolved Proposals Register |
| **Version** | `1.1.0` |
| **Status** | `APPROVED` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Design Systems Architect & Governance Auditor |
| **Reviewer** | `Ezhil` *(Maintainer Review Gate)* |
| **Purpose** | Classify every new M2.3-D design decision strictly (`EXISTING_APPROVED_TOKEN` vs `DESIGN_PROPOSAL` vs `UNRESOLVED`) ahead of Maintainer ratification, and cross-link Phase 05 color-system resolution candidates. |
| **Scope** | All token gaps, optical sizing ratios, and Layer 3 CSS variable conventions introduced in `v0.3.0`, linked to Phase 05 `EVRA-DOC-587`–`596`. |
| **Related Documents** | [15-M2-3D-GLOBAL-TOKEN-COVERAGE-MATRIX.md](./15-M2-3D-GLOBAL-TOKEN-COVERAGE-MATRIX.md), [09-M2-3-RISK-AND-PROPOSED-DECISION-REGISTER.md](./09-M2-3-RISK-AND-PROPOSED-DECISION-REGISTER.md), [09-PHASE-05-PROPOSAL-AND-TRACEABILITY-REGISTER.md](../../../../05-foundation/09-PHASE-05-PROPOSAL-AND-TRACEABILITY-REGISTER.md) |

## Change History

| Version | Date | Author | Summary of Change | Approval Status |
|---|---|---|---|---|
| `1.0.0` | `2026-12-17` | Principal Design Systems Architect | Authored cross-component M2.3-D design deliverable (`v0.3.0`). | `READY_FOR_REVIEW` |
| `1.1.0` | `2026-12-17` | Principal Design Systems Architect | Cross-linked Phase 05 multi-hue color system candidates. | `READY_FOR_REVIEW` |
| `1.2.0` | `2026-12-17` | Maintainer | Ratified `DES-UNRES-001` and `DES-PROP-001`–`010`; see EVRA-DOC-597. | `APPROVED` |

---
## 1. Design Proposal & Unresolved Token Register

| Proposal ID | Category | Scope / Components | Classification (`Sec 5.3`) | Proposed Design Decision & Rationale | Maintainer Gate |
|---|---|---|---|---|---|
| **`DES-PROP-001`** | Layer 3 Variables | All CSS-styled Web components | **`APPROVED_DESIGN_DECISION`** | Standardize component-local `--evra-<slug>-bg/fg/border/radius/gap` variables inside `@layer evra` defaulting to `EVRA-DOC-050` semantic Layer 2 roles (`EVRA-ADR-006`) | Phase 05 Token Ratification |
| **`DES-PROP-002`** | Icon Sizing Scale | Buttons, inputs, badges, tabs, alerts | **`APPROVED_DESIGN_DECISION`** | Add `icon.size.(xs|sm|md|lg|xl)` proportional sub-scale matching label typography lines | Extend `EVRA-DOC-050` schema |
| **`DES-PROP-003`** | Dialog/Drawer Widths | `Dialog`, `AlertDialog`, `Drawer`, `BottomSheet` | **`APPROVED_DESIGN_DECISION`** | Formalize container overlay width presets (`xs`–`xl`, `full`) and RN bottom detent ratios inside `@evra-ui/tokens` | Phase 05 Overlay Tokens |
| **`DES-PROP-004`** | Navigation Active Indicator | `Tabs`, `NavBar`, `NavRail`, `BottomNavBar` | **`APPROVED_DESIGN_DECISION`** | Standardize indicator thickness token (`nav.indicator.thickness`) + optical offset for active line/pill cues (`A11Y-002`) | Phase 05 Nav Tokens |
| **`DES-PROP-005`** | Floating Arrow Geometry | `Positioner.FloatingArrow` (`Tooltip`, `Popover`, `Tour`) | **`APPROVED_DESIGN_DECISION`** | Establish proportional floating directional pointer dimensions (`overlay.arrowSize`) preventing edge mismatch against border radii | Phase 05 Positioning |
| **`DES-PROP-006`** | Chart Categorical Ramp | `ChartContainer`, `BarChart`–`PieChart`, `Sparkline` | **`APPROVED_DESIGN_DECISION`** | Define contrast-checked 8-color + pattern paired palette (`chart.1`..`8`) satisfying `A11Y-002` colorblind accessibility (`PROPOSED` Light/Dark ramp authored in `EVRA-DOC-588` `v1.1.0` Sec. `5` & `EVRA-DOC-595` Sec. `3.5`) | Phase 05 DataViz Tokens |
| **`DES-UNRES-001`** | Palette Hex & px Literals | Entire `@evra-ui/tokens` primitive layer | **`APPROVED_DESIGN_DECISION`** | Color hex candidate (`13` families × `11` shades + White/Black = `145` hexes, Brand Violet, Light/Dark `84` semantic roles) authored as **`PROPOSED`** in `EVRA-DOC-588` `v1.1.0`, `594`, `595`; typography/spacing/elevation candidates in `EVRA-DOC-589` & `590` (`EVRA-DOC-050` L36) | Maintainer `Ezhil` Visual Sign-off |
