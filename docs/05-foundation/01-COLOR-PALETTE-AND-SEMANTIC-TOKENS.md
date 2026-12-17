# Phase 05 — Color Palette and Semantic Token Proposal

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-588` |
| **Title** | Phase 05 — Color Palette and Semantic Token Proposal |
| **Version** | `1.0.0` |
| **Status** | `IN_REVIEW` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Purpose** | Propose an engineering-recommended color direction and explicit primitive/semantic Light and Dark token candidates for Maintainer review. |
| **Scope** | Color primitive ramps, semantic roles, theme mappings, contrast policy and visual-direction rationale; no runtime token source is created. |
| **Related Documents** | [Governance](./00-PHASE-05-DESIGN-FOUNDATION-GOVERNANCE.md), [Token architecture](../02-architecture/14-DESIGN-TOKEN-ARCHITECTURE.md), [Accessibility architecture](../02-architecture/16-ACCESSIBILITY-ARCHITECTURE.md), [M2.3-D decision register](../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/99-registers/20-M2-3D-DESIGN-DECISIONS-AND-PROPOSALS-REGISTER.md) |

## 1. Status and Decision Boundary

All hex values and mappings below are **candidate values only**. They are not an approved EVRA brand identity. They must not be copied into runtime source or component CSS until Maintainer sign-off. This proposal addresses `DES-UNRES-001` but does not close it.

## 2. Recommended Visual Direction

Recommendation: a restrained, product-oriented interface with an indigo/blue-violet action hue, cool slate neutrals, clear surface separation, compact-but-readable controls, and restrained elevation.

Rationale:
- Indigo provides a recognizable action color without forcing a warm or highly saturated brand identity.
- Slate neutrals provide a cool, neutral canvas suitable for dense developer-facing interfaces.
- Semantic status hues remain distinct from the brand hue.
- Light and Dark modes use separately selected semantic mappings rather than mechanically inverting every primitive.

This is an engineering starting point, not a market/brand research conclusion.

## 3. Candidate Primitive Ramps

### 3.1 Brand / Indigo

| Step | Candidate |
|---|---|
| 50 | `#EEF2FF` |
| 100 | `#E0E7FF` |
| 200 | `#C7D2FE` |
| 300 | `#A5B4FC` |
| 400 | `#818CF8` |
| 500 | `#6366F1` |
| 600 | `#4F46E5` |
| 700 | `#4338CA` |
| 800 | `#3730A3` |
| 900 | `#312E81` |
| 950 | `#1E1B4B` |

### 3.2 Neutral / Slate

| Step | Candidate |
|---|---|
| 50 | `#F8FAFC` |
| 100 | `#F1F5F9` |
| 200 | `#E2E8F0` |
| 300 | `#CBD5E1` |
| 400 | `#94A3B8` |
| 500 | `#64748B` |
| 600 | `#475569` |
| 700 | `#334155` |
| 800 | `#1E293B` |
| 900 | `#0F172A` |
| 950 | `#020617` |

### 3.3 Status Ramps

| Role | Candidate 50 | Candidate 100 | Candidate 500 | Candidate 600 | Candidate 700 | Candidate 800 |
|---|---|---|---|---|---|---|
| Success | `#F0FDF4` | `#DCFCE7` | `#22C55E` | `#16A34A` | `#15803D` | `#166534` |
| Warning | `#FFFBEB` | `#FEF3C7` | `#F59E0B` | `#D97706` | `#B45309` | `#92400E` |
| Danger | `#FEF2F2` | `#FEE2E2` | `#EF4444` | `#DC2626` | `#B91C1C` | `#991B1B` |
| Info | `#EFF6FF` | `#DBEAFE` | `#3B82F6` | `#2563EB` | `#1D4ED8` | `#1E40AF` |

Intermediate status ramp stops may be added only when justified by semantic use; this proposal does not claim a complete status ramp registry.

## 4. Candidate Semantic Mapping

| Semantic role | Light candidate | Dark candidate |
|---|---|---|
| `color.surface.canvas` | neutral.50 | neutral.950 |
| `color.surface.subtle` | neutral.100 | neutral.900 |
| `color.surface.default` | `#FFFFFF` | neutral.900 |
| `color.surface.raised` | `#FFFFFF` | neutral.800 |
| `color.surface.overlay` | `#FFFFFF` | neutral.800 |
| `color.text.primary` | neutral.900 | neutral.50 |
| `color.text.secondary` | neutral.700 | neutral.200 |
| `color.text.muted` | neutral.600 | neutral.300 |
| `color.text.inverse` | `#FFFFFF` | neutral.950 |
| `color.border.subtle` | neutral.200 | neutral.800 |
| `color.border.default` | neutral.300 | neutral.700 |
| `color.border.strong` | neutral.500 | neutral.500 |
| `color.action.primary.bg` | brand.700 | brand.400 |
| `color.action.primary.fg` | `#FFFFFF` | neutral.950 |
| `color.action.primary.hover` | brand.800 | brand.300 |
| `color.action.primary.pressed` | brand.900 | brand.500 |
| `color.focus.ring` | brand.700 | brand.300 |

The semantic names must be reconciled with the exact approved keys in EVRA-DOC-050 before any schema change. The table is a mapping proposal, not permission to rename existing keys.

## 5. Candidate Contrast Calculation

Ratios below are computed using the WCAG relative-luminance contrast formula against the exact hex pairs shown. The status is limited to the stated threshold; it does not certify the entire theme.

| Pair | Foreground | Background | Ratio | Result |
|---|---|---|---:|---|
| White on brand.700 | `#FFFFFF` | `#4338CA` | 7.90:1 | PASS (normal text) |
| White on brand.800 | `#FFFFFF` | `#3730A3` | 9.93:1 | PASS (normal text) |
| White on success.700 | `#FFFFFF` | `#15803D` | 5.02:1 | PASS (normal text) |
| White on warning.800 | `#FFFFFF` | `#92400E` | 7.09:1 | PASS (normal text) |
| White on danger.700 | `#FFFFFF` | `#B91C1C` | 6.47:1 | PASS (normal text) |
| White on info.700 | `#FFFFFF` | `#1D4ED8` | 6.70:1 | PASS (normal text) |
| slate.900 on white | `#0F172A` | `#FFFFFF` | 17.85:1 | PASS (normal text) |
| slate.700 on white | `#334155` | `#FFFFFF` | 10.35:1 | PASS (normal text) |
| slate.600 on white | `#475569` | `#FFFFFF` | 7.58:1 | PASS (normal text) |
| slate.500 on white | `#64748B` | `#FFFFFF` | 4.76:1 | PASS (normal text) |
| slate.200 on slate.950 | `#E2E8F0` | `#020617` | 16.36:1 | PASS (normal text) |
| brand.300 on slate.950 | `#A5B4FC` | `#020617` | 10.12:1 | PASS (normal text) |
| brand.400 on slate.950 | `#818CF8` | `#020617` | 6.76:1 | PASS (normal text) |
| brand.200 on slate.900 | `#C7D2FE` | `#0F172A` | 11.97:1 | PASS (normal text) |
| white on slate.900 | `#FFFFFF` | `#0F172A` | 17.85:1 | PASS (normal text) |

Normal text target is at least 4.5:1. Large text and non-text UI boundaries/focus indicators use the applicable 3:1 threshold under the existing EVRA policy. A ratio that passes 3:1 is not thereby approved for normal text.

## 6. Required Contrast Matrix Before Ratification

The final matrix must enumerate every semantic foreground/background pairing actually used by default components in both modes, including:
- primary, secondary, muted, inverse and disabled text;
- action background/foreground/hover/pressed pairs;
- status foreground/background/border pairs;
- input, selected, checked, invalid and disabled states;
- focus rings against adjacent surfaces;
- chart categorical series against chart surfaces.

Do not use a single representative pair as evidence for an entire role family. Disabled-state treatment must follow the documented WCAG exceptions and must not be used to excuse insufficient contrast for ordinary content.

## 7. Chart Categorical Ramp — DES-PROP-006

Candidate direction: eight perceptually separated categorical hues, each paired with a non-color discriminator (dash, marker, texture, or pattern) where chart semantics permit. Color alone must never be the only series identifier. The exact eight-color Light/Dark chart ramp remains a proposal requiring visual and contrast review; do not infer that the status palette is suitable for categorical chart series.

## 8. Approval Checklist

- [ ] Brand hue and neutral tone accepted.
- [ ] Primitive ramp values accepted.
- [ ] Light semantic mapping accepted.
- [ ] Dark semantic mapping accepted.
- [ ] Status semantic mappings accepted.
- [ ] Full component-used contrast matrix reviewed.
- [ ] Chart categorical palette and pattern rules reviewed.
- [ ] DES-UNRES-001 explicitly closed by Maintainer.

Until all applicable decisions are approved, every value in this document remains `PROPOSED`.
