# EVRA UI WCAG 2.2 AA Contrast Validation Matrix

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-595` |
| **Title** | EVRA UI WCAG 2.2 AA Contrast Validation Matrix |
| **Version** | `1.0.1` |
| **Status** | `APPROVED` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Accessibility Architect & Design Systems Architect |
| **Reviewer** | `Ezhil` *(Maintainer Approval Gate)* |
| **Purpose** | Provide reproducible WCAG 2.2 relative luminance calculations and an exhaustive per-pair Light & Dark contrast validation matrix covering text, interactive states, validation borders, focus rings, disabled exceptions, and 8-series charts. |
| **Scope** | All semantic color pairings defined in `EVRA-DOC-588`; zero blanket "theme passes" claims (`DEC-P1-001`, `A11Y-009`). |
| **Related Documents** | [01-COLOR-PALETTE-AND-SEMANTIC-TOKENS.md](./01-COLOR-PALETTE-AND-SEMANTIC-TOKENS.md), [07-VISUAL-COLOR-SWATCH-REFERENCE.md](./07-VISUAL-COLOR-SWATCH-REFERENCE.md), [03-ELEVATION-MOTION-AND-ACCESSIBILITY-MATRIX.md](./03-ELEVATION-MOTION-AND-ACCESSIBILITY-MATRIX.md), [16-ACCESSIBILITY-ARCHITECTURE.md](../02-architecture/16-ACCESSIBILITY-ARCHITECTURE.md) |

## Change History

| Version | Date | Author | Summary of Change | Approval Status |
|---|---|---|---|---|
| `1.0.0` | `2026-12-17` | Accessibility Architect | Generated full reproducible WCAG 2.2 Level AA contrast matrix across Light & Dark semantic pairs, state borders, and charts. | `IN_REVIEW` |
| `1.0.1` | `2026-12-17` | Documentation Governance Engineer *(Maintainer Authority: Ezhil)* | Promoted `IN_REVIEW` -> `APPROVED` under `DEC-P5-M058-001` (`ACCEPT_M05_8_CLOSURE`, [`EVRA-DOC-625`](./16-PHASE-05-MAINTAINER-FINAL-DECISION-RECORD.md)); technical content, carried scalar notes, technical risks, and `NOT_TESTED` runtime gates preserved. | `APPROVED` |

---

## 1. Reproducible WCAG 2.2 Relative Luminance Algorithm

Per W3C WCAG 2.2 (`1.4.3`, `1.4.6`, `1.4.11`), EVRA's `@evra-ui/theme` `calculateContrastRatio(fg, bg)` computes:

1. Convert hex `#RRGGBB` to normalized `8`-bit sRGB channels `C_srgb = channel / 255`.
2. Linearize each channel:
   `C_lin = C_srgb / 12.92` if `C_srgb <= 0.04045` else `((C_srgb + 0.055) / 1.055) ** 2.4`.
3. Relative luminance: `L = 0.2126 * R_lin + 0.7152 * G_lin + 0.0722 * B_lin`.
4. Contrast ratio: `CR = (max(L1, L2) + 0.05) / (min(L1, L2) + 0.05)`.

### Applicable Thresholds (`A11Y-009`, `DEC-P1-001`)
* **Normal Text (`< 18pt` or `< 14pt` bold):** `>= 4.50:1` (`SC 1.4.3`).
* **Large Text (`>= 18pt` or `>= 14pt` bold) & Non-Text UI Components / Focus Indicators / Chart Graphics:** `>= 3.00:1` (`SC 1.4.3`, `SC 1.4.11`, `SC 2.4.11`).
* **Exempted Pairs (`DOC_EXCEPTION`):** Inactive/disabled component states (`SC 1.4.3` / `1.4.11`) and purely decorative hairline dividers (`color.border.subtle`, `color.chart.grid`) are measured and explicitly marked `EXEMPT_DECORATIVE` or `EXEMPT_DISABLED` rather than silently omitted.

---

## 2. Explicit Failures, Restrictions & Exceptions Summary

No blanket pass claim is made. Audit execution identified the following non-passing or restricted combinations that component implementations **MUST** honor:

| Theme | Combination | Measured CR | Normative Status | Mandatory Architectural Rule |
|---|---|---:|---|---|
| **Light** | `color.text.muted` (`#62748E`) on `color.surface.subtle` (`#F1F5F9`) | `4.35:1` | **`FAIL (<4.5:1 normal text)`** | **Prohibited for small `<18pt` body text on `surface.subtle`.** Use `color.text.secondary` (`#45556C`, `6.92:1`) or `color.text.primary` (`#0F172B`, `16.28:1`) on `surface.subtle`. Valid on `canvas` (`4.55:1`) and `default` (`4.76:1`). |
| **Light / Dark** | Adjacent abutting Chart Series (`chart.i` vs `chart.i+1`) | `1.05:1`–`1.64:1` | **`FAIL (<3.0:1 pairwise fill)`** | Stacked/pie segments MUST render a `1px–2px` `color.surface.default` gap (`3.22:1`–`10.55:1` edge separation) AND offer pattern/marker encodings (`DES-PROP-006`). |
| **Light / Dark** | `color.text.disabled` on `color.surface.disabled` | `2.40:1` (L) / `2.47:1` (D) | **`EXEMPT_DISABLED`** | WCAG 2.2 `SC 1.4.3` inactive UI component exemption. Do not rely on `disabled` text color for readable tooltips/help messages. |
| **Light / Dark** | `color.border.subtle` / `color.chart.grid` on `color.surface.default` | `1.23:1` (L) / `1.72:1` (D) | **`EXEMPT_DECORATIVE`** | Strictly structural/hairline dividers; NEVER bind `border.subtle` to interactive `<Input>`, `<Select>`, `<Checkbox>`, `<Radio>`, or `<Switch>` control bounds (use `color.border.default` `4.76:1` L / `3.74:1` D). |

---

## 3. Complete Contrast Validation Matrix

### 3.1 Text & Surface Pairings

| Pairing Evaluated | Target / Rule | Light Pair (`fg` on `bg`) | Light CR | Light Result | Dark Pair (`fg` on `bg`) | Dark CR | Dark Result |
|---|---|---|---:|---|---|---:|---|
| Primary text on Canvas | >=4.5:1 (SC 1.4.3) | `#0F172B` on `#F8FAFC` | `17.04:1` | **PASS** | `#F8FAFC` on `#020618` | `19.27:1` | **PASS** |
| Primary text on Default Surface | >=4.5:1 (SC 1.4.3) | `#0F172B` on `#FFFFFF` | `17.83:1` | **PASS** | `#F8FAFC` on `#0F172B` | `17.04:1` | **PASS** |
| Primary text on Subtle Surface | >=4.5:1 (SC 1.4.3) | `#0F172B` on `#F1F5F9` | `16.28:1` | **PASS** | `#F8FAFC` on `#1D293D` | `13.97:1` | **PASS** |
| Primary text on Raised Surface | >=4.5:1 (SC 1.4.3) | `#0F172B` on `#FFFFFF` | `17.83:1` | **PASS** | `#F8FAFC` on `#1D293D` | `13.97:1` | **PASS** |
| Secondary text on Canvas | >=4.5:1 (SC 1.4.3) | `#45556C` on `#F8FAFC` | `7.25:1` | **PASS** | `#CAD5E2` on `#020618` | `13.56:1` | **PASS** |
| Secondary text on Default Surface | >=4.5:1 (SC 1.4.3) | `#45556C` on `#FFFFFF` | `7.58:1` | **PASS** | `#CAD5E2` on `#0F172B` | `12.00:1` | **PASS** |
| Secondary text on Subtle Surface | >=4.5:1 (SC 1.4.3) | `#45556C` on `#F1F5F9` | `6.92:1` | **PASS** | `#CAD5E2` on `#1D293D` | `9.83:1` | **PASS** |
| Muted text on Canvas | >=4.5:1 (SC 1.4.3) | `#62748E` on `#F8FAFC` | `4.55:1` | **PASS** | `#90A1B9` on `#020618` | `7.66:1` | **PASS** |
| Muted text on Default Surface | >=4.5:1 (SC 1.4.3) | `#62748E` on `#FFFFFF` | `4.76:1` | **PASS** | `#90A1B9` on `#0F172B` | `6.78:1` | **PASS** |
| Muted text on Subtle Surface (Restricted) | >=4.5:1 (SC 1.4.3) | `#62748E` on `#F1F5F9` | `4.35:1` | **FAIL** | `#90A1B9` on `#1D293D` | `5.56:1` | **PASS** |
| Inverse text on Inverse Surface | >=4.5:1 (SC 1.4.3) | `#FFFFFF` on `#0F172B` | `17.83:1` | **PASS** | `#020618` on `#F1F5F9` | `18.40:1` | **PASS** |
| Brand text on Default Surface | >=4.5:1 (SC 1.4.3) | `#7008E7` on `#FFFFFF` | `7.30:1` | **PASS** | `#C4B4FF` on `#0F172B` | `9.61:1` | **PASS** |
| Brand text on BrandSubtle Surface | >=4.5:1 (SC 1.4.3) | `#7008E7` on `#F5F3FF` | `6.65:1` | **PASS** | `#C4B4FF` on `#2F0D68` | `8.21:1` | **PASS** |
| Brand text on Subtle Surface | >=4.5:1 (SC 1.4.3) | `#7008E7` on `#F1F5F9` | `6.66:1` | **PASS** | `#C4B4FF` on `#1D293D` | `7.88:1` | **PASS** |
| Link text on Default Surface | >=4.5:1 (SC 1.4.3) | `#7008E7` on `#FFFFFF` | `7.30:1` | **PASS** | `#C4B4FF` on `#0F172B` | `9.61:1` | **PASS** |
| Disabled text on Disabled Surface | EXEMPT_DISABLED | `#90A1B9` on `#F1F5F9` | `2.40:1` | EXEMPT_DISABLED | `#62748E` on `#1D293D` | `3.07:1` | EXEMPT_DISABLED |

### 3.2 Interactive Buttons (Default, Hover, Pressed, Border)

| Pairing Evaluated | Target / Rule | Light Pair (`fg` on `bg`) | Light CR | Light Result | Dark Pair (`fg` on `bg`) | Dark CR | Dark Result |
|---|---|---|---:|---|---|---:|---|
| Primary CTA fg on bg | >=4.5:1 (SC 1.4.3) | `#FFFFFF` on `#7F22FE` | `5.89:1` | **PASS** | `#020618` on `#A684FF` | `7.07:1` | **PASS** |
| Primary CTA fg on bgHover | >=4.5:1 (SC 1.4.3) | `#FFFFFF` on `#7008E7` | `7.30:1` | **PASS** | `#020618` on `#C4B4FF` | `10.87:1` | **PASS** |
| Primary CTA fg on bgPressed | >=4.5:1 (SC 1.4.3) | `#FFFFFF` on `#5D0EC0` | `9.17:1` | **PASS** | `#020618` on `#8E51FF` | `4.58:1` | **PASS** |
| Primary CTA bg vs Canvas | >=3.0:1 (SC 1.4.11) | `#7F22FE` on `#F8FAFC` | `5.63:1` | **PASS** | `#A684FF` on `#020618` | `7.07:1` | **PASS** |
| Primary CTA bg vs Default Surface | >=3.0:1 (SC 1.4.11) | `#7F22FE` on `#FFFFFF` | `5.89:1` | **PASS** | `#A684FF` on `#0F172B` | `6.25:1` | **PASS** |
| Primary CTA bg vs Raised Surface | >=3.0:1 (SC 1.4.11) | `#7F22FE` on `#FFFFFF` | `5.89:1` | **PASS** | `#A684FF` on `#1D293D` | `5.13:1` | **PASS** |
| Secondary Button fg on bg | >=4.5:1 (SC 1.4.3) | `#0F172B` on `#FFFFFF` | `17.83:1` | **PASS** | `#F8FAFC` on `#1D293D` | `13.97:1` | **PASS** |
| Secondary Button fg on bgHover | >=4.5:1 (SC 1.4.3) | `#0F172B` on `#F1F5F9` | `16.28:1` | **PASS** | `#F8FAFC` on `#314158` | `9.90:1` | **PASS** |
| Secondary Button fg on bgPressed | >=4.5:1 (SC 1.4.3) | `#0F172B` on `#E2E8F0` | `14.46:1` | **PASS** | `#F8FAFC` on `#45556C` | `7.25:1` | **PASS** |
| Secondary Button border vs Default Surface | >=3.0:1 (SC 1.4.11) | `#62748E` on `#FFFFFF` | `4.76:1` | **PASS** | `#62748E` on `#0F172B` | `3.74:1` | **PASS** |
| Secondary Button border vs Canvas | >=3.0:1 (SC 1.4.11) | `#62748E` on `#F8FAFC` | `4.55:1` | **PASS** | `#62748E` on `#020618` | `4.23:1` | **PASS** |
| Subtle Button fg on bg | >=4.5:1 (SC 1.4.3) | `#5D0EC0` on `#F5F3FF` | `8.36:1` | **PASS** | `#DDD6FF` on `#2F0D68` | `10.98:1` | **PASS** |
| Subtle Button fg on bgHover | >=4.5:1 (SC 1.4.3) | `#5D0EC0` on `#EDE9FE` | `7.73:1` | **PASS** | `#DDD6FF` on `#4D179A` | `7.95:1` | **PASS** |
| Subtle Button fg on bgPressed | >=4.5:1 (SC 1.4.3) | `#5D0EC0` on `#DDD6FF` | `6.61:1` | **PASS** | `#DDD6FF` on `#5D0EC0` | `6.61:1` | **PASS** |

### 3.3 Form Inputs, Validation Borders, Selection & Focus Rings

| Pairing Evaluated | Target / Rule | Light Pair (`fg` on `bg`) | Light CR | Light Result | Dark Pair (`fg` on `bg`) | Dark CR | Dark Result |
|---|---|---|---:|---|---|---:|---|
| Input default border vs Default Surface | >=3.0:1 (SC 1.4.11) | `#62748E` on `#FFFFFF` | `4.76:1` | **PASS** | `#62748E` on `#0F172B` | `3.74:1` | **PASS** |
| Input default border vs Canvas | >=3.0:1 (SC 1.4.11) | `#62748E` on `#F8FAFC` | `4.55:1` | **PASS** | `#62748E` on `#020618` | `4.23:1` | **PASS** |
| Input default border vs Raised Surface | >=3.0:1 (SC 1.4.11) | `#62748E` on `#FFFFFF` | `4.76:1` | **PASS** | `#62748E` on `#1D293D` | `3.07:1` | **PASS** |
| Strong / Hover border vs Default Surface | >=3.0:1 (SC 1.4.11) | `#314158` on `#FFFFFF` | `10.36:1` | **PASS** | `#90A1B9` on `#0F172B` | `6.78:1` | **PASS** |
| Focused / Brand border vs Default Surface | >=3.0:1 (SC 1.4.11) | `#7F22FE` on `#FFFFFF` | `5.89:1` | **PASS** | `#A684FF` on `#0F172B` | `6.25:1` | **PASS** |
| Invalid Input border vs Default Surface | >=3.0:1 (SC 1.4.11) | `#E7000B` on `#FFFFFF` | `4.77:1` | **PASS** | `#FF6467` on `#0F172B` | `6.17:1` | **PASS** |
| Valid Input border vs Default Surface | >=3.0:1 (SC 1.4.11) | `#008236` on `#FFFFFF` | `4.95:1` | **PASS** | `#00C950` on `#0F172B` | `8.04:1` | **PASS** |
| Subtle hairline divider vs Default Surface | EXEMPT_DECORATIVE | `#E2E8F0` on `#FFFFFF` | `1.23:1` | EXEMPT_DECORATIVE | `#314158` on `#0F172B` | `1.72:1` | EXEMPT_DECORATIVE |
| Focus Ring vs Canvas | >=3.0:1 (SC 1.4.11 / 2.4.11) | `#7F22FE` on `#F8FAFC` | `5.63:1` | **PASS** | `#A684FF` on `#020618` | `7.07:1` | **PASS** |
| Focus Ring vs Default Surface | >=3.0:1 (SC 1.4.11 / 2.4.11) | `#7F22FE` on `#FFFFFF` | `5.89:1` | **PASS** | `#A684FF` on `#0F172B` | `6.25:1` | **PASS** |
| Focus Ring vs Subtle Surface | >=3.0:1 (SC 1.4.11 / 2.4.11) | `#7F22FE` on `#F1F5F9` | `5.38:1` | **PASS** | `#A684FF` on `#1D293D` | `5.13:1` | **PASS** |
| Focus Ring vs Raised Surface | >=3.0:1 (SC 1.4.11 / 2.4.11) | `#7F22FE` on `#FFFFFF` | `5.89:1` | **PASS** | `#A684FF` on `#1D293D` | `5.13:1` | **PASS** |
| Focus Ring vs Focus Offset | >=3.0:1 (SC 1.4.11) | `#7F22FE` on `#FFFFFF` | `5.89:1` | **PASS** | `#A684FF` on `#020618` | `7.07:1` | **PASS** |
| Selection item fg on bg | >=4.5:1 (SC 1.4.3) | `#4D179A` on `#F5F3FF` | `10.05:1` | **PASS** | `#DDD6FF` on `#2F0D68` | `10.98:1` | **PASS** |
| Checked Control fgStrong on bgStrong | >=4.5:1 (SC 1.4.3) | `#FFFFFF` on `#7F22FE` | `5.89:1` | **PASS** | `#020618` on `#A684FF` | `7.07:1` | **PASS** |
| Checked Control bgStrong vs Default Surface | >=3.0:1 (SC 1.4.11) | `#7F22FE` on `#FFFFFF` | `5.89:1` | **PASS** | `#A684FF` on `#0F172B` | `6.25:1` | **PASS** |
| Tooltip fg on bg | >=4.5:1 (SC 1.4.3) | `#FFFFFF` on `#0F172B` | `17.83:1` | **PASS** | `#020618` on `#F1F5F9` | `18.40:1` | **PASS** |

### 3.4 Status Indicators (Success, Warning, Danger, Info)

| Pairing Evaluated | Target / Rule | Light Pair (`fg` on `bg`) | Light CR | Light Result | Dark Pair (`fg` on `bg`) | Dark CR | Dark Result |
|---|---|---|---:|---|---|---:|---|
| Success subtle fg on bg | >=4.5:1 (SC 1.4.3) | `#016630` on `#F0FDF4` | `6.81:1` | **PASS** | `#B9F8CF` on `#032E15` | `12.37:1` | **PASS** |
| Success subtle icon on bg | >=3.0:1 (SC 1.4.11) | `#008236` on `#F0FDF4` | `4.72:1` | **PASS** | `#05DF72` on `#032E15` | `8.40:1` | **PASS** |
| Success solid fg on bg | >=4.5:1 (SC 1.4.3) | `#FFFFFF` on `#008236` | `4.95:1` | **PASS** | `#020618` on `#05DF72` | `11.33:1` | **PASS** |
| Success solid fg on bgHover | >=4.5:1 (SC 1.4.3) | `#FFFFFF` on `#016630` | `7.13:1` | **PASS** | `#020618` on `#7BF1A8` | `14.39:1` | **PASS** |
| Success border vs Default Surface | >=3.0:1 (SC 1.4.11) | `#008236` on `#FFFFFF` | `4.95:1` | **PASS** | `#00C950` on `#0F172B` | `8.04:1` | **PASS** |
| Warning subtle fg on bg | >=4.5:1 (SC 1.4.3) | `#733E0A` on `#FEFCE8` | `8.38:1` | **PASS** | `#FFF085` on `#432004` | `12.48:1` | **PASS** |
| Warning subtle icon on bg | >=3.0:1 (SC 1.4.11) | `#A65F00` on `#FEFCE8` | `4.77:1` | **PASS** | `#FCC700` on `#432004` | `9.20:1` | **PASS** |
| Warning solid fg on bg | >=4.5:1 (SC 1.4.3) | `#432004` on `#FCC700` | `9.20:1` | **PASS** | `#020618` on `#FCC700` | `12.77:1` | **PASS** |
| Warning solid fg on bgHover | >=4.5:1 (SC 1.4.3) | `#432004` on `#F0B100` | `7.60:1` | **PASS** | `#020618` on `#FFDF20` | `15.19:1` | **PASS** |
| Warning border vs Default Surface | >=3.0:1 (SC 1.4.11) | `#A65F00` on `#FFFFFF` | `4.93:1` | **PASS** | `#F0B100` on `#0F172B` | `9.33:1` | **PASS** |
| Danger subtle fg on bg | >=4.5:1 (SC 1.4.3) | `#9F0712` on `#FEF2F2` | `7.64:1` | **PASS** | `#FFC9C9` on `#460809` | `11.12:1` | **PASS** |
| Danger subtle icon on bg | >=3.0:1 (SC 1.4.11) | `#E7000B` on `#FEF2F2` | `4.36:1` | **PASS** | `#FF6467` on `#460809` | `5.60:1` | **PASS** |
| Danger solid fg on bg | >=4.5:1 (SC 1.4.3) | `#FFFFFF` on `#E7000B` | `4.77:1` | **PASS** | `#020618` on `#FF6467` | `6.98:1` | **PASS** |
| Danger solid fg on bgHover | >=4.5:1 (SC 1.4.3) | `#FFFFFF` on `#C10007` | `6.42:1` | **PASS** | `#020618` on `#FFA2A2` | `10.50:1` | **PASS** |
| Danger border vs Default Surface | >=3.0:1 (SC 1.4.11) | `#E7000B` on `#FFFFFF` | `4.77:1` | **PASS** | `#FF6467` on `#0F172B` | `6.17:1` | **PASS** |
| Info subtle fg on bg | >=4.5:1 (SC 1.4.3) | `#024A70` on `#F0F9FF` | `8.89:1` | **PASS** | `#B8E6FE` on `#052F4A` | `10.44:1` | **PASS** |
| Info subtle icon on bg | >=3.0:1 (SC 1.4.11) | `#0069A8` on `#F0F9FF` | `5.49:1` | **PASS** | `#00BCFF` on `#052F4A` | `6.37:1` | **PASS** |
| Info solid fg on bg | >=4.5:1 (SC 1.4.3) | `#FFFFFF` on `#155DFC` | `5.25:1` | **PASS** | `#020618` on `#00BCFF` | `9.25:1` | **PASS** |
| Info solid fg on bgHover | >=4.5:1 (SC 1.4.3) | `#FFFFFF` on `#1447E6` | `6.83:1` | **PASS** | `#020618` on `#74D4FF` | `12.10:1` | **PASS** |
| Info border vs Default Surface | >=3.0:1 (SC 1.4.11) | `#0069A8` on `#FFFFFF` | `5.86:1` | **PASS** | `#00BCFF` on `#0F172B` | `8.18:1` | **PASS** |

### 3.5 Chart Series vs Canvas, Default & Subtle Chart Surfaces

| Pairing Evaluated | Target / Rule | Light Pair (`fg` on `bg`) | Light CR | Light Result | Dark Pair (`fg` on `bg`) | Dark CR | Dark Result |
|---|---|---|---:|---|---|---:|---|
| Chart 1 vs Default Surface | >=3.0:1 (SC 1.4.11) | `#7F22FE` on `#FFFFFF` | `5.89:1` | **PASS** | `#A684FF` on `#0F172B` | `6.25:1` | **PASS** |
| Chart 1 vs Subtle Surface | >=3.0:1 (SC 1.4.11) | `#7F22FE` on `#F1F5F9` | `5.38:1` | **PASS** | `#A684FF` on `#1D293D` | `5.13:1` | **PASS** |
| Chart 2 vs Default Surface | >=3.0:1 (SC 1.4.11) | `#0084D1` on `#FFFFFF` | `4.02:1` | **PASS** | `#00A6F4` on `#0F172B` | `6.59:1` | **PASS** |
| Chart 2 vs Subtle Surface | >=3.0:1 (SC 1.4.11) | `#0084D1` on `#F1F5F9` | `3.67:1` | **PASS** | `#00A6F4` on `#1D293D` | `5.40:1` | **PASS** |
| Chart 3 vs Default Surface | >=3.0:1 (SC 1.4.11) | `#F54900` on `#FFFFFF` | `3.60:1` | **PASS** | `#FF8904` on `#0F172B` | `7.50:1` | **PASS** |
| Chart 3 vs Subtle Surface | >=3.0:1 (SC 1.4.11) | `#F54900` on `#F1F5F9` | `3.28:1` | **PASS** | `#FF8904` on `#1D293D` | `6.15:1` | **PASS** |
| Chart 4 vs Default Surface | >=3.0:1 (SC 1.4.11) | `#008236` on `#FFFFFF` | `4.95:1` | **PASS** | `#00C950` on `#0F172B` | `8.04:1` | **PASS** |
| Chart 4 vs Subtle Surface | >=3.0:1 (SC 1.4.11) | `#008236` on `#F1F5F9` | `4.51:1` | **PASS** | `#00C950` on `#1D293D` | `6.59:1` | **PASS** |
| Chart 5 vs Default Surface | >=3.0:1 (SC 1.4.11) | `#E60076` on `#FFFFFF` | `4.54:1` | **PASS** | `#FB64B6` on `#0F172B` | `6.45:1` | **PASS** |
| Chart 5 vs Subtle Surface | >=3.0:1 (SC 1.4.11) | `#E60076` on `#F1F5F9` | `4.14:1` | **PASS** | `#FB64B6` on `#1D293D` | `5.29:1` | **PASS** |
| Chart 6 vs Default Surface | >=3.0:1 (SC 1.4.11) | `#4F39F6` on `#FFFFFF` | `6.46:1` | **PASS** | `#7C86FF` on `#0F172B` | `5.70:1` | **PASS** |
| Chart 6 vs Subtle Surface | >=3.0:1 (SC 1.4.11) | `#4F39F6` on `#F1F5F9` | `5.90:1` | **PASS** | `#7C86FF` on `#1D293D` | `4.67:1` | **PASS** |
| Chart 7 vs Default Surface | >=3.0:1 (SC 1.4.11) | `#A65F00` on `#FFFFFF` | `4.93:1` | **PASS** | `#F0B100` on `#0F172B` | `9.33:1` | **PASS** |
| Chart 7 vs Subtle Surface | >=3.0:1 (SC 1.4.11) | `#A65F00` on `#F1F5F9` | `4.50:1` | **PASS** | `#F0B100` on `#1D293D` | `7.65:1` | **PASS** |
| Chart 8 vs Default Surface | >=3.0:1 (SC 1.4.11) | `#EC003F` on `#FFFFFF` | `4.53:1` | **PASS** | `#FF637E` on `#0F172B` | `6.23:1` | **PASS** |
| Chart 8 vs Subtle Surface | >=3.0:1 (SC 1.4.11) | `#EC003F` on `#F1F5F9` | `4.13:1` | **PASS** | `#FF637E` on `#1D293D` | `5.11:1` | **PASS** |
| Chart axis labels vs Default Surface | >=4.5:1 (SC 1.4.3) | `#62748E` on `#FFFFFF` | `4.76:1` | **PASS** | `#90A1B9` on `#0F172B` | `6.78:1` | **PASS** |
| Chart gridlines vs Default Surface | EXEMPT_DECORATIVE | `#E2E8F0` on `#FFFFFF` | `1.23:1` | EXEMPT_DECORATIVE | `#314158` on `#0F172B` | `1.72:1` | EXEMPT_DECORATIVE |

