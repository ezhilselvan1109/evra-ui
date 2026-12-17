# M05.6 Token Mapping — Domain 05 — Feedback (14 Components)

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-604` |
| **Title** | M05.6 Token Mapping — Domain 05 — Feedback (14 Components) |
| **Version** | `1.0.1` |
| **Status** | `APPROVED` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Design Systems Architect & Token Mapping Lead |
| **Reviewer** | `Ezhil` *(Maintainer Review Gate; authoritative approvals via `EVRA-DOC-597`)* |
| **Purpose** | Document complete 28-field Layer 1/2/3 token mappings, state behaviors, Light/Dark resolutions, Web/Native adaptations, and accessibility traceability for all 14 components in `05-feedback`. |
| **Scope** | EVRA-COMP-088 through EVRA-COMP-101 (`05-feedback`). |
| **Related Documents** | [00-COMPONENT-TOKEN-MAPPING-GOVERNANCE.md](./00-COMPONENT-TOKEN-MAPPING-GOVERNANCE.md), [01-MASTER-155-COMPONENT-TOKEN-MAPPING-MATRIX.md](./01-MASTER-155-COMPONENT-TOKEN-MAPPING-MATRIX.md) |

## Change History

| Version | Date | Author | Summary of Change | Approval Status |
|---|---|---|---|---|
| `1.0.0` | `2026-12-17` | Principal Design Systems Architect | Authored M05.6 component token mapping deliverable atop `EVRA-DOC-597` (`db12c9f`). | `IN_REVIEW` |
| `1.0.1` | `2026-12-17` | Documentation Governance Engineer *(Maintainer Authority: Ezhil)* | Promoted `IN_REVIEW` -> `APPROVED` under `DEC-P5-M058-001` (`ACCEPT_M05_8_CLOSURE`, [`EVRA-DOC-625`](../16-PHASE-05-MAINTAINER-FINAL-DECISION-RECORD.md)); technical content, carried scalar notes, technical risks, and `NOT_TESTED` runtime gates preserved. | `APPROVED` |

---
## <a id="evra-comp-088"></a>`EVRA-COMP-088` — `Alert`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-088` |
| 2 | **Component Name** | `Alert` |
| 3 | **Domain** | `05-feedback` |
| 4 | **Category** | `CAT-024` — Alerts & Banners |
| 5 | **Architecture Classification (`ADR-003`)** | `STYLED_WITH_BASIC_BEHAVIOR` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 41`)** | `body.sm`, `border.width.default`, `caption`, `color.focus.ring`, `color.status.danger.background`, `color.status.danger.backgroundHover`, `color.status.danger.border`, `color.status.danger.foreground`, `color.status.danger.icon`, `color.status.info.background`, `color.status.info.backgroundHover`, `color.status.info.border`, `color.status.info.foreground`, `color.status.info.icon`, `color.status.success.background`, `color.status.success.backgroundHover`, `color.status.success.border`, `color.status.success.foreground`, `color.status.success.icon`, `color.status.warning.background`, `color.status.warning.backgroundHover`, `color.status.warning.border`, `color.status.warning.foreground`, `color.status.warning.icon`, `color.surface.default`, `color.surface.inverse`, `color.surface.raised`, `color.text.inverse`, `color.text.primary`, `color.text.secondary`, `elevation.0`, `elevation.1`, `focusRingWidth`, `icon.size.md`, `icon.size.sm`, `label.md`, `radius.lg`, `radius.md`, `space.2`, `space.3`, `space.4` |
| 8 | **Layer 3 Component Token Definitions** | `alert.background` (`--evra-alert-background` -> `color.status.info.background`); `alert.border` (`--evra-alert-border` -> `color.status.info.border`); `alert.icon` (`--evra-alert-icon` -> `color.status.info.icon`); `alert.foreground` (`--evra-alert-foreground` -> `color.status.info.foreground`) |
| 9 | **Color Token Mappings** | `color.surface.default`, `color.surface.raised`, `color.surface.inverse`, `color.text.primary`, `color.text.secondary`, `color.text.inverse`, `color.status.success.background`, `color.status.success.backgroundHover`, `color.status.success.foreground`, `color.status.success.border`, `color.status.success.icon`, `color.status.warning.background`, `color.status.warning.backgroundHover`, `color.status.warning.foreground`, `color.status.warning.border`, `color.status.warning.icon`, `color.status.danger.background`, `color.status.danger.backgroundHover`, `color.status.danger.foreground`, `color.status.danger.border`, `color.status.danger.icon`, `color.status.info.background`, `color.status.info.backgroundHover`, `color.status.info.foreground`, `color.status.info.border`, `color.status.info.icon`, `color.focus.ring` |
| 10 | **Typography Token Mappings** | `label.md`, `body.sm`, `caption` |
| 11 | **Spacing Token Mappings** | `space.2`, `space.3`, `space.4` |
| 12 | **Sizing Token Mappings** | `icon.size.sm`, `icon.size.md`, `focusRingWidth` |
| 13 | **Radius Mappings** | `radius.md`, `radius.lg` |
| 14 | **Border Mappings** | `border.width.default` |
| 15 | **Elevation & Z-Index Mappings** | `elevation.0`, `elevation.1` |
| 16 | **Motion Token Mappings** | None (instantaneous) |
| 17 | **Interactive State Mappings** | **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | soft, outline, solid |
| 19 | **Size-Specific Mappings** | Parent/content sized |
| 20 | **Light Theme Mappings** | `color.surface.default` -> #FFFFFF; `color.surface.raised` -> #FFFFFF; `color.surface.inverse` -> #0F172B; `color.text.primary` -> #0F172B |
| 21 | **Dark Theme Mappings** | `color.surface.default` -> #0F172B; `color.surface.raised` -> #1D293D; `color.surface.inverse` -> #F1F5F9; `color.text.primary` -> #F8FAFC |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-005`, `A11Y-009`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Subtle status pairs `6.81:1`–`12.48:1`; status icons/borders `>= 4.36:1` |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/05-feedback/EVRA-COMP-088-alert.md) (`EVRA-DOC-482`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | None |
| 28 | **Mapping Validation Status** | `VALIDATED` |

## <a id="evra-comp-089"></a>`EVRA-COMP-089` — `Banner`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-089` |
| 2 | **Component Name** | `Banner` |
| 3 | **Domain** | `05-feedback` |
| 4 | **Category** | `CAT-024` — Alerts & Banners |
| 5 | **Architecture Classification (`ADR-003`)** | `STYLED_WITH_BASIC_BEHAVIOR` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 44`)** | `body.sm`, `border.width.default`, `caption`, `color.focus.ring`, `color.status.danger.background`, `color.status.danger.backgroundHover`, `color.status.danger.border`, `color.status.danger.foreground`, `color.status.danger.icon`, `color.status.info.background`, `color.status.info.backgroundHover`, `color.status.info.border`, `color.status.info.foreground`, `color.status.info.icon`, `color.status.success.background`, `color.status.success.backgroundHover`, `color.status.success.border`, `color.status.success.foreground`, `color.status.success.icon`, `color.status.warning.background`, `color.status.warning.backgroundHover`, `color.status.warning.border`, `color.status.warning.foreground`, `color.status.warning.icon`, `color.surface.default`, `color.surface.inverse`, `color.surface.raised`, `color.text.inverse`, `color.text.primary`, `color.text.secondary`, `elevation.0`, `elevation.1`, `focusRingWidth`, `icon.size.md`, `icon.size.sm`, `label.md`, `motion.duration.normal`, `motion.easing.accelerate`, `motion.easing.decelerate`, `radius.lg`, `radius.md`, `space.2`, `space.3`, `space.4` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | `color.surface.default`, `color.surface.raised`, `color.surface.inverse`, `color.text.primary`, `color.text.secondary`, `color.text.inverse`, `color.status.success.background`, `color.status.success.backgroundHover`, `color.status.success.foreground`, `color.status.success.border`, `color.status.success.icon`, `color.status.warning.background`, `color.status.warning.backgroundHover`, `color.status.warning.foreground`, `color.status.warning.border`, `color.status.warning.icon`, `color.status.danger.background`, `color.status.danger.backgroundHover`, `color.status.danger.foreground`, `color.status.danger.border`, `color.status.danger.icon`, `color.status.info.background`, `color.status.info.backgroundHover`, `color.status.info.foreground`, `color.status.info.border`, `color.status.info.icon`, `color.focus.ring` |
| 10 | **Typography Token Mappings** | `label.md`, `body.sm`, `caption` |
| 11 | **Spacing Token Mappings** | `space.2`, `space.3`, `space.4` |
| 12 | **Sizing Token Mappings** | `icon.size.sm`, `icon.size.md`, `focusRingWidth` |
| 13 | **Radius Mappings** | `radius.md`, `radius.lg` |
| 14 | **Border Mappings** | `border.width.default` |
| 15 | **Elevation & Z-Index Mappings** | `elevation.0`, `elevation.1` |
| 16 | **Motion Token Mappings** | `motion.duration.normal`, `motion.easing.decelerate`, `motion.easing.accelerate` |
| 17 | **Interactive State Mappings** | **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | Context/prop driven (`EVRA-COMP` Sec. 16.4) |
| 19 | **Size-Specific Mappings** | Parent/content sized |
| 20 | **Light Theme Mappings** | `color.surface.default` -> #FFFFFF; `color.surface.raised` -> #FFFFFF; `color.surface.inverse` -> #0F172B; `color.text.primary` -> #0F172B |
| 21 | **Dark Theme Mappings** | `color.surface.default` -> #0F172B; `color.surface.raised` -> #1D293D; `color.surface.inverse` -> #F1F5F9; `color.text.primary` -> #F8FAFC |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-005`, `A11Y-009`, `A11Y-010`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Subtle status pairs `6.81:1`–`12.48:1`; status icons/borders `>= 4.36:1` |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/05-feedback/EVRA-COMP-089-banner.md) (`EVRA-DOC-483`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | None |
| 28 | **Mapping Validation Status** | `VALIDATED` |

## <a id="evra-comp-090"></a>`EVRA-COMP-090` — `Toast`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-090` |
| 2 | **Component Name** | `Toast` |
| 3 | **Domain** | `05-feedback` |
| 4 | **Category** | `CAT-025` — Toasts & Notifications |
| 5 | **Architecture Classification (`ADR-003`)** | `HEADLESS_AND_STYLED` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 44`)** | `body.sm`, `border.width.default`, `caption`, `color.focus.ring`, `color.status.danger.background`, `color.status.danger.backgroundHover`, `color.status.danger.border`, `color.status.danger.foreground`, `color.status.danger.icon`, `color.status.info.background`, `color.status.info.backgroundHover`, `color.status.info.border`, `color.status.info.foreground`, `color.status.info.icon`, `color.status.success.background`, `color.status.success.backgroundHover`, `color.status.success.border`, `color.status.success.foreground`, `color.status.success.icon`, `color.status.warning.background`, `color.status.warning.backgroundHover`, `color.status.warning.border`, `color.status.warning.foreground`, `color.status.warning.icon`, `color.surface.default`, `color.surface.inverse`, `color.surface.raised`, `color.text.inverse`, `color.text.primary`, `color.text.secondary`, `elevation.5`, `focusRingWidth`, `icon.size.md`, `icon.size.sm`, `label.md`, `motion.duration.normal`, `motion.easing.accelerate`, `motion.easing.decelerate`, `radius.lg`, `radius.md`, `space.2`, `space.3`, `space.4`, `zIndex.toast` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | `color.surface.default`, `color.surface.raised`, `color.surface.inverse`, `color.text.primary`, `color.text.secondary`, `color.text.inverse`, `color.status.success.background`, `color.status.success.backgroundHover`, `color.status.success.foreground`, `color.status.success.border`, `color.status.success.icon`, `color.status.warning.background`, `color.status.warning.backgroundHover`, `color.status.warning.foreground`, `color.status.warning.border`, `color.status.warning.icon`, `color.status.danger.background`, `color.status.danger.backgroundHover`, `color.status.danger.foreground`, `color.status.danger.border`, `color.status.danger.icon`, `color.status.info.background`, `color.status.info.backgroundHover`, `color.status.info.foreground`, `color.status.info.border`, `color.status.info.icon`, `color.focus.ring` |
| 10 | **Typography Token Mappings** | `label.md`, `body.sm`, `caption` |
| 11 | **Spacing Token Mappings** | `space.2`, `space.3`, `space.4` |
| 12 | **Sizing Token Mappings** | `icon.size.sm`, `icon.size.md`, `focusRingWidth` |
| 13 | **Radius Mappings** | `radius.md`, `radius.lg` |
| 14 | **Border Mappings** | `border.width.default` |
| 15 | **Elevation & Z-Index Mappings** | `elevation.5`, `zIndex.toast` |
| 16 | **Motion Token Mappings** | `motion.duration.normal`, `motion.easing.decelerate`, `motion.easing.accelerate` |
| 17 | **Interactive State Mappings** | **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | Context/prop driven (`EVRA-COMP` Sec. 16.4) |
| 19 | **Size-Specific Mappings** | Parent/content sized |
| 20 | **Light Theme Mappings** | `color.surface.default` -> #FFFFFF; `color.surface.raised` -> #FFFFFF; `color.surface.inverse` -> #0F172B; `color.text.primary` -> #0F172B |
| 21 | **Dark Theme Mappings** | `color.surface.default` -> #0F172B; `color.surface.raised` -> #1D293D; `color.surface.inverse` -> #F1F5F9; `color.text.primary` -> #F8FAFC |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-005`, `A11Y-009`, `A11Y-010`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Subtle status pairs `6.81:1`–`12.48:1`; status icons/borders `>= 4.36:1` |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/05-feedback/EVRA-COMP-090-toast.md) (`EVRA-DOC-484`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | None |
| 28 | **Mapping Validation Status** | `VALIDATED` |

## <a id="evra-comp-091"></a>`EVRA-COMP-091` — `ToastProvider`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-091` |
| 2 | **Component Name** | `ToastProvider` |
| 3 | **Domain** | `05-feedback` |
| 4 | **Category** | `CAT-025` — Toasts & Notifications |
| 5 | **Architecture Classification (`ADR-003`)** | `HEADLESS_AND_STYLED` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 5`)** | `motion.duration.normal`, `motion.easing.decelerate`, `space.3`, `space.4`, `zIndex.toast` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | None (`0` painted colors) |
| 10 | **Typography Token Mappings** | None (`0` rendered text styles owned directly) |
| 11 | **Spacing Token Mappings** | `space.3`, `space.4` |
| 12 | **Sizing Token Mappings** | None |
| 13 | **Radius Mappings** | None |
| 14 | **Border Mappings** | None |
| 15 | **Elevation & Z-Index Mappings** | `zIndex.toast` |
| 16 | **Motion Token Mappings** | `motion.duration.normal`, `motion.easing.decelerate` |
| 17 | **Interactive State Mappings** | **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | Screen viewport region owning stacked `Toast` (`EVRA-COMP-090`) and `ToastProvider.ToastViewport` |
| 19 | **Size-Specific Mappings** | Parent/content sized |
| 20 | **Light Theme Mappings** | Uses approved Light semantic roles (`EVRA-DOC-588`) |
| 21 | **Dark Theme Mappings** | Uses approved Dark semantic roles (`EVRA-DOC-588`) |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-009`, `A11Y-010`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Viewport container transparent; contrast inherited cleanly from mounted `Toast` children |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/05-feedback/EVRA-COMP-091-toast-provider.md) (`EVRA-DOC-485`, `v0.3.0`; subcomponents: `ToastProvider.ToastViewport` (`ToastProviderToastViewport`)) |
| 27 | **Unresolved Issues** | None |
| 28 | **Mapping Validation Status** | `VALIDATED` |

## <a id="evra-comp-092"></a>`EVRA-COMP-092` — `Spinner`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-092` |
| 2 | **Component Name** | `Spinner` |
| 3 | **Domain** | `05-feedback` |
| 4 | **Category** | `CAT-026` — Progress & Loading |
| 5 | **Architecture Classification (`ADR-003`)** | `STYLED_WITH_BASIC_BEHAVIOR` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 19`)** | `color.action.primary.background`, `color.status.danger.border`, `color.status.success.border`, `color.status.warning.border`, `color.surface.subtle`, `color.text.primary`, `color.text.secondary`, `icon.size.lg`, `icon.size.md`, `icon.size.sm`, `icon.size.xl`, `icon.size.xs`, `motion.duration.instant`, `motion.duration.slow`, `motion.easing.standard`, `radius.full`, `radius.md`, `space.2`, `space.4` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | `color.action.primary.background`, `color.surface.subtle`, `color.text.secondary`, `color.text.primary`, `color.status.success.border`, `color.status.warning.border`, `color.status.danger.border` |
| 10 | **Typography Token Mappings** | None (`0` rendered text styles owned directly) |
| 11 | **Spacing Token Mappings** | `space.2`, `space.4` |
| 12 | **Sizing Token Mappings** | `icon.size.xs`, `icon.size.sm`, `icon.size.md`, `icon.size.lg`, `icon.size.xl` |
| 13 | **Radius Mappings** | `radius.full`, `radius.md` |
| 14 | **Border Mappings** | None |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | `motion.duration.slow`, `motion.duration.instant`, `motion.easing.standard` |
| 17 | **Interactive State Mappings** | **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | Context/prop driven (`EVRA-COMP` Sec. 16.4) |
| 19 | **Size-Specific Mappings** | xs, sm, md, lg, xl |
| 20 | **Light Theme Mappings** | `color.action.primary.background` -> #7F22FE; `color.surface.subtle` -> #F1F5F9; `color.text.secondary` -> #45556C; `color.text.primary` -> #0F172B |
| 21 | **Dark Theme Mappings** | `color.action.primary.background` -> #A684FF; `color.surface.subtle` -> #1D293D; `color.text.secondary` -> #CAD5E2; `color.text.primary` -> #F8FAFC |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-009`, `A11Y-010`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Text `>= 4.5:1` (`SC 1.4.3`); interactive boundaries & focus rings `>= 3.0:1` (`SC 1.4.11` / `SC 2.4.11`); disabled exempt |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/05-feedback/EVRA-COMP-092-spinner.md) (`EVRA-DOC-486`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | None |
| 28 | **Mapping Validation Status** | `VALIDATED` |

## <a id="evra-comp-093"></a>`EVRA-COMP-093` — `Progress`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-093` |
| 2 | **Component Name** | `Progress` |
| 3 | **Domain** | `05-feedback` |
| 4 | **Category** | `CAT-026` — Progress & Loading |
| 5 | **Architecture Classification (`ADR-003`)** | `STYLED_WITH_BASIC_BEHAVIOR` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 19`)** | `color.action.primary.background`, `color.status.danger.border`, `color.status.success.border`, `color.status.warning.border`, `color.surface.subtle`, `color.text.primary`, `color.text.secondary`, `icon.size.lg`, `icon.size.md`, `icon.size.sm`, `icon.size.xl`, `icon.size.xs`, `motion.duration.instant`, `motion.duration.slow`, `motion.easing.standard`, `radius.full`, `radius.md`, `space.2`, `space.4` |
| 8 | **Layer 3 Component Token Definitions** | `progress.track` (`--evra-progress-track` -> `color.surface.subtle`); `progress.indicator` (`--evra-progress-indicator` -> `color.action.primary.background`) |
| 9 | **Color Token Mappings** | `color.action.primary.background`, `color.surface.subtle`, `color.text.secondary`, `color.text.primary`, `color.status.success.border`, `color.status.warning.border`, `color.status.danger.border` |
| 10 | **Typography Token Mappings** | None (`0` rendered text styles owned directly) |
| 11 | **Spacing Token Mappings** | `space.2`, `space.4` |
| 12 | **Sizing Token Mappings** | `icon.size.xs`, `icon.size.sm`, `icon.size.md`, `icon.size.lg`, `icon.size.xl` |
| 13 | **Radius Mappings** | `radius.full`, `radius.md` |
| 14 | **Border Mappings** | None |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | `motion.duration.slow`, `motion.duration.instant`, `motion.easing.standard` |
| 17 | **Interactive State Mappings** | **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | linear, circular |
| 19 | **Size-Specific Mappings** | sm, md, lg |
| 20 | **Light Theme Mappings** | `color.action.primary.background` -> #7F22FE; `color.surface.subtle` -> #F1F5F9; `color.text.secondary` -> #45556C; `color.text.primary` -> #0F172B |
| 21 | **Dark Theme Mappings** | `color.action.primary.background` -> #A684FF; `color.surface.subtle` -> #1D293D; `color.text.secondary` -> #CAD5E2; `color.text.primary` -> #F8FAFC |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-009`, `A11Y-010`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Text `>= 4.5:1` (`SC 1.4.3`); interactive boundaries & focus rings `>= 3.0:1` (`SC 1.4.11` / `SC 2.4.11`); disabled exempt |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/05-feedback/EVRA-COMP-093-progress.md) (`EVRA-DOC-487`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | None |
| 28 | **Mapping Validation Status** | `VALIDATED` |

## <a id="evra-comp-094"></a>`EVRA-COMP-094` — `Skeleton`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-094` |
| 2 | **Component Name** | `Skeleton` |
| 3 | **Domain** | `05-feedback` |
| 4 | **Category** | `CAT-026` — Progress & Loading |
| 5 | **Architecture Classification (`ADR-003`)** | `STYLED_ONLY` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 14`)** | `color.surface.raised`, `color.surface.subtle`, `icon.size.lg`, `icon.size.md`, `icon.size.sm`, `icon.size.xl`, `icon.size.xs`, `motion.duration.instant`, `motion.duration.slower`, `motion.easing.standard`, `radius.full`, `radius.md`, `space.2`, `space.4` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | `color.surface.subtle`, `color.surface.raised` |
| 10 | **Typography Token Mappings** | None (`0` rendered text styles owned directly) |
| 11 | **Spacing Token Mappings** | `space.2`, `space.4` |
| 12 | **Sizing Token Mappings** | `icon.size.xs`, `icon.size.sm`, `icon.size.md`, `icon.size.lg`, `icon.size.xl` |
| 13 | **Radius Mappings** | `radius.full`, `radius.md` |
| 14 | **Border Mappings** | None |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | `motion.duration.slower`, `motion.duration.instant`, `motion.easing.standard` |
| 17 | **Interactive State Mappings** | **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | text, circular, rectangular, rounded |
| 19 | **Size-Specific Mappings** | Parent/content sized |
| 20 | **Light Theme Mappings** | `color.surface.subtle` -> #F1F5F9; `color.surface.raised` -> #FFFFFF |
| 21 | **Dark Theme Mappings** | `color.surface.subtle` -> #1D293D; `color.surface.raised` -> #1D293D |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-009`, `A11Y-010`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Text `>= 4.5:1` (`SC 1.4.3`); interactive boundaries & focus rings `>= 3.0:1` (`SC 1.4.11` / `SC 2.4.11`); disabled exempt |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/05-feedback/EVRA-COMP-094-skeleton.md) (`EVRA-DOC-488`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | None |
| 28 | **Mapping Validation Status** | `VALIDATED` |

## <a id="evra-comp-095"></a>`EVRA-COMP-095` — `LoadingOverlay`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-095` |
| 2 | **Component Name** | `LoadingOverlay` |
| 3 | **Domain** | `05-feedback` |
| 4 | **Category** | `CAT-026` — Progress & Loading |
| 5 | **Architecture Classification (`ADR-003`)** | `STYLED_WITH_BASIC_BEHAVIOR` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 19`)** | `color.action.primary.background`, `color.overlay.scrimBase`, `color.surface.overlay`, `color.surface.subtle`, `color.text.primary`, `color.text.secondary`, `elevation.3`, `icon.size.lg`, `icon.size.md`, `icon.size.sm`, `icon.size.xl`, `icon.size.xs`, `motion.duration.fast`, `opacity.scrim`, `radius.full`, `radius.md`, `space.2`, `space.4`, `zIndex.overlay` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | `color.action.primary.background`, `color.surface.subtle`, `color.text.secondary`, `color.text.primary`, `color.overlay.scrimBase`, `color.surface.overlay` |
| 10 | **Typography Token Mappings** | None (`0` rendered text styles owned directly) |
| 11 | **Spacing Token Mappings** | `space.2`, `space.4` |
| 12 | **Sizing Token Mappings** | `icon.size.xs`, `icon.size.sm`, `icon.size.md`, `icon.size.lg`, `icon.size.xl` |
| 13 | **Radius Mappings** | `radius.full`, `radius.md` |
| 14 | **Border Mappings** | None |
| 15 | **Elevation & Z-Index Mappings** | `elevation.3`, `zIndex.overlay` |
| 16 | **Motion Token Mappings** | `opacity.scrim`, `motion.duration.fast` |
| 17 | **Interactive State Mappings** | **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | Context/prop driven (`EVRA-COMP` Sec. 16.4) |
| 19 | **Size-Specific Mappings** | Parent/content sized |
| 20 | **Light Theme Mappings** | `color.action.primary.background` -> #7F22FE; `color.surface.subtle` -> #F1F5F9; `color.text.secondary` -> #45556C; `color.text.primary` -> #0F172B |
| 21 | **Dark Theme Mappings** | `color.action.primary.background` -> #A684FF; `color.surface.subtle` -> #1D293D; `color.text.secondary` -> #CAD5E2; `color.text.primary` -> #F8FAFC |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-009`, `A11Y-010`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Text `>= 4.5:1` (`SC 1.4.3`); interactive boundaries & focus rings `>= 3.0:1` (`SC 1.4.11` / `SC 2.4.11`); disabled exempt |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/05-feedback/EVRA-COMP-095-loading-overlay.md) (`EVRA-DOC-489`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | Exact scalar floats for `opacity.disabled` (`~0.50`) and `opacity.scrim` (`0.50` L / `0.70` D) require schema emission constant lock in M05.9 |
| 28 | **Mapping Validation Status** | `VALIDATED_WITH_CARRIED_SCALE_NOTES` |

## <a id="evra-comp-096"></a>`EVRA-COMP-096` — `Dialog`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-096` |
| 2 | **Component Name** | `Dialog` |
| 3 | **Domain** | `05-feedback` |
| 4 | **Category** | `CAT-027` — Dialogs & Modals |
| 5 | **Architecture Classification (`ADR-003`)** | `HEADLESS_AND_STYLED` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 27`)** | `body.md`, `body.sm`, `border.width.hairline`, `color.border.subtle`, `color.focus.ring`, `color.overlay.scrimBase`, `color.surface.overlay`, `color.text.primary`, `color.text.secondary`, `dialog.maxWidth.full`, `dialog.maxWidth.lg`, `dialog.maxWidth.md`, `dialog.maxWidth.sm`, `dialog.maxWidth.xl`, `dialog.maxWidth.xs`, `elevation.4`, `focusRingWidth`, `heading.sm`, `motion.duration.normal`, `motion.easing.accelerate`, `motion.easing.decelerate`, `opacity.scrim`, `radius.xl`, `space.4`, `space.6`, `zIndex.modal`, `zIndex.overlay` |
| 8 | **Layer 3 Component Token Definitions** | `dialog.background` (`--evra-dialog-background` -> `color.surface.overlay`); `dialog.scrim` (`--evra-dialog-scrim` -> `color.overlay.scrimBase`) |
| 9 | **Color Token Mappings** | `color.surface.overlay`, `color.overlay.scrimBase`, `color.text.primary`, `color.text.secondary`, `color.border.subtle`, `color.focus.ring` |
| 10 | **Typography Token Mappings** | `heading.sm`, `body.md`, `body.sm` |
| 11 | **Spacing Token Mappings** | `space.4`, `space.6` |
| 12 | **Sizing Token Mappings** | `dialog.maxWidth.xs`, `dialog.maxWidth.sm`, `dialog.maxWidth.md`, `dialog.maxWidth.lg`, `dialog.maxWidth.xl`, `dialog.maxWidth.full`, `focusRingWidth` |
| 13 | **Radius Mappings** | `radius.xl` |
| 14 | **Border Mappings** | `border.width.hairline` |
| 15 | **Elevation & Z-Index Mappings** | `elevation.4`, `zIndex.modal`, `zIndex.overlay` |
| 16 | **Motion Token Mappings** | `motion.duration.normal`, `motion.easing.decelerate`, `motion.easing.accelerate`, `opacity.scrim` |
| 17 | **Interactive State Mappings** | **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | Context/prop driven (`EVRA-COMP` Sec. 16.4) |
| 19 | **Size-Specific Mappings** | xs, sm, md, lg, xl, full |
| 20 | **Light Theme Mappings** | `color.surface.overlay` -> #FFFFFF; `color.overlay.scrimBase` -> #020618; `color.text.primary` -> #0F172B; `color.text.secondary` -> #45556C |
| 21 | **Dark Theme Mappings** | `color.surface.overlay` -> #1D293D; `color.overlay.scrimBase` -> #000000; `color.text.primary` -> #F8FAFC; `color.text.secondary` -> #CAD5E2 |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-005`, `A11Y-009`, `A11Y-010`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Text `>= 4.5:1` (`SC 1.4.3`); interactive boundaries & focus rings `>= 3.0:1` (`SC 1.4.11` / `SC 2.4.11`); disabled exempt |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/05-feedback/EVRA-COMP-096-dialog.md) (`EVRA-DOC-490`, `v0.3.0`; subcomponents: `None` *(no frozen M2.2.5 standalone entry in `EVRA-DOC-370`)* — internal declarative sub-parts: `Dialog.Trigger` (`DialogTrigger`), `Dialog.Content` (`DialogContent`), `Dialog.Header` (`DialogHeader`), `Dialog.Title` (`DialogTitle`), `Dialog.Description` (`DialogDescription`), `Dialog.Body` (`DialogBody`), `Dialog.Footer` (`DialogFooter`), `Dialog.Close` (`DialogClose`)) |
| 27 | **Unresolved Issues** | Exact scalar floats for `opacity.disabled` (`~0.50`) and `opacity.scrim` (`0.50` L / `0.70` D) require schema emission constant lock in M05.9 |
| 28 | **Mapping Validation Status** | `VALIDATED_WITH_CARRIED_SCALE_NOTES` |

## <a id="evra-comp-097"></a>`EVRA-COMP-097` — `AlertDialog`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-097` |
| 2 | **Component Name** | `AlertDialog` |
| 3 | **Domain** | `05-feedback` |
| 4 | **Category** | `CAT-027` — Dialogs & Modals |
| 5 | **Architecture Classification (`ADR-003`)** | `HEADLESS_AND_STYLED` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 30`)** | `body.md`, `body.sm`, `border.width.hairline`, `color.border.subtle`, `color.focus.ring`, `color.overlay.scrimBase`, `color.status.danger.backgroundSolid`, `color.status.danger.foregroundSolid`, `color.status.warning.icon`, `color.surface.overlay`, `color.text.primary`, `color.text.secondary`, `dialog.maxWidth.full`, `dialog.maxWidth.lg`, `dialog.maxWidth.md`, `dialog.maxWidth.sm`, `dialog.maxWidth.xl`, `dialog.maxWidth.xs`, `elevation.4`, `focusRingWidth`, `heading.sm`, `motion.duration.normal`, `motion.easing.accelerate`, `motion.easing.decelerate`, `opacity.scrim`, `radius.xl`, `space.4`, `space.6`, `zIndex.modal`, `zIndex.overlay` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | `color.surface.overlay`, `color.overlay.scrimBase`, `color.text.primary`, `color.text.secondary`, `color.border.subtle`, `color.focus.ring`, `color.status.danger.backgroundSolid`, `color.status.danger.foregroundSolid`, `color.status.warning.icon` |
| 10 | **Typography Token Mappings** | `heading.sm`, `body.md`, `body.sm` |
| 11 | **Spacing Token Mappings** | `space.4`, `space.6` |
| 12 | **Sizing Token Mappings** | `dialog.maxWidth.xs`, `dialog.maxWidth.sm`, `dialog.maxWidth.md`, `dialog.maxWidth.lg`, `dialog.maxWidth.xl`, `dialog.maxWidth.full`, `focusRingWidth` |
| 13 | **Radius Mappings** | `radius.xl` |
| 14 | **Border Mappings** | `border.width.hairline` |
| 15 | **Elevation & Z-Index Mappings** | `elevation.4`, `zIndex.modal`, `zIndex.overlay` |
| 16 | **Motion Token Mappings** | `motion.duration.normal`, `motion.easing.decelerate`, `motion.easing.accelerate`, `opacity.scrim` |
| 17 | **Interactive State Mappings** | **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | Context/prop driven (`EVRA-COMP` Sec. 16.4) |
| 19 | **Size-Specific Mappings** | Parent/content sized |
| 20 | **Light Theme Mappings** | `color.surface.overlay` -> #FFFFFF; `color.overlay.scrimBase` -> #020618; `color.text.primary` -> #0F172B; `color.text.secondary` -> #45556C |
| 21 | **Dark Theme Mappings** | `color.surface.overlay` -> #1D293D; `color.overlay.scrimBase` -> #000000; `color.text.primary` -> #F8FAFC; `color.text.secondary` -> #CAD5E2 |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-005`, `A11Y-009`, `A11Y-010`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Text `>= 4.5:1` (`SC 1.4.3`); interactive boundaries & focus rings `>= 3.0:1` (`SC 1.4.11` / `SC 2.4.11`); disabled exempt |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/05-feedback/EVRA-COMP-097-alert-dialog.md) (`EVRA-DOC-491`, `v0.3.0`; subcomponents: `None` *(no frozen M2.2.5 standalone entry in `EVRA-DOC-370`)* — internal declarative sub-parts: `AlertDialog.Trigger` (`AlertDialogTrigger`), `AlertDialog.Content` (`AlertDialogContent`), `AlertDialog.Title` (`AlertDialogTitle`), `AlertDialog.Description` (`AlertDialogDescription`), `AlertDialog.Cancel` (`AlertDialogCancel`), `AlertDialog.Action` (`AlertDialogAction`)) |
| 27 | **Unresolved Issues** | Exact scalar floats for `opacity.disabled` (`~0.50`) and `opacity.scrim` (`0.50` L / `0.70` D) require schema emission constant lock in M05.9 |
| 28 | **Mapping Validation Status** | `VALIDATED_WITH_CARRIED_SCALE_NOTES` |

## <a id="evra-comp-098"></a>`EVRA-COMP-098` — `Tooltip`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-098` |
| 2 | **Component Name** | `Tooltip` |
| 3 | **Domain** | `05-feedback` |
| 4 | **Category** | `CAT-028` — Tooltips & Popovers |
| 5 | **Architecture Classification (`ADR-003`)** | `HEADLESS_AND_STYLED` |
| 6 | **Platform Coverage (`DOC-151`)** | `WEB_PRIMARY_NATIVE_ADAPTED` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 13`)** | `border.width.hairline`, `caption`, `color.overlay.tooltipBackground`, `color.overlay.tooltipBorder`, `color.overlay.tooltipForeground`, `elevation.3`, `motion.duration.fast`, `motion.easing.decelerate`, `overlay.arrowSize`, `radius.sm`, `space.1`, `space.2`, `zIndex.tooltip` |
| 8 | **Layer 3 Component Token Definitions** | `tooltip.background` (`--evra-tooltip-background` -> `color.overlay.tooltipBackground`); `tooltip.foreground` (`--evra-tooltip-foreground` -> `color.overlay.tooltipForeground`); `tooltip.border` (`--evra-tooltip-border` -> `color.overlay.tooltipBorder`) |
| 9 | **Color Token Mappings** | `color.overlay.tooltipBackground`, `color.overlay.tooltipForeground`, `color.overlay.tooltipBorder` |
| 10 | **Typography Token Mappings** | `caption` |
| 11 | **Spacing Token Mappings** | `space.1`, `space.2` |
| 12 | **Sizing Token Mappings** | `overlay.arrowSize` |
| 13 | **Radius Mappings** | `radius.sm` |
| 14 | **Border Mappings** | `border.width.hairline` |
| 15 | **Elevation & Z-Index Mappings** | `elevation.3`, `zIndex.tooltip` |
| 16 | **Motion Token Mappings** | `motion.duration.fast`, `motion.easing.decelerate` |
| 17 | **Interactive State Mappings** | **Disabled**: `color.surface.disabled` + `color.text.disabled` + `color.border.disabled` + `opacity.disabled` (WCAG 1.4.3 inactive UI exemption); **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | Context/prop driven (`EVRA-COMP` Sec. 16.4) |
| 19 | **Size-Specific Mappings** | Parent/content sized |
| 20 | **Light Theme Mappings** | `color.overlay.tooltipBackground` -> #0F172B; `color.overlay.tooltipForeground` -> #FFFFFF; `color.overlay.tooltipBorder` -> #314158 |
| 21 | **Dark Theme Mappings** | `color.overlay.tooltipBackground` -> #F1F5F9; `color.overlay.tooltipForeground` -> #020618; `color.overlay.tooltipBorder` -> #CAD5E2 |
| 22 | **Web-Specific Mappings** | Web-primary CSS Modules (`@layer evra`, CSS custom properties, `@media(hover:hover)`) |
| 23 | **React Native-Specific Mappings** | Mobile-adapted RN `StyleSheet.create` + `ThemeSchema` typed objects; strips Web hover/table-hover/scrollbars; adapts touch `hitSlop` & compact viewport layout |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-009`, `A11Y-010`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Text `>= 4.5:1` (`SC 1.4.3`); interactive boundaries & focus rings `>= 3.0:1` (`SC 1.4.11` / `SC 2.4.11`); disabled exempt |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/05-feedback/EVRA-COMP-098-tooltip.md) (`EVRA-DOC-492`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | Numeric `zIndex` strata integers deferred to M05.9 CSS scale lock (`EVRA-DOC-590` Sec. 6) |
| 28 | **Mapping Validation Status** | `VALIDATED_WITH_CARRIED_SCALE_NOTES` |

## <a id="evra-comp-099"></a>`EVRA-COMP-099` — `Popover`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-099` |
| 2 | **Component Name** | `Popover` |
| 3 | **Domain** | `05-feedback` |
| 4 | **Category** | `CAT-028` — Tooltips & Popovers |
| 5 | **Architecture Classification (`ADR-003`)** | `HEADLESS_AND_STYLED` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 21`)** | `body.md`, `body.sm`, `border.width.hairline`, `color.border.subtle`, `color.focus.ring`, `color.overlay.scrimBase`, `color.surface.overlay`, `color.text.primary`, `color.text.secondary`, `elevation.3`, `focusRingWidth`, `heading.sm`, `motion.duration.normal`, `motion.easing.accelerate`, `motion.easing.decelerate`, `opacity.scrim`, `overlay.arrowSize`, `radius.lg`, `space.4`, `space.6`, `zIndex.popover` |
| 8 | **Layer 3 Component Token Definitions** | `popover.background` (`--evra-popover-background` -> `color.surface.overlay`); `popover.border` (`--evra-popover-border` -> `color.border.subtle`) |
| 9 | **Color Token Mappings** | `color.surface.overlay`, `color.overlay.scrimBase`, `color.text.primary`, `color.text.secondary`, `color.border.subtle`, `color.focus.ring` |
| 10 | **Typography Token Mappings** | `heading.sm`, `body.md`, `body.sm` |
| 11 | **Spacing Token Mappings** | `space.4`, `space.6` |
| 12 | **Sizing Token Mappings** | `overlay.arrowSize`, `focusRingWidth` |
| 13 | **Radius Mappings** | `radius.lg` |
| 14 | **Border Mappings** | `border.width.hairline` |
| 15 | **Elevation & Z-Index Mappings** | `elevation.3`, `zIndex.popover` |
| 16 | **Motion Token Mappings** | `motion.duration.normal`, `motion.easing.decelerate`, `motion.easing.accelerate`, `opacity.scrim` |
| 17 | **Interactive State Mappings** | **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | Context/prop driven (`EVRA-COMP` Sec. 16.4) |
| 19 | **Size-Specific Mappings** | Parent/content sized |
| 20 | **Light Theme Mappings** | `color.surface.overlay` -> #FFFFFF; `color.overlay.scrimBase` -> #020618; `color.text.primary` -> #0F172B; `color.text.secondary` -> #45556C |
| 21 | **Dark Theme Mappings** | `color.surface.overlay` -> #1D293D; `color.overlay.scrimBase` -> #000000; `color.text.primary` -> #F8FAFC; `color.text.secondary` -> #CAD5E2 |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-005`, `A11Y-009`, `A11Y-010`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Text `>= 4.5:1` (`SC 1.4.3`); interactive boundaries & focus rings `>= 3.0:1` (`SC 1.4.11` / `SC 2.4.11`); disabled exempt |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/05-feedback/EVRA-COMP-099-popover.md) (`EVRA-DOC-493`, `v0.3.0`; subcomponents: `None` *(no frozen M2.2.5 standalone entry in `EVRA-DOC-370`)* — internal declarative sub-parts: `Popover.Trigger` (`PopoverTrigger`), `Popover.Content` (`PopoverContent`)) |
| 27 | **Unresolved Issues** | Exact scalar floats for `opacity.disabled` (`~0.50`) and `opacity.scrim` (`0.50` L / `0.70` D) require schema emission constant lock in M05.9; Numeric `zIndex` strata integers deferred to M05.9 CSS scale lock (`EVRA-DOC-590` Sec. 6) |
| 28 | **Mapping Validation Status** | `VALIDATED_WITH_CARRIED_SCALE_NOTES` |

## <a id="evra-comp-100"></a>`EVRA-COMP-100` — `EmptyState`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-100` |
| 2 | **Component Name** | `EmptyState` |
| 3 | **Domain** | `05-feedback` |
| 4 | **Category** | `CAT-029` — Empty States & Error Fallbacks |
| 5 | **Architecture Classification (`ADR-003`)** | `STYLED_ONLY` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 15`)** | `body.md`, `color.action.primary.background`, `color.surface.subtle`, `color.text.primary`, `color.text.secondary`, `icon.size.lg`, `icon.size.md`, `icon.size.sm`, `icon.size.xl`, `icon.size.xs`, `label.sm`, `radius.full`, `radius.md`, `space.2`, `space.4` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | `color.action.primary.background`, `color.surface.subtle`, `color.text.secondary`, `color.text.primary` |
| 10 | **Typography Token Mappings** | `body.md`, `label.sm` |
| 11 | **Spacing Token Mappings** | `space.2`, `space.4` |
| 12 | **Sizing Token Mappings** | `icon.size.xs`, `icon.size.sm`, `icon.size.md`, `icon.size.lg`, `icon.size.xl` |
| 13 | **Radius Mappings** | `radius.full`, `radius.md` |
| 14 | **Border Mappings** | None |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | None (instantaneous) |
| 17 | **Interactive State Mappings** | **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | Context/prop driven (`EVRA-COMP` Sec. 16.4) |
| 19 | **Size-Specific Mappings** | sm, md, lg |
| 20 | **Light Theme Mappings** | `color.action.primary.background` -> #7F22FE; `color.surface.subtle` -> #F1F5F9; `color.text.secondary` -> #45556C; `color.text.primary` -> #0F172B |
| 21 | **Dark Theme Mappings** | `color.action.primary.background` -> #A684FF; `color.surface.subtle` -> #1D293D; `color.text.secondary` -> #CAD5E2; `color.text.primary` -> #F8FAFC |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-009`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Text `>= 4.5:1` (`SC 1.4.3`); interactive boundaries & focus rings `>= 3.0:1` (`SC 1.4.11` / `SC 2.4.11`); disabled exempt |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/05-feedback/EVRA-COMP-100-empty-state.md) (`EVRA-DOC-494`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | None |
| 28 | **Mapping Validation Status** | `VALIDATED` |

## <a id="evra-comp-101"></a>`EVRA-COMP-101` — `ErrorFallback`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-101` |
| 2 | **Component Name** | `ErrorFallback` |
| 3 | **Domain** | `05-feedback` |
| 4 | **Category** | `CAT-029` — Empty States & Error Fallbacks |
| 5 | **Architecture Classification (`ADR-003`)** | `STYLED_WITH_BASIC_BEHAVIOR` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 41`)** | `body.sm`, `border.width.default`, `caption`, `color.focus.ring`, `color.status.danger.background`, `color.status.danger.backgroundHover`, `color.status.danger.border`, `color.status.danger.foreground`, `color.status.danger.icon`, `color.status.info.background`, `color.status.info.backgroundHover`, `color.status.info.border`, `color.status.info.foreground`, `color.status.info.icon`, `color.status.success.background`, `color.status.success.backgroundHover`, `color.status.success.border`, `color.status.success.foreground`, `color.status.success.icon`, `color.status.warning.background`, `color.status.warning.backgroundHover`, `color.status.warning.border`, `color.status.warning.foreground`, `color.status.warning.icon`, `color.surface.default`, `color.surface.inverse`, `color.surface.raised`, `color.text.inverse`, `color.text.primary`, `color.text.secondary`, `elevation.0`, `elevation.1`, `focusRingWidth`, `icon.size.md`, `icon.size.sm`, `label.md`, `radius.lg`, `radius.md`, `space.2`, `space.3`, `space.4` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | `color.surface.default`, `color.surface.raised`, `color.surface.inverse`, `color.text.primary`, `color.text.secondary`, `color.text.inverse`, `color.status.success.background`, `color.status.success.backgroundHover`, `color.status.success.foreground`, `color.status.success.border`, `color.status.success.icon`, `color.status.warning.background`, `color.status.warning.backgroundHover`, `color.status.warning.foreground`, `color.status.warning.border`, `color.status.warning.icon`, `color.status.danger.background`, `color.status.danger.backgroundHover`, `color.status.danger.foreground`, `color.status.danger.border`, `color.status.danger.icon`, `color.status.info.background`, `color.status.info.backgroundHover`, `color.status.info.foreground`, `color.status.info.border`, `color.status.info.icon`, `color.focus.ring` |
| 10 | **Typography Token Mappings** | `label.md`, `body.sm`, `caption` |
| 11 | **Spacing Token Mappings** | `space.2`, `space.3`, `space.4` |
| 12 | **Sizing Token Mappings** | `icon.size.sm`, `icon.size.md`, `focusRingWidth` |
| 13 | **Radius Mappings** | `radius.md`, `radius.lg` |
| 14 | **Border Mappings** | `border.width.default` |
| 15 | **Elevation & Z-Index Mappings** | `elevation.0`, `elevation.1` |
| 16 | **Motion Token Mappings** | None (instantaneous) |
| 17 | **Interactive State Mappings** | **Error / Invalid**: `color.status.danger.border` (`4.77:1` L / `6.17:1` D) + `color.status.danger.foreground` / `icon`; **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | Context/prop driven (`EVRA-COMP` Sec. 16.4) |
| 19 | **Size-Specific Mappings** | Parent/content sized |
| 20 | **Light Theme Mappings** | `color.surface.default` -> #FFFFFF; `color.surface.raised` -> #FFFFFF; `color.surface.inverse` -> #0F172B; `color.text.primary` -> #0F172B |
| 21 | **Dark Theme Mappings** | `color.surface.default` -> #0F172B; `color.surface.raised` -> #1D293D; `color.surface.inverse` -> #F1F5F9; `color.text.primary` -> #F8FAFC |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-005`, `A11Y-009`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Subtle status pairs `6.81:1`–`12.48:1`; status icons/borders `>= 4.36:1` |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/05-feedback/EVRA-COMP-101-error-fallback.md) (`EVRA-DOC-495`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | None |
| 28 | **Mapping Validation Status** | `VALIDATED` |

