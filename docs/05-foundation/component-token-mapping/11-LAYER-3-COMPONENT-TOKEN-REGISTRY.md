# Layer 3 Component Token Registry

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-609` |
| **Title** | Layer 3 Component Token Registry |
| **Version** | `1.0.1` |
| **Status** | `APPROVED` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Design Systems Architect & Token Mapping Lead |
| **Reviewer** | `Ezhil` *(Maintainer Review Gate; authoritative approvals via `EVRA-DOC-597`)* |
| **Purpose** | Catalog all 80 deduplicated Layer 3 component-local tokens (`--evra-<comp>-*` inside `@layer evra` for Web and typed `StyleSheet` resolvers for Native) with exact Layer 2 semantic fallbacks and owning component verification. |
| **Scope** | All unique Layer 3 tokens allocated in M05.6 (`EVRA-ADR-006` compliant; `0` circular dependencies, `0` hardcoded primitives). |
| **Related Documents** | [04-LAYER-3-AND-COMPONENT-SUBSCALES.md](../04-LAYER-3-AND-COMPONENT-SUBSCALES.md), [10-LAYER-2-SEMANTIC-DEPENDENCY-MATRIX.md](./10-LAYER-2-SEMANTIC-DEPENDENCY-MATRIX.md) |

## Change History

| Version | Date | Author | Summary of Change | Approval Status |
|---|---|---|---|---|
| `1.0.0` | `2026-12-17` | Principal Design Systems Architect | Authored M05.6 component token mapping deliverable atop `EVRA-DOC-597` (`db12c9f`). | `IN_REVIEW` |
| `1.0.1` | `2026-12-17` | Documentation Governance Engineer *(Maintainer Authority: Ezhil)* | Promoted `IN_REVIEW` -> `APPROVED` under `DEC-P5-M058-001` (`ACCEPT_M05_8_CLOSURE`, [`EVRA-DOC-625`](../16-PHASE-05-MAINTAINER-FINAL-DECISION-RECORD.md)); technical content, carried scalar notes, technical risks, and `NOT_TESTED` runtime gates preserved. | `APPROVED` |

---
| Component ID | Owning Component | TypeScript Key (`@evra-ui/native` & Resolver) | Web CSS Custom Property (`@layer evra`) | Default Layer 2 Fallback | Purpose |
|---|---|---|---|---|---|
| `EVRA-COMP-011` | `Button` | `button.background` | `--evra-button-background` | `color.action.primary.background` | Default trigger fill across solid/outline/soft/ghost variants |
| `EVRA-COMP-011` | `Button` | `button.backgroundHover` | `--evra-button-backgroun\1-\2over` | `color.action.primary.backgroundHover` | Pointer hover background (Web) |
| `EVRA-COMP-011` | `Button` | `button.backgroundPressed` | `--evra-button-backgroun\1-\2ressed` | `color.action.primary.backgroundPressed` | Active/pressed background |
| `EVRA-COMP-011` | `Button` | `button.foreground` | `--evra-button-foreground` | `color.action.primary.foreground` | Button caption and icon ink |
| `EVRA-COMP-011` | `Button` | `button.border` | `--evra-button-border` | `color.action.secondary.border` | Outline/bordered variant stroke (`>= 3.0:1`) |
| `EVRA-COMP-011` | `Button` | `button.backgroundDisabled` | `--evra-button-backgroun\1-\2isabled` | `color.surface.disabled` | Disabled inert fill (`FR-010`) |
| `EVRA-COMP-012` | `IconButton` | `iconButton.background` | `--evra-icon-button-background` | `color.action.primary.background` | IconButton variant background (`ghost` transparent on parent) |
| `EVRA-COMP-012` | `IconButton` | `iconButton.focusRing` | `--evra-icon-button-focu\1-\2ing` | `color.focus.ring` | High-visibility `:focus-visible` halo |
| `EVRA-COMP-013` | `ToggleButton` | `toggleButton.selectedBackground` | `--evra-toggle-button-selecte\1-\2ackground` | `color.selection.background` | Toggled/pressed selection background |
| `EVRA-COMP-013` | `ToggleButton` | `toggleButton.selectedForeground` | `--evra-toggle-button-selecte\1-\2oreground` | `color.selection.foreground` | Toggled/pressed foreground ink |
| `EVRA-COMP-017` | `Divider` | `divider.color` | `--evra-divider-color` | `color.border.subtle` | Hairline divider stroke (`slate.200` Light / `slate.700` Dark) |
| `EVRA-COMP-018` | `Surface` | `surface.background` | `--evra-surface-background` | `color.surface.default` | Surface background role (`canvas`/`default`/`subtle`/`raised`/`overlay`/`inverse`) |
| `EVRA-COMP-018` | `Surface` | `surface.borderColor` | `--evra-surface-borde\1-\2olor` | `color.border.subtle` | Subtle container outline separating elevated/Dark layers |
| `EVRA-COMP-025` | `Input` | `input.background` | `--evra-input-background` | `color.surface.default` | Input box background fill |
| `EVRA-COMP-025` | `Input` | `input.foreground` | `--evra-input-foreground` | `color.text.primary` | Entered field text color |
| `EVRA-COMP-025` | `Input` | `input.placeholder` | `--evra-input-placeholder` | `color.text.muted` | Placeholder text (valid on `surface.default` `4.76:1` L / `7.66:1` D) |
| `EVRA-COMP-025` | `Input` | `input.border` | `--evra-input-border` | `color.border.default` | Default SC 1.4.11 control boundary (`>= 3.0:1`) |
| `EVRA-COMP-025` | `Input` | `input.borderHover` | `--evra-input-borde\1-\2over` | `color.border.strong` | Hovered input border |
| `EVRA-COMP-025` | `Input` | `input.borderFocus` | `--evra-input-borde\1-\2ocus` | `color.border.brand` | Active focus border |
| `EVRA-COMP-025` | `Input` | `input.borderInvalid` | `--evra-input-borde\1-\2nvalid` | `color.status.danger.border` | Validation invalid stroke |
| `EVRA-COMP-034` | `Checkbox` | `checkbox.borderUnchecked` | `--evra-checkbox-borde\1-\2nchecked` | `color.border.default` | Unchecked checkbox boundary (`>= 3.0:1`) |
| `EVRA-COMP-034` | `Checkbox` | `checkbox.backgroundChecked` | `--evra-checkbox-backgroun\1-\2hecked` | `color.selection.backgroundStrong` | Checked/indeterminate solid fill |
| `EVRA-COMP-034` | `Checkbox` | `checkbox.indicatorForeground` | `--evra-checkbox-indicato\1-\2oreground` | `color.selection.foregroundStrong` | Checkmark/dash SVG ink |
| `EVRA-COMP-036` | `Radio` | `radio.borderUnchecked` | `--evra-radio-borde\1-\2nchecked` | `color.border.default` | Unselected radio ring (`>= 3.0:1`) |
| `EVRA-COMP-036` | `Radio` | `radio.dotChecked` | `--evra-radio-do\1-\2hecked` | `color.selection.backgroundStrong` | Selected radio inner indicator & ring |
| `EVRA-COMP-038` | `Switch` | `switch.trackUnchecked` | `--evra-switch-trac\1-\2nchecked` | `color.border.default` | Unchecked switch track (`Slate 500` >= 3.0:1) |
| `EVRA-COMP-038` | `Switch` | `switch.trackChecked` | `--evra-switch-trac\1-\2hecked` | `color.selection.backgroundStrong` | Checked switch track fill |
| `EVRA-COMP-038` | `Switch` | `switch.thumb` | `--evra-switch-thumb` | `color.selection.foregroundStrong` | Switch thumb contrasting cleanly on both track states |
| `EVRA-COMP-039` | `Select` | `select.triggerBackground` | `--evra-select-trigge\1-\2ackground` | `color.surface.default` | Select trigger button surface |
| `EVRA-COMP-039` | `Select` | `select.menuBackground` | `--evra-select-men\1-\2ackground` | `color.surface.overlay` | Dropdown menu popover background |
| `EVRA-COMP-039` | `Select` | `select.optionSelectedBackground` | `--evra-select-optio\1-\2electe\1-\2ackground` | `color.selection.background` | Selected option highlight row |
| `EVRA-COMP-039` | `Select` | `select.optionSelectedForeground` | `--evra-select-optio\1-\2electe\1-\2oreground` | `color.selection.foreground` | Selected option text ink |
| `EVRA-COMP-052` | `ColorInput` | `colorInput.swatchBorder` | `--evra-color-input-swatc\1-\2order` | `color.border.default` | ColorInput preview tile contrast border |
| `EVRA-COMP-054` | `NavBar` | `nav.barBackground` | `--evra-nav-bar-background` | `color.surface.raised` | Shared navigation bar/rail container background |
| `EVRA-COMP-054` | `NavBar` | `nav.itemBackgroundActive` | `--evra-nav-item-background-active` | `color.selection.background` | Active destination highlight |
| `EVRA-COMP-054` | `NavBar` | `nav.itemForegroundActive` | `--evra-nav-item-foreground-active` | `color.selection.foreground` | Active destination label & icon |
| `EVRA-COMP-057` | `Tabs` | `tabs.label` | `--evra-tabs-label` | `color.text.secondary` | Inactive tab text (`6.92:1` on subtle tablist well, honoring DES-PROP-010) |
| `EVRA-COMP-057` | `Tabs` | `tabs.labelActive` | `--evra-tabs-labe\1-\2ctive` | `color.text.brand` | Active tab foreground |
| `EVRA-COMP-057` | `Tabs` | `tabs.indicator` | `--evra-tabs-indicator` | `color.border.brand` | Active tab underline/bar (`nav.indicator.thickness`) |
| `EVRA-COMP-066` | `Badge` | `badge.background` | `--evra-badge-background` | `color.surface.subtle` | Neutral badge fill (variants select `selection.*` or `status.*`) |
| `EVRA-COMP-066` | `Badge` | `badge.foreground` | `--evra-badge-foreground` | `color.text.secondary` | Neutral badge label enforcing `DES-PROP-010` (`6.92:1` Light) |
| `EVRA-COMP-069` | `Card` | `card.background` | `--evra-card-background` | `color.surface.default` | Card surface fill |
| `EVRA-COMP-069` | `Card` | `card.border` | `--evra-card-border` | `color.border.subtle` | Card structural hairline outline |
| `EVRA-COMP-077` | `Table` | `table.headerBackground` | `--evra-table-heade\1-\2ackground` | `color.surface.subtle` | Table header row background |
| `EVRA-COMP-077` | `Table` | `table.rowHover` | `--evra-table-ro\1-\2over` | `color.surface.subtle` | Table row hover fill |
| `EVRA-COMP-077` | `Table` | `table.rowSelected` | `--evra-table-ro\1-\2elected` | `color.selection.background` | Selected row highlight |
| `EVRA-COMP-077` | `Table` | `table.divider` | `--evra-table-divider` | `color.border.subtle` | Cell row divider |
| `EVRA-COMP-082` | `ChartContainer` | `chart.series1` | `--evra-chart-series-1` | `color.chart.1` | Categorical series 1 stroke/fill (`DES-PROP-006`) |
| `EVRA-COMP-082` | `ChartContainer` | `chart.series2` | `--evra-chart-series-2` | `color.chart.2` | Categorical series 2 stroke/fill (`DES-PROP-006`) |
| `EVRA-COMP-082` | `ChartContainer` | `chart.series3` | `--evra-chart-series-3` | `color.chart.3` | Categorical series 3 stroke/fill (`DES-PROP-006`) |
| `EVRA-COMP-082` | `ChartContainer` | `chart.series4` | `--evra-chart-series-4` | `color.chart.4` | Categorical series 4 stroke/fill (`DES-PROP-006`) |
| `EVRA-COMP-082` | `ChartContainer` | `chart.series5` | `--evra-chart-series-5` | `color.chart.5` | Categorical series 5 stroke/fill (`DES-PROP-006`) |
| `EVRA-COMP-082` | `ChartContainer` | `chart.series6` | `--evra-chart-series-6` | `color.chart.6` | Categorical series 6 stroke/fill (`DES-PROP-006`) |
| `EVRA-COMP-082` | `ChartContainer` | `chart.series7` | `--evra-chart-series-7` | `color.chart.7` | Categorical series 7 stroke/fill (`DES-PROP-006`) |
| `EVRA-COMP-082` | `ChartContainer` | `chart.series8` | `--evra-chart-series-8` | `color.chart.8` | Categorical series 8 stroke/fill (`DES-PROP-006`) |
| `EVRA-COMP-082` | `ChartContainer` | `chart.grid` | `--evra-chart-grid` | `color.chart.grid` | Cartesian gridlines (`EXEMPT_DECORATIVE`) |
| `EVRA-COMP-082` | `ChartContainer` | `chart.axis` | `--evra-chart-axis` | `color.chart.axis` | Axis lines and numeric labels |
| `EVRA-COMP-088` | `Alert` | `alert.background` | `--evra-alert-background` | `color.status.info.background` | Alert container fill keyed by `status` variant |
| `EVRA-COMP-088` | `Alert` | `alert.border` | `--evra-alert-border` | `color.status.info.border` | Alert `>= 3.0:1` perimeter |
| `EVRA-COMP-088` | `Alert` | `alert.icon` | `--evra-alert-icon` | `color.status.info.icon` | Non-color status icon (`A11Y-002`) |
| `EVRA-COMP-088` | `Alert` | `alert.foreground` | `--evra-alert-foreground` | `color.status.info.foreground` | Alert title and description ink (`>= 6.81:1`) |
| `EVRA-COMP-093` | `Progress` | `progress.track` | `--evra-progress-track` | `color.surface.subtle` | Progress bar unfilled track |
| `EVRA-COMP-093` | `Progress` | `progress.indicator` | `--evra-progress-indicator` | `color.action.primary.background` | Progress active bar (`>= 5.13:1` vs track) |
| `EVRA-COMP-096` | `Dialog` | `dialog.background` | `--evra-dialog-background` | `color.surface.overlay` | Dialog modal surface (`#FFFFFF` L / `slate.800` D) |
| `EVRA-COMP-096` | `Dialog` | `dialog.scrim` | `--evra-dialog-scrim` | `color.overlay.scrimBase` | Modal backdrop tint (`opacity.scrim`) |
| `EVRA-COMP-098` | `Tooltip` | `tooltip.background` | `--evra-tooltip-background` | `color.overlay.tooltipBackground` | Inverted floating tooltip background (`17.83:1` L / `18.40:1` D) |
| `EVRA-COMP-098` | `Tooltip` | `tooltip.foreground` | `--evra-tooltip-foreground` | `color.overlay.tooltipForeground` | Tooltip text ink |
| `EVRA-COMP-098` | `Tooltip` | `tooltip.border` | `--evra-tooltip-border` | `color.overlay.tooltipBorder` | Tooltip subtle perimeter border |
| `EVRA-COMP-099` | `Popover` | `popover.background` | `--evra-popover-background` | `color.surface.overlay` | Popover floating surface |
| `EVRA-COMP-099` | `Popover` | `popover.border` | `--evra-popover-border` | `color.border.subtle` | Popover border & arrow perimeter |
| `EVRA-COMP-106` | `Drawer` | `drawer.background` | `--evra-drawer-background` | `color.surface.overlay` | Drawer sliding sheet background |
| `EVRA-COMP-106` | `Drawer` | `drawer.handle` | `--evra-drawer-handle` | `color.border.strong` | Drag grabber bar (`>= 3.0:1`) |
| `EVRA-COMP-123` | `CodeBlock` | `codeBlock.background` | `--evra-code-block-background` | `color.surface.subtle` | CodeBlock fenced code container background |
| `EVRA-COMP-123` | `CodeBlock` | `codeBlock.borderColor` | `--evra-code-block-borde\1-\2olor` | `color.border.subtle` | CodeBlock subtle perimeter border |
| `EVRA-COMP-124` | `DiffViewer` | `diffViewer.addedBackground` | `--evra-diff-viewer-adde\1-\2ackground` | `color.status.success.background` | DiffViewer added line highlight fill |
| `EVRA-COMP-124` | `DiffViewer` | `diffViewer.removedBackground` | `--evra-diff-viewer-remove\1-\2ackground` | `color.status.danger.background` | DiffViewer removed line highlight fill |
| `EVRA-COMP-139` | `Overlay` | `overlay.scrim` | `--evra-overlay-scrim` | `color.overlay.scrimBase` | Overlay translucent viewport backdrop tint |
| `EVRA-COMP-146` | `SkipLink` | `skipLink.background` | `--evra-skip-link-background` | `color.action.primary.background` | Visible-on-focus skip-to-content button background |
| `EVRA-COMP-146` | `SkipLink` | `skipLink.foreground` | `--evra-skip-link-foreground` | `color.action.primary.foreground` | SkipLink caption foreground (`>= 5.89:1`) |
| `EVRA-COMP-148` | `Positioner` | `positioner.arrowSize` | `--evra-positioner-arro\1-\2ize` | `overlay.arrowSize` | `Positioner.FloatingArrow` width/height dimensions matching parent overlay |
