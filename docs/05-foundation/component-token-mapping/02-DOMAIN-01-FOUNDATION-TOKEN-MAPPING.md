# M05.6 Token Mapping — Domain 01 — Foundation (18 Components)

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-600` |
| **Title** | M05.6 Token Mapping — Domain 01 — Foundation (18 Components) |
| **Version** | `1.0.1` |
| **Status** | `APPROVED` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Design Systems Architect & Token Mapping Lead |
| **Reviewer** | `Ezhil` *(Maintainer Review Gate; authoritative approvals via `EVRA-DOC-597`)* |
| **Purpose** | Document complete 28-field Layer 1/2/3 token mappings, state behaviors, Light/Dark resolutions, Web/Native adaptations, and accessibility traceability for all 18 components in `01-foundation`. |
| **Scope** | EVRA-COMP-001 through EVRA-COMP-018 (`01-foundation`). |
| **Related Documents** | [00-COMPONENT-TOKEN-MAPPING-GOVERNANCE.md](./00-COMPONENT-TOKEN-MAPPING-GOVERNANCE.md), [01-MASTER-155-COMPONENT-TOKEN-MAPPING-MATRIX.md](./01-MASTER-155-COMPONENT-TOKEN-MAPPING-MATRIX.md) |

## Change History

| Version | Date | Author | Summary of Change | Approval Status |
|---|---|---|---|---|
| `1.0.0` | `2026-12-17` | Principal Design Systems Architect | Authored M05.6 component token mapping deliverable atop `EVRA-DOC-597` (`db12c9f`). | `IN_REVIEW` |
| `1.0.1` | `2026-12-17` | Documentation Governance Engineer *(Maintainer Authority: Ezhil)* | Promoted `IN_REVIEW` -> `APPROVED` under `DEC-P5-M058-001` (`ACCEPT_M05_8_CLOSURE`, [`EVRA-DOC-625`](../16-PHASE-05-MAINTAINER-FINAL-DECISION-RECORD.md)); technical content, carried scalar notes, technical risks, and `NOT_TESTED` runtime gates preserved. | `APPROVED` |

---
## <a id="evra-comp-001"></a>`EVRA-COMP-001` — `Box`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-001` |
| 2 | **Component Name** | `Box` |
| 3 | **Domain** | `01-foundation` |
| 4 | **Category** | `CAT-001` — Layout Primitives |
| 5 | **Architecture Classification (`ADR-003`)** | `STYLED_ONLY` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 18`)** | `border.width.default`, `color.border.default`, `color.border.subtle`, `color.surface.default`, `color.surface.subtle`, `elevation.0`, `elevation.1`, `radius.lg`, `radius.md`, `radius.none`, `radius.sm`, `space.0`, `space.1`, `space.2`, `space.3`, `space.4`, `space.6`, `space.8` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | `color.surface.default`, `color.surface.subtle`, `color.border.subtle`, `color.border.default` |
| 10 | **Typography Token Mappings** | None (`0` rendered text styles owned directly) |
| 11 | **Spacing Token Mappings** | `space.0`, `space.1`, `space.2`, `space.3`, `space.4`, `space.6`, `space.8` |
| 12 | **Sizing Token Mappings** | None |
| 13 | **Radius Mappings** | `radius.none`, `radius.sm`, `radius.md`, `radius.lg` |
| 14 | **Border Mappings** | `border.width.default` |
| 15 | **Elevation & Z-Index Mappings** | `elevation.0`, `elevation.1` |
| 16 | **Motion Token Mappings** | None (instantaneous) |
| 17 | **Interactive State Mappings** | **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | Composable surface/spacing/border props referencing Layer 2 tokens only (no raw hex/px) |
| 19 | **Size-Specific Mappings** | Parent/content sized |
| 20 | **Light Theme Mappings** | `color.surface.default` -> #FFFFFF; `color.surface.subtle` -> #F1F5F9; `color.border.subtle` -> #E2E8F0; `color.border.default` -> #62748E |
| 21 | **Dark Theme Mappings** | `color.surface.default` -> #0F172B; `color.surface.subtle` -> #1D293D; `color.border.subtle` -> #314158; `color.border.default` -> #62748E |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-009`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Text `>= 4.5:1` (`SC 1.4.3`); interactive boundaries & focus rings `>= 3.0:1` (`SC 1.4.11` / `SC 2.4.11`); disabled exempt |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/01-foundation/EVRA-COMP-001-box.md) (`EVRA-DOC-395`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | None |
| 28 | **Mapping Validation Status** | `VALIDATED` |

## <a id="evra-comp-002"></a>`EVRA-COMP-002` — `Stack`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-002` |
| 2 | **Component Name** | `Stack` |
| 3 | **Domain** | `01-foundation` |
| 4 | **Category** | `CAT-001` — Layout Primitives |
| 5 | **Architecture Classification (`ADR-003`)** | `STYLED_ONLY` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 11`)** | `space.0`, `space.1`, `space.10`, `space.12`, `space.16`, `space.2`, `space.3`, `space.4`, `space.5`, `space.6`, `space.8` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | None (`0` painted colors) |
| 10 | **Typography Token Mappings** | None (`0` rendered text styles owned directly) |
| 11 | **Spacing Token Mappings** | `space.0`, `space.1`, `space.2`, `space.3`, `space.4`, `space.5`, `space.6`, `space.8`, `space.10`, `space.12`, `space.16` |
| 12 | **Sizing Token Mappings** | None |
| 13 | **Radius Mappings** | None |
| 14 | **Border Mappings** | None |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | None (instantaneous) |
| 17 | **Interactive State Mappings** | **Default**: Static layout flow geometry (`0` interactive visual state overrides) |
| 18 | **Variant-Specific Mappings** | None (single visual form) |
| 19 | **Size-Specific Mappings** | Fixed / content-intrinsic (no `size` prop) |
| 20 | **Light Theme Mappings** | N/A (transparent layout container) |
| 21 | **Dark Theme Mappings** | N/A (transparent layout container) |
| 22 | **Web-Specific Mappings** | CSS Flexbox / CSS Grid inside `@layer evra` using `var(--evra-space-*)` gap/padding tokens |
| 23 | **React Native-Specific Mappings** | React Native Yoga `<View>` flex/gap properties consuming numeric `space.*` dp tokens |
| 24 | **Accessibility Dependencies** | `WCAG 1.4.10 Reflow`, `WCAG 1.3.2 Meaningful Sequence` |
| 25 | **Contrast Requirements** | N/A (inherits parent background and child text contrast) |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/01-foundation/EVRA-COMP-002-stack.md) (`EVRA-DOC-396`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | None |
| 28 | **Mapping Validation Status** | `VALIDATED_LAYOUT_ONLY` |

## <a id="evra-comp-003"></a>`EVRA-COMP-003` — `Flex`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-003` |
| 2 | **Component Name** | `Flex` |
| 3 | **Domain** | `01-foundation` |
| 4 | **Category** | `CAT-001` — Layout Primitives |
| 5 | **Architecture Classification (`ADR-003`)** | `STYLED_ONLY` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 11`)** | `space.0`, `space.1`, `space.10`, `space.12`, `space.16`, `space.2`, `space.3`, `space.4`, `space.5`, `space.6`, `space.8` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | None (`0` painted colors) |
| 10 | **Typography Token Mappings** | None (`0` rendered text styles owned directly) |
| 11 | **Spacing Token Mappings** | `space.0`, `space.1`, `space.2`, `space.3`, `space.4`, `space.5`, `space.6`, `space.8`, `space.10`, `space.12`, `space.16` |
| 12 | **Sizing Token Mappings** | None |
| 13 | **Radius Mappings** | None |
| 14 | **Border Mappings** | None |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | None (instantaneous) |
| 17 | **Interactive State Mappings** | **Default**: Static layout flow geometry (`0` interactive visual state overrides) |
| 18 | **Variant-Specific Mappings** | None (single visual form) |
| 19 | **Size-Specific Mappings** | Fixed / content-intrinsic (no `size` prop) |
| 20 | **Light Theme Mappings** | N/A (transparent layout container) |
| 21 | **Dark Theme Mappings** | N/A (transparent layout container) |
| 22 | **Web-Specific Mappings** | CSS Flexbox / CSS Grid inside `@layer evra` using `var(--evra-space-*)` gap/padding tokens |
| 23 | **React Native-Specific Mappings** | React Native Yoga `<View>` flex/gap properties consuming numeric `space.*` dp tokens |
| 24 | **Accessibility Dependencies** | `WCAG 1.4.10 Reflow`, `WCAG 1.3.2 Meaningful Sequence` |
| 25 | **Contrast Requirements** | N/A (inherits parent background and child text contrast) |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/01-foundation/EVRA-COMP-003-flex.md) (`EVRA-DOC-397`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | None |
| 28 | **Mapping Validation Status** | `VALIDATED_LAYOUT_ONLY` |

## <a id="evra-comp-004"></a>`EVRA-COMP-004` — `Spacer`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-004` |
| 2 | **Component Name** | `Spacer` |
| 3 | **Domain** | `01-foundation` |
| 4 | **Category** | `CAT-001` — Layout Primitives |
| 5 | **Architecture Classification (`ADR-003`)** | `STYLED_ONLY` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 12`)** | `space.1`, `space.10`, `space.12`, `space.16`, `space.2`, `space.20`, `space.24`, `space.3`, `space.4`, `space.5`, `space.6`, `space.8` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | None (`0` painted colors) |
| 10 | **Typography Token Mappings** | None (`0` rendered text styles owned directly) |
| 11 | **Spacing Token Mappings** | `space.1`, `space.2`, `space.3`, `space.4`, `space.5`, `space.6`, `space.8`, `space.10`, `space.12`, `space.16`, `space.20`, `space.24` |
| 12 | **Sizing Token Mappings** | None |
| 13 | **Radius Mappings** | None |
| 14 | **Border Mappings** | None |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | None (instantaneous) |
| 17 | **Interactive State Mappings** | **Default**: Static layout flow geometry (`0` interactive visual state overrides) |
| 18 | **Variant-Specific Mappings** | None (single visual form) |
| 19 | **Size-Specific Mappings** | `size` maps directly to `space.0`–`space.24` steps (`4px` base grid) |
| 20 | **Light Theme Mappings** | N/A (transparent layout container) |
| 21 | **Dark Theme Mappings** | N/A (transparent layout container) |
| 22 | **Web-Specific Mappings** | CSS Flexbox / CSS Grid inside `@layer evra` using `var(--evra-space-*)` gap/padding tokens |
| 23 | **React Native-Specific Mappings** | React Native Yoga `<View>` flex/gap properties consuming numeric `space.*` dp tokens |
| 24 | **Accessibility Dependencies** | `WCAG 1.4.10 Reflow`, `WCAG 1.3.2 Meaningful Sequence` |
| 25 | **Contrast Requirements** | N/A (inherits parent background and child text contrast) |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/01-foundation/EVRA-COMP-004-spacer.md) (`EVRA-DOC-398`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | None |
| 28 | **Mapping Validation Status** | `VALIDATED_LAYOUT_ONLY` |

## <a id="evra-comp-005"></a>`EVRA-COMP-005` — `AspectRatio`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-005` |
| 2 | **Component Name** | `AspectRatio` |
| 3 | **Domain** | `01-foundation` |
| 4 | **Category** | `CAT-001` — Layout Primitives |
| 5 | **Architecture Classification (`ADR-003`)** | `STYLED_ONLY` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 2`)** | `radius.md`, `radius.none` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | None (`0` painted colors) |
| 10 | **Typography Token Mappings** | None (`0` rendered text styles owned directly) |
| 11 | **Spacing Token Mappings** | None |
| 12 | **Sizing Token Mappings** | None |
| 13 | **Radius Mappings** | `radius.none`, `radius.md` |
| 14 | **Border Mappings** | None |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | None (instantaneous) |
| 17 | **Interactive State Mappings** | **Default**: Static layout flow geometry (`0` interactive visual state overrides) |
| 18 | **Variant-Specific Mappings** | None (single visual form) |
| 19 | **Size-Specific Mappings** | Fixed / content-intrinsic (no `size` prop) |
| 20 | **Light Theme Mappings** | N/A (transparent layout container) |
| 21 | **Dark Theme Mappings** | N/A (transparent layout container) |
| 22 | **Web-Specific Mappings** | CSS Flexbox / CSS Grid inside `@layer evra` using `var(--evra-space-*)` gap/padding tokens |
| 23 | **React Native-Specific Mappings** | React Native Yoga `<View>` flex/gap properties consuming numeric `space.*` dp tokens |
| 24 | **Accessibility Dependencies** | `WCAG 1.4.10 Reflow`, `WCAG 1.3.2 Meaningful Sequence` |
| 25 | **Contrast Requirements** | N/A (inherits parent background and child text contrast) |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/01-foundation/EVRA-COMP-005-aspect-ratio.md) (`EVRA-DOC-399`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | None |
| 28 | **Mapping Validation Status** | `VALIDATED_LAYOUT_ONLY` |

## <a id="evra-comp-006"></a>`EVRA-COMP-006` — `Typography`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-006` |
| 2 | **Component Name** | `Typography` |
| 3 | **Domain** | `01-foundation` |
| 4 | **Category** | `CAT-002` — Typography |
| 5 | **Architecture Classification (`ADR-003`)** | `STYLED_ONLY` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 11`)** | `body.lg`, `body.md`, `body.sm`, `caption`, `color.text.brand`, `color.text.inverse`, `color.text.muted`, `color.text.primary`, `color.text.secondary`, `label.md`, `label.sm` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | `color.text.primary`, `color.text.secondary`, `color.text.muted`, `color.text.brand`, `color.text.inverse` |
| 10 | **Typography Token Mappings** | `body.lg`, `body.md`, `body.sm`, `label.md`, `label.sm`, `caption` |
| 11 | **Spacing Token Mappings** | None |
| 12 | **Sizing Token Mappings** | None |
| 13 | **Radius Mappings** | None |
| 14 | **Border Mappings** | None |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | None (instantaneous) |
| 17 | **Interactive State Mappings** | **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | body-lg, body-md, body-sm, caption, label, overline |
| 19 | **Size-Specific Mappings** | Parent/content sized |
| 20 | **Light Theme Mappings** | `color.text.primary` -> #0F172B; `color.text.secondary` -> #45556C; `color.text.muted` -> #62748E; `color.text.brand` -> #7008E7 |
| 21 | **Dark Theme Mappings** | `color.text.primary` -> #F8FAFC; `color.text.secondary` -> #CAD5E2; `color.text.muted` -> #90A1B9; `color.text.brand` -> #C4B4FF |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-009`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Normal text `>= 4.5:1` (`SC 1.4.3`); on Light `surface.subtle`, bind `color.text.secondary` (`6.92:1`) or `primary` (`16.28:1`), never `text.muted` (`4.35:1`) |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/01-foundation/EVRA-COMP-006-typography.md) (`EVRA-DOC-400`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | None |
| 28 | **Mapping Validation Status** | `VALIDATED` |

## <a id="evra-comp-007"></a>`EVRA-COMP-007` — `Heading`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-007` |
| 2 | **Component Name** | `Heading` |
| 3 | **Domain** | `01-foundation` |
| 4 | **Category** | `CAT-002` — Typography |
| 5 | **Architecture Classification (`ADR-003`)** | `STYLED_ONLY` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 11`)** | `color.text.brand`, `color.text.inverse`, `color.text.muted`, `color.text.primary`, `color.text.secondary`, `display.lg`, `display.md`, `heading.lg`, `heading.md`, `heading.sm`, `heading.xl` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | `color.text.primary`, `color.text.secondary`, `color.text.muted`, `color.text.brand`, `color.text.inverse` |
| 10 | **Typography Token Mappings** | `display.lg`, `display.md`, `heading.xl`, `heading.lg`, `heading.md`, `heading.sm` |
| 11 | **Spacing Token Mappings** | None |
| 12 | **Sizing Token Mappings** | None |
| 13 | **Radius Mappings** | None |
| 14 | **Border Mappings** | None |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | None (instantaneous) |
| 17 | **Interactive State Mappings** | **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | Context/prop driven (`EVRA-COMP` Sec. 16.4) |
| 19 | **Size-Specific Mappings** | `display` (`48px`), `2xl` (`40px`), `xl` (`32px`), `lg` (`28px`), `md` (`24px`), `sm` (`20px`) |
| 20 | **Light Theme Mappings** | `color.text.primary` -> #0F172B; `color.text.secondary` -> #45556C; `color.text.muted` -> #62748E; `color.text.brand` -> #7008E7 |
| 21 | **Dark Theme Mappings** | `color.text.primary` -> #F8FAFC; `color.text.secondary` -> #CAD5E2; `color.text.muted` -> #90A1B9; `color.text.brand` -> #C4B4FF |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-009`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Normal text `>= 4.5:1` (`SC 1.4.3`); on Light `surface.subtle`, bind `color.text.secondary` (`6.92:1`) or `primary` (`16.28:1`), never `text.muted` (`4.35:1`) |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/01-foundation/EVRA-COMP-007-heading.md) (`EVRA-DOC-401`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | None |
| 28 | **Mapping Validation Status** | `VALIDATED` |

## <a id="evra-comp-008"></a>`EVRA-COMP-008` — `InlineCode`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-008` |
| 2 | **Component Name** | `InlineCode` |
| 3 | **Domain** | `01-foundation` |
| 4 | **Category** | `CAT-002` — Typography |
| 5 | **Architecture Classification (`ADR-003`)** | `STYLED_ONLY` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 10`)** | `border.width.default`, `code`, `color.border.subtle`, `color.surface.subtle`, `color.text.brand`, `color.text.primary`, `radius.sm`, `radius.xs`, `space.0_5`, `space.1` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | `color.text.primary`, `color.text.brand`, `color.surface.subtle`, `color.border.subtle` |
| 10 | **Typography Token Mappings** | `code` |
| 11 | **Spacing Token Mappings** | `space.0_5`, `space.1` |
| 12 | **Sizing Token Mappings** | None |
| 13 | **Radius Mappings** | `radius.xs`, `radius.sm` |
| 14 | **Border Mappings** | `border.width.default` |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | None (instantaneous) |
| 17 | **Interactive State Mappings** | **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | `subtle`, `outline`, `plain` |
| 19 | **Size-Specific Mappings** | Parent/content sized |
| 20 | **Light Theme Mappings** | `color.text.primary` -> #0F172B; `color.text.brand` -> #7008E7; `color.surface.subtle` -> #F1F5F9; `color.border.subtle` -> #E2E8F0 |
| 21 | **Dark Theme Mappings** | `color.text.primary` -> #F8FAFC; `color.text.brand` -> #C4B4FF; `color.surface.subtle` -> #1D293D; `color.border.subtle` -> #314158 |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-009`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Normal text `>= 4.5:1` (`SC 1.4.3`); on Light `surface.subtle`, bind `color.text.secondary` (`6.92:1`) or `primary` (`16.28:1`), never `text.muted` (`4.35:1`) |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/01-foundation/EVRA-COMP-008-inline-code.md) (`EVRA-DOC-402`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | `space.0_5` fractional key alignment with `EVRA-DOC-050` noted (`EVRA-DOC-589` Sec. 5) |
| 28 | **Mapping Validation Status** | `VALIDATED_WITH_CARRIED_SCALE_NOTES` |

## <a id="evra-comp-009"></a>`EVRA-COMP-009` — `Blockquote`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-009` |
| 2 | **Component Name** | `Blockquote` |
| 3 | **Domain** | `01-foundation` |
| 4 | **Category** | `CAT-002` — Typography |
| 5 | **Architecture Classification (`ADR-003`)** | `STYLED_ONLY` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 11`)** | `body.lg`, `body.md`, `border.width.strong`, `caption`, `color.border.brand`, `color.surface.subtle`, `color.text.primary`, `color.text.secondary`, `radius.sm`, `space.3`, `space.4` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | `color.text.primary`, `color.text.secondary`, `color.surface.subtle`, `color.border.brand` |
| 10 | **Typography Token Mappings** | `body.lg`, `body.md`, `caption` |
| 11 | **Spacing Token Mappings** | `space.3`, `space.4` |
| 12 | **Sizing Token Mappings** | None |
| 13 | **Radius Mappings** | `radius.sm` |
| 14 | **Border Mappings** | `border.width.strong` |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | None (instantaneous) |
| 17 | **Interactive State Mappings** | **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | Context/prop driven (`EVRA-COMP` Sec. 16.4) |
| 19 | **Size-Specific Mappings** | Parent/content sized |
| 20 | **Light Theme Mappings** | `color.text.primary` -> #0F172B; `color.text.secondary` -> #45556C; `color.surface.subtle` -> #F1F5F9; `color.border.brand` -> #7F22FE |
| 21 | **Dark Theme Mappings** | `color.text.primary` -> #F8FAFC; `color.text.secondary` -> #CAD5E2; `color.surface.subtle` -> #1D293D; `color.border.brand` -> #A684FF |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-009`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Normal text `>= 4.5:1` (`SC 1.4.3`); on Light `surface.subtle`, bind `color.text.secondary` (`6.92:1`) or `primary` (`16.28:1`), never `text.muted` (`4.35:1`) |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/01-foundation/EVRA-COMP-009-blockquote.md) (`EVRA-DOC-403`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | None |
| 28 | **Mapping Validation Status** | `VALIDATED` |

## <a id="evra-comp-010"></a>`EVRA-COMP-010` — `HighlightText`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-010` |
| 2 | **Component Name** | `HighlightText` |
| 3 | **Domain** | `01-foundation` |
| 4 | **Category** | `CAT-002` — Typography |
| 5 | **Architecture Classification (`ADR-003`)** | `STYLED_ONLY` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 5`)** | `body.md`, `color.selection.background`, `color.selection.foreground`, `radius.xs`, `space.0_5` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | `color.selection.background`, `color.selection.foreground` |
| 10 | **Typography Token Mappings** | `body.md` |
| 11 | **Spacing Token Mappings** | `space.0_5` |
| 12 | **Sizing Token Mappings** | None |
| 13 | **Radius Mappings** | `radius.xs` |
| 14 | **Border Mappings** | None |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | None (instantaneous) |
| 17 | **Interactive State Mappings** | **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | Context/prop driven (`EVRA-COMP` Sec. 16.4) |
| 19 | **Size-Specific Mappings** | Parent/content sized |
| 20 | **Light Theme Mappings** | `color.selection.background` -> #F5F3FF; `color.selection.foreground` -> #4D179A |
| 21 | **Dark Theme Mappings** | `color.selection.background` -> #2F0D68; `color.selection.foreground` -> #DDD6FF |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-009`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Normal text `>= 4.5:1` (`SC 1.4.3`); on Light `surface.subtle`, bind `color.text.secondary` (`6.92:1`) or `primary` (`16.28:1`), never `text.muted` (`4.35:1`) |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/01-foundation/EVRA-COMP-010-highlight-text.md) (`EVRA-DOC-404`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | `space.0_5` fractional key alignment with `EVRA-DOC-050` noted (`EVRA-DOC-589` Sec. 5) |
| 28 | **Mapping Validation Status** | `VALIDATED_WITH_CARRIED_SCALE_NOTES` |

## <a id="evra-comp-011"></a>`EVRA-COMP-011` — `Button`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-011` |
| 2 | **Component Name** | `Button` |
| 3 | **Domain** | `01-foundation` |
| 4 | **Category** | `CAT-003` — Buttons |
| 5 | **Architecture Classification (`ADR-003`)** | `STYLED_WITH_BASIC_BEHAVIOR` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 39`)** | `border.width.default`, `color.action.primary.background`, `color.action.primary.backgroundHover`, `color.action.primary.backgroundPressed`, `color.action.primary.border`, `color.action.primary.foreground`, `color.action.secondary.background`, `color.action.secondary.backgroundHover`, `color.action.secondary.backgroundPressed`, `color.action.secondary.border`, `color.action.secondary.foreground`, `color.action.subtle.background`, `color.action.subtle.backgroundHover`, `color.action.subtle.backgroundPressed`, `color.action.subtle.foreground`, `color.focus.ring`, `color.focus.ringOffset`, `color.status.danger.backgroundHover`, `color.status.danger.backgroundPressed`, `color.status.danger.backgroundSolid`, `color.status.danger.foregroundSolid`, `color.surface.disabled`, `color.text.disabled`, `control.height.lg`, `control.height.md`, `control.height.sm`, `focusRingOffset`, `focusRingWidth`, `icon.size.md`, `icon.size.sm`, `label.md`, `label.sm`, `motion.duration.fast`, `motion.easing.standard`, `opacity.disabled`, `radius.md`, `space.2`, `space.3`, `space.4` |
| 8 | **Layer 3 Component Token Definitions** | `button.background` (`--evra-button-background` -> `color.action.primary.background`); `button.backgroundHover` (`--evra-button-backgroun\1-\2over` -> `color.action.primary.backgroundHover`); `button.backgroundPressed` (`--evra-button-backgroun\1-\2ressed` -> `color.action.primary.backgroundPressed`); `button.foreground` (`--evra-button-foreground` -> `color.action.primary.foreground`); `button.border` (`--evra-button-border` -> `color.action.secondary.border`); `button.backgroundDisabled` (`--evra-button-backgroun\1-\2isabled` -> `color.surface.disabled`) |
| 9 | **Color Token Mappings** | `color.action.primary.background`, `color.action.primary.backgroundHover`, `color.action.primary.backgroundPressed`, `color.action.primary.foreground`, `color.action.primary.border`, `color.action.secondary.background`, `color.action.secondary.backgroundHover`, `color.action.secondary.backgroundPressed`, `color.action.secondary.foreground`, `color.action.secondary.border`, `color.action.subtle.background`, `color.action.subtle.backgroundHover`, `color.action.subtle.backgroundPressed`, `color.action.subtle.foreground`, `color.status.danger.backgroundSolid`, `color.status.danger.backgroundHover`, `color.status.danger.backgroundPressed`, `color.status.danger.foregroundSolid`, `color.surface.disabled`, `color.text.disabled`, `color.focus.ring`, `color.focus.ringOffset` |
| 10 | **Typography Token Mappings** | `label.md`, `label.sm` |
| 11 | **Spacing Token Mappings** | `space.2`, `space.3`, `space.4` |
| 12 | **Sizing Token Mappings** | `control.height.sm`, `control.height.md`, `control.height.lg`, `icon.size.sm`, `icon.size.md`, `focusRingWidth`, `focusRingOffset` |
| 13 | **Radius Mappings** | `radius.md` |
| 14 | **Border Mappings** | `border.width.default` |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | `motion.duration.fast`, `motion.easing.standard`, `opacity.disabled` |
| 17 | **Interactive State Mappings** | **Disabled**: `color.surface.disabled` + `color.text.disabled` + `color.border.disabled` + `opacity.disabled` (WCAG 1.4.3 inactive UI exemption); **Loading**: Preserves container tint/dimensions + renders foreground-matched `Spinner` (`motion.duration.slow`, `0ms` under reduced motion); **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | solid, outline, soft, ghost |
| 19 | **Size-Specific Mappings** | `sm` (`32px`), `md` (`40px`), `lg` (`48px`); RN `sm` adds `hitSlop` to reach `44pt`/`48dp` |
| 20 | **Light Theme Mappings** | `color.action.primary.background` -> #7F22FE; `color.action.primary.backgroundHover` -> #7008E7; `color.action.primary.backgroundPressed` -> #5D0EC0; `color.action.primary.foreground` -> #FFFFFF |
| 21 | **Dark Theme Mappings** | `color.action.primary.background` -> #A684FF; `color.action.primary.backgroundHover` -> #C4B4FF; `color.action.primary.backgroundPressed` -> #8E51FF; `color.action.primary.foreground` -> #020618 |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-005`, `A11Y-009`, `A11Y-010`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Label `>= 4.5:1` (`5.89:1`+ Light / `4.58:1`+ Dark); Secondary border `4.76:1` Light / `3.74:1` Dark; `:focus-visible` `>= 5.13:1` |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/01-foundation/EVRA-COMP-011-button.md) (`EVRA-DOC-405`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | Exact scalar floats for `opacity.disabled` (`~0.50`) and `opacity.scrim` (`0.50` L / `0.70` D) require schema emission constant lock in M05.9 |
| 28 | **Mapping Validation Status** | `VALIDATED_WITH_CARRIED_SCALE_NOTES` |

## <a id="evra-comp-012"></a>`EVRA-COMP-012` — `IconButton`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-012` |
| 2 | **Component Name** | `IconButton` |
| 3 | **Domain** | `01-foundation` |
| 4 | **Category** | `CAT-003` — Buttons |
| 5 | **Architecture Classification (`ADR-003`)** | `STYLED_WITH_BASIC_BEHAVIOR` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 39`)** | `border.width.default`, `color.action.primary.background`, `color.action.primary.backgroundHover`, `color.action.primary.backgroundPressed`, `color.action.primary.border`, `color.action.primary.foreground`, `color.action.secondary.background`, `color.action.secondary.backgroundHover`, `color.action.secondary.backgroundPressed`, `color.action.secondary.border`, `color.action.secondary.foreground`, `color.action.subtle.background`, `color.action.subtle.backgroundHover`, `color.action.subtle.backgroundPressed`, `color.action.subtle.foreground`, `color.focus.ring`, `color.focus.ringOffset`, `color.status.danger.backgroundHover`, `color.status.danger.backgroundPressed`, `color.status.danger.backgroundSolid`, `color.status.danger.foregroundSolid`, `color.surface.disabled`, `color.text.disabled`, `control.height.lg`, `control.height.md`, `control.height.sm`, `focusRingOffset`, `focusRingWidth`, `icon.size.md`, `icon.size.sm`, `label.md`, `label.sm`, `motion.duration.fast`, `motion.easing.standard`, `opacity.disabled`, `radius.md`, `space.2`, `space.3`, `space.4` |
| 8 | **Layer 3 Component Token Definitions** | `iconButton.background` (`--evra-icon-button-background` -> `color.action.primary.background`); `iconButton.focusRing` (`--evra-icon-button-focu\1-\2ing` -> `color.focus.ring`) |
| 9 | **Color Token Mappings** | `color.action.primary.background`, `color.action.primary.backgroundHover`, `color.action.primary.backgroundPressed`, `color.action.primary.foreground`, `color.action.primary.border`, `color.action.secondary.background`, `color.action.secondary.backgroundHover`, `color.action.secondary.backgroundPressed`, `color.action.secondary.foreground`, `color.action.secondary.border`, `color.action.subtle.background`, `color.action.subtle.backgroundHover`, `color.action.subtle.backgroundPressed`, `color.action.subtle.foreground`, `color.status.danger.backgroundSolid`, `color.status.danger.backgroundHover`, `color.status.danger.backgroundPressed`, `color.status.danger.foregroundSolid`, `color.surface.disabled`, `color.text.disabled`, `color.focus.ring`, `color.focus.ringOffset` |
| 10 | **Typography Token Mappings** | `label.md`, `label.sm` |
| 11 | **Spacing Token Mappings** | `space.2`, `space.3`, `space.4` |
| 12 | **Sizing Token Mappings** | `control.height.sm`, `control.height.md`, `control.height.lg`, `icon.size.sm`, `icon.size.md`, `focusRingWidth`, `focusRingOffset` |
| 13 | **Radius Mappings** | `radius.md` |
| 14 | **Border Mappings** | `border.width.default` |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | `motion.duration.fast`, `motion.easing.standard`, `opacity.disabled` |
| 17 | **Interactive State Mappings** | **Disabled**: `color.surface.disabled` + `color.text.disabled` + `color.border.disabled` + `opacity.disabled` (WCAG 1.4.3 inactive UI exemption); **Loading**: Preserves container tint/dimensions + renders foreground-matched `Spinner` (`motion.duration.slow`, `0ms` under reduced motion); **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | solid, outline, soft, ghost |
| 19 | **Size-Specific Mappings** | `sm` (`32px`), `md` (`40px`), `lg` (`48px`); RN `sm` adds `hitSlop` to reach `44pt`/`48dp` |
| 20 | **Light Theme Mappings** | `color.action.primary.background` -> #7F22FE; `color.action.primary.backgroundHover` -> #7008E7; `color.action.primary.backgroundPressed` -> #5D0EC0; `color.action.primary.foreground` -> #FFFFFF |
| 21 | **Dark Theme Mappings** | `color.action.primary.background` -> #A684FF; `color.action.primary.backgroundHover` -> #C4B4FF; `color.action.primary.backgroundPressed` -> #8E51FF; `color.action.primary.foreground` -> #020618 |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-005`, `A11Y-009`, `A11Y-010`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Label `>= 4.5:1` (`5.89:1`+ Light / `4.58:1`+ Dark); Secondary border `4.76:1` Light / `3.74:1` Dark; `:focus-visible` `>= 5.13:1` |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/01-foundation/EVRA-COMP-012-icon-button.md) (`EVRA-DOC-406`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | Exact scalar floats for `opacity.disabled` (`~0.50`) and `opacity.scrim` (`0.50` L / `0.70` D) require schema emission constant lock in M05.9 |
| 28 | **Mapping Validation Status** | `VALIDATED_WITH_CARRIED_SCALE_NOTES` |

## <a id="evra-comp-013"></a>`EVRA-COMP-013` — `ToggleButton`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-013` |
| 2 | **Component Name** | `ToggleButton` |
| 3 | **Domain** | `01-foundation` |
| 4 | **Category** | `CAT-003` — Buttons |
| 5 | **Architecture Classification (`ADR-003`)** | `STYLED_WITH_BASIC_BEHAVIOR` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 44`)** | `border.width.default`, `color.action.primary.background`, `color.action.primary.backgroundHover`, `color.action.primary.backgroundPressed`, `color.action.primary.border`, `color.action.primary.foreground`, `color.action.secondary.background`, `color.action.secondary.backgroundHover`, `color.action.secondary.backgroundPressed`, `color.action.secondary.border`, `color.action.secondary.foreground`, `color.action.subtle.background`, `color.action.subtle.backgroundHover`, `color.action.subtle.backgroundPressed`, `color.action.subtle.foreground`, `color.focus.ring`, `color.focus.ringOffset`, `color.selection.background`, `color.selection.backgroundStrong`, `color.selection.border`, `color.selection.foreground`, `color.selection.foregroundStrong`, `color.status.danger.backgroundHover`, `color.status.danger.backgroundPressed`, `color.status.danger.backgroundSolid`, `color.status.danger.foregroundSolid`, `color.surface.disabled`, `color.text.disabled`, `control.height.lg`, `control.height.md`, `control.height.sm`, `focusRingOffset`, `focusRingWidth`, `icon.size.md`, `icon.size.sm`, `label.md`, `label.sm`, `motion.duration.fast`, `motion.easing.standard`, `opacity.disabled`, `radius.md`, `space.2`, `space.3`, `space.4` |
| 8 | **Layer 3 Component Token Definitions** | `toggleButton.selectedBackground` (`--evra-toggle-button-selecte\1-\2ackground` -> `color.selection.background`); `toggleButton.selectedForeground` (`--evra-toggle-button-selecte\1-\2oreground` -> `color.selection.foreground`) |
| 9 | **Color Token Mappings** | `color.action.primary.background`, `color.action.primary.backgroundHover`, `color.action.primary.backgroundPressed`, `color.action.primary.foreground`, `color.action.primary.border`, `color.action.secondary.background`, `color.action.secondary.backgroundHover`, `color.action.secondary.backgroundPressed`, `color.action.secondary.foreground`, `color.action.secondary.border`, `color.action.subtle.background`, `color.action.subtle.backgroundHover`, `color.action.subtle.backgroundPressed`, `color.action.subtle.foreground`, `color.status.danger.backgroundSolid`, `color.status.danger.backgroundHover`, `color.status.danger.backgroundPressed`, `color.status.danger.foregroundSolid`, `color.surface.disabled`, `color.text.disabled`, `color.focus.ring`, `color.focus.ringOffset`, `color.selection.background`, `color.selection.foreground`, `color.selection.backgroundStrong`, `color.selection.foregroundStrong`, `color.selection.border` |
| 10 | **Typography Token Mappings** | `label.md`, `label.sm` |
| 11 | **Spacing Token Mappings** | `space.2`, `space.3`, `space.4` |
| 12 | **Sizing Token Mappings** | `control.height.sm`, `control.height.md`, `control.height.lg`, `icon.size.sm`, `icon.size.md`, `focusRingWidth`, `focusRingOffset` |
| 13 | **Radius Mappings** | `radius.md` |
| 14 | **Border Mappings** | `border.width.default` |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | `motion.duration.fast`, `motion.easing.standard`, `opacity.disabled` |
| 17 | **Interactive State Mappings** | **Disabled**: `color.surface.disabled` + `color.text.disabled` + `color.border.disabled` + `opacity.disabled` (WCAG 1.4.3 inactive UI exemption); **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | outline, soft, ghost |
| 19 | **Size-Specific Mappings** | `sm` (`32px`), `md` (`40px`), `lg` (`48px`); RN `sm` adds `hitSlop` to reach `44pt`/`48dp` |
| 20 | **Light Theme Mappings** | `color.action.primary.background` -> #7F22FE; `color.action.primary.backgroundHover` -> #7008E7; `color.action.primary.backgroundPressed` -> #5D0EC0; `color.action.primary.foreground` -> #FFFFFF |
| 21 | **Dark Theme Mappings** | `color.action.primary.background` -> #A684FF; `color.action.primary.backgroundHover` -> #C4B4FF; `color.action.primary.backgroundPressed` -> #8E51FF; `color.action.primary.foreground` -> #020618 |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-005`, `A11Y-009`, `A11Y-010`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Label `>= 4.5:1` (`5.89:1`+ Light / `4.58:1`+ Dark); Secondary border `4.76:1` Light / `3.74:1` Dark; `:focus-visible` `>= 5.13:1` |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/01-foundation/EVRA-COMP-013-toggle-button.md) (`EVRA-DOC-407`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | Exact scalar floats for `opacity.disabled` (`~0.50`) and `opacity.scrim` (`0.50` L / `0.70` D) require schema emission constant lock in M05.9 |
| 28 | **Mapping Validation Status** | `VALIDATED_WITH_CARRIED_SCALE_NOTES` |

## <a id="evra-comp-014"></a>`EVRA-COMP-014` — `ButtonGroup`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-014` |
| 2 | **Component Name** | `ButtonGroup` |
| 3 | **Domain** | `01-foundation` |
| 4 | **Category** | `CAT-003` — Buttons |
| 5 | **Architecture Classification (`ADR-003`)** | `STYLED_WITH_BASIC_BEHAVIOR` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 39`)** | `border.width.default`, `color.action.primary.background`, `color.action.primary.backgroundHover`, `color.action.primary.backgroundPressed`, `color.action.primary.border`, `color.action.primary.foreground`, `color.action.secondary.background`, `color.action.secondary.backgroundHover`, `color.action.secondary.backgroundPressed`, `color.action.secondary.border`, `color.action.secondary.foreground`, `color.action.subtle.background`, `color.action.subtle.backgroundHover`, `color.action.subtle.backgroundPressed`, `color.action.subtle.foreground`, `color.focus.ring`, `color.focus.ringOffset`, `color.status.danger.backgroundHover`, `color.status.danger.backgroundPressed`, `color.status.danger.backgroundSolid`, `color.status.danger.foregroundSolid`, `color.surface.disabled`, `color.text.disabled`, `control.height.lg`, `control.height.md`, `control.height.sm`, `focusRingOffset`, `focusRingWidth`, `icon.size.md`, `icon.size.sm`, `label.md`, `label.sm`, `motion.duration.fast`, `motion.easing.standard`, `opacity.disabled`, `radius.md`, `space.2`, `space.3`, `space.4` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | `color.action.primary.background`, `color.action.primary.backgroundHover`, `color.action.primary.backgroundPressed`, `color.action.primary.foreground`, `color.action.primary.border`, `color.action.secondary.background`, `color.action.secondary.backgroundHover`, `color.action.secondary.backgroundPressed`, `color.action.secondary.foreground`, `color.action.secondary.border`, `color.action.subtle.background`, `color.action.subtle.backgroundHover`, `color.action.subtle.backgroundPressed`, `color.action.subtle.foreground`, `color.status.danger.backgroundSolid`, `color.status.danger.backgroundHover`, `color.status.danger.backgroundPressed`, `color.status.danger.foregroundSolid`, `color.surface.disabled`, `color.text.disabled`, `color.focus.ring`, `color.focus.ringOffset` |
| 10 | **Typography Token Mappings** | `label.md`, `label.sm` |
| 11 | **Spacing Token Mappings** | `space.2`, `space.3`, `space.4` |
| 12 | **Sizing Token Mappings** | `control.height.sm`, `control.height.md`, `control.height.lg`, `icon.size.sm`, `icon.size.md`, `focusRingWidth`, `focusRingOffset` |
| 13 | **Radius Mappings** | `radius.md` |
| 14 | **Border Mappings** | `border.width.default` |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | `motion.duration.fast`, `motion.easing.standard`, `opacity.disabled` |
| 17 | **Interactive State Mappings** | **Disabled**: `color.surface.disabled` + `color.text.disabled` + `color.border.disabled` + `opacity.disabled` (WCAG 1.4.3 inactive UI exemption); **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | solid, outline, soft |
| 19 | **Size-Specific Mappings** | `sm` (`32px`), `md` (`40px`), `lg` (`48px`); RN `sm` adds `hitSlop` to reach `44pt`/`48dp` |
| 20 | **Light Theme Mappings** | `color.action.primary.background` -> #7F22FE; `color.action.primary.backgroundHover` -> #7008E7; `color.action.primary.backgroundPressed` -> #5D0EC0; `color.action.primary.foreground` -> #FFFFFF |
| 21 | **Dark Theme Mappings** | `color.action.primary.background` -> #A684FF; `color.action.primary.backgroundHover` -> #C4B4FF; `color.action.primary.backgroundPressed` -> #8E51FF; `color.action.primary.foreground` -> #020618 |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-005`, `A11Y-009`, `A11Y-010`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Label `>= 4.5:1` (`5.89:1`+ Light / `4.58:1`+ Dark); Secondary border `4.76:1` Light / `3.74:1` Dark; `:focus-visible` `>= 5.13:1` |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/01-foundation/EVRA-COMP-014-button-group.md) (`EVRA-DOC-408`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | Exact scalar floats for `opacity.disabled` (`~0.50`) and `opacity.scrim` (`0.50` L / `0.70` D) require schema emission constant lock in M05.9 |
| 28 | **Mapping Validation Status** | `VALIDATED_WITH_CARRIED_SCALE_NOTES` |

## <a id="evra-comp-015"></a>`EVRA-COMP-015` — `SplitButton`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-015` |
| 2 | **Component Name** | `SplitButton` |
| 3 | **Domain** | `01-foundation` |
| 4 | **Category** | `CAT-003` — Buttons |
| 5 | **Architecture Classification (`ADR-003`)** | `STYLED_WITH_BASIC_BEHAVIOR` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 44`)** | `border.width.default`, `color.action.primary.background`, `color.action.primary.backgroundHover`, `color.action.primary.backgroundPressed`, `color.action.primary.border`, `color.action.primary.foreground`, `color.action.secondary.background`, `color.action.secondary.backgroundHover`, `color.action.secondary.backgroundPressed`, `color.action.secondary.border`, `color.action.secondary.foreground`, `color.action.subtle.background`, `color.action.subtle.backgroundHover`, `color.action.subtle.backgroundPressed`, `color.action.subtle.foreground`, `color.border.subtle`, `color.focus.ring`, `color.focus.ringOffset`, `color.status.danger.backgroundHover`, `color.status.danger.backgroundPressed`, `color.status.danger.backgroundSolid`, `color.status.danger.foregroundSolid`, `color.surface.disabled`, `color.surface.overlay`, `color.text.disabled`, `color.text.primary`, `control.height.lg`, `control.height.md`, `control.height.sm`, `elevation.3`, `focusRingOffset`, `focusRingWidth`, `icon.size.md`, `icon.size.sm`, `label.md`, `label.sm`, `motion.duration.fast`, `motion.easing.standard`, `opacity.disabled`, `radius.md`, `space.2`, `space.3`, `space.4`, `zIndex.dropdown` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | `color.action.primary.background`, `color.action.primary.backgroundHover`, `color.action.primary.backgroundPressed`, `color.action.primary.foreground`, `color.action.primary.border`, `color.action.secondary.background`, `color.action.secondary.backgroundHover`, `color.action.secondary.backgroundPressed`, `color.action.secondary.foreground`, `color.action.secondary.border`, `color.action.subtle.background`, `color.action.subtle.backgroundHover`, `color.action.subtle.backgroundPressed`, `color.action.subtle.foreground`, `color.status.danger.backgroundSolid`, `color.status.danger.backgroundHover`, `color.status.danger.backgroundPressed`, `color.status.danger.foregroundSolid`, `color.surface.disabled`, `color.text.disabled`, `color.focus.ring`, `color.focus.ringOffset`, `color.surface.overlay`, `color.border.subtle`, `color.text.primary` |
| 10 | **Typography Token Mappings** | `label.md`, `label.sm` |
| 11 | **Spacing Token Mappings** | `space.2`, `space.3`, `space.4` |
| 12 | **Sizing Token Mappings** | `control.height.sm`, `control.height.md`, `control.height.lg`, `icon.size.sm`, `icon.size.md`, `focusRingWidth`, `focusRingOffset` |
| 13 | **Radius Mappings** | `radius.md` |
| 14 | **Border Mappings** | `border.width.default` |
| 15 | **Elevation & Z-Index Mappings** | `elevation.3`, `zIndex.dropdown` |
| 16 | **Motion Token Mappings** | `motion.duration.fast`, `motion.easing.standard`, `opacity.disabled` |
| 17 | **Interactive State Mappings** | **Disabled**: `color.surface.disabled` + `color.text.disabled` + `color.border.disabled` + `opacity.disabled` (WCAG 1.4.3 inactive UI exemption); **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | solid, outline, soft |
| 19 | **Size-Specific Mappings** | `sm` (`32px`), `md` (`40px`), `lg` (`48px`); RN `sm` adds `hitSlop` to reach `44pt`/`48dp` |
| 20 | **Light Theme Mappings** | `color.action.primary.background` -> #7F22FE; `color.action.primary.backgroundHover` -> #7008E7; `color.action.primary.backgroundPressed` -> #5D0EC0; `color.action.primary.foreground` -> #FFFFFF |
| 21 | **Dark Theme Mappings** | `color.action.primary.background` -> #A684FF; `color.action.primary.backgroundHover` -> #C4B4FF; `color.action.primary.backgroundPressed` -> #8E51FF; `color.action.primary.foreground` -> #020618 |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-005`, `A11Y-009`, `A11Y-010`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Label `>= 4.5:1` (`5.89:1`+ Light / `4.58:1`+ Dark); Secondary border `4.76:1` Light / `3.74:1` Dark; `:focus-visible` `>= 5.13:1` |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/01-foundation/EVRA-COMP-015-split-button.md) (`EVRA-DOC-409`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | Exact scalar floats for `opacity.disabled` (`~0.50`) and `opacity.scrim` (`0.50` L / `0.70` D) require schema emission constant lock in M05.9 |
| 28 | **Mapping Validation Status** | `VALIDATED_WITH_CARRIED_SCALE_NOTES` |

## <a id="evra-comp-016"></a>`EVRA-COMP-016` — `Icon`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-016` |
| 2 | **Component Name** | `Icon` |
| 3 | **Domain** | `01-foundation` |
| 4 | **Category** | `CAT-004` — Icons |
| 5 | **Architecture Classification (`ADR-003`)** | `STYLED_ONLY` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 12`)** | `color.status.danger.icon`, `color.status.info.icon`, `color.status.success.icon`, `color.status.warning.icon`, `color.text.brand`, `color.text.primary`, `color.text.secondary`, `icon.size.lg`, `icon.size.md`, `icon.size.sm`, `icon.size.xl`, `icon.size.xs` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | `color.text.primary`, `color.text.secondary`, `color.text.brand`, `color.status.success.icon`, `color.status.warning.icon`, `color.status.danger.icon`, `color.status.info.icon` |
| 10 | **Typography Token Mappings** | None (`0` rendered text styles owned directly) |
| 11 | **Spacing Token Mappings** | None |
| 12 | **Sizing Token Mappings** | `icon.size.xs`, `icon.size.sm`, `icon.size.md`, `icon.size.lg`, `icon.size.xl` |
| 13 | **Radius Mappings** | None |
| 14 | **Border Mappings** | None |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | None (instantaneous) |
| 17 | **Interactive State Mappings** | **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | Context/prop driven (`EVRA-COMP` Sec. 16.4) |
| 19 | **Size-Specific Mappings** | `xs=12px`, `sm=16px`, `md=20px`, `lg=24px`, `xl=32px` (`DES-PROP-002`) |
| 20 | **Light Theme Mappings** | `color.text.primary` -> #0F172B; `color.text.secondary` -> #45556C; `color.text.brand` -> #7008E7; `color.status.success.icon` -> #008236 |
| 21 | **Dark Theme Mappings** | `color.text.primary` -> #F8FAFC; `color.text.secondary` -> #CAD5E2; `color.text.brand` -> #C4B4FF; `color.status.success.icon` -> #05DF72 |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-009`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | `>= 3.0:1` non-text contrast for informative icons (`SC 1.4.11`); decorative icons exempt (`aria-hidden='true'`) |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/01-foundation/EVRA-COMP-016-icon.md) (`EVRA-DOC-410`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | None |
| 28 | **Mapping Validation Status** | `VALIDATED` |

## <a id="evra-comp-017"></a>`EVRA-COMP-017` — `Divider`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-017` |
| 2 | **Component Name** | `Divider` |
| 3 | **Domain** | `01-foundation` |
| 4 | **Category** | `CAT-005` — Dividers & Separators |
| 5 | **Architecture Classification (`ADR-003`)** | `STYLED_ONLY` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 6`)** | `border.width.default`, `border.width.hairline`, `color.border.strong`, `color.border.subtle`, `space.2`, `space.4` |
| 8 | **Layer 3 Component Token Definitions** | `divider.color` (`--evra-divider-color` -> `color.border.subtle`) |
| 9 | **Color Token Mappings** | `color.border.subtle`, `color.border.strong` |
| 10 | **Typography Token Mappings** | None (`0` rendered text styles owned directly) |
| 11 | **Spacing Token Mappings** | `space.2`, `space.4` |
| 12 | **Sizing Token Mappings** | None |
| 13 | **Radius Mappings** | None |
| 14 | **Border Mappings** | `border.width.hairline`, `border.width.default` |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | None (instantaneous) |
| 17 | **Interactive State Mappings** | **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | `solid`, `dashed` (`orientation`: `horizontal`, `vertical`) |
| 19 | **Size-Specific Mappings** | Parent/content sized |
| 20 | **Light Theme Mappings** | `color.border.subtle` -> #E2E8F0; `color.border.strong` -> #314158 |
| 21 | **Dark Theme Mappings** | `color.border.subtle` -> #314158; `color.border.strong` -> #90A1B9 |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-009`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | `EXEMPT_DECORATIVE` hairline separator (`1.23:1` Light / `1.72:1` Dark); use `border.strong` when separating active control groups |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/01-foundation/EVRA-COMP-017-divider.md) (`EVRA-DOC-411`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | None |
| 28 | **Mapping Validation Status** | `VALIDATED` |

## <a id="evra-comp-018"></a>`EVRA-COMP-018` — `Surface`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-018` |
| 2 | **Component Name** | `Surface` |
| 3 | **Domain** | `01-foundation` |
| 4 | **Category** | `CAT-006` — Surfaces & Elevation |
| 5 | **Architecture Classification (`ADR-003`)** | `STYLED_ONLY` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 21`)** | `border.width.default`, `border.width.hairline`, `color.border.subtle`, `color.surface.canvas`, `color.surface.default`, `color.surface.inverse`, `color.surface.overlay`, `color.surface.raised`, `color.surface.subtle`, `elevation.0`, `elevation.1`, `elevation.2`, `elevation.3`, `radius.lg`, `radius.md`, `radius.none`, `radius.sm`, `space.3`, `space.4`, `space.6`, `zIndex.base` |
| 8 | **Layer 3 Component Token Definitions** | `surface.background` (`--evra-surface-background` -> `color.surface.default`); `surface.borderColor` (`--evra-surface-borde\1-\2olor` -> `color.border.subtle`) |
| 9 | **Color Token Mappings** | `color.surface.canvas`, `color.surface.default`, `color.surface.subtle`, `color.surface.raised`, `color.surface.overlay`, `color.surface.inverse`, `color.border.subtle` |
| 10 | **Typography Token Mappings** | None (`0` rendered text styles owned directly) |
| 11 | **Spacing Token Mappings** | `space.3`, `space.4`, `space.6` |
| 12 | **Sizing Token Mappings** | None |
| 13 | **Radius Mappings** | `radius.none`, `radius.sm`, `radius.md`, `radius.lg` |
| 14 | **Border Mappings** | `border.width.hairline`, `border.width.default` |
| 15 | **Elevation & Z-Index Mappings** | `elevation.0`, `elevation.1`, `elevation.2`, `elevation.3`, `zIndex.base` |
| 16 | **Motion Token Mappings** | None (instantaneous) |
| 17 | **Interactive State Mappings** | **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | Elevation/surface tiers (`canvas`, `default`, `subtle`, `raised`, `overlay`, `inverse`) |
| 19 | **Size-Specific Mappings** | Parent/content sized |
| 20 | **Light Theme Mappings** | `color.surface.canvas` -> #F8FAFC; `color.surface.default` -> #FFFFFF; `color.surface.subtle` -> #F1F5F9; `color.surface.raised` -> #FFFFFF |
| 21 | **Dark Theme Mappings** | `color.surface.canvas` -> #020618; `color.surface.default` -> #0F172B; `color.surface.subtle` -> #1D293D; `color.surface.raised` -> #1D293D |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-009`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Text `>= 4.5:1` (`SC 1.4.3`); interactive boundaries & focus rings `>= 3.0:1` (`SC 1.4.11` / `SC 2.4.11`); disabled exempt |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/01-foundation/EVRA-COMP-018-surface.md) (`EVRA-DOC-412`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | None |
| 28 | **Mapping Validation Status** | `VALIDATED` |

