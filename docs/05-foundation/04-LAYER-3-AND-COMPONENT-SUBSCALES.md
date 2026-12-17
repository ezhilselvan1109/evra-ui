# Phase 05 — Layer 3 and Component Sub-Scale Proposals

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-591` |
| **Title** | Phase 05 — Layer 3 and Component Sub-Scale Proposals |
| **Version** | `1.1.2` |
| **Status** | `APPROVED` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Purpose** | Evaluate DES-PROP-001–006 and additional sub-scale gaps while preserving the accepted three-layer token ownership model, and define Layer 3 color mappings across 19 priority UI component families. |
| **Scope** | Component-local variables (`@evra-ui/react` `@layer evra` CSS vars and `@evra-ui/native` typed `StyleSheet` resolvers), icon/avatar sizing, overlays, navigation indicators, floating arrows, chart categorical colors and Native detents/springs. |
| **Related Documents** | [Governance](./00-PHASE-05-DESIGN-FOUNDATION-GOVERNANCE.md), [Color Palette & Semantic Tokens](./01-COLOR-PALETTE-AND-SEMANTIC-TOKENS.md), [WCAG Contrast Matrix](./08-WCAG-CONTRAST-VALIDATION-MATRIX.md), [Token architecture](../02-architecture/14-DESIGN-TOKEN-ARCHITECTURE.md), [Global token coverage](../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/99-registers/15-M2-3D-GLOBAL-TOKEN-COVERAGE-MATRIX.md), [Decision register](../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/99-registers/20-M2-3D-DESIGN-DECISIONS-AND-PROPOSALS-REGISTER.md) |

## Change History

| Version | Date | Author | Summary of Change | Approval Status |
|---|---|---|---|---|
| `1.0.0` | `2026-12-17` | Principal UI Library Architect | Initial evaluation of `DES-PROP-001`–`006` and `EVRA-DOC-579` sub-scale gaps (`eef0165`). | `IN_REVIEW` |
| `1.1.0` | `2026-12-17` | Principal UI Library Architect | Added Section `10` defining normalized Layer 3 component-color contracts across all `19` core component families referencing `EVRA-DOC-588` `v1.1.0` Layer 2 semantic roles (`DES-PROP-001` + `DES-PROP-006`). | `IN_REVIEW` |
| `1.1.1` | `2026-12-17` | Principal UI Library Architect | Added Historical Reconciliation Addendum aligning Section `1`/`9` pre-approval snapshot with `EVRA-DOC-597` (`APPROVED`) and `EVRA-DOC-609` (`80` deduplicated Layer 3 slots). | `IN_REVIEW` |
| `1.1.2` | `2026-12-17` | Documentation Governance Engineer *(Maintainer Authority: Ezhil)* | Promoted `IN_REVIEW` -> `APPROVED` under `DEC-P5-M058-001` (`ACCEPT_M05_8_CLOSURE`, [`EVRA-DOC-625`](./16-PHASE-05-MAINTAINER-FINAL-DECISION-RECORD.md)); technical content, carried scalar notes, technical risks, and `NOT_TESTED` runtime gates preserved. | `APPROVED` |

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

---

## 10. Layer 3 Component Color Contracts (`19` Priority Families, `PROPOSED`)

*Every Layer 3 slot below MUST resolve cleanly to an existing Layer 2 semantic role from [01-COLOR-PALETTE-AND-SEMANTIC-TOKENS.md](./01-COLOR-PALETTE-AND-SEMANTIC-TOKENS.md) (`v1.1.0`), using normalized full-word suffixes (`background`, `foreground`, `backgroundHover`, `backgroundPressed`, `backgroundSolid`, `foregroundSolid`, `status.danger.*`) rather than conflicting shorthand aliases (`DES-PROP-008`). Web exposes `--evra-<comp>-*` inside `@layer evra`; Native consumes typed resolver properties inside `StyleSheet.create`.*

### 10.1 Actions & Forms (`Button`, `IconButton`, `Input`, `Select`, `Checkbox`, `Radio`, `Switch`)

| Component | Layer 3 Slot (`TS`) | Web CSS Property (`@layer evra`) | Layer 2 Semantic Default | Platform / Accessibility Guard |
|---|---|---|---|---|
| **Button** | `button.background` | `--evra-button-background` | `color.action.primary.background` *(or `secondary`/`subtle`/`status.danger.backgroundSolid`)* | Native `Pressable` caches `(themeKey, variant, size, disabled, pressed)` tuples (`EVRA-ADR-005`). |
| **Button** | `button.backgroundHover` | `--evra-button-background-hover` | `color.action.primary.backgroundHover` / `color.action.secondary.backgroundHover` / `color.action.subtle.backgroundHover` / `color.status.danger.backgroundHover` | Web hover; Native skips hover and uses pressed / `android_ripple`. |
| **Button** | `button.backgroundPressed` | `--evra-button-background-pressed` | `color.action.primary.backgroundPressed` / `color.action.secondary.backgroundPressed` / `color.action.subtle.backgroundPressed` / `color.status.danger.backgroundPressed` | Maintains `>= 4.5:1` label AA (`EVRA-DOC-595`). |
| **Button** | `button.foreground` | `--evra-button-foreground` | `color.action.primary.foreground` / `color.action.secondary.foreground` / `color.action.subtle.foreground` / `color.status.danger.foregroundSolid` | Maintains `>= 4.5:1` text AA across all variants. |
| **Button** | `button.border` | `--evra-button-border` | `color.action.primary.border` / `color.action.secondary.border` | Secondary border uses `slate.500` (`4.76:1` Light / `3.74:1` Dark). |
| **Button** | `button.backgroundDisabled` | `--evra-button-background-disabled` | `color.surface.disabled` | Disabled inactive UI paired with `color.text.disabled`. |
| **IconButton** | `iconButton.background` / `iconButton.focusRing` | `--evra-icon-button-background` / `--evra-icon-button-focus-ring` | Same variant map as `button.*` + `color.focus.ring` | Accessible label mandatory (`FR-036`); Native `hitSlop` >= `44pt`/`48dp` (`A11Y-016`). |
| **Input** | `input.background` / `input.foreground` / `input.placeholder` | `--evra-input-background` / `--evra-input-foreground` / `--evra-input-placeholder` | `color.surface.default`, `color.text.primary`, `color.text.muted` | Placeholder valid on `surface.default` (`4.76:1` Light / `7.66:1` Dark). |
| **Input** | `input.border` / `input.borderHover` / `input.borderFocus` / `input.borderInvalid` | `--evra-input-border` / `--evra-input-border-hover` / `--evra-input-border-focus` / `--evra-input-border-invalid` | `color.border.default`, `color.border.strong`, `color.border.brand`, `color.status.danger.border` | Unfocused border clears `>= 3.0:1` (`SC 1.4.11`). |
| **Select** | `select.menuBackground` / `select.optionSelectedBackground` / `select.optionSelectedForeground` | `--evra-select-menu-background` / `--evra-select-option-selected-background` / `--evra-select-option-selected-foreground` | `color.surface.overlay`, `color.selection.background`, `color.selection.foreground` | Dark menu steps up to `slate.800` for luminance separation. |
| **Checkbox** | `checkbox.borderUnchecked` / `checkbox.backgroundChecked` / `checkbox.indicatorForeground` | `--evra-checkbox-border-unchecked` / `--evra-checkbox-background-checked` / `--evra-checkbox-indicator-foreground` | `color.border.default`, `color.selection.backgroundStrong`, `color.selection.foregroundStrong` | Unchecked border `>= 3.0:1`; checkmark `#FFFFFF` (L) / `#020618` (D). |
| **Radio** | `radio.borderUnchecked` / `radio.dotChecked` | `--evra-radio-border-unchecked` / `--evra-radio-dot-checked` | `color.border.default`, `color.selection.backgroundStrong` | Outer ring + center dot clear `>= 3.0:1` vs `surface.default`. |
| **Switch** | `switch.trackUnchecked` / `switch.trackChecked` / `switch.thumb` | `--evra-switch-track-unchecked` / `--evra-switch-track-checked` / `--evra-switch-thumb` | `color.border.default`, `color.selection.backgroundStrong`, `color.selection.foregroundStrong` *(or `color.surface.default`)* | Unchecked `slate.500` track keeps switch boundary `>= 3.0:1`. |

### 10.2 Containers, Overlays, Navigation, Feedback & DataViz (`Card`, `Dialog`, `Drawer`, `Tooltip`, `Popover`, `Tabs`, `Navigation`, `Badge`, `Alert`, `Progress`, `Table`, `Charts`)

| Component | Layer 3 Slot (`TS`) | Web CSS Property (`@layer evra`) | Layer 2 Semantic Default | Platform / Accessibility Guard |
|---|---|---|---|---|
| **Card** | `card.background` / `card.border` | `--evra-card-background` / `--evra-card-border` | `color.surface.default` *(or `raised`/`subtle`)* + `color.border.subtle` *(or `default`)* | Subtle cards MUST use `color.text.secondary`/`primary` (`DES-PROP-010`). |
| **Dialog** | `dialog.background` / `dialog.scrim` | `--evra-dialog-background` / `--evra-dialog-scrim` | `color.surface.overlay`, `color.overlay.scrimBase` | Native resolves backdrop `rgba` statically; Web uses `@layer evra` backdrop alpha. |
| **Drawer** | `drawer.background` / `drawer.handle` | `--evra-drawer-background` / `--evra-drawer-handle` | `color.surface.overlay`, `color.border.strong` | Shared with Native `BottomSheet` (`EVRA-COMP-107`). |
| **Tooltip** | `tooltip.background` / `tooltip.foreground` / `tooltip.border` | `--evra-tooltip-background` / `--evra-tooltip-foreground` / `--evra-tooltip-border` | `color.overlay.tooltipBackground`, `color.overlay.tooltipForeground`, `color.overlay.tooltipBorder` | Inverted contrast (`17.83:1` Light / `18.40:1` Dark); floating arrow shares `tooltip.background`. |
| **Popover** | `popover.background` / `popover.border` | `--evra-popover-background` / `--evra-popover-border` | `color.surface.overlay`, `color.border.subtle` | Dark mode elevates to `slate.800`; arrow matches `popover.background`. |
| **Tabs** | `tabs.label` / `tabs.labelActive` / `tabs.indicator` | `--evra-tabs-label` / `--evra-tabs-label-active` / `--evra-tabs-indicator` | `color.text.secondary`, `color.text.brand`, `color.border.brand` | `color.text.secondary` protects contrast on subtle tablist bars (`6.92:1` L). |
| **Navigation** | `nav.barBackground` / `nav.itemBackgroundActive` / `nav.itemForegroundActive` | `--evra-nav-bar-background` / `--evra-nav-item-background-active` / `--evra-nav-item-foreground-active` | `color.surface.raised`, `color.selection.background`, `color.selection.foreground` | Indicator bar binds `color.border.brand` (`>= 5.13:1`). |
| **Badge** | `badge.background` / `badge.foreground` | `--evra-badge-background` / `--evra-badge-foreground` | Neutral: `color.surface.subtle` + `color.text.secondary`; Brand: `color.selection.background` + `color.selection.foreground`; Status: `color.status.<s\|w\|d\|i>.*` | Prohibits `color.text.muted` on Light `color.surface.subtle` (`4.35:1`). |
| **Alert** | `alert.background` / `alert.border` / `alert.icon` / `alert.foreground` | `--evra-alert-background` / `--evra-alert-border` / `--evra-alert-icon` / `--evra-alert-foreground` | `color.status.<success\|warning\|danger\|info>.*` | Icon & border maintain `>= 3:1` (Light Warning `4.77:1` / `4.93:1`). |
| **Progress** | `progress.track` / `progress.indicator` | `--evra-progress-track` / `--evra-progress-indicator` | `color.surface.subtle`, `color.action.primary.background` *(or `status.*.border`)* | Indicator vs track clears `>= 5.13:1`. |
| **Table** | `table.headerBackground` / `table.rowHover` / `table.rowSelected` / `table.divider` | `--evra-table-header-background` / `--evra-table-row-hover` / `--evra-table-row-selected` / `--evra-table-divider` | `color.surface.subtle`, `color.surface.subtle`, `color.selection.background`, `color.border.subtle` | Header text uses `color.text.secondary` (`6.92:1` Light). |
| **Charts** | `chart.series1`..`8`, `chart.grid`, `chart.axis` | `--evra-chart-series-1`..`8`, `--evra-chart-grid`, `--evra-chart-axis` | `color.chart.1`..`8`, `color.chart.grid`, `color.chart.axis` | `1px–2px` `color.surface.default` slice gap + SVG patterns/markers enforced (`DES-PROP-006`). |

---

## Historical Reconciliation Addendum (`2026-12-17`)

> [!NOTE]
> Preserves Sections `1` and `9` above as the historical pre-decision record while reflecting formal Maintainer rulings and downstream `M05.6` Layer 3 consolidation.

1. **Superseding Maintainer Decisions (`EVRA-DOC-597`):** While Section `1` (`None is ratified`) and Section `9` (`Pending / PROPOSED`) preserve the pre-decision evaluation state, [`EVRA-DOC-597`](./10-PHASE-05-MAINTAINER-APPROVAL-RECORD.md) (`APPROVED`, `2026-12-17`) formally **APPROVED** `DES-PROP-001` through `DES-PROP-006` along with full-word CSS/TS role naming (`DES-PROP-008`: full words `background`/`foreground` rather than shorthand `bg`/`fg`).
2. **Expansion to 155-Component Layer 3 Registry (`EVRA-DOC-609`):** Section `10`'s `19` core families were subsequently expanded and normalized into [`EVRA-DOC-609`](./component-token-mapping/11-LAYER-3-COMPONENT-TOKEN-REGISTRY.md) (`80` deduplicated unique Layer 3 tokens across `155` components, `0` cycles, `0` raw hex defaults, `0` `@evra-ui/tokens` Layer 3 leakage).
3. **Lifecycle:** This file remains `IN_REVIEW` pending final Maintainer file-promotion under [`EVRA-DOC-621`](./12-M05-8-FINAL-MAINTAINER-ACCEPTANCE-REPORT.md).

