# M05.6 Token Mapping — Domain 03 — Navigation (11 Components)

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-602` |
| **Title** | M05.6 Token Mapping — Domain 03 — Navigation (11 Components) |
| **Version** | `1.0.1` |
| **Status** | `APPROVED` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Design Systems Architect & Token Mapping Lead |
| **Reviewer** | `Ezhil` *(Maintainer Review Gate; authoritative approvals via `EVRA-DOC-597`)* |
| **Purpose** | Document complete 28-field Layer 1/2/3 token mappings, state behaviors, Light/Dark resolutions, Web/Native adaptations, and accessibility traceability for all 11 components in `03-navigation`. |
| **Scope** | EVRA-COMP-053 through EVRA-COMP-063 (`03-navigation`). |
| **Related Documents** | [00-COMPONENT-TOKEN-MAPPING-GOVERNANCE.md](./00-COMPONENT-TOKEN-MAPPING-GOVERNANCE.md), [01-MASTER-155-COMPONENT-TOKEN-MAPPING-MATRIX.md](./01-MASTER-155-COMPONENT-TOKEN-MAPPING-MATRIX.md) |

## Change History

| Version | Date | Author | Summary of Change | Approval Status |
|---|---|---|---|---|
| `1.0.0` | `2026-12-17` | Principal Design Systems Architect | Authored M05.6 component token mapping deliverable atop `EVRA-DOC-597` (`db12c9f`). | `IN_REVIEW` |
| `1.0.1` | `2026-12-17` | Documentation Governance Engineer *(Maintainer Authority: Ezhil)* | Promoted `IN_REVIEW` -> `APPROVED` under `DEC-P5-M058-001` (`ACCEPT_M05_8_CLOSURE`, [`EVRA-DOC-625`](../16-PHASE-05-MAINTAINER-FINAL-DECISION-RECORD.md)); technical content, carried scalar notes, technical risks, and `NOT_TESTED` runtime gates preserved. | `APPROVED` |

---
## <a id="evra-comp-053"></a>`EVRA-COMP-053` — `Link`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-053` |
| 2 | **Component Name** | `Link` |
| 3 | **Domain** | `03-navigation` |
| 4 | **Category** | `CAT-015` — Navigation Bars & Links |
| 5 | **Architecture Classification (`ADR-003`)** | `STYLED_WITH_BASIC_BEHAVIOR` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 37`)** | `body.sm`, `border.width.default`, `border.width.hairline`, `border.width.strong`, `color.border.brand`, `color.border.default`, `color.border.subtle`, `color.focus.ring`, `color.selection.background`, `color.selection.backgroundStrong`, `color.selection.foreground`, `color.selection.foregroundStrong`, `color.surface.default`, `color.surface.raised`, `color.surface.subtle`, `color.text.brand`, `color.text.disabled`, `color.text.link`, `color.text.primary`, `color.text.secondary`, `focusRingWidth`, `icon.size.md`, `icon.size.sm`, `label.md`, `label.sm`, `motion.duration.fast`, `motion.duration.normal`, `motion.easing.standard`, `nav.indicator.thickness`, `opacity.disabled`, `radius.full`, `radius.md`, `radius.sm`, `space.1`, `space.2`, `space.3`, `space.4` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | `color.surface.default`, `color.surface.subtle`, `color.surface.raised`, `color.text.primary`, `color.text.secondary`, `color.text.brand`, `color.text.link`, `color.text.disabled`, `color.border.subtle`, `color.border.default`, `color.border.brand`, `color.selection.background`, `color.selection.foreground`, `color.selection.backgroundStrong`, `color.selection.foregroundStrong`, `color.focus.ring` |
| 10 | **Typography Token Mappings** | `label.md`, `label.sm`, `body.sm` |
| 11 | **Spacing Token Mappings** | `space.1`, `space.2`, `space.3`, `space.4` |
| 12 | **Sizing Token Mappings** | `icon.size.sm`, `icon.size.md`, `nav.indicator.thickness`, `focusRingWidth` |
| 13 | **Radius Mappings** | `radius.sm`, `radius.md`, `radius.full` |
| 14 | **Border Mappings** | `border.width.hairline`, `border.width.default`, `border.width.strong` |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | `motion.duration.fast`, `motion.duration.normal`, `motion.easing.standard`, `opacity.disabled` |
| 17 | **Interactive State Mappings** | **Disabled**: `color.surface.disabled` + `color.text.disabled` + `color.border.disabled` + `opacity.disabled` (WCAG 1.4.3 inactive UI exemption); **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | Context/prop driven (`EVRA-COMP` Sec. 16.4) |
| 19 | **Size-Specific Mappings** | Parent/content sized |
| 20 | **Light Theme Mappings** | `color.surface.default` -> #FFFFFF; `color.surface.subtle` -> #F1F5F9; `color.surface.raised` -> #FFFFFF; `color.text.primary` -> #0F172B |
| 21 | **Dark Theme Mappings** | `color.surface.default` -> #0F172B; `color.surface.subtle` -> #1D293D; `color.surface.raised` -> #1D293D; `color.text.primary` -> #F8FAFC |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-005`, `A11Y-009`, `A11Y-010`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | `text.secondary` enforced on subtle nav/tab tracks (`6.92:1` Light); active indicator `>= 5.13:1` (`SC 1.4.11`) |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/03-navigation/EVRA-COMP-053-link.md) (`EVRA-DOC-447`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | Exact scalar floats for `opacity.disabled` (`~0.50`) and `opacity.scrim` (`0.50` L / `0.70` D) require schema emission constant lock in M05.9 |
| 28 | **Mapping Validation Status** | `VALIDATED_WITH_CARRIED_SCALE_NOTES` |

## <a id="evra-comp-054"></a>`EVRA-COMP-054` — `NavBar`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-054` |
| 2 | **Component Name** | `NavBar` |
| 3 | **Domain** | `03-navigation` |
| 4 | **Category** | `CAT-015` — Navigation Bars & Links |
| 5 | **Architecture Classification (`ADR-003`)** | `HEADLESS_AND_STYLED` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 39`)** | `body.sm`, `border.width.default`, `border.width.hairline`, `border.width.strong`, `color.border.brand`, `color.border.default`, `color.border.subtle`, `color.focus.ring`, `color.selection.background`, `color.selection.backgroundStrong`, `color.selection.foreground`, `color.selection.foregroundStrong`, `color.surface.default`, `color.surface.raised`, `color.surface.subtle`, `color.text.brand`, `color.text.disabled`, `color.text.link`, `color.text.primary`, `color.text.secondary`, `elevation.1`, `focusRingWidth`, `icon.size.md`, `icon.size.sm`, `label.md`, `label.sm`, `motion.duration.fast`, `motion.duration.normal`, `motion.easing.standard`, `nav.indicator.thickness`, `opacity.disabled`, `radius.full`, `radius.md`, `radius.sm`, `space.1`, `space.2`, `space.3`, `space.4`, `zIndex.sticky` |
| 8 | **Layer 3 Component Token Definitions** | `nav.barBackground` (`--evra-nav-bar-background` -> `color.surface.raised`); `nav.itemBackgroundActive` (`--evra-nav-item-background-active` -> `color.selection.background`); `nav.itemForegroundActive` (`--evra-nav-item-foreground-active` -> `color.selection.foreground`) |
| 9 | **Color Token Mappings** | `color.surface.default`, `color.surface.subtle`, `color.surface.raised`, `color.text.primary`, `color.text.secondary`, `color.text.brand`, `color.text.link`, `color.text.disabled`, `color.border.subtle`, `color.border.default`, `color.border.brand`, `color.selection.background`, `color.selection.foreground`, `color.selection.backgroundStrong`, `color.selection.foregroundStrong`, `color.focus.ring` |
| 10 | **Typography Token Mappings** | `label.md`, `label.sm`, `body.sm` |
| 11 | **Spacing Token Mappings** | `space.1`, `space.2`, `space.3`, `space.4` |
| 12 | **Sizing Token Mappings** | `icon.size.sm`, `icon.size.md`, `nav.indicator.thickness`, `focusRingWidth` |
| 13 | **Radius Mappings** | `radius.sm`, `radius.md`, `radius.full` |
| 14 | **Border Mappings** | `border.width.hairline`, `border.width.default`, `border.width.strong` |
| 15 | **Elevation & Z-Index Mappings** | `elevation.1`, `zIndex.sticky` |
| 16 | **Motion Token Mappings** | `motion.duration.fast`, `motion.duration.normal`, `motion.easing.standard`, `opacity.disabled` |
| 17 | **Interactive State Mappings** | **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | Context/prop driven (`EVRA-COMP` Sec. 16.4) |
| 19 | **Size-Specific Mappings** | full, xl, lg |
| 20 | **Light Theme Mappings** | `color.surface.default` -> #FFFFFF; `color.surface.subtle` -> #F1F5F9; `color.surface.raised` -> #FFFFFF; `color.text.primary` -> #0F172B |
| 21 | **Dark Theme Mappings** | `color.surface.default` -> #0F172B; `color.surface.subtle` -> #1D293D; `color.surface.raised` -> #1D293D; `color.text.primary` -> #F8FAFC |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-005`, `A11Y-009`, `A11Y-010`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | `text.secondary` enforced on subtle nav/tab tracks (`6.92:1` Light); active indicator `>= 5.13:1` (`SC 1.4.11`) |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/03-navigation/EVRA-COMP-054-nav-bar.md) (`EVRA-DOC-448`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | Exact scalar floats for `opacity.disabled` (`~0.50`) and `opacity.scrim` (`0.50` L / `0.70` D) require schema emission constant lock in M05.9 |
| 28 | **Mapping Validation Status** | `VALIDATED_WITH_CARRIED_SCALE_NOTES` |

## <a id="evra-comp-055"></a>`EVRA-COMP-055` — `NavRail`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-055` |
| 2 | **Component Name** | `NavRail` |
| 3 | **Domain** | `03-navigation` |
| 4 | **Category** | `CAT-015` — Navigation Bars & Links |
| 5 | **Architecture Classification (`ADR-003`)** | `HEADLESS_AND_STYLED` |
| 6 | **Platform Coverage (`DOC-151`)** | `WEB_PRIMARY_NATIVE_ADAPTED` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 39`)** | `body.sm`, `border.width.default`, `border.width.hairline`, `border.width.strong`, `color.border.brand`, `color.border.default`, `color.border.subtle`, `color.focus.ring`, `color.selection.background`, `color.selection.backgroundStrong`, `color.selection.foreground`, `color.selection.foregroundStrong`, `color.surface.default`, `color.surface.raised`, `color.surface.subtle`, `color.text.brand`, `color.text.disabled`, `color.text.link`, `color.text.primary`, `color.text.secondary`, `elevation.1`, `focusRingWidth`, `icon.size.md`, `icon.size.sm`, `label.md`, `label.sm`, `motion.duration.fast`, `motion.duration.normal`, `motion.easing.standard`, `nav.indicator.thickness`, `opacity.disabled`, `radius.full`, `radius.md`, `radius.sm`, `space.1`, `space.2`, `space.3`, `space.4`, `zIndex.sticky` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | `color.surface.default`, `color.surface.subtle`, `color.surface.raised`, `color.text.primary`, `color.text.secondary`, `color.text.brand`, `color.text.link`, `color.text.disabled`, `color.border.subtle`, `color.border.default`, `color.border.brand`, `color.selection.background`, `color.selection.foreground`, `color.selection.backgroundStrong`, `color.selection.foregroundStrong`, `color.focus.ring` |
| 10 | **Typography Token Mappings** | `label.md`, `label.sm`, `body.sm` |
| 11 | **Spacing Token Mappings** | `space.1`, `space.2`, `space.3`, `space.4` |
| 12 | **Sizing Token Mappings** | `icon.size.sm`, `icon.size.md`, `nav.indicator.thickness`, `focusRingWidth` |
| 13 | **Radius Mappings** | `radius.sm`, `radius.md`, `radius.full` |
| 14 | **Border Mappings** | `border.width.hairline`, `border.width.default`, `border.width.strong` |
| 15 | **Elevation & Z-Index Mappings** | `elevation.1`, `zIndex.sticky` |
| 16 | **Motion Token Mappings** | `motion.duration.fast`, `motion.duration.normal`, `motion.easing.standard`, `opacity.disabled` |
| 17 | **Interactive State Mappings** | **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | Context/prop driven (`EVRA-COMP` Sec. 16.4) |
| 19 | **Size-Specific Mappings** | Parent/content sized |
| 20 | **Light Theme Mappings** | `color.surface.default` -> #FFFFFF; `color.surface.subtle` -> #F1F5F9; `color.surface.raised` -> #FFFFFF; `color.text.primary` -> #0F172B |
| 21 | **Dark Theme Mappings** | `color.surface.default` -> #0F172B; `color.surface.subtle` -> #1D293D; `color.surface.raised` -> #1D293D; `color.text.primary` -> #F8FAFC |
| 22 | **Web-Specific Mappings** | Web-primary CSS Modules (`@layer evra`, CSS custom properties, `@media(hover:hover)`) |
| 23 | **React Native-Specific Mappings** | Mobile-adapted RN `StyleSheet.create` + `ThemeSchema` typed objects; strips Web hover/table-hover/scrollbars; adapts touch `hitSlop` & compact viewport layout |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-005`, `A11Y-009`, `A11Y-010`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | `text.secondary` enforced on subtle nav/tab tracks (`6.92:1` Light); active indicator `>= 5.13:1` (`SC 1.4.11`) |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/03-navigation/EVRA-COMP-055-nav-rail.md) (`EVRA-DOC-449`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | Exact scalar floats for `opacity.disabled` (`~0.50`) and `opacity.scrim` (`0.50` L / `0.70` D) require schema emission constant lock in M05.9 |
| 28 | **Mapping Validation Status** | `VALIDATED_WITH_CARRIED_SCALE_NOTES` |

## <a id="evra-comp-056"></a>`EVRA-COMP-056` — `BottomNavBar`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-056` |
| 2 | **Component Name** | `BottomNavBar` |
| 3 | **Domain** | `03-navigation` |
| 4 | **Category** | `CAT-015` — Navigation Bars & Links |
| 5 | **Architecture Classification (`ADR-003`)** | `HEADLESS_AND_STYLED` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 39`)** | `body.sm`, `border.width.default`, `border.width.hairline`, `border.width.strong`, `color.border.brand`, `color.border.default`, `color.border.subtle`, `color.focus.ring`, `color.selection.background`, `color.selection.backgroundStrong`, `color.selection.foreground`, `color.selection.foregroundStrong`, `color.surface.default`, `color.surface.raised`, `color.surface.subtle`, `color.text.brand`, `color.text.disabled`, `color.text.link`, `color.text.primary`, `color.text.secondary`, `elevation.1`, `focusRingWidth`, `icon.size.md`, `icon.size.sm`, `label.md`, `label.sm`, `motion.duration.fast`, `motion.duration.normal`, `motion.easing.standard`, `nav.indicator.thickness`, `opacity.disabled`, `radius.full`, `radius.md`, `radius.sm`, `space.1`, `space.2`, `space.3`, `space.4`, `zIndex.sticky` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | `color.surface.default`, `color.surface.subtle`, `color.surface.raised`, `color.text.primary`, `color.text.secondary`, `color.text.brand`, `color.text.link`, `color.text.disabled`, `color.border.subtle`, `color.border.default`, `color.border.brand`, `color.selection.background`, `color.selection.foreground`, `color.selection.backgroundStrong`, `color.selection.foregroundStrong`, `color.focus.ring` |
| 10 | **Typography Token Mappings** | `label.md`, `label.sm`, `body.sm` |
| 11 | **Spacing Token Mappings** | `space.1`, `space.2`, `space.3`, `space.4` |
| 12 | **Sizing Token Mappings** | `icon.size.sm`, `icon.size.md`, `nav.indicator.thickness`, `focusRingWidth` |
| 13 | **Radius Mappings** | `radius.sm`, `radius.md`, `radius.full` |
| 14 | **Border Mappings** | `border.width.hairline`, `border.width.default`, `border.width.strong` |
| 15 | **Elevation & Z-Index Mappings** | `elevation.1`, `zIndex.sticky` |
| 16 | **Motion Token Mappings** | `motion.duration.fast`, `motion.duration.normal`, `motion.easing.standard`, `opacity.disabled` |
| 17 | **Interactive State Mappings** | **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | Context/prop driven (`EVRA-COMP` Sec. 16.4) |
| 19 | **Size-Specific Mappings** | Parent/content sized |
| 20 | **Light Theme Mappings** | `color.surface.default` -> #FFFFFF; `color.surface.subtle` -> #F1F5F9; `color.surface.raised` -> #FFFFFF; `color.text.primary` -> #0F172B |
| 21 | **Dark Theme Mappings** | `color.surface.default` -> #0F172B; `color.surface.subtle` -> #1D293D; `color.surface.raised` -> #1D293D; `color.text.primary` -> #F8FAFC |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-005`, `A11Y-009`, `A11Y-010`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | `text.secondary` enforced on subtle nav/tab tracks (`6.92:1` Light); active indicator `>= 5.13:1` (`SC 1.4.11`) |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/03-navigation/EVRA-COMP-056-bottom-nav-bar.md) (`EVRA-DOC-450`, `v0.3.0`; subcomponents: `None` *(no frozen M2.2.5 standalone entry in `EVRA-DOC-370`)* — internal declarative sub-parts: `BottomNavBar.Item` (`BottomNavBarItem`)) |
| 27 | **Unresolved Issues** | Exact scalar floats for `opacity.disabled` (`~0.50`) and `opacity.scrim` (`0.50` L / `0.70` D) require schema emission constant lock in M05.9 |
| 28 | **Mapping Validation Status** | `VALIDATED_WITH_CARRIED_SCALE_NOTES` |

## <a id="evra-comp-057"></a>`EVRA-COMP-057` — `Tabs`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-057` |
| 2 | **Component Name** | `Tabs` |
| 3 | **Domain** | `03-navigation` |
| 4 | **Category** | `CAT-016` — Tabs, Breadcrumbs & Steppers |
| 5 | **Architecture Classification (`ADR-003`)** | `HEADLESS_AND_STYLED` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 37`)** | `body.sm`, `border.width.default`, `border.width.hairline`, `border.width.strong`, `color.border.brand`, `color.border.default`, `color.border.subtle`, `color.focus.ring`, `color.selection.background`, `color.selection.backgroundStrong`, `color.selection.foreground`, `color.selection.foregroundStrong`, `color.surface.default`, `color.surface.raised`, `color.surface.subtle`, `color.text.brand`, `color.text.disabled`, `color.text.link`, `color.text.primary`, `color.text.secondary`, `focusRingWidth`, `icon.size.md`, `icon.size.sm`, `label.md`, `label.sm`, `motion.duration.fast`, `motion.duration.normal`, `motion.easing.standard`, `nav.indicator.thickness`, `opacity.disabled`, `radius.full`, `radius.md`, `radius.sm`, `space.1`, `space.2`, `space.3`, `space.4` |
| 8 | **Layer 3 Component Token Definitions** | `tabs.label` (`--evra-tabs-label` -> `color.text.secondary`); `tabs.labelActive` (`--evra-tabs-labe\1-\2ctive` -> `color.text.brand`); `tabs.indicator` (`--evra-tabs-indicator` -> `color.border.brand`) |
| 9 | **Color Token Mappings** | `color.surface.default`, `color.surface.subtle`, `color.surface.raised`, `color.text.primary`, `color.text.secondary`, `color.text.brand`, `color.text.link`, `color.text.disabled`, `color.border.subtle`, `color.border.default`, `color.border.brand`, `color.selection.background`, `color.selection.foreground`, `color.selection.backgroundStrong`, `color.selection.foregroundStrong`, `color.focus.ring` |
| 10 | **Typography Token Mappings** | `label.md`, `label.sm`, `body.sm` |
| 11 | **Spacing Token Mappings** | `space.1`, `space.2`, `space.3`, `space.4` |
| 12 | **Sizing Token Mappings** | `icon.size.sm`, `icon.size.md`, `nav.indicator.thickness`, `focusRingWidth` |
| 13 | **Radius Mappings** | `radius.sm`, `radius.md`, `radius.full` |
| 14 | **Border Mappings** | `border.width.hairline`, `border.width.default`, `border.width.strong` |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | `motion.duration.fast`, `motion.duration.normal`, `motion.easing.standard`, `opacity.disabled` |
| 17 | **Interactive State Mappings** | **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | line, enclosed, soft |
| 19 | **Size-Specific Mappings** | Parent/content sized |
| 20 | **Light Theme Mappings** | `color.surface.default` -> #FFFFFF; `color.surface.subtle` -> #F1F5F9; `color.surface.raised` -> #FFFFFF; `color.text.primary` -> #0F172B |
| 21 | **Dark Theme Mappings** | `color.surface.default` -> #0F172B; `color.surface.subtle` -> #1D293D; `color.surface.raised` -> #1D293D; `color.text.primary` -> #F8FAFC |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-005`, `A11Y-009`, `A11Y-010`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | `text.secondary` enforced on subtle nav/tab tracks (`6.92:1` Light); active indicator `>= 5.13:1` (`SC 1.4.11`) |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/03-navigation/EVRA-COMP-057-tabs.md) (`EVRA-DOC-451`, `v0.3.0`; subcomponents: `None` *(no frozen M2.2.5 standalone entry in `EVRA-DOC-370`)* — internal declarative sub-parts: `Tabs.List` (`TabsList`), `Tabs.Tab` (`TabsTab`), `Tabs.Panel` (`TabsPanel`)) |
| 27 | **Unresolved Issues** | Exact scalar floats for `opacity.disabled` (`~0.50`) and `opacity.scrim` (`0.50` L / `0.70` D) require schema emission constant lock in M05.9 |
| 28 | **Mapping Validation Status** | `VALIDATED_WITH_CARRIED_SCALE_NOTES` |

## <a id="evra-comp-058"></a>`EVRA-COMP-058` — `SegmentedControl`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-058` |
| 2 | **Component Name** | `SegmentedControl` |
| 3 | **Domain** | `03-navigation` |
| 4 | **Category** | `CAT-016` — Tabs, Breadcrumbs & Steppers |
| 5 | **Architecture Classification (`ADR-003`)** | `HEADLESS_AND_STYLED` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 37`)** | `body.sm`, `border.width.default`, `border.width.hairline`, `border.width.strong`, `color.border.brand`, `color.border.default`, `color.border.subtle`, `color.focus.ring`, `color.selection.background`, `color.selection.backgroundStrong`, `color.selection.foreground`, `color.selection.foregroundStrong`, `color.surface.default`, `color.surface.raised`, `color.surface.subtle`, `color.text.brand`, `color.text.disabled`, `color.text.link`, `color.text.primary`, `color.text.secondary`, `focusRingWidth`, `icon.size.md`, `icon.size.sm`, `label.md`, `label.sm`, `motion.duration.fast`, `motion.duration.normal`, `motion.easing.standard`, `nav.indicator.thickness`, `opacity.disabled`, `radius.full`, `radius.md`, `radius.sm`, `space.1`, `space.2`, `space.3`, `space.4` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | `color.surface.default`, `color.surface.subtle`, `color.surface.raised`, `color.text.primary`, `color.text.secondary`, `color.text.brand`, `color.text.link`, `color.text.disabled`, `color.border.subtle`, `color.border.default`, `color.border.brand`, `color.selection.background`, `color.selection.foreground`, `color.selection.backgroundStrong`, `color.selection.foregroundStrong`, `color.focus.ring` |
| 10 | **Typography Token Mappings** | `label.md`, `label.sm`, `body.sm` |
| 11 | **Spacing Token Mappings** | `space.1`, `space.2`, `space.3`, `space.4` |
| 12 | **Sizing Token Mappings** | `icon.size.sm`, `icon.size.md`, `nav.indicator.thickness`, `focusRingWidth` |
| 13 | **Radius Mappings** | `radius.sm`, `radius.md`, `radius.full` |
| 14 | **Border Mappings** | `border.width.hairline`, `border.width.default`, `border.width.strong` |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | `motion.duration.fast`, `motion.duration.normal`, `motion.easing.standard`, `opacity.disabled` |
| 17 | **Interactive State Mappings** | **Disabled**: `color.surface.disabled` + `color.text.disabled` + `color.border.disabled` + `opacity.disabled` (WCAG 1.4.3 inactive UI exemption); **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | Context/prop driven (`EVRA-COMP` Sec. 16.4) |
| 19 | **Size-Specific Mappings** | sm, md, lg |
| 20 | **Light Theme Mappings** | `color.surface.default` -> #FFFFFF; `color.surface.subtle` -> #F1F5F9; `color.surface.raised` -> #FFFFFF; `color.text.primary` -> #0F172B |
| 21 | **Dark Theme Mappings** | `color.surface.default` -> #0F172B; `color.surface.subtle` -> #1D293D; `color.surface.raised` -> #1D293D; `color.text.primary` -> #F8FAFC |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-005`, `A11Y-009`, `A11Y-010`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | `text.secondary` enforced on subtle nav/tab tracks (`6.92:1` Light); active indicator `>= 5.13:1` (`SC 1.4.11`) |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/03-navigation/EVRA-COMP-058-segmented-control.md) (`EVRA-DOC-452`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | Exact scalar floats for `opacity.disabled` (`~0.50`) and `opacity.scrim` (`0.50` L / `0.70` D) require schema emission constant lock in M05.9 |
| 28 | **Mapping Validation Status** | `VALIDATED_WITH_CARRIED_SCALE_NOTES` |

## <a id="evra-comp-059"></a>`EVRA-COMP-059` — `Breadcrumbs`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-059` |
| 2 | **Component Name** | `Breadcrumbs` |
| 3 | **Domain** | `03-navigation` |
| 4 | **Category** | `CAT-016` — Tabs, Breadcrumbs & Steppers |
| 5 | **Architecture Classification (`ADR-003`)** | `STYLED_WITH_BASIC_BEHAVIOR` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 37`)** | `body.sm`, `border.width.default`, `border.width.hairline`, `border.width.strong`, `color.border.brand`, `color.border.default`, `color.border.subtle`, `color.focus.ring`, `color.selection.background`, `color.selection.backgroundStrong`, `color.selection.foreground`, `color.selection.foregroundStrong`, `color.surface.default`, `color.surface.raised`, `color.surface.subtle`, `color.text.brand`, `color.text.disabled`, `color.text.link`, `color.text.primary`, `color.text.secondary`, `focusRingWidth`, `icon.size.md`, `icon.size.sm`, `label.md`, `label.sm`, `motion.duration.fast`, `motion.duration.normal`, `motion.easing.standard`, `nav.indicator.thickness`, `opacity.disabled`, `radius.full`, `radius.md`, `radius.sm`, `space.1`, `space.2`, `space.3`, `space.4` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | `color.surface.default`, `color.surface.subtle`, `color.surface.raised`, `color.text.primary`, `color.text.secondary`, `color.text.brand`, `color.text.link`, `color.text.disabled`, `color.border.subtle`, `color.border.default`, `color.border.brand`, `color.selection.background`, `color.selection.foreground`, `color.selection.backgroundStrong`, `color.selection.foregroundStrong`, `color.focus.ring` |
| 10 | **Typography Token Mappings** | `label.md`, `label.sm`, `body.sm` |
| 11 | **Spacing Token Mappings** | `space.1`, `space.2`, `space.3`, `space.4` |
| 12 | **Sizing Token Mappings** | `icon.size.sm`, `icon.size.md`, `nav.indicator.thickness`, `focusRingWidth` |
| 13 | **Radius Mappings** | `radius.sm`, `radius.md`, `radius.full` |
| 14 | **Border Mappings** | `border.width.hairline`, `border.width.default`, `border.width.strong` |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | `motion.duration.fast`, `motion.duration.normal`, `motion.easing.standard`, `opacity.disabled` |
| 17 | **Interactive State Mappings** | **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | Context/prop driven (`EVRA-COMP` Sec. 16.4) |
| 19 | **Size-Specific Mappings** | Parent/content sized |
| 20 | **Light Theme Mappings** | `color.surface.default` -> #FFFFFF; `color.surface.subtle` -> #F1F5F9; `color.surface.raised` -> #FFFFFF; `color.text.primary` -> #0F172B |
| 21 | **Dark Theme Mappings** | `color.surface.default` -> #0F172B; `color.surface.subtle` -> #1D293D; `color.surface.raised` -> #1D293D; `color.text.primary` -> #F8FAFC |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-005`, `A11Y-009`, `A11Y-010`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | `text.secondary` enforced on subtle nav/tab tracks (`6.92:1` Light); active indicator `>= 5.13:1` (`SC 1.4.11`) |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/03-navigation/EVRA-COMP-059-breadcrumbs.md) (`EVRA-DOC-453`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | Exact scalar floats for `opacity.disabled` (`~0.50`) and `opacity.scrim` (`0.50` L / `0.70` D) require schema emission constant lock in M05.9 |
| 28 | **Mapping Validation Status** | `VALIDATED_WITH_CARRIED_SCALE_NOTES` |

## <a id="evra-comp-060"></a>`EVRA-COMP-060` — `Stepper`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-060` |
| 2 | **Component Name** | `Stepper` |
| 3 | **Domain** | `03-navigation` |
| 4 | **Category** | `CAT-016` — Tabs, Breadcrumbs & Steppers |
| 5 | **Architecture Classification (`ADR-003`)** | `HEADLESS_AND_STYLED` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 41`)** | `body.sm`, `border.width.default`, `border.width.hairline`, `border.width.strong`, `color.border.brand`, `color.border.default`, `color.border.subtle`, `color.focus.ring`, `color.selection.background`, `color.selection.backgroundStrong`, `color.selection.foreground`, `color.selection.foregroundStrong`, `color.status.danger.backgroundSolid`, `color.status.danger.foregroundSolid`, `color.status.success.backgroundSolid`, `color.status.success.foregroundSolid`, `color.surface.default`, `color.surface.raised`, `color.surface.subtle`, `color.text.brand`, `color.text.disabled`, `color.text.link`, `color.text.primary`, `color.text.secondary`, `focusRingWidth`, `icon.size.md`, `icon.size.sm`, `label.md`, `label.sm`, `motion.duration.fast`, `motion.duration.normal`, `motion.easing.standard`, `nav.indicator.thickness`, `opacity.disabled`, `radius.full`, `radius.md`, `radius.sm`, `space.1`, `space.2`, `space.3`, `space.4` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | `color.surface.default`, `color.surface.subtle`, `color.surface.raised`, `color.text.primary`, `color.text.secondary`, `color.text.brand`, `color.text.link`, `color.text.disabled`, `color.border.subtle`, `color.border.default`, `color.border.brand`, `color.selection.background`, `color.selection.foreground`, `color.selection.backgroundStrong`, `color.selection.foregroundStrong`, `color.focus.ring`, `color.status.success.backgroundSolid`, `color.status.success.foregroundSolid`, `color.status.danger.backgroundSolid`, `color.status.danger.foregroundSolid` |
| 10 | **Typography Token Mappings** | `label.md`, `label.sm`, `body.sm` |
| 11 | **Spacing Token Mappings** | `space.1`, `space.2`, `space.3`, `space.4` |
| 12 | **Sizing Token Mappings** | `icon.size.sm`, `icon.size.md`, `nav.indicator.thickness`, `focusRingWidth` |
| 13 | **Radius Mappings** | `radius.sm`, `radius.md`, `radius.full` |
| 14 | **Border Mappings** | `border.width.hairline`, `border.width.default`, `border.width.strong` |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | `motion.duration.fast`, `motion.duration.normal`, `motion.easing.standard`, `opacity.disabled` |
| 17 | **Interactive State Mappings** | **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | Context/prop driven (`EVRA-COMP` Sec. 16.4) |
| 19 | **Size-Specific Mappings** | Parent/content sized |
| 20 | **Light Theme Mappings** | `color.surface.default` -> #FFFFFF; `color.surface.subtle` -> #F1F5F9; `color.surface.raised` -> #FFFFFF; `color.text.primary` -> #0F172B |
| 21 | **Dark Theme Mappings** | `color.surface.default` -> #0F172B; `color.surface.subtle` -> #1D293D; `color.surface.raised` -> #1D293D; `color.text.primary` -> #F8FAFC |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-005`, `A11Y-009`, `A11Y-010`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | `text.secondary` enforced on subtle nav/tab tracks (`6.92:1` Light); active indicator `>= 5.13:1` (`SC 1.4.11`) |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/03-navigation/EVRA-COMP-060-stepper.md) (`EVRA-DOC-454`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | Exact scalar floats for `opacity.disabled` (`~0.50`) and `opacity.scrim` (`0.50` L / `0.70` D) require schema emission constant lock in M05.9 |
| 28 | **Mapping Validation Status** | `VALIDATED_WITH_CARRIED_SCALE_NOTES` |

## <a id="evra-comp-061"></a>`EVRA-COMP-061` — `Menu`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-061` |
| 2 | **Component Name** | `Menu` |
| 3 | **Domain** | `03-navigation` |
| 4 | **Category** | `CAT-017` — Menus & Pagination |
| 5 | **Architecture Classification (`ADR-003`)** | `HEADLESS_AND_STYLED` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 42`)** | `body.sm`, `border.width.default`, `border.width.hairline`, `border.width.strong`, `color.border.brand`, `color.border.default`, `color.border.subtle`, `color.focus.ring`, `color.selection.background`, `color.selection.backgroundStrong`, `color.selection.foreground`, `color.selection.foregroundStrong`, `color.status.danger.foreground`, `color.surface.default`, `color.surface.overlay`, `color.surface.raised`, `color.surface.subtle`, `color.text.brand`, `color.text.disabled`, `color.text.link`, `color.text.primary`, `color.text.secondary`, `elevation.3`, `focusRingWidth`, `icon.size.md`, `icon.size.sm`, `label.md`, `label.sm`, `motion.duration.fast`, `motion.duration.normal`, `motion.easing.standard`, `nav.indicator.thickness`, `opacity.disabled`, `radius.full`, `radius.md`, `radius.sm`, `space.1`, `space.2`, `space.3`, `space.4`, `zIndex.dropdown`, `zIndex.popover` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | `color.surface.default`, `color.surface.subtle`, `color.surface.raised`, `color.text.primary`, `color.text.secondary`, `color.text.brand`, `color.text.link`, `color.text.disabled`, `color.border.subtle`, `color.border.default`, `color.border.brand`, `color.selection.background`, `color.selection.foreground`, `color.selection.backgroundStrong`, `color.selection.foregroundStrong`, `color.focus.ring`, `color.surface.overlay`, `color.status.danger.foreground` |
| 10 | **Typography Token Mappings** | `label.md`, `label.sm`, `body.sm` |
| 11 | **Spacing Token Mappings** | `space.1`, `space.2`, `space.3`, `space.4` |
| 12 | **Sizing Token Mappings** | `icon.size.sm`, `icon.size.md`, `nav.indicator.thickness`, `focusRingWidth` |
| 13 | **Radius Mappings** | `radius.sm`, `radius.md`, `radius.full` |
| 14 | **Border Mappings** | `border.width.hairline`, `border.width.default`, `border.width.strong` |
| 15 | **Elevation & Z-Index Mappings** | `elevation.3`, `zIndex.dropdown`, `zIndex.popover` |
| 16 | **Motion Token Mappings** | `motion.duration.fast`, `motion.duration.normal`, `motion.easing.standard`, `opacity.disabled` |
| 17 | **Interactive State Mappings** | **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | Context/prop driven (`EVRA-COMP` Sec. 16.4) |
| 19 | **Size-Specific Mappings** | Parent/content sized |
| 20 | **Light Theme Mappings** | `color.surface.default` -> #FFFFFF; `color.surface.subtle` -> #F1F5F9; `color.surface.raised` -> #FFFFFF; `color.text.primary` -> #0F172B |
| 21 | **Dark Theme Mappings** | `color.surface.default` -> #0F172B; `color.surface.subtle` -> #1D293D; `color.surface.raised` -> #1D293D; `color.text.primary` -> #F8FAFC |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-005`, `A11Y-009`, `A11Y-010`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | `text.secondary` enforced on subtle nav/tab tracks (`6.92:1` Light); active indicator `>= 5.13:1` (`SC 1.4.11`) |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/03-navigation/EVRA-COMP-061-menu.md) (`EVRA-DOC-455`, `v0.3.0`; subcomponents: `None` *(no frozen M2.2.5 standalone entry in `EVRA-DOC-370`)* — internal declarative sub-parts: `Menu.Trigger` (`MenuTrigger`), `Menu.Content` (`MenuContent`), `Menu.Item` (`MenuItem`), `Menu.CheckboxItem` (`MenuCheckboxItem`), `Menu.RadioGroup` (`MenuRadioGroup`), `Menu.Separator` (`MenuSeparator`)) |
| 27 | **Unresolved Issues** | Exact scalar floats for `opacity.disabled` (`~0.50`) and `opacity.scrim` (`0.50` L / `0.70` D) require schema emission constant lock in M05.9; Numeric `zIndex` strata integers deferred to M05.9 CSS scale lock (`EVRA-DOC-590` Sec. 6) |
| 28 | **Mapping Validation Status** | `VALIDATED_WITH_CARRIED_SCALE_NOTES` |

## <a id="evra-comp-062"></a>`EVRA-COMP-062` — `ContextMenu`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-062` |
| 2 | **Component Name** | `ContextMenu` |
| 3 | **Domain** | `03-navigation` |
| 4 | **Category** | `CAT-017` — Menus & Pagination |
| 5 | **Architecture Classification (`ADR-003`)** | `HEADLESS_AND_STYLED` |
| 6 | **Platform Coverage (`DOC-151`)** | `WEB_PRIMARY_NATIVE_ADAPTED` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 42`)** | `body.sm`, `border.width.default`, `border.width.hairline`, `border.width.strong`, `color.border.brand`, `color.border.default`, `color.border.subtle`, `color.focus.ring`, `color.selection.background`, `color.selection.backgroundStrong`, `color.selection.foreground`, `color.selection.foregroundStrong`, `color.status.danger.foreground`, `color.surface.default`, `color.surface.overlay`, `color.surface.raised`, `color.surface.subtle`, `color.text.brand`, `color.text.disabled`, `color.text.link`, `color.text.primary`, `color.text.secondary`, `elevation.3`, `focusRingWidth`, `icon.size.md`, `icon.size.sm`, `label.md`, `label.sm`, `motion.duration.fast`, `motion.duration.normal`, `motion.easing.standard`, `nav.indicator.thickness`, `opacity.disabled`, `radius.full`, `radius.md`, `radius.sm`, `space.1`, `space.2`, `space.3`, `space.4`, `zIndex.dropdown`, `zIndex.popover` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | `color.surface.default`, `color.surface.subtle`, `color.surface.raised`, `color.text.primary`, `color.text.secondary`, `color.text.brand`, `color.text.link`, `color.text.disabled`, `color.border.subtle`, `color.border.default`, `color.border.brand`, `color.selection.background`, `color.selection.foreground`, `color.selection.backgroundStrong`, `color.selection.foregroundStrong`, `color.focus.ring`, `color.surface.overlay`, `color.status.danger.foreground` |
| 10 | **Typography Token Mappings** | `label.md`, `label.sm`, `body.sm` |
| 11 | **Spacing Token Mappings** | `space.1`, `space.2`, `space.3`, `space.4` |
| 12 | **Sizing Token Mappings** | `icon.size.sm`, `icon.size.md`, `nav.indicator.thickness`, `focusRingWidth` |
| 13 | **Radius Mappings** | `radius.sm`, `radius.md`, `radius.full` |
| 14 | **Border Mappings** | `border.width.hairline`, `border.width.default`, `border.width.strong` |
| 15 | **Elevation & Z-Index Mappings** | `elevation.3`, `zIndex.dropdown`, `zIndex.popover` |
| 16 | **Motion Token Mappings** | `motion.duration.fast`, `motion.duration.normal`, `motion.easing.standard`, `opacity.disabled` |
| 17 | **Interactive State Mappings** | **Disabled**: `color.surface.disabled` + `color.text.disabled` + `color.border.disabled` + `opacity.disabled` (WCAG 1.4.3 inactive UI exemption); **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | Context/prop driven (`EVRA-COMP` Sec. 16.4) |
| 19 | **Size-Specific Mappings** | Parent/content sized |
| 20 | **Light Theme Mappings** | `color.surface.default` -> #FFFFFF; `color.surface.subtle` -> #F1F5F9; `color.surface.raised` -> #FFFFFF; `color.text.primary` -> #0F172B |
| 21 | **Dark Theme Mappings** | `color.surface.default` -> #0F172B; `color.surface.subtle` -> #1D293D; `color.surface.raised` -> #1D293D; `color.text.primary` -> #F8FAFC |
| 22 | **Web-Specific Mappings** | Web-primary CSS Modules (`@layer evra`, CSS custom properties, `@media(hover:hover)`) |
| 23 | **React Native-Specific Mappings** | Mobile-adapted RN `StyleSheet.create` + `ThemeSchema` typed objects; strips Web hover/table-hover/scrollbars; adapts touch `hitSlop` & compact viewport layout |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-005`, `A11Y-009`, `A11Y-010`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | `text.secondary` enforced on subtle nav/tab tracks (`6.92:1` Light); active indicator `>= 5.13:1` (`SC 1.4.11`) |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/03-navigation/EVRA-COMP-062-context-menu.md) (`EVRA-DOC-456`, `v0.3.0`; subcomponents: `None` *(no frozen M2.2.5 standalone entry in `EVRA-DOC-370`)* — internal declarative sub-parts: `ContextMenu.Trigger` (`ContextMenuTrigger`), `ContextMenu.Content` (`ContextMenuContent`)) |
| 27 | **Unresolved Issues** | Exact scalar floats for `opacity.disabled` (`~0.50`) and `opacity.scrim` (`0.50` L / `0.70` D) require schema emission constant lock in M05.9; Numeric `zIndex` strata integers deferred to M05.9 CSS scale lock (`EVRA-DOC-590` Sec. 6) |
| 28 | **Mapping Validation Status** | `VALIDATED_WITH_CARRIED_SCALE_NOTES` |

## <a id="evra-comp-063"></a>`EVRA-COMP-063` — `Pagination`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-063` |
| 2 | **Component Name** | `Pagination` |
| 3 | **Domain** | `03-navigation` |
| 4 | **Category** | `CAT-017` — Menus & Pagination |
| 5 | **Architecture Classification (`ADR-003`)** | `HEADLESS_AND_STYLED` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 37`)** | `body.sm`, `border.width.default`, `border.width.hairline`, `border.width.strong`, `color.border.brand`, `color.border.default`, `color.border.subtle`, `color.focus.ring`, `color.selection.background`, `color.selection.backgroundStrong`, `color.selection.foreground`, `color.selection.foregroundStrong`, `color.surface.default`, `color.surface.raised`, `color.surface.subtle`, `color.text.brand`, `color.text.disabled`, `color.text.link`, `color.text.primary`, `color.text.secondary`, `focusRingWidth`, `icon.size.md`, `icon.size.sm`, `label.md`, `label.sm`, `motion.duration.fast`, `motion.duration.normal`, `motion.easing.standard`, `nav.indicator.thickness`, `opacity.disabled`, `radius.full`, `radius.md`, `radius.sm`, `space.1`, `space.2`, `space.3`, `space.4` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | `color.surface.default`, `color.surface.subtle`, `color.surface.raised`, `color.text.primary`, `color.text.secondary`, `color.text.brand`, `color.text.link`, `color.text.disabled`, `color.border.subtle`, `color.border.default`, `color.border.brand`, `color.selection.background`, `color.selection.foreground`, `color.selection.backgroundStrong`, `color.selection.foregroundStrong`, `color.focus.ring` |
| 10 | **Typography Token Mappings** | `label.md`, `label.sm`, `body.sm` |
| 11 | **Spacing Token Mappings** | `space.1`, `space.2`, `space.3`, `space.4` |
| 12 | **Sizing Token Mappings** | `icon.size.sm`, `icon.size.md`, `nav.indicator.thickness`, `focusRingWidth` |
| 13 | **Radius Mappings** | `radius.sm`, `radius.md`, `radius.full` |
| 14 | **Border Mappings** | `border.width.hairline`, `border.width.default`, `border.width.strong` |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | `motion.duration.fast`, `motion.duration.normal`, `motion.easing.standard`, `opacity.disabled` |
| 17 | **Interactive State Mappings** | **Disabled**: `color.surface.disabled` + `color.text.disabled` + `color.border.disabled` + `opacity.disabled` (WCAG 1.4.3 inactive UI exemption); **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | Context/prop driven (`EVRA-COMP` Sec. 16.4) |
| 19 | **Size-Specific Mappings** | Parent/content sized |
| 20 | **Light Theme Mappings** | `color.surface.default` -> #FFFFFF; `color.surface.subtle` -> #F1F5F9; `color.surface.raised` -> #FFFFFF; `color.text.primary` -> #0F172B |
| 21 | **Dark Theme Mappings** | `color.surface.default` -> #0F172B; `color.surface.subtle` -> #1D293D; `color.surface.raised` -> #1D293D; `color.text.primary` -> #F8FAFC |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-005`, `A11Y-009`, `A11Y-010`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | `text.secondary` enforced on subtle nav/tab tracks (`6.92:1` Light); active indicator `>= 5.13:1` (`SC 1.4.11`) |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/03-navigation/EVRA-COMP-063-pagination.md) (`EVRA-DOC-457`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | Exact scalar floats for `opacity.disabled` (`~0.50`) and `opacity.scrim` (`0.50` L / `0.70` D) require schema emission constant lock in M05.9 |
| 28 | **Mapping Validation Status** | `VALIDATED_WITH_CARRIED_SCALE_NOTES` |

