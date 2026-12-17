# M05.6 Token Mapping — Domain 04 — Data Display (24 Components)

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-603` |
| **Title** | M05.6 Token Mapping — Domain 04 — Data Display (24 Components) |
| **Version** | `1.0.1` |
| **Status** | `APPROVED` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Design Systems Architect & Token Mapping Lead |
| **Reviewer** | `Ezhil` *(Maintainer Review Gate; authoritative approvals via `EVRA-DOC-597`)* |
| **Purpose** | Document complete 28-field Layer 1/2/3 token mappings, state behaviors, Light/Dark resolutions, Web/Native adaptations, and accessibility traceability for all 24 components in `04-data-display`. |
| **Scope** | EVRA-COMP-064 through EVRA-COMP-087 (`04-data-display`). |
| **Related Documents** | [00-COMPONENT-TOKEN-MAPPING-GOVERNANCE.md](./00-COMPONENT-TOKEN-MAPPING-GOVERNANCE.md), [01-MASTER-155-COMPONENT-TOKEN-MAPPING-MATRIX.md](./01-MASTER-155-COMPONENT-TOKEN-MAPPING-MATRIX.md) |

## Change History

| Version | Date | Author | Summary of Change | Approval Status |
|---|---|---|---|---|
| `1.0.0` | `2026-12-17` | Principal Design Systems Architect | Authored M05.6 component token mapping deliverable atop `EVRA-DOC-597` (`db12c9f`). | `IN_REVIEW` |
| `1.0.1` | `2026-12-17` | Documentation Governance Engineer *(Maintainer Authority: Ezhil)* | Promoted `IN_REVIEW` -> `APPROVED` under `DEC-P5-M058-001` (`ACCEPT_M05_8_CLOSURE`, [`EVRA-DOC-625`](../16-PHASE-05-MAINTAINER-FINAL-DECISION-RECORD.md)); technical content, carried scalar notes, technical risks, and `NOT_TESTED` runtime gates preserved. | `APPROVED` |

---
## <a id="evra-comp-064"></a>`EVRA-COMP-064` — `Avatar`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-064` |
| 2 | **Component Name** | `Avatar` |
| 3 | **Domain** | `04-data-display` |
| 4 | **Category** | `CAT-018` — Avatars, Badges & Chips |
| 5 | **Architecture Classification (`ADR-003`)** | `STYLED_WITH_BASIC_BEHAVIOR` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 19`)** | `avatar.size.lg`, `avatar.size.md`, `avatar.size.sm`, `avatar.size.xl`, `avatar.size.xs`, `border.width.default`, `border.width.strong`, `caption`, `color.border.default`, `color.border.subtle`, `color.focus.ring`, `color.surface.default`, `color.surface.subtle`, `color.text.secondary`, `icon.size.sm`, `label.sm`, `radius.full`, `space.1`, `space.2` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | `color.surface.subtle`, `color.surface.default`, `color.text.secondary`, `color.border.subtle`, `color.border.default`, `color.focus.ring` |
| 10 | **Typography Token Mappings** | `label.sm`, `caption` |
| 11 | **Spacing Token Mappings** | `space.1`, `space.2` |
| 12 | **Sizing Token Mappings** | `avatar.size.xs`, `avatar.size.sm`, `avatar.size.md`, `avatar.size.lg`, `avatar.size.xl`, `icon.size.sm` |
| 13 | **Radius Mappings** | `radius.full` |
| 14 | **Border Mappings** | `border.width.default`, `border.width.strong` |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | None (instantaneous) |
| 17 | **Interactive State Mappings** | **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | Context/prop driven (`EVRA-COMP` Sec. 16.4) |
| 19 | **Size-Specific Mappings** | xs, sm, md, lg, xl |
| 20 | **Light Theme Mappings** | `color.surface.subtle` -> #F1F5F9; `color.surface.default` -> #FFFFFF; `color.text.secondary` -> #45556C; `color.border.subtle` -> #E2E8F0 |
| 21 | **Dark Theme Mappings** | `color.surface.subtle` -> #1D293D; `color.surface.default` -> #0F172B; `color.text.secondary` -> #CAD5E2; `color.border.subtle` -> #314158 |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-005`, `A11Y-009`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Fallback initials on `surface.subtle` use `color.text.secondary` (`6.92:1` Light, `9.83:1` Dark) |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/04-data-display/EVRA-COMP-064-avatar.md) (`EVRA-DOC-458`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | None |
| 28 | **Mapping Validation Status** | `VALIDATED` |

## <a id="evra-comp-065"></a>`EVRA-COMP-065` — `AvatarGroup`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-065` |
| 2 | **Component Name** | `AvatarGroup` |
| 3 | **Domain** | `04-data-display` |
| 4 | **Category** | `CAT-018` — Avatars, Badges & Chips |
| 5 | **Architecture Classification (`ADR-003`)** | `STYLED_ONLY` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 19`)** | `avatar.size.lg`, `avatar.size.md`, `avatar.size.sm`, `avatar.size.xl`, `avatar.size.xs`, `border.width.default`, `border.width.strong`, `caption`, `color.border.default`, `color.border.subtle`, `color.focus.ring`, `color.surface.default`, `color.surface.subtle`, `color.text.secondary`, `icon.size.sm`, `label.sm`, `radius.full`, `space.1`, `space.2` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | `color.surface.subtle`, `color.surface.default`, `color.text.secondary`, `color.border.subtle`, `color.border.default`, `color.focus.ring` |
| 10 | **Typography Token Mappings** | `label.sm`, `caption` |
| 11 | **Spacing Token Mappings** | `space.1`, `space.2` |
| 12 | **Sizing Token Mappings** | `avatar.size.xs`, `avatar.size.sm`, `avatar.size.md`, `avatar.size.lg`, `avatar.size.xl`, `icon.size.sm` |
| 13 | **Radius Mappings** | `radius.full` |
| 14 | **Border Mappings** | `border.width.default`, `border.width.strong` |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | None (instantaneous) |
| 17 | **Interactive State Mappings** | **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | Context/prop driven (`EVRA-COMP` Sec. 16.4) |
| 19 | **Size-Specific Mappings** | xs, sm, md, lg |
| 20 | **Light Theme Mappings** | `color.surface.subtle` -> #F1F5F9; `color.surface.default` -> #FFFFFF; `color.text.secondary` -> #45556C; `color.border.subtle` -> #E2E8F0 |
| 21 | **Dark Theme Mappings** | `color.surface.subtle` -> #1D293D; `color.surface.default` -> #0F172B; `color.text.secondary` -> #CAD5E2; `color.border.subtle` -> #314158 |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-005`, `A11Y-009`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Fallback initials on `surface.subtle` use `color.text.secondary` (`6.92:1` Light, `9.83:1` Dark) |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/04-data-display/EVRA-COMP-065-avatar-group.md) (`EVRA-DOC-459`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | None |
| 28 | **Mapping Validation Status** | `VALIDATED` |

## <a id="evra-comp-066"></a>`EVRA-COMP-066` — `Badge`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-066` |
| 2 | **Component Name** | `Badge` |
| 3 | **Domain** | `04-data-display` |
| 4 | **Category** | `CAT-018` — Avatars, Badges & Chips |
| 5 | **Architecture Classification (`ADR-003`)** | `STYLED_ONLY` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 34`)** | `border.width.default`, `color.border.default`, `color.focus.ring`, `color.selection.background`, `color.selection.backgroundStrong`, `color.selection.border`, `color.selection.foreground`, `color.selection.foregroundStrong`, `color.status.danger.background`, `color.status.danger.backgroundSolid`, `color.status.danger.foreground`, `color.status.danger.foregroundSolid`, `color.status.info.background`, `color.status.info.backgroundSolid`, `color.status.info.foreground`, `color.status.info.foregroundSolid`, `color.status.success.background`, `color.status.success.backgroundSolid`, `color.status.success.foreground`, `color.status.success.foregroundSolid`, `color.status.warning.background`, `color.status.warning.backgroundSolid`, `color.status.warning.foreground`, `color.status.warning.foregroundSolid`, `color.surface.subtle`, `color.text.secondary`, `icon.size.xs`, `label.sm`, `radius.full`, `radius.sm`, `space.0_5`, `space.1`, `space.2`, `typography.badge.xs` |
| 8 | **Layer 3 Component Token Definitions** | `badge.background` (`--evra-badge-background` -> `color.surface.subtle`); `badge.foreground` (`--evra-badge-foreground` -> `color.text.secondary`) |
| 9 | **Color Token Mappings** | `color.surface.subtle`, `color.text.secondary`, `color.border.default`, `color.selection.background`, `color.selection.backgroundStrong`, `color.selection.foreground`, `color.selection.foregroundStrong`, `color.selection.border`, `color.status.success.background`, `color.status.success.foreground`, `color.status.success.backgroundSolid`, `color.status.success.foregroundSolid`, `color.status.warning.background`, `color.status.warning.foreground`, `color.status.warning.backgroundSolid`, `color.status.warning.foregroundSolid`, `color.status.danger.background`, `color.status.danger.foreground`, `color.status.danger.backgroundSolid`, `color.status.danger.foregroundSolid`, `color.status.info.background`, `color.status.info.foreground`, `color.status.info.backgroundSolid`, `color.status.info.foregroundSolid`, `color.focus.ring` |
| 10 | **Typography Token Mappings** | `typography.badge.xs`, `label.sm` |
| 11 | **Spacing Token Mappings** | `space.0_5`, `space.1`, `space.2` |
| 12 | **Sizing Token Mappings** | `icon.size.xs` |
| 13 | **Radius Mappings** | `radius.sm`, `radius.full` |
| 14 | **Border Mappings** | `border.width.default` |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | None (instantaneous) |
| 17 | **Interactive State Mappings** | **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | solid, soft, outline, dot |
| 19 | **Size-Specific Mappings** | sm, md |
| 20 | **Light Theme Mappings** | `color.surface.subtle` -> #F1F5F9; `color.text.secondary` -> #45556C; `color.border.default` -> #62748E; `color.selection.background` -> #F5F3FF |
| 21 | **Dark Theme Mappings** | `color.surface.subtle` -> #1D293D; `color.text.secondary` -> #CAD5E2; `color.border.default` -> #62748E; `color.selection.background` -> #2F0D68 |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-005`, `A11Y-009`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | `text.muted` (`4.35:1`) strictly barred on Light `surface.subtle` pills; `text.secondary` (`6.92:1`) enforced; Warning solid strictly uses dark ink (`9.20:1` L) |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/04-data-display/EVRA-COMP-066-badge.md) (`EVRA-DOC-460`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | `space.0_5` fractional key alignment with `EVRA-DOC-050` noted (`EVRA-DOC-589` Sec. 5) |
| 28 | **Mapping Validation Status** | `VALIDATED_WITH_CARRIED_SCALE_NOTES` |

## <a id="evra-comp-067"></a>`EVRA-COMP-067` — `Tag`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-067` |
| 2 | **Component Name** | `Tag` |
| 3 | **Domain** | `04-data-display` |
| 4 | **Category** | `CAT-018` — Avatars, Badges & Chips |
| 5 | **Architecture Classification (`ADR-003`)** | `STYLED_WITH_BASIC_BEHAVIOR` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 36`)** | `border.width.default`, `color.border.default`, `color.focus.ring`, `color.selection.background`, `color.selection.backgroundStrong`, `color.selection.border`, `color.selection.foreground`, `color.selection.foregroundStrong`, `color.status.danger.background`, `color.status.danger.backgroundSolid`, `color.status.danger.foreground`, `color.status.danger.foregroundSolid`, `color.status.info.background`, `color.status.info.backgroundSolid`, `color.status.info.foreground`, `color.status.info.foregroundSolid`, `color.status.success.background`, `color.status.success.backgroundSolid`, `color.status.success.foreground`, `color.status.success.foregroundSolid`, `color.status.warning.background`, `color.status.warning.backgroundSolid`, `color.status.warning.foreground`, `color.status.warning.foregroundSolid`, `color.surface.subtle`, `color.text.secondary`, `icon.size.xs`, `label.sm`, `motion.duration.fast`, `opacity.disabled`, `radius.full`, `radius.sm`, `space.0_5`, `space.1`, `space.2`, `typography.badge.xs` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | `color.surface.subtle`, `color.text.secondary`, `color.border.default`, `color.selection.background`, `color.selection.backgroundStrong`, `color.selection.foreground`, `color.selection.foregroundStrong`, `color.selection.border`, `color.status.success.background`, `color.status.success.foreground`, `color.status.success.backgroundSolid`, `color.status.success.foregroundSolid`, `color.status.warning.background`, `color.status.warning.foreground`, `color.status.warning.backgroundSolid`, `color.status.warning.foregroundSolid`, `color.status.danger.background`, `color.status.danger.foreground`, `color.status.danger.backgroundSolid`, `color.status.danger.foregroundSolid`, `color.status.info.background`, `color.status.info.foreground`, `color.status.info.backgroundSolid`, `color.status.info.foregroundSolid`, `color.focus.ring` |
| 10 | **Typography Token Mappings** | `typography.badge.xs`, `label.sm` |
| 11 | **Spacing Token Mappings** | `space.0_5`, `space.1`, `space.2` |
| 12 | **Sizing Token Mappings** | `icon.size.xs` |
| 13 | **Radius Mappings** | `radius.sm`, `radius.full` |
| 14 | **Border Mappings** | `border.width.default` |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | `motion.duration.fast`, `opacity.disabled` |
| 17 | **Interactive State Mappings** | **Disabled**: `color.surface.disabled` + `color.text.disabled` + `color.border.disabled` + `opacity.disabled` (WCAG 1.4.3 inactive UI exemption); **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | solid, soft, outline |
| 19 | **Size-Specific Mappings** | sm, md, lg |
| 20 | **Light Theme Mappings** | `color.surface.subtle` -> #F1F5F9; `color.text.secondary` -> #45556C; `color.border.default` -> #62748E; `color.selection.background` -> #F5F3FF |
| 21 | **Dark Theme Mappings** | `color.surface.subtle` -> #1D293D; `color.text.secondary` -> #CAD5E2; `color.border.default` -> #62748E; `color.selection.background` -> #2F0D68 |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-005`, `A11Y-009`, `A11Y-010`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | `text.muted` (`4.35:1`) strictly barred on Light `surface.subtle` pills; `text.secondary` (`6.92:1`) enforced; Warning solid strictly uses dark ink (`9.20:1` L) |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/04-data-display/EVRA-COMP-067-tag.md) (`EVRA-DOC-461`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | Exact scalar floats for `opacity.disabled` (`~0.50`) and `opacity.scrim` (`0.50` L / `0.70` D) require schema emission constant lock in M05.9; `space.0_5` fractional key alignment with `EVRA-DOC-050` noted (`EVRA-DOC-589` Sec. 5) |
| 28 | **Mapping Validation Status** | `VALIDATED_WITH_CARRIED_SCALE_NOTES` |

## <a id="evra-comp-068"></a>`EVRA-COMP-068` — `Chip`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-068` |
| 2 | **Component Name** | `Chip` |
| 3 | **Domain** | `04-data-display` |
| 4 | **Category** | `CAT-018` — Avatars, Badges & Chips |
| 5 | **Architecture Classification (`ADR-003`)** | `STYLED_WITH_BASIC_BEHAVIOR` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 36`)** | `border.width.default`, `color.border.default`, `color.focus.ring`, `color.selection.background`, `color.selection.backgroundStrong`, `color.selection.border`, `color.selection.foreground`, `color.selection.foregroundStrong`, `color.status.danger.background`, `color.status.danger.backgroundSolid`, `color.status.danger.foreground`, `color.status.danger.foregroundSolid`, `color.status.info.background`, `color.status.info.backgroundSolid`, `color.status.info.foreground`, `color.status.info.foregroundSolid`, `color.status.success.background`, `color.status.success.backgroundSolid`, `color.status.success.foreground`, `color.status.success.foregroundSolid`, `color.status.warning.background`, `color.status.warning.backgroundSolid`, `color.status.warning.foreground`, `color.status.warning.foregroundSolid`, `color.surface.subtle`, `color.text.secondary`, `icon.size.xs`, `label.sm`, `motion.duration.fast`, `opacity.disabled`, `radius.full`, `radius.sm`, `space.0_5`, `space.1`, `space.2`, `typography.badge.xs` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | `color.surface.subtle`, `color.text.secondary`, `color.border.default`, `color.selection.background`, `color.selection.backgroundStrong`, `color.selection.foreground`, `color.selection.foregroundStrong`, `color.selection.border`, `color.status.success.background`, `color.status.success.foreground`, `color.status.success.backgroundSolid`, `color.status.success.foregroundSolid`, `color.status.warning.background`, `color.status.warning.foreground`, `color.status.warning.backgroundSolid`, `color.status.warning.foregroundSolid`, `color.status.danger.background`, `color.status.danger.foreground`, `color.status.danger.backgroundSolid`, `color.status.danger.foregroundSolid`, `color.status.info.background`, `color.status.info.foreground`, `color.status.info.backgroundSolid`, `color.status.info.foregroundSolid`, `color.focus.ring` |
| 10 | **Typography Token Mappings** | `typography.badge.xs`, `label.sm` |
| 11 | **Spacing Token Mappings** | `space.0_5`, `space.1`, `space.2` |
| 12 | **Sizing Token Mappings** | `icon.size.xs` |
| 13 | **Radius Mappings** | `radius.sm`, `radius.full` |
| 14 | **Border Mappings** | `border.width.default` |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | `motion.duration.fast`, `opacity.disabled` |
| 17 | **Interactive State Mappings** | **Disabled**: `color.surface.disabled` + `color.text.disabled` + `color.border.disabled` + `opacity.disabled` (WCAG 1.4.3 inactive UI exemption); **Selected / Checked**: `color.selection.background` + `foreground` (items) or `backgroundStrong` + `foregroundStrong` (controls); **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | outline, soft, solid |
| 19 | **Size-Specific Mappings** | Parent/content sized |
| 20 | **Light Theme Mappings** | `color.surface.subtle` -> #F1F5F9; `color.text.secondary` -> #45556C; `color.border.default` -> #62748E; `color.selection.background` -> #F5F3FF |
| 21 | **Dark Theme Mappings** | `color.surface.subtle` -> #1D293D; `color.text.secondary` -> #CAD5E2; `color.border.default` -> #62748E; `color.selection.background` -> #2F0D68 |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-005`, `A11Y-009`, `A11Y-010`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | `text.muted` (`4.35:1`) strictly barred on Light `surface.subtle` pills; `text.secondary` (`6.92:1`) enforced; Warning solid strictly uses dark ink (`9.20:1` L) |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/04-data-display/EVRA-COMP-068-chip.md) (`EVRA-DOC-462`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | Exact scalar floats for `opacity.disabled` (`~0.50`) and `opacity.scrim` (`0.50` L / `0.70` D) require schema emission constant lock in M05.9; `space.0_5` fractional key alignment with `EVRA-DOC-050` noted (`EVRA-DOC-589` Sec. 5) |
| 28 | **Mapping Validation Status** | `VALIDATED_WITH_CARRIED_SCALE_NOTES` |

## <a id="evra-comp-069"></a>`EVRA-COMP-069` — `Card`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-069` |
| 2 | **Component Name** | `Card` |
| 3 | **Domain** | `04-data-display` |
| 4 | **Category** | `CAT-019` — Cards & Disclosure Content |
| 5 | **Architecture Classification (`ADR-003`)** | `STYLED_ONLY` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 31`)** | `body.md`, `body.sm`, `border.width.default`, `border.width.hairline`, `caption`, `color.border.default`, `color.border.subtle`, `color.focus.ring`, `color.surface.default`, `color.surface.raised`, `color.surface.subtle`, `color.text.muted`, `color.text.primary`, `color.text.secondary`, `elevation.0`, `elevation.1`, `elevation.2`, `heading.sm`, `icon.size.md`, `icon.size.sm`, `icon.size.xs`, `label.md`, `label.sm`, `radius.lg`, `radius.md`, `radius.sm`, `space.1`, `space.2`, `space.3`, `space.4`, `space.6` |
| 8 | **Layer 3 Component Token Definitions** | `card.background` (`--evra-card-background` -> `color.surface.default`); `card.border` (`--evra-card-border` -> `color.border.subtle`) |
| 9 | **Color Token Mappings** | `color.surface.default`, `color.surface.subtle`, `color.surface.raised`, `color.text.primary`, `color.text.secondary`, `color.text.muted`, `color.border.subtle`, `color.border.default`, `color.focus.ring` |
| 10 | **Typography Token Mappings** | `heading.sm`, `body.md`, `body.sm`, `label.md`, `label.sm`, `caption` |
| 11 | **Spacing Token Mappings** | `space.1`, `space.2`, `space.3`, `space.4`, `space.6` |
| 12 | **Sizing Token Mappings** | `icon.size.xs`, `icon.size.sm`, `icon.size.md` |
| 13 | **Radius Mappings** | `radius.sm`, `radius.md`, `radius.lg` |
| 14 | **Border Mappings** | `border.width.hairline`, `border.width.default` |
| 15 | **Elevation & Z-Index Mappings** | `elevation.0`, `elevation.1`, `elevation.2` |
| 16 | **Motion Token Mappings** | None (instantaneous) |
| 17 | **Interactive State Mappings** | **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | outlined, elevated, filled |
| 19 | **Size-Specific Mappings** | Parent/content sized |
| 20 | **Light Theme Mappings** | `color.surface.default` -> #FFFFFF; `color.surface.subtle` -> #F1F5F9; `color.surface.raised` -> #FFFFFF; `color.text.primary` -> #0F172B |
| 21 | **Dark Theme Mappings** | `color.surface.default` -> #0F172B; `color.surface.subtle` -> #1D293D; `color.surface.raised` -> #1D293D; `color.text.primary` -> #F8FAFC |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-005`, `A11Y-009`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Primary cell text `16.28:1`+; header text on `surface.subtle` uses `color.text.secondary` (`6.92:1` Light); `DES-PROP-010` enforced: Light `color.text.muted` (`4.35:1`) is prohibited atop `color.surface.subtle` (`#F1F5F9`); use `color.text.secondary` (`6.92:1`) on subtle fills |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/04-data-display/EVRA-COMP-069-card.md) (`EVRA-DOC-463`, `v0.3.0`; subcomponents: `None` *(no frozen M2.2.5 standalone entry in `EVRA-DOC-370`)* — internal declarative sub-parts: `Card.Header` (`CardHeader`), `Card.Body` (`CardBody`), `Card.Footer` (`CardFooter`), `Card.Media` (`CardMedia`)) |
| 27 | **Unresolved Issues** | None |
| 28 | **Mapping Validation Status** | `VALIDATED` |

## <a id="evra-comp-070"></a>`EVRA-COMP-070` — `StatCard`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-070` |
| 2 | **Component Name** | `StatCard` |
| 3 | **Domain** | `04-data-display` |
| 4 | **Category** | `CAT-019` — Cards & Disclosure Content |
| 5 | **Architecture Classification (`ADR-003`)** | `STYLED_ONLY` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 33`)** | `body.md`, `body.sm`, `border.width.default`, `border.width.hairline`, `caption`, `color.border.default`, `color.border.subtle`, `color.focus.ring`, `color.status.danger.foreground`, `color.status.success.foreground`, `color.surface.default`, `color.surface.raised`, `color.surface.subtle`, `color.text.muted`, `color.text.primary`, `color.text.secondary`, `elevation.0`, `elevation.1`, `elevation.2`, `heading.sm`, `icon.size.md`, `icon.size.sm`, `icon.size.xs`, `label.md`, `label.sm`, `radius.lg`, `radius.md`, `radius.sm`, `space.1`, `space.2`, `space.3`, `space.4`, `space.6` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | `color.surface.default`, `color.surface.subtle`, `color.surface.raised`, `color.text.primary`, `color.text.secondary`, `color.text.muted`, `color.border.subtle`, `color.border.default`, `color.focus.ring`, `color.status.success.foreground`, `color.status.danger.foreground` |
| 10 | **Typography Token Mappings** | `heading.sm`, `body.md`, `body.sm`, `label.md`, `label.sm`, `caption` |
| 11 | **Spacing Token Mappings** | `space.1`, `space.2`, `space.3`, `space.4`, `space.6` |
| 12 | **Sizing Token Mappings** | `icon.size.xs`, `icon.size.sm`, `icon.size.md` |
| 13 | **Radius Mappings** | `radius.sm`, `radius.md`, `radius.lg` |
| 14 | **Border Mappings** | `border.width.hairline`, `border.width.default` |
| 15 | **Elevation & Z-Index Mappings** | `elevation.0`, `elevation.1`, `elevation.2` |
| 16 | **Motion Token Mappings** | None (instantaneous) |
| 17 | **Interactive State Mappings** | **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | Context/prop driven (`EVRA-COMP` Sec. 16.4) |
| 19 | **Size-Specific Mappings** | Parent/content sized |
| 20 | **Light Theme Mappings** | `color.surface.default` -> #FFFFFF; `color.surface.subtle` -> #F1F5F9; `color.surface.raised` -> #FFFFFF; `color.text.primary` -> #0F172B |
| 21 | **Dark Theme Mappings** | `color.surface.default` -> #0F172B; `color.surface.subtle` -> #1D293D; `color.surface.raised` -> #1D293D; `color.text.primary` -> #F8FAFC |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-005`, `A11Y-009`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Primary cell text `16.28:1`+; header text on `surface.subtle` uses `color.text.secondary` (`6.92:1` Light); `DES-PROP-010` enforced: Light `color.text.muted` (`4.35:1`) is prohibited atop `color.surface.subtle` (`#F1F5F9`); use `color.text.secondary` (`6.92:1`) on subtle fills |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/04-data-display/EVRA-COMP-070-stat-card.md) (`EVRA-DOC-464`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | None |
| 28 | **Mapping Validation Status** | `VALIDATED` |

## <a id="evra-comp-071"></a>`EVRA-COMP-071` — `Accordion`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-071` |
| 2 | **Component Name** | `Accordion` |
| 3 | **Domain** | `04-data-display` |
| 4 | **Category** | `CAT-019` — Cards & Disclosure Content |
| 5 | **Architecture Classification (`ADR-003`)** | `HEADLESS_AND_STYLED` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 35`)** | `body.md`, `body.sm`, `border.width.default`, `border.width.hairline`, `caption`, `color.border.default`, `color.border.subtle`, `color.focus.ring`, `color.selection.background`, `color.selection.backgroundStrong`, `color.selection.foreground`, `color.surface.default`, `color.surface.disabled`, `color.surface.raised`, `color.surface.subtle`, `color.text.muted`, `color.text.primary`, `color.text.secondary`, `heading.sm`, `icon.size.md`, `icon.size.sm`, `icon.size.xs`, `label.md`, `label.sm`, `motion.duration.fast`, `motion.duration.normal`, `motion.easing.standard`, `radius.lg`, `radius.md`, `radius.sm`, `space.1`, `space.2`, `space.3`, `space.4`, `space.6` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | `color.surface.default`, `color.surface.subtle`, `color.surface.raised`, `color.text.primary`, `color.text.secondary`, `color.text.muted`, `color.border.subtle`, `color.border.default`, `color.focus.ring`, `color.selection.background`, `color.selection.foreground`, `color.selection.backgroundStrong`, `color.surface.disabled` |
| 10 | **Typography Token Mappings** | `heading.sm`, `body.md`, `body.sm`, `label.md`, `label.sm`, `caption` |
| 11 | **Spacing Token Mappings** | `space.1`, `space.2`, `space.3`, `space.4`, `space.6` |
| 12 | **Sizing Token Mappings** | `icon.size.xs`, `icon.size.sm`, `icon.size.md` |
| 13 | **Radius Mappings** | `radius.sm`, `radius.md`, `radius.lg` |
| 14 | **Border Mappings** | `border.width.hairline`, `border.width.default` |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | `motion.duration.fast`, `motion.duration.normal`, `motion.easing.standard` |
| 17 | **Interactive State Mappings** | **Disabled**: `color.surface.disabled` + `color.text.disabled` + `color.border.disabled` + `opacity.disabled` (WCAG 1.4.3 inactive UI exemption); **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | Context/prop driven (`EVRA-COMP` Sec. 16.4) |
| 19 | **Size-Specific Mappings** | Parent/content sized |
| 20 | **Light Theme Mappings** | `color.surface.default` -> #FFFFFF; `color.surface.subtle` -> #F1F5F9; `color.surface.raised` -> #FFFFFF; `color.text.primary` -> #0F172B |
| 21 | **Dark Theme Mappings** | `color.surface.default` -> #0F172B; `color.surface.subtle` -> #1D293D; `color.surface.raised` -> #1D293D; `color.text.primary` -> #F8FAFC |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-005`, `A11Y-009`, `A11Y-010`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Primary cell text `16.28:1`+; header text on `surface.subtle` uses `color.text.secondary` (`6.92:1` Light); `DES-PROP-010` enforced: Light `color.text.muted` (`4.35:1`) is prohibited atop `color.surface.subtle` (`#F1F5F9`); use `color.text.secondary` (`6.92:1`) on subtle fills |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/04-data-display/EVRA-COMP-071-accordion.md) (`EVRA-DOC-465`, `v0.3.0`; subcomponents: `None` *(no frozen M2.2.5 standalone entry in `EVRA-DOC-370`)* — internal declarative sub-parts: `Accordion.Item` (`AccordionItem`), `Accordion.Trigger` (`AccordionTrigger`), `Accordion.Content` (`AccordionContent`)) |
| 27 | **Unresolved Issues** | None |
| 28 | **Mapping Validation Status** | `VALIDATED` |

## <a id="evra-comp-072"></a>`EVRA-COMP-072` — `Collapsible`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-072` |
| 2 | **Component Name** | `Collapsible` |
| 3 | **Domain** | `04-data-display` |
| 4 | **Category** | `CAT-019` — Cards & Disclosure Content |
| 5 | **Architecture Classification (`ADR-003`)** | `HEADLESS_AND_STYLED` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 31`)** | `body.md`, `body.sm`, `border.width.default`, `border.width.hairline`, `caption`, `color.border.default`, `color.border.subtle`, `color.focus.ring`, `color.surface.default`, `color.surface.raised`, `color.surface.subtle`, `color.text.muted`, `color.text.primary`, `color.text.secondary`, `heading.sm`, `icon.size.md`, `icon.size.sm`, `icon.size.xs`, `label.md`, `label.sm`, `motion.duration.fast`, `motion.duration.normal`, `motion.easing.standard`, `radius.lg`, `radius.md`, `radius.sm`, `space.1`, `space.2`, `space.3`, `space.4`, `space.6` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | `color.surface.default`, `color.surface.subtle`, `color.surface.raised`, `color.text.primary`, `color.text.secondary`, `color.text.muted`, `color.border.subtle`, `color.border.default`, `color.focus.ring` |
| 10 | **Typography Token Mappings** | `heading.sm`, `body.md`, `body.sm`, `label.md`, `label.sm`, `caption` |
| 11 | **Spacing Token Mappings** | `space.1`, `space.2`, `space.3`, `space.4`, `space.6` |
| 12 | **Sizing Token Mappings** | `icon.size.xs`, `icon.size.sm`, `icon.size.md` |
| 13 | **Radius Mappings** | `radius.sm`, `radius.md`, `radius.lg` |
| 14 | **Border Mappings** | `border.width.hairline`, `border.width.default` |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | `motion.duration.fast`, `motion.duration.normal`, `motion.easing.standard` |
| 17 | **Interactive State Mappings** | **Disabled**: `color.surface.disabled` + `color.text.disabled` + `color.border.disabled` + `opacity.disabled` (WCAG 1.4.3 inactive UI exemption); **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | Context/prop driven (`EVRA-COMP` Sec. 16.4) |
| 19 | **Size-Specific Mappings** | Parent/content sized |
| 20 | **Light Theme Mappings** | `color.surface.default` -> #FFFFFF; `color.surface.subtle` -> #F1F5F9; `color.surface.raised` -> #FFFFFF; `color.text.primary` -> #0F172B |
| 21 | **Dark Theme Mappings** | `color.surface.default` -> #0F172B; `color.surface.subtle` -> #1D293D; `color.surface.raised` -> #1D293D; `color.text.primary` -> #F8FAFC |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-005`, `A11Y-009`, `A11Y-010`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Primary cell text `16.28:1`+; header text on `surface.subtle` uses `color.text.secondary` (`6.92:1` Light); `DES-PROP-010` enforced: Light `color.text.muted` (`4.35:1`) is prohibited atop `color.surface.subtle` (`#F1F5F9`); use `color.text.secondary` (`6.92:1`) on subtle fills |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/04-data-display/EVRA-COMP-072-collapsible.md) (`EVRA-DOC-466`, `v0.3.0`; subcomponents: `None` *(no frozen M2.2.5 standalone entry in `EVRA-DOC-370`)* — internal declarative sub-parts: `Collapsible.Trigger` (`CollapsibleTrigger`), `Collapsible.Content` (`CollapsibleContent`)) |
| 27 | **Unresolved Issues** | None |
| 28 | **Mapping Validation Status** | `VALIDATED` |

## <a id="evra-comp-073"></a>`EVRA-COMP-073` — `List`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-073` |
| 2 | **Component Name** | `List` |
| 3 | **Domain** | `04-data-display` |
| 4 | **Category** | `CAT-020` — Lists & Trees |
| 5 | **Architecture Classification (`ADR-003`)** | `STYLED_ONLY` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 28`)** | `body.md`, `body.sm`, `border.width.default`, `border.width.hairline`, `caption`, `color.border.default`, `color.border.subtle`, `color.focus.ring`, `color.surface.default`, `color.surface.raised`, `color.surface.subtle`, `color.text.muted`, `color.text.primary`, `color.text.secondary`, `heading.sm`, `icon.size.md`, `icon.size.sm`, `icon.size.xs`, `label.md`, `label.sm`, `radius.lg`, `radius.md`, `radius.sm`, `space.1`, `space.2`, `space.3`, `space.4`, `space.6` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | `color.surface.default`, `color.surface.subtle`, `color.surface.raised`, `color.text.primary`, `color.text.secondary`, `color.text.muted`, `color.border.subtle`, `color.border.default`, `color.focus.ring` |
| 10 | **Typography Token Mappings** | `heading.sm`, `body.md`, `body.sm`, `label.md`, `label.sm`, `caption` |
| 11 | **Spacing Token Mappings** | `space.1`, `space.2`, `space.3`, `space.4`, `space.6` |
| 12 | **Sizing Token Mappings** | `icon.size.xs`, `icon.size.sm`, `icon.size.md` |
| 13 | **Radius Mappings** | `radius.sm`, `radius.md`, `radius.lg` |
| 14 | **Border Mappings** | `border.width.hairline`, `border.width.default` |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | None (instantaneous) |
| 17 | **Interactive State Mappings** | **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | plain, bordered, inset |
| 19 | **Size-Specific Mappings** | compact, normal, relaxed |
| 20 | **Light Theme Mappings** | `color.surface.default` -> #FFFFFF; `color.surface.subtle` -> #F1F5F9; `color.surface.raised` -> #FFFFFF; `color.text.primary` -> #0F172B |
| 21 | **Dark Theme Mappings** | `color.surface.default` -> #0F172B; `color.surface.subtle` -> #1D293D; `color.surface.raised` -> #1D293D; `color.text.primary` -> #F8FAFC |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-005`, `A11Y-009`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Primary cell text `16.28:1`+; header text on `surface.subtle` uses `color.text.secondary` (`6.92:1` Light); `DES-PROP-010` enforced: Light `color.text.muted` (`4.35:1`) is prohibited atop `color.surface.subtle` (`#F1F5F9`); use `color.text.secondary` (`6.92:1`) on subtle fills |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/04-data-display/EVRA-COMP-073-list.md) (`EVRA-DOC-467`, `v0.3.0`; subcomponents: `None` *(no frozen M2.2.5 standalone entry in `EVRA-DOC-370`)* — internal declarative sub-parts: `List.Item` (`ListItem`)) |
| 27 | **Unresolved Issues** | None |
| 28 | **Mapping Validation Status** | `VALIDATED` |

## <a id="evra-comp-074"></a>`EVRA-COMP-074` — `DescriptionList`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-074` |
| 2 | **Component Name** | `DescriptionList` |
| 3 | **Domain** | `04-data-display` |
| 4 | **Category** | `CAT-020` — Lists & Trees |
| 5 | **Architecture Classification (`ADR-003`)** | `STYLED_ONLY` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 28`)** | `body.md`, `body.sm`, `border.width.default`, `border.width.hairline`, `caption`, `color.border.default`, `color.border.subtle`, `color.focus.ring`, `color.surface.default`, `color.surface.raised`, `color.surface.subtle`, `color.text.muted`, `color.text.primary`, `color.text.secondary`, `heading.sm`, `icon.size.md`, `icon.size.sm`, `icon.size.xs`, `label.md`, `label.sm`, `radius.lg`, `radius.md`, `radius.sm`, `space.1`, `space.2`, `space.3`, `space.4`, `space.6` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | `color.surface.default`, `color.surface.subtle`, `color.surface.raised`, `color.text.primary`, `color.text.secondary`, `color.text.muted`, `color.border.subtle`, `color.border.default`, `color.focus.ring` |
| 10 | **Typography Token Mappings** | `heading.sm`, `body.md`, `body.sm`, `label.md`, `label.sm`, `caption` |
| 11 | **Spacing Token Mappings** | `space.1`, `space.2`, `space.3`, `space.4`, `space.6` |
| 12 | **Sizing Token Mappings** | `icon.size.xs`, `icon.size.sm`, `icon.size.md` |
| 13 | **Radius Mappings** | `radius.sm`, `radius.md`, `radius.lg` |
| 14 | **Border Mappings** | `border.width.hairline`, `border.width.default` |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | None (instantaneous) |
| 17 | **Interactive State Mappings** | **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | Context/prop driven (`EVRA-COMP` Sec. 16.4) |
| 19 | **Size-Specific Mappings** | Parent/content sized |
| 20 | **Light Theme Mappings** | `color.surface.default` -> #FFFFFF; `color.surface.subtle` -> #F1F5F9; `color.surface.raised` -> #FFFFFF; `color.text.primary` -> #0F172B |
| 21 | **Dark Theme Mappings** | `color.surface.default` -> #0F172B; `color.surface.subtle` -> #1D293D; `color.surface.raised` -> #1D293D; `color.text.primary` -> #F8FAFC |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-005`, `A11Y-009`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Primary cell text `16.28:1`+; header text on `surface.subtle` uses `color.text.secondary` (`6.92:1` Light); `DES-PROP-010` enforced: Light `color.text.muted` (`4.35:1`) is prohibited atop `color.surface.subtle` (`#F1F5F9`); use `color.text.secondary` (`6.92:1`) on subtle fills |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/04-data-display/EVRA-COMP-074-description-list.md) (`EVRA-DOC-468`, `v0.3.0`; subcomponents: `None` *(no frozen M2.2.5 standalone entry in `EVRA-DOC-370`)* — internal declarative sub-parts: `DescriptionList.Item` (`DescriptionListItem`)) |
| 27 | **Unresolved Issues** | None |
| 28 | **Mapping Validation Status** | `VALIDATED` |

## <a id="evra-comp-075"></a>`EVRA-COMP-075` — `TreeView`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-075` |
| 2 | **Component Name** | `TreeView` |
| 3 | **Domain** | `04-data-display` |
| 4 | **Category** | `CAT-020` — Lists & Trees |
| 5 | **Architecture Classification (`ADR-003`)** | `HEADLESS_AND_STYLED` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 35`)** | `body.md`, `body.sm`, `border.width.default`, `border.width.hairline`, `caption`, `color.border.default`, `color.border.subtle`, `color.focus.ring`, `color.selection.background`, `color.selection.backgroundStrong`, `color.selection.foreground`, `color.surface.default`, `color.surface.disabled`, `color.surface.raised`, `color.surface.subtle`, `color.text.muted`, `color.text.primary`, `color.text.secondary`, `heading.sm`, `icon.size.md`, `icon.size.sm`, `icon.size.xs`, `label.md`, `label.sm`, `motion.duration.fast`, `motion.duration.normal`, `motion.easing.standard`, `radius.lg`, `radius.md`, `radius.sm`, `space.1`, `space.2`, `space.3`, `space.4`, `space.6` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | `color.surface.default`, `color.surface.subtle`, `color.surface.raised`, `color.text.primary`, `color.text.secondary`, `color.text.muted`, `color.border.subtle`, `color.border.default`, `color.focus.ring`, `color.selection.background`, `color.selection.foreground`, `color.selection.backgroundStrong`, `color.surface.disabled` |
| 10 | **Typography Token Mappings** | `heading.sm`, `body.md`, `body.sm`, `label.md`, `label.sm`, `caption` |
| 11 | **Spacing Token Mappings** | `space.1`, `space.2`, `space.3`, `space.4`, `space.6` |
| 12 | **Sizing Token Mappings** | `icon.size.xs`, `icon.size.sm`, `icon.size.md` |
| 13 | **Radius Mappings** | `radius.sm`, `radius.md`, `radius.lg` |
| 14 | **Border Mappings** | `border.width.hairline`, `border.width.default` |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | `motion.duration.fast`, `motion.duration.normal`, `motion.easing.standard` |
| 17 | **Interactive State Mappings** | **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | Context/prop driven (`EVRA-COMP` Sec. 16.4) |
| 19 | **Size-Specific Mappings** | Parent/content sized |
| 20 | **Light Theme Mappings** | `color.surface.default` -> #FFFFFF; `color.surface.subtle` -> #F1F5F9; `color.surface.raised` -> #FFFFFF; `color.text.primary` -> #0F172B |
| 21 | **Dark Theme Mappings** | `color.surface.default` -> #0F172B; `color.surface.subtle` -> #1D293D; `color.surface.raised` -> #1D293D; `color.text.primary` -> #F8FAFC |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-005`, `A11Y-009`, `A11Y-010`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Primary cell text `16.28:1`+; header text on `surface.subtle` uses `color.text.secondary` (`6.92:1` Light); `DES-PROP-010` enforced: Light `color.text.muted` (`4.35:1`) is prohibited atop `color.surface.subtle` (`#F1F5F9`); use `color.text.secondary` (`6.92:1`) on subtle fills |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/04-data-display/EVRA-COMP-075-tree-view.md) (`EVRA-DOC-469`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | None |
| 28 | **Mapping Validation Status** | `VALIDATED` |

## <a id="evra-comp-076"></a>`EVRA-COMP-076` — `Timeline`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-076` |
| 2 | **Component Name** | `Timeline` |
| 3 | **Domain** | `04-data-display` |
| 4 | **Category** | `CAT-020` — Lists & Trees |
| 5 | **Architecture Classification (`ADR-003`)** | `STYLED_ONLY` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 28`)** | `body.md`, `body.sm`, `border.width.default`, `border.width.hairline`, `caption`, `color.border.default`, `color.border.subtle`, `color.focus.ring`, `color.surface.default`, `color.surface.raised`, `color.surface.subtle`, `color.text.muted`, `color.text.primary`, `color.text.secondary`, `heading.sm`, `icon.size.md`, `icon.size.sm`, `icon.size.xs`, `label.md`, `label.sm`, `radius.lg`, `radius.md`, `radius.sm`, `space.1`, `space.2`, `space.3`, `space.4`, `space.6` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | `color.surface.default`, `color.surface.subtle`, `color.surface.raised`, `color.text.primary`, `color.text.secondary`, `color.text.muted`, `color.border.subtle`, `color.border.default`, `color.focus.ring` |
| 10 | **Typography Token Mappings** | `heading.sm`, `body.md`, `body.sm`, `label.md`, `label.sm`, `caption` |
| 11 | **Spacing Token Mappings** | `space.1`, `space.2`, `space.3`, `space.4`, `space.6` |
| 12 | **Sizing Token Mappings** | `icon.size.xs`, `icon.size.sm`, `icon.size.md` |
| 13 | **Radius Mappings** | `radius.sm`, `radius.md`, `radius.lg` |
| 14 | **Border Mappings** | `border.width.hairline`, `border.width.default` |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | None (instantaneous) |
| 17 | **Interactive State Mappings** | **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | Context/prop driven (`EVRA-COMP` Sec. 16.4) |
| 19 | **Size-Specific Mappings** | sm, md |
| 20 | **Light Theme Mappings** | `color.surface.default` -> #FFFFFF; `color.surface.subtle` -> #F1F5F9; `color.surface.raised` -> #FFFFFF; `color.text.primary` -> #0F172B |
| 21 | **Dark Theme Mappings** | `color.surface.default` -> #0F172B; `color.surface.subtle` -> #1D293D; `color.surface.raised` -> #1D293D; `color.text.primary` -> #F8FAFC |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-005`, `A11Y-009`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Primary cell text `16.28:1`+; header text on `surface.subtle` uses `color.text.secondary` (`6.92:1` Light); `DES-PROP-010` enforced: Light `color.text.muted` (`4.35:1`) is prohibited atop `color.surface.subtle` (`#F1F5F9`); use `color.text.secondary` (`6.92:1`) on subtle fills |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/04-data-display/EVRA-COMP-076-timeline.md) (`EVRA-DOC-470`, `v0.3.0`; subcomponents: `None` *(no frozen M2.2.5 standalone entry in `EVRA-DOC-370`)* — internal declarative sub-parts: `Timeline.Item` (`TimelineItem`)) |
| 27 | **Unresolved Issues** | None |
| 28 | **Mapping Validation Status** | `VALIDATED` |

## <a id="evra-comp-077"></a>`EVRA-COMP-077` — `Table`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-077` |
| 2 | **Component Name** | `Table` |
| 3 | **Domain** | `04-data-display` |
| 4 | **Category** | `CAT-021` — Data Tables |
| 5 | **Architecture Classification (`ADR-003`)** | `STYLED_ONLY` |
| 6 | **Platform Coverage (`DOC-151`)** | `WEB_PRIMARY_NATIVE_ADAPTED` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 32`)** | `body.md`, `body.sm`, `border.width.default`, `border.width.hairline`, `caption`, `color.border.default`, `color.border.subtle`, `color.focus.ring`, `color.surface.default`, `color.surface.raised`, `color.surface.subtle`, `color.text.muted`, `color.text.primary`, `color.text.secondary`, `elevation.0`, `elevation.1`, `elevation.2`, `heading.sm`, `icon.size.md`, `icon.size.sm`, `icon.size.xs`, `label.md`, `label.sm`, `radius.lg`, `radius.md`, `radius.sm`, `space.1`, `space.2`, `space.3`, `space.4`, `space.6`, `zIndex.sticky` |
| 8 | **Layer 3 Component Token Definitions** | `table.headerBackground` (`--evra-table-heade\1-\2ackground` -> `color.surface.subtle`); `table.rowHover` (`--evra-table-ro\1-\2over` -> `color.surface.subtle`); `table.rowSelected` (`--evra-table-ro\1-\2elected` -> `color.selection.background`); `table.divider` (`--evra-table-divider` -> `color.border.subtle`) |
| 9 | **Color Token Mappings** | `color.surface.default`, `color.surface.subtle`, `color.surface.raised`, `color.text.primary`, `color.text.secondary`, `color.text.muted`, `color.border.subtle`, `color.border.default`, `color.focus.ring` |
| 10 | **Typography Token Mappings** | `heading.sm`, `body.md`, `body.sm`, `label.md`, `label.sm`, `caption` |
| 11 | **Spacing Token Mappings** | `space.1`, `space.2`, `space.3`, `space.4`, `space.6` |
| 12 | **Sizing Token Mappings** | `icon.size.xs`, `icon.size.sm`, `icon.size.md` |
| 13 | **Radius Mappings** | `radius.sm`, `radius.md`, `radius.lg` |
| 14 | **Border Mappings** | `border.width.hairline`, `border.width.default` |
| 15 | **Elevation & Z-Index Mappings** | `elevation.0`, `elevation.1`, `elevation.2`, `zIndex.sticky` |
| 16 | **Motion Token Mappings** | None (instantaneous) |
| 17 | **Interactive State Mappings** | **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | Context/prop driven (`EVRA-COMP` Sec. 16.4) |
| 19 | **Size-Specific Mappings** | compact, normal, comfortable |
| 20 | **Light Theme Mappings** | `color.surface.default` -> #FFFFFF; `color.surface.subtle` -> #F1F5F9; `color.surface.raised` -> #FFFFFF; `color.text.primary` -> #0F172B |
| 21 | **Dark Theme Mappings** | `color.surface.default` -> #0F172B; `color.surface.subtle` -> #1D293D; `color.surface.raised` -> #1D293D; `color.text.primary` -> #F8FAFC |
| 22 | **Web-Specific Mappings** | Web-primary CSS Modules (`@layer evra`, CSS custom properties, `@media(hover:hover)`) |
| 23 | **React Native-Specific Mappings** | Mobile-adapted RN `StyleSheet.create` + `ThemeSchema` typed objects; strips Web hover/table-hover/scrollbars; adapts touch `hitSlop` & compact viewport layout |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-005`, `A11Y-009`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Primary cell text `16.28:1`+; header text on `surface.subtle` uses `color.text.secondary` (`6.92:1` Light); `DES-PROP-010` enforced: Light `color.text.muted` (`4.35:1`) is prohibited atop `color.surface.subtle` (`#F1F5F9`); use `color.text.secondary` (`6.92:1`) on subtle fills |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/04-data-display/EVRA-COMP-077-table.md) (`EVRA-DOC-471`, `v0.3.0`; subcomponents: `None` *(no frozen M2.2.5 standalone entry in `EVRA-DOC-370`)* — internal declarative sub-parts: `Table.Header` (`TableHeader`), `Table.Body` (`TableBody`), `Table.Row` (`TableRow`), `Table.Cell` (`TableCell`)) |
| 27 | **Unresolved Issues** | None |
| 28 | **Mapping Validation Status** | `VALIDATED` |

## <a id="evra-comp-078"></a>`EVRA-COMP-078` — `DataTable`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-078` |
| 2 | **Component Name** | `DataTable` |
| 3 | **Domain** | `04-data-display` |
| 4 | **Category** | `CAT-021` — Data Tables |
| 5 | **Architecture Classification (`ADR-003`)** | `HEADLESS_AND_STYLED` |
| 6 | **Platform Coverage (`DOC-151`)** | `WEB_PRIMARY_NATIVE_ADAPTED` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 39`)** | `body.md`, `body.sm`, `border.width.default`, `border.width.hairline`, `caption`, `color.border.default`, `color.border.subtle`, `color.focus.ring`, `color.selection.background`, `color.selection.backgroundStrong`, `color.selection.foreground`, `color.surface.default`, `color.surface.disabled`, `color.surface.raised`, `color.surface.subtle`, `color.text.muted`, `color.text.primary`, `color.text.secondary`, `elevation.0`, `elevation.1`, `elevation.2`, `heading.sm`, `icon.size.md`, `icon.size.sm`, `icon.size.xs`, `label.md`, `label.sm`, `motion.duration.fast`, `motion.duration.normal`, `motion.easing.standard`, `radius.lg`, `radius.md`, `radius.sm`, `space.1`, `space.2`, `space.3`, `space.4`, `space.6`, `zIndex.sticky` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | `color.surface.default`, `color.surface.subtle`, `color.surface.raised`, `color.text.primary`, `color.text.secondary`, `color.text.muted`, `color.border.subtle`, `color.border.default`, `color.focus.ring`, `color.selection.background`, `color.selection.foreground`, `color.selection.backgroundStrong`, `color.surface.disabled` |
| 10 | **Typography Token Mappings** | `heading.sm`, `body.md`, `body.sm`, `label.md`, `label.sm`, `caption` |
| 11 | **Spacing Token Mappings** | `space.1`, `space.2`, `space.3`, `space.4`, `space.6` |
| 12 | **Sizing Token Mappings** | `icon.size.xs`, `icon.size.sm`, `icon.size.md` |
| 13 | **Radius Mappings** | `radius.sm`, `radius.md`, `radius.lg` |
| 14 | **Border Mappings** | `border.width.hairline`, `border.width.default` |
| 15 | **Elevation & Z-Index Mappings** | `elevation.0`, `elevation.1`, `elevation.2`, `zIndex.sticky` |
| 16 | **Motion Token Mappings** | `motion.duration.fast`, `motion.duration.normal`, `motion.easing.standard` |
| 17 | **Interactive State Mappings** | **Loading**: Preserves container tint/dimensions + renders foreground-matched `Spinner` (`motion.duration.slow`, `0ms` under reduced motion); **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | Context/prop driven (`EVRA-COMP` Sec. 16.4) |
| 19 | **Size-Specific Mappings** | Parent/content sized |
| 20 | **Light Theme Mappings** | `color.surface.default` -> #FFFFFF; `color.surface.subtle` -> #F1F5F9; `color.surface.raised` -> #FFFFFF; `color.text.primary` -> #0F172B |
| 21 | **Dark Theme Mappings** | `color.surface.default` -> #0F172B; `color.surface.subtle` -> #1D293D; `color.surface.raised` -> #1D293D; `color.text.primary` -> #F8FAFC |
| 22 | **Web-Specific Mappings** | Web-primary CSS Modules (`@layer evra`, CSS custom properties, `@media(hover:hover)`) |
| 23 | **React Native-Specific Mappings** | Mobile-adapted RN `StyleSheet.create` + `ThemeSchema` typed objects; strips Web hover/table-hover/scrollbars; adapts touch `hitSlop` & compact viewport layout |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-005`, `A11Y-009`, `A11Y-010`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Primary cell text `16.28:1`+; header text on `surface.subtle` uses `color.text.secondary` (`6.92:1` Light); `DES-PROP-010` enforced: Light `color.text.muted` (`4.35:1`) is prohibited atop `color.surface.subtle` (`#F1F5F9`); use `color.text.secondary` (`6.92:1`) on subtle fills |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/04-data-display/EVRA-COMP-078-data-table.md) (`EVRA-DOC-472`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | None |
| 28 | **Mapping Validation Status** | `VALIDATED` |

## <a id="evra-comp-079"></a>`EVRA-COMP-079` — `Image`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-079` |
| 2 | **Component Name** | `Image` |
| 3 | **Domain** | `04-data-display` |
| 4 | **Category** | `CAT-022` — Media & Galleries |
| 5 | **Architecture Classification (`ADR-003`)** | `STYLED_WITH_BASIC_BEHAVIOR` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 16`)** | `border.width.default`, `border.width.strong`, `caption`, `color.border.default`, `color.border.subtle`, `color.focus.ring`, `color.surface.default`, `color.surface.subtle`, `color.text.secondary`, `focusRingWidth`, `icon.size.md`, `label.sm`, `radius.lg`, `radius.md`, `space.1`, `space.2` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | `color.surface.subtle`, `color.surface.default`, `color.text.secondary`, `color.border.subtle`, `color.border.default`, `color.focus.ring` |
| 10 | **Typography Token Mappings** | `label.sm`, `caption` |
| 11 | **Spacing Token Mappings** | `space.1`, `space.2` |
| 12 | **Sizing Token Mappings** | `icon.size.md`, `focusRingWidth` |
| 13 | **Radius Mappings** | `radius.md`, `radius.lg` |
| 14 | **Border Mappings** | `border.width.default`, `border.width.strong` |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | None (instantaneous) |
| 17 | **Interactive State Mappings** | **Loading**: Preserves container tint/dimensions + renders foreground-matched `Spinner` (`motion.duration.slow`, `0ms` under reduced motion); **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | Context/prop driven (`EVRA-COMP` Sec. 16.4) |
| 19 | **Size-Specific Mappings** | Parent/content sized |
| 20 | **Light Theme Mappings** | `color.surface.subtle` -> #F1F5F9; `color.surface.default` -> #FFFFFF; `color.text.secondary` -> #45556C; `color.border.subtle` -> #E2E8F0 |
| 21 | **Dark Theme Mappings** | `color.surface.subtle` -> #1D293D; `color.surface.default` -> #0F172B; `color.text.secondary` -> #CAD5E2; `color.border.subtle` -> #314158 |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-005`, `A11Y-009`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Fallback initials on `surface.subtle` use `color.text.secondary` (`6.92:1` Light, `9.83:1` Dark) |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/04-data-display/EVRA-COMP-079-image.md) (`EVRA-DOC-473`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | None |
| 28 | **Mapping Validation Status** | `VALIDATED` |

## <a id="evra-comp-080"></a>`EVRA-COMP-080` — `Carousel`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-080` |
| 2 | **Component Name** | `Carousel` |
| 3 | **Domain** | `04-data-display` |
| 4 | **Category** | `CAT-022` — Media & Galleries |
| 5 | **Architecture Classification (`ADR-003`)** | `HEADLESS_AND_STYLED` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 23`)** | `border.width.default`, `border.width.strong`, `caption`, `color.action.secondary.background`, `color.action.secondary.foreground`, `color.border.default`, `color.border.subtle`, `color.focus.ring`, `color.overlay.scrimBase`, `color.selection.backgroundStrong`, `color.surface.default`, `color.surface.subtle`, `color.text.secondary`, `elevation.1`, `focusRingWidth`, `icon.size.md`, `label.sm`, `motion.duration.normal`, `motion.easing.standard`, `radius.lg`, `radius.md`, `space.1`, `space.2` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | `color.surface.subtle`, `color.surface.default`, `color.text.secondary`, `color.border.subtle`, `color.border.default`, `color.focus.ring`, `color.overlay.scrimBase`, `color.action.secondary.background`, `color.action.secondary.foreground`, `color.selection.backgroundStrong` |
| 10 | **Typography Token Mappings** | `label.sm`, `caption` |
| 11 | **Spacing Token Mappings** | `space.1`, `space.2` |
| 12 | **Sizing Token Mappings** | `icon.size.md`, `focusRingWidth` |
| 13 | **Radius Mappings** | `radius.md`, `radius.lg` |
| 14 | **Border Mappings** | `border.width.default`, `border.width.strong` |
| 15 | **Elevation & Z-Index Mappings** | `elevation.1` |
| 16 | **Motion Token Mappings** | `motion.duration.normal`, `motion.easing.standard` |
| 17 | **Interactive State Mappings** | **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | Context/prop driven (`EVRA-COMP` Sec. 16.4) |
| 19 | **Size-Specific Mappings** | Parent/content sized |
| 20 | **Light Theme Mappings** | `color.surface.subtle` -> #F1F5F9; `color.surface.default` -> #FFFFFF; `color.text.secondary` -> #45556C; `color.border.subtle` -> #E2E8F0 |
| 21 | **Dark Theme Mappings** | `color.surface.subtle` -> #1D293D; `color.surface.default` -> #0F172B; `color.text.secondary` -> #CAD5E2; `color.border.subtle` -> #314158 |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-005`, `A11Y-009`, `A11Y-010`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Fallback initials on `surface.subtle` use `color.text.secondary` (`6.92:1` Light, `9.83:1` Dark) |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/04-data-display/EVRA-COMP-080-carousel.md) (`EVRA-DOC-474`, `v0.3.0`; subcomponents: `None` *(no frozen M2.2.5 standalone entry in `EVRA-DOC-370`)* — internal declarative sub-parts: `Carousel.Slide` (`CarouselSlide`)) |
| 27 | **Unresolved Issues** | None |
| 28 | **Mapping Validation Status** | `VALIDATED` |

## <a id="evra-comp-081"></a>`EVRA-COMP-081` — `ImageGallery`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-081` |
| 2 | **Component Name** | `ImageGallery` |
| 3 | **Domain** | `04-data-display` |
| 4 | **Category** | `CAT-022` — Media & Galleries |
| 5 | **Architecture Classification (`ADR-003`)** | `HEADLESS_AND_STYLED` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 24`)** | `border.width.default`, `border.width.strong`, `caption`, `color.action.secondary.background`, `color.action.secondary.foreground`, `color.border.default`, `color.border.subtle`, `color.focus.ring`, `color.overlay.scrimBase`, `color.selection.backgroundStrong`, `color.surface.default`, `color.surface.subtle`, `color.text.secondary`, `elevation.2`, `focusRingWidth`, `icon.size.md`, `label.sm`, `motion.duration.normal`, `motion.easing.standard`, `radius.lg`, `radius.md`, `space.1`, `space.2`, `zIndex.modal` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | `color.surface.subtle`, `color.surface.default`, `color.text.secondary`, `color.border.subtle`, `color.border.default`, `color.focus.ring`, `color.overlay.scrimBase`, `color.action.secondary.background`, `color.action.secondary.foreground`, `color.selection.backgroundStrong` |
| 10 | **Typography Token Mappings** | `label.sm`, `caption` |
| 11 | **Spacing Token Mappings** | `space.1`, `space.2` |
| 12 | **Sizing Token Mappings** | `icon.size.md`, `focusRingWidth` |
| 13 | **Radius Mappings** | `radius.md`, `radius.lg` |
| 14 | **Border Mappings** | `border.width.default`, `border.width.strong` |
| 15 | **Elevation & Z-Index Mappings** | `elevation.2`, `zIndex.modal` |
| 16 | **Motion Token Mappings** | `motion.duration.normal`, `motion.easing.standard` |
| 17 | **Interactive State Mappings** | **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | Context/prop driven (`EVRA-COMP` Sec. 16.4) |
| 19 | **Size-Specific Mappings** | Parent/content sized |
| 20 | **Light Theme Mappings** | `color.surface.subtle` -> #F1F5F9; `color.surface.default` -> #FFFFFF; `color.text.secondary` -> #45556C; `color.border.subtle` -> #E2E8F0 |
| 21 | **Dark Theme Mappings** | `color.surface.subtle` -> #1D293D; `color.surface.default` -> #0F172B; `color.text.secondary` -> #CAD5E2; `color.border.subtle` -> #314158 |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-005`, `A11Y-009`, `A11Y-010`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Fallback initials on `surface.subtle` use `color.text.secondary` (`6.92:1` Light, `9.83:1` Dark) |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/04-data-display/EVRA-COMP-081-image-gallery.md) (`EVRA-DOC-475`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | None |
| 28 | **Mapping Validation Status** | `VALIDATED` |

## <a id="evra-comp-082"></a>`EVRA-COMP-082` — `ChartContainer`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-082` |
| 2 | **Component Name** | `ChartContainer` |
| 3 | **Domain** | `04-data-display` |
| 4 | **Category** | `CAT-023` — Data Visualization |
| 5 | **Architecture Classification (`ADR-003`)** | `HEADLESS_AND_STYLED` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 32`)** | `border.width.default`, `border.width.hairline`, `caption`, `color.chart.1`, `color.chart.2`, `color.chart.3`, `color.chart.4`, `color.chart.5`, `color.chart.6`, `color.chart.7`, `color.chart.8`, `color.chart.axis`, `color.chart.grid`, `color.focus.ring`, `color.overlay.tooltipBackground`, `color.overlay.tooltipBorder`, `color.overlay.tooltipForeground`, `color.surface.default`, `color.text.primary`, `color.text.secondary`, `elevation.3`, `icon.size.xs`, `label.sm`, `motion.duration.normal`, `motion.easing.decelerate`, `overlay.arrowSize`, `radius.md`, `radius.xs`, `space.2`, `space.3`, `space.4`, `zIndex.tooltip` |
| 8 | **Layer 3 Component Token Definitions** | `chart.series1` (`--evra-chart-series-1` -> `color.chart.1`); `chart.series2` (`--evra-chart-series-2` -> `color.chart.2`); `chart.series3` (`--evra-chart-series-3` -> `color.chart.3`); `chart.series4` (`--evra-chart-series-4` -> `color.chart.4`); `chart.series5` (`--evra-chart-series-5` -> `color.chart.5`); `chart.series6` (`--evra-chart-series-6` -> `color.chart.6`); `chart.series7` (`--evra-chart-series-7` -> `color.chart.7`); `chart.series8` (`--evra-chart-series-8` -> `color.chart.8`); `chart.grid` (`--evra-chart-grid` -> `color.chart.grid`); `chart.axis` (`--evra-chart-axis` -> `color.chart.axis`) |
| 9 | **Color Token Mappings** | `color.chart.1`, `color.chart.2`, `color.chart.3`, `color.chart.4`, `color.chart.5`, `color.chart.6`, `color.chart.7`, `color.chart.8`, `color.chart.grid`, `color.chart.axis`, `color.surface.default`, `color.text.primary`, `color.text.secondary`, `color.overlay.tooltipBackground`, `color.overlay.tooltipForeground`, `color.overlay.tooltipBorder`, `color.focus.ring` |
| 10 | **Typography Token Mappings** | `label.sm`, `caption` |
| 11 | **Spacing Token Mappings** | `space.2`, `space.3`, `space.4` |
| 12 | **Sizing Token Mappings** | `icon.size.xs`, `overlay.arrowSize` |
| 13 | **Radius Mappings** | `radius.xs`, `radius.md` |
| 14 | **Border Mappings** | `border.width.hairline`, `border.width.default` |
| 15 | **Elevation & Z-Index Mappings** | `elevation.3`, `zIndex.tooltip` |
| 16 | **Motion Token Mappings** | `motion.duration.normal`, `motion.easing.decelerate` |
| 17 | **Interactive State Mappings** | **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | Context/prop driven (`EVRA-COMP` Sec. 16.4) |
| 19 | **Size-Specific Mappings** | Parent/content sized |
| 20 | **Light Theme Mappings** | `color.chart.1` -> #7F22FE; `color.chart.2` -> #0084D1; `color.chart.3` -> #F54900; `color.chart.4` -> #008236 |
| 21 | **Dark Theme Mappings** | `color.chart.1` -> #A684FF; `color.chart.2` -> #00A6F4; `color.chart.3` -> #FF8904; `color.chart.4` -> #00C950 |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-005`, `A11Y-009`, `A11Y-010`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Every `chart.1..8` clears `>= 3.0:1` vs chart surfaces (`3.22:1`–`10.55:1`); stacked/pie fills require `1px–2px` `surface.default` gap + SVG patterns/markers; legend labels use `text.primary`/`secondary` |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/04-data-display/EVRA-COMP-082-chart-container.md) (`EVRA-DOC-476`, `v0.3.0`; subcomponents: `ChartContainer.ChartTooltip` (`ChartContainerChartTooltip`)) |
| 27 | **Unresolved Issues** | Numeric `zIndex` strata integers deferred to M05.9 CSS scale lock (`EVRA-DOC-590` Sec. 6) |
| 28 | **Mapping Validation Status** | `VALIDATED_WITH_CARRIED_SCALE_NOTES` |

## <a id="evra-comp-083"></a>`EVRA-COMP-083` — `BarChart`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-083` |
| 2 | **Component Name** | `BarChart` |
| 3 | **Domain** | `04-data-display` |
| 4 | **Category** | `CAT-023` — Data Visualization |
| 5 | **Architecture Classification (`ADR-003`)** | `HEADLESS_AND_STYLED` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 30`)** | `border.width.default`, `border.width.hairline`, `caption`, `color.chart.1`, `color.chart.2`, `color.chart.3`, `color.chart.4`, `color.chart.5`, `color.chart.6`, `color.chart.7`, `color.chart.8`, `color.chart.axis`, `color.chart.grid`, `color.focus.ring`, `color.overlay.tooltipBackground`, `color.overlay.tooltipBorder`, `color.overlay.tooltipForeground`, `color.surface.default`, `color.text.primary`, `color.text.secondary`, `icon.size.xs`, `label.sm`, `motion.duration.normal`, `motion.easing.decelerate`, `overlay.arrowSize`, `radius.md`, `radius.xs`, `space.2`, `space.3`, `space.4` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | `color.chart.1`, `color.chart.2`, `color.chart.3`, `color.chart.4`, `color.chart.5`, `color.chart.6`, `color.chart.7`, `color.chart.8`, `color.chart.grid`, `color.chart.axis`, `color.surface.default`, `color.text.primary`, `color.text.secondary`, `color.overlay.tooltipBackground`, `color.overlay.tooltipForeground`, `color.overlay.tooltipBorder`, `color.focus.ring` |
| 10 | **Typography Token Mappings** | `label.sm`, `caption` |
| 11 | **Spacing Token Mappings** | `space.2`, `space.3`, `space.4` |
| 12 | **Sizing Token Mappings** | `icon.size.xs`, `overlay.arrowSize` |
| 13 | **Radius Mappings** | `radius.xs`, `radius.md` |
| 14 | **Border Mappings** | `border.width.hairline`, `border.width.default` |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | `motion.duration.normal`, `motion.easing.decelerate` |
| 17 | **Interactive State Mappings** | **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | Context/prop driven (`EVRA-COMP` Sec. 16.4) |
| 19 | **Size-Specific Mappings** | Parent/content sized |
| 20 | **Light Theme Mappings** | `color.chart.1` -> #7F22FE; `color.chart.2` -> #0084D1; `color.chart.3` -> #F54900; `color.chart.4` -> #008236 |
| 21 | **Dark Theme Mappings** | `color.chart.1` -> #A684FF; `color.chart.2` -> #00A6F4; `color.chart.3` -> #FF8904; `color.chart.4` -> #00C950 |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-005`, `A11Y-009`, `A11Y-010`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Every `chart.1..8` clears `>= 3.0:1` vs chart surfaces (`3.22:1`–`10.55:1`); stacked/pie fills require `1px–2px` `surface.default` gap + SVG patterns/markers; legend labels use `text.primary`/`secondary` |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/04-data-display/EVRA-COMP-083-bar-chart.md) (`EVRA-DOC-477`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | None |
| 28 | **Mapping Validation Status** | `VALIDATED` |

## <a id="evra-comp-084"></a>`EVRA-COMP-084` — `LineChart`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-084` |
| 2 | **Component Name** | `LineChart` |
| 3 | **Domain** | `04-data-display` |
| 4 | **Category** | `CAT-023` — Data Visualization |
| 5 | **Architecture Classification (`ADR-003`)** | `HEADLESS_AND_STYLED` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 30`)** | `border.width.default`, `border.width.hairline`, `caption`, `color.chart.1`, `color.chart.2`, `color.chart.3`, `color.chart.4`, `color.chart.5`, `color.chart.6`, `color.chart.7`, `color.chart.8`, `color.chart.axis`, `color.chart.grid`, `color.focus.ring`, `color.overlay.tooltipBackground`, `color.overlay.tooltipBorder`, `color.overlay.tooltipForeground`, `color.surface.default`, `color.text.primary`, `color.text.secondary`, `icon.size.xs`, `label.sm`, `motion.duration.normal`, `motion.easing.decelerate`, `overlay.arrowSize`, `radius.md`, `radius.xs`, `space.2`, `space.3`, `space.4` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | `color.chart.1`, `color.chart.2`, `color.chart.3`, `color.chart.4`, `color.chart.5`, `color.chart.6`, `color.chart.7`, `color.chart.8`, `color.chart.grid`, `color.chart.axis`, `color.surface.default`, `color.text.primary`, `color.text.secondary`, `color.overlay.tooltipBackground`, `color.overlay.tooltipForeground`, `color.overlay.tooltipBorder`, `color.focus.ring` |
| 10 | **Typography Token Mappings** | `label.sm`, `caption` |
| 11 | **Spacing Token Mappings** | `space.2`, `space.3`, `space.4` |
| 12 | **Sizing Token Mappings** | `icon.size.xs`, `overlay.arrowSize` |
| 13 | **Radius Mappings** | `radius.xs`, `radius.md` |
| 14 | **Border Mappings** | `border.width.hairline`, `border.width.default` |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | `motion.duration.normal`, `motion.easing.decelerate` |
| 17 | **Interactive State Mappings** | **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | Context/prop driven (`EVRA-COMP` Sec. 16.4) |
| 19 | **Size-Specific Mappings** | Parent/content sized |
| 20 | **Light Theme Mappings** | `color.chart.1` -> #7F22FE; `color.chart.2` -> #0084D1; `color.chart.3` -> #F54900; `color.chart.4` -> #008236 |
| 21 | **Dark Theme Mappings** | `color.chart.1` -> #A684FF; `color.chart.2` -> #00A6F4; `color.chart.3` -> #FF8904; `color.chart.4` -> #00C950 |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-005`, `A11Y-009`, `A11Y-010`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Every `chart.1..8` clears `>= 3.0:1` vs chart surfaces (`3.22:1`–`10.55:1`); stacked/pie fills require `1px–2px` `surface.default` gap + SVG patterns/markers; legend labels use `text.primary`/`secondary` |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/04-data-display/EVRA-COMP-084-line-chart.md) (`EVRA-DOC-478`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | None |
| 28 | **Mapping Validation Status** | `VALIDATED` |

## <a id="evra-comp-085"></a>`EVRA-COMP-085` — `AreaChart`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-085` |
| 2 | **Component Name** | `AreaChart` |
| 3 | **Domain** | `04-data-display` |
| 4 | **Category** | `CAT-023` — Data Visualization |
| 5 | **Architecture Classification (`ADR-003`)** | `HEADLESS_AND_STYLED` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 30`)** | `border.width.default`, `border.width.hairline`, `caption`, `color.chart.1`, `color.chart.2`, `color.chart.3`, `color.chart.4`, `color.chart.5`, `color.chart.6`, `color.chart.7`, `color.chart.8`, `color.chart.axis`, `color.chart.grid`, `color.focus.ring`, `color.overlay.tooltipBackground`, `color.overlay.tooltipBorder`, `color.overlay.tooltipForeground`, `color.surface.default`, `color.text.primary`, `color.text.secondary`, `icon.size.xs`, `label.sm`, `motion.duration.normal`, `motion.easing.decelerate`, `overlay.arrowSize`, `radius.md`, `radius.xs`, `space.2`, `space.3`, `space.4` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | `color.chart.1`, `color.chart.2`, `color.chart.3`, `color.chart.4`, `color.chart.5`, `color.chart.6`, `color.chart.7`, `color.chart.8`, `color.chart.grid`, `color.chart.axis`, `color.surface.default`, `color.text.primary`, `color.text.secondary`, `color.overlay.tooltipBackground`, `color.overlay.tooltipForeground`, `color.overlay.tooltipBorder`, `color.focus.ring` |
| 10 | **Typography Token Mappings** | `label.sm`, `caption` |
| 11 | **Spacing Token Mappings** | `space.2`, `space.3`, `space.4` |
| 12 | **Sizing Token Mappings** | `icon.size.xs`, `overlay.arrowSize` |
| 13 | **Radius Mappings** | `radius.xs`, `radius.md` |
| 14 | **Border Mappings** | `border.width.hairline`, `border.width.default` |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | `motion.duration.normal`, `motion.easing.decelerate` |
| 17 | **Interactive State Mappings** | **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | Context/prop driven (`EVRA-COMP` Sec. 16.4) |
| 19 | **Size-Specific Mappings** | Parent/content sized |
| 20 | **Light Theme Mappings** | `color.chart.1` -> #7F22FE; `color.chart.2` -> #0084D1; `color.chart.3` -> #F54900; `color.chart.4` -> #008236 |
| 21 | **Dark Theme Mappings** | `color.chart.1` -> #A684FF; `color.chart.2` -> #00A6F4; `color.chart.3` -> #FF8904; `color.chart.4` -> #00C950 |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-005`, `A11Y-009`, `A11Y-010`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Every `chart.1..8` clears `>= 3.0:1` vs chart surfaces (`3.22:1`–`10.55:1`); stacked/pie fills require `1px–2px` `surface.default` gap + SVG patterns/markers; legend labels use `text.primary`/`secondary` |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/04-data-display/EVRA-COMP-085-area-chart.md) (`EVRA-DOC-479`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | None |
| 28 | **Mapping Validation Status** | `VALIDATED` |

## <a id="evra-comp-086"></a>`EVRA-COMP-086` — `PieChart`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-086` |
| 2 | **Component Name** | `PieChart` |
| 3 | **Domain** | `04-data-display` |
| 4 | **Category** | `CAT-023` — Data Visualization |
| 5 | **Architecture Classification (`ADR-003`)** | `HEADLESS_AND_STYLED` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 30`)** | `border.width.default`, `border.width.hairline`, `caption`, `color.chart.1`, `color.chart.2`, `color.chart.3`, `color.chart.4`, `color.chart.5`, `color.chart.6`, `color.chart.7`, `color.chart.8`, `color.chart.axis`, `color.chart.grid`, `color.focus.ring`, `color.overlay.tooltipBackground`, `color.overlay.tooltipBorder`, `color.overlay.tooltipForeground`, `color.surface.default`, `color.text.primary`, `color.text.secondary`, `icon.size.xs`, `label.sm`, `motion.duration.normal`, `motion.easing.decelerate`, `overlay.arrowSize`, `radius.md`, `radius.xs`, `space.2`, `space.3`, `space.4` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | `color.chart.1`, `color.chart.2`, `color.chart.3`, `color.chart.4`, `color.chart.5`, `color.chart.6`, `color.chart.7`, `color.chart.8`, `color.chart.grid`, `color.chart.axis`, `color.surface.default`, `color.text.primary`, `color.text.secondary`, `color.overlay.tooltipBackground`, `color.overlay.tooltipForeground`, `color.overlay.tooltipBorder`, `color.focus.ring` |
| 10 | **Typography Token Mappings** | `label.sm`, `caption` |
| 11 | **Spacing Token Mappings** | `space.2`, `space.3`, `space.4` |
| 12 | **Sizing Token Mappings** | `icon.size.xs`, `overlay.arrowSize` |
| 13 | **Radius Mappings** | `radius.xs`, `radius.md` |
| 14 | **Border Mappings** | `border.width.hairline`, `border.width.default` |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | `motion.duration.normal`, `motion.easing.decelerate` |
| 17 | **Interactive State Mappings** | **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | Context/prop driven (`EVRA-COMP` Sec. 16.4) |
| 19 | **Size-Specific Mappings** | Parent/content sized |
| 20 | **Light Theme Mappings** | `color.chart.1` -> #7F22FE; `color.chart.2` -> #0084D1; `color.chart.3` -> #F54900; `color.chart.4` -> #008236 |
| 21 | **Dark Theme Mappings** | `color.chart.1` -> #A684FF; `color.chart.2` -> #00A6F4; `color.chart.3` -> #FF8904; `color.chart.4` -> #00C950 |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-005`, `A11Y-009`, `A11Y-010`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Every `chart.1..8` clears `>= 3.0:1` vs chart surfaces (`3.22:1`–`10.55:1`); stacked/pie fills require `1px–2px` `surface.default` gap + SVG patterns/markers; legend labels use `text.primary`/`secondary` |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/04-data-display/EVRA-COMP-086-pie-chart.md) (`EVRA-DOC-480`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | None |
| 28 | **Mapping Validation Status** | `VALIDATED` |

## <a id="evra-comp-087"></a>`EVRA-COMP-087` — `Sparkline`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-087` |
| 2 | **Component Name** | `Sparkline` |
| 3 | **Domain** | `04-data-display` |
| 4 | **Category** | `CAT-023` — Data Visualization |
| 5 | **Architecture Classification (`ADR-003`)** | `STYLED_ONLY` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 30`)** | `border.width.default`, `border.width.hairline`, `caption`, `color.chart.1`, `color.chart.2`, `color.chart.3`, `color.chart.4`, `color.chart.5`, `color.chart.6`, `color.chart.7`, `color.chart.8`, `color.chart.axis`, `color.chart.grid`, `color.focus.ring`, `color.overlay.tooltipBackground`, `color.overlay.tooltipBorder`, `color.overlay.tooltipForeground`, `color.surface.default`, `color.text.primary`, `color.text.secondary`, `icon.size.xs`, `label.sm`, `motion.duration.normal`, `motion.easing.decelerate`, `overlay.arrowSize`, `radius.md`, `radius.xs`, `space.2`, `space.3`, `space.4` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | `color.chart.1`, `color.chart.2`, `color.chart.3`, `color.chart.4`, `color.chart.5`, `color.chart.6`, `color.chart.7`, `color.chart.8`, `color.chart.grid`, `color.chart.axis`, `color.surface.default`, `color.text.primary`, `color.text.secondary`, `color.overlay.tooltipBackground`, `color.overlay.tooltipForeground`, `color.overlay.tooltipBorder`, `color.focus.ring` |
| 10 | **Typography Token Mappings** | `label.sm`, `caption` |
| 11 | **Spacing Token Mappings** | `space.2`, `space.3`, `space.4` |
| 12 | **Sizing Token Mappings** | `icon.size.xs`, `overlay.arrowSize` |
| 13 | **Radius Mappings** | `radius.xs`, `radius.md` |
| 14 | **Border Mappings** | `border.width.hairline`, `border.width.default` |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | `motion.duration.normal`, `motion.easing.decelerate` |
| 17 | **Interactive State Mappings** | **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | line, area, bar |
| 19 | **Size-Specific Mappings** | Parent/content sized |
| 20 | **Light Theme Mappings** | `color.chart.1` -> #7F22FE; `color.chart.2` -> #0084D1; `color.chart.3` -> #F54900; `color.chart.4` -> #008236 |
| 21 | **Dark Theme Mappings** | `color.chart.1` -> #A684FF; `color.chart.2` -> #00A6F4; `color.chart.3` -> #FF8904; `color.chart.4` -> #00C950 |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-005`, `A11Y-009`, `A11Y-010`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Every `chart.1..8` clears `>= 3.0:1` vs chart surfaces (`3.22:1`–`10.55:1`); stacked/pie fills require `1px–2px` `surface.default` gap + SVG patterns/markers; legend labels use `text.primary`/`secondary` |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/04-data-display/EVRA-COMP-087-sparkline.md) (`EVRA-DOC-481`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | None |
| 28 | **Mapping Validation Status** | `VALIDATED` |

