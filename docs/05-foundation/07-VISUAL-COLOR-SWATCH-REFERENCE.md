# EVRA UI Visual Color Reference & Swatch Grids

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-594` |
| **Title** | EVRA UI Visual Color Reference & Swatch Grids |
| **Version** | `1.0.1` |
| **Status** | `APPROVED` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Design Systems Architect |
| **Reviewer** | `Ezhil` *(Maintainer Approval Gate)* |
| **Purpose** | Provide an inspectable, reference-grade Markdown visual color catalog matching the 13-family Tailwind v4.x architecture (`Base`, `Brand Violet`, all `13 × 11` tonal swatch grids, Light/Dark semantic showcase boards, Status cards, and 8-color Chart encoding grid) without decorative image placeholders. |
| **Scope** | All `145` primitive colors, Brand Violet, Light & Dark theme pairings, `4` Status sets, and `8` Chart series (`EVRA-DOC-588` companion). |
| **Related Documents** | [01-COLOR-PALETTE-AND-SEMANTIC-TOKENS.md](./01-COLOR-PALETTE-AND-SEMANTIC-TOKENS.md), [08-WCAG-CONTRAST-VALIDATION-MATRIX.md](./08-WCAG-CONTRAST-VALIDATION-MATRIX.md) |

## Change History

| Version | Date | Author | Summary of Change | Approval Status |
|---|---|---|---|---|
| `1.0.0` | `2026-12-17` | Principal Design Systems Architect | Initial inspectable visual swatch grid catalog spanning Base, Brand Violet, all 13 families, Light/Dark boards, Status, and Chart palettes. | `IN_REVIEW` |
| `1.0.1` | `2026-12-17` | Documentation Governance Engineer *(Maintainer Authority: Ezhil)* | Promoted `IN_REVIEW` -> `APPROVED` under `DEC-P5-M058-001` (`ACCEPT_M05_8_CLOSURE`, [`EVRA-DOC-625`](./16-PHASE-05-MAINTAINER-FINAL-DECISION-RECORD.md)); technical content, carried scalar notes, technical risks, and `NOT_TESTED` runtime gates preserved. | `APPROVED` |

---

## 1. Base Colors & Brand Hero Showcase

### 1.1 Base Colors (`2`)

| Swatch Token | Shade / Key | Hex Value | Recommended Text Polarity | Contrast on Opposite Anchor |
|---|---|---|---|---|
| `colors.base.white` | `white` | `#FFFFFF` | Dark Ink (`#0F172B`, `17.83:1`) | `21.00:1` vs `#000000` |
| `colors.base.black` | `black` | `#000000` | Light Ink (`#FFFFFF`, `21.00:1`) | `21.00:1` vs `#FFFFFF` |

### 1.2 Brand Family — `Violet` (`colors.violet.*`)

| Role | `50` | `100` | `200` | `300` | `400` | `500` | `600` | `700` | `800` | `900` | `950` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **Hex** | `#F5F3FF` | `#EDE9FE` | `#DDD6FF` | `#C4B4FF` | `#A684FF` | `#8E51FF` | `#7F22FE` | `#7008E7` | `#5D0EC0` | `#4D179A` | `#2F0D68` |
| **Role** | Light Subtle | Light Hover | Dark Subtle Text / Pressed | **Dark Brand Text / Hover** | **Dark CTA / Focus Ring** | **Dark Pressed** | **Light CTA / Focus Ring** | **Light Hover / Brand Text** | **Light Pressed / Subtle Ink** | Light Sel. Text | **Dark Brand Subtle** |
| **AA Ink** | `#0F172B` | `#0F172B` | `#0F172B` | `#020618` | `#020618` | `#020618` | `#FFFFFF` | `#FFFFFF` | `#FFFFFF` | `#FFFFFF` | `#FFFFFF` |

---

## 2. Complete `13`-Family × `11`-Shade Horizontal Swatch Grids (`143` Family Values)

*Every row preserves exact inspectable shade labels (`50`–`950`), `#RRGGBB` hex literals, WCAG relative luminance `L`, and optimal ink (`B` = `#020618` Dark Slate-950 ink; `W` = `#FFFFFF` Pure White ink).*

### `Red` — Danger / Destructive

| Scale | `50` | `100` | `200` | `300` | `400` | `500` | `600` | `700` | `800` | `900` | `950` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **Hex** | `#FEF2F2` | `#FFE2E2` | `#FFC9C9` | `#FFA2A2` | `#FF6467` | `#FB2C36` | `#E7000B` | `#C10007` | `#9F0712` | `#82181A` | `#460809` |
| **Lum `L`** | 0.910 | 0.811 | 0.673 | 0.497 | 0.314 | 0.226 | 0.170 | 0.114 | 0.076 | 0.055 | 0.015 |
| **vs White** | 1.1:1 | 1.2:1 | 1.5:1 | 1.9:1 | 2.9:1 | 3.8:1 | 4.8:1 | 6.4:1 | 8.4:1 | 10.0:1 | 16.2:1 |
| **vs `#020618`** | 18.4:1 | 16.5:1 | 13.9:1 | 10.5:1 | 7.0:1 | 5.3:1 | 4.2:1 | 3.1:1 | 2.4:1 | 2.0:1 | 1.2:1 |
| **Safe Ink** | `#020618` | `#020618` | `#020618` | `#020618` | `#020618` | `#020618` | `#FFFFFF` | `#FFFFFF` | `#FFFFFF` | `#FFFFFF` | `#FFFFFF` |

### `Orange` — Warm Accent / Chart

| Scale | `50` | `100` | `200` | `300` | `400` | `500` | `600` | `700` | `800` | `900` | `950` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **Hex** | `#FFF7ED` | `#FFEDD4` | `#FFD6A7` | `#FFB86A` | `#FF8904` | `#FF6900` | `#F54900` | `#CA3500` | `#9F2D00` | `#7E2A0C` | `#441306` |
| **Lum `L`** | 0.939 | 0.866 | 0.721 | 0.566 | 0.392 | 0.314 | 0.242 | 0.151 | 0.092 | 0.061 | 0.017 |
| **vs White** | 1.1:1 | 1.1:1 | 1.4:1 | 1.7:1 | 2.4:1 | 2.9:1 | 3.6:1 | 5.2:1 | 7.4:1 | 9.4:1 | 15.7:1 |
| **vs `#020618`** | 19.0:1 | 17.6:1 | 14.8:1 | 11.8:1 | 8.5:1 | 7.0:1 | 5.6:1 | 3.9:1 | 2.7:1 | 2.1:1 | 1.3:1 |
| **Safe Ink** | `#020618` | `#020618` | `#020618` | `#020618` | `#020618` | `#020618` | `#020618` | `#FFFFFF` | `#FFFFFF` | `#FFFFFF` | `#FFFFFF` |

### `Yellow` — Warning / Caution

| Scale | `50` | `100` | `200` | `300` | `400` | `500` | `600` | `700` | `800` | `900` | `950` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **Hex** | `#FEFCE8` | `#FEF9C2` | `#FFF085` | `#FFDF20` | `#FCC700` | `#F0B100` | `#D08700` | `#A65F00` | `#894B00` | `#733E0A` | `#432004` |
| **Lum `L`** | 0.965 | 0.927 | 0.853 | 0.741 | 0.615 | 0.500 | 0.307 | 0.163 | 0.104 | 0.071 | 0.022 |
| **vs White** | 1.0:1 | 1.1:1 | 1.2:1 | 1.3:1 | 1.6:1 | 1.9:1 | 2.9:1 | 4.9:1 | 6.8:1 | 8.7:1 | 14.5:1 |
| **vs `#020618`** | 19.5:1 | 18.8:1 | 17.3:1 | 15.2:1 | 12.8:1 | 10.6:1 | 6.9:1 | 4.1:1 | 2.9:1 | 2.3:1 | 1.4:1 |
| **Safe Ink** | `#020618` | `#020618` | `#020618` | `#020618` | `#020618` | `#020618` | `#020618` | `#FFFFFF` | `#FFFFFF` | `#FFFFFF` | `#FFFFFF` |

### `Green` — Success / Positive

| Scale | `50` | `100` | `200` | `300` | `400` | `500` | `600` | `700` | `800` | `900` | `950` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **Hex** | `#F0FDF4` | `#DCFCE7` | `#B9F8CF` | `#7BF1A8` | `#05DF72` | `#00C950` | `#00A63E` | `#008236` | `#016630` | `#0D542B` | `#032E15` |
| **Lum `L`** | 0.953 | 0.906 | 0.820 | 0.699 | 0.540 | 0.424 | 0.276 | 0.162 | 0.097 | 0.066 | 0.020 |
| **vs White** | 1.0:1 | 1.1:1 | 1.2:1 | 1.4:1 | 1.8:1 | 2.2:1 | 3.2:1 | 4.9:1 | 7.1:1 | 9.1:1 | 14.9:1 |
| **vs `#020618`** | 19.3:1 | 18.4:1 | 16.7:1 | 14.4:1 | 11.3:1 | 9.1:1 | 6.3:1 | 4.1:1 | 2.8:1 | 2.2:1 | 1.3:1 |
| **Safe Ink** | `#020618` | `#020618` | `#020618` | `#020618` | `#020618` | `#020618` | `#020618` | `#FFFFFF` | `#FFFFFF` | `#FFFFFF` | `#FFFFFF` |

### `Sky` — Cool Info / Chart

| Scale | `50` | `100` | `200` | `300` | `400` | `500` | `600` | `700` | `800` | `900` | `950` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **Hex** | `#F0F9FF` | `#DFF2FE` | `#B8E6FE` | `#74D4FF` | `#00BCFF` | `#00A6F4` | `#0084D1` | `#0069A8` | `#00598A` | `#024A70` | `#052F4A` |
| **Lum `L`** | 0.935 | 0.863 | 0.739 | 0.580 | 0.432 | 0.338 | 0.211 | 0.129 | 0.090 | 0.061 | 0.026 |
| **vs White** | 1.1:1 | 1.1:1 | 1.3:1 | 1.7:1 | 2.2:1 | 2.7:1 | 4.0:1 | 5.9:1 | 7.5:1 | 9.5:1 | 13.9:1 |
| **vs `#020618`** | 18.9:1 | 17.5:1 | 15.2:1 | 12.1:1 | 9.3:1 | 7.4:1 | 5.0:1 | 3.4:1 | 2.7:1 | 2.1:1 | 1.5:1 |
| **Safe Ink** | `#020618` | `#020618` | `#020618` | `#020618` | `#020618` | `#020618` | `#020618` | `#FFFFFF` | `#FFFFFF` | `#FFFFFF` | `#FFFFFF` |

### `Blue` — Info Solid / Link Support

| Scale | `50` | `100` | `200` | `300` | `400` | `500` | `600` | `700` | `800` | `900` | `950` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **Hex** | `#EFF6FF` | `#DBEAFE` | `#BEDBFF` | `#8EC5FF` | `#51A2FF` | `#2B7FFF` | `#155DFC` | `#1447E6` | `#193CB8` | `#1C398E` | `#162456` |
| **Lum `L`** | 0.915 | 0.811 | 0.688 | 0.529 | 0.348 | 0.229 | 0.150 | 0.104 | 0.069 | 0.051 | 0.021 |
| **vs White** | 1.1:1 | 1.2:1 | 1.4:1 | 1.8:1 | 2.6:1 | 3.8:1 | 5.2:1 | 6.8:1 | 8.8:1 | 10.4:1 | 14.8:1 |
| **vs `#020618`** | 18.5:1 | 16.5:1 | 14.2:1 | 11.1:1 | 7.6:1 | 5.4:1 | 3.8:1 | 3.0:1 | 2.3:1 | 1.9:1 | 1.4:1 |
| **Safe Ink** | `#020618` | `#020618` | `#020618` | `#020618` | `#020618` | `#020618` | `#FFFFFF` | `#FFFFFF` | `#FFFFFF` | `#FFFFFF` | `#FFFFFF` |

### `Indigo` — Deep Accent / Chart

| Scale | `50` | `100` | `200` | `300` | `400` | `500` | `600` | `700` | `800` | `900` | `950` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **Hex** | `#EEF2FF` | `#E0E7FF` | `#C6D2FF` | `#A3B3FF` | `#7C86FF` | `#615FFF` | `#4F39F6` | `#432DD7` | `#372AAC` | `#312C85` | `#1E1A4D` |
| **Lum `L`** | 0.889 | 0.802 | 0.653 | 0.472 | 0.286 | 0.179 | 0.112 | 0.080 | 0.054 | 0.041 | 0.016 |
| **vs White** | 1.1:1 | 1.2:1 | 1.5:1 | 2.0:1 | 3.1:1 | 4.6:1 | 6.5:1 | 8.1:1 | 10.1:1 | 11.5:1 | 16.0:1 |
| **vs `#020618`** | 18.0:1 | 16.4:1 | 13.5:1 | 10.0:1 | 6.4:1 | 4.4:1 | 3.1:1 | 2.5:1 | 2.0:1 | 1.8:1 | 1.3:1 |
| **Safe Ink** | `#020618` | `#020618` | `#020618` | `#020618` | `#020618` | `#FFFFFF` | `#FFFFFF` | `#FFFFFF` | `#FFFFFF` | `#FFFFFF` | `#FFFFFF` |

### `Purple` — Expressive Accent

| Scale | `50` | `100` | `200` | `300` | `400` | `500` | `600` | `700` | `800` | `900` | `950` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **Hex** | `#FAF5FF` | `#F3E8FF` | `#E9D4FF` | `#DAB2FF` | `#C27AFF` | `#AD46FF` | `#9810FA` | `#8200DB` | `#6E11B0` | `#59168B` | `#3C0366` |
| **Lum `L`** | 0.928 | 0.840 | 0.716 | 0.540 | 0.326 | 0.205 | 0.139 | 0.099 | 0.069 | 0.046 | 0.020 |
| **vs White** | 1.1:1 | 1.2:1 | 1.4:1 | 1.8:1 | 2.8:1 | 4.1:1 | 5.5:1 | 7.1:1 | 8.9:1 | 11.0:1 | 15.0:1 |
| **vs `#020618`** | 18.8:1 | 17.1:1 | 14.7:1 | 11.3:1 | 7.2:1 | 4.9:1 | 3.6:1 | 2.9:1 | 2.3:1 | 1.8:1 | 1.3:1 |
| **Safe Ink** | `#020618` | `#020618` | `#020618` | `#020618` | `#020618` | `#020618` | `#FFFFFF` | `#FFFFFF` | `#FFFFFF` | `#FFFFFF` | `#FFFFFF` |

### `Pink` — Expressive / Chart

| Scale | `50` | `100` | `200` | `300` | `400` | `500` | `600` | `700` | `800` | `900` | `950` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **Hex** | `#FDF2F8` | `#FCE7F3` | `#FCCEE8` | `#FDA5D5` | `#FB64B6` | `#F6339A` | `#E60076` | `#C6005C` | `#A3004C` | `#861043` | `#510424` |
| **Lum `L`** | 0.912 | 0.843 | 0.707 | 0.526 | 0.330 | 0.243 | 0.181 | 0.128 | 0.083 | 0.058 | 0.020 |
| **vs White** | 1.1:1 | 1.2:1 | 1.4:1 | 1.8:1 | 2.8:1 | 3.6:1 | 4.5:1 | 5.9:1 | 7.9:1 | 9.7:1 | 15.1:1 |
| **vs `#020618`** | 18.5:1 | 17.1:1 | 14.5:1 | 11.1:1 | 7.3:1 | 5.6:1 | 4.4:1 | 3.4:1 | 2.6:1 | 2.1:1 | 1.3:1 |
| **Safe Ink** | `#020618` | `#020618` | `#020618` | `#020618` | `#020618` | `#020618` | `#FFFFFF` | `#FFFFFF` | `#FFFFFF` | `#FFFFFF` | `#FFFFFF` |

### `Rose` — Warm Crimson / Chart

| Scale | `50` | `100` | `200` | `300` | `400` | `500` | `600` | `700` | `800` | `900` | `950` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **Hex** | `#FFF1F2` | `#FFE4E6` | `#FFC9CE` | `#FFA1AD` | `#FF637E` | `#FF2056` | `#EC003F` | `#C70036` | `#A50036` | `#8C0830` | `#4D0218` |
| **Lum `L`** | 0.906 | 0.825 | 0.675 | 0.498 | 0.317 | 0.230 | 0.182 | 0.124 | 0.083 | 0.060 | 0.017 |
| **vs White** | 1.1:1 | 1.2:1 | 1.4:1 | 1.9:1 | 2.9:1 | 3.8:1 | 4.5:1 | 6.0:1 | 7.9:1 | 9.6:1 | 15.7:1 |
| **vs `#020618`** | 18.3:1 | 16.8:1 | 13.9:1 | 10.5:1 | 7.0:1 | 5.4:1 | 4.5:1 | 3.3:1 | 2.5:1 | 2.1:1 | 1.3:1 |
| **Safe Ink** | `#020618` | `#020618` | `#020618` | `#020618` | `#020618` | `#020618` | `#FFFFFF` | `#FFFFFF` | `#FFFFFF` | `#FFFFFF` | `#FFFFFF` |

### `Slate` — Primary UI Neutral (Cool Gray)

| Scale | `50` | `100` | `200` | `300` | `400` | `500` | `600` | `700` | `800` | `900` | `950` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **Hex** | `#F8FAFC` | `#F1F5F9` | `#E2E8F0` | `#CAD5E2` | `#90A1B9` | `#62748E` | `#45556C` | `#314158` | `#1D293D` | `#0F172B` | `#020618` |
| **Lum `L`** | 0.954 | 0.908 | 0.802 | 0.656 | 0.349 | 0.170 | 0.088 | 0.051 | 0.022 | 0.009 | 0.002 |
| **vs White** | 1.0:1 | 1.1:1 | 1.2:1 | 1.5:1 | 2.6:1 | 4.8:1 | 7.6:1 | 10.4:1 | 14.6:1 | 17.8:1 | 20.2:1 |
| **vs `#020618`** | 19.3:1 | 18.4:1 | 16.4:1 | 13.6:1 | 7.7:1 | 4.2:1 | 2.7:1 | 1.9:1 | 1.4:1 | 1.1:1 | 1.0:1 |
| **Safe Ink** | `#020618` | `#020618` | `#020618` | `#020618` | `#020618` | `#FFFFFF` | `#FFFFFF` | `#FFFFFF` | `#FFFFFF` | `#FFFFFF` | `#FFFFFF` |

### `Neutral` — Pure Achromatic Gray

| Scale | `50` | `100` | `200` | `300` | `400` | `500` | `600` | `700` | `800` | `900` | `950` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **Hex** | `#FAFAFA` | `#F5F5F5` | `#E5E5E5` | `#D4D4D4` | `#A1A1A1` | `#737373` | `#525252` | `#404040` | `#262626` | `#171717` | `#0A0A0A` |
| **Lum `L`** | 0.956 | 0.913 | 0.784 | 0.658 | 0.356 | 0.171 | 0.084 | 0.051 | 0.019 | 0.009 | 0.003 |
| **vs White** | 1.0:1 | 1.1:1 | 1.3:1 | 1.5:1 | 2.6:1 | 4.7:1 | 7.8:1 | 10.4:1 | 15.1:1 | 17.9:1 | 19.8:1 |
| **vs `#020618`** | 19.3:1 | 18.5:1 | 16.0:1 | 13.6:1 | 7.8:1 | 4.3:1 | 2.6:1 | 1.9:1 | 1.3:1 | 1.1:1 | 1.0:1 |
| **Safe Ink** | `#020618` | `#020618` | `#020618` | `#020618` | `#020618` | `#FFFFFF` | `#FFFFFF` | `#FFFFFF` | `#FFFFFF` | `#FFFFFF` | `#FFFFFF` |

### `Violet` — Primary Brand Identity

| Scale | `50` | `100` | `200` | `300` | `400` | `500` | `600` | `700` | `800` | `900` | `950` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **Hex** | `#F5F3FF` | `#EDE9FE` | `#DDD6FF` | `#C4B4FF` | `#A684FF` | `#8E51FF` | `#7F22FE` | `#7008E7` | `#5D0EC0` | `#4D179A` | `#2F0D68` |
| **Lum `L`** | 0.907 | 0.834 | 0.707 | 0.516 | 0.318 | 0.189 | 0.128 | 0.094 | 0.064 | 0.045 | 0.019 |
| **vs White** | 1.1:1 | 1.2:1 | 1.4:1 | 1.9:1 | 2.9:1 | 4.4:1 | 5.9:1 | 7.3:1 | 9.2:1 | 11.0:1 | 15.2:1 |
| **vs `#020618`** | 18.4:1 | 17.0:1 | 14.5:1 | 10.9:1 | 7.1:1 | 4.6:1 | 3.4:1 | 2.8:1 | 2.2:1 | 1.8:1 | 1.3:1 |
| **Safe Ink** | `#020618` | `#020618` | `#020618` | `#020618` | `#020618` | `#020618` | `#FFFFFF` | `#FFFFFF` | `#FFFFFF` | `#FFFFFF` | `#FFFFFF` |

---

## 3. Semantic Theme Swatch Comparison (Light vs. Dark)

### 3.1 Surface & Typography Hierarchy

| Surface / Ink Layer | Light Theme (`[data-evra-theme="light"]`) | Dark Theme (`[data-evra-theme="dark"]`) |
|---|---|---|
| **Canvas** | `slate.50` `#F8FAFC` + Primary Ink `slate.900` `#0F172B` (`17.04:1`) | `slate.950` `#020618` + Primary Ink `slate.50` `#F8FAFC` (`19.27:1`) |
| **Default Card / Input** | `base.white` `#FFFFFF` + Border `slate.500` `#62748E` (`4.76:1`) | `slate.900` `#0F172B` + Border `slate.500` `#62748E` (`3.74:1`) |
| **Subtle Well / Raised** | `slate.100` `#F1F5F9` + Secondary Ink `slate.600` `#45556C` (`6.92:1`) | `slate.800` `#1D293D` + Secondary Ink `slate.300` `#CAD5E2` (`9.83:1`) |
| **Overlay / Modal** | `base.white` `#FFFFFF` + Elevation Shadow + `slate.950` 50% Scrim | `slate.800` `#1D293D` + Light Border `slate.700` + `black` 70% Scrim |
| **Brand Subtle Surface** | `violet.50` `#F5F3FF` + Brand Ink `violet.700` `#7008E7` (`6.65:1`) | `violet.950` `#2F0D68` + Brand Ink `violet.300` `#C4B4FF` (`9.27:1`) |

### 3.2 Interactive Action State Strip (`Button` / `IconButton` / Controls)

| Control Variant | Light Default -> Hover -> Pressed | Dark Default -> Hover -> Pressed |
|---|---|---|
| **Primary (Violet)** | `#7F22FE` -> `#7008E7` -> `#5D0EC0` (Text `#FFFFFF`) | `#A684FF` -> `#C4B4FF` -> `#8E51FF` (Text `#020618`) |
| **Secondary (Slate)** | `#FFFFFF` -> `#F1F5F9` -> `#E2E8F0` (Border `#62748E`, Text `#0F172B`) | `#1D293D` -> `#314158` -> `#45556C` (Border `#62748E`, Text `#F8FAFC`) |
| **Subtle (Brand Tint)** | `#F5F3FF` -> `#EDE9FE` -> `#DDD6FF` (Text `#5D0EC0`) | `#2F0D68` -> `#4D179A` -> `#5D0EC0` (Text `#DDD6FF`) |
| **Danger (Red)** | `#E7000B` -> `#C10007` -> `#9F0712` (Text `#FFFFFF`) | `#FF6467` -> `#FFA2A2` -> `#FB2C36` (Text `#020618`) |

### 3.3 Status Banner & Badge Preview Grid

| Status | Subtle Alert (Light) | Solid Badge (Light) | Subtle Alert (Dark) | Solid Badge (Dark) |
|---|---|---|---|---|
| **Success** | Bg `#F0FDF4` / Border `#008236` / Text `#016630` | Bg `#008236` / Text `#FFFFFF` | Bg `#032E15` / Border `#00C950` / Text `#B9F8CF` | Bg `#05DF72` / Text `#020618` |
| **Warning** | Bg `#FEFCE8` / Border `#A65F00` / Text `#733E0A` | Bg `#FCC700` / Text `#432004` | Bg `#432004` / Border `#F0B100` / Text `#FFF085` | Bg `#FCC700` / Text `#020618` |
| **Danger** | Bg `#FEF2F2` / Border `#E7000B` / Text `#9F0712` | Bg `#E7000B` / Text `#FFFFFF` | Bg `#460809` / Border `#FF6467` / Text `#FFC9C9` | Bg `#FF6467` / Text `#020618` |
| **Information** | Bg `#F0F9FF` / Border `#0069A8` / Text `#024A70` | Bg `#155DFC` / Text `#FFFFFF` | Bg `#052F4A` / Border `#00BCFF` / Text `#B8E6FE` | Bg `#00BCFF` / Text `#020618` |

### 3.4 Eight-Color Chart Visual Encoding Grid

| Series | `chart.1` | `chart.2` | `chart.3` | `chart.4` | `chart.5` | `chart.6` | `chart.7` | `chart.8` |
|---|---|---|---|---|---|---|---|---|
| **Hue** | Violet | Sky | Orange | Green | Pink | Indigo | Yellow-Ochre | Rose |
| **Light Hex** | `#7F22FE` | `#0084D1` | `#F54900` | `#008236` | `#E60076` | `#4F39F6` | `#A65F00` | `#EC003F` |
| **Dark Hex** | `#A684FF` | `#00A6F4` | `#FF8904` | `#00C950` | `#FB64B6` | `#7C86FF` | `#F0B100` | `#FF637E` |
| **Pattern** | Solid | `45deg` Diagonal | Horizontal | Crosshatch | Dot Matrix | `-45deg` Diagonal | Sparse Grid | Vertical |
| **Marker** | Circle | Square | Diamond | Triangle Up | Triangle Down | Plus/Cross | Star | Hollow Ring |
