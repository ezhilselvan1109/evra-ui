# Layer 2 Semantic Token Dependency Matrix

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-608` |
| **Title** | Layer 2 Semantic Token Dependency Matrix |
| **Version** | `1.0.1` |
| **Status** | `APPROVED` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Design Systems Architect & Token Mapping Lead |
| **Reviewer** | `Ezhil` *(Maintainer Review Gate; authoritative approvals via `EVRA-DOC-597`)* |
| **Purpose** | Provide a complete reverse-dependency index mapping every approved Layer 2 semantic token (`182` distinct roles across Color, Typography, Spacing, Sizing, Radius, Border, Elevation/ZIndex, and Motion) to its consuming canonical components (`0` orphan semantic roles). |
| **Scope** | All `182` Layer 2 semantic tokens across `EVRA-COMP-001`–`155`. |
| **Related Documents** | [01-COLOR-PALETTE-AND-SEMANTIC-TOKENS.md](../01-COLOR-PALETTE-AND-SEMANTIC-TOKENS.md), [02-TYPOGRAPHY-SPACING-AND-LAYOUT-SCALES.md](../02-TYPOGRAPHY-SPACING-AND-LAYOUT-SCALES.md), [03-ELEVATION-MOTION-AND-ACCESSIBILITY-MATRIX.md](../03-ELEVATION-MOTION-AND-ACCESSIBILITY-MATRIX.md) |

## Change History

| Version | Date | Author | Summary of Change | Approval Status |
|---|---|---|---|---|
| `1.0.0` | `2026-12-17` | Principal Design Systems Architect | Authored M05.6 component token mapping deliverable atop `EVRA-DOC-597` (`db12c9f`). | `IN_REVIEW` |
| `1.0.1` | `2026-12-17` | Documentation Governance Engineer *(Maintainer Authority: Ezhil)* | Promoted `IN_REVIEW` -> `APPROVED` under `DEC-P5-M058-001` (`ACCEPT_M05_8_CLOSURE`, [`EVRA-DOC-625`](../16-PHASE-05-MAINTAINER-FINAL-DECISION-RECORD.md)); technical content, carried scalar notes, technical risks, and `NOT_TESTED` runtime gates preserved. | `APPROVED` |

---
| Layer 2 Token | Domain Category | Consumer Count | Consuming Components (`EVRA-COMP-*`) |
|---|---|---:|---|
| `avatar.size.lg` | Sizing/Geometry | `2` | `EVRA-COMP-064`, `EVRA-COMP-065` |
| `avatar.size.md` | Sizing/Geometry | `2` | `EVRA-COMP-064`, `EVRA-COMP-065` |
| `avatar.size.sm` | Sizing/Geometry | `2` | `EVRA-COMP-064`, `EVRA-COMP-065` |
| `avatar.size.xl` | Sizing/Geometry | `2` | `EVRA-COMP-064`, `EVRA-COMP-065` |
| `avatar.size.xs` | Sizing/Geometry | `2` | `EVRA-COMP-064`, `EVRA-COMP-065` |
| `body.lg` | Typography | `2` | `EVRA-COMP-006`, `EVRA-COMP-009` |
| `body.md` | Typography | `57` | `EVRA-COMP-006`, `EVRA-COMP-009`, `EVRA-COMP-010`, `EVRA-COMP-025`, `EVRA-COMP-026`, `EVRA-COMP-027`, `EVRA-COMP-028`, `EVRA-COMP-029`, `EVRA-COMP-030`, `EVRA-COMP-031`, `EVRA-COMP-039`, `EVRA-COMP-040` *(+45 more)* |
| `body.sm` | Typography | `69` | `EVRA-COMP-006`, `EVRA-COMP-025`, `EVRA-COMP-026`, `EVRA-COMP-027`, `EVRA-COMP-028`, `EVRA-COMP-029`, `EVRA-COMP-030`, `EVRA-COMP-031`, `EVRA-COMP-032`, `EVRA-COMP-033`, `EVRA-COMP-034`, `EVRA-COMP-035` *(+57 more)* |
| `border.width.default` | Border | `105` | `EVRA-COMP-001`, `EVRA-COMP-008`, `EVRA-COMP-011`, `EVRA-COMP-012`, `EVRA-COMP-013`, `EVRA-COMP-014`, `EVRA-COMP-015`, `EVRA-COMP-017`, `EVRA-COMP-018`, `EVRA-COMP-024`, `EVRA-COMP-025`, `EVRA-COMP-026` *(+93 more)* |
| `border.width.hairline` | Border | `57` | `EVRA-COMP-017`, `EVRA-COMP-018`, `EVRA-COMP-053`, `EVRA-COMP-054`, `EVRA-COMP-055`, `EVRA-COMP-056`, `EVRA-COMP-057`, `EVRA-COMP-058`, `EVRA-COMP-059`, `EVRA-COMP-060`, `EVRA-COMP-061`, `EVRA-COMP-062` *(+45 more)* |
| `border.width.strong` | Border | `48` | `EVRA-COMP-009`, `EVRA-COMP-025`, `EVRA-COMP-026`, `EVRA-COMP-027`, `EVRA-COMP-028`, `EVRA-COMP-029`, `EVRA-COMP-030`, `EVRA-COMP-031`, `EVRA-COMP-032`, `EVRA-COMP-033`, `EVRA-COMP-034`, `EVRA-COMP-035` *(+36 more)* |
| `bottomSheet.detents` | Sizing/Geometry | `3` | `EVRA-COMP-106`, `EVRA-COMP-107`, `EVRA-COMP-108` |
| `bottomSheet.spring.gentle` | Motion/Opacity | `3` | `EVRA-COMP-106`, `EVRA-COMP-107`, `EVRA-COMP-108` |
| `bottomSheet.spring.snappy` | Motion/Opacity | `3` | `EVRA-COMP-106`, `EVRA-COMP-107`, `EVRA-COMP-108` |
| `bottomSheet.spring.standard` | Motion/Opacity | `3` | `EVRA-COMP-106`, `EVRA-COMP-107`, `EVRA-COMP-108` |
| `breakpoint.2xl` | Spacing/Breakpoint | `2` | `EVRA-COMP-112`, `EVRA-COMP-152` |
| `breakpoint.lg` | Spacing/Breakpoint | `9` | `EVRA-COMP-102`, `EVRA-COMP-105`, `EVRA-COMP-109`, `EVRA-COMP-110`, `EVRA-COMP-111`, `EVRA-COMP-112`, `EVRA-COMP-113`, `EVRA-COMP-114`, `EVRA-COMP-152` |
| `breakpoint.md` | Spacing/Breakpoint | `9` | `EVRA-COMP-102`, `EVRA-COMP-105`, `EVRA-COMP-109`, `EVRA-COMP-110`, `EVRA-COMP-111`, `EVRA-COMP-112`, `EVRA-COMP-113`, `EVRA-COMP-114`, `EVRA-COMP-152` |
| `breakpoint.sm` | Spacing/Breakpoint | `2` | `EVRA-COMP-112`, `EVRA-COMP-152` |
| `breakpoint.xl` | Spacing/Breakpoint | `2` | `EVRA-COMP-112`, `EVRA-COMP-152` |
| `breakpoint.xs` | Spacing/Breakpoint | `1` | `EVRA-COMP-152` |
| `caption` | Typography | `53` | `EVRA-COMP-006`, `EVRA-COMP-009`, `EVRA-COMP-020`, `EVRA-COMP-022`, `EVRA-COMP-023`, `EVRA-COMP-039`, `EVRA-COMP-040`, `EVRA-COMP-041`, `EVRA-COMP-042`, `EVRA-COMP-043`, `EVRA-COMP-044`, `EVRA-COMP-045` *(+41 more)* |
| `code` | Typography | `7` | `EVRA-COMP-008`, `EVRA-COMP-120`, `EVRA-COMP-121`, `EVRA-COMP-122`, `EVRA-COMP-123`, `EVRA-COMP-124`, `EVRA-COMP-125` |
| `color.action.primary.background` | Color | `12` | `EVRA-COMP-011`, `EVRA-COMP-012`, `EVRA-COMP-013`, `EVRA-COMP-014`, `EVRA-COMP-015`, `EVRA-COMP-092`, `EVRA-COMP-093`, `EVRA-COMP-095`, `EVRA-COMP-100`, `EVRA-COMP-117`, `EVRA-COMP-132`, `EVRA-COMP-146` |
| `color.action.primary.backgroundHover` | Color | `5` | `EVRA-COMP-011`, `EVRA-COMP-012`, `EVRA-COMP-013`, `EVRA-COMP-014`, `EVRA-COMP-015` |
| `color.action.primary.backgroundPressed` | Color | `5` | `EVRA-COMP-011`, `EVRA-COMP-012`, `EVRA-COMP-013`, `EVRA-COMP-014`, `EVRA-COMP-015` |
| `color.action.primary.border` | Color | `5` | `EVRA-COMP-011`, `EVRA-COMP-012`, `EVRA-COMP-013`, `EVRA-COMP-014`, `EVRA-COMP-015` |
| `color.action.primary.foreground` | Color | `6` | `EVRA-COMP-011`, `EVRA-COMP-012`, `EVRA-COMP-013`, `EVRA-COMP-014`, `EVRA-COMP-015`, `EVRA-COMP-146` |
| `color.action.secondary.background` | Color | `7` | `EVRA-COMP-011`, `EVRA-COMP-012`, `EVRA-COMP-013`, `EVRA-COMP-014`, `EVRA-COMP-015`, `EVRA-COMP-080`, `EVRA-COMP-081` |
| `color.action.secondary.backgroundHover` | Color | `6` | `EVRA-COMP-011`, `EVRA-COMP-012`, `EVRA-COMP-013`, `EVRA-COMP-014`, `EVRA-COMP-015`, `EVRA-COMP-108` |
| `color.action.secondary.backgroundPressed` | Color | `5` | `EVRA-COMP-011`, `EVRA-COMP-012`, `EVRA-COMP-013`, `EVRA-COMP-014`, `EVRA-COMP-015` |
| `color.action.secondary.border` | Color | `5` | `EVRA-COMP-011`, `EVRA-COMP-012`, `EVRA-COMP-013`, `EVRA-COMP-014`, `EVRA-COMP-015` |
| `color.action.secondary.foreground` | Color | `7` | `EVRA-COMP-011`, `EVRA-COMP-012`, `EVRA-COMP-013`, `EVRA-COMP-014`, `EVRA-COMP-015`, `EVRA-COMP-080`, `EVRA-COMP-081` |
| `color.action.subtle.background` | Color | `7` | `EVRA-COMP-011`, `EVRA-COMP-012`, `EVRA-COMP-013`, `EVRA-COMP-014`, `EVRA-COMP-015`, `EVRA-COMP-122`, `EVRA-COMP-123` |
| `color.action.subtle.backgroundHover` | Color | `5` | `EVRA-COMP-011`, `EVRA-COMP-012`, `EVRA-COMP-013`, `EVRA-COMP-014`, `EVRA-COMP-015` |
| `color.action.subtle.backgroundPressed` | Color | `5` | `EVRA-COMP-011`, `EVRA-COMP-012`, `EVRA-COMP-013`, `EVRA-COMP-014`, `EVRA-COMP-015` |
| `color.action.subtle.foreground` | Color | `7` | `EVRA-COMP-011`, `EVRA-COMP-012`, `EVRA-COMP-013`, `EVRA-COMP-014`, `EVRA-COMP-015`, `EVRA-COMP-122`, `EVRA-COMP-123` |
| `color.border.brand` | Color | `49` | `EVRA-COMP-009`, `EVRA-COMP-025`, `EVRA-COMP-026`, `EVRA-COMP-027`, `EVRA-COMP-028`, `EVRA-COMP-029`, `EVRA-COMP-030`, `EVRA-COMP-031`, `EVRA-COMP-039`, `EVRA-COMP-040`, `EVRA-COMP-041`, `EVRA-COMP-042` *(+37 more)* |
| `color.border.default` | Color | `81` | `EVRA-COMP-001`, `EVRA-COMP-025`, `EVRA-COMP-026`, `EVRA-COMP-027`, `EVRA-COMP-028`, `EVRA-COMP-029`, `EVRA-COMP-030`, `EVRA-COMP-031`, `EVRA-COMP-032`, `EVRA-COMP-033`, `EVRA-COMP-034`, `EVRA-COMP-035` *(+69 more)* |
| `color.border.disabled` | Color | `18` | `EVRA-COMP-025`, `EVRA-COMP-026`, `EVRA-COMP-027`, `EVRA-COMP-028`, `EVRA-COMP-029`, `EVRA-COMP-030`, `EVRA-COMP-031`, `EVRA-COMP-032`, `EVRA-COMP-033`, `EVRA-COMP-034`, `EVRA-COMP-035`, `EVRA-COMP-036` *(+6 more)* |
| `color.border.strong` | Color | `34` | `EVRA-COMP-017`, `EVRA-COMP-025`, `EVRA-COMP-026`, `EVRA-COMP-027`, `EVRA-COMP-028`, `EVRA-COMP-029`, `EVRA-COMP-030`, `EVRA-COMP-031`, `EVRA-COMP-032`, `EVRA-COMP-033`, `EVRA-COMP-034`, `EVRA-COMP-035` *(+22 more)* |
| `color.border.subtle` | Color | `75` | `EVRA-COMP-001`, `EVRA-COMP-008`, `EVRA-COMP-015`, `EVRA-COMP-017`, `EVRA-COMP-018`, `EVRA-COMP-024`, `EVRA-COMP-039`, `EVRA-COMP-040`, `EVRA-COMP-041`, `EVRA-COMP-042`, `EVRA-COMP-043`, `EVRA-COMP-044` *(+63 more)* |
| `color.chart.1` | Color | `8` | `EVRA-COMP-082`, `EVRA-COMP-083`, `EVRA-COMP-084`, `EVRA-COMP-085`, `EVRA-COMP-086`, `EVRA-COMP-087`, `EVRA-COMP-117`, `EVRA-COMP-132` |
| `color.chart.2` | Color | `8` | `EVRA-COMP-082`, `EVRA-COMP-083`, `EVRA-COMP-084`, `EVRA-COMP-085`, `EVRA-COMP-086`, `EVRA-COMP-087`, `EVRA-COMP-117`, `EVRA-COMP-132` |
| `color.chart.3` | Color | `8` | `EVRA-COMP-082`, `EVRA-COMP-083`, `EVRA-COMP-084`, `EVRA-COMP-085`, `EVRA-COMP-086`, `EVRA-COMP-087`, `EVRA-COMP-117`, `EVRA-COMP-132` |
| `color.chart.4` | Color | `8` | `EVRA-COMP-082`, `EVRA-COMP-083`, `EVRA-COMP-084`, `EVRA-COMP-085`, `EVRA-COMP-086`, `EVRA-COMP-087`, `EVRA-COMP-117`, `EVRA-COMP-132` |
| `color.chart.5` | Color | `6` | `EVRA-COMP-082`, `EVRA-COMP-083`, `EVRA-COMP-084`, `EVRA-COMP-085`, `EVRA-COMP-086`, `EVRA-COMP-087` |
| `color.chart.6` | Color | `6` | `EVRA-COMP-082`, `EVRA-COMP-083`, `EVRA-COMP-084`, `EVRA-COMP-085`, `EVRA-COMP-086`, `EVRA-COMP-087` |
| `color.chart.7` | Color | `6` | `EVRA-COMP-082`, `EVRA-COMP-083`, `EVRA-COMP-084`, `EVRA-COMP-085`, `EVRA-COMP-086`, `EVRA-COMP-087` |
| `color.chart.8` | Color | `6` | `EVRA-COMP-082`, `EVRA-COMP-083`, `EVRA-COMP-084`, `EVRA-COMP-085`, `EVRA-COMP-086`, `EVRA-COMP-087` |
| `color.chart.axis` | Color | `6` | `EVRA-COMP-082`, `EVRA-COMP-083`, `EVRA-COMP-084`, `EVRA-COMP-085`, `EVRA-COMP-086`, `EVRA-COMP-087` |
| `color.chart.grid` | Color | `6` | `EVRA-COMP-082`, `EVRA-COMP-083`, `EVRA-COMP-084`, `EVRA-COMP-085`, `EVRA-COMP-086`, `EVRA-COMP-087` |
| `color.focus.ring` | Color | `97` | `EVRA-COMP-011`, `EVRA-COMP-012`, `EVRA-COMP-013`, `EVRA-COMP-014`, `EVRA-COMP-015`, `EVRA-COMP-025`, `EVRA-COMP-026`, `EVRA-COMP-027`, `EVRA-COMP-028`, `EVRA-COMP-029`, `EVRA-COMP-030`, `EVRA-COMP-031` *(+85 more)* |
| `color.focus.ringOffset` | Color | `24` | `EVRA-COMP-011`, `EVRA-COMP-012`, `EVRA-COMP-013`, `EVRA-COMP-014`, `EVRA-COMP-015`, `EVRA-COMP-025`, `EVRA-COMP-026`, `EVRA-COMP-027`, `EVRA-COMP-028`, `EVRA-COMP-029`, `EVRA-COMP-030`, `EVRA-COMP-031` *(+12 more)* |
| `color.overlay.scrimBase` | Color | `12` | `EVRA-COMP-080`, `EVRA-COMP-081`, `EVRA-COMP-095`, `EVRA-COMP-096`, `EVRA-COMP-097`, `EVRA-COMP-099`, `EVRA-COMP-106`, `EVRA-COMP-107`, `EVRA-COMP-108`, `EVRA-COMP-119`, `EVRA-COMP-130`, `EVRA-COMP-139` |
| `color.overlay.tooltipBackground` | Color | `7` | `EVRA-COMP-082`, `EVRA-COMP-083`, `EVRA-COMP-084`, `EVRA-COMP-085`, `EVRA-COMP-086`, `EVRA-COMP-087`, `EVRA-COMP-098` |
| `color.overlay.tooltipBorder` | Color | `7` | `EVRA-COMP-082`, `EVRA-COMP-083`, `EVRA-COMP-084`, `EVRA-COMP-085`, `EVRA-COMP-086`, `EVRA-COMP-087`, `EVRA-COMP-098` |
| `color.overlay.tooltipForeground` | Color | `7` | `EVRA-COMP-082`, `EVRA-COMP-083`, `EVRA-COMP-084`, `EVRA-COMP-085`, `EVRA-COMP-086`, `EVRA-COMP-087`, `EVRA-COMP-098` |
| `color.selection.background` | Color | `46` | `EVRA-COMP-010`, `EVRA-COMP-013`, `EVRA-COMP-039`, `EVRA-COMP-040`, `EVRA-COMP-041`, `EVRA-COMP-042`, `EVRA-COMP-043`, `EVRA-COMP-044`, `EVRA-COMP-045`, `EVRA-COMP-046`, `EVRA-COMP-048`, `EVRA-COMP-049` *(+34 more)* |
| `color.selection.backgroundStrong` | Color | `52` | `EVRA-COMP-013`, `EVRA-COMP-032`, `EVRA-COMP-033`, `EVRA-COMP-034`, `EVRA-COMP-035`, `EVRA-COMP-036`, `EVRA-COMP-037`, `EVRA-COMP-038`, `EVRA-COMP-039`, `EVRA-COMP-040`, `EVRA-COMP-041`, `EVRA-COMP-042` *(+40 more)* |
| `color.selection.border` | Color | `4` | `EVRA-COMP-013`, `EVRA-COMP-066`, `EVRA-COMP-067`, `EVRA-COMP-068` |
| `color.selection.foreground` | Color | `46` | `EVRA-COMP-010`, `EVRA-COMP-013`, `EVRA-COMP-039`, `EVRA-COMP-040`, `EVRA-COMP-041`, `EVRA-COMP-042`, `EVRA-COMP-043`, `EVRA-COMP-044`, `EVRA-COMP-045`, `EVRA-COMP-046`, `EVRA-COMP-048`, `EVRA-COMP-049` *(+34 more)* |
| `color.selection.foregroundStrong` | Color | `47` | `EVRA-COMP-013`, `EVRA-COMP-032`, `EVRA-COMP-033`, `EVRA-COMP-034`, `EVRA-COMP-035`, `EVRA-COMP-036`, `EVRA-COMP-037`, `EVRA-COMP-038`, `EVRA-COMP-039`, `EVRA-COMP-040`, `EVRA-COMP-041`, `EVRA-COMP-042` *(+35 more)* |
| `color.status.danger.background` | Color | `8` | `EVRA-COMP-066`, `EVRA-COMP-067`, `EVRA-COMP-068`, `EVRA-COMP-088`, `EVRA-COMP-089`, `EVRA-COMP-090`, `EVRA-COMP-101`, `EVRA-COMP-124` |
| `color.status.danger.backgroundHover` | Color | `9` | `EVRA-COMP-011`, `EVRA-COMP-012`, `EVRA-COMP-013`, `EVRA-COMP-014`, `EVRA-COMP-015`, `EVRA-COMP-088`, `EVRA-COMP-089`, `EVRA-COMP-090`, `EVRA-COMP-101` |
| `color.status.danger.backgroundPressed` | Color | `5` | `EVRA-COMP-011`, `EVRA-COMP-012`, `EVRA-COMP-013`, `EVRA-COMP-014`, `EVRA-COMP-015` |
| `color.status.danger.backgroundSolid` | Color | `10` | `EVRA-COMP-011`, `EVRA-COMP-012`, `EVRA-COMP-013`, `EVRA-COMP-014`, `EVRA-COMP-015`, `EVRA-COMP-060`, `EVRA-COMP-066`, `EVRA-COMP-067`, `EVRA-COMP-068`, `EVRA-COMP-097` |
| `color.status.danger.border` | Color | `34` | `EVRA-COMP-025`, `EVRA-COMP-026`, `EVRA-COMP-027`, `EVRA-COMP-028`, `EVRA-COMP-029`, `EVRA-COMP-030`, `EVRA-COMP-031`, `EVRA-COMP-032`, `EVRA-COMP-033`, `EVRA-COMP-034`, `EVRA-COMP-035`, `EVRA-COMP-036` *(+22 more)* |
| `color.status.danger.foreground` | Color | `35` | `EVRA-COMP-020`, `EVRA-COMP-023`, `EVRA-COMP-025`, `EVRA-COMP-026`, `EVRA-COMP-027`, `EVRA-COMP-028`, `EVRA-COMP-029`, `EVRA-COMP-030`, `EVRA-COMP-031`, `EVRA-COMP-039`, `EVRA-COMP-040`, `EVRA-COMP-041` *(+23 more)* |
| `color.status.danger.foregroundSolid` | Color | `10` | `EVRA-COMP-011`, `EVRA-COMP-012`, `EVRA-COMP-013`, `EVRA-COMP-014`, `EVRA-COMP-015`, `EVRA-COMP-060`, `EVRA-COMP-066`, `EVRA-COMP-067`, `EVRA-COMP-068`, `EVRA-COMP-097` |
| `color.status.danger.icon` | Color | `9` | `EVRA-COMP-016`, `EVRA-COMP-021`, `EVRA-COMP-023`, `EVRA-COMP-048`, `EVRA-COMP-049`, `EVRA-COMP-088`, `EVRA-COMP-089`, `EVRA-COMP-090`, `EVRA-COMP-101` |
| `color.status.info.background` | Color | `7` | `EVRA-COMP-066`, `EVRA-COMP-067`, `EVRA-COMP-068`, `EVRA-COMP-088`, `EVRA-COMP-089`, `EVRA-COMP-090`, `EVRA-COMP-101` |
| `color.status.info.backgroundHover` | Color | `4` | `EVRA-COMP-088`, `EVRA-COMP-089`, `EVRA-COMP-090`, `EVRA-COMP-101` |
| `color.status.info.backgroundSolid` | Color | `3` | `EVRA-COMP-066`, `EVRA-COMP-067`, `EVRA-COMP-068` |
| `color.status.info.border` | Color | `4` | `EVRA-COMP-088`, `EVRA-COMP-089`, `EVRA-COMP-090`, `EVRA-COMP-101` |
| `color.status.info.foreground` | Color | `7` | `EVRA-COMP-066`, `EVRA-COMP-067`, `EVRA-COMP-068`, `EVRA-COMP-088`, `EVRA-COMP-089`, `EVRA-COMP-090`, `EVRA-COMP-101` |
| `color.status.info.foregroundSolid` | Color | `3` | `EVRA-COMP-066`, `EVRA-COMP-067`, `EVRA-COMP-068` |
| `color.status.info.icon` | Color | `5` | `EVRA-COMP-016`, `EVRA-COMP-088`, `EVRA-COMP-089`, `EVRA-COMP-090`, `EVRA-COMP-101` |
| `color.status.success.background` | Color | `8` | `EVRA-COMP-066`, `EVRA-COMP-067`, `EVRA-COMP-068`, `EVRA-COMP-088`, `EVRA-COMP-089`, `EVRA-COMP-090`, `EVRA-COMP-101`, `EVRA-COMP-124` |
| `color.status.success.backgroundHover` | Color | `4` | `EVRA-COMP-088`, `EVRA-COMP-089`, `EVRA-COMP-090`, `EVRA-COMP-101` |
| `color.status.success.backgroundSolid` | Color | `4` | `EVRA-COMP-060`, `EVRA-COMP-066`, `EVRA-COMP-067`, `EVRA-COMP-068` |
| `color.status.success.border` | Color | `17` | `EVRA-COMP-025`, `EVRA-COMP-026`, `EVRA-COMP-027`, `EVRA-COMP-028`, `EVRA-COMP-029`, `EVRA-COMP-030`, `EVRA-COMP-031`, `EVRA-COMP-047`, `EVRA-COMP-050`, `EVRA-COMP-051`, `EVRA-COMP-052`, `EVRA-COMP-088` *(+5 more)* |
| `color.status.success.foreground` | Color | `11` | `EVRA-COMP-048`, `EVRA-COMP-049`, `EVRA-COMP-066`, `EVRA-COMP-067`, `EVRA-COMP-068`, `EVRA-COMP-070`, `EVRA-COMP-088`, `EVRA-COMP-089`, `EVRA-COMP-090`, `EVRA-COMP-101`, `EVRA-COMP-124` |
| `color.status.success.foregroundSolid` | Color | `4` | `EVRA-COMP-060`, `EVRA-COMP-066`, `EVRA-COMP-067`, `EVRA-COMP-068` |
| `color.status.success.icon` | Color | `7` | `EVRA-COMP-016`, `EVRA-COMP-048`, `EVRA-COMP-049`, `EVRA-COMP-088`, `EVRA-COMP-089`, `EVRA-COMP-090`, `EVRA-COMP-101` |
| `color.status.warning.background` | Color | `7` | `EVRA-COMP-066`, `EVRA-COMP-067`, `EVRA-COMP-068`, `EVRA-COMP-088`, `EVRA-COMP-089`, `EVRA-COMP-090`, `EVRA-COMP-101` |
| `color.status.warning.backgroundHover` | Color | `4` | `EVRA-COMP-088`, `EVRA-COMP-089`, `EVRA-COMP-090`, `EVRA-COMP-101` |
| `color.status.warning.backgroundSolid` | Color | `3` | `EVRA-COMP-066`, `EVRA-COMP-067`, `EVRA-COMP-068` |
| `color.status.warning.border` | Color | `7` | `EVRA-COMP-033`, `EVRA-COMP-088`, `EVRA-COMP-089`, `EVRA-COMP-090`, `EVRA-COMP-092`, `EVRA-COMP-093`, `EVRA-COMP-101` |
| `color.status.warning.foreground` | Color | `7` | `EVRA-COMP-066`, `EVRA-COMP-067`, `EVRA-COMP-068`, `EVRA-COMP-088`, `EVRA-COMP-089`, `EVRA-COMP-090`, `EVRA-COMP-101` |
| `color.status.warning.foregroundSolid` | Color | `3` | `EVRA-COMP-066`, `EVRA-COMP-067`, `EVRA-COMP-068` |
| `color.status.warning.icon` | Color | `7` | `EVRA-COMP-016`, `EVRA-COMP-033`, `EVRA-COMP-088`, `EVRA-COMP-089`, `EVRA-COMP-090`, `EVRA-COMP-097`, `EVRA-COMP-101` |
| `color.surface.brandSubtle` | Color | `10` | `EVRA-COMP-039`, `EVRA-COMP-040`, `EVRA-COMP-041`, `EVRA-COMP-042`, `EVRA-COMP-043`, `EVRA-COMP-044`, `EVRA-COMP-045`, `EVRA-COMP-046`, `EVRA-COMP-048`, `EVRA-COMP-049` |
| `color.surface.canvas` | Color | `8` | `EVRA-COMP-018`, `EVRA-COMP-102`, `EVRA-COMP-105`, `EVRA-COMP-109`, `EVRA-COMP-110`, `EVRA-COMP-111`, `EVRA-COMP-113`, `EVRA-COMP-114` |
| `color.surface.default` | Color | `90` | `EVRA-COMP-001`, `EVRA-COMP-018`, `EVRA-COMP-025`, `EVRA-COMP-026`, `EVRA-COMP-027`, `EVRA-COMP-028`, `EVRA-COMP-029`, `EVRA-COMP-030`, `EVRA-COMP-031`, `EVRA-COMP-032`, `EVRA-COMP-033`, `EVRA-COMP-034` *(+78 more)* |
| `color.surface.disabled` | Color | `51` | `EVRA-COMP-011`, `EVRA-COMP-012`, `EVRA-COMP-013`, `EVRA-COMP-014`, `EVRA-COMP-015`, `EVRA-COMP-025`, `EVRA-COMP-026`, `EVRA-COMP-027`, `EVRA-COMP-028`, `EVRA-COMP-029`, `EVRA-COMP-030`, `EVRA-COMP-031` *(+39 more)* |
| `color.surface.inverse` | Color | `5` | `EVRA-COMP-018`, `EVRA-COMP-088`, `EVRA-COMP-089`, `EVRA-COMP-090`, `EVRA-COMP-101` |
| `color.surface.overlay` | Color | `39` | `EVRA-COMP-015`, `EVRA-COMP-018`, `EVRA-COMP-039`, `EVRA-COMP-040`, `EVRA-COMP-041`, `EVRA-COMP-042`, `EVRA-COMP-043`, `EVRA-COMP-044`, `EVRA-COMP-045`, `EVRA-COMP-046`, `EVRA-COMP-048`, `EVRA-COMP-049` *(+27 more)* |
| `color.surface.raised` | Color | `34` | `EVRA-COMP-018`, `EVRA-COMP-053`, `EVRA-COMP-054`, `EVRA-COMP-055`, `EVRA-COMP-056`, `EVRA-COMP-057`, `EVRA-COMP-058`, `EVRA-COMP-059`, `EVRA-COMP-060`, `EVRA-COMP-061`, `EVRA-COMP-062`, `EVRA-COMP-063` *(+22 more)* |
| `color.surface.subtle` | Color | `85` | `EVRA-COMP-001`, `EVRA-COMP-008`, `EVRA-COMP-009`, `EVRA-COMP-018`, `EVRA-COMP-025`, `EVRA-COMP-026`, `EVRA-COMP-027`, `EVRA-COMP-028`, `EVRA-COMP-029`, `EVRA-COMP-030`, `EVRA-COMP-031`, `EVRA-COMP-032` *(+73 more)* |
| `color.text.brand` | Color | `30` | `EVRA-COMP-006`, `EVRA-COMP-007`, `EVRA-COMP-008`, `EVRA-COMP-016`, `EVRA-COMP-053`, `EVRA-COMP-054`, `EVRA-COMP-055`, `EVRA-COMP-056`, `EVRA-COMP-057`, `EVRA-COMP-058`, `EVRA-COMP-059`, `EVRA-COMP-060` *(+18 more)* |
| `color.text.disabled` | Color | `63` | `EVRA-COMP-011`, `EVRA-COMP-012`, `EVRA-COMP-013`, `EVRA-COMP-014`, `EVRA-COMP-015`, `EVRA-COMP-020`, `EVRA-COMP-021`, `EVRA-COMP-022`, `EVRA-COMP-024`, `EVRA-COMP-025`, `EVRA-COMP-026`, `EVRA-COMP-027` *(+51 more)* |
| `color.text.inverse` | Color | `6` | `EVRA-COMP-006`, `EVRA-COMP-007`, `EVRA-COMP-088`, `EVRA-COMP-089`, `EVRA-COMP-090`, `EVRA-COMP-101` |
| `color.text.link` | Color | `13` | `EVRA-COMP-053`, `EVRA-COMP-054`, `EVRA-COMP-055`, `EVRA-COMP-056`, `EVRA-COMP-057`, `EVRA-COMP-058`, `EVRA-COMP-059`, `EVRA-COMP-060`, `EVRA-COMP-061`, `EVRA-COMP-062`, `EVRA-COMP-063`, `EVRA-COMP-122` *(+1 more)* |
| `color.text.muted` | Color | `49` | `EVRA-COMP-006`, `EVRA-COMP-007`, `EVRA-COMP-022`, `EVRA-COMP-025`, `EVRA-COMP-026`, `EVRA-COMP-027`, `EVRA-COMP-028`, `EVRA-COMP-029`, `EVRA-COMP-030`, `EVRA-COMP-031`, `EVRA-COMP-039`, `EVRA-COMP-040` *(+37 more)* |
| `color.text.primary` | Color | `94` | `EVRA-COMP-006`, `EVRA-COMP-007`, `EVRA-COMP-008`, `EVRA-COMP-009`, `EVRA-COMP-015`, `EVRA-COMP-016`, `EVRA-COMP-021`, `EVRA-COMP-024`, `EVRA-COMP-025`, `EVRA-COMP-026`, `EVRA-COMP-027`, `EVRA-COMP-028` *(+82 more)* |
| `color.text.secondary` | Color | `93` | `EVRA-COMP-006`, `EVRA-COMP-007`, `EVRA-COMP-009`, `EVRA-COMP-016`, `EVRA-COMP-022`, `EVRA-COMP-025`, `EVRA-COMP-026`, `EVRA-COMP-027`, `EVRA-COMP-028`, `EVRA-COMP-029`, `EVRA-COMP-030`, `EVRA-COMP-031` *(+81 more)* |
| `control.height.lg` | Sizing/Geometry | `26` | `EVRA-COMP-011`, `EVRA-COMP-012`, `EVRA-COMP-013`, `EVRA-COMP-014`, `EVRA-COMP-015`, `EVRA-COMP-025`, `EVRA-COMP-026`, `EVRA-COMP-027`, `EVRA-COMP-028`, `EVRA-COMP-029`, `EVRA-COMP-030`, `EVRA-COMP-031` *(+14 more)* |
| `control.height.md` | Sizing/Geometry | `42` | `EVRA-COMP-011`, `EVRA-COMP-012`, `EVRA-COMP-013`, `EVRA-COMP-014`, `EVRA-COMP-015`, `EVRA-COMP-025`, `EVRA-COMP-026`, `EVRA-COMP-027`, `EVRA-COMP-028`, `EVRA-COMP-029`, `EVRA-COMP-030`, `EVRA-COMP-031` *(+30 more)* |
| `control.height.sm` | Sizing/Geometry | `41` | `EVRA-COMP-011`, `EVRA-COMP-012`, `EVRA-COMP-013`, `EVRA-COMP-014`, `EVRA-COMP-015`, `EVRA-COMP-025`, `EVRA-COMP-026`, `EVRA-COMP-027`, `EVRA-COMP-028`, `EVRA-COMP-029`, `EVRA-COMP-030`, `EVRA-COMP-031` *(+29 more)* |
| `dialog.maxWidth.full` | Sizing/Geometry | `2` | `EVRA-COMP-096`, `EVRA-COMP-097` |
| `dialog.maxWidth.lg` | Sizing/Geometry | `3` | `EVRA-COMP-096`, `EVRA-COMP-097`, `EVRA-COMP-119` |
| `dialog.maxWidth.md` | Sizing/Geometry | `2` | `EVRA-COMP-096`, `EVRA-COMP-097` |
| `dialog.maxWidth.sm` | Sizing/Geometry | `2` | `EVRA-COMP-096`, `EVRA-COMP-097` |
| `dialog.maxWidth.xl` | Sizing/Geometry | `2` | `EVRA-COMP-096`, `EVRA-COMP-097` |
| `dialog.maxWidth.xs` | Sizing/Geometry | `2` | `EVRA-COMP-096`, `EVRA-COMP-097` |
| `display.lg` | Typography | `1` | `EVRA-COMP-007` |
| `display.md` | Typography | `1` | `EVRA-COMP-007` |
| `drawer.width.lg` | Sizing/Geometry | `3` | `EVRA-COMP-106`, `EVRA-COMP-107`, `EVRA-COMP-108` |
| `drawer.width.md` | Sizing/Geometry | `3` | `EVRA-COMP-106`, `EVRA-COMP-107`, `EVRA-COMP-108` |
| `drawer.width.sm` | Sizing/Geometry | `3` | `EVRA-COMP-106`, `EVRA-COMP-107`, `EVRA-COMP-108` |
| `elevation.0` | Elevation/ZIndex | `11` | `EVRA-COMP-001`, `EVRA-COMP-018`, `EVRA-COMP-048`, `EVRA-COMP-049`, `EVRA-COMP-069`, `EVRA-COMP-070`, `EVRA-COMP-077`, `EVRA-COMP-078`, `EVRA-COMP-088`, `EVRA-COMP-089`, `EVRA-COMP-101` |
| `elevation.1` | Elevation/ZIndex | `17` | `EVRA-COMP-001`, `EVRA-COMP-018`, `EVRA-COMP-048`, `EVRA-COMP-049`, `EVRA-COMP-054`, `EVRA-COMP-055`, `EVRA-COMP-056`, `EVRA-COMP-069`, `EVRA-COMP-070`, `EVRA-COMP-077`, `EVRA-COMP-078`, `EVRA-COMP-080` *(+5 more)* |
| `elevation.2` | Elevation/ZIndex | `10` | `EVRA-COMP-018`, `EVRA-COMP-051`, `EVRA-COMP-052`, `EVRA-COMP-069`, `EVRA-COMP-070`, `EVRA-COMP-077`, `EVRA-COMP-078`, `EVRA-COMP-081`, `EVRA-COMP-115`, `EVRA-COMP-117` |
| `elevation.3` | Elevation/ZIndex | `18` | `EVRA-COMP-015`, `EVRA-COMP-018`, `EVRA-COMP-039`, `EVRA-COMP-040`, `EVRA-COMP-041`, `EVRA-COMP-042`, `EVRA-COMP-043`, `EVRA-COMP-044`, `EVRA-COMP-045`, `EVRA-COMP-046`, `EVRA-COMP-061`, `EVRA-COMP-062` *(+6 more)* |
| `elevation.4` | Elevation/ZIndex | `6` | `EVRA-COMP-096`, `EVRA-COMP-097`, `EVRA-COMP-106`, `EVRA-COMP-107`, `EVRA-COMP-108`, `EVRA-COMP-119` |
| `elevation.5` | Elevation/ZIndex | `1` | `EVRA-COMP-090` |
| `focusRingOffset` | Sizing/Geometry | `24` | `EVRA-COMP-011`, `EVRA-COMP-012`, `EVRA-COMP-013`, `EVRA-COMP-014`, `EVRA-COMP-015`, `EVRA-COMP-025`, `EVRA-COMP-026`, `EVRA-COMP-027`, `EVRA-COMP-028`, `EVRA-COMP-029`, `EVRA-COMP-030`, `EVRA-COMP-031` *(+12 more)* |
| `focusRingWidth` | Sizing/Geometry | `73` | `EVRA-COMP-011`, `EVRA-COMP-012`, `EVRA-COMP-013`, `EVRA-COMP-014`, `EVRA-COMP-015`, `EVRA-COMP-025`, `EVRA-COMP-026`, `EVRA-COMP-027`, `EVRA-COMP-028`, `EVRA-COMP-029`, `EVRA-COMP-030`, `EVRA-COMP-031` *(+61 more)* |
| `heading.lg` | Typography | `3` | `EVRA-COMP-007`, `EVRA-COMP-122`, `EVRA-COMP-123` |
| `heading.md` | Typography | `3` | `EVRA-COMP-007`, `EVRA-COMP-122`, `EVRA-COMP-123` |
| `heading.sm` | Typography | `31` | `EVRA-COMP-007`, `EVRA-COMP-069`, `EVRA-COMP-070`, `EVRA-COMP-071`, `EVRA-COMP-072`, `EVRA-COMP-073`, `EVRA-COMP-074`, `EVRA-COMP-075`, `EVRA-COMP-076`, `EVRA-COMP-077`, `EVRA-COMP-078`, `EVRA-COMP-096` *(+19 more)* |
| `heading.xl` | Typography | `1` | `EVRA-COMP-007` |
| `icon.size.lg` | Sizing/Geometry | `6` | `EVRA-COMP-016`, `EVRA-COMP-092`, `EVRA-COMP-093`, `EVRA-COMP-094`, `EVRA-COMP-095`, `EVRA-COMP-100` |
| `icon.size.md` | Sizing/Geometry | `71` | `EVRA-COMP-011`, `EVRA-COMP-012`, `EVRA-COMP-013`, `EVRA-COMP-014`, `EVRA-COMP-015`, `EVRA-COMP-016`, `EVRA-COMP-032`, `EVRA-COMP-033`, `EVRA-COMP-034`, `EVRA-COMP-035`, `EVRA-COMP-036`, `EVRA-COMP-037` *(+59 more)* |
| `icon.size.sm` | Sizing/Geometry | `81` | `EVRA-COMP-011`, `EVRA-COMP-012`, `EVRA-COMP-013`, `EVRA-COMP-014`, `EVRA-COMP-015`, `EVRA-COMP-016`, `EVRA-COMP-025`, `EVRA-COMP-026`, `EVRA-COMP-027`, `EVRA-COMP-028`, `EVRA-COMP-029`, `EVRA-COMP-030` *(+69 more)* |
| `icon.size.xl` | Sizing/Geometry | `6` | `EVRA-COMP-016`, `EVRA-COMP-092`, `EVRA-COMP-093`, `EVRA-COMP-094`, `EVRA-COMP-095`, `EVRA-COMP-100` |
| `icon.size.xs` | Sizing/Geometry | `48` | `EVRA-COMP-016`, `EVRA-COMP-023`, `EVRA-COMP-032`, `EVRA-COMP-033`, `EVRA-COMP-034`, `EVRA-COMP-035`, `EVRA-COMP-036`, `EVRA-COMP-037`, `EVRA-COMP-038`, `EVRA-COMP-066`, `EVRA-COMP-067`, `EVRA-COMP-068` *(+36 more)* |
| `label.md` | Typography | `67` | `EVRA-COMP-006`, `EVRA-COMP-011`, `EVRA-COMP-012`, `EVRA-COMP-013`, `EVRA-COMP-014`, `EVRA-COMP-015`, `EVRA-COMP-020`, `EVRA-COMP-021`, `EVRA-COMP-024`, `EVRA-COMP-032`, `EVRA-COMP-033`, `EVRA-COMP-034` *(+55 more)* |
| `label.sm` | Typography | `71` | `EVRA-COMP-006`, `EVRA-COMP-011`, `EVRA-COMP-012`, `EVRA-COMP-013`, `EVRA-COMP-014`, `EVRA-COMP-015`, `EVRA-COMP-025`, `EVRA-COMP-026`, `EVRA-COMP-027`, `EVRA-COMP-028`, `EVRA-COMP-029`, `EVRA-COMP-030` *(+59 more)* |
| `motion.duration.fast` | Motion/Opacity | `70` | `EVRA-COMP-011`, `EVRA-COMP-012`, `EVRA-COMP-013`, `EVRA-COMP-014`, `EVRA-COMP-015`, `EVRA-COMP-025`, `EVRA-COMP-026`, `EVRA-COMP-027`, `EVRA-COMP-028`, `EVRA-COMP-029`, `EVRA-COMP-030`, `EVRA-COMP-031` *(+58 more)* |
| `motion.duration.instant` | Motion/Opacity | `4` | `EVRA-COMP-092`, `EVRA-COMP-093`, `EVRA-COMP-094`, `EVRA-COMP-136` |
| `motion.duration.normal` | Motion/Opacity | `58` | `EVRA-COMP-039`, `EVRA-COMP-040`, `EVRA-COMP-041`, `EVRA-COMP-042`, `EVRA-COMP-043`, `EVRA-COMP-044`, `EVRA-COMP-045`, `EVRA-COMP-046`, `EVRA-COMP-048`, `EVRA-COMP-049`, `EVRA-COMP-053`, `EVRA-COMP-054` *(+46 more)* |
| `motion.duration.slow` | Motion/Opacity | `5` | `EVRA-COMP-092`, `EVRA-COMP-093`, `EVRA-COMP-106`, `EVRA-COMP-107`, `EVRA-COMP-108` |
| `motion.duration.slower` | Motion/Opacity | `1` | `EVRA-COMP-094` |
| `motion.easing.accelerate` | Motion/Opacity | `5` | `EVRA-COMP-089`, `EVRA-COMP-090`, `EVRA-COMP-096`, `EVRA-COMP-097`, `EVRA-COMP-099` |
| `motion.easing.decelerate` | Motion/Opacity | `26` | `EVRA-COMP-039`, `EVRA-COMP-040`, `EVRA-COMP-041`, `EVRA-COMP-042`, `EVRA-COMP-043`, `EVRA-COMP-044`, `EVRA-COMP-045`, `EVRA-COMP-046`, `EVRA-COMP-048`, `EVRA-COMP-049`, `EVRA-COMP-082`, `EVRA-COMP-083` *(+14 more)* |
| `motion.easing.standard` | Motion/Opacity | `70` | `EVRA-COMP-011`, `EVRA-COMP-012`, `EVRA-COMP-013`, `EVRA-COMP-014`, `EVRA-COMP-015`, `EVRA-COMP-025`, `EVRA-COMP-026`, `EVRA-COMP-027`, `EVRA-COMP-028`, `EVRA-COMP-029`, `EVRA-COMP-030`, `EVRA-COMP-031` *(+58 more)* |
| `nav.indicator.thickness` | Sizing/Geometry | `11` | `EVRA-COMP-053`, `EVRA-COMP-054`, `EVRA-COMP-055`, `EVRA-COMP-056`, `EVRA-COMP-057`, `EVRA-COMP-058`, `EVRA-COMP-059`, `EVRA-COMP-060`, `EVRA-COMP-061`, `EVRA-COMP-062`, `EVRA-COMP-063` |
| `opacity.disabled` | Motion/Opacity | `62` | `EVRA-COMP-011`, `EVRA-COMP-012`, `EVRA-COMP-013`, `EVRA-COMP-014`, `EVRA-COMP-015`, `EVRA-COMP-019`, `EVRA-COMP-025`, `EVRA-COMP-026`, `EVRA-COMP-027`, `EVRA-COMP-028`, `EVRA-COMP-029`, `EVRA-COMP-030` *(+50 more)* |
| `opacity.scrim` | Motion/Opacity | `10` | `EVRA-COMP-095`, `EVRA-COMP-096`, `EVRA-COMP-097`, `EVRA-COMP-099`, `EVRA-COMP-106`, `EVRA-COMP-107`, `EVRA-COMP-108`, `EVRA-COMP-119`, `EVRA-COMP-130`, `EVRA-COMP-139` |
| `overlay.arrowSize` | Sizing/Geometry | `10` | `EVRA-COMP-082`, `EVRA-COMP-083`, `EVRA-COMP-084`, `EVRA-COMP-085`, `EVRA-COMP-086`, `EVRA-COMP-087`, `EVRA-COMP-098`, `EVRA-COMP-099`, `EVRA-COMP-130`, `EVRA-COMP-148` |
| `radius.full` | Radius | `29` | `EVRA-COMP-032`, `EVRA-COMP-033`, `EVRA-COMP-034`, `EVRA-COMP-035`, `EVRA-COMP-036`, `EVRA-COMP-037`, `EVRA-COMP-038`, `EVRA-COMP-053`, `EVRA-COMP-054`, `EVRA-COMP-055`, `EVRA-COMP-056`, `EVRA-COMP-057` *(+17 more)* |
| `radius.lg` | Radius | `45` | `EVRA-COMP-001`, `EVRA-COMP-018`, `EVRA-COMP-039`, `EVRA-COMP-040`, `EVRA-COMP-041`, `EVRA-COMP-042`, `EVRA-COMP-043`, `EVRA-COMP-044`, `EVRA-COMP-045`, `EVRA-COMP-046`, `EVRA-COMP-048`, `EVRA-COMP-049` *(+33 more)* |
| `radius.md` | Radius | `87` | `EVRA-COMP-001`, `EVRA-COMP-005`, `EVRA-COMP-011`, `EVRA-COMP-012`, `EVRA-COMP-013`, `EVRA-COMP-014`, `EVRA-COMP-015`, `EVRA-COMP-018`, `EVRA-COMP-024`, `EVRA-COMP-025`, `EVRA-COMP-026`, `EVRA-COMP-027` *(+75 more)* |
| `radius.none` | Radius | `6` | `EVRA-COMP-001`, `EVRA-COMP-005`, `EVRA-COMP-018`, `EVRA-COMP-106`, `EVRA-COMP-107`, `EVRA-COMP-108` |
| `radius.sm` | Radius | `51` | `EVRA-COMP-001`, `EVRA-COMP-008`, `EVRA-COMP-009`, `EVRA-COMP-018`, `EVRA-COMP-032`, `EVRA-COMP-033`, `EVRA-COMP-034`, `EVRA-COMP-035`, `EVRA-COMP-036`, `EVRA-COMP-037`, `EVRA-COMP-038`, `EVRA-COMP-053` *(+39 more)* |
| `radius.xl` | Radius | `5` | `EVRA-COMP-096`, `EVRA-COMP-097`, `EVRA-COMP-106`, `EVRA-COMP-107`, `EVRA-COMP-108` |
| `radius.xs` | Radius | `9` | `EVRA-COMP-008`, `EVRA-COMP-010`, `EVRA-COMP-082`, `EVRA-COMP-083`, `EVRA-COMP-084`, `EVRA-COMP-085`, `EVRA-COMP-086`, `EVRA-COMP-087`, `EVRA-COMP-120` |
| `space.0` | Spacing/Breakpoint | `5` | `EVRA-COMP-001`, `EVRA-COMP-002`, `EVRA-COMP-003`, `EVRA-COMP-103`, `EVRA-COMP-104` |
| `space.0_5` | Spacing/Breakpoint | `6` | `EVRA-COMP-008`, `EVRA-COMP-010`, `EVRA-COMP-066`, `EVRA-COMP-067`, `EVRA-COMP-068`, `EVRA-COMP-120` |
| `space.1` | Spacing/Breakpoint | `67` | `EVRA-COMP-001`, `EVRA-COMP-002`, `EVRA-COMP-003`, `EVRA-COMP-004`, `EVRA-COMP-008`, `EVRA-COMP-020`, `EVRA-COMP-021`, `EVRA-COMP-022`, `EVRA-COMP-023`, `EVRA-COMP-039`, `EVRA-COMP-040`, `EVRA-COMP-041` *(+55 more)* |
| `space.10` | Spacing/Breakpoint | `6` | `EVRA-COMP-002`, `EVRA-COMP-003`, `EVRA-COMP-004`, `EVRA-COMP-103`, `EVRA-COMP-104`, `EVRA-COMP-112` |
| `space.12` | Spacing/Breakpoint | `6` | `EVRA-COMP-002`, `EVRA-COMP-003`, `EVRA-COMP-004`, `EVRA-COMP-103`, `EVRA-COMP-104`, `EVRA-COMP-112` |
| `space.16` | Spacing/Breakpoint | `5` | `EVRA-COMP-002`, `EVRA-COMP-003`, `EVRA-COMP-004`, `EVRA-COMP-103`, `EVRA-COMP-104` |
| `space.2` | Spacing/Breakpoint | `111` | `EVRA-COMP-001`, `EVRA-COMP-002`, `EVRA-COMP-003`, `EVRA-COMP-004`, `EVRA-COMP-011`, `EVRA-COMP-012`, `EVRA-COMP-013`, `EVRA-COMP-014`, `EVRA-COMP-015`, `EVRA-COMP-017`, `EVRA-COMP-020`, `EVRA-COMP-025` *(+99 more)* |
| `space.20` | Spacing/Breakpoint | `1` | `EVRA-COMP-004` |
| `space.24` | Spacing/Breakpoint | `1` | `EVRA-COMP-004` |
| `space.3` | Spacing/Breakpoint | `102` | `EVRA-COMP-001`, `EVRA-COMP-002`, `EVRA-COMP-003`, `EVRA-COMP-004`, `EVRA-COMP-009`, `EVRA-COMP-011`, `EVRA-COMP-012`, `EVRA-COMP-013`, `EVRA-COMP-014`, `EVRA-COMP-015`, `EVRA-COMP-018`, `EVRA-COMP-024` *(+90 more)* |
| `space.4` | Spacing/Breakpoint | `94` | `EVRA-COMP-001`, `EVRA-COMP-002`, `EVRA-COMP-003`, `EVRA-COMP-004`, `EVRA-COMP-009`, `EVRA-COMP-011`, `EVRA-COMP-012`, `EVRA-COMP-013`, `EVRA-COMP-014`, `EVRA-COMP-015`, `EVRA-COMP-017`, `EVRA-COMP-018` *(+82 more)* |
| `space.5` | Spacing/Breakpoint | `5` | `EVRA-COMP-002`, `EVRA-COMP-003`, `EVRA-COMP-004`, `EVRA-COMP-103`, `EVRA-COMP-104` |
| `space.6` | Spacing/Breakpoint | `25` | `EVRA-COMP-001`, `EVRA-COMP-002`, `EVRA-COMP-003`, `EVRA-COMP-004`, `EVRA-COMP-018`, `EVRA-COMP-019`, `EVRA-COMP-069`, `EVRA-COMP-070`, `EVRA-COMP-071`, `EVRA-COMP-072`, `EVRA-COMP-073`, `EVRA-COMP-074` *(+13 more)* |
| `space.8` | Spacing/Breakpoint | `7` | `EVRA-COMP-001`, `EVRA-COMP-002`, `EVRA-COMP-003`, `EVRA-COMP-004`, `EVRA-COMP-103`, `EVRA-COMP-104`, `EVRA-COMP-112` |
| `typography.badge.xs` | Typography | `3` | `EVRA-COMP-066`, `EVRA-COMP-067`, `EVRA-COMP-068` |
| `zIndex.base` | Elevation/ZIndex | `1` | `EVRA-COMP-018` |
| `zIndex.dropdown` | Elevation/ZIndex | `12` | `EVRA-COMP-015`, `EVRA-COMP-039`, `EVRA-COMP-040`, `EVRA-COMP-041`, `EVRA-COMP-042`, `EVRA-COMP-043`, `EVRA-COMP-044`, `EVRA-COMP-045`, `EVRA-COMP-046`, `EVRA-COMP-061`, `EVRA-COMP-062`, `EVRA-COMP-148` |
| `zIndex.modal` | Elevation/ZIndex | `7` | `EVRA-COMP-081`, `EVRA-COMP-096`, `EVRA-COMP-097`, `EVRA-COMP-106`, `EVRA-COMP-107`, `EVRA-COMP-108`, `EVRA-COMP-119` |
| `zIndex.overlay` | Elevation/ZIndex | `7` | `EVRA-COMP-095`, `EVRA-COMP-096`, `EVRA-COMP-097`, `EVRA-COMP-106`, `EVRA-COMP-107`, `EVRA-COMP-108`, `EVRA-COMP-139` |
| `zIndex.popover` | Elevation/ZIndex | `15` | `EVRA-COMP-039`, `EVRA-COMP-040`, `EVRA-COMP-041`, `EVRA-COMP-042`, `EVRA-COMP-043`, `EVRA-COMP-044`, `EVRA-COMP-045`, `EVRA-COMP-046`, `EVRA-COMP-051`, `EVRA-COMP-052`, `EVRA-COMP-061`, `EVRA-COMP-062` *(+3 more)* |
| `zIndex.sticky` | Elevation/ZIndex | `7` | `EVRA-COMP-054`, `EVRA-COMP-055`, `EVRA-COMP-056`, `EVRA-COMP-077`, `EVRA-COMP-078`, `EVRA-COMP-102`, `EVRA-COMP-111` |
| `zIndex.toast` | Elevation/ZIndex | `2` | `EVRA-COMP-090`, `EVRA-COMP-091` |
| `zIndex.tooltip` | Elevation/ZIndex | `4` | `EVRA-COMP-082`, `EVRA-COMP-098`, `EVRA-COMP-146`, `EVRA-COMP-148` |
