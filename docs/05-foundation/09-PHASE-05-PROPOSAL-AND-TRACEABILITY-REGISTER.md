# Phase 05 Design Proposals & Traceability Register

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-596` |
| **Title** | Phase 05 Design Proposals & Traceability Register |
| **Version** | `1.0.0` |
| **Status** | `APPROVED` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Design Systems Architect & Governance Lead |
| **Reviewer** | `Ezhil` *(Maintainer Approval Gate)* |
| **Purpose** | Track all Phase 05 multi-hue color system proposals (`DES-UNRES-001`, `DES-PROP-001`–`010`), preserve pre-approval `PROPOSED`/`IN_REVIEW` bounds, and provide bidirectional traceability back to Phase 01 requirements, Phase 02 ADRs/architecture, and the 19 priority Layer 3 component specifications. |
| **Scope** | All Phase 05 Foundation proposals and traceability records (`EVRA-DOC-587`–`596`). |
| **Related Documents** | [00-PHASE-05-DESIGN-FOUNDATION-GOVERNANCE.md](./00-PHASE-05-DESIGN-FOUNDATION-GOVERNANCE.md), [01-COLOR-PALETTE-AND-SEMANTIC-TOKENS.md](./01-COLOR-PALETTE-AND-SEMANTIC-TOKENS.md), [04-LAYER-3-AND-COMPONENT-SUBSCALES.md](./04-LAYER-3-AND-COMPONENT-SUBSCALES.md), [08-WCAG-CONTRAST-VALIDATION-MATRIX.md](./08-WCAG-CONTRAST-VALIDATION-MATRIX.md), [20-M2-3D-DESIGN-DECISIONS-AND-PROPOSALS-REGISTER.md](../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/99-registers/20-M2-3D-DESIGN-DECISIONS-AND-PROPOSALS-REGISTER.md) |

## Change History

| Version | Date | Author | Summary of Change | Approval Status |
|---|---|---|---|---|
| `1.0.0` | `2026-12-17` | Principal Design Systems Architect | Registered Phase 05 multi-hue Tailwind v4.x color system proposals (`DES-UNRES-001` candidate + `DES-PROP-001`–`010`) and traceability matrix (`EVRA-DOC-587`–`596`). | `IN_REVIEW` |

---

## 1. Consolidated Phase 05 Proposal Register (Maintainer-Ratified; Implementation Evidence Pending)

| Proposal ID | Category / Scope | Proposed Resolution & Value | Authoritative Spec | Governance Status |
|---|---|---|---|---|
| **`DES-UNRES-001`** | Global Layer 1 & Layer 2 Primitives, Scales & Theme Mappings | Color scope candidate: Base `White`/`Black` + `13` Tailwind v4.x families × `11` shades (`145` hexes) + `84` Light/Dark semantic tokens (`EVRA-DOC-588` `v1.1.0`, `594`, `595`); typography/spacing/elevation/motion candidates recorded in `EVRA-DOC-589` & `590`. | `EVRA-DOC-588`, `589`, `590`, `594`, `595` | `APPROVED` *(EVRA-DOC-597)* |
| **`DES-PROP-001`** | Layer 3 `--evra-<comp>-*` Variables | Define `@layer evra` CSS custom properties & Native typed resolvers strictly defaulting to Layer 2 semantic roles (`EVRA-DOC-591` Sec. `2` & Sec. `10` across `19` core families). | `EVRA-DOC-591` | `APPROVED` |
| **`DES-PROP-002`** | `icon.size.*`, `avatar.size.*`, `typography.badge.xs` | Dedicated non-spacing semantic sizing tokens aligned with optical scale tables (`EVRA-DOC-589`, `591` Sec. `3` & `8`). | `EVRA-DOC-589`, `591` | `APPROVED` |
| **`DES-PROP-003`** | Dialog/Drawer Widths & RN Detents | `dialog.maxWidth.(xs\|sm\|md\|lg\|xl\|full)` & RN `BottomSheet` detents `[0.25, 0.50, 0.90]` (`EVRA-DOC-591` Sec. `4`). | `EVRA-DOC-589`, `591` | `APPROVED` |
| **`DES-PROP-004`** | Navigation Active Indicator | `nav.indicator.thickness` + optical offset consuming `color.border.brand` (`>= 5.13:1`). | `EVRA-DOC-591` | `APPROVED` |
| **`DES-PROP-005`** | Floating Arrow Geometry | Structured `overlay.arrowSize` contract (`Tooltip`, `Popover`, `Tour`) using parent overlay surface color. | `EVRA-DOC-591` | `APPROVED` |
| **`DES-PROP-006`** | Eight-Color Chart System (`chart.1`–`8`) | Light & Dark `8`-color categorical ramp (`>= 3.22:1` vs surface) paired with SVG patterns, line dashes, markers, `1px–2px` slice separators, and forced-colors fallbacks. | `EVRA-DOC-588` Sec. `5`, `595` Sec. `3.5` | `APPROVED` |
| **`DES-PROP-007`** | Brand Identity (`Violet`) Calibration | Light primary CTA/focus = `violet.600` (`#7F22FE`, `5.89:1` on White; avoiding `violet.500` `4.40:1` fail); Dark = `violet.400` (`#A684FF` + `slate.950` ink, `7.07:1`). | `EVRA-DOC-588` Sec. `2`, `595` Sec. `3.2` | `APPROVED` |
| **`DES-PROP-008`** | Normalized Layer 2 Token Words (`EVRA-DOC-050` Sync) | Full words (`background`, `foreground`, `backgroundHover`, `backgroundPressed`, `status.danger.*`) + plural `colors.*` primitives without conflicting duplicate aliases. | `EVRA-DOC-588` Sec. `6`, `592` Sec. `10` | `APPROVED` |
| **`DES-PROP-009`** | Luminance-Stepped Dark Theme & Border Floor | Step Dark surfaces `slate.950 -> 900 -> 800` and bind interactive `color.border.default` to `slate.500` (`4.76:1` Light / `3.74:1` Dark / `3.07:1` Dark Raised) while keeping `border.subtle` decorative. | `EVRA-DOC-588` Sec. `3.1`, `595` Sec. `2` | `APPROVED` |
| **`DES-PROP-010`** | Light Subtle-Surface Muted Text Guard | Prohibit `color.text.muted` (`4.35:1`) for small `<18pt` text atop Light `color.surface.subtle` (`#F1F5F9`); mandate `color.text.secondary` (`slate.600`, `6.92:1`). | `EVRA-DOC-595` Sec. `2`, `591` Sec. `10` | `APPROVED` |

---

## 2. Requirements & Architecture Traceability Matrix

| Source ID | Governance / Architecture Source | Phase 05 Realization | Verification Evidence |
|---|---|---|---|
| `EVRA-ADR-004` (`ACCEPTED`) | Web Styling & CSS Distribution (`@layer evra`, Rollup + PostCSS) | `EVRA-DOC-591`, `EVRA-DOC-592` | Static CSS var emission rules (`--evra-color-*`, `--evra-<comp>-*`), zero runtime CSS-in-JS |
| `EVRA-ADR-005` (`ACCEPTED`) | Native Styling, `ThemeSchema` & `serializeThemeKey()` | `EVRA-DOC-588`, `EVRA-DOC-592` | Identical `84`-key Light/Dark schemas, pre-resolved RN `rgba` scrims, zero CSS var leaks |
| `EVRA-ADR-006` (`ACCEPTED`) | 3-Layer Token Architecture & Single-Owner Contrast Math | `EVRA-DOC-587`, `588`, `591`, `592` | Strict Layer 1/2 (`tokens`) vs Layer 3 (`react`/`native`) ownership; contrast math scoped cleanly to `theme` |
| `DEC-P1-001` / `A11Y-009` | WCAG 2.2 Level AA & Build-Time Contrast Policy | `EVRA-DOC-590`, `595` | Reproducible Python luminance calculations across Light & Dark pairings with honest exception logging |
| `A11Y-002` / `A11Y-005` / `SC 2.4.11` | Non-Color Cues & Unobscured Focus Halos | `EVRA-DOC-588` Sec. `5`, `595` Sec. `3.3` | Chart patterns/markers + `:focus-visible` ring `>= 5.13:1` across all surfaces |
| `TSR-001`–`TSR-015` (`APPROVED`) | Token Taxonomy, Static CSS, Dark Mode & Hierarchy | `EVRA-DOC-588`–`592`, `594`, `595` | Full multi-hue Light/Dark token contracts and platform delivery isolation |
| `TSR-016` & `FR-041` (`APPROVED — EVRA-DOC-597`) | Zero-Theme Fallback Safety & TS Module Augmentation | `EVRA-DOC-592` Sec. `5`–`6` | Draft decision packages + typed `84`-key Light fallback anchor |
| `A11Y-011` (`APPROVED — EVRA-DOC-597`) | Forced Colors High-Contrast Mode | `EVRA-DOC-588` Sec. `5`, `591`, `592` | SVG stroke/pattern fallbacks and semantic borders preserve chart & control clarity |
| `EVRA-COMP-*` (`19` Priority Families) | `Button`, `IconButton`, `Input`, `Select`, `Checkbox`, `Radio`, `Switch`, `Card`, `Dialog`, `Drawer`, `Tooltip`, `Popover`, `Tabs`, `Nav*`, `Badge`, `Alert`, `Progress`, `Table`, `Charts` | `EVRA-DOC-591` Sec. `10` | Every Layer 3 token strictly resolves to a valid Layer 2 `EVRA-DOC-588` semantic role |
