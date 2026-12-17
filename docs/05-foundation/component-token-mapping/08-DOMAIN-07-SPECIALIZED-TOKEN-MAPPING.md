# M05.6 Token Mapping — Domain 07 — Specialized (18 Components)

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-606` |
| **Title** | M05.6 Token Mapping — Domain 07 — Specialized (18 Components) |
| **Version** | `1.0.1` |
| **Status** | `APPROVED` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Design Systems Architect & Token Mapping Lead |
| **Reviewer** | `Ezhil` *(Maintainer Review Gate; authoritative approvals via `EVRA-DOC-597`)* |
| **Purpose** | Document complete 28-field Layer 1/2/3 token mappings, state behaviors, Light/Dark resolutions, Web/Native adaptations, and accessibility traceability for all 18 components in `07-specialized`. |
| **Scope** | EVRA-COMP-115 through EVRA-COMP-132 (`07-specialized`). |
| **Related Documents** | [00-COMPONENT-TOKEN-MAPPING-GOVERNANCE.md](./00-COMPONENT-TOKEN-MAPPING-GOVERNANCE.md), [01-MASTER-155-COMPONENT-TOKEN-MAPPING-MATRIX.md](./01-MASTER-155-COMPONENT-TOKEN-MAPPING-MATRIX.md) |

## Change History

| Version | Date | Author | Summary of Change | Approval Status |
|---|---|---|---|---|
| `1.0.0` | `2026-12-17` | Principal Design Systems Architect | Authored M05.6 component token mapping deliverable atop `EVRA-DOC-597` (`db12c9f`). | `IN_REVIEW` |
| `1.0.1` | `2026-12-17` | Documentation Governance Engineer *(Maintainer Authority: Ezhil)* | Promoted `IN_REVIEW` -> `APPROVED` under `DEC-P5-M058-001` (`ACCEPT_M05_8_CLOSURE`, [`EVRA-DOC-625`](../16-PHASE-05-MAINTAINER-FINAL-DECISION-RECORD.md)); technical content, carried scalar notes, technical risks, and `NOT_TESTED` runtime gates preserved. | `APPROVED` |

---
## <a id="evra-comp-115"></a>`EVRA-COMP-115` — `Calendar`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-115` |
| 2 | **Component Name** | `Calendar` |
| 3 | **Domain** | `07-specialized` |
| 4 | **Category** | `CAT-036` — Date and Time |
| 5 | **Architecture Classification (`ADR-003`)** | `HEADLESS_AND_STYLED` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 43`)** | `body.md`, `body.sm`, `border.width.default`, `border.width.hairline`, `caption`, `color.border.brand`, `color.border.default`, `color.border.subtle`, `color.focus.ring`, `color.selection.background`, `color.selection.backgroundStrong`, `color.selection.foreground`, `color.selection.foregroundStrong`, `color.surface.default`, `color.surface.disabled`, `color.surface.overlay`, `color.surface.subtle`, `color.text.brand`, `color.text.disabled`, `color.text.muted`, `color.text.primary`, `color.text.secondary`, `control.height.md`, `control.height.sm`, `elevation.2`, `focusRingWidth`, `heading.sm`, `icon.size.md`, `icon.size.sm`, `icon.size.xs`, `label.md`, `label.sm`, `motion.duration.fast`, `motion.duration.normal`, `motion.easing.standard`, `opacity.disabled`, `radius.lg`, `radius.md`, `radius.sm`, `space.1`, `space.2`, `space.3`, `space.4` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | `color.surface.default`, `color.surface.subtle`, `color.surface.overlay`, `color.surface.disabled`, `color.text.primary`, `color.text.secondary`, `color.text.muted`, `color.text.disabled`, `color.text.brand`, `color.border.subtle`, `color.border.default`, `color.border.brand`, `color.selection.background`, `color.selection.backgroundStrong`, `color.selection.foreground`, `color.selection.foregroundStrong`, `color.focus.ring` |
| 10 | **Typography Token Mappings** | `heading.sm`, `body.md`, `body.sm`, `label.md`, `label.sm`, `caption` |
| 11 | **Spacing Token Mappings** | `space.1`, `space.2`, `space.3`, `space.4` |
| 12 | **Sizing Token Mappings** | `control.height.sm`, `control.height.md`, `icon.size.xs`, `icon.size.sm`, `icon.size.md`, `focusRingWidth` |
| 13 | **Radius Mappings** | `radius.sm`, `radius.md`, `radius.lg` |
| 14 | **Border Mappings** | `border.width.hairline`, `border.width.default` |
| 15 | **Elevation & Z-Index Mappings** | `elevation.2` |
| 16 | **Motion Token Mappings** | `motion.duration.fast`, `motion.duration.normal`, `motion.easing.standard`, `opacity.disabled` |
| 17 | **Interactive State Mappings** | **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | Context/prop driven (`EVRA-COMP` Sec. 16.4) |
| 19 | **Size-Specific Mappings** | Parent/content sized |
| 20 | **Light Theme Mappings** | `color.surface.default` -> #FFFFFF; `color.surface.subtle` -> #F1F5F9; `color.surface.overlay` -> #FFFFFF; `color.surface.disabled` -> #F1F5F9 |
| 21 | **Dark Theme Mappings** | `color.surface.default` -> #0F172B; `color.surface.subtle` -> #1D293D; `color.surface.overlay` -> #1D293D; `color.surface.disabled` -> #1D293D |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-005`, `A11Y-009`, `A11Y-010`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Text `>= 4.5:1` (`SC 1.4.3`); interactive boundaries & focus rings `>= 3.0:1` (`SC 1.4.11` / `SC 2.4.11`); disabled exempt; `DES-PROP-010` enforced: Light `color.text.muted` (`4.35:1`) is prohibited atop `color.surface.subtle` (`#F1F5F9`); use `color.text.secondary` (`6.92:1`) on subtle fills |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/07-specialized/EVRA-COMP-115-calendar.md) (`EVRA-DOC-509`, `v0.3.0`; subcomponents: `Calendar.MonthYearGrid` (`CalendarMonthYearGrid`), `Calendar.CalendarHeaderControls` (`CalendarCalendarHeaderControls`)) |
| 27 | **Unresolved Issues** | Exact scalar floats for `opacity.disabled` (`~0.50`) and `opacity.scrim` (`0.50` L / `0.70` D) require schema emission constant lock in M05.9 |
| 28 | **Mapping Validation Status** | `VALIDATED_WITH_CARRIED_SCALE_NOTES` |

## <a id="evra-comp-116"></a>`EVRA-COMP-116` — `TimeClock`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-116` |
| 2 | **Component Name** | `TimeClock` |
| 3 | **Domain** | `07-specialized` |
| 4 | **Category** | `CAT-036` — Date and Time |
| 5 | **Architecture Classification (`ADR-003`)** | `HEADLESS_AND_STYLED` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 42`)** | `body.md`, `body.sm`, `border.width.default`, `border.width.hairline`, `caption`, `color.border.brand`, `color.border.default`, `color.border.subtle`, `color.focus.ring`, `color.selection.background`, `color.selection.backgroundStrong`, `color.selection.foreground`, `color.selection.foregroundStrong`, `color.surface.default`, `color.surface.disabled`, `color.surface.overlay`, `color.surface.subtle`, `color.text.brand`, `color.text.disabled`, `color.text.muted`, `color.text.primary`, `color.text.secondary`, `control.height.md`, `control.height.sm`, `focusRingWidth`, `heading.sm`, `icon.size.md`, `icon.size.sm`, `icon.size.xs`, `label.md`, `label.sm`, `motion.duration.fast`, `motion.duration.normal`, `motion.easing.standard`, `opacity.disabled`, `radius.lg`, `radius.md`, `radius.sm`, `space.1`, `space.2`, `space.3`, `space.4` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | `color.surface.default`, `color.surface.subtle`, `color.surface.overlay`, `color.surface.disabled`, `color.text.primary`, `color.text.secondary`, `color.text.muted`, `color.text.disabled`, `color.text.brand`, `color.border.subtle`, `color.border.default`, `color.border.brand`, `color.selection.background`, `color.selection.backgroundStrong`, `color.selection.foreground`, `color.selection.foregroundStrong`, `color.focus.ring` |
| 10 | **Typography Token Mappings** | `heading.sm`, `body.md`, `body.sm`, `label.md`, `label.sm`, `caption` |
| 11 | **Spacing Token Mappings** | `space.1`, `space.2`, `space.3`, `space.4` |
| 12 | **Sizing Token Mappings** | `control.height.sm`, `control.height.md`, `icon.size.xs`, `icon.size.sm`, `icon.size.md`, `focusRingWidth` |
| 13 | **Radius Mappings** | `radius.sm`, `radius.md`, `radius.lg` |
| 14 | **Border Mappings** | `border.width.hairline`, `border.width.default` |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | `motion.duration.fast`, `motion.duration.normal`, `motion.easing.standard`, `opacity.disabled` |
| 17 | **Interactive State Mappings** | **Disabled**: `color.surface.disabled` + `color.text.disabled` + `color.border.disabled` + `opacity.disabled` (WCAG 1.4.3 inactive UI exemption); **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | Context/prop driven (`EVRA-COMP` Sec. 16.4) |
| 19 | **Size-Specific Mappings** | Parent/content sized |
| 20 | **Light Theme Mappings** | `color.surface.default` -> #FFFFFF; `color.surface.subtle` -> #F1F5F9; `color.surface.overlay` -> #FFFFFF; `color.surface.disabled` -> #F1F5F9 |
| 21 | **Dark Theme Mappings** | `color.surface.default` -> #0F172B; `color.surface.subtle` -> #1D293D; `color.surface.overlay` -> #1D293D; `color.surface.disabled` -> #1D293D |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-005`, `A11Y-009`, `A11Y-010`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Text `>= 4.5:1` (`SC 1.4.3`); interactive boundaries & focus rings `>= 3.0:1` (`SC 1.4.11` / `SC 2.4.11`); disabled exempt; `DES-PROP-010` enforced: Light `color.text.muted` (`4.35:1`) is prohibited atop `color.surface.subtle` (`#F1F5F9`); use `color.text.secondary` (`6.92:1`) on subtle fills |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/07-specialized/EVRA-COMP-116-time-clock.md) (`EVRA-DOC-510`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | Exact scalar floats for `opacity.disabled` (`~0.50`) and `opacity.scrim` (`0.50` L / `0.70` D) require schema emission constant lock in M05.9 |
| 28 | **Mapping Validation Status** | `VALIDATED_WITH_CARRIED_SCALE_NOTES` |

## <a id="evra-comp-117"></a>`EVRA-COMP-117` — `EventCalendar`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-117` |
| 2 | **Component Name** | `EventCalendar` |
| 3 | **Domain** | `07-specialized` |
| 4 | **Category** | `CAT-037` — Scheduling |
| 5 | **Architecture Classification (`ADR-003`)** | `HEADLESS_AND_STYLED` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 48`)** | `body.md`, `body.sm`, `border.width.default`, `border.width.hairline`, `caption`, `color.action.primary.background`, `color.border.brand`, `color.border.default`, `color.border.subtle`, `color.chart.1`, `color.chart.2`, `color.chart.3`, `color.chart.4`, `color.focus.ring`, `color.selection.background`, `color.selection.backgroundStrong`, `color.selection.foreground`, `color.selection.foregroundStrong`, `color.surface.default`, `color.surface.disabled`, `color.surface.overlay`, `color.surface.subtle`, `color.text.brand`, `color.text.disabled`, `color.text.muted`, `color.text.primary`, `color.text.secondary`, `control.height.md`, `control.height.sm`, `elevation.2`, `focusRingWidth`, `heading.sm`, `icon.size.md`, `icon.size.sm`, `icon.size.xs`, `label.md`, `label.sm`, `motion.duration.fast`, `motion.duration.normal`, `motion.easing.standard`, `opacity.disabled`, `radius.lg`, `radius.md`, `radius.sm`, `space.1`, `space.2`, `space.3`, `space.4` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | `color.surface.default`, `color.surface.subtle`, `color.surface.overlay`, `color.surface.disabled`, `color.text.primary`, `color.text.secondary`, `color.text.muted`, `color.text.disabled`, `color.text.brand`, `color.border.subtle`, `color.border.default`, `color.border.brand`, `color.selection.background`, `color.selection.backgroundStrong`, `color.selection.foreground`, `color.selection.foregroundStrong`, `color.focus.ring`, `color.chart.1`, `color.chart.2`, `color.chart.3`, `color.chart.4`, `color.action.primary.background` |
| 10 | **Typography Token Mappings** | `heading.sm`, `body.md`, `body.sm`, `label.md`, `label.sm`, `caption` |
| 11 | **Spacing Token Mappings** | `space.1`, `space.2`, `space.3`, `space.4` |
| 12 | **Sizing Token Mappings** | `control.height.sm`, `control.height.md`, `icon.size.xs`, `icon.size.sm`, `icon.size.md`, `focusRingWidth` |
| 13 | **Radius Mappings** | `radius.sm`, `radius.md`, `radius.lg` |
| 14 | **Border Mappings** | `border.width.hairline`, `border.width.default` |
| 15 | **Elevation & Z-Index Mappings** | `elevation.2` |
| 16 | **Motion Token Mappings** | `motion.duration.fast`, `motion.duration.normal`, `motion.easing.standard`, `opacity.disabled` |
| 17 | **Interactive State Mappings** | **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | Context/prop driven (`EVRA-COMP` Sec. 16.4) |
| 19 | **Size-Specific Mappings** | Parent/content sized |
| 20 | **Light Theme Mappings** | `color.surface.default` -> #FFFFFF; `color.surface.subtle` -> #F1F5F9; `color.surface.overlay` -> #FFFFFF; `color.surface.disabled` -> #F1F5F9 |
| 21 | **Dark Theme Mappings** | `color.surface.default` -> #0F172B; `color.surface.subtle` -> #1D293D; `color.surface.overlay` -> #1D293D; `color.surface.disabled` -> #1D293D |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-005`, `A11Y-009`, `A11Y-010`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Text `>= 4.5:1` (`SC 1.4.3`); interactive boundaries & focus rings `>= 3.0:1` (`SC 1.4.11` / `SC 2.4.11`); disabled exempt; `DES-PROP-010` enforced: Light `color.text.muted` (`4.35:1`) is prohibited atop `color.surface.subtle` (`#F1F5F9`); use `color.text.secondary` (`6.92:1`) on subtle fills |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/07-specialized/EVRA-COMP-117-event-calendar.md) (`EVRA-DOC-511`, `v0.3.0`; subcomponents: `EventCalendar.WeekScheduleGrid` (`EventCalendarWeekScheduleGrid`), `EventCalendar.AgendaView` (`EventCalendarAgendaView`)) |
| 27 | **Unresolved Issues** | Exact scalar floats for `opacity.disabled` (`~0.50`) and `opacity.scrim` (`0.50` L / `0.70` D) require schema emission constant lock in M05.9 |
| 28 | **Mapping Validation Status** | `VALIDATED_WITH_CARRIED_SCALE_NOTES` |

## <a id="evra-comp-118"></a>`EVRA-COMP-118` — `TimeSlotPicker`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-118` |
| 2 | **Component Name** | `TimeSlotPicker` |
| 3 | **Domain** | `07-specialized` |
| 4 | **Category** | `CAT-037` — Scheduling |
| 5 | **Architecture Classification (`ADR-003`)** | `HEADLESS_AND_STYLED` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 42`)** | `body.md`, `body.sm`, `border.width.default`, `border.width.hairline`, `caption`, `color.border.brand`, `color.border.default`, `color.border.subtle`, `color.focus.ring`, `color.selection.background`, `color.selection.backgroundStrong`, `color.selection.foreground`, `color.selection.foregroundStrong`, `color.surface.default`, `color.surface.disabled`, `color.surface.overlay`, `color.surface.subtle`, `color.text.brand`, `color.text.disabled`, `color.text.muted`, `color.text.primary`, `color.text.secondary`, `control.height.md`, `control.height.sm`, `focusRingWidth`, `heading.sm`, `icon.size.md`, `icon.size.sm`, `icon.size.xs`, `label.md`, `label.sm`, `motion.duration.fast`, `motion.duration.normal`, `motion.easing.standard`, `opacity.disabled`, `radius.lg`, `radius.md`, `radius.sm`, `space.1`, `space.2`, `space.3`, `space.4` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | `color.surface.default`, `color.surface.subtle`, `color.surface.overlay`, `color.surface.disabled`, `color.text.primary`, `color.text.secondary`, `color.text.muted`, `color.text.disabled`, `color.text.brand`, `color.border.subtle`, `color.border.default`, `color.border.brand`, `color.selection.background`, `color.selection.backgroundStrong`, `color.selection.foreground`, `color.selection.foregroundStrong`, `color.focus.ring` |
| 10 | **Typography Token Mappings** | `heading.sm`, `body.md`, `body.sm`, `label.md`, `label.sm`, `caption` |
| 11 | **Spacing Token Mappings** | `space.1`, `space.2`, `space.3`, `space.4` |
| 12 | **Sizing Token Mappings** | `control.height.sm`, `control.height.md`, `icon.size.xs`, `icon.size.sm`, `icon.size.md`, `focusRingWidth` |
| 13 | **Radius Mappings** | `radius.sm`, `radius.md`, `radius.lg` |
| 14 | **Border Mappings** | `border.width.hairline`, `border.width.default` |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | `motion.duration.fast`, `motion.duration.normal`, `motion.easing.standard`, `opacity.disabled` |
| 17 | **Interactive State Mappings** | **Disabled**: `color.surface.disabled` + `color.text.disabled` + `color.border.disabled` + `opacity.disabled` (WCAG 1.4.3 inactive UI exemption); **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | Context/prop driven (`EVRA-COMP` Sec. 16.4) |
| 19 | **Size-Specific Mappings** | Parent/content sized |
| 20 | **Light Theme Mappings** | `color.surface.default` -> #FFFFFF; `color.surface.subtle` -> #F1F5F9; `color.surface.overlay` -> #FFFFFF; `color.surface.disabled` -> #F1F5F9 |
| 21 | **Dark Theme Mappings** | `color.surface.default` -> #0F172B; `color.surface.subtle` -> #1D293D; `color.surface.overlay` -> #1D293D; `color.surface.disabled` -> #1D293D |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-005`, `A11Y-009`, `A11Y-010`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Text `>= 4.5:1` (`SC 1.4.3`); interactive boundaries & focus rings `>= 3.0:1` (`SC 1.4.11` / `SC 2.4.11`); disabled exempt; `DES-PROP-010` enforced: Light `color.text.muted` (`4.35:1`) is prohibited atop `color.surface.subtle` (`#F1F5F9`); use `color.text.secondary` (`6.92:1`) on subtle fills |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/07-specialized/EVRA-COMP-118-time-slot-picker.md) (`EVRA-DOC-512`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | Exact scalar floats for `opacity.disabled` (`~0.50`) and `opacity.scrim` (`0.50` L / `0.70` D) require schema emission constant lock in M05.9 |
| 28 | **Mapping Validation Status** | `VALIDATED_WITH_CARRIED_SCALE_NOTES` |

## <a id="evra-comp-119"></a>`EVRA-COMP-119` — `CommandPalette`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-119` |
| 2 | **Component Name** | `CommandPalette` |
| 3 | **Domain** | `07-specialized` |
| 4 | **Category** | `CAT-038` — Command & Shortcut Palettes |
| 5 | **Architecture Classification (`ADR-003`)** | `HEADLESS_AND_STYLED` |
| 6 | **Platform Coverage (`DOC-151`)** | `WEB_PRIMARY_NATIVE_ADAPTED` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 47`)** | `body.md`, `body.sm`, `border.width.default`, `border.width.hairline`, `caption`, `color.border.brand`, `color.border.default`, `color.border.subtle`, `color.focus.ring`, `color.overlay.scrimBase`, `color.selection.background`, `color.selection.backgroundStrong`, `color.selection.foreground`, `color.selection.foregroundStrong`, `color.surface.default`, `color.surface.disabled`, `color.surface.overlay`, `color.surface.subtle`, `color.text.brand`, `color.text.disabled`, `color.text.muted`, `color.text.primary`, `color.text.secondary`, `control.height.md`, `control.height.sm`, `dialog.maxWidth.lg`, `elevation.4`, `focusRingWidth`, `heading.sm`, `icon.size.md`, `icon.size.sm`, `icon.size.xs`, `label.md`, `label.sm`, `motion.duration.fast`, `motion.duration.normal`, `motion.easing.standard`, `opacity.disabled`, `opacity.scrim`, `radius.lg`, `radius.md`, `radius.sm`, `space.1`, `space.2`, `space.3`, `space.4`, `zIndex.modal` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | `color.surface.default`, `color.surface.subtle`, `color.surface.overlay`, `color.surface.disabled`, `color.text.primary`, `color.text.secondary`, `color.text.muted`, `color.text.disabled`, `color.text.brand`, `color.border.subtle`, `color.border.default`, `color.border.brand`, `color.selection.background`, `color.selection.backgroundStrong`, `color.selection.foreground`, `color.selection.foregroundStrong`, `color.focus.ring`, `color.overlay.scrimBase` |
| 10 | **Typography Token Mappings** | `heading.sm`, `body.md`, `body.sm`, `label.md`, `label.sm`, `caption` |
| 11 | **Spacing Token Mappings** | `space.1`, `space.2`, `space.3`, `space.4` |
| 12 | **Sizing Token Mappings** | `control.height.sm`, `control.height.md`, `icon.size.xs`, `icon.size.sm`, `icon.size.md`, `focusRingWidth`, `dialog.maxWidth.lg` |
| 13 | **Radius Mappings** | `radius.sm`, `radius.md`, `radius.lg` |
| 14 | **Border Mappings** | `border.width.hairline`, `border.width.default` |
| 15 | **Elevation & Z-Index Mappings** | `elevation.4`, `zIndex.modal` |
| 16 | **Motion Token Mappings** | `motion.duration.fast`, `motion.duration.normal`, `motion.easing.standard`, `opacity.disabled`, `opacity.scrim` |
| 17 | **Interactive State Mappings** | **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | Context/prop driven (`EVRA-COMP` Sec. 16.4) |
| 19 | **Size-Specific Mappings** | Parent/content sized |
| 20 | **Light Theme Mappings** | `color.surface.default` -> #FFFFFF; `color.surface.subtle` -> #F1F5F9; `color.surface.overlay` -> #FFFFFF; `color.surface.disabled` -> #F1F5F9 |
| 21 | **Dark Theme Mappings** | `color.surface.default` -> #0F172B; `color.surface.subtle` -> #1D293D; `color.surface.overlay` -> #1D293D; `color.surface.disabled` -> #1D293D |
| 22 | **Web-Specific Mappings** | Web-primary CSS Modules (`@layer evra`, CSS custom properties, `@media(hover:hover)`) |
| 23 | **React Native-Specific Mappings** | Mobile-adapted RN `StyleSheet.create` + `ThemeSchema` typed objects; strips Web hover/table-hover/scrollbars; adapts touch `hitSlop` & compact viewport layout |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-005`, `A11Y-009`, `A11Y-010`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Text `>= 4.5:1` (`SC 1.4.3`); interactive boundaries & focus rings `>= 3.0:1` (`SC 1.4.11` / `SC 2.4.11`); disabled exempt; `DES-PROP-010` enforced: Light `color.text.muted` (`4.35:1`) is prohibited atop `color.surface.subtle` (`#F1F5F9`); use `color.text.secondary` (`6.92:1`) on subtle fills |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/07-specialized/EVRA-COMP-119-command-palette.md) (`EVRA-DOC-513`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | Exact scalar floats for `opacity.disabled` (`~0.50`) and `opacity.scrim` (`0.50` L / `0.70` D) require schema emission constant lock in M05.9 |
| 28 | **Mapping Validation Status** | `VALIDATED_WITH_CARRIED_SCALE_NOTES` |

## <a id="evra-comp-120"></a>`EVRA-COMP-120` — `Kbd`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-120` |
| 2 | **Component Name** | `Kbd` |
| 3 | **Domain** | `07-specialized` |
| 4 | **Category** | `CAT-038` — Command & Shortcut Palettes |
| 5 | **Architecture Classification (`ADR-003`)** | `STYLED_ONLY` |
| 6 | **Platform Coverage (`DOC-151`)** | `WEB_ONLY` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 9`)** | `border.width.default`, `code`, `color.border.default`, `color.surface.subtle`, `color.text.secondary`, `label.sm`, `radius.xs`, `space.0_5`, `space.1` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | `color.surface.subtle`, `color.text.secondary`, `color.border.default` |
| 10 | **Typography Token Mappings** | `code`, `label.sm` |
| 11 | **Spacing Token Mappings** | `space.0_5`, `space.1` |
| 12 | **Sizing Token Mappings** | None |
| 13 | **Radius Mappings** | `radius.xs` |
| 14 | **Border Mappings** | `border.width.default` |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | None (instantaneous) |
| 17 | **Interactive State Mappings** | **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | raised, flat |
| 19 | **Size-Specific Mappings** | sm, md |
| 20 | **Light Theme Mappings** | `color.surface.subtle` -> #F1F5F9; `color.text.secondary` -> #45556C; `color.border.default` -> #62748E |
| 21 | **Dark Theme Mappings** | `color.surface.subtle` -> #1D293D; `color.text.secondary` -> #CAD5E2; `color.border.default` -> #62748E |
| 22 | **Web-Specific Mappings** | CSS Modules under `@layer evra` using `var(--evra-color-*)` |
| 23 | **React Native-Specific Mappings** | N/A (`WEB_ONLY` — zero `@evra-ui/native` or `react-native` export) |
| 24 | **Accessibility Dependencies** | `A11Y-001` |
| 25 | **Contrast Requirements** | Normal text `>= 4.5:1` (`SC 1.4.3`); on Light `surface.subtle`, bind `color.text.secondary` (`6.92:1`) or `primary` (`16.28:1`), never `text.muted` (`4.35:1`) |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/07-specialized/EVRA-COMP-120-kbd.md) (`EVRA-DOC-514`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | `space.0_5` fractional key alignment with `EVRA-DOC-050` noted (`EVRA-DOC-589` Sec. 5) |
| 28 | **Mapping Validation Status** | `VALIDATED_WITH_CARRIED_SCALE_NOTES` |

## <a id="evra-comp-121"></a>`EVRA-COMP-121` — `MarkdownEditor`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-121` |
| 2 | **Component Name** | `MarkdownEditor` |
| 3 | **Domain** | `07-specialized` |
| 4 | **Category** | `CAT-039` — Rich Text & Markdown |
| 5 | **Architecture Classification (`ADR-003`)** | `HEADLESS_AND_STYLED` |
| 6 | **Platform Coverage (`DOC-151`)** | `WEB_PRIMARY_NATIVE_ADAPTED` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 39`)** | `body.md`, `border.width.default`, `border.width.hairline`, `code`, `color.border.brand`, `color.border.default`, `color.border.subtle`, `color.focus.ring`, `color.selection.background`, `color.selection.backgroundStrong`, `color.selection.foreground`, `color.selection.foregroundStrong`, `color.surface.default`, `color.surface.disabled`, `color.surface.overlay`, `color.surface.subtle`, `color.text.brand`, `color.text.disabled`, `color.text.muted`, `color.text.primary`, `color.text.secondary`, `control.height.md`, `control.height.sm`, `focusRingWidth`, `icon.size.md`, `icon.size.sm`, `icon.size.xs`, `label.sm`, `motion.duration.fast`, `motion.duration.normal`, `motion.easing.standard`, `opacity.disabled`, `radius.lg`, `radius.md`, `radius.sm`, `space.1`, `space.2`, `space.3`, `space.4` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | `color.surface.default`, `color.surface.subtle`, `color.surface.overlay`, `color.surface.disabled`, `color.text.primary`, `color.text.secondary`, `color.text.muted`, `color.text.disabled`, `color.text.brand`, `color.border.subtle`, `color.border.default`, `color.border.brand`, `color.selection.background`, `color.selection.backgroundStrong`, `color.selection.foreground`, `color.selection.foregroundStrong`, `color.focus.ring` |
| 10 | **Typography Token Mappings** | `code`, `body.md`, `label.sm` |
| 11 | **Spacing Token Mappings** | `space.1`, `space.2`, `space.3`, `space.4` |
| 12 | **Sizing Token Mappings** | `control.height.sm`, `control.height.md`, `icon.size.xs`, `icon.size.sm`, `icon.size.md`, `focusRingWidth` |
| 13 | **Radius Mappings** | `radius.sm`, `radius.md`, `radius.lg` |
| 14 | **Border Mappings** | `border.width.hairline`, `border.width.default` |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | `motion.duration.fast`, `motion.duration.normal`, `motion.easing.standard`, `opacity.disabled` |
| 17 | **Interactive State Mappings** | **Disabled**: `color.surface.disabled` + `color.text.disabled` + `color.border.disabled` + `opacity.disabled` (WCAG 1.4.3 inactive UI exemption); **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | Context/prop driven (`EVRA-COMP` Sec. 16.4) |
| 19 | **Size-Specific Mappings** | Parent/content sized |
| 20 | **Light Theme Mappings** | `color.surface.default` -> #FFFFFF; `color.surface.subtle` -> #F1F5F9; `color.surface.overlay` -> #FFFFFF; `color.surface.disabled` -> #F1F5F9 |
| 21 | **Dark Theme Mappings** | `color.surface.default` -> #0F172B; `color.surface.subtle` -> #1D293D; `color.surface.overlay` -> #1D293D; `color.surface.disabled` -> #1D293D |
| 22 | **Web-Specific Mappings** | Web-primary CSS Modules (`@layer evra`, CSS custom properties, `@media(hover:hover)`) |
| 23 | **React Native-Specific Mappings** | Mobile-adapted RN `StyleSheet.create` + `ThemeSchema` typed objects; strips Web hover/table-hover/scrollbars; adapts touch `hitSlop` & compact viewport layout |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-005`, `A11Y-009`, `A11Y-010`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Text `>= 4.5:1` (`SC 1.4.3`); interactive boundaries & focus rings `>= 3.0:1` (`SC 1.4.11` / `SC 2.4.11`); disabled exempt; `DES-PROP-010` enforced: Light `color.text.muted` (`4.35:1`) is prohibited atop `color.surface.subtle` (`#F1F5F9`); use `color.text.secondary` (`6.92:1`) on subtle fills |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/07-specialized/EVRA-COMP-121-markdown-editor.md) (`EVRA-DOC-515`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | Exact scalar floats for `opacity.disabled` (`~0.50`) and `opacity.scrim` (`0.50` L / `0.70` D) require schema emission constant lock in M05.9 |
| 28 | **Mapping Validation Status** | `VALIDATED_WITH_CARRIED_SCALE_NOTES` |

## <a id="evra-comp-122"></a>`EVRA-COMP-122` — `MarkdownRenderer`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-122` |
| 2 | **Component Name** | `MarkdownRenderer` |
| 3 | **Domain** | `07-specialized` |
| 4 | **Category** | `CAT-039` — Rich Text & Markdown |
| 5 | **Architecture Classification (`ADR-003`)** | `STYLED_ONLY` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 21`)** | `body.md`, `border.width.default`, `border.width.hairline`, `code`, `color.action.subtle.background`, `color.action.subtle.foreground`, `color.border.subtle`, `color.focus.ring`, `color.surface.default`, `color.surface.subtle`, `color.text.link`, `color.text.primary`, `color.text.secondary`, `heading.lg`, `heading.md`, `heading.sm`, `label.sm`, `radius.md`, `space.2`, `space.3`, `space.4` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | `color.surface.default`, `color.surface.subtle`, `color.text.primary`, `color.text.secondary`, `color.text.link`, `color.border.subtle`, `color.action.subtle.background`, `color.action.subtle.foreground`, `color.focus.ring` |
| 10 | **Typography Token Mappings** | `heading.lg`, `heading.md`, `heading.sm`, `body.md`, `code`, `label.sm` |
| 11 | **Spacing Token Mappings** | `space.2`, `space.3`, `space.4` |
| 12 | **Sizing Token Mappings** | None |
| 13 | **Radius Mappings** | `radius.md` |
| 14 | **Border Mappings** | `border.width.hairline`, `border.width.default` |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | None (instantaneous) |
| 17 | **Interactive State Mappings** | **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | Context/prop driven (`EVRA-COMP` Sec. 16.4) |
| 19 | **Size-Specific Mappings** | Parent/content sized |
| 20 | **Light Theme Mappings** | `color.surface.default` -> #FFFFFF; `color.surface.subtle` -> #F1F5F9; `color.text.primary` -> #0F172B; `color.text.secondary` -> #45556C |
| 21 | **Dark Theme Mappings** | `color.surface.default` -> #0F172B; `color.surface.subtle` -> #1D293D; `color.text.primary` -> #F8FAFC; `color.text.secondary` -> #CAD5E2 |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-005`, `A11Y-009`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Normal text `>= 4.5:1` (`SC 1.4.3`); on Light `surface.subtle`, bind `color.text.secondary` (`6.92:1`) or `primary` (`16.28:1`), never `text.muted` (`4.35:1`) |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/07-specialized/EVRA-COMP-122-markdown-renderer.md) (`EVRA-DOC-516`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | None |
| 28 | **Mapping Validation Status** | `VALIDATED` |

## <a id="evra-comp-123"></a>`EVRA-COMP-123` — `CodeBlock`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-123` |
| 2 | **Component Name** | `CodeBlock` |
| 3 | **Domain** | `07-specialized` |
| 4 | **Category** | `CAT-040` — Code & Technical Content |
| 5 | **Architecture Classification (`ADR-003`)** | `STYLED_WITH_BASIC_BEHAVIOR` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 21`)** | `body.md`, `border.width.default`, `border.width.hairline`, `code`, `color.action.subtle.background`, `color.action.subtle.foreground`, `color.border.subtle`, `color.focus.ring`, `color.surface.default`, `color.surface.subtle`, `color.text.link`, `color.text.primary`, `color.text.secondary`, `heading.lg`, `heading.md`, `heading.sm`, `label.sm`, `radius.md`, `space.2`, `space.3`, `space.4` |
| 8 | **Layer 3 Component Token Definitions** | `codeBlock.background` (`--evra-code-block-background` -> `color.surface.subtle`); `codeBlock.borderColor` (`--evra-code-block-borde\1-\2olor` -> `color.border.subtle`) |
| 9 | **Color Token Mappings** | `color.surface.default`, `color.surface.subtle`, `color.text.primary`, `color.text.secondary`, `color.text.link`, `color.border.subtle`, `color.action.subtle.background`, `color.action.subtle.foreground`, `color.focus.ring` |
| 10 | **Typography Token Mappings** | `heading.lg`, `heading.md`, `heading.sm`, `body.md`, `code`, `label.sm` |
| 11 | **Spacing Token Mappings** | `space.2`, `space.3`, `space.4` |
| 12 | **Sizing Token Mappings** | None |
| 13 | **Radius Mappings** | `radius.md` |
| 14 | **Border Mappings** | `border.width.hairline`, `border.width.default` |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | None (instantaneous) |
| 17 | **Interactive State Mappings** | **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | Context/prop driven (`EVRA-COMP` Sec. 16.4) |
| 19 | **Size-Specific Mappings** | Parent/content sized |
| 20 | **Light Theme Mappings** | `color.surface.default` -> #FFFFFF; `color.surface.subtle` -> #F1F5F9; `color.text.primary` -> #0F172B; `color.text.secondary` -> #45556C |
| 21 | **Dark Theme Mappings** | `color.surface.default` -> #0F172B; `color.surface.subtle` -> #1D293D; `color.text.primary` -> #F8FAFC; `color.text.secondary` -> #CAD5E2 |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-005`, `A11Y-009`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Normal text `>= 4.5:1` (`SC 1.4.3`); on Light `surface.subtle`, bind `color.text.secondary` (`6.92:1`) or `primary` (`16.28:1`), never `text.muted` (`4.35:1`) |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/07-specialized/EVRA-COMP-123-code-block.md) (`EVRA-DOC-517`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | None |
| 28 | **Mapping Validation Status** | `VALIDATED` |

## <a id="evra-comp-124"></a>`EVRA-COMP-124` — `DiffViewer`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-124` |
| 2 | **Component Name** | `DiffViewer` |
| 3 | **Domain** | `07-specialized` |
| 4 | **Category** | `CAT-040` — Code & Technical Content |
| 5 | **Architecture Classification (`ADR-003`)** | `HEADLESS_AND_STYLED` |
| 6 | **Platform Coverage (`DOC-151`)** | `WEB_PRIMARY_NATIVE_ADAPTED` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 42`)** | `border.width.default`, `border.width.hairline`, `code`, `color.border.brand`, `color.border.default`, `color.border.subtle`, `color.focus.ring`, `color.selection.background`, `color.selection.backgroundStrong`, `color.selection.foreground`, `color.selection.foregroundStrong`, `color.status.danger.background`, `color.status.danger.foreground`, `color.status.success.background`, `color.status.success.foreground`, `color.surface.default`, `color.surface.disabled`, `color.surface.overlay`, `color.surface.subtle`, `color.text.brand`, `color.text.disabled`, `color.text.muted`, `color.text.primary`, `color.text.secondary`, `control.height.md`, `control.height.sm`, `focusRingWidth`, `icon.size.md`, `icon.size.sm`, `icon.size.xs`, `label.sm`, `motion.duration.fast`, `motion.duration.normal`, `motion.easing.standard`, `opacity.disabled`, `radius.lg`, `radius.md`, `radius.sm`, `space.1`, `space.2`, `space.3`, `space.4` |
| 8 | **Layer 3 Component Token Definitions** | `diffViewer.addedBackground` (`--evra-diff-viewer-adde\1-\2ackground` -> `color.status.success.background`); `diffViewer.removedBackground` (`--evra-diff-viewer-remove\1-\2ackground` -> `color.status.danger.background`) |
| 9 | **Color Token Mappings** | `color.surface.default`, `color.surface.subtle`, `color.surface.overlay`, `color.surface.disabled`, `color.text.primary`, `color.text.secondary`, `color.text.muted`, `color.text.disabled`, `color.text.brand`, `color.border.subtle`, `color.border.default`, `color.border.brand`, `color.selection.background`, `color.selection.backgroundStrong`, `color.selection.foreground`, `color.selection.foregroundStrong`, `color.focus.ring`, `color.status.success.background`, `color.status.success.foreground`, `color.status.danger.background`, `color.status.danger.foreground` |
| 10 | **Typography Token Mappings** | `code`, `label.sm` |
| 11 | **Spacing Token Mappings** | `space.1`, `space.2`, `space.3`, `space.4` |
| 12 | **Sizing Token Mappings** | `control.height.sm`, `control.height.md`, `icon.size.xs`, `icon.size.sm`, `icon.size.md`, `focusRingWidth` |
| 13 | **Radius Mappings** | `radius.sm`, `radius.md`, `radius.lg` |
| 14 | **Border Mappings** | `border.width.hairline`, `border.width.default` |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | `motion.duration.fast`, `motion.duration.normal`, `motion.easing.standard`, `opacity.disabled` |
| 17 | **Interactive State Mappings** | **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | Context/prop driven (`EVRA-COMP` Sec. 16.4) |
| 19 | **Size-Specific Mappings** | Parent/content sized |
| 20 | **Light Theme Mappings** | `color.surface.default` -> #FFFFFF; `color.surface.subtle` -> #F1F5F9; `color.surface.overlay` -> #FFFFFF; `color.surface.disabled` -> #F1F5F9 |
| 21 | **Dark Theme Mappings** | `color.surface.default` -> #0F172B; `color.surface.subtle` -> #1D293D; `color.surface.overlay` -> #1D293D; `color.surface.disabled` -> #1D293D |
| 22 | **Web-Specific Mappings** | Web-primary CSS Modules (`@layer evra`, CSS custom properties, `@media(hover:hover)`) |
| 23 | **React Native-Specific Mappings** | Mobile-adapted RN `StyleSheet.create` + `ThemeSchema` typed objects; strips Web hover/table-hover/scrollbars; adapts touch `hitSlop` & compact viewport layout |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-005`, `A11Y-009`, `A11Y-010`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Text `>= 4.5:1` (`SC 1.4.3`); interactive boundaries & focus rings `>= 3.0:1` (`SC 1.4.11` / `SC 2.4.11`); disabled exempt; `DES-PROP-010` enforced: Light `color.text.muted` (`4.35:1`) is prohibited atop `color.surface.subtle` (`#F1F5F9`); use `color.text.secondary` (`6.92:1`) on subtle fills |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/07-specialized/EVRA-COMP-124-diff-viewer.md) (`EVRA-DOC-518`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | Exact scalar floats for `opacity.disabled` (`~0.50`) and `opacity.scrim` (`0.50` L / `0.70` D) require schema emission constant lock in M05.9 |
| 28 | **Mapping Validation Status** | `VALIDATED_WITH_CARRIED_SCALE_NOTES` |

## <a id="evra-comp-125"></a>`EVRA-COMP-125` — `JsonInspector`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-125` |
| 2 | **Component Name** | `JsonInspector` |
| 3 | **Domain** | `07-specialized` |
| 4 | **Category** | `CAT-040` — Code & Technical Content |
| 5 | **Architecture Classification (`ADR-003`)** | `HEADLESS_AND_STYLED` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 39`)** | `body.md`, `border.width.default`, `border.width.hairline`, `code`, `color.border.brand`, `color.border.default`, `color.border.subtle`, `color.focus.ring`, `color.selection.background`, `color.selection.backgroundStrong`, `color.selection.foreground`, `color.selection.foregroundStrong`, `color.surface.default`, `color.surface.disabled`, `color.surface.overlay`, `color.surface.subtle`, `color.text.brand`, `color.text.disabled`, `color.text.muted`, `color.text.primary`, `color.text.secondary`, `control.height.md`, `control.height.sm`, `focusRingWidth`, `icon.size.md`, `icon.size.sm`, `icon.size.xs`, `label.sm`, `motion.duration.fast`, `motion.duration.normal`, `motion.easing.standard`, `opacity.disabled`, `radius.lg`, `radius.md`, `radius.sm`, `space.1`, `space.2`, `space.3`, `space.4` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | `color.surface.default`, `color.surface.subtle`, `color.surface.overlay`, `color.surface.disabled`, `color.text.primary`, `color.text.secondary`, `color.text.muted`, `color.text.disabled`, `color.text.brand`, `color.border.subtle`, `color.border.default`, `color.border.brand`, `color.selection.background`, `color.selection.backgroundStrong`, `color.selection.foreground`, `color.selection.foregroundStrong`, `color.focus.ring` |
| 10 | **Typography Token Mappings** | `code`, `body.md`, `label.sm` |
| 11 | **Spacing Token Mappings** | `space.1`, `space.2`, `space.3`, `space.4` |
| 12 | **Sizing Token Mappings** | `control.height.sm`, `control.height.md`, `icon.size.xs`, `icon.size.sm`, `icon.size.md`, `focusRingWidth` |
| 13 | **Radius Mappings** | `radius.sm`, `radius.md`, `radius.lg` |
| 14 | **Border Mappings** | `border.width.hairline`, `border.width.default` |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | `motion.duration.fast`, `motion.duration.normal`, `motion.easing.standard`, `opacity.disabled` |
| 17 | **Interactive State Mappings** | **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | Context/prop driven (`EVRA-COMP` Sec. 16.4) |
| 19 | **Size-Specific Mappings** | Parent/content sized |
| 20 | **Light Theme Mappings** | `color.surface.default` -> #FFFFFF; `color.surface.subtle` -> #F1F5F9; `color.surface.overlay` -> #FFFFFF; `color.surface.disabled` -> #F1F5F9 |
| 21 | **Dark Theme Mappings** | `color.surface.default` -> #0F172B; `color.surface.subtle` -> #1D293D; `color.surface.overlay` -> #1D293D; `color.surface.disabled` -> #1D293D |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-005`, `A11Y-009`, `A11Y-010`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Text `>= 4.5:1` (`SC 1.4.3`); interactive boundaries & focus rings `>= 3.0:1` (`SC 1.4.11` / `SC 2.4.11`); disabled exempt; `DES-PROP-010` enforced: Light `color.text.muted` (`4.35:1`) is prohibited atop `color.surface.subtle` (`#F1F5F9`); use `color.text.secondary` (`6.92:1`) on subtle fills |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/07-specialized/EVRA-COMP-125-json-inspector.md) (`EVRA-DOC-519`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | Exact scalar floats for `opacity.disabled` (`~0.50`) and `opacity.scrim` (`0.50` L / `0.70` D) require schema emission constant lock in M05.9 |
| 28 | **Mapping Validation Status** | `VALIDATED_WITH_CARRIED_SCALE_NOTES` |

## <a id="evra-comp-126"></a>`EVRA-COMP-126` — `SortableList`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-126` |
| 2 | **Component Name** | `SortableList` |
| 3 | **Domain** | `07-specialized` |
| 4 | **Category** | `CAT-041` — Sortable & Drag-Reorder |
| 5 | **Architecture Classification (`ADR-003`)** | `HEADLESS_AND_STYLED` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 42`)** | `body.md`, `body.sm`, `border.width.default`, `border.width.hairline`, `caption`, `color.border.brand`, `color.border.default`, `color.border.subtle`, `color.focus.ring`, `color.selection.background`, `color.selection.backgroundStrong`, `color.selection.foreground`, `color.selection.foregroundStrong`, `color.surface.default`, `color.surface.disabled`, `color.surface.overlay`, `color.surface.subtle`, `color.text.brand`, `color.text.disabled`, `color.text.muted`, `color.text.primary`, `color.text.secondary`, `control.height.md`, `control.height.sm`, `focusRingWidth`, `heading.sm`, `icon.size.md`, `icon.size.sm`, `icon.size.xs`, `label.md`, `label.sm`, `motion.duration.fast`, `motion.duration.normal`, `motion.easing.standard`, `opacity.disabled`, `radius.lg`, `radius.md`, `radius.sm`, `space.1`, `space.2`, `space.3`, `space.4` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | `color.surface.default`, `color.surface.subtle`, `color.surface.overlay`, `color.surface.disabled`, `color.text.primary`, `color.text.secondary`, `color.text.muted`, `color.text.disabled`, `color.text.brand`, `color.border.subtle`, `color.border.default`, `color.border.brand`, `color.selection.background`, `color.selection.backgroundStrong`, `color.selection.foreground`, `color.selection.foregroundStrong`, `color.focus.ring` |
| 10 | **Typography Token Mappings** | `heading.sm`, `body.md`, `body.sm`, `label.md`, `label.sm`, `caption` |
| 11 | **Spacing Token Mappings** | `space.1`, `space.2`, `space.3`, `space.4` |
| 12 | **Sizing Token Mappings** | `control.height.sm`, `control.height.md`, `icon.size.xs`, `icon.size.sm`, `icon.size.md`, `focusRingWidth` |
| 13 | **Radius Mappings** | `radius.sm`, `radius.md`, `radius.lg` |
| 14 | **Border Mappings** | `border.width.hairline`, `border.width.default` |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | `motion.duration.fast`, `motion.duration.normal`, `motion.easing.standard`, `opacity.disabled` |
| 17 | **Interactive State Mappings** | **Disabled**: `color.surface.disabled` + `color.text.disabled` + `color.border.disabled` + `opacity.disabled` (WCAG 1.4.3 inactive UI exemption); **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | Context/prop driven (`EVRA-COMP` Sec. 16.4) |
| 19 | **Size-Specific Mappings** | Parent/content sized |
| 20 | **Light Theme Mappings** | `color.surface.default` -> #FFFFFF; `color.surface.subtle` -> #F1F5F9; `color.surface.overlay` -> #FFFFFF; `color.surface.disabled` -> #F1F5F9 |
| 21 | **Dark Theme Mappings** | `color.surface.default` -> #0F172B; `color.surface.subtle` -> #1D293D; `color.surface.overlay` -> #1D293D; `color.surface.disabled` -> #1D293D |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-005`, `A11Y-009`, `A11Y-010`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Text `>= 4.5:1` (`SC 1.4.3`); interactive boundaries & focus rings `>= 3.0:1` (`SC 1.4.11` / `SC 2.4.11`); disabled exempt; `DES-PROP-010` enforced: Light `color.text.muted` (`4.35:1`) is prohibited atop `color.surface.subtle` (`#F1F5F9`); use `color.text.secondary` (`6.92:1`) on subtle fills |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/07-specialized/EVRA-COMP-126-sortable-list.md) (`EVRA-DOC-520`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | Exact scalar floats for `opacity.disabled` (`~0.50`) and `opacity.scrim` (`0.50` L / `0.70` D) require schema emission constant lock in M05.9 |
| 28 | **Mapping Validation Status** | `VALIDATED_WITH_CARRIED_SCALE_NOTES` |

## <a id="evra-comp-127"></a>`EVRA-COMP-127` — `FilterBar`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-127` |
| 2 | **Component Name** | `FilterBar` |
| 3 | **Domain** | `07-specialized` |
| 4 | **Category** | `CAT-042` — Search, Filter & Query Builders |
| 5 | **Architecture Classification (`ADR-003`)** | `HEADLESS_AND_STYLED` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 42`)** | `body.md`, `body.sm`, `border.width.default`, `border.width.hairline`, `caption`, `color.border.brand`, `color.border.default`, `color.border.subtle`, `color.focus.ring`, `color.selection.background`, `color.selection.backgroundStrong`, `color.selection.foreground`, `color.selection.foregroundStrong`, `color.surface.default`, `color.surface.disabled`, `color.surface.overlay`, `color.surface.subtle`, `color.text.brand`, `color.text.disabled`, `color.text.muted`, `color.text.primary`, `color.text.secondary`, `control.height.md`, `control.height.sm`, `focusRingWidth`, `heading.sm`, `icon.size.md`, `icon.size.sm`, `icon.size.xs`, `label.md`, `label.sm`, `motion.duration.fast`, `motion.duration.normal`, `motion.easing.standard`, `opacity.disabled`, `radius.lg`, `radius.md`, `radius.sm`, `space.1`, `space.2`, `space.3`, `space.4` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | `color.surface.default`, `color.surface.subtle`, `color.surface.overlay`, `color.surface.disabled`, `color.text.primary`, `color.text.secondary`, `color.text.muted`, `color.text.disabled`, `color.text.brand`, `color.border.subtle`, `color.border.default`, `color.border.brand`, `color.selection.background`, `color.selection.backgroundStrong`, `color.selection.foreground`, `color.selection.foregroundStrong`, `color.focus.ring` |
| 10 | **Typography Token Mappings** | `heading.sm`, `body.md`, `body.sm`, `label.md`, `label.sm`, `caption` |
| 11 | **Spacing Token Mappings** | `space.1`, `space.2`, `space.3`, `space.4` |
| 12 | **Sizing Token Mappings** | `control.height.sm`, `control.height.md`, `icon.size.xs`, `icon.size.sm`, `icon.size.md`, `focusRingWidth` |
| 13 | **Radius Mappings** | `radius.sm`, `radius.md`, `radius.lg` |
| 14 | **Border Mappings** | `border.width.hairline`, `border.width.default` |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | `motion.duration.fast`, `motion.duration.normal`, `motion.easing.standard`, `opacity.disabled` |
| 17 | **Interactive State Mappings** | **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | Context/prop driven (`EVRA-COMP` Sec. 16.4) |
| 19 | **Size-Specific Mappings** | Parent/content sized |
| 20 | **Light Theme Mappings** | `color.surface.default` -> #FFFFFF; `color.surface.subtle` -> #F1F5F9; `color.surface.overlay` -> #FFFFFF; `color.surface.disabled` -> #F1F5F9 |
| 21 | **Dark Theme Mappings** | `color.surface.default` -> #0F172B; `color.surface.subtle` -> #1D293D; `color.surface.overlay` -> #1D293D; `color.surface.disabled` -> #1D293D |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-005`, `A11Y-009`, `A11Y-010`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Text `>= 4.5:1` (`SC 1.4.3`); interactive boundaries & focus rings `>= 3.0:1` (`SC 1.4.11` / `SC 2.4.11`); disabled exempt; `DES-PROP-010` enforced: Light `color.text.muted` (`4.35:1`) is prohibited atop `color.surface.subtle` (`#F1F5F9`); use `color.text.secondary` (`6.92:1`) on subtle fills |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/07-specialized/EVRA-COMP-127-filter-bar.md) (`EVRA-DOC-521`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | Exact scalar floats for `opacity.disabled` (`~0.50`) and `opacity.scrim` (`0.50` L / `0.70` D) require schema emission constant lock in M05.9 |
| 28 | **Mapping Validation Status** | `VALIDATED_WITH_CARRIED_SCALE_NOTES` |

## <a id="evra-comp-128"></a>`EVRA-COMP-128` — `FacetedFilterGroup`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-128` |
| 2 | **Component Name** | `FacetedFilterGroup` |
| 3 | **Domain** | `07-specialized` |
| 4 | **Category** | `CAT-042` — Search, Filter & Query Builders |
| 5 | **Architecture Classification (`ADR-003`)** | `HEADLESS_AND_STYLED` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 42`)** | `body.md`, `body.sm`, `border.width.default`, `border.width.hairline`, `caption`, `color.border.brand`, `color.border.default`, `color.border.subtle`, `color.focus.ring`, `color.selection.background`, `color.selection.backgroundStrong`, `color.selection.foreground`, `color.selection.foregroundStrong`, `color.surface.default`, `color.surface.disabled`, `color.surface.overlay`, `color.surface.subtle`, `color.text.brand`, `color.text.disabled`, `color.text.muted`, `color.text.primary`, `color.text.secondary`, `control.height.md`, `control.height.sm`, `focusRingWidth`, `heading.sm`, `icon.size.md`, `icon.size.sm`, `icon.size.xs`, `label.md`, `label.sm`, `motion.duration.fast`, `motion.duration.normal`, `motion.easing.standard`, `opacity.disabled`, `radius.lg`, `radius.md`, `radius.sm`, `space.1`, `space.2`, `space.3`, `space.4` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | `color.surface.default`, `color.surface.subtle`, `color.surface.overlay`, `color.surface.disabled`, `color.text.primary`, `color.text.secondary`, `color.text.muted`, `color.text.disabled`, `color.text.brand`, `color.border.subtle`, `color.border.default`, `color.border.brand`, `color.selection.background`, `color.selection.backgroundStrong`, `color.selection.foreground`, `color.selection.foregroundStrong`, `color.focus.ring` |
| 10 | **Typography Token Mappings** | `heading.sm`, `body.md`, `body.sm`, `label.md`, `label.sm`, `caption` |
| 11 | **Spacing Token Mappings** | `space.1`, `space.2`, `space.3`, `space.4` |
| 12 | **Sizing Token Mappings** | `control.height.sm`, `control.height.md`, `icon.size.xs`, `icon.size.sm`, `icon.size.md`, `focusRingWidth` |
| 13 | **Radius Mappings** | `radius.sm`, `radius.md`, `radius.lg` |
| 14 | **Border Mappings** | `border.width.hairline`, `border.width.default` |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | `motion.duration.fast`, `motion.duration.normal`, `motion.easing.standard`, `opacity.disabled` |
| 17 | **Interactive State Mappings** | **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | Context/prop driven (`EVRA-COMP` Sec. 16.4) |
| 19 | **Size-Specific Mappings** | Parent/content sized |
| 20 | **Light Theme Mappings** | `color.surface.default` -> #FFFFFF; `color.surface.subtle` -> #F1F5F9; `color.surface.overlay` -> #FFFFFF; `color.surface.disabled` -> #F1F5F9 |
| 21 | **Dark Theme Mappings** | `color.surface.default` -> #0F172B; `color.surface.subtle` -> #1D293D; `color.surface.overlay` -> #1D293D; `color.surface.disabled` -> #1D293D |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-005`, `A11Y-009`, `A11Y-010`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Text `>= 4.5:1` (`SC 1.4.3`); interactive boundaries & focus rings `>= 3.0:1` (`SC 1.4.11` / `SC 2.4.11`); disabled exempt; `DES-PROP-010` enforced: Light `color.text.muted` (`4.35:1`) is prohibited atop `color.surface.subtle` (`#F1F5F9`); use `color.text.secondary` (`6.92:1`) on subtle fills |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/07-specialized/EVRA-COMP-128-faceted-filter-group.md) (`EVRA-DOC-522`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | Exact scalar floats for `opacity.disabled` (`~0.50`) and `opacity.scrim` (`0.50` L / `0.70` D) require schema emission constant lock in M05.9 |
| 28 | **Mapping Validation Status** | `VALIDATED_WITH_CARRIED_SCALE_NOTES` |

## <a id="evra-comp-129"></a>`EVRA-COMP-129` — `SortSelector`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-129` |
| 2 | **Component Name** | `SortSelector` |
| 3 | **Domain** | `07-specialized` |
| 4 | **Category** | `CAT-042` — Search, Filter & Query Builders |
| 5 | **Architecture Classification (`ADR-003`)** | `HEADLESS_AND_STYLED` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 42`)** | `body.md`, `body.sm`, `border.width.default`, `border.width.hairline`, `caption`, `color.border.brand`, `color.border.default`, `color.border.subtle`, `color.focus.ring`, `color.selection.background`, `color.selection.backgroundStrong`, `color.selection.foreground`, `color.selection.foregroundStrong`, `color.surface.default`, `color.surface.disabled`, `color.surface.overlay`, `color.surface.subtle`, `color.text.brand`, `color.text.disabled`, `color.text.muted`, `color.text.primary`, `color.text.secondary`, `control.height.md`, `control.height.sm`, `focusRingWidth`, `heading.sm`, `icon.size.md`, `icon.size.sm`, `icon.size.xs`, `label.md`, `label.sm`, `motion.duration.fast`, `motion.duration.normal`, `motion.easing.standard`, `opacity.disabled`, `radius.lg`, `radius.md`, `radius.sm`, `space.1`, `space.2`, `space.3`, `space.4` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | `color.surface.default`, `color.surface.subtle`, `color.surface.overlay`, `color.surface.disabled`, `color.text.primary`, `color.text.secondary`, `color.text.muted`, `color.text.disabled`, `color.text.brand`, `color.border.subtle`, `color.border.default`, `color.border.brand`, `color.selection.background`, `color.selection.backgroundStrong`, `color.selection.foreground`, `color.selection.foregroundStrong`, `color.focus.ring` |
| 10 | **Typography Token Mappings** | `heading.sm`, `body.md`, `body.sm`, `label.md`, `label.sm`, `caption` |
| 11 | **Spacing Token Mappings** | `space.1`, `space.2`, `space.3`, `space.4` |
| 12 | **Sizing Token Mappings** | `control.height.sm`, `control.height.md`, `icon.size.xs`, `icon.size.sm`, `icon.size.md`, `focusRingWidth` |
| 13 | **Radius Mappings** | `radius.sm`, `radius.md`, `radius.lg` |
| 14 | **Border Mappings** | `border.width.hairline`, `border.width.default` |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | `motion.duration.fast`, `motion.duration.normal`, `motion.easing.standard`, `opacity.disabled` |
| 17 | **Interactive State Mappings** | **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | Context/prop driven (`EVRA-COMP` Sec. 16.4) |
| 19 | **Size-Specific Mappings** | Parent/content sized |
| 20 | **Light Theme Mappings** | `color.surface.default` -> #FFFFFF; `color.surface.subtle` -> #F1F5F9; `color.surface.overlay` -> #FFFFFF; `color.surface.disabled` -> #F1F5F9 |
| 21 | **Dark Theme Mappings** | `color.surface.default` -> #0F172B; `color.surface.subtle` -> #1D293D; `color.surface.overlay` -> #1D293D; `color.surface.disabled` -> #1D293D |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-005`, `A11Y-009`, `A11Y-010`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Text `>= 4.5:1` (`SC 1.4.3`); interactive boundaries & focus rings `>= 3.0:1` (`SC 1.4.11` / `SC 2.4.11`); disabled exempt; `DES-PROP-010` enforced: Light `color.text.muted` (`4.35:1`) is prohibited atop `color.surface.subtle` (`#F1F5F9`); use `color.text.secondary` (`6.92:1`) on subtle fills |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/07-specialized/EVRA-COMP-129-sort-selector.md) (`EVRA-DOC-523`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | Exact scalar floats for `opacity.disabled` (`~0.50`) and `opacity.scrim` (`0.50` L / `0.70` D) require schema emission constant lock in M05.9 |
| 28 | **Mapping Validation Status** | `VALIDATED_WITH_CARRIED_SCALE_NOTES` |

## <a id="evra-comp-130"></a>`EVRA-COMP-130` — `Tour`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-130` |
| 2 | **Component Name** | `Tour` |
| 3 | **Domain** | `07-specialized` |
| 4 | **Category** | `CAT-043` — Guided Tours & Onboarding |
| 5 | **Architecture Classification (`ADR-003`)** | `HEADLESS_AND_STYLED` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 47`)** | `body.md`, `body.sm`, `border.width.default`, `border.width.hairline`, `caption`, `color.border.brand`, `color.border.default`, `color.border.subtle`, `color.focus.ring`, `color.overlay.scrimBase`, `color.selection.background`, `color.selection.backgroundStrong`, `color.selection.foreground`, `color.selection.foregroundStrong`, `color.surface.default`, `color.surface.disabled`, `color.surface.overlay`, `color.surface.subtle`, `color.text.brand`, `color.text.disabled`, `color.text.muted`, `color.text.primary`, `color.text.secondary`, `control.height.md`, `control.height.sm`, `elevation.3`, `focusRingWidth`, `heading.sm`, `icon.size.md`, `icon.size.sm`, `icon.size.xs`, `label.md`, `label.sm`, `motion.duration.fast`, `motion.duration.normal`, `motion.easing.standard`, `opacity.disabled`, `opacity.scrim`, `overlay.arrowSize`, `radius.lg`, `radius.md`, `radius.sm`, `space.1`, `space.2`, `space.3`, `space.4`, `zIndex.popover` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | `color.surface.default`, `color.surface.subtle`, `color.surface.overlay`, `color.surface.disabled`, `color.text.primary`, `color.text.secondary`, `color.text.muted`, `color.text.disabled`, `color.text.brand`, `color.border.subtle`, `color.border.default`, `color.border.brand`, `color.selection.background`, `color.selection.backgroundStrong`, `color.selection.foreground`, `color.selection.foregroundStrong`, `color.focus.ring`, `color.overlay.scrimBase` |
| 10 | **Typography Token Mappings** | `heading.sm`, `body.md`, `body.sm`, `label.md`, `label.sm`, `caption` |
| 11 | **Spacing Token Mappings** | `space.1`, `space.2`, `space.3`, `space.4` |
| 12 | **Sizing Token Mappings** | `control.height.sm`, `control.height.md`, `icon.size.xs`, `icon.size.sm`, `icon.size.md`, `focusRingWidth`, `overlay.arrowSize` |
| 13 | **Radius Mappings** | `radius.sm`, `radius.md`, `radius.lg` |
| 14 | **Border Mappings** | `border.width.hairline`, `border.width.default` |
| 15 | **Elevation & Z-Index Mappings** | `elevation.3`, `zIndex.popover` |
| 16 | **Motion Token Mappings** | `motion.duration.fast`, `motion.duration.normal`, `motion.easing.standard`, `opacity.disabled`, `opacity.scrim` |
| 17 | **Interactive State Mappings** | **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | Context/prop driven (`EVRA-COMP` Sec. 16.4) |
| 19 | **Size-Specific Mappings** | Parent/content sized |
| 20 | **Light Theme Mappings** | `color.surface.default` -> #FFFFFF; `color.surface.subtle` -> #F1F5F9; `color.surface.overlay` -> #FFFFFF; `color.surface.disabled` -> #F1F5F9 |
| 21 | **Dark Theme Mappings** | `color.surface.default` -> #0F172B; `color.surface.subtle` -> #1D293D; `color.surface.overlay` -> #1D293D; `color.surface.disabled` -> #1D293D |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-005`, `A11Y-009`, `A11Y-010`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Text `>= 4.5:1` (`SC 1.4.3`); interactive boundaries & focus rings `>= 3.0:1` (`SC 1.4.11` / `SC 2.4.11`); disabled exempt; `DES-PROP-010` enforced: Light `color.text.muted` (`4.35:1`) is prohibited atop `color.surface.subtle` (`#F1F5F9`); use `color.text.secondary` (`6.92:1`) on subtle fills |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/07-specialized/EVRA-COMP-130-tour.md) (`EVRA-DOC-524`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | Exact scalar floats for `opacity.disabled` (`~0.50`) and `opacity.scrim` (`0.50` L / `0.70` D) require schema emission constant lock in M05.9; Numeric `zIndex` strata integers deferred to M05.9 CSS scale lock (`EVRA-DOC-590` Sec. 6) |
| 28 | **Mapping Validation Status** | `VALIDATED_WITH_CARRIED_SCALE_NOTES` |

## <a id="evra-comp-131"></a>`EVRA-COMP-131` — `OnboardingChecklist`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-131` |
| 2 | **Component Name** | `OnboardingChecklist` |
| 3 | **Domain** | `07-specialized` |
| 4 | **Category** | `CAT-043` — Guided Tours & Onboarding |
| 5 | **Architecture Classification (`ADR-003`)** | `STYLED_WITH_BASIC_BEHAVIOR` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 42`)** | `body.md`, `body.sm`, `border.width.default`, `border.width.hairline`, `caption`, `color.border.brand`, `color.border.default`, `color.border.subtle`, `color.focus.ring`, `color.selection.background`, `color.selection.backgroundStrong`, `color.selection.foreground`, `color.selection.foregroundStrong`, `color.surface.default`, `color.surface.disabled`, `color.surface.overlay`, `color.surface.subtle`, `color.text.brand`, `color.text.disabled`, `color.text.muted`, `color.text.primary`, `color.text.secondary`, `control.height.md`, `control.height.sm`, `focusRingWidth`, `heading.sm`, `icon.size.md`, `icon.size.sm`, `icon.size.xs`, `label.md`, `label.sm`, `motion.duration.fast`, `motion.duration.normal`, `motion.easing.standard`, `opacity.disabled`, `radius.lg`, `radius.md`, `radius.sm`, `space.1`, `space.2`, `space.3`, `space.4` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | `color.surface.default`, `color.surface.subtle`, `color.surface.overlay`, `color.surface.disabled`, `color.text.primary`, `color.text.secondary`, `color.text.muted`, `color.text.disabled`, `color.text.brand`, `color.border.subtle`, `color.border.default`, `color.border.brand`, `color.selection.background`, `color.selection.backgroundStrong`, `color.selection.foreground`, `color.selection.foregroundStrong`, `color.focus.ring` |
| 10 | **Typography Token Mappings** | `heading.sm`, `body.md`, `body.sm`, `label.md`, `label.sm`, `caption` |
| 11 | **Spacing Token Mappings** | `space.1`, `space.2`, `space.3`, `space.4` |
| 12 | **Sizing Token Mappings** | `control.height.sm`, `control.height.md`, `icon.size.xs`, `icon.size.sm`, `icon.size.md`, `focusRingWidth` |
| 13 | **Radius Mappings** | `radius.sm`, `radius.md`, `radius.lg` |
| 14 | **Border Mappings** | `border.width.hairline`, `border.width.default` |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | `motion.duration.fast`, `motion.duration.normal`, `motion.easing.standard`, `opacity.disabled` |
| 17 | **Interactive State Mappings** | **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | Context/prop driven (`EVRA-COMP` Sec. 16.4) |
| 19 | **Size-Specific Mappings** | Parent/content sized |
| 20 | **Light Theme Mappings** | `color.surface.default` -> #FFFFFF; `color.surface.subtle` -> #F1F5F9; `color.surface.overlay` -> #FFFFFF; `color.surface.disabled` -> #F1F5F9 |
| 21 | **Dark Theme Mappings** | `color.surface.default` -> #0F172B; `color.surface.subtle` -> #1D293D; `color.surface.overlay` -> #1D293D; `color.surface.disabled` -> #1D293D |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-005`, `A11Y-009`, `A11Y-010`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Text `>= 4.5:1` (`SC 1.4.3`); interactive boundaries & focus rings `>= 3.0:1` (`SC 1.4.11` / `SC 2.4.11`); disabled exempt; `DES-PROP-010` enforced: Light `color.text.muted` (`4.35:1`) is prohibited atop `color.surface.subtle` (`#F1F5F9`); use `color.text.secondary` (`6.92:1`) on subtle fills |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/07-specialized/EVRA-COMP-131-onboarding-checklist.md) (`EVRA-DOC-525`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | Exact scalar floats for `opacity.disabled` (`~0.50`) and `opacity.scrim` (`0.50` L / `0.70` D) require schema emission constant lock in M05.9 |
| 28 | **Mapping Validation Status** | `VALIDATED_WITH_CARRIED_SCALE_NOTES` |

## <a id="evra-comp-132"></a>`EVRA-COMP-132` — `FeatureBeacon`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-132` |
| 2 | **Component Name** | `FeatureBeacon` |
| 3 | **Domain** | `07-specialized` |
| 4 | **Category** | `CAT-043` — Guided Tours & Onboarding |
| 5 | **Architecture Classification (`ADR-003`)** | `STYLED_ONLY` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 47`)** | `body.md`, `body.sm`, `border.width.default`, `border.width.hairline`, `caption`, `color.action.primary.background`, `color.border.brand`, `color.border.default`, `color.border.subtle`, `color.chart.1`, `color.chart.2`, `color.chart.3`, `color.chart.4`, `color.focus.ring`, `color.selection.background`, `color.selection.backgroundStrong`, `color.selection.foreground`, `color.selection.foregroundStrong`, `color.surface.default`, `color.surface.disabled`, `color.surface.overlay`, `color.surface.subtle`, `color.text.brand`, `color.text.disabled`, `color.text.muted`, `color.text.primary`, `color.text.secondary`, `control.height.md`, `control.height.sm`, `focusRingWidth`, `heading.sm`, `icon.size.md`, `icon.size.sm`, `icon.size.xs`, `label.md`, `label.sm`, `motion.duration.fast`, `motion.duration.normal`, `motion.easing.standard`, `opacity.disabled`, `radius.lg`, `radius.md`, `radius.sm`, `space.1`, `space.2`, `space.3`, `space.4` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | `color.surface.default`, `color.surface.subtle`, `color.surface.overlay`, `color.surface.disabled`, `color.text.primary`, `color.text.secondary`, `color.text.muted`, `color.text.disabled`, `color.text.brand`, `color.border.subtle`, `color.border.default`, `color.border.brand`, `color.selection.background`, `color.selection.backgroundStrong`, `color.selection.foreground`, `color.selection.foregroundStrong`, `color.focus.ring`, `color.chart.1`, `color.chart.2`, `color.chart.3`, `color.chart.4`, `color.action.primary.background` |
| 10 | **Typography Token Mappings** | `heading.sm`, `body.md`, `body.sm`, `label.md`, `label.sm`, `caption` |
| 11 | **Spacing Token Mappings** | `space.1`, `space.2`, `space.3`, `space.4` |
| 12 | **Sizing Token Mappings** | `control.height.sm`, `control.height.md`, `icon.size.xs`, `icon.size.sm`, `icon.size.md`, `focusRingWidth` |
| 13 | **Radius Mappings** | `radius.sm`, `radius.md`, `radius.lg` |
| 14 | **Border Mappings** | `border.width.hairline`, `border.width.default` |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | `motion.duration.fast`, `motion.duration.normal`, `motion.easing.standard`, `opacity.disabled` |
| 17 | **Interactive State Mappings** | **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | Context/prop driven (`EVRA-COMP` Sec. 16.4) |
| 19 | **Size-Specific Mappings** | Parent/content sized |
| 20 | **Light Theme Mappings** | `color.surface.default` -> #FFFFFF; `color.surface.subtle` -> #F1F5F9; `color.surface.overlay` -> #FFFFFF; `color.surface.disabled` -> #F1F5F9 |
| 21 | **Dark Theme Mappings** | `color.surface.default` -> #0F172B; `color.surface.subtle` -> #1D293D; `color.surface.overlay` -> #1D293D; `color.surface.disabled` -> #1D293D |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-005`, `A11Y-009`, `A11Y-010`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Text `>= 4.5:1` (`SC 1.4.3`); interactive boundaries & focus rings `>= 3.0:1` (`SC 1.4.11` / `SC 2.4.11`); disabled exempt; `DES-PROP-010` enforced: Light `color.text.muted` (`4.35:1`) is prohibited atop `color.surface.subtle` (`#F1F5F9`); use `color.text.secondary` (`6.92:1`) on subtle fills |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/07-specialized/EVRA-COMP-132-feature-beacon.md) (`EVRA-DOC-526`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | Exact scalar floats for `opacity.disabled` (`~0.50`) and `opacity.scrim` (`0.50` L / `0.70` D) require schema emission constant lock in M05.9 |
| 28 | **Mapping Validation Status** | `VALIDATED_WITH_CARRIED_SCALE_NOTES` |

