# Phase 04 M2.3-D — Cross-Component Visual Consistency Matrix (`19` Core Families)

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-580` |
| **Title** | Phase 04 M2.3-D — Cross-Component Visual Consistency Matrix (`19` Core Families) |
| **Version** | `1.0.0` |
| **Status** | `READY_FOR_REVIEW` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Design Systems Architect |
| **Reviewer** | `Ezhil` *(Maintainer Review Gate)* |
| **Purpose** | Verify uniform visual geometry, typography, spacing, focus treatment, and state consistency across 19 foundational EVRA UI components. |
| **Scope** | `Button`, `IconButton`, `Input`, `Textarea`, `Select`, `Checkbox`, `Radio`, `Switch`, `FormField`, `Dialog`, `Drawer`, `Popover`, `Tooltip`, `Card`, `Surface`, `Typography`, `Table`, `Tabs`, `Menu`. |
| **Related Documents** | [06-M2-3D-VARIANT-AND-SIZE-STANDARDS.md](../00-governance/design-governance/06-M2-3D-VARIANT-AND-SIZE-STANDARDS.md), [08-M2-3-API-CONSISTENCY-MATRIX.md](./08-M2-3-API-CONSISTENCY-MATRIX.md) |

## Change History

| Version | Date | Author | Summary of Change | Approval Status |
|---|---|---|---|---|
| `1.0.0` | `2026-12-17` | Principal Design Systems Architect | Authored cross-component M2.3-D design deliverable (`v0.3.0`). | `READY_FOR_REVIEW` |

---
## 1. Audited `19`-Component Visual Consistency Table

| Component | `EVRA-COMP` | Control / Surface Geometry | Typography Token | Focus Ring (`SC 2.4.11`) | Color & Contrast Guarantee (`A11Y-009`) | Visual Exceptions & Notes |
|---|---|---|---|---|---|---|
| `Button` | `011` | `control.height.(sm|md|lg)`, inline-flex center | `typography.label.*` | Outer `focus.ring` >= `3:1` | `action.*` bg/fg >= `4.5:1` | Keeps width stable when `loading=true` |
| `IconButton` | `012` | Square `width === height` (`sm` pads `hitSlop`) | `N/A` (icon slot) | Outer `focus.ring` >= `3:1` | `action.*` + mandatory `aria-label` | Zero text children |
| `Input` | `025` | `control.height.(sm|md|lg)`, horizontal inset | `typography.body.*` | `focus.ring` + `status.error.border` | Border >= `3:1`, text >= `4.5:1` | Matches `Button` height seamlessly in inline toolbars |
| `Textarea` | `027` | Multi-line min-rows height + top vertical alignment | `typography.body.*` | Matches `Input` outline | Matches `Input` tokens | Auto-resize forces `resize: none` |
| `Select` | `039` | Trigger matches `Input` height + `zIndex.dropdown` listbox | `typography.body.*` | Trigger `focus.ring` + highlighted option | Selected checkmark + bg tint (`A11Y-002`) | Mobile RN switches cleanly to Modal sheet |
| `Checkbox` | `034` | Square `control` box inside >= `24px`/`44pt` target pad | Adjacent `FormLabel` | Focus halo centered around box | Filled `action.primary.bg` + checkmark glyph | Supports tri-state `'mixed'` hyphen icon |
| `Radio` | `036` | Circular box inside >= `24px`/`44pt` target pad | Adjacent `FormLabel` | Halo centered around circle | Border + inner dot glyph (`A11Y-002`) | Strictly paired inside `RadioGroup` |
| `Switch` | `038` | Pill track (`radius.full`) + circular thumb | Adjacent label | Pill `focus.ring` | High-contrast track + inner dot position shift | Motion snaps to `0ms` under `ReducedMotion` |
| `FormField` | `020` | Vertical stack (`Label -> Control -> Helper/Error`) | `label.*` + `caption` | Delegated to child control | `status.error.fg` paired with error icon (`A11Y-002`) | Error ID precedes Helper in `aria-describedby` |
| `Dialog` | `096` | Modal max-width `xs`–`xl` centered on `zIndex.modal` | `heading.*` + `body.*` | `FocusScope` trapped inside surface card | `surface.raised` + `overlay.modal` + backdrop | Internal `ScrollArea` keeps footer sticky |
| `Drawer` | `106` | Edge-docked full viewport height/width `sm`–`full` | `heading.*` + `body.*` | `FocusScope` trapped + `:focus-visible` Close | `surface.raised` + directional shadow edge | `start`/`end` invert symmetrically under RTL |
| `Popover` | `099` | Anchored `zIndex.dropdown` + optional `FloatingArrow` | `body.*` | Initial focus entry + `Escape` restore | `surface.raised` + `elevation.overlay.popover` | `Positioner` flips cleanly to avoid trigger cover |
| `Tooltip` | `098` | Compact floating pill (`max-width` capped cleanly) | `typography.caption` | Zero trapped focus; `Escape` dismisses (`1.4.13`) | High-contrast inverse/elevated surface | Strictly excludes interactive child triggers |
| `Card` | `069` | Container `padding` (`none`..`lg`), `radius.lg` | Inherited child `Heading`/`Body` | Delegated cleanly to inner actions | `surface.raised` / `border.subtle` | Strictly domain-agnostic (`EVRA-DOC-009`) |
| `Surface` | `018` | `elevation` steps `0`–`4`, `radius.*` | None (pure backdrop) | None | `>= 3:1` dark-mode hairline border option | Dark elevation lifts surface tint deterministically |
| `Typography` | `006` | Flow/truncated inline or block text | `body.*`, `caption`, `label.*` | None | Foreground pairs `>= 4.5:1` (`>= 3:1` large) | Always preserves `allowFontScaling` (`A11Y-018`) |
| `Table` | `077` | `density` (`compact`..`comfortable`), `ScrollArea` | `body.*` + `label.*` `<th>` | `tabIndex={0}` strictly on overflow wrapper | Zebra `surface.subtle` + crisp `border.subtle` | RN switches cleanly to synced header scroll/cards |
| `Tabs` | `057` | Horizontal/vertical strip + indicator bar (`2px–3px`) | `label.*` | `RovingFocusGroup` single-tabstop | Indicator + text contrast + `aria-selected` | Supports `automatic` vs `manual` activation |
| `Menu` | `061` | Vertical floating `zIndex.dropdown` item list | `body.*` / `label.*` | `RovingFocusGroup` active background fill | Semantic destructive red + warning icon (`A11Y-002`) | Anchored via `Positioner` / long-press on `ContextMenu` |
