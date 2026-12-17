# M05.6 Token Mapping — Domain 02 — Forms (34 Components)

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-601` |
| **Title** | M05.6 Token Mapping — Domain 02 — Forms (34 Components) |
| **Version** | `1.0.1` |
| **Status** | `APPROVED` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Design Systems Architect & Token Mapping Lead |
| **Reviewer** | `Ezhil` *(Maintainer Review Gate; authoritative approvals via `EVRA-DOC-597`)* |
| **Purpose** | Document complete 28-field Layer 1/2/3 token mappings, state behaviors, Light/Dark resolutions, Web/Native adaptations, and accessibility traceability for all 34 components in `02-forms`. |
| **Scope** | EVRA-COMP-019 through EVRA-COMP-052 (`02-forms`). |
| **Related Documents** | [00-COMPONENT-TOKEN-MAPPING-GOVERNANCE.md](./00-COMPONENT-TOKEN-MAPPING-GOVERNANCE.md), [01-MASTER-155-COMPONENT-TOKEN-MAPPING-MATRIX.md](./01-MASTER-155-COMPONENT-TOKEN-MAPPING-MATRIX.md) |

## Change History

| Version | Date | Author | Summary of Change | Approval Status |
|---|---|---|---|---|
| `1.0.0` | `2026-12-17` | Principal Design Systems Architect | Authored M05.6 component token mapping deliverable atop `EVRA-DOC-597` (`db12c9f`). | `IN_REVIEW` |
| `1.0.1` | `2026-12-17` | Documentation Governance Engineer *(Maintainer Authority: Ezhil)* | Promoted `IN_REVIEW` -> `APPROVED` under `DEC-P5-M058-001` (`ACCEPT_M05_8_CLOSURE`, [`EVRA-DOC-625`](../16-PHASE-05-MAINTAINER-FINAL-DECISION-RECORD.md)); technical content, carried scalar notes, technical risks, and `NOT_TESTED` runtime gates preserved. | `APPROVED` |

---
## <a id="evra-comp-019"></a>`EVRA-COMP-019` — `Form`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-019` |
| 2 | **Component Name** | `Form` |
| 3 | **Domain** | `02-forms` |
| 4 | **Category** | `CAT-007` — Form Structure & Validation |
| 5 | **Architecture Classification (`ADR-003`)** | `STYLED_WITH_BASIC_BEHAVIOR` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 3`)** | `opacity.disabled`, `space.4`, `space.6` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | None (`0` painted colors) |
| 10 | **Typography Token Mappings** | None (`0` rendered text styles owned directly) |
| 11 | **Spacing Token Mappings** | `space.4`, `space.6` |
| 12 | **Sizing Token Mappings** | None |
| 13 | **Radius Mappings** | None |
| 14 | **Border Mappings** | None |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | `opacity.disabled` |
| 17 | **Interactive State Mappings** | **Disabled**: `color.surface.disabled` + `color.text.disabled` + `color.border.disabled` + `opacity.disabled` (WCAG 1.4.3 inactive UI exemption); **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | Context/prop driven (`EVRA-COMP` Sec. 16.4) |
| 19 | **Size-Specific Mappings** | Parent/content sized |
| 20 | **Light Theme Mappings** | Uses approved Light semantic roles (`EVRA-DOC-588`) |
| 21 | **Dark Theme Mappings** | Uses approved Dark semantic roles (`EVRA-DOC-588`) |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-009`, `A11Y-010`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Text `>= 4.5:1` (`SC 1.4.3`); interactive boundaries & focus rings `>= 3.0:1` (`SC 1.4.11` / `SC 2.4.11`); disabled exempt |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/02-forms/EVRA-COMP-019-form.md) (`EVRA-DOC-413`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | Exact scalar floats for `opacity.disabled` (`~0.50`) and `opacity.scrim` (`0.50` L / `0.70` D) require schema emission constant lock in M05.9 |
| 28 | **Mapping Validation Status** | `VALIDATED_WITH_CARRIED_SCALE_NOTES` |

## <a id="evra-comp-020"></a>`EVRA-COMP-020` — `FormField`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-020` |
| 2 | **Component Name** | `FormField` |
| 3 | **Domain** | `02-forms` |
| 4 | **Category** | `CAT-007` — Form Structure & Validation |
| 5 | **Architecture Classification (`ADR-003`)** | `HEADLESS_AND_STYLED` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 6`)** | `caption`, `color.status.danger.foreground`, `color.text.disabled`, `label.md`, `space.1`, `space.2` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | `color.text.disabled`, `color.status.danger.foreground` |
| 10 | **Typography Token Mappings** | `label.md`, `caption` |
| 11 | **Spacing Token Mappings** | `space.1`, `space.2` |
| 12 | **Sizing Token Mappings** | None |
| 13 | **Radius Mappings** | None |
| 14 | **Border Mappings** | None |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | None (instantaneous) |
| 17 | **Interactive State Mappings** | **Disabled**: `color.surface.disabled` + `color.text.disabled` + `color.border.disabled` + `opacity.disabled` (WCAG 1.4.3 inactive UI exemption); **Error / Invalid**: `color.status.danger.border` (`4.77:1` L / `6.17:1` D) + `color.status.danger.foreground` / `icon`; **ReadOnly**: `color.surface.subtle` + `color.text.primary` + non-editable border (`color.border.subtle`/`default`); **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | Context/prop driven (`EVRA-COMP` Sec. 16.4) |
| 19 | **Size-Specific Mappings** | Parent/content sized |
| 20 | **Light Theme Mappings** | `color.text.disabled` -> #90A1B9; `color.status.danger.foreground` -> #9F0712 |
| 21 | **Dark Theme Mappings** | `color.text.disabled` -> #62748E; `color.status.danger.foreground` -> #FFC9C9 |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-009`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Text `>= 4.5:1` (`SC 1.4.3`); interactive boundaries & focus rings `>= 3.0:1` (`SC 1.4.11` / `SC 2.4.11`); disabled exempt |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/02-forms/EVRA-COMP-020-form-field.md) (`EVRA-DOC-414`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | None |
| 28 | **Mapping Validation Status** | `VALIDATED` |

## <a id="evra-comp-021"></a>`EVRA-COMP-021` — `FormLabel`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-021` |
| 2 | **Component Name** | `FormLabel` |
| 3 | **Domain** | `02-forms` |
| 4 | **Category** | `CAT-007` — Form Structure & Validation |
| 5 | **Architecture Classification (`ADR-003`)** | `STYLED_ONLY` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 5`)** | `color.status.danger.icon`, `color.text.disabled`, `color.text.primary`, `label.md`, `space.1` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | `color.text.primary`, `color.text.disabled`, `color.status.danger.icon` |
| 10 | **Typography Token Mappings** | `label.md` |
| 11 | **Spacing Token Mappings** | `space.1` |
| 12 | **Sizing Token Mappings** | None |
| 13 | **Radius Mappings** | None |
| 14 | **Border Mappings** | None |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | None (instantaneous) |
| 17 | **Interactive State Mappings** | **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | Context/prop driven (`EVRA-COMP` Sec. 16.4) |
| 19 | **Size-Specific Mappings** | Parent/content sized |
| 20 | **Light Theme Mappings** | `color.text.primary` -> #0F172B; `color.text.disabled` -> #90A1B9; `color.status.danger.icon` -> #E7000B |
| 21 | **Dark Theme Mappings** | `color.text.primary` -> #F8FAFC; `color.text.disabled` -> #62748E; `color.status.danger.icon` -> #FF6467 |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-009`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Text `>= 4.5:1` (`SC 1.4.3`); interactive boundaries & focus rings `>= 3.0:1` (`SC 1.4.11` / `SC 2.4.11`); disabled exempt |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/02-forms/EVRA-COMP-021-form-label.md) (`EVRA-DOC-415`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | None |
| 28 | **Mapping Validation Status** | `VALIDATED` |

## <a id="evra-comp-022"></a>`EVRA-COMP-022` — `FormHelperText`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-022` |
| 2 | **Component Name** | `FormHelperText` |
| 3 | **Domain** | `02-forms` |
| 4 | **Category** | `CAT-007` — Form Structure & Validation |
| 5 | **Architecture Classification (`ADR-003`)** | `STYLED_ONLY` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 5`)** | `caption`, `color.text.disabled`, `color.text.muted`, `color.text.secondary`, `space.1` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | `color.text.muted`, `color.text.secondary`, `color.text.disabled` |
| 10 | **Typography Token Mappings** | `caption` |
| 11 | **Spacing Token Mappings** | `space.1` |
| 12 | **Sizing Token Mappings** | None |
| 13 | **Radius Mappings** | None |
| 14 | **Border Mappings** | None |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | None (instantaneous) |
| 17 | **Interactive State Mappings** | **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | Context/prop driven (`EVRA-COMP` Sec. 16.4) |
| 19 | **Size-Specific Mappings** | Parent/content sized |
| 20 | **Light Theme Mappings** | `color.text.muted` -> #62748E; `color.text.secondary` -> #45556C; `color.text.disabled` -> #90A1B9 |
| 21 | **Dark Theme Mappings** | `color.text.muted` -> #90A1B9; `color.text.secondary` -> #CAD5E2; `color.text.disabled` -> #62748E |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-009`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | `>= 4.5:1` (`4.76:1` Default, `4.55:1` Canvas); MUST switch to `text.secondary` (`6.92:1`) inside `surface.subtle` wells (`DES-PROP-010`) |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/02-forms/EVRA-COMP-022-form-helper-text.md) (`EVRA-DOC-416`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | None |
| 28 | **Mapping Validation Status** | `VALIDATED` |

## <a id="evra-comp-023"></a>`EVRA-COMP-023` — `FormErrorMessage`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-023` |
| 2 | **Component Name** | `FormErrorMessage` |
| 3 | **Domain** | `02-forms` |
| 4 | **Category** | `CAT-007` — Form Structure & Validation |
| 5 | **Architecture Classification (`ADR-003`)** | `STYLED_ONLY` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 5`)** | `caption`, `color.status.danger.foreground`, `color.status.danger.icon`, `icon.size.xs`, `space.1` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | `color.status.danger.foreground`, `color.status.danger.icon` |
| 10 | **Typography Token Mappings** | `caption` |
| 11 | **Spacing Token Mappings** | `space.1` |
| 12 | **Sizing Token Mappings** | `icon.size.xs` |
| 13 | **Radius Mappings** | None |
| 14 | **Border Mappings** | None |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | None (instantaneous) |
| 17 | **Interactive State Mappings** | **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | Context/prop driven (`EVRA-COMP` Sec. 16.4) |
| 19 | **Size-Specific Mappings** | Parent/content sized |
| 20 | **Light Theme Mappings** | `color.status.danger.foreground` -> #9F0712; `color.status.danger.icon` -> #E7000B |
| 21 | **Dark Theme Mappings** | `color.status.danger.foreground` -> #FFC9C9; `color.status.danger.icon` -> #FF6467 |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-009`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Danger text `>= 4.5:1` + error icon cue (`A11Y-002`) |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/02-forms/EVRA-COMP-023-form-error-message.md) (`EVRA-DOC-417`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | None |
| 28 | **Mapping Validation Status** | `VALIDATED` |

## <a id="evra-comp-024"></a>`EVRA-COMP-024` — `Fieldset`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-024` |
| 2 | **Component Name** | `Fieldset` |
| 3 | **Domain** | `02-forms` |
| 4 | **Category** | `CAT-007` — Form Structure & Validation |
| 5 | **Architecture Classification (`ADR-003`)** | `STYLED_ONLY` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 8`)** | `border.width.default`, `color.border.subtle`, `color.text.disabled`, `color.text.primary`, `label.md`, `radius.md`, `space.3`, `space.4` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | `color.border.subtle`, `color.text.primary`, `color.text.disabled` |
| 10 | **Typography Token Mappings** | `label.md` |
| 11 | **Spacing Token Mappings** | `space.3`, `space.4` |
| 12 | **Sizing Token Mappings** | None |
| 13 | **Radius Mappings** | `radius.md` |
| 14 | **Border Mappings** | `border.width.default` |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | None (instantaneous) |
| 17 | **Interactive State Mappings** | **Disabled**: `color.surface.disabled` + `color.text.disabled` + `color.border.disabled` + `opacity.disabled` (WCAG 1.4.3 inactive UI exemption); **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | Context/prop driven (`EVRA-COMP` Sec. 16.4) |
| 19 | **Size-Specific Mappings** | Parent/content sized |
| 20 | **Light Theme Mappings** | `color.border.subtle` -> #E2E8F0; `color.text.primary` -> #0F172B; `color.text.disabled` -> #90A1B9 |
| 21 | **Dark Theme Mappings** | `color.border.subtle` -> #314158; `color.text.primary` -> #F8FAFC; `color.text.disabled` -> #62748E |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-009`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Text `>= 4.5:1` (`SC 1.4.3`); interactive boundaries & focus rings `>= 3.0:1` (`SC 1.4.11` / `SC 2.4.11`); disabled exempt |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/02-forms/EVRA-COMP-024-fieldset.md) (`EVRA-DOC-418`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | None |
| 28 | **Mapping Validation Status** | `VALIDATED` |

## <a id="evra-comp-025"></a>`EVRA-COMP-025` — `Input`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-025` |
| 2 | **Component Name** | `Input` |
| 3 | **Domain** | `02-forms` |
| 4 | **Category** | `CAT-008` — Text Inputs |
| 5 | **Architecture Classification (`ADR-003`)** | `STYLED_WITH_BASIC_BEHAVIOR` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 33`)** | `body.md`, `body.sm`, `border.width.default`, `border.width.strong`, `color.border.brand`, `color.border.default`, `color.border.disabled`, `color.border.strong`, `color.focus.ring`, `color.focus.ringOffset`, `color.status.danger.border`, `color.status.danger.foreground`, `color.status.success.border`, `color.surface.default`, `color.surface.disabled`, `color.surface.subtle`, `color.text.disabled`, `color.text.muted`, `color.text.primary`, `color.text.secondary`, `control.height.lg`, `control.height.md`, `control.height.sm`, `focusRingOffset`, `focusRingWidth`, `icon.size.sm`, `label.sm`, `motion.duration.fast`, `motion.easing.standard`, `opacity.disabled`, `radius.md`, `space.2`, `space.3` |
| 8 | **Layer 3 Component Token Definitions** | `input.background` (`--evra-input-background` -> `color.surface.default`); `input.foreground` (`--evra-input-foreground` -> `color.text.primary`); `input.placeholder` (`--evra-input-placeholder` -> `color.text.muted`); `input.border` (`--evra-input-border` -> `color.border.default`); `input.borderHover` (`--evra-input-borde\1-\2over` -> `color.border.strong`); `input.borderFocus` (`--evra-input-borde\1-\2ocus` -> `color.border.brand`); `input.borderInvalid` (`--evra-input-borde\1-\2nvalid` -> `color.status.danger.border`) |
| 9 | **Color Token Mappings** | `color.surface.default`, `color.surface.subtle`, `color.surface.disabled`, `color.text.primary`, `color.text.secondary`, `color.text.muted`, `color.text.disabled`, `color.border.default`, `color.border.strong`, `color.border.brand`, `color.border.disabled`, `color.status.danger.border`, `color.status.danger.foreground`, `color.status.success.border`, `color.focus.ring`, `color.focus.ringOffset` |
| 10 | **Typography Token Mappings** | `body.sm`, `body.md`, `label.sm` |
| 11 | **Spacing Token Mappings** | `space.2`, `space.3` |
| 12 | **Sizing Token Mappings** | `control.height.sm`, `control.height.md`, `control.height.lg`, `icon.size.sm`, `focusRingWidth`, `focusRingOffset` |
| 13 | **Radius Mappings** | `radius.md` |
| 14 | **Border Mappings** | `border.width.default`, `border.width.strong` |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | `motion.duration.fast`, `motion.easing.standard`, `opacity.disabled` |
| 17 | **Interactive State Mappings** | **Disabled**: `color.surface.disabled` + `color.text.disabled` + `color.border.disabled` + `opacity.disabled` (WCAG 1.4.3 inactive UI exemption); **Error / Invalid**: `color.status.danger.border` (`4.77:1` L / `6.17:1` D) + `color.status.danger.foreground` / `icon`; **ReadOnly**: `color.surface.subtle` + `color.text.primary` + non-editable border (`color.border.subtle`/`default`); **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | `outline`, `filled` (`surface.subtle` + `text.secondary` hint), `flush` |
| 19 | **Size-Specific Mappings** | `sm` (`32px`), `md` (`40px`), `lg` (`48px`) |
| 20 | **Light Theme Mappings** | `color.surface.default` -> #FFFFFF; `color.surface.subtle` -> #F1F5F9; `color.surface.disabled` -> #F1F5F9; `color.text.primary` -> #0F172B |
| 21 | **Dark Theme Mappings** | `color.surface.default` -> #0F172B; `color.surface.subtle` -> #1D293D; `color.surface.disabled` -> #1D293D; `color.text.primary` -> #F8FAFC |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-005`, `A11Y-009`, `A11Y-010`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Input text `>= 17.04:1`; border `4.76:1` Light / `3.74:1` Dark; Danger border `4.77:1` Light / `6.17:1` Dark; `DES-PROP-010` enforced: Light `color.text.muted` (`4.35:1`) is prohibited atop `color.surface.subtle` (`#F1F5F9`); use `color.text.secondary` (`6.92:1`) on subtle fills |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/02-forms/EVRA-COMP-025-input.md) (`EVRA-DOC-419`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | Exact scalar floats for `opacity.disabled` (`~0.50`) and `opacity.scrim` (`0.50` L / `0.70` D) require schema emission constant lock in M05.9 |
| 28 | **Mapping Validation Status** | `VALIDATED_WITH_CARRIED_SCALE_NOTES` |

## <a id="evra-comp-026"></a>`EVRA-COMP-026` — `TextField`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-026` |
| 2 | **Component Name** | `TextField` |
| 3 | **Domain** | `02-forms` |
| 4 | **Category** | `CAT-008` — Text Inputs |
| 5 | **Architecture Classification (`ADR-003`)** | `STYLED_WITH_BASIC_BEHAVIOR` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 33`)** | `body.md`, `body.sm`, `border.width.default`, `border.width.strong`, `color.border.brand`, `color.border.default`, `color.border.disabled`, `color.border.strong`, `color.focus.ring`, `color.focus.ringOffset`, `color.status.danger.border`, `color.status.danger.foreground`, `color.status.success.border`, `color.surface.default`, `color.surface.disabled`, `color.surface.subtle`, `color.text.disabled`, `color.text.muted`, `color.text.primary`, `color.text.secondary`, `control.height.lg`, `control.height.md`, `control.height.sm`, `focusRingOffset`, `focusRingWidth`, `icon.size.sm`, `label.sm`, `motion.duration.fast`, `motion.easing.standard`, `opacity.disabled`, `radius.md`, `space.2`, `space.3` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | `color.surface.default`, `color.surface.subtle`, `color.surface.disabled`, `color.text.primary`, `color.text.secondary`, `color.text.muted`, `color.text.disabled`, `color.border.default`, `color.border.strong`, `color.border.brand`, `color.border.disabled`, `color.status.danger.border`, `color.status.danger.foreground`, `color.status.success.border`, `color.focus.ring`, `color.focus.ringOffset` |
| 10 | **Typography Token Mappings** | `body.sm`, `body.md`, `label.sm` |
| 11 | **Spacing Token Mappings** | `space.2`, `space.3` |
| 12 | **Sizing Token Mappings** | `control.height.sm`, `control.height.md`, `control.height.lg`, `icon.size.sm`, `focusRingWidth`, `focusRingOffset` |
| 13 | **Radius Mappings** | `radius.md` |
| 14 | **Border Mappings** | `border.width.default`, `border.width.strong` |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | `motion.duration.fast`, `motion.easing.standard`, `opacity.disabled` |
| 17 | **Interactive State Mappings** | **Disabled**: `color.surface.disabled` + `color.text.disabled` + `color.border.disabled` + `opacity.disabled` (WCAG 1.4.3 inactive UI exemption); **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | `outline`, `filled` (`surface.subtle` + `text.secondary` hint), `flush` |
| 19 | **Size-Specific Mappings** | `sm` (`32px`), `md` (`40px`), `lg` (`48px`) |
| 20 | **Light Theme Mappings** | `color.surface.default` -> #FFFFFF; `color.surface.subtle` -> #F1F5F9; `color.surface.disabled` -> #F1F5F9; `color.text.primary` -> #0F172B |
| 21 | **Dark Theme Mappings** | `color.surface.default` -> #0F172B; `color.surface.subtle` -> #1D293D; `color.surface.disabled` -> #1D293D; `color.text.primary` -> #F8FAFC |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-005`, `A11Y-009`, `A11Y-010`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Input text `>= 17.04:1`; border `4.76:1` Light / `3.74:1` Dark; Danger border `4.77:1` Light / `6.17:1` Dark; `DES-PROP-010` enforced: Light `color.text.muted` (`4.35:1`) is prohibited atop `color.surface.subtle` (`#F1F5F9`); use `color.text.secondary` (`6.92:1`) on subtle fills |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/02-forms/EVRA-COMP-026-text-field.md) (`EVRA-DOC-420`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | Exact scalar floats for `opacity.disabled` (`~0.50`) and `opacity.scrim` (`0.50` L / `0.70` D) require schema emission constant lock in M05.9 |
| 28 | **Mapping Validation Status** | `VALIDATED_WITH_CARRIED_SCALE_NOTES` |

## <a id="evra-comp-027"></a>`EVRA-COMP-027` — `Textarea`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-027` |
| 2 | **Component Name** | `Textarea` |
| 3 | **Domain** | `02-forms` |
| 4 | **Category** | `CAT-008` — Text Inputs |
| 5 | **Architecture Classification (`ADR-003`)** | `STYLED_WITH_BASIC_BEHAVIOR` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 33`)** | `body.md`, `body.sm`, `border.width.default`, `border.width.strong`, `color.border.brand`, `color.border.default`, `color.border.disabled`, `color.border.strong`, `color.focus.ring`, `color.focus.ringOffset`, `color.status.danger.border`, `color.status.danger.foreground`, `color.status.success.border`, `color.surface.default`, `color.surface.disabled`, `color.surface.subtle`, `color.text.disabled`, `color.text.muted`, `color.text.primary`, `color.text.secondary`, `control.height.lg`, `control.height.md`, `control.height.sm`, `focusRingOffset`, `focusRingWidth`, `icon.size.sm`, `label.sm`, `motion.duration.fast`, `motion.easing.standard`, `opacity.disabled`, `radius.md`, `space.2`, `space.3` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | `color.surface.default`, `color.surface.subtle`, `color.surface.disabled`, `color.text.primary`, `color.text.secondary`, `color.text.muted`, `color.text.disabled`, `color.border.default`, `color.border.strong`, `color.border.brand`, `color.border.disabled`, `color.status.danger.border`, `color.status.danger.foreground`, `color.status.success.border`, `color.focus.ring`, `color.focus.ringOffset` |
| 10 | **Typography Token Mappings** | `body.sm`, `body.md`, `label.sm` |
| 11 | **Spacing Token Mappings** | `space.2`, `space.3` |
| 12 | **Sizing Token Mappings** | `control.height.sm`, `control.height.md`, `control.height.lg`, `icon.size.sm`, `focusRingWidth`, `focusRingOffset` |
| 13 | **Radius Mappings** | `radius.md` |
| 14 | **Border Mappings** | `border.width.default`, `border.width.strong` |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | `motion.duration.fast`, `motion.easing.standard`, `opacity.disabled` |
| 17 | **Interactive State Mappings** | **Disabled**: `color.surface.disabled` + `color.text.disabled` + `color.border.disabled` + `opacity.disabled` (WCAG 1.4.3 inactive UI exemption); **ReadOnly**: `color.surface.subtle` + `color.text.primary` + non-editable border (`color.border.subtle`/`default`); **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | `outline`, `filled` (`surface.subtle` + `text.secondary` hint), `flush` |
| 19 | **Size-Specific Mappings** | `sm` (`32px`), `md` (`40px`), `lg` (`48px`) |
| 20 | **Light Theme Mappings** | `color.surface.default` -> #FFFFFF; `color.surface.subtle` -> #F1F5F9; `color.surface.disabled` -> #F1F5F9; `color.text.primary` -> #0F172B |
| 21 | **Dark Theme Mappings** | `color.surface.default` -> #0F172B; `color.surface.subtle` -> #1D293D; `color.surface.disabled` -> #1D293D; `color.text.primary` -> #F8FAFC |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-005`, `A11Y-009`, `A11Y-010`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Input text `>= 17.04:1`; border `4.76:1` Light / `3.74:1` Dark; Danger border `4.77:1` Light / `6.17:1` Dark; `DES-PROP-010` enforced: Light `color.text.muted` (`4.35:1`) is prohibited atop `color.surface.subtle` (`#F1F5F9`); use `color.text.secondary` (`6.92:1`) on subtle fills |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/02-forms/EVRA-COMP-027-textarea.md) (`EVRA-DOC-421`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | Exact scalar floats for `opacity.disabled` (`~0.50`) and `opacity.scrim` (`0.50` L / `0.70` D) require schema emission constant lock in M05.9 |
| 28 | **Mapping Validation Status** | `VALIDATED_WITH_CARRIED_SCALE_NOTES` |

## <a id="evra-comp-028"></a>`EVRA-COMP-028` — `PasswordInput`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-028` |
| 2 | **Component Name** | `PasswordInput` |
| 3 | **Domain** | `02-forms` |
| 4 | **Category** | `CAT-008` — Text Inputs |
| 5 | **Architecture Classification (`ADR-003`)** | `STYLED_WITH_BASIC_BEHAVIOR` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 33`)** | `body.md`, `body.sm`, `border.width.default`, `border.width.strong`, `color.border.brand`, `color.border.default`, `color.border.disabled`, `color.border.strong`, `color.focus.ring`, `color.focus.ringOffset`, `color.status.danger.border`, `color.status.danger.foreground`, `color.status.success.border`, `color.surface.default`, `color.surface.disabled`, `color.surface.subtle`, `color.text.disabled`, `color.text.muted`, `color.text.primary`, `color.text.secondary`, `control.height.lg`, `control.height.md`, `control.height.sm`, `focusRingOffset`, `focusRingWidth`, `icon.size.sm`, `label.sm`, `motion.duration.fast`, `motion.easing.standard`, `opacity.disabled`, `radius.md`, `space.2`, `space.3` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | `color.surface.default`, `color.surface.subtle`, `color.surface.disabled`, `color.text.primary`, `color.text.secondary`, `color.text.muted`, `color.text.disabled`, `color.border.default`, `color.border.strong`, `color.border.brand`, `color.border.disabled`, `color.status.danger.border`, `color.status.danger.foreground`, `color.status.success.border`, `color.focus.ring`, `color.focus.ringOffset` |
| 10 | **Typography Token Mappings** | `body.sm`, `body.md`, `label.sm` |
| 11 | **Spacing Token Mappings** | `space.2`, `space.3` |
| 12 | **Sizing Token Mappings** | `control.height.sm`, `control.height.md`, `control.height.lg`, `icon.size.sm`, `focusRingWidth`, `focusRingOffset` |
| 13 | **Radius Mappings** | `radius.md` |
| 14 | **Border Mappings** | `border.width.default`, `border.width.strong` |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | `motion.duration.fast`, `motion.easing.standard`, `opacity.disabled` |
| 17 | **Interactive State Mappings** | **Disabled**: `color.surface.disabled` + `color.text.disabled` + `color.border.disabled` + `opacity.disabled` (WCAG 1.4.3 inactive UI exemption); **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | `outline`, `filled` (`surface.subtle` + `text.secondary` hint), `flush` |
| 19 | **Size-Specific Mappings** | `sm` (`32px`), `md` (`40px`), `lg` (`48px`) |
| 20 | **Light Theme Mappings** | `color.surface.default` -> #FFFFFF; `color.surface.subtle` -> #F1F5F9; `color.surface.disabled` -> #F1F5F9; `color.text.primary` -> #0F172B |
| 21 | **Dark Theme Mappings** | `color.surface.default` -> #0F172B; `color.surface.subtle` -> #1D293D; `color.surface.disabled` -> #1D293D; `color.text.primary` -> #F8FAFC |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-005`, `A11Y-009`, `A11Y-010`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Input text `>= 17.04:1`; border `4.76:1` Light / `3.74:1` Dark; Danger border `4.77:1` Light / `6.17:1` Dark; `DES-PROP-010` enforced: Light `color.text.muted` (`4.35:1`) is prohibited atop `color.surface.subtle` (`#F1F5F9`); use `color.text.secondary` (`6.92:1`) on subtle fills |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/02-forms/EVRA-COMP-028-password-input.md) (`EVRA-DOC-422`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | Exact scalar floats for `opacity.disabled` (`~0.50`) and `opacity.scrim` (`0.50` L / `0.70` D) require schema emission constant lock in M05.9 |
| 28 | **Mapping Validation Status** | `VALIDATED_WITH_CARRIED_SCALE_NOTES` |

## <a id="evra-comp-029"></a>`EVRA-COMP-029` — `SearchInput`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-029` |
| 2 | **Component Name** | `SearchInput` |
| 3 | **Domain** | `02-forms` |
| 4 | **Category** | `CAT-008` — Text Inputs |
| 5 | **Architecture Classification (`ADR-003`)** | `STYLED_WITH_BASIC_BEHAVIOR` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 33`)** | `body.md`, `body.sm`, `border.width.default`, `border.width.strong`, `color.border.brand`, `color.border.default`, `color.border.disabled`, `color.border.strong`, `color.focus.ring`, `color.focus.ringOffset`, `color.status.danger.border`, `color.status.danger.foreground`, `color.status.success.border`, `color.surface.default`, `color.surface.disabled`, `color.surface.subtle`, `color.text.disabled`, `color.text.muted`, `color.text.primary`, `color.text.secondary`, `control.height.lg`, `control.height.md`, `control.height.sm`, `focusRingOffset`, `focusRingWidth`, `icon.size.sm`, `label.sm`, `motion.duration.fast`, `motion.easing.standard`, `opacity.disabled`, `radius.md`, `space.2`, `space.3` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | `color.surface.default`, `color.surface.subtle`, `color.surface.disabled`, `color.text.primary`, `color.text.secondary`, `color.text.muted`, `color.text.disabled`, `color.border.default`, `color.border.strong`, `color.border.brand`, `color.border.disabled`, `color.status.danger.border`, `color.status.danger.foreground`, `color.status.success.border`, `color.focus.ring`, `color.focus.ringOffset` |
| 10 | **Typography Token Mappings** | `body.sm`, `body.md`, `label.sm` |
| 11 | **Spacing Token Mappings** | `space.2`, `space.3` |
| 12 | **Sizing Token Mappings** | `control.height.sm`, `control.height.md`, `control.height.lg`, `icon.size.sm`, `focusRingWidth`, `focusRingOffset` |
| 13 | **Radius Mappings** | `radius.md` |
| 14 | **Border Mappings** | `border.width.default`, `border.width.strong` |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | `motion.duration.fast`, `motion.easing.standard`, `opacity.disabled` |
| 17 | **Interactive State Mappings** | **Disabled**: `color.surface.disabled` + `color.text.disabled` + `color.border.disabled` + `opacity.disabled` (WCAG 1.4.3 inactive UI exemption); **Loading**: Preserves container tint/dimensions + renders foreground-matched `Spinner` (`motion.duration.slow`, `0ms` under reduced motion); **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | `outline`, `filled` (`surface.subtle` + `text.secondary` hint), `flush` |
| 19 | **Size-Specific Mappings** | `sm` (`32px`), `md` (`40px`), `lg` (`48px`) |
| 20 | **Light Theme Mappings** | `color.surface.default` -> #FFFFFF; `color.surface.subtle` -> #F1F5F9; `color.surface.disabled` -> #F1F5F9; `color.text.primary` -> #0F172B |
| 21 | **Dark Theme Mappings** | `color.surface.default` -> #0F172B; `color.surface.subtle` -> #1D293D; `color.surface.disabled` -> #1D293D; `color.text.primary` -> #F8FAFC |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-005`, `A11Y-009`, `A11Y-010`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Input text `>= 17.04:1`; border `4.76:1` Light / `3.74:1` Dark; Danger border `4.77:1` Light / `6.17:1` Dark; `DES-PROP-010` enforced: Light `color.text.muted` (`4.35:1`) is prohibited atop `color.surface.subtle` (`#F1F5F9`); use `color.text.secondary` (`6.92:1`) on subtle fills |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/02-forms/EVRA-COMP-029-search-input.md) (`EVRA-DOC-423`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | Exact scalar floats for `opacity.disabled` (`~0.50`) and `opacity.scrim` (`0.50` L / `0.70` D) require schema emission constant lock in M05.9 |
| 28 | **Mapping Validation Status** | `VALIDATED_WITH_CARRIED_SCALE_NOTES` |

## <a id="evra-comp-030"></a>`EVRA-COMP-030` — `MaskedInput`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-030` |
| 2 | **Component Name** | `MaskedInput` |
| 3 | **Domain** | `02-forms` |
| 4 | **Category** | `CAT-008` — Text Inputs |
| 5 | **Architecture Classification (`ADR-003`)** | `HEADLESS_AND_STYLED` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 33`)** | `body.md`, `body.sm`, `border.width.default`, `border.width.strong`, `color.border.brand`, `color.border.default`, `color.border.disabled`, `color.border.strong`, `color.focus.ring`, `color.focus.ringOffset`, `color.status.danger.border`, `color.status.danger.foreground`, `color.status.success.border`, `color.surface.default`, `color.surface.disabled`, `color.surface.subtle`, `color.text.disabled`, `color.text.muted`, `color.text.primary`, `color.text.secondary`, `control.height.lg`, `control.height.md`, `control.height.sm`, `focusRingOffset`, `focusRingWidth`, `icon.size.sm`, `label.sm`, `motion.duration.fast`, `motion.easing.standard`, `opacity.disabled`, `radius.md`, `space.2`, `space.3` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | `color.surface.default`, `color.surface.subtle`, `color.surface.disabled`, `color.text.primary`, `color.text.secondary`, `color.text.muted`, `color.text.disabled`, `color.border.default`, `color.border.strong`, `color.border.brand`, `color.border.disabled`, `color.status.danger.border`, `color.status.danger.foreground`, `color.status.success.border`, `color.focus.ring`, `color.focus.ringOffset` |
| 10 | **Typography Token Mappings** | `body.sm`, `body.md`, `label.sm` |
| 11 | **Spacing Token Mappings** | `space.2`, `space.3` |
| 12 | **Sizing Token Mappings** | `control.height.sm`, `control.height.md`, `control.height.lg`, `icon.size.sm`, `focusRingWidth`, `focusRingOffset` |
| 13 | **Radius Mappings** | `radius.md` |
| 14 | **Border Mappings** | `border.width.default`, `border.width.strong` |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | `motion.duration.fast`, `motion.easing.standard`, `opacity.disabled` |
| 17 | **Interactive State Mappings** | **Disabled**: `color.surface.disabled` + `color.text.disabled` + `color.border.disabled` + `opacity.disabled` (WCAG 1.4.3 inactive UI exemption); **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | `outline`, `filled` (`surface.subtle` + `text.secondary` hint), `flush` |
| 19 | **Size-Specific Mappings** | `sm` (`32px`), `md` (`40px`), `lg` (`48px`) |
| 20 | **Light Theme Mappings** | `color.surface.default` -> #FFFFFF; `color.surface.subtle` -> #F1F5F9; `color.surface.disabled` -> #F1F5F9; `color.text.primary` -> #0F172B |
| 21 | **Dark Theme Mappings** | `color.surface.default` -> #0F172B; `color.surface.subtle` -> #1D293D; `color.surface.disabled` -> #1D293D; `color.text.primary` -> #F8FAFC |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-005`, `A11Y-009`, `A11Y-010`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Input text `>= 17.04:1`; border `4.76:1` Light / `3.74:1` Dark; Danger border `4.77:1` Light / `6.17:1` Dark; `DES-PROP-010` enforced: Light `color.text.muted` (`4.35:1`) is prohibited atop `color.surface.subtle` (`#F1F5F9`); use `color.text.secondary` (`6.92:1`) on subtle fills |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/02-forms/EVRA-COMP-030-masked-input.md) (`EVRA-DOC-424`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | Exact scalar floats for `opacity.disabled` (`~0.50`) and `opacity.scrim` (`0.50` L / `0.70` D) require schema emission constant lock in M05.9 |
| 28 | **Mapping Validation Status** | `VALIDATED_WITH_CARRIED_SCALE_NOTES` |

## <a id="evra-comp-031"></a>`EVRA-COMP-031` — `NumberInput`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-031` |
| 2 | **Component Name** | `NumberInput` |
| 3 | **Domain** | `02-forms` |
| 4 | **Category** | `CAT-009` — Numeric & Range Controls |
| 5 | **Architecture Classification (`ADR-003`)** | `HEADLESS_AND_STYLED` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 33`)** | `body.md`, `body.sm`, `border.width.default`, `border.width.strong`, `color.border.brand`, `color.border.default`, `color.border.disabled`, `color.border.strong`, `color.focus.ring`, `color.focus.ringOffset`, `color.status.danger.border`, `color.status.danger.foreground`, `color.status.success.border`, `color.surface.default`, `color.surface.disabled`, `color.surface.subtle`, `color.text.disabled`, `color.text.muted`, `color.text.primary`, `color.text.secondary`, `control.height.lg`, `control.height.md`, `control.height.sm`, `focusRingOffset`, `focusRingWidth`, `icon.size.sm`, `label.sm`, `motion.duration.fast`, `motion.easing.standard`, `opacity.disabled`, `radius.md`, `space.2`, `space.3` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | `color.surface.default`, `color.surface.subtle`, `color.surface.disabled`, `color.text.primary`, `color.text.secondary`, `color.text.muted`, `color.text.disabled`, `color.border.default`, `color.border.strong`, `color.border.brand`, `color.border.disabled`, `color.status.danger.border`, `color.status.danger.foreground`, `color.status.success.border`, `color.focus.ring`, `color.focus.ringOffset` |
| 10 | **Typography Token Mappings** | `body.sm`, `body.md`, `label.sm` |
| 11 | **Spacing Token Mappings** | `space.2`, `space.3` |
| 12 | **Sizing Token Mappings** | `control.height.sm`, `control.height.md`, `control.height.lg`, `icon.size.sm`, `focusRingWidth`, `focusRingOffset` |
| 13 | **Radius Mappings** | `radius.md` |
| 14 | **Border Mappings** | `border.width.default`, `border.width.strong` |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | `motion.duration.fast`, `motion.easing.standard`, `opacity.disabled` |
| 17 | **Interactive State Mappings** | **Disabled**: `color.surface.disabled` + `color.text.disabled` + `color.border.disabled` + `opacity.disabled` (WCAG 1.4.3 inactive UI exemption); **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | `outline`, `filled` (`surface.subtle` + `text.secondary` hint), `flush` |
| 19 | **Size-Specific Mappings** | `sm` (`32px`), `md` (`40px`), `lg` (`48px`) |
| 20 | **Light Theme Mappings** | `color.surface.default` -> #FFFFFF; `color.surface.subtle` -> #F1F5F9; `color.surface.disabled` -> #F1F5F9; `color.text.primary` -> #0F172B |
| 21 | **Dark Theme Mappings** | `color.surface.default` -> #0F172B; `color.surface.subtle` -> #1D293D; `color.surface.disabled` -> #1D293D; `color.text.primary` -> #F8FAFC |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-005`, `A11Y-009`, `A11Y-010`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Input text `>= 17.04:1`; border `4.76:1` Light / `3.74:1` Dark; Danger border `4.77:1` Light / `6.17:1` Dark; `DES-PROP-010` enforced: Light `color.text.muted` (`4.35:1`) is prohibited atop `color.surface.subtle` (`#F1F5F9`); use `color.text.secondary` (`6.92:1`) on subtle fills |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/02-forms/EVRA-COMP-031-number-input.md) (`EVRA-DOC-425`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | Exact scalar floats for `opacity.disabled` (`~0.50`) and `opacity.scrim` (`0.50` L / `0.70` D) require schema emission constant lock in M05.9 |
| 28 | **Mapping Validation Status** | `VALIDATED_WITH_CARRIED_SCALE_NOTES` |

## <a id="evra-comp-032"></a>`EVRA-COMP-032` — `Slider`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-032` |
| 2 | **Component Name** | `Slider` |
| 3 | **Domain** | `02-forms` |
| 4 | **Category** | `CAT-009` — Numeric & Range Controls |
| 5 | **Architecture Classification (`ADR-003`)** | `HEADLESS_AND_STYLED` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 29`)** | `body.sm`, `border.width.default`, `border.width.strong`, `color.border.default`, `color.border.disabled`, `color.border.strong`, `color.focus.ring`, `color.focus.ringOffset`, `color.selection.backgroundStrong`, `color.selection.foregroundStrong`, `color.status.danger.border`, `color.surface.default`, `color.surface.disabled`, `color.surface.subtle`, `color.text.disabled`, `color.text.primary`, `focusRingOffset`, `focusRingWidth`, `icon.size.md`, `icon.size.sm`, `icon.size.xs`, `label.md`, `motion.duration.fast`, `motion.easing.standard`, `opacity.disabled`, `radius.full`, `radius.sm`, `space.2`, `space.3` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | `color.surface.default`, `color.surface.subtle`, `color.surface.disabled`, `color.text.primary`, `color.text.disabled`, `color.border.default`, `color.border.strong`, `color.border.disabled`, `color.selection.backgroundStrong`, `color.selection.foregroundStrong`, `color.status.danger.border`, `color.focus.ring`, `color.focus.ringOffset` |
| 10 | **Typography Token Mappings** | `body.sm`, `label.md` |
| 11 | **Spacing Token Mappings** | `space.2`, `space.3` |
| 12 | **Sizing Token Mappings** | `icon.size.xs`, `icon.size.sm`, `icon.size.md`, `focusRingWidth`, `focusRingOffset` |
| 13 | **Radius Mappings** | `radius.sm`, `radius.full` |
| 14 | **Border Mappings** | `border.width.default`, `border.width.strong` |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | `motion.duration.fast`, `motion.easing.standard`, `opacity.disabled` |
| 17 | **Interactive State Mappings** | **Disabled**: `color.surface.disabled` + `color.text.disabled` + `color.border.disabled` + `opacity.disabled` (WCAG 1.4.3 inactive UI exemption); **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | Context/prop driven (`EVRA-COMP` Sec. 16.4) |
| 19 | **Size-Specific Mappings** | `sm`, `md`, `lg` visual indicators with mandatory `>= 24x24px` (Web) / `>= 44pt`/`48dp` `hitSlop` (Native) |
| 20 | **Light Theme Mappings** | `color.surface.default` -> #FFFFFF; `color.surface.subtle` -> #F1F5F9; `color.surface.disabled` -> #F1F5F9; `color.text.primary` -> #0F172B |
| 21 | **Dark Theme Mappings** | `color.surface.default` -> #0F172B; `color.surface.subtle` -> #1D293D; `color.surface.disabled` -> #1D293D; `color.text.primary` -> #F8FAFC |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-005`, `A11Y-009`, `A11Y-010`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Control boundary `>= 3.0:1`; checkmark/thumb ink `>= 4.5:1`; focus halo `>= 5.13:1` |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/02-forms/EVRA-COMP-032-slider.md) (`EVRA-DOC-426`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | Exact scalar floats for `opacity.disabled` (`~0.50`) and `opacity.scrim` (`0.50` L / `0.70` D) require schema emission constant lock in M05.9 |
| 28 | **Mapping Validation Status** | `VALIDATED_WITH_CARRIED_SCALE_NOTES` |

## <a id="evra-comp-033"></a>`EVRA-COMP-033` — `Rating`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-033` |
| 2 | **Component Name** | `Rating` |
| 3 | **Domain** | `02-forms` |
| 4 | **Category** | `CAT-009` — Numeric & Range Controls |
| 5 | **Architecture Classification (`ADR-003`)** | `HEADLESS_AND_STYLED` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 31`)** | `body.sm`, `border.width.default`, `border.width.strong`, `color.border.default`, `color.border.disabled`, `color.border.strong`, `color.focus.ring`, `color.focus.ringOffset`, `color.selection.backgroundStrong`, `color.selection.foregroundStrong`, `color.status.danger.border`, `color.status.warning.border`, `color.status.warning.icon`, `color.surface.default`, `color.surface.disabled`, `color.surface.subtle`, `color.text.disabled`, `color.text.primary`, `focusRingOffset`, `focusRingWidth`, `icon.size.md`, `icon.size.sm`, `icon.size.xs`, `label.md`, `motion.duration.fast`, `motion.easing.standard`, `opacity.disabled`, `radius.full`, `radius.sm`, `space.2`, `space.3` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | `color.surface.default`, `color.surface.subtle`, `color.surface.disabled`, `color.text.primary`, `color.text.disabled`, `color.border.default`, `color.border.strong`, `color.border.disabled`, `color.selection.backgroundStrong`, `color.selection.foregroundStrong`, `color.status.danger.border`, `color.focus.ring`, `color.focus.ringOffset`, `color.status.warning.border`, `color.status.warning.icon` |
| 10 | **Typography Token Mappings** | `body.sm`, `label.md` |
| 11 | **Spacing Token Mappings** | `space.2`, `space.3` |
| 12 | **Sizing Token Mappings** | `icon.size.xs`, `icon.size.sm`, `icon.size.md`, `focusRingWidth`, `focusRingOffset` |
| 13 | **Radius Mappings** | `radius.sm`, `radius.full` |
| 14 | **Border Mappings** | `border.width.default`, `border.width.strong` |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | `motion.duration.fast`, `motion.easing.standard`, `opacity.disabled` |
| 17 | **Interactive State Mappings** | **Disabled**: `color.surface.disabled` + `color.text.disabled` + `color.border.disabled` + `opacity.disabled` (WCAG 1.4.3 inactive UI exemption); **ReadOnly**: `color.surface.subtle` + `color.text.primary` + non-editable border (`color.border.subtle`/`default`); **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | Context/prop driven (`EVRA-COMP` Sec. 16.4) |
| 19 | **Size-Specific Mappings** | `sm`, `md`, `lg` visual indicators with mandatory `>= 24x24px` (Web) / `>= 44pt`/`48dp` `hitSlop` (Native) |
| 20 | **Light Theme Mappings** | `color.surface.default` -> #FFFFFF; `color.surface.subtle` -> #F1F5F9; `color.surface.disabled` -> #F1F5F9; `color.text.primary` -> #0F172B |
| 21 | **Dark Theme Mappings** | `color.surface.default` -> #0F172B; `color.surface.subtle` -> #1D293D; `color.surface.disabled` -> #1D293D; `color.text.primary` -> #F8FAFC |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-005`, `A11Y-009`, `A11Y-010`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Control boundary `>= 3.0:1`; checkmark/thumb ink `>= 4.5:1`; focus halo `>= 5.13:1` |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/02-forms/EVRA-COMP-033-rating.md) (`EVRA-DOC-427`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | Exact scalar floats for `opacity.disabled` (`~0.50`) and `opacity.scrim` (`0.50` L / `0.70` D) require schema emission constant lock in M05.9 |
| 28 | **Mapping Validation Status** | `VALIDATED_WITH_CARRIED_SCALE_NOTES` |

## <a id="evra-comp-034"></a>`EVRA-COMP-034` — `Checkbox`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-034` |
| 2 | **Component Name** | `Checkbox` |
| 3 | **Domain** | `02-forms` |
| 4 | **Category** | `CAT-010` — Selection Controls |
| 5 | **Architecture Classification (`ADR-003`)** | `HEADLESS_AND_STYLED` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 29`)** | `body.sm`, `border.width.default`, `border.width.strong`, `color.border.default`, `color.border.disabled`, `color.border.strong`, `color.focus.ring`, `color.focus.ringOffset`, `color.selection.backgroundStrong`, `color.selection.foregroundStrong`, `color.status.danger.border`, `color.surface.default`, `color.surface.disabled`, `color.surface.subtle`, `color.text.disabled`, `color.text.primary`, `focusRingOffset`, `focusRingWidth`, `icon.size.md`, `icon.size.sm`, `icon.size.xs`, `label.md`, `motion.duration.fast`, `motion.easing.standard`, `opacity.disabled`, `radius.full`, `radius.sm`, `space.2`, `space.3` |
| 8 | **Layer 3 Component Token Definitions** | `checkbox.borderUnchecked` (`--evra-checkbox-borde\1-\2nchecked` -> `color.border.default`); `checkbox.backgroundChecked` (`--evra-checkbox-backgroun\1-\2hecked` -> `color.selection.backgroundStrong`); `checkbox.indicatorForeground` (`--evra-checkbox-indicato\1-\2oreground` -> `color.selection.foregroundStrong`) |
| 9 | **Color Token Mappings** | `color.surface.default`, `color.surface.subtle`, `color.surface.disabled`, `color.text.primary`, `color.text.disabled`, `color.border.default`, `color.border.strong`, `color.border.disabled`, `color.selection.backgroundStrong`, `color.selection.foregroundStrong`, `color.status.danger.border`, `color.focus.ring`, `color.focus.ringOffset` |
| 10 | **Typography Token Mappings** | `body.sm`, `label.md` |
| 11 | **Spacing Token Mappings** | `space.2`, `space.3` |
| 12 | **Sizing Token Mappings** | `icon.size.xs`, `icon.size.sm`, `icon.size.md`, `focusRingWidth`, `focusRingOffset` |
| 13 | **Radius Mappings** | `radius.sm`, `radius.full` |
| 14 | **Border Mappings** | `border.width.default`, `border.width.strong` |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | `motion.duration.fast`, `motion.easing.standard`, `opacity.disabled` |
| 17 | **Interactive State Mappings** | **Disabled**: `color.surface.disabled` + `color.text.disabled` + `color.border.disabled` + `opacity.disabled` (WCAG 1.4.3 inactive UI exemption); **Error / Invalid**: `color.status.danger.border` (`4.77:1` L / `6.17:1` D) + `color.status.danger.foreground` / `icon`; **Selected / Checked**: `color.selection.background` + `foreground` (items) or `backgroundStrong` + `foregroundStrong` (controls); **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | Context/prop driven (`EVRA-COMP` Sec. 16.4) |
| 19 | **Size-Specific Mappings** | `sm`, `md`, `lg` visual indicators with mandatory `>= 24x24px` (Web) / `>= 44pt`/`48dp` `hitSlop` (Native) |
| 20 | **Light Theme Mappings** | `color.surface.default` -> #FFFFFF; `color.surface.subtle` -> #F1F5F9; `color.surface.disabled` -> #F1F5F9; `color.text.primary` -> #0F172B |
| 21 | **Dark Theme Mappings** | `color.surface.default` -> #0F172B; `color.surface.subtle` -> #1D293D; `color.surface.disabled` -> #1D293D; `color.text.primary` -> #F8FAFC |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-005`, `A11Y-009`, `A11Y-010`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Control boundary `>= 3.0:1`; checkmark/thumb ink `>= 4.5:1`; focus halo `>= 5.13:1` |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/02-forms/EVRA-COMP-034-checkbox.md) (`EVRA-DOC-428`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | Exact scalar floats for `opacity.disabled` (`~0.50`) and `opacity.scrim` (`0.50` L / `0.70` D) require schema emission constant lock in M05.9 |
| 28 | **Mapping Validation Status** | `VALIDATED_WITH_CARRIED_SCALE_NOTES` |

## <a id="evra-comp-035"></a>`EVRA-COMP-035` — `CheckboxGroup`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-035` |
| 2 | **Component Name** | `CheckboxGroup` |
| 3 | **Domain** | `02-forms` |
| 4 | **Category** | `CAT-010` — Selection Controls |
| 5 | **Architecture Classification (`ADR-003`)** | `HEADLESS_AND_STYLED` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 29`)** | `body.sm`, `border.width.default`, `border.width.strong`, `color.border.default`, `color.border.disabled`, `color.border.strong`, `color.focus.ring`, `color.focus.ringOffset`, `color.selection.backgroundStrong`, `color.selection.foregroundStrong`, `color.status.danger.border`, `color.surface.default`, `color.surface.disabled`, `color.surface.subtle`, `color.text.disabled`, `color.text.primary`, `focusRingOffset`, `focusRingWidth`, `icon.size.md`, `icon.size.sm`, `icon.size.xs`, `label.md`, `motion.duration.fast`, `motion.easing.standard`, `opacity.disabled`, `radius.full`, `radius.sm`, `space.2`, `space.3` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | `color.surface.default`, `color.surface.subtle`, `color.surface.disabled`, `color.text.primary`, `color.text.disabled`, `color.border.default`, `color.border.strong`, `color.border.disabled`, `color.selection.backgroundStrong`, `color.selection.foregroundStrong`, `color.status.danger.border`, `color.focus.ring`, `color.focus.ringOffset` |
| 10 | **Typography Token Mappings** | `body.sm`, `label.md` |
| 11 | **Spacing Token Mappings** | `space.2`, `space.3` |
| 12 | **Sizing Token Mappings** | `icon.size.xs`, `icon.size.sm`, `icon.size.md`, `focusRingWidth`, `focusRingOffset` |
| 13 | **Radius Mappings** | `radius.sm`, `radius.full` |
| 14 | **Border Mappings** | `border.width.default`, `border.width.strong` |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | `motion.duration.fast`, `motion.easing.standard`, `opacity.disabled` |
| 17 | **Interactive State Mappings** | **Disabled**: `color.surface.disabled` + `color.text.disabled` + `color.border.disabled` + `opacity.disabled` (WCAG 1.4.3 inactive UI exemption); **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | Context/prop driven (`EVRA-COMP` Sec. 16.4) |
| 19 | **Size-Specific Mappings** | `sm`, `md`, `lg` visual indicators with mandatory `>= 24x24px` (Web) / `>= 44pt`/`48dp` `hitSlop` (Native) |
| 20 | **Light Theme Mappings** | `color.surface.default` -> #FFFFFF; `color.surface.subtle` -> #F1F5F9; `color.surface.disabled` -> #F1F5F9; `color.text.primary` -> #0F172B |
| 21 | **Dark Theme Mappings** | `color.surface.default` -> #0F172B; `color.surface.subtle` -> #1D293D; `color.surface.disabled` -> #1D293D; `color.text.primary` -> #F8FAFC |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-005`, `A11Y-009`, `A11Y-010`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Control boundary `>= 3.0:1`; checkmark/thumb ink `>= 4.5:1`; focus halo `>= 5.13:1` |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/02-forms/EVRA-COMP-035-checkbox-group.md) (`EVRA-DOC-429`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | Exact scalar floats for `opacity.disabled` (`~0.50`) and `opacity.scrim` (`0.50` L / `0.70` D) require schema emission constant lock in M05.9 |
| 28 | **Mapping Validation Status** | `VALIDATED_WITH_CARRIED_SCALE_NOTES` |

## <a id="evra-comp-036"></a>`EVRA-COMP-036` — `Radio`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-036` |
| 2 | **Component Name** | `Radio` |
| 3 | **Domain** | `02-forms` |
| 4 | **Category** | `CAT-010` — Selection Controls |
| 5 | **Architecture Classification (`ADR-003`)** | `HEADLESS_AND_STYLED` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 29`)** | `body.sm`, `border.width.default`, `border.width.strong`, `color.border.default`, `color.border.disabled`, `color.border.strong`, `color.focus.ring`, `color.focus.ringOffset`, `color.selection.backgroundStrong`, `color.selection.foregroundStrong`, `color.status.danger.border`, `color.surface.default`, `color.surface.disabled`, `color.surface.subtle`, `color.text.disabled`, `color.text.primary`, `focusRingOffset`, `focusRingWidth`, `icon.size.md`, `icon.size.sm`, `icon.size.xs`, `label.md`, `motion.duration.fast`, `motion.easing.standard`, `opacity.disabled`, `radius.full`, `radius.sm`, `space.2`, `space.3` |
| 8 | **Layer 3 Component Token Definitions** | `radio.borderUnchecked` (`--evra-radio-borde\1-\2nchecked` -> `color.border.default`); `radio.dotChecked` (`--evra-radio-do\1-\2hecked` -> `color.selection.backgroundStrong`) |
| 9 | **Color Token Mappings** | `color.surface.default`, `color.surface.subtle`, `color.surface.disabled`, `color.text.primary`, `color.text.disabled`, `color.border.default`, `color.border.strong`, `color.border.disabled`, `color.selection.backgroundStrong`, `color.selection.foregroundStrong`, `color.status.danger.border`, `color.focus.ring`, `color.focus.ringOffset` |
| 10 | **Typography Token Mappings** | `body.sm`, `label.md` |
| 11 | **Spacing Token Mappings** | `space.2`, `space.3` |
| 12 | **Sizing Token Mappings** | `icon.size.xs`, `icon.size.sm`, `icon.size.md`, `focusRingWidth`, `focusRingOffset` |
| 13 | **Radius Mappings** | `radius.sm`, `radius.full` |
| 14 | **Border Mappings** | `border.width.default`, `border.width.strong` |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | `motion.duration.fast`, `motion.easing.standard`, `opacity.disabled` |
| 17 | **Interactive State Mappings** | **Disabled**: `color.surface.disabled` + `color.text.disabled` + `color.border.disabled` + `opacity.disabled` (WCAG 1.4.3 inactive UI exemption); **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | Context/prop driven (`EVRA-COMP` Sec. 16.4) |
| 19 | **Size-Specific Mappings** | `sm`, `md`, `lg` visual indicators with mandatory `>= 24x24px` (Web) / `>= 44pt`/`48dp` `hitSlop` (Native) |
| 20 | **Light Theme Mappings** | `color.surface.default` -> #FFFFFF; `color.surface.subtle` -> #F1F5F9; `color.surface.disabled` -> #F1F5F9; `color.text.primary` -> #0F172B |
| 21 | **Dark Theme Mappings** | `color.surface.default` -> #0F172B; `color.surface.subtle` -> #1D293D; `color.surface.disabled` -> #1D293D; `color.text.primary` -> #F8FAFC |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-005`, `A11Y-009`, `A11Y-010`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Control boundary `>= 3.0:1`; checkmark/thumb ink `>= 4.5:1`; focus halo `>= 5.13:1` |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/02-forms/EVRA-COMP-036-radio.md) (`EVRA-DOC-430`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | Exact scalar floats for `opacity.disabled` (`~0.50`) and `opacity.scrim` (`0.50` L / `0.70` D) require schema emission constant lock in M05.9 |
| 28 | **Mapping Validation Status** | `VALIDATED_WITH_CARRIED_SCALE_NOTES` |

## <a id="evra-comp-037"></a>`EVRA-COMP-037` — `RadioGroup`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-037` |
| 2 | **Component Name** | `RadioGroup` |
| 3 | **Domain** | `02-forms` |
| 4 | **Category** | `CAT-010` — Selection Controls |
| 5 | **Architecture Classification (`ADR-003`)** | `HEADLESS_AND_STYLED` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 29`)** | `body.sm`, `border.width.default`, `border.width.strong`, `color.border.default`, `color.border.disabled`, `color.border.strong`, `color.focus.ring`, `color.focus.ringOffset`, `color.selection.backgroundStrong`, `color.selection.foregroundStrong`, `color.status.danger.border`, `color.surface.default`, `color.surface.disabled`, `color.surface.subtle`, `color.text.disabled`, `color.text.primary`, `focusRingOffset`, `focusRingWidth`, `icon.size.md`, `icon.size.sm`, `icon.size.xs`, `label.md`, `motion.duration.fast`, `motion.easing.standard`, `opacity.disabled`, `radius.full`, `radius.sm`, `space.2`, `space.3` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | `color.surface.default`, `color.surface.subtle`, `color.surface.disabled`, `color.text.primary`, `color.text.disabled`, `color.border.default`, `color.border.strong`, `color.border.disabled`, `color.selection.backgroundStrong`, `color.selection.foregroundStrong`, `color.status.danger.border`, `color.focus.ring`, `color.focus.ringOffset` |
| 10 | **Typography Token Mappings** | `body.sm`, `label.md` |
| 11 | **Spacing Token Mappings** | `space.2`, `space.3` |
| 12 | **Sizing Token Mappings** | `icon.size.xs`, `icon.size.sm`, `icon.size.md`, `focusRingWidth`, `focusRingOffset` |
| 13 | **Radius Mappings** | `radius.sm`, `radius.full` |
| 14 | **Border Mappings** | `border.width.default`, `border.width.strong` |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | `motion.duration.fast`, `motion.easing.standard`, `opacity.disabled` |
| 17 | **Interactive State Mappings** | **Disabled**: `color.surface.disabled` + `color.text.disabled` + `color.border.disabled` + `opacity.disabled` (WCAG 1.4.3 inactive UI exemption); **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | Context/prop driven (`EVRA-COMP` Sec. 16.4) |
| 19 | **Size-Specific Mappings** | `sm`, `md`, `lg` visual indicators with mandatory `>= 24x24px` (Web) / `>= 44pt`/`48dp` `hitSlop` (Native) |
| 20 | **Light Theme Mappings** | `color.surface.default` -> #FFFFFF; `color.surface.subtle` -> #F1F5F9; `color.surface.disabled` -> #F1F5F9; `color.text.primary` -> #0F172B |
| 21 | **Dark Theme Mappings** | `color.surface.default` -> #0F172B; `color.surface.subtle` -> #1D293D; `color.surface.disabled` -> #1D293D; `color.text.primary` -> #F8FAFC |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-005`, `A11Y-009`, `A11Y-010`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Control boundary `>= 3.0:1`; checkmark/thumb ink `>= 4.5:1`; focus halo `>= 5.13:1` |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/02-forms/EVRA-COMP-037-radio-group.md) (`EVRA-DOC-431`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | Exact scalar floats for `opacity.disabled` (`~0.50`) and `opacity.scrim` (`0.50` L / `0.70` D) require schema emission constant lock in M05.9 |
| 28 | **Mapping Validation Status** | `VALIDATED_WITH_CARRIED_SCALE_NOTES` |

## <a id="evra-comp-038"></a>`EVRA-COMP-038` — `Switch`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-038` |
| 2 | **Component Name** | `Switch` |
| 3 | **Domain** | `02-forms` |
| 4 | **Category** | `CAT-010` — Selection Controls |
| 5 | **Architecture Classification (`ADR-003`)** | `HEADLESS_AND_STYLED` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 29`)** | `body.sm`, `border.width.default`, `border.width.strong`, `color.border.default`, `color.border.disabled`, `color.border.strong`, `color.focus.ring`, `color.focus.ringOffset`, `color.selection.backgroundStrong`, `color.selection.foregroundStrong`, `color.status.danger.border`, `color.surface.default`, `color.surface.disabled`, `color.surface.subtle`, `color.text.disabled`, `color.text.primary`, `focusRingOffset`, `focusRingWidth`, `icon.size.md`, `icon.size.sm`, `icon.size.xs`, `label.md`, `motion.duration.fast`, `motion.easing.standard`, `opacity.disabled`, `radius.full`, `radius.sm`, `space.2`, `space.3` |
| 8 | **Layer 3 Component Token Definitions** | `switch.trackUnchecked` (`--evra-switch-trac\1-\2nchecked` -> `color.border.default`); `switch.trackChecked` (`--evra-switch-trac\1-\2hecked` -> `color.selection.backgroundStrong`); `switch.thumb` (`--evra-switch-thumb` -> `color.selection.foregroundStrong`) |
| 9 | **Color Token Mappings** | `color.surface.default`, `color.surface.subtle`, `color.surface.disabled`, `color.text.primary`, `color.text.disabled`, `color.border.default`, `color.border.strong`, `color.border.disabled`, `color.selection.backgroundStrong`, `color.selection.foregroundStrong`, `color.status.danger.border`, `color.focus.ring`, `color.focus.ringOffset` |
| 10 | **Typography Token Mappings** | `body.sm`, `label.md` |
| 11 | **Spacing Token Mappings** | `space.2`, `space.3` |
| 12 | **Sizing Token Mappings** | `icon.size.xs`, `icon.size.sm`, `icon.size.md`, `focusRingWidth`, `focusRingOffset` |
| 13 | **Radius Mappings** | `radius.sm`, `radius.full` |
| 14 | **Border Mappings** | `border.width.default`, `border.width.strong` |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | `motion.duration.fast`, `motion.easing.standard`, `opacity.disabled` |
| 17 | **Interactive State Mappings** | **Disabled**: `color.surface.disabled` + `color.text.disabled` + `color.border.disabled` + `opacity.disabled` (WCAG 1.4.3 inactive UI exemption); **Selected / Checked**: `color.selection.background` + `foreground` (items) or `backgroundStrong` + `foregroundStrong` (controls); **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | Context/prop driven (`EVRA-COMP` Sec. 16.4) |
| 19 | **Size-Specific Mappings** | `sm`, `md`, `lg` visual indicators with mandatory `>= 24x24px` (Web) / `>= 44pt`/`48dp` `hitSlop` (Native) |
| 20 | **Light Theme Mappings** | `color.surface.default` -> #FFFFFF; `color.surface.subtle` -> #F1F5F9; `color.surface.disabled` -> #F1F5F9; `color.text.primary` -> #0F172B |
| 21 | **Dark Theme Mappings** | `color.surface.default` -> #0F172B; `color.surface.subtle` -> #1D293D; `color.surface.disabled` -> #1D293D; `color.text.primary` -> #F8FAFC |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-005`, `A11Y-009`, `A11Y-010`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Control boundary `>= 3.0:1`; checkmark/thumb ink `>= 4.5:1`; focus halo `>= 5.13:1` |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/02-forms/EVRA-COMP-038-switch.md) (`EVRA-DOC-432`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | Exact scalar floats for `opacity.disabled` (`~0.50`) and `opacity.scrim` (`0.50` L / `0.70` D) require schema emission constant lock in M05.9 |
| 28 | **Mapping Validation Status** | `VALIDATED_WITH_CARRIED_SCALE_NOTES` |

## <a id="evra-comp-039"></a>`EVRA-COMP-039` — `Select`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-039` |
| 2 | **Component Name** | `Select` |
| 3 | **Domain** | `02-forms` |
| 4 | **Category** | `CAT-011` — Select & Combobox |
| 5 | **Architecture Classification (`ADR-003`)** | `HEADLESS_AND_STYLED` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 46`)** | `body.md`, `body.sm`, `border.width.default`, `border.width.strong`, `caption`, `color.border.brand`, `color.border.default`, `color.border.strong`, `color.border.subtle`, `color.focus.ring`, `color.selection.background`, `color.selection.backgroundStrong`, `color.selection.foreground`, `color.selection.foregroundStrong`, `color.status.danger.border`, `color.status.danger.foreground`, `color.surface.brandSubtle`, `color.surface.default`, `color.surface.disabled`, `color.surface.overlay`, `color.surface.subtle`, `color.text.disabled`, `color.text.muted`, `color.text.primary`, `color.text.secondary`, `control.height.lg`, `control.height.md`, `control.height.sm`, `elevation.3`, `focusRingWidth`, `icon.size.md`, `icon.size.sm`, `label.md`, `motion.duration.fast`, `motion.duration.normal`, `motion.easing.decelerate`, `motion.easing.standard`, `opacity.disabled`, `radius.lg`, `radius.md`, `space.1`, `space.2`, `space.3`, `space.4`, `zIndex.dropdown`, `zIndex.popover` |
| 8 | **Layer 3 Component Token Definitions** | `select.triggerBackground` (`--evra-select-trigge\1-\2ackground` -> `color.surface.default`); `select.menuBackground` (`--evra-select-men\1-\2ackground` -> `color.surface.overlay`); `select.optionSelectedBackground` (`--evra-select-optio\1-\2electe\1-\2ackground` -> `color.selection.background`); `select.optionSelectedForeground` (`--evra-select-optio\1-\2electe\1-\2oreground` -> `color.selection.foreground`) |
| 9 | **Color Token Mappings** | `color.surface.default`, `color.surface.subtle`, `color.surface.overlay`, `color.surface.disabled`, `color.surface.brandSubtle`, `color.text.primary`, `color.text.secondary`, `color.text.muted`, `color.text.disabled`, `color.border.default`, `color.border.subtle`, `color.border.strong`, `color.border.brand`, `color.selection.background`, `color.selection.backgroundStrong`, `color.selection.foreground`, `color.selection.foregroundStrong`, `color.status.danger.border`, `color.status.danger.foreground`, `color.focus.ring` |
| 10 | **Typography Token Mappings** | `body.sm`, `body.md`, `label.md`, `caption` |
| 11 | **Spacing Token Mappings** | `space.1`, `space.2`, `space.3`, `space.4` |
| 12 | **Sizing Token Mappings** | `control.height.sm`, `control.height.md`, `control.height.lg`, `icon.size.sm`, `icon.size.md`, `focusRingWidth` |
| 13 | **Radius Mappings** | `radius.md`, `radius.lg` |
| 14 | **Border Mappings** | `border.width.default`, `border.width.strong` |
| 15 | **Elevation & Z-Index Mappings** | `elevation.3`, `zIndex.dropdown`, `zIndex.popover` |
| 16 | **Motion Token Mappings** | `motion.duration.fast`, `motion.duration.normal`, `motion.easing.standard`, `motion.easing.decelerate`, `opacity.disabled` |
| 17 | **Interactive State Mappings** | **Disabled**: `color.surface.disabled` + `color.text.disabled` + `color.border.disabled` + `opacity.disabled` (WCAG 1.4.3 inactive UI exemption); **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | Context/prop driven (`EVRA-COMP` Sec. 16.4) |
| 19 | **Size-Specific Mappings** | Parent/content sized |
| 20 | **Light Theme Mappings** | `color.surface.default` -> #FFFFFF; `color.surface.subtle` -> #F1F5F9; `color.surface.overlay` -> #FFFFFF; `color.surface.disabled` -> #F1F5F9 |
| 21 | **Dark Theme Mappings** | `color.surface.default` -> #0F172B; `color.surface.subtle` -> #1D293D; `color.surface.overlay` -> #1D293D; `color.surface.disabled` -> #1D293D |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-005`, `A11Y-009`, `A11Y-010`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Dropdown options `10.05:1` (L) / `10.98:1` (D) selected; trigger border `>= 3.0:1`; `DES-PROP-010` enforced: Light `color.text.muted` (`4.35:1`) is prohibited atop `color.surface.subtle` (`#F1F5F9`); use `color.text.secondary` (`6.92:1`) on subtle fills |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/02-forms/EVRA-COMP-039-select.md) (`EVRA-DOC-433`, `v0.3.0`; subcomponents: `None` *(no frozen M2.2.5 standalone entry in `EVRA-DOC-370`)* — internal declarative sub-parts: `Select.Trigger` (`SelectTrigger`), `Select.Content` (`SelectContent`), `Select.Option` (`SelectOption`), `Select.OptionGroup` (`SelectOptionGroup`)) |
| 27 | **Unresolved Issues** | Exact scalar floats for `opacity.disabled` (`~0.50`) and `opacity.scrim` (`0.50` L / `0.70` D) require schema emission constant lock in M05.9; Numeric `zIndex` strata integers deferred to M05.9 CSS scale lock (`EVRA-DOC-590` Sec. 6) |
| 28 | **Mapping Validation Status** | `VALIDATED_WITH_CARRIED_SCALE_NOTES` |

## <a id="evra-comp-040"></a>`EVRA-COMP-040` — `Option`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-040` |
| 2 | **Component Name** | `Option` |
| 3 | **Domain** | `02-forms` |
| 4 | **Category** | `CAT-011` — Select & Combobox |
| 5 | **Architecture Classification (`ADR-003`)** | `HEADLESS_AND_STYLED` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 46`)** | `body.md`, `body.sm`, `border.width.default`, `border.width.strong`, `caption`, `color.border.brand`, `color.border.default`, `color.border.strong`, `color.border.subtle`, `color.focus.ring`, `color.selection.background`, `color.selection.backgroundStrong`, `color.selection.foreground`, `color.selection.foregroundStrong`, `color.status.danger.border`, `color.status.danger.foreground`, `color.surface.brandSubtle`, `color.surface.default`, `color.surface.disabled`, `color.surface.overlay`, `color.surface.subtle`, `color.text.disabled`, `color.text.muted`, `color.text.primary`, `color.text.secondary`, `control.height.lg`, `control.height.md`, `control.height.sm`, `elevation.3`, `focusRingWidth`, `icon.size.md`, `icon.size.sm`, `label.md`, `motion.duration.fast`, `motion.duration.normal`, `motion.easing.decelerate`, `motion.easing.standard`, `opacity.disabled`, `radius.lg`, `radius.md`, `space.1`, `space.2`, `space.3`, `space.4`, `zIndex.dropdown`, `zIndex.popover` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | `color.surface.default`, `color.surface.subtle`, `color.surface.overlay`, `color.surface.disabled`, `color.surface.brandSubtle`, `color.text.primary`, `color.text.secondary`, `color.text.muted`, `color.text.disabled`, `color.border.default`, `color.border.subtle`, `color.border.strong`, `color.border.brand`, `color.selection.background`, `color.selection.backgroundStrong`, `color.selection.foreground`, `color.selection.foregroundStrong`, `color.status.danger.border`, `color.status.danger.foreground`, `color.focus.ring` |
| 10 | **Typography Token Mappings** | `body.sm`, `body.md`, `label.md`, `caption` |
| 11 | **Spacing Token Mappings** | `space.1`, `space.2`, `space.3`, `space.4` |
| 12 | **Sizing Token Mappings** | `control.height.sm`, `control.height.md`, `control.height.lg`, `icon.size.sm`, `icon.size.md`, `focusRingWidth` |
| 13 | **Radius Mappings** | `radius.md`, `radius.lg` |
| 14 | **Border Mappings** | `border.width.default`, `border.width.strong` |
| 15 | **Elevation & Z-Index Mappings** | `elevation.3`, `zIndex.dropdown`, `zIndex.popover` |
| 16 | **Motion Token Mappings** | `motion.duration.fast`, `motion.duration.normal`, `motion.easing.standard`, `motion.easing.decelerate`, `opacity.disabled` |
| 17 | **Interactive State Mappings** | **Disabled**: `color.surface.disabled` + `color.text.disabled` + `color.border.disabled` + `opacity.disabled` (WCAG 1.4.3 inactive UI exemption); **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | Parent-owned child item inside `Select` / `Autocomplete` / `Combobox` (inherits menu elevation/surface) |
| 19 | **Size-Specific Mappings** | Parent/content sized |
| 20 | **Light Theme Mappings** | `color.surface.default` -> #FFFFFF; `color.surface.subtle` -> #F1F5F9; `color.surface.overlay` -> #FFFFFF; `color.surface.disabled` -> #F1F5F9 |
| 21 | **Dark Theme Mappings** | `color.surface.default` -> #0F172B; `color.surface.subtle` -> #1D293D; `color.surface.overlay` -> #1D293D; `color.surface.disabled` -> #1D293D |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-005`, `A11Y-009`, `A11Y-010`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Dropdown options `10.05:1` (L) / `10.98:1` (D) selected; trigger border `>= 3.0:1`; `DES-PROP-010` enforced: Light `color.text.muted` (`4.35:1`) is prohibited atop `color.surface.subtle` (`#F1F5F9`); use `color.text.secondary` (`6.92:1`) on subtle fills |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/02-forms/EVRA-COMP-040-option.md) (`EVRA-DOC-434`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | Exact scalar floats for `opacity.disabled` (`~0.50`) and `opacity.scrim` (`0.50` L / `0.70` D) require schema emission constant lock in M05.9; Numeric `zIndex` strata integers deferred to M05.9 CSS scale lock (`EVRA-DOC-590` Sec. 6) |
| 28 | **Mapping Validation Status** | `VALIDATED_WITH_CARRIED_SCALE_NOTES` |

## <a id="evra-comp-041"></a>`EVRA-COMP-041` — `Autocomplete`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-041` |
| 2 | **Component Name** | `Autocomplete` |
| 3 | **Domain** | `02-forms` |
| 4 | **Category** | `CAT-011` — Select & Combobox |
| 5 | **Architecture Classification (`ADR-003`)** | `HEADLESS_AND_STYLED` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 46`)** | `body.md`, `body.sm`, `border.width.default`, `border.width.strong`, `caption`, `color.border.brand`, `color.border.default`, `color.border.strong`, `color.border.subtle`, `color.focus.ring`, `color.selection.background`, `color.selection.backgroundStrong`, `color.selection.foreground`, `color.selection.foregroundStrong`, `color.status.danger.border`, `color.status.danger.foreground`, `color.surface.brandSubtle`, `color.surface.default`, `color.surface.disabled`, `color.surface.overlay`, `color.surface.subtle`, `color.text.disabled`, `color.text.muted`, `color.text.primary`, `color.text.secondary`, `control.height.lg`, `control.height.md`, `control.height.sm`, `elevation.3`, `focusRingWidth`, `icon.size.md`, `icon.size.sm`, `label.md`, `motion.duration.fast`, `motion.duration.normal`, `motion.easing.decelerate`, `motion.easing.standard`, `opacity.disabled`, `radius.lg`, `radius.md`, `space.1`, `space.2`, `space.3`, `space.4`, `zIndex.dropdown`, `zIndex.popover` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | `color.surface.default`, `color.surface.subtle`, `color.surface.overlay`, `color.surface.disabled`, `color.surface.brandSubtle`, `color.text.primary`, `color.text.secondary`, `color.text.muted`, `color.text.disabled`, `color.border.default`, `color.border.subtle`, `color.border.strong`, `color.border.brand`, `color.selection.background`, `color.selection.backgroundStrong`, `color.selection.foreground`, `color.selection.foregroundStrong`, `color.status.danger.border`, `color.status.danger.foreground`, `color.focus.ring` |
| 10 | **Typography Token Mappings** | `body.sm`, `body.md`, `label.md`, `caption` |
| 11 | **Spacing Token Mappings** | `space.1`, `space.2`, `space.3`, `space.4` |
| 12 | **Sizing Token Mappings** | `control.height.sm`, `control.height.md`, `control.height.lg`, `icon.size.sm`, `icon.size.md`, `focusRingWidth` |
| 13 | **Radius Mappings** | `radius.md`, `radius.lg` |
| 14 | **Border Mappings** | `border.width.default`, `border.width.strong` |
| 15 | **Elevation & Z-Index Mappings** | `elevation.3`, `zIndex.dropdown`, `zIndex.popover` |
| 16 | **Motion Token Mappings** | `motion.duration.fast`, `motion.duration.normal`, `motion.easing.standard`, `motion.easing.decelerate`, `opacity.disabled` |
| 17 | **Interactive State Mappings** | **Disabled**: `color.surface.disabled` + `color.text.disabled` + `color.border.disabled` + `opacity.disabled` (WCAG 1.4.3 inactive UI exemption); **Loading**: Preserves container tint/dimensions + renders foreground-matched `Spinner` (`motion.duration.slow`, `0ms` under reduced motion); **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | Context/prop driven (`EVRA-COMP` Sec. 16.4) |
| 19 | **Size-Specific Mappings** | Parent/content sized |
| 20 | **Light Theme Mappings** | `color.surface.default` -> #FFFFFF; `color.surface.subtle` -> #F1F5F9; `color.surface.overlay` -> #FFFFFF; `color.surface.disabled` -> #F1F5F9 |
| 21 | **Dark Theme Mappings** | `color.surface.default` -> #0F172B; `color.surface.subtle` -> #1D293D; `color.surface.overlay` -> #1D293D; `color.surface.disabled` -> #1D293D |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-005`, `A11Y-009`, `A11Y-010`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Dropdown options `10.05:1` (L) / `10.98:1` (D) selected; trigger border `>= 3.0:1`; `DES-PROP-010` enforced: Light `color.text.muted` (`4.35:1`) is prohibited atop `color.surface.subtle` (`#F1F5F9`); use `color.text.secondary` (`6.92:1`) on subtle fills |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/02-forms/EVRA-COMP-041-autocomplete.md) (`EVRA-DOC-435`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | Exact scalar floats for `opacity.disabled` (`~0.50`) and `opacity.scrim` (`0.50` L / `0.70` D) require schema emission constant lock in M05.9; Numeric `zIndex` strata integers deferred to M05.9 CSS scale lock (`EVRA-DOC-590` Sec. 6) |
| 28 | **Mapping Validation Status** | `VALIDATED_WITH_CARRIED_SCALE_NOTES` |

## <a id="evra-comp-042"></a>`EVRA-COMP-042` — `Combobox`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-042` |
| 2 | **Component Name** | `Combobox` |
| 3 | **Domain** | `02-forms` |
| 4 | **Category** | `CAT-011` — Select & Combobox |
| 5 | **Architecture Classification (`ADR-003`)** | `HEADLESS_AND_STYLED` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 46`)** | `body.md`, `body.sm`, `border.width.default`, `border.width.strong`, `caption`, `color.border.brand`, `color.border.default`, `color.border.strong`, `color.border.subtle`, `color.focus.ring`, `color.selection.background`, `color.selection.backgroundStrong`, `color.selection.foreground`, `color.selection.foregroundStrong`, `color.status.danger.border`, `color.status.danger.foreground`, `color.surface.brandSubtle`, `color.surface.default`, `color.surface.disabled`, `color.surface.overlay`, `color.surface.subtle`, `color.text.disabled`, `color.text.muted`, `color.text.primary`, `color.text.secondary`, `control.height.lg`, `control.height.md`, `control.height.sm`, `elevation.3`, `focusRingWidth`, `icon.size.md`, `icon.size.sm`, `label.md`, `motion.duration.fast`, `motion.duration.normal`, `motion.easing.decelerate`, `motion.easing.standard`, `opacity.disabled`, `radius.lg`, `radius.md`, `space.1`, `space.2`, `space.3`, `space.4`, `zIndex.dropdown`, `zIndex.popover` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | `color.surface.default`, `color.surface.subtle`, `color.surface.overlay`, `color.surface.disabled`, `color.surface.brandSubtle`, `color.text.primary`, `color.text.secondary`, `color.text.muted`, `color.text.disabled`, `color.border.default`, `color.border.subtle`, `color.border.strong`, `color.border.brand`, `color.selection.background`, `color.selection.backgroundStrong`, `color.selection.foreground`, `color.selection.foregroundStrong`, `color.status.danger.border`, `color.status.danger.foreground`, `color.focus.ring` |
| 10 | **Typography Token Mappings** | `body.sm`, `body.md`, `label.md`, `caption` |
| 11 | **Spacing Token Mappings** | `space.1`, `space.2`, `space.3`, `space.4` |
| 12 | **Sizing Token Mappings** | `control.height.sm`, `control.height.md`, `control.height.lg`, `icon.size.sm`, `icon.size.md`, `focusRingWidth` |
| 13 | **Radius Mappings** | `radius.md`, `radius.lg` |
| 14 | **Border Mappings** | `border.width.default`, `border.width.strong` |
| 15 | **Elevation & Z-Index Mappings** | `elevation.3`, `zIndex.dropdown`, `zIndex.popover` |
| 16 | **Motion Token Mappings** | `motion.duration.fast`, `motion.duration.normal`, `motion.easing.standard`, `motion.easing.decelerate`, `opacity.disabled` |
| 17 | **Interactive State Mappings** | **Disabled**: `color.surface.disabled` + `color.text.disabled` + `color.border.disabled` + `opacity.disabled` (WCAG 1.4.3 inactive UI exemption); **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | Context/prop driven (`EVRA-COMP` Sec. 16.4) |
| 19 | **Size-Specific Mappings** | Parent/content sized |
| 20 | **Light Theme Mappings** | `color.surface.default` -> #FFFFFF; `color.surface.subtle` -> #F1F5F9; `color.surface.overlay` -> #FFFFFF; `color.surface.disabled` -> #F1F5F9 |
| 21 | **Dark Theme Mappings** | `color.surface.default` -> #0F172B; `color.surface.subtle` -> #1D293D; `color.surface.overlay` -> #1D293D; `color.surface.disabled` -> #1D293D |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-005`, `A11Y-009`, `A11Y-010`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Dropdown options `10.05:1` (L) / `10.98:1` (D) selected; trigger border `>= 3.0:1`; `DES-PROP-010` enforced: Light `color.text.muted` (`4.35:1`) is prohibited atop `color.surface.subtle` (`#F1F5F9`); use `color.text.secondary` (`6.92:1`) on subtle fills |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/02-forms/EVRA-COMP-042-combobox.md) (`EVRA-DOC-436`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | Exact scalar floats for `opacity.disabled` (`~0.50`) and `opacity.scrim` (`0.50` L / `0.70` D) require schema emission constant lock in M05.9; Numeric `zIndex` strata integers deferred to M05.9 CSS scale lock (`EVRA-DOC-590` Sec. 6) |
| 28 | **Mapping Validation Status** | `VALIDATED_WITH_CARRIED_SCALE_NOTES` |

## <a id="evra-comp-043"></a>`EVRA-COMP-043` — `DatePicker`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-043` |
| 2 | **Component Name** | `DatePicker` |
| 3 | **Domain** | `02-forms` |
| 4 | **Category** | `CAT-012` — Date & Time Pickers |
| 5 | **Architecture Classification (`ADR-003`)** | `HEADLESS_AND_STYLED` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 46`)** | `body.md`, `body.sm`, `border.width.default`, `border.width.strong`, `caption`, `color.border.brand`, `color.border.default`, `color.border.strong`, `color.border.subtle`, `color.focus.ring`, `color.selection.background`, `color.selection.backgroundStrong`, `color.selection.foreground`, `color.selection.foregroundStrong`, `color.status.danger.border`, `color.status.danger.foreground`, `color.surface.brandSubtle`, `color.surface.default`, `color.surface.disabled`, `color.surface.overlay`, `color.surface.subtle`, `color.text.disabled`, `color.text.muted`, `color.text.primary`, `color.text.secondary`, `control.height.lg`, `control.height.md`, `control.height.sm`, `elevation.3`, `focusRingWidth`, `icon.size.md`, `icon.size.sm`, `label.md`, `motion.duration.fast`, `motion.duration.normal`, `motion.easing.decelerate`, `motion.easing.standard`, `opacity.disabled`, `radius.lg`, `radius.md`, `space.1`, `space.2`, `space.3`, `space.4`, `zIndex.dropdown`, `zIndex.popover` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | `color.surface.default`, `color.surface.subtle`, `color.surface.overlay`, `color.surface.disabled`, `color.surface.brandSubtle`, `color.text.primary`, `color.text.secondary`, `color.text.muted`, `color.text.disabled`, `color.border.default`, `color.border.subtle`, `color.border.strong`, `color.border.brand`, `color.selection.background`, `color.selection.backgroundStrong`, `color.selection.foreground`, `color.selection.foregroundStrong`, `color.status.danger.border`, `color.status.danger.foreground`, `color.focus.ring` |
| 10 | **Typography Token Mappings** | `body.sm`, `body.md`, `label.md`, `caption` |
| 11 | **Spacing Token Mappings** | `space.1`, `space.2`, `space.3`, `space.4` |
| 12 | **Sizing Token Mappings** | `control.height.sm`, `control.height.md`, `control.height.lg`, `icon.size.sm`, `icon.size.md`, `focusRingWidth` |
| 13 | **Radius Mappings** | `radius.md`, `radius.lg` |
| 14 | **Border Mappings** | `border.width.default`, `border.width.strong` |
| 15 | **Elevation & Z-Index Mappings** | `elevation.3`, `zIndex.dropdown`, `zIndex.popover` |
| 16 | **Motion Token Mappings** | `motion.duration.fast`, `motion.duration.normal`, `motion.easing.standard`, `motion.easing.decelerate`, `opacity.disabled` |
| 17 | **Interactive State Mappings** | **Disabled**: `color.surface.disabled` + `color.text.disabled` + `color.border.disabled` + `opacity.disabled` (WCAG 1.4.3 inactive UI exemption); **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | Context/prop driven (`EVRA-COMP` Sec. 16.4) |
| 19 | **Size-Specific Mappings** | Parent/content sized |
| 20 | **Light Theme Mappings** | `color.surface.default` -> #FFFFFF; `color.surface.subtle` -> #F1F5F9; `color.surface.overlay` -> #FFFFFF; `color.surface.disabled` -> #F1F5F9 |
| 21 | **Dark Theme Mappings** | `color.surface.default` -> #0F172B; `color.surface.subtle` -> #1D293D; `color.surface.overlay` -> #1D293D; `color.surface.disabled` -> #1D293D |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-005`, `A11Y-009`, `A11Y-010`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Dropdown options `10.05:1` (L) / `10.98:1` (D) selected; trigger border `>= 3.0:1`; `DES-PROP-010` enforced: Light `color.text.muted` (`4.35:1`) is prohibited atop `color.surface.subtle` (`#F1F5F9`); use `color.text.secondary` (`6.92:1`) on subtle fills |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/02-forms/EVRA-COMP-043-date-picker.md) (`EVRA-DOC-437`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | Exact scalar floats for `opacity.disabled` (`~0.50`) and `opacity.scrim` (`0.50` L / `0.70` D) require schema emission constant lock in M05.9; Numeric `zIndex` strata integers deferred to M05.9 CSS scale lock (`EVRA-DOC-590` Sec. 6) |
| 28 | **Mapping Validation Status** | `VALIDATED_WITH_CARRIED_SCALE_NOTES` |

## <a id="evra-comp-044"></a>`EVRA-COMP-044` — `DateRangePicker`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-044` |
| 2 | **Component Name** | `DateRangePicker` |
| 3 | **Domain** | `02-forms` |
| 4 | **Category** | `CAT-012` — Date & Time Pickers |
| 5 | **Architecture Classification (`ADR-003`)** | `HEADLESS_AND_STYLED` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 46`)** | `body.md`, `body.sm`, `border.width.default`, `border.width.strong`, `caption`, `color.border.brand`, `color.border.default`, `color.border.strong`, `color.border.subtle`, `color.focus.ring`, `color.selection.background`, `color.selection.backgroundStrong`, `color.selection.foreground`, `color.selection.foregroundStrong`, `color.status.danger.border`, `color.status.danger.foreground`, `color.surface.brandSubtle`, `color.surface.default`, `color.surface.disabled`, `color.surface.overlay`, `color.surface.subtle`, `color.text.disabled`, `color.text.muted`, `color.text.primary`, `color.text.secondary`, `control.height.lg`, `control.height.md`, `control.height.sm`, `elevation.3`, `focusRingWidth`, `icon.size.md`, `icon.size.sm`, `label.md`, `motion.duration.fast`, `motion.duration.normal`, `motion.easing.decelerate`, `motion.easing.standard`, `opacity.disabled`, `radius.lg`, `radius.md`, `space.1`, `space.2`, `space.3`, `space.4`, `zIndex.dropdown`, `zIndex.popover` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | `color.surface.default`, `color.surface.subtle`, `color.surface.overlay`, `color.surface.disabled`, `color.surface.brandSubtle`, `color.text.primary`, `color.text.secondary`, `color.text.muted`, `color.text.disabled`, `color.border.default`, `color.border.subtle`, `color.border.strong`, `color.border.brand`, `color.selection.background`, `color.selection.backgroundStrong`, `color.selection.foreground`, `color.selection.foregroundStrong`, `color.status.danger.border`, `color.status.danger.foreground`, `color.focus.ring` |
| 10 | **Typography Token Mappings** | `body.sm`, `body.md`, `label.md`, `caption` |
| 11 | **Spacing Token Mappings** | `space.1`, `space.2`, `space.3`, `space.4` |
| 12 | **Sizing Token Mappings** | `control.height.sm`, `control.height.md`, `control.height.lg`, `icon.size.sm`, `icon.size.md`, `focusRingWidth` |
| 13 | **Radius Mappings** | `radius.md`, `radius.lg` |
| 14 | **Border Mappings** | `border.width.default`, `border.width.strong` |
| 15 | **Elevation & Z-Index Mappings** | `elevation.3`, `zIndex.dropdown`, `zIndex.popover` |
| 16 | **Motion Token Mappings** | `motion.duration.fast`, `motion.duration.normal`, `motion.easing.standard`, `motion.easing.decelerate`, `opacity.disabled` |
| 17 | **Interactive State Mappings** | **Disabled**: `color.surface.disabled` + `color.text.disabled` + `color.border.disabled` + `opacity.disabled` (WCAG 1.4.3 inactive UI exemption); **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | Context/prop driven (`EVRA-COMP` Sec. 16.4) |
| 19 | **Size-Specific Mappings** | Parent/content sized |
| 20 | **Light Theme Mappings** | `color.surface.default` -> #FFFFFF; `color.surface.subtle` -> #F1F5F9; `color.surface.overlay` -> #FFFFFF; `color.surface.disabled` -> #F1F5F9 |
| 21 | **Dark Theme Mappings** | `color.surface.default` -> #0F172B; `color.surface.subtle` -> #1D293D; `color.surface.overlay` -> #1D293D; `color.surface.disabled` -> #1D293D |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-005`, `A11Y-009`, `A11Y-010`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Dropdown options `10.05:1` (L) / `10.98:1` (D) selected; trigger border `>= 3.0:1`; `DES-PROP-010` enforced: Light `color.text.muted` (`4.35:1`) is prohibited atop `color.surface.subtle` (`#F1F5F9`); use `color.text.secondary` (`6.92:1`) on subtle fills |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/02-forms/EVRA-COMP-044-date-range-picker.md) (`EVRA-DOC-438`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | Exact scalar floats for `opacity.disabled` (`~0.50`) and `opacity.scrim` (`0.50` L / `0.70` D) require schema emission constant lock in M05.9; Numeric `zIndex` strata integers deferred to M05.9 CSS scale lock (`EVRA-DOC-590` Sec. 6) |
| 28 | **Mapping Validation Status** | `VALIDATED_WITH_CARRIED_SCALE_NOTES` |

## <a id="evra-comp-045"></a>`EVRA-COMP-045` — `TimePicker`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-045` |
| 2 | **Component Name** | `TimePicker` |
| 3 | **Domain** | `02-forms` |
| 4 | **Category** | `CAT-012` — Date & Time Pickers |
| 5 | **Architecture Classification (`ADR-003`)** | `HEADLESS_AND_STYLED` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 46`)** | `body.md`, `body.sm`, `border.width.default`, `border.width.strong`, `caption`, `color.border.brand`, `color.border.default`, `color.border.strong`, `color.border.subtle`, `color.focus.ring`, `color.selection.background`, `color.selection.backgroundStrong`, `color.selection.foreground`, `color.selection.foregroundStrong`, `color.status.danger.border`, `color.status.danger.foreground`, `color.surface.brandSubtle`, `color.surface.default`, `color.surface.disabled`, `color.surface.overlay`, `color.surface.subtle`, `color.text.disabled`, `color.text.muted`, `color.text.primary`, `color.text.secondary`, `control.height.lg`, `control.height.md`, `control.height.sm`, `elevation.3`, `focusRingWidth`, `icon.size.md`, `icon.size.sm`, `label.md`, `motion.duration.fast`, `motion.duration.normal`, `motion.easing.decelerate`, `motion.easing.standard`, `opacity.disabled`, `radius.lg`, `radius.md`, `space.1`, `space.2`, `space.3`, `space.4`, `zIndex.dropdown`, `zIndex.popover` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | `color.surface.default`, `color.surface.subtle`, `color.surface.overlay`, `color.surface.disabled`, `color.surface.brandSubtle`, `color.text.primary`, `color.text.secondary`, `color.text.muted`, `color.text.disabled`, `color.border.default`, `color.border.subtle`, `color.border.strong`, `color.border.brand`, `color.selection.background`, `color.selection.backgroundStrong`, `color.selection.foreground`, `color.selection.foregroundStrong`, `color.status.danger.border`, `color.status.danger.foreground`, `color.focus.ring` |
| 10 | **Typography Token Mappings** | `body.sm`, `body.md`, `label.md`, `caption` |
| 11 | **Spacing Token Mappings** | `space.1`, `space.2`, `space.3`, `space.4` |
| 12 | **Sizing Token Mappings** | `control.height.sm`, `control.height.md`, `control.height.lg`, `icon.size.sm`, `icon.size.md`, `focusRingWidth` |
| 13 | **Radius Mappings** | `radius.md`, `radius.lg` |
| 14 | **Border Mappings** | `border.width.default`, `border.width.strong` |
| 15 | **Elevation & Z-Index Mappings** | `elevation.3`, `zIndex.dropdown`, `zIndex.popover` |
| 16 | **Motion Token Mappings** | `motion.duration.fast`, `motion.duration.normal`, `motion.easing.standard`, `motion.easing.decelerate`, `opacity.disabled` |
| 17 | **Interactive State Mappings** | **Disabled**: `color.surface.disabled` + `color.text.disabled` + `color.border.disabled` + `opacity.disabled` (WCAG 1.4.3 inactive UI exemption); **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | Context/prop driven (`EVRA-COMP` Sec. 16.4) |
| 19 | **Size-Specific Mappings** | Parent/content sized |
| 20 | **Light Theme Mappings** | `color.surface.default` -> #FFFFFF; `color.surface.subtle` -> #F1F5F9; `color.surface.overlay` -> #FFFFFF; `color.surface.disabled` -> #F1F5F9 |
| 21 | **Dark Theme Mappings** | `color.surface.default` -> #0F172B; `color.surface.subtle` -> #1D293D; `color.surface.overlay` -> #1D293D; `color.surface.disabled` -> #1D293D |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-005`, `A11Y-009`, `A11Y-010`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Dropdown options `10.05:1` (L) / `10.98:1` (D) selected; trigger border `>= 3.0:1`; `DES-PROP-010` enforced: Light `color.text.muted` (`4.35:1`) is prohibited atop `color.surface.subtle` (`#F1F5F9`); use `color.text.secondary` (`6.92:1`) on subtle fills |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/02-forms/EVRA-COMP-045-time-picker.md) (`EVRA-DOC-439`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | Exact scalar floats for `opacity.disabled` (`~0.50`) and `opacity.scrim` (`0.50` L / `0.70` D) require schema emission constant lock in M05.9; Numeric `zIndex` strata integers deferred to M05.9 CSS scale lock (`EVRA-DOC-590` Sec. 6) |
| 28 | **Mapping Validation Status** | `VALIDATED_WITH_CARRIED_SCALE_NOTES` |

## <a id="evra-comp-046"></a>`EVRA-COMP-046` — `DateTimePicker`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-046` |
| 2 | **Component Name** | `DateTimePicker` |
| 3 | **Domain** | `02-forms` |
| 4 | **Category** | `CAT-012` — Date & Time Pickers |
| 5 | **Architecture Classification (`ADR-003`)** | `HEADLESS_AND_STYLED` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 46`)** | `body.md`, `body.sm`, `border.width.default`, `border.width.strong`, `caption`, `color.border.brand`, `color.border.default`, `color.border.strong`, `color.border.subtle`, `color.focus.ring`, `color.selection.background`, `color.selection.backgroundStrong`, `color.selection.foreground`, `color.selection.foregroundStrong`, `color.status.danger.border`, `color.status.danger.foreground`, `color.surface.brandSubtle`, `color.surface.default`, `color.surface.disabled`, `color.surface.overlay`, `color.surface.subtle`, `color.text.disabled`, `color.text.muted`, `color.text.primary`, `color.text.secondary`, `control.height.lg`, `control.height.md`, `control.height.sm`, `elevation.3`, `focusRingWidth`, `icon.size.md`, `icon.size.sm`, `label.md`, `motion.duration.fast`, `motion.duration.normal`, `motion.easing.decelerate`, `motion.easing.standard`, `opacity.disabled`, `radius.lg`, `radius.md`, `space.1`, `space.2`, `space.3`, `space.4`, `zIndex.dropdown`, `zIndex.popover` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | `color.surface.default`, `color.surface.subtle`, `color.surface.overlay`, `color.surface.disabled`, `color.surface.brandSubtle`, `color.text.primary`, `color.text.secondary`, `color.text.muted`, `color.text.disabled`, `color.border.default`, `color.border.subtle`, `color.border.strong`, `color.border.brand`, `color.selection.background`, `color.selection.backgroundStrong`, `color.selection.foreground`, `color.selection.foregroundStrong`, `color.status.danger.border`, `color.status.danger.foreground`, `color.focus.ring` |
| 10 | **Typography Token Mappings** | `body.sm`, `body.md`, `label.md`, `caption` |
| 11 | **Spacing Token Mappings** | `space.1`, `space.2`, `space.3`, `space.4` |
| 12 | **Sizing Token Mappings** | `control.height.sm`, `control.height.md`, `control.height.lg`, `icon.size.sm`, `icon.size.md`, `focusRingWidth` |
| 13 | **Radius Mappings** | `radius.md`, `radius.lg` |
| 14 | **Border Mappings** | `border.width.default`, `border.width.strong` |
| 15 | **Elevation & Z-Index Mappings** | `elevation.3`, `zIndex.dropdown`, `zIndex.popover` |
| 16 | **Motion Token Mappings** | `motion.duration.fast`, `motion.duration.normal`, `motion.easing.standard`, `motion.easing.decelerate`, `opacity.disabled` |
| 17 | **Interactive State Mappings** | **Disabled**: `color.surface.disabled` + `color.text.disabled` + `color.border.disabled` + `opacity.disabled` (WCAG 1.4.3 inactive UI exemption); **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | Context/prop driven (`EVRA-COMP` Sec. 16.4) |
| 19 | **Size-Specific Mappings** | Parent/content sized |
| 20 | **Light Theme Mappings** | `color.surface.default` -> #FFFFFF; `color.surface.subtle` -> #F1F5F9; `color.surface.overlay` -> #FFFFFF; `color.surface.disabled` -> #F1F5F9 |
| 21 | **Dark Theme Mappings** | `color.surface.default` -> #0F172B; `color.surface.subtle` -> #1D293D; `color.surface.overlay` -> #1D293D; `color.surface.disabled` -> #1D293D |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-005`, `A11Y-009`, `A11Y-010`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Dropdown options `10.05:1` (L) / `10.98:1` (D) selected; trigger border `>= 3.0:1`; `DES-PROP-010` enforced: Light `color.text.muted` (`4.35:1`) is prohibited atop `color.surface.subtle` (`#F1F5F9`); use `color.text.secondary` (`6.92:1`) on subtle fills |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/02-forms/EVRA-COMP-046-date-time-picker.md) (`EVRA-DOC-440`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | Exact scalar floats for `opacity.disabled` (`~0.50`) and `opacity.scrim` (`0.50` L / `0.70` D) require schema emission constant lock in M05.9; Numeric `zIndex` strata integers deferred to M05.9 CSS scale lock (`EVRA-DOC-590` Sec. 6) |
| 28 | **Mapping Validation Status** | `VALIDATED_WITH_CARRIED_SCALE_NOTES` |

## <a id="evra-comp-047"></a>`EVRA-COMP-047` — `DateField`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-047` |
| 2 | **Component Name** | `DateField` |
| 3 | **Domain** | `02-forms` |
| 4 | **Category** | `CAT-012` — Date & Time Pickers |
| 5 | **Architecture Classification (`ADR-003`)** | `HEADLESS_AND_STYLED` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 33`)** | `body.md`, `body.sm`, `border.width.default`, `border.width.strong`, `color.border.brand`, `color.border.default`, `color.border.disabled`, `color.border.strong`, `color.focus.ring`, `color.focus.ringOffset`, `color.status.danger.border`, `color.status.danger.foreground`, `color.status.success.border`, `color.surface.default`, `color.surface.disabled`, `color.surface.subtle`, `color.text.disabled`, `color.text.muted`, `color.text.primary`, `color.text.secondary`, `control.height.lg`, `control.height.md`, `control.height.sm`, `focusRingOffset`, `focusRingWidth`, `icon.size.sm`, `label.sm`, `motion.duration.fast`, `motion.easing.standard`, `opacity.disabled`, `radius.md`, `space.2`, `space.3` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | `color.surface.default`, `color.surface.subtle`, `color.surface.disabled`, `color.text.primary`, `color.text.secondary`, `color.text.muted`, `color.text.disabled`, `color.border.default`, `color.border.strong`, `color.border.brand`, `color.border.disabled`, `color.status.danger.border`, `color.status.danger.foreground`, `color.status.success.border`, `color.focus.ring`, `color.focus.ringOffset` |
| 10 | **Typography Token Mappings** | `body.sm`, `body.md`, `label.sm` |
| 11 | **Spacing Token Mappings** | `space.2`, `space.3` |
| 12 | **Sizing Token Mappings** | `control.height.sm`, `control.height.md`, `control.height.lg`, `icon.size.sm`, `focusRingWidth`, `focusRingOffset` |
| 13 | **Radius Mappings** | `radius.md` |
| 14 | **Border Mappings** | `border.width.default`, `border.width.strong` |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | `motion.duration.fast`, `motion.easing.standard`, `opacity.disabled` |
| 17 | **Interactive State Mappings** | **Disabled**: `color.surface.disabled` + `color.text.disabled` + `color.border.disabled` + `opacity.disabled` (WCAG 1.4.3 inactive UI exemption); **ReadOnly**: `color.surface.subtle` + `color.text.primary` + non-editable border (`color.border.subtle`/`default`); **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | `outline`, `filled` (`surface.subtle` + `text.secondary` hint), `flush` |
| 19 | **Size-Specific Mappings** | `sm` (`32px`), `md` (`40px`), `lg` (`48px`) |
| 20 | **Light Theme Mappings** | `color.surface.default` -> #FFFFFF; `color.surface.subtle` -> #F1F5F9; `color.surface.disabled` -> #F1F5F9; `color.text.primary` -> #0F172B |
| 21 | **Dark Theme Mappings** | `color.surface.default` -> #0F172B; `color.surface.subtle` -> #1D293D; `color.surface.disabled` -> #1D293D; `color.text.primary` -> #F8FAFC |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-005`, `A11Y-009`, `A11Y-010`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Input text `>= 17.04:1`; border `4.76:1` Light / `3.74:1` Dark; Danger border `4.77:1` Light / `6.17:1` Dark; `DES-PROP-010` enforced: Light `color.text.muted` (`4.35:1`) is prohibited atop `color.surface.subtle` (`#F1F5F9`); use `color.text.secondary` (`6.92:1`) on subtle fills |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/02-forms/EVRA-COMP-047-date-field.md) (`EVRA-DOC-441`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | Exact scalar floats for `opacity.disabled` (`~0.50`) and `opacity.scrim` (`0.50` L / `0.70` D) require schema emission constant lock in M05.9 |
| 28 | **Mapping Validation Status** | `VALIDATED_WITH_CARRIED_SCALE_NOTES` |

## <a id="evra-comp-048"></a>`EVRA-COMP-048` — `FileUpload`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-048` |
| 2 | **Component Name** | `FileUpload` |
| 3 | **Domain** | `02-forms` |
| 4 | **Category** | `CAT-013` — File Upload & Dropzones |
| 5 | **Architecture Classification (`ADR-003`)** | `HEADLESS_AND_STYLED` |
| 6 | **Platform Coverage (`DOC-151`)** | `WEB_PRIMARY_NATIVE_ADAPTED` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 48`)** | `body.md`, `body.sm`, `border.width.default`, `border.width.strong`, `caption`, `color.border.brand`, `color.border.default`, `color.border.strong`, `color.border.subtle`, `color.focus.ring`, `color.selection.background`, `color.selection.backgroundStrong`, `color.selection.foreground`, `color.selection.foregroundStrong`, `color.status.danger.border`, `color.status.danger.foreground`, `color.status.danger.icon`, `color.status.success.foreground`, `color.status.success.icon`, `color.surface.brandSubtle`, `color.surface.default`, `color.surface.disabled`, `color.surface.overlay`, `color.surface.subtle`, `color.text.disabled`, `color.text.muted`, `color.text.primary`, `color.text.secondary`, `control.height.lg`, `control.height.md`, `control.height.sm`, `elevation.0`, `elevation.1`, `focusRingWidth`, `icon.size.md`, `icon.size.sm`, `label.md`, `motion.duration.fast`, `motion.duration.normal`, `motion.easing.decelerate`, `motion.easing.standard`, `opacity.disabled`, `radius.lg`, `radius.md`, `space.1`, `space.2`, `space.3`, `space.4` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | `color.surface.default`, `color.surface.subtle`, `color.surface.overlay`, `color.surface.disabled`, `color.surface.brandSubtle`, `color.text.primary`, `color.text.secondary`, `color.text.muted`, `color.text.disabled`, `color.border.default`, `color.border.subtle`, `color.border.strong`, `color.border.brand`, `color.selection.background`, `color.selection.backgroundStrong`, `color.selection.foreground`, `color.selection.foregroundStrong`, `color.status.danger.border`, `color.status.danger.foreground`, `color.focus.ring`, `color.status.success.foreground`, `color.status.success.icon`, `color.status.danger.icon` |
| 10 | **Typography Token Mappings** | `body.sm`, `body.md`, `label.md`, `caption` |
| 11 | **Spacing Token Mappings** | `space.1`, `space.2`, `space.3`, `space.4` |
| 12 | **Sizing Token Mappings** | `control.height.sm`, `control.height.md`, `control.height.lg`, `icon.size.sm`, `icon.size.md`, `focusRingWidth` |
| 13 | **Radius Mappings** | `radius.md`, `radius.lg` |
| 14 | **Border Mappings** | `border.width.default`, `border.width.strong` |
| 15 | **Elevation & Z-Index Mappings** | `elevation.0`, `elevation.1` |
| 16 | **Motion Token Mappings** | `motion.duration.fast`, `motion.duration.normal`, `motion.easing.standard`, `motion.easing.decelerate`, `opacity.disabled` |
| 17 | **Interactive State Mappings** | **Disabled**: `color.surface.disabled` + `color.text.disabled` + `color.border.disabled` + `opacity.disabled` (WCAG 1.4.3 inactive UI exemption); **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | Context/prop driven (`EVRA-COMP` Sec. 16.4) |
| 19 | **Size-Specific Mappings** | Parent/content sized |
| 20 | **Light Theme Mappings** | `color.surface.default` -> #FFFFFF; `color.surface.subtle` -> #F1F5F9; `color.surface.overlay` -> #FFFFFF; `color.surface.disabled` -> #F1F5F9 |
| 21 | **Dark Theme Mappings** | `color.surface.default` -> #0F172B; `color.surface.subtle` -> #1D293D; `color.surface.overlay` -> #1D293D; `color.surface.disabled` -> #1D293D |
| 22 | **Web-Specific Mappings** | Web-primary CSS Modules (`@layer evra`, CSS custom properties, `@media(hover:hover)`) |
| 23 | **React Native-Specific Mappings** | Mobile-adapted RN `StyleSheet.create` + `ThemeSchema` typed objects; strips Web hover/table-hover/scrollbars; adapts touch `hitSlop` & compact viewport layout |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-005`, `A11Y-009`, `A11Y-010`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Dropdown options `10.05:1` (L) / `10.98:1` (D) selected; trigger border `>= 3.0:1`; `DES-PROP-010` enforced: Light `color.text.muted` (`4.35:1`) is prohibited atop `color.surface.subtle` (`#F1F5F9`); use `color.text.secondary` (`6.92:1`) on subtle fills |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/02-forms/EVRA-COMP-048-file-upload.md) (`EVRA-DOC-442`, `v0.3.0`; subcomponents: `FileUpload.FileAttachmentItem` (`FileUploadFileAttachmentItem`)) |
| 27 | **Unresolved Issues** | Exact scalar floats for `opacity.disabled` (`~0.50`) and `opacity.scrim` (`0.50` L / `0.70` D) require schema emission constant lock in M05.9 |
| 28 | **Mapping Validation Status** | `VALIDATED_WITH_CARRIED_SCALE_NOTES` |

## <a id="evra-comp-049"></a>`EVRA-COMP-049` — `Dropzone`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-049` |
| 2 | **Component Name** | `Dropzone` |
| 3 | **Domain** | `02-forms` |
| 4 | **Category** | `CAT-013` — File Upload & Dropzones |
| 5 | **Architecture Classification (`ADR-003`)** | `HEADLESS_AND_STYLED` |
| 6 | **Platform Coverage (`DOC-151`)** | `WEB_PRIMARY_NATIVE_ADAPTED` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 48`)** | `body.md`, `body.sm`, `border.width.default`, `border.width.strong`, `caption`, `color.border.brand`, `color.border.default`, `color.border.strong`, `color.border.subtle`, `color.focus.ring`, `color.selection.background`, `color.selection.backgroundStrong`, `color.selection.foreground`, `color.selection.foregroundStrong`, `color.status.danger.border`, `color.status.danger.foreground`, `color.status.danger.icon`, `color.status.success.foreground`, `color.status.success.icon`, `color.surface.brandSubtle`, `color.surface.default`, `color.surface.disabled`, `color.surface.overlay`, `color.surface.subtle`, `color.text.disabled`, `color.text.muted`, `color.text.primary`, `color.text.secondary`, `control.height.lg`, `control.height.md`, `control.height.sm`, `elevation.0`, `elevation.1`, `focusRingWidth`, `icon.size.md`, `icon.size.sm`, `label.md`, `motion.duration.fast`, `motion.duration.normal`, `motion.easing.decelerate`, `motion.easing.standard`, `opacity.disabled`, `radius.lg`, `radius.md`, `space.1`, `space.2`, `space.3`, `space.4` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | `color.surface.default`, `color.surface.subtle`, `color.surface.overlay`, `color.surface.disabled`, `color.surface.brandSubtle`, `color.text.primary`, `color.text.secondary`, `color.text.muted`, `color.text.disabled`, `color.border.default`, `color.border.subtle`, `color.border.strong`, `color.border.brand`, `color.selection.background`, `color.selection.backgroundStrong`, `color.selection.foreground`, `color.selection.foregroundStrong`, `color.status.danger.border`, `color.status.danger.foreground`, `color.focus.ring`, `color.status.success.foreground`, `color.status.success.icon`, `color.status.danger.icon` |
| 10 | **Typography Token Mappings** | `body.sm`, `body.md`, `label.md`, `caption` |
| 11 | **Spacing Token Mappings** | `space.1`, `space.2`, `space.3`, `space.4` |
| 12 | **Sizing Token Mappings** | `control.height.sm`, `control.height.md`, `control.height.lg`, `icon.size.sm`, `icon.size.md`, `focusRingWidth` |
| 13 | **Radius Mappings** | `radius.md`, `radius.lg` |
| 14 | **Border Mappings** | `border.width.default`, `border.width.strong` |
| 15 | **Elevation & Z-Index Mappings** | `elevation.0`, `elevation.1` |
| 16 | **Motion Token Mappings** | `motion.duration.fast`, `motion.duration.normal`, `motion.easing.standard`, `motion.easing.decelerate`, `opacity.disabled` |
| 17 | **Interactive State Mappings** | **Disabled**: `color.surface.disabled` + `color.text.disabled` + `color.border.disabled` + `opacity.disabled` (WCAG 1.4.3 inactive UI exemption); **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | Context/prop driven (`EVRA-COMP` Sec. 16.4) |
| 19 | **Size-Specific Mappings** | Parent/content sized |
| 20 | **Light Theme Mappings** | `color.surface.default` -> #FFFFFF; `color.surface.subtle` -> #F1F5F9; `color.surface.overlay` -> #FFFFFF; `color.surface.disabled` -> #F1F5F9 |
| 21 | **Dark Theme Mappings** | `color.surface.default` -> #0F172B; `color.surface.subtle` -> #1D293D; `color.surface.overlay` -> #1D293D; `color.surface.disabled` -> #1D293D |
| 22 | **Web-Specific Mappings** | Web-primary CSS Modules (`@layer evra`, CSS custom properties, `@media(hover:hover)`) |
| 23 | **React Native-Specific Mappings** | Mobile-adapted RN `StyleSheet.create` + `ThemeSchema` typed objects; strips Web hover/table-hover/scrollbars; adapts touch `hitSlop` & compact viewport layout |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-005`, `A11Y-009`, `A11Y-010`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Dropdown options `10.05:1` (L) / `10.98:1` (D) selected; trigger border `>= 3.0:1`; `DES-PROP-010` enforced: Light `color.text.muted` (`4.35:1`) is prohibited atop `color.surface.subtle` (`#F1F5F9`); use `color.text.secondary` (`6.92:1`) on subtle fills |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/02-forms/EVRA-COMP-049-dropzone.md) (`EVRA-DOC-443`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | Exact scalar floats for `opacity.disabled` (`~0.50`) and `opacity.scrim` (`0.50` L / `0.70` D) require schema emission constant lock in M05.9 |
| 28 | **Mapping Validation Status** | `VALIDATED_WITH_CARRIED_SCALE_NOTES` |

## <a id="evra-comp-050"></a>`EVRA-COMP-050` — `PinInput`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-050` |
| 2 | **Component Name** | `PinInput` |
| 3 | **Domain** | `02-forms` |
| 4 | **Category** | `CAT-014` — Token & Verification Inputs |
| 5 | **Architecture Classification (`ADR-003`)** | `HEADLESS_AND_STYLED` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 33`)** | `body.md`, `body.sm`, `border.width.default`, `border.width.strong`, `color.border.brand`, `color.border.default`, `color.border.disabled`, `color.border.strong`, `color.focus.ring`, `color.focus.ringOffset`, `color.status.danger.border`, `color.status.danger.foreground`, `color.status.success.border`, `color.surface.default`, `color.surface.disabled`, `color.surface.subtle`, `color.text.disabled`, `color.text.muted`, `color.text.primary`, `color.text.secondary`, `control.height.lg`, `control.height.md`, `control.height.sm`, `focusRingOffset`, `focusRingWidth`, `icon.size.sm`, `label.sm`, `motion.duration.fast`, `motion.easing.standard`, `opacity.disabled`, `radius.md`, `space.2`, `space.3` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | `color.surface.default`, `color.surface.subtle`, `color.surface.disabled`, `color.text.primary`, `color.text.secondary`, `color.text.muted`, `color.text.disabled`, `color.border.default`, `color.border.strong`, `color.border.brand`, `color.border.disabled`, `color.status.danger.border`, `color.status.danger.foreground`, `color.status.success.border`, `color.focus.ring`, `color.focus.ringOffset` |
| 10 | **Typography Token Mappings** | `body.sm`, `body.md`, `label.sm` |
| 11 | **Spacing Token Mappings** | `space.2`, `space.3` |
| 12 | **Sizing Token Mappings** | `control.height.sm`, `control.height.md`, `control.height.lg`, `icon.size.sm`, `focusRingWidth`, `focusRingOffset` |
| 13 | **Radius Mappings** | `radius.md` |
| 14 | **Border Mappings** | `border.width.default`, `border.width.strong` |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | `motion.duration.fast`, `motion.easing.standard`, `opacity.disabled` |
| 17 | **Interactive State Mappings** | **Disabled**: `color.surface.disabled` + `color.text.disabled` + `color.border.disabled` + `opacity.disabled` (WCAG 1.4.3 inactive UI exemption); **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | `outline`, `filled` (`surface.subtle` + `text.secondary` hint), `flush` |
| 19 | **Size-Specific Mappings** | `sm` (`32px`), `md` (`40px`), `lg` (`48px`) |
| 20 | **Light Theme Mappings** | `color.surface.default` -> #FFFFFF; `color.surface.subtle` -> #F1F5F9; `color.surface.disabled` -> #F1F5F9; `color.text.primary` -> #0F172B |
| 21 | **Dark Theme Mappings** | `color.surface.default` -> #0F172B; `color.surface.subtle` -> #1D293D; `color.surface.disabled` -> #1D293D; `color.text.primary` -> #F8FAFC |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-005`, `A11Y-009`, `A11Y-010`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Input text `>= 17.04:1`; border `4.76:1` Light / `3.74:1` Dark; Danger border `4.77:1` Light / `6.17:1` Dark; `DES-PROP-010` enforced: Light `color.text.muted` (`4.35:1`) is prohibited atop `color.surface.subtle` (`#F1F5F9`); use `color.text.secondary` (`6.92:1`) on subtle fills |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/02-forms/EVRA-COMP-050-pin-input.md) (`EVRA-DOC-444`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | Exact scalar floats for `opacity.disabled` (`~0.50`) and `opacity.scrim` (`0.50` L / `0.70` D) require schema emission constant lock in M05.9 |
| 28 | **Mapping Validation Status** | `VALIDATED_WITH_CARRIED_SCALE_NOTES` |

## <a id="evra-comp-051"></a>`EVRA-COMP-051` — `TagInput`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-051` |
| 2 | **Component Name** | `TagInput` |
| 3 | **Domain** | `02-forms` |
| 4 | **Category** | `CAT-014` — Token & Verification Inputs |
| 5 | **Architecture Classification (`ADR-003`)** | `HEADLESS_AND_STYLED` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 39`)** | `body.md`, `body.sm`, `border.width.default`, `border.width.strong`, `color.border.brand`, `color.border.default`, `color.border.disabled`, `color.border.strong`, `color.border.subtle`, `color.focus.ring`, `color.focus.ringOffset`, `color.selection.background`, `color.selection.foreground`, `color.status.danger.border`, `color.status.danger.foreground`, `color.status.success.border`, `color.surface.default`, `color.surface.disabled`, `color.surface.overlay`, `color.surface.subtle`, `color.text.disabled`, `color.text.muted`, `color.text.primary`, `color.text.secondary`, `control.height.lg`, `control.height.md`, `control.height.sm`, `elevation.2`, `focusRingOffset`, `focusRingWidth`, `icon.size.sm`, `label.sm`, `motion.duration.fast`, `motion.easing.standard`, `opacity.disabled`, `radius.md`, `space.2`, `space.3`, `zIndex.popover` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | `color.surface.default`, `color.surface.subtle`, `color.surface.disabled`, `color.text.primary`, `color.text.secondary`, `color.text.muted`, `color.text.disabled`, `color.border.default`, `color.border.strong`, `color.border.brand`, `color.border.disabled`, `color.status.danger.border`, `color.status.danger.foreground`, `color.status.success.border`, `color.focus.ring`, `color.focus.ringOffset`, `color.selection.background`, `color.selection.foreground`, `color.surface.overlay`, `color.border.subtle` |
| 10 | **Typography Token Mappings** | `body.sm`, `body.md`, `label.sm` |
| 11 | **Spacing Token Mappings** | `space.2`, `space.3` |
| 12 | **Sizing Token Mappings** | `control.height.sm`, `control.height.md`, `control.height.lg`, `icon.size.sm`, `focusRingWidth`, `focusRingOffset` |
| 13 | **Radius Mappings** | `radius.md` |
| 14 | **Border Mappings** | `border.width.default`, `border.width.strong` |
| 15 | **Elevation & Z-Index Mappings** | `elevation.2`, `zIndex.popover` |
| 16 | **Motion Token Mappings** | `motion.duration.fast`, `motion.easing.standard`, `opacity.disabled` |
| 17 | **Interactive State Mappings** | **Disabled**: `color.surface.disabled` + `color.text.disabled` + `color.border.disabled` + `opacity.disabled` (WCAG 1.4.3 inactive UI exemption); **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | `outline`, `filled` (`surface.subtle` + `text.secondary` hint), `flush` |
| 19 | **Size-Specific Mappings** | `sm` (`32px`), `md` (`40px`), `lg` (`48px`) |
| 20 | **Light Theme Mappings** | `color.surface.default` -> #FFFFFF; `color.surface.subtle` -> #F1F5F9; `color.surface.disabled` -> #F1F5F9; `color.text.primary` -> #0F172B |
| 21 | **Dark Theme Mappings** | `color.surface.default` -> #0F172B; `color.surface.subtle` -> #1D293D; `color.surface.disabled` -> #1D293D; `color.text.primary` -> #F8FAFC |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-005`, `A11Y-009`, `A11Y-010`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Input text `>= 17.04:1`; border `4.76:1` Light / `3.74:1` Dark; Danger border `4.77:1` Light / `6.17:1` Dark; `DES-PROP-010` enforced: Light `color.text.muted` (`4.35:1`) is prohibited atop `color.surface.subtle` (`#F1F5F9`); use `color.text.secondary` (`6.92:1`) on subtle fills |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/02-forms/EVRA-COMP-051-tag-input.md) (`EVRA-DOC-445`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | Exact scalar floats for `opacity.disabled` (`~0.50`) and `opacity.scrim` (`0.50` L / `0.70` D) require schema emission constant lock in M05.9; Numeric `zIndex` strata integers deferred to M05.9 CSS scale lock (`EVRA-DOC-590` Sec. 6) |
| 28 | **Mapping Validation Status** | `VALIDATED_WITH_CARRIED_SCALE_NOTES` |

## <a id="evra-comp-052"></a>`EVRA-COMP-052` — `ColorInput`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-052` |
| 2 | **Component Name** | `ColorInput` |
| 3 | **Domain** | `02-forms` |
| 4 | **Category** | `CAT-014` — Token & Verification Inputs |
| 5 | **Architecture Classification (`ADR-003`)** | `HEADLESS_AND_STYLED` |
| 6 | **Platform Coverage (`DOC-151`)** | `WEB_PRIMARY_NATIVE_ADAPTED` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 39`)** | `body.md`, `body.sm`, `border.width.default`, `border.width.strong`, `color.border.brand`, `color.border.default`, `color.border.disabled`, `color.border.strong`, `color.border.subtle`, `color.focus.ring`, `color.focus.ringOffset`, `color.selection.background`, `color.selection.foreground`, `color.status.danger.border`, `color.status.danger.foreground`, `color.status.success.border`, `color.surface.default`, `color.surface.disabled`, `color.surface.overlay`, `color.surface.subtle`, `color.text.disabled`, `color.text.muted`, `color.text.primary`, `color.text.secondary`, `control.height.lg`, `control.height.md`, `control.height.sm`, `elevation.2`, `focusRingOffset`, `focusRingWidth`, `icon.size.sm`, `label.sm`, `motion.duration.fast`, `motion.easing.standard`, `opacity.disabled`, `radius.md`, `space.2`, `space.3`, `zIndex.popover` |
| 8 | **Layer 3 Component Token Definitions** | `colorInput.swatchBorder` (`--evra-color-input-swatc\1-\2order` -> `color.border.default`) |
| 9 | **Color Token Mappings** | `color.surface.default`, `color.surface.subtle`, `color.surface.disabled`, `color.text.primary`, `color.text.secondary`, `color.text.muted`, `color.text.disabled`, `color.border.default`, `color.border.strong`, `color.border.brand`, `color.border.disabled`, `color.status.danger.border`, `color.status.danger.foreground`, `color.status.success.border`, `color.focus.ring`, `color.focus.ringOffset`, `color.selection.background`, `color.selection.foreground`, `color.surface.overlay`, `color.border.subtle` |
| 10 | **Typography Token Mappings** | `body.sm`, `body.md`, `label.sm` |
| 11 | **Spacing Token Mappings** | `space.2`, `space.3` |
| 12 | **Sizing Token Mappings** | `control.height.sm`, `control.height.md`, `control.height.lg`, `icon.size.sm`, `focusRingWidth`, `focusRingOffset` |
| 13 | **Radius Mappings** | `radius.md` |
| 14 | **Border Mappings** | `border.width.default`, `border.width.strong` |
| 15 | **Elevation & Z-Index Mappings** | `elevation.2`, `zIndex.popover` |
| 16 | **Motion Token Mappings** | `motion.duration.fast`, `motion.easing.standard`, `opacity.disabled` |
| 17 | **Interactive State Mappings** | **Disabled**: `color.surface.disabled` + `color.text.disabled` + `color.border.disabled` + `opacity.disabled` (WCAG 1.4.3 inactive UI exemption); **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | `outline`, `filled` (`surface.subtle` + `text.secondary` hint), `flush` |
| 19 | **Size-Specific Mappings** | `sm` (`32px`), `md` (`40px`), `lg` (`48px`) |
| 20 | **Light Theme Mappings** | `color.surface.default` -> #FFFFFF; `color.surface.subtle` -> #F1F5F9; `color.surface.disabled` -> #F1F5F9; `color.text.primary` -> #0F172B |
| 21 | **Dark Theme Mappings** | `color.surface.default` -> #0F172B; `color.surface.subtle` -> #1D293D; `color.surface.disabled` -> #1D293D; `color.text.primary` -> #F8FAFC |
| 22 | **Web-Specific Mappings** | Web-primary CSS Modules (`@layer evra`, CSS custom properties, `@media(hover:hover)`) |
| 23 | **React Native-Specific Mappings** | Mobile-adapted RN `StyleSheet.create` + `ThemeSchema` typed objects; strips Web hover/table-hover/scrollbars; adapts touch `hitSlop` & compact viewport layout |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-005`, `A11Y-009`, `A11Y-010`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Input text `>= 17.04:1`; border `4.76:1` Light / `3.74:1` Dark; Danger border `4.77:1` Light / `6.17:1` Dark; `DES-PROP-010` enforced: Light `color.text.muted` (`4.35:1`) is prohibited atop `color.surface.subtle` (`#F1F5F9`); use `color.text.secondary` (`6.92:1`) on subtle fills |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/02-forms/EVRA-COMP-052-color-input.md) (`EVRA-DOC-446`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | Exact scalar floats for `opacity.disabled` (`~0.50`) and `opacity.scrim` (`0.50` L / `0.70` D) require schema emission constant lock in M05.9; Numeric `zIndex` strata integers deferred to M05.9 CSS scale lock (`EVRA-DOC-590` Sec. 6) |
| 28 | **Mapping Validation Status** | `VALIDATED_WITH_CARRIED_SCALE_NOTES` |

