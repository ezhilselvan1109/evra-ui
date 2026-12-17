# Phase 05 — Typography, Spacing and Layout Scales

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-589` |
| **Title** | Phase 05 — Typography, Spacing and Layout Scales |
| **Version** | `1.0.2` |
| **Status** | `APPROVED` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Purpose** | Propose numeric typography, spacing, geometry, sizing and responsive scales for cross-platform design review. |
| **Scope** | Font stacks, type scale, spacing, control dimensions, icon/avatar sizes, radius, border, breakpoints and layout constraints. |
| **Related Documents** | [Governance](./00-PHASE-05-DESIGN-FOUNDATION-GOVERNANCE.md), [Color proposal](./01-COLOR-PALETTE-AND-SEMANTIC-TOKENS.md), [Token architecture](../02-architecture/14-DESIGN-TOKEN-ARCHITECTURE.md), [Global token coverage](../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/99-registers/15-M2-3D-GLOBAL-TOKEN-COVERAGE-MATRIX.md) |

## Change History

| Version | Date | Author | Summary of Change | Approval Status |
|---|---|---|---|---|
| `1.0.0` | `2026-12-17` | Principal Design Systems Architect | Initial typography, spacing, geometry, sizing, and responsive layout scale proposals (`eef0165`). | `IN_REVIEW` |
| `1.0.1` | `2026-12-17` | Principal Design Systems Architect & Delivery Lead | Added dated historical reconciliation addendum noting `EVRA-DOC-597` design approval and `EVRA-DOC-614` carried scalar gate (`M05.9`). | `IN_REVIEW` |
| `1.0.2` | `2026-12-17` | Documentation Governance Engineer *(Maintainer Authority: Ezhil)* | Promoted `IN_REVIEW` -> `APPROVED` under `DEC-P5-M058-001` (`ACCEPT_M05_8_CLOSURE`, [`EVRA-DOC-625`](./16-PHASE-05-MAINTAINER-FINAL-DECISION-RECORD.md)); technical content, carried scalar notes, technical risks, and `NOT_TESTED` runtime gates preserved. | `APPROVED` |

## 1. Status

All values are `PROPOSED` candidates. They do not alter EVRA-DOC-050 or any component specification until approved. Platform rendering and text scaling differences must be preserved.

## 2. Typography Recommendation

Recommended default:
- Web sans: `Inter, ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif`.
- Web monospace: `"SFMono-Regular", Consolas, "Liberation Mono", monospace`.
- Web display: use the sans family initially; avoid a separate display face until a brand identity requires one.
- React Native: platform system sans family by default; do not bundle a font asset in this documentation-only phase.
- Native monospace: platform system monospace fallback.

Font licensing, bundled-font strategy, and language coverage require a separate review before font assets are introduced.

## 3. Candidate Type Scale

| Token | Size | Line height | Weight | Intended use |
|---|---:|---:|---:|---|
| `display.lg` | 48px | 56px | 700 | Marketing/display only |
| `display.md` | 40px | 48px | 700 | Large display |
| `heading.xl` | 32px | 40px | 700 | Page title |
| `heading.lg` | 28px | 36px | 650 | Section heading |
| `heading.md` | 24px | 32px | 600 | Component heading |
| `heading.sm` | 20px | 28px | 600 | Compact heading |
| `body.lg` | 18px | 28px | 400 | Lead body |
| `body.md` | 16px | 24px | 400 | Default body |
| `body.sm` | 14px | 20px | 400 | Dense body |
| `label.md` | 14px | 20px | 600 | Control labels |
| `label.sm` | 12px | 16px | 600 | Compact labels |
| `caption` | 12px | 16px | 400 | Supporting metadata |
| `code` | 13px | 20px | 400 | Inline/code content |
| `typography.badge.xs` | 11px | 14px | 600 | Proposed compact badge label |

Fractional font weights are not universally supported by every platform font. Map to supported weights deterministically; validate actual font availability before ratification. The 11px badge candidate requires legibility testing and must not be used for essential dense content without review.

## 4. Weight and Tracking Candidates

| Semantic weight | Numeric candidate | Use |
|---|---:|---|
| regular | 400 | Body |
| medium | 500 | Emphasis |
| semibold | 600 | Labels and headings |
| bold | 700 | Strong headings |
| extrabold | 800 | Display emphasis |

Letter spacing candidate scale: `-0.02em` display, `-0.01em` headings, `0` body, `0.01em` compact uppercase labels. Use tabular numerals for aligned numeric data where supported. Do not apply global negative tracking to body text.

## 5. Spacing Scale

Recommended 4px base grid:

| Token | Candidate |
|---|---:|
| `space.0` | 0px |
| `space.0_5` | 2px |
| `space.1` | 4px |
| `space.2` | 8px |
| `space.3` | 12px |
| `space.4` | 16px |
| `space.5` | 20px |
| `space.6` | 24px |
| `space.8` | 32px |
| `space.10` | 40px |
| `space.12` | 48px |
| `space.16` | 64px |
| `space.20` | 80px |
| `space.24` | 96px |

The fractional token naming must be aligned with EVRA-DOC-050's canonical key grammar before approval. Avoid inventing alternate aliases such as `spacing.4` if the accepted schema uses `space.4`.

## 6. Control and Icon Sizing Candidates

| Token | Candidate | Notes |
|---|---:|---|
| `control.height.sm` | 32px | Dense control; verify component-specific exceptions |
| `control.height.md` | 40px | Default control |
| `control.height.lg` | 48px | Large control |
| `icon.size.xs` | 12px | Proposed DES-PROP-002 |
| `icon.size.sm` | 16px | Proposed |
| `icon.size.md` | 20px | Proposed |
| `icon.size.lg` | 24px | Proposed |
| `icon.size.xl` | 32px | Proposed |
| `avatar.size.xs` | 24px | Proposed coverage gap |
| `avatar.size.sm` | 32px | Proposed |
| `avatar.size.md` | 40px | Proposed |
| `avatar.size.lg` | 48px | Proposed |
| `avatar.size.xl` | 64px | Proposed |

Visual dimensions are not hit-target dimensions. Preserve the approved Web target-size policy and Native `hitSlop` minimums independently.

## 7. Radius and Border Candidates

| Token | Candidate |
|---|---:|
| `radius.none` | 0px |
| `radius.xs` | 2px |
| `radius.sm` | 4px |
| `radius.md` | 6px |
| `radius.lg` | 8px |
| `radius.xl` | 12px |
| `radius.full` | 9999px |
| `border.width.hairline` | platform hairline |
| `border.width.default` | 1px |
| `border.width.strong` | 2px |

Nested surfaces should not accumulate visually excessive radii. A child surface inset within a parent should use a smaller radius or a documented optical correction. React Native hairline uses `StyleSheet.hairlineWidth`; do not force it to equal 1 CSS px.

## 8. Responsive Breakpoint Candidates

| Token | Candidate min-width | Intended range |
|---|---:|---|
| `breakpoint.xs` | 360px | Small phones |
| `breakpoint.sm` | 480px | Large phones |
| `breakpoint.md` | 768px | Tablets / compact layouts |
| `breakpoint.lg` | 1024px | Desktop |
| `breakpoint.xl` | 1280px | Wide desktop |
| `breakpoint.2xl` | 1536px | Large desktop |

Existing EVRA-DOC-050 lists `xs`–`xl`; `2xl` is a proposed extension and requires schema review. Breakpoints must be content-driven and must not be used as device detection. Native should resolve responsive behavior using window dimensions, not CSS media queries.

## 9. Container and Overlay Width Candidates

| Token | Candidate max-width |
|---|---:|
| `dialog.maxWidth.xs` | 320px |
| `dialog.maxWidth.sm` | 384px |
| `dialog.maxWidth.md` | 512px |
| `dialog.maxWidth.lg` | 640px |
| `dialog.maxWidth.xl` | 768px |
| `dialog.maxWidth.full` | 100% of available safe content width |

Dialog/Drawer sizing must preserve viewport gutters, safe areas, scrollability, and keyboard avoidance. React Native BottomSheet detents are proportions of the available container, not absolute pixel heights.

## 10. Open Review Items

- [ ] Confirm Inter suitability, licensing and language coverage.
- [ ] Confirm type scale and platform weight mapping.
- [ ] Ratify spacing token key grammar.
- [ ] Ratify control height and icon/avatar scales.
- [ ] Ratify radius and border scale.
- [ ] Ratify breakpoint values and whether `2xl` extends the schema.
- [ ] Ratify dialog max-width presets.
- [ ] Validate font scaling without clipping fixed-height Native controls.

No value in this document is an approved token.

---

## Historical Reconciliation Addendum (`2026-12-17`)

> [!NOTE]
> Preserves the original `v1.0.0` authoring snapshot above intact while recording downstream approval and verification status.

1. **Design Decision Alignment (`EVRA-DOC-597`):** Section `1` (`All values are PROPOSED candidates`) and the closing `v1.0.0` sentence above reflect the pre-ratification M05.1 draft state. Subsequently, [`EVRA-DOC-597`](./10-PHASE-05-MAINTAINER-APPROVAL-RECORD.md) (`APPROVED`, `2026-12-17`) formally approved `DES-UNRES-001` baseline typography/spacing/radius/breakpoint scales and `DES-PROP-002`–`003` (`icon.size.*`, `avatar.size.*`, `typography.badge.xs`, container widths, and BottomSheet detents).
2. **Component Consumption & Carried Scalar Constants:** All Layer 2 typography, spacing, sizing, radius, and breakpoint roles derived from these scales are consumed across `155 / 155` canonical components (`EVRA-DOC-598`–`615`), while unresolved exact non-color numeric literals (such as `space.0_5` key syntax and RN `BottomSheet` engine spring constants) are tracked in [`EVRA-DOC-614`](./component-token-mapping/16-UNRESOLVED-MAPPING-REGISTER.md) and [`EVRA-DOC-624`](./15-PHASE-05-FINAL-RISK-REGISTER.md) (`RISK-P5-002`) for `M05.9` TypeScript lock.
3. **Runtime & Lifecycle Boundary:** Native `allowFontScaling` reflow/clipping verification remains **`NOT_TESTED`** (`M057-RUN-03`, `RISK-P5-005`). This file stays `IN_REVIEW` pending final M05.8 Maintainer file-promotion under [`EVRA-DOC-621`](./12-M05-8-FINAL-MAINTAINER-ACCEPTANCE-REPORT.md).
