# Phase 04 M2.3-D — Design Decisions & Unresolved Proposals Register

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-584` |
| **Title** | Phase 04 M2.3-D — Design Decisions & Unresolved Proposals Register |
| **Version** | `1.0.0` |
| **Status** | `READY_FOR_REVIEW` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Design Systems Architect & Governance Auditor |
| **Reviewer** | `Ezhil` *(Maintainer Review Gate)* |
| **Purpose** | Classify every new M2.3-D design decision strictly (`EXISTING_APPROVED_TOKEN` vs `DESIGN_PROPOSAL` vs `UNRESOLVED`) ahead of Maintainer ratification. |
| **Scope** | All token gaps, optical sizing ratios, and Layer 3 CSS variable conventions introduced in `v0.3.0`. |
| **Related Documents** | [15-M2-3D-GLOBAL-TOKEN-COVERAGE-MATRIX.md](./15-M2-3D-GLOBAL-TOKEN-COVERAGE-MATRIX.md), [09-M2-3-RISK-AND-PROPOSED-DECISION-REGISTER.md](./09-M2-3-RISK-AND-PROPOSED-DECISION-REGISTER.md) |

## Change History

| Version | Date | Author | Summary of Change | Approval Status |
|---|---|---|---|---|
| `1.0.0` | `2026-12-17` | Principal Design Systems Architect | Authored cross-component M2.3-D design deliverable (`v0.3.0`). | `READY_FOR_REVIEW` |

---
## 1. Design Proposal & Unresolved Token Register

| Proposal ID | Category | Scope / Components | Classification (`Sec 5.3`) | Proposed Design Decision & Rationale | Maintainer Gate |
|---|---|---|---|---|---|
| **`DES-PROP-001`** | Layer 3 Variables | All CSS-styled Web components | **`DESIGN_PROPOSAL`** | Standardize component-local `--evra-<slug>-bg/fg/border/radius/gap` variables inside `@layer evra` defaulting to `EVRA-DOC-050` semantic Layer 2 roles (`EVRA-ADR-006`) | Phase 05 Token Ratification |
| **`DES-PROP-002`** | Icon Sizing Scale | Buttons, inputs, badges, tabs, alerts | **`DESIGN_PROPOSAL`** | Add `icon.size.(xs|sm|md|lg|xl)` proportional sub-scale matching label typography lines | Extend `EVRA-DOC-050` schema |
| **`DES-PROP-003`** | Dialog/Drawer Widths | `Dialog`, `AlertDialog`, `Drawer`, `BottomSheet` | **`DESIGN_PROPOSAL`** | Formalize container overlay width presets (`xs`–`xl`, `full`) and RN bottom detent ratios inside `@evra-ui/tokens` | Phase 05 Overlay Tokens |
| **`DES-PROP-004`** | Navigation Active Indicator | `Tabs`, `NavBar`, `NavRail`, `BottomNavBar` | **`DESIGN_PROPOSAL`** | Standardize indicator thickness token (`nav.indicator.thickness`) + optical offset for active line/pill cues (`A11Y-002`) | Phase 05 Nav Tokens |
| **`DES-PROP-005`** | Floating Arrow Geometry | `Positioner.FloatingArrow` (`Tooltip`, `Popover`, `Tour`) | **`DESIGN_PROPOSAL`** | Establish proportional floating directional pointer dimensions (`overlay.arrowSize`) preventing edge mismatch against border radii | Phase 05 Positioning |
| **`DES-PROP-006`** | Chart Categorical Ramp | `ChartContainer`, `BarChart`–`PieChart`, `Sparkline` | **`DESIGN_PROPOSAL`** | Define contrast-checked 8-color + pattern paired palette (`chart.1`..`8`) satisfying `A11Y-002` colorblind accessibility | Phase 05 DataViz Tokens |
| **`DES-UNRES-001`** | Palette Hex & px Literals | Entire `@evra-ui/tokens` primitive layer | **`UNRESOLVED`** | Exact visual brand hex values, numeric rem/px spacing curve (`0..N`), & font family choices intentionally await Phase 05 foundation palette authoring (`EVRA-DOC-050` L36) | Maintainer `Ezhil` Visual Sign-off |
