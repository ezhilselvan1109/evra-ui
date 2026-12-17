# Phase 04 M2.3-D — Global Design-Token Coverage Matrix (`EVRA-DOC-050`)

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-579` |
| **Title** | Phase 04 M2.3-D — Global Design-Token Coverage Matrix (`EVRA-DOC-050`) |
| **Version** | `1.0.0` |
| **Status** | `READY_FOR_REVIEW` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Design Systems & Token Architect |
| **Reviewer** | `Ezhil` *(Maintainer Review Gate)* |
| **Purpose** | Map all 7 `EVRA-DOC-050` token domains across the 155 specs and isolate missing sub-token keys cleanly as `DESIGN_PROPOSAL`. |
| **Scope** | Layer 1 & 2 `@evra-ui/tokens` vs local Layer 3 `--evra-<slug>-*` (`EVRA-ADR-006`). |
| **Related Documents** | [14-DESIGN-TOKEN-ARCHITECTURE.md](../../../../02-architecture/14-DESIGN-TOKEN-ARCHITECTURE.md), [20-M2-3D-DESIGN-DECISIONS-AND-PROPOSALS-REGISTER.md](./20-M2-3D-DESIGN-DECISIONS-AND-PROPOSALS-REGISTER.md) |

## Change History

| Version | Date | Author | Summary of Change | Approval Status |
|---|---|---|---|---|
| `1.0.0` | `2026-12-17` | Principal Design Systems Architect | Authored cross-component M2.3-D design deliverable (`v0.3.0`). | `READY_FOR_REVIEW` |

---
## 1. Token Domain Coverage Audit (`EVRA-DOC-050` Categories)

| `EVRA-DOC-050` Token Family | Approved Schema Keys (`EXISTING_APPROVED_TOKEN`) | Primary Consumer Component Domains | Identified Gap Keys (`DESIGN_PROPOSAL`) |
|---|---|---|---|
| **Color (`color`)** | `surface.*`, `text.*`, `border.*`, `action.<role>.*`, `status.*`, `focus.ring` | `01`–`07` styled & visual surfaces (`~132` components) | Categorical chart palette ramp (`chart.1`..`8`) + exact hex literals deferred to Phase 05 |
| **Typography (`typography`)** | `display`, `heading.*`, `body.*`, `label.*`, `caption`, `code` | Typography, Forms, Data Display, Navigation | Compact `xs` micro-badge font step (`typography.badge.xs` `DESIGN_PROPOSAL`) |
| **Spacing & Sizing (`spacing`)** | `space.*`, `layout.gap.*`, `inset.*`, `control.height.(sm|md|lg)` | All layout & control components | `avatar.size.(xs..xl)`, `icon.size.(xs..xl)`, `dialog.maxWidth.(xs..xl)`, border divider hairline |
| **Radius & Border (`radius`, `border`)** | `radius.(none|xs|sm|md|lg|full)`, `control`, `container`, `overlay`, `focusRingWidth`, `focusRingOffset` | Surfaces, inputs, avatars, badges, overlays | Explicit pill/tab indicator stroke width (`nav.indicator.thickness` `DESIGN_PROPOSAL`) |
| **Elevation (`elevation`)** | Levels `0..N`, `surface.raised`, `overlay.popover`, `overlay.modal` | `Surface`, `Card`, `Dialog`, `Drawer`, `Popover`, `Tooltip`, `Menu` | Dark-mode per-step tint percentages deferred to Phase 05 `@evra-ui/tokens` |
| **Motion & Opacity (`motion`, `opacity`)** | Durations `instant..slow`, easing `standard`/`emphasized`, `transition.interactive`, `overlay.backdrop`, `disabled` | Stateful/animated controls (`Accordion`, `Switch`, `Dialog`, `Toast`, `Spinner`) | Spring tension/damping curves for RN gesture `BottomSheet` (`DESIGN_PROPOSAL`) |
| **Z-Index & Breakpoints (`zIndex`, `breakpoint`)** | `base`, `sticky`, `dropdown`, `overlay`, `modal`, `toast`; `breakpoint.xs`–`xl` | Overlays (`Portal`, `Dialog`, `Drawer`), `NavBar`, responsive layout shells | Sub-layer relative offsets (`overlay.arrowSize` `DESIGN_PROPOSAL`) |
