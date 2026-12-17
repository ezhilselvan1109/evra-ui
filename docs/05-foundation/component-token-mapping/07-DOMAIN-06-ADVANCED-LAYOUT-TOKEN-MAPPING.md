# M05.6 Token Mapping — Domain 06 — Advanced Layout (13 Components)

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-605` |
| **Title** | M05.6 Token Mapping — Domain 06 — Advanced Layout (13 Components) |
| **Version** | `1.0.1` |
| **Status** | `APPROVED` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Design Systems Architect & Token Mapping Lead |
| **Reviewer** | `Ezhil` *(Maintainer Review Gate; authoritative approvals via `EVRA-DOC-597`)* |
| **Purpose** | Document complete 28-field Layer 1/2/3 token mappings, state behaviors, Light/Dark resolutions, Web/Native adaptations, and accessibility traceability for all 13 components in `06-advanced-layout`. |
| **Scope** | EVRA-COMP-102 through EVRA-COMP-114 (`06-advanced-layout`). |
| **Related Documents** | [00-COMPONENT-TOKEN-MAPPING-GOVERNANCE.md](./00-COMPONENT-TOKEN-MAPPING-GOVERNANCE.md), [01-MASTER-155-COMPONENT-TOKEN-MAPPING-MATRIX.md](./01-MASTER-155-COMPONENT-TOKEN-MAPPING-MATRIX.md) |

## Change History

| Version | Date | Author | Summary of Change | Approval Status |
|---|---|---|---|---|
| `1.0.0` | `2026-12-17` | Principal Design Systems Architect | Authored M05.6 component token mapping deliverable atop `EVRA-DOC-597` (`db12c9f`). | `IN_REVIEW` |
| `1.0.1` | `2026-12-17` | Documentation Governance Engineer *(Maintainer Authority: Ezhil)* | Promoted `IN_REVIEW` -> `APPROVED` under `DEC-P5-M058-001` (`ACCEPT_M05_8_CLOSURE`, [`EVRA-DOC-625`](../16-PHASE-05-MAINTAINER-FINAL-DECISION-RECORD.md)); technical content, carried scalar notes, technical risks, and `NOT_TESTED` runtime gates preserved. | `APPROVED` |

---
## <a id="evra-comp-102"></a>`EVRA-COMP-102` — `AppShell`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-102` |
| 2 | **Component Name** | `AppShell` |
| 3 | **Domain** | `06-advanced-layout` |
| 4 | **Category** | `CAT-030` — Application Shells |
| 5 | **Architecture Classification (`ADR-003`)** | `HEADLESS_AND_STYLED` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 14`)** | `border.width.default`, `border.width.hairline`, `breakpoint.lg`, `breakpoint.md`, `color.border.default`, `color.border.subtle`, `color.surface.canvas`, `color.surface.default`, `color.surface.raised`, `elevation.1`, `space.2`, `space.3`, `space.4`, `zIndex.sticky` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | `color.surface.canvas`, `color.surface.default`, `color.surface.raised`, `color.border.subtle`, `color.border.default` |
| 10 | **Typography Token Mappings** | None (`0` rendered text styles owned directly) |
| 11 | **Spacing Token Mappings** | `space.2`, `space.3`, `space.4`, `breakpoint.md`, `breakpoint.lg` |
| 12 | **Sizing Token Mappings** | None |
| 13 | **Radius Mappings** | None |
| 14 | **Border Mappings** | `border.width.hairline`, `border.width.default` |
| 15 | **Elevation & Z-Index Mappings** | `elevation.1`, `zIndex.sticky` |
| 16 | **Motion Token Mappings** | None (instantaneous) |
| 17 | **Interactive State Mappings** | **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | Context/prop driven (`EVRA-COMP` Sec. 16.4) |
| 19 | **Size-Specific Mappings** | Parent/content sized |
| 20 | **Light Theme Mappings** | `color.surface.canvas` -> #F8FAFC; `color.surface.default` -> #FFFFFF; `color.surface.raised` -> #FFFFFF; `color.border.subtle` -> #E2E8F0 |
| 21 | **Dark Theme Mappings** | `color.surface.canvas` -> #020618; `color.surface.default` -> #0F172B; `color.surface.raised` -> #1D293D; `color.border.subtle` -> #314158 |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-009`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Text `>= 4.5:1` (`SC 1.4.3`); interactive boundaries & focus rings `>= 3.0:1` (`SC 1.4.11` / `SC 2.4.11`); disabled exempt |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/06-advanced-layout/EVRA-COMP-102-app-shell.md) (`EVRA-DOC-496`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | None |
| 28 | **Mapping Validation Status** | `VALIDATED` |

## <a id="evra-comp-103"></a>`EVRA-COMP-103` — `Grid`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-103` |
| 2 | **Component Name** | `Grid` |
| 3 | **Domain** | `06-advanced-layout` |
| 4 | **Category** | `CAT-031` — Grid Systems |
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
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/06-advanced-layout/EVRA-COMP-103-grid.md) (`EVRA-DOC-497`, `v0.3.0`; subcomponents: `None` *(no frozen M2.2.5 standalone entry in `EVRA-DOC-370`)* — internal declarative sub-parts: `Grid.Item` (`GridItem`)) |
| 27 | **Unresolved Issues** | None |
| 28 | **Mapping Validation Status** | `VALIDATED_LAYOUT_ONLY` |

## <a id="evra-comp-104"></a>`EVRA-COMP-104` — `MasonryGrid`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-104` |
| 2 | **Component Name** | `MasonryGrid` |
| 3 | **Domain** | `06-advanced-layout` |
| 4 | **Category** | `CAT-031` — Grid Systems |
| 5 | **Architecture Classification (`ADR-003`)** | `STYLED_WITH_BASIC_BEHAVIOR` |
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
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/06-advanced-layout/EVRA-COMP-104-masonry-grid.md) (`EVRA-DOC-498`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | None |
| 28 | **Mapping Validation Status** | `VALIDATED_LAYOUT_ONLY` |

## <a id="evra-comp-105"></a>`EVRA-COMP-105` — `SplitPane`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-105` |
| 2 | **Component Name** | `SplitPane` |
| 3 | **Domain** | `06-advanced-layout` |
| 4 | **Category** | `CAT-032` — Split & Resizable Panes |
| 5 | **Architecture Classification (`ADR-003`)** | `HEADLESS_AND_STYLED` |
| 6 | **Platform Coverage (`DOC-151`)** | `WEB_PRIMARY_NATIVE_ADAPTED` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 16`)** | `border.width.default`, `border.width.hairline`, `breakpoint.lg`, `breakpoint.md`, `color.border.brand`, `color.border.default`, `color.border.strong`, `color.border.subtle`, `color.focus.ring`, `color.surface.canvas`, `color.surface.default`, `color.surface.raised`, `motion.duration.fast`, `space.2`, `space.3`, `space.4` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | `color.surface.canvas`, `color.surface.default`, `color.surface.raised`, `color.border.subtle`, `color.border.default`, `color.border.strong`, `color.border.brand`, `color.focus.ring` |
| 10 | **Typography Token Mappings** | None (`0` rendered text styles owned directly) |
| 11 | **Spacing Token Mappings** | `space.2`, `space.3`, `space.4`, `breakpoint.md`, `breakpoint.lg` |
| 12 | **Sizing Token Mappings** | None |
| 13 | **Radius Mappings** | None |
| 14 | **Border Mappings** | `border.width.hairline`, `border.width.default` |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | `motion.duration.fast` |
| 17 | **Interactive State Mappings** | **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | Context/prop driven (`EVRA-COMP` Sec. 16.4) |
| 19 | **Size-Specific Mappings** | Parent/content sized |
| 20 | **Light Theme Mappings** | `color.surface.canvas` -> #F8FAFC; `color.surface.default` -> #FFFFFF; `color.surface.raised` -> #FFFFFF; `color.border.subtle` -> #E2E8F0 |
| 21 | **Dark Theme Mappings** | `color.surface.canvas` -> #020618; `color.surface.default` -> #0F172B; `color.surface.raised` -> #1D293D; `color.border.subtle` -> #314158 |
| 22 | **Web-Specific Mappings** | Web-primary CSS Modules (`@layer evra`, CSS custom properties, `@media(hover:hover)`) |
| 23 | **React Native-Specific Mappings** | Mobile-adapted RN `StyleSheet.create` + `ThemeSchema` typed objects; strips Web hover/table-hover/scrollbars; adapts touch `hitSlop` & compact viewport layout |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-005`, `A11Y-009`, `A11Y-010`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Text `>= 4.5:1` (`SC 1.4.3`); interactive boundaries & focus rings `>= 3.0:1` (`SC 1.4.11` / `SC 2.4.11`); disabled exempt |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/06-advanced-layout/EVRA-COMP-105-split-pane.md) (`EVRA-DOC-499`, `v0.3.0`; subcomponents: `None` *(no frozen M2.2.5 standalone entry in `EVRA-DOC-370`)* — internal declarative sub-parts: `SplitPane.Pane` (`SplitPanePane`), `SplitPane.Resizer` (`SplitPaneResizer`)) |
| 27 | **Unresolved Issues** | None |
| 28 | **Mapping Validation Status** | `VALIDATED` |

## <a id="evra-comp-106"></a>`EVRA-COMP-106` — `Drawer`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-106` |
| 2 | **Component Name** | `Drawer` |
| 3 | **Domain** | `06-advanced-layout` |
| 4 | **Category** | `CAT-033` — Drawers & Bottom Sheets |
| 5 | **Architecture Classification (`ADR-003`)** | `HEADLESS_AND_STYLED` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 32`)** | `body.md`, `border.width.default`, `border.width.strong`, `bottomSheet.detents`, `bottomSheet.spring.gentle`, `bottomSheet.spring.snappy`, `bottomSheet.spring.standard`, `color.border.strong`, `color.border.subtle`, `color.focus.ring`, `color.overlay.scrimBase`, `color.surface.overlay`, `color.text.primary`, `color.text.secondary`, `drawer.width.lg`, `drawer.width.md`, `drawer.width.sm`, `elevation.4`, `focusRingWidth`, `heading.sm`, `label.md`, `motion.duration.normal`, `motion.duration.slow`, `motion.easing.decelerate`, `opacity.scrim`, `radius.none`, `radius.xl`, `space.3`, `space.4`, `space.6`, `zIndex.modal`, `zIndex.overlay` |
| 8 | **Layer 3 Component Token Definitions** | `drawer.background` (`--evra-drawer-background` -> `color.surface.overlay`); `drawer.handle` (`--evra-drawer-handle` -> `color.border.strong`) |
| 9 | **Color Token Mappings** | `color.surface.overlay`, `color.overlay.scrimBase`, `color.text.primary`, `color.text.secondary`, `color.border.subtle`, `color.border.strong`, `color.focus.ring` |
| 10 | **Typography Token Mappings** | `heading.sm`, `body.md`, `label.md` |
| 11 | **Spacing Token Mappings** | `space.3`, `space.4`, `space.6` |
| 12 | **Sizing Token Mappings** | `drawer.width.sm`, `drawer.width.md`, `drawer.width.lg`, `bottomSheet.detents`, `focusRingWidth` |
| 13 | **Radius Mappings** | `radius.xl`, `radius.none` |
| 14 | **Border Mappings** | `border.width.default`, `border.width.strong` |
| 15 | **Elevation & Z-Index Mappings** | `elevation.4`, `zIndex.modal`, `zIndex.overlay` |
| 16 | **Motion Token Mappings** | `motion.duration.normal`, `motion.duration.slow`, `motion.easing.decelerate`, `bottomSheet.spring.gentle`, `bottomSheet.spring.standard`, `bottomSheet.spring.snappy`, `opacity.scrim` |
| 17 | **Interactive State Mappings** | **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | Context/prop driven (`EVRA-COMP` Sec. 16.4) |
| 19 | **Size-Specific Mappings** | sm, md, lg, full |
| 20 | **Light Theme Mappings** | `color.surface.overlay` -> #FFFFFF; `color.overlay.scrimBase` -> #020618; `color.text.primary` -> #0F172B; `color.text.secondary` -> #45556C |
| 21 | **Dark Theme Mappings** | `color.surface.overlay` -> #1D293D; `color.overlay.scrimBase` -> #000000; `color.text.primary` -> #F8FAFC; `color.text.secondary` -> #CAD5E2 |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-005`, `A11Y-009`, `A11Y-010`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Text `>= 4.5:1` (`SC 1.4.3`); interactive boundaries & focus rings `>= 3.0:1` (`SC 1.4.11` / `SC 2.4.11`); disabled exempt |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/06-advanced-layout/EVRA-COMP-106-drawer.md) (`EVRA-DOC-500`, `v0.3.0`; subcomponents: `None` *(no frozen M2.2.5 standalone entry in `EVRA-DOC-370`)* — internal declarative sub-parts: `Drawer.Trigger` (`DrawerTrigger`), `Drawer.Content` (`DrawerContent`), `Drawer.Header` (`DrawerHeader`), `Drawer.Body` (`DrawerBody`), `Drawer.Footer` (`DrawerFooter`)) |
| 27 | **Unresolved Issues** | Exact scalar floats for `opacity.disabled` (`~0.50`) and `opacity.scrim` (`0.50` L / `0.70` D) require schema emission constant lock in M05.9 |
| 28 | **Mapping Validation Status** | `VALIDATED_WITH_CARRIED_SCALE_NOTES` |

## <a id="evra-comp-107"></a>`EVRA-COMP-107` — `BottomSheet`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-107` |
| 2 | **Component Name** | `BottomSheet` |
| 3 | **Domain** | `06-advanced-layout` |
| 4 | **Category** | `CAT-033` — Drawers & Bottom Sheets |
| 5 | **Architecture Classification (`ADR-003`)** | `HEADLESS_AND_STYLED` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 32`)** | `body.md`, `border.width.default`, `border.width.strong`, `bottomSheet.detents`, `bottomSheet.spring.gentle`, `bottomSheet.spring.snappy`, `bottomSheet.spring.standard`, `color.border.strong`, `color.border.subtle`, `color.focus.ring`, `color.overlay.scrimBase`, `color.surface.overlay`, `color.text.primary`, `color.text.secondary`, `drawer.width.lg`, `drawer.width.md`, `drawer.width.sm`, `elevation.4`, `focusRingWidth`, `heading.sm`, `label.md`, `motion.duration.normal`, `motion.duration.slow`, `motion.easing.decelerate`, `opacity.scrim`, `radius.none`, `radius.xl`, `space.3`, `space.4`, `space.6`, `zIndex.modal`, `zIndex.overlay` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | `color.surface.overlay`, `color.overlay.scrimBase`, `color.text.primary`, `color.text.secondary`, `color.border.subtle`, `color.border.strong`, `color.focus.ring` |
| 10 | **Typography Token Mappings** | `heading.sm`, `body.md`, `label.md` |
| 11 | **Spacing Token Mappings** | `space.3`, `space.4`, `space.6` |
| 12 | **Sizing Token Mappings** | `drawer.width.sm`, `drawer.width.md`, `drawer.width.lg`, `bottomSheet.detents`, `focusRingWidth` |
| 13 | **Radius Mappings** | `radius.xl`, `radius.none` |
| 14 | **Border Mappings** | `border.width.default`, `border.width.strong` |
| 15 | **Elevation & Z-Index Mappings** | `elevation.4`, `zIndex.modal`, `zIndex.overlay` |
| 16 | **Motion Token Mappings** | `motion.duration.normal`, `motion.duration.slow`, `motion.easing.decelerate`, `bottomSheet.spring.gentle`, `bottomSheet.spring.standard`, `bottomSheet.spring.snappy`, `opacity.scrim` |
| 17 | **Interactive State Mappings** | **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | Context/prop driven (`EVRA-COMP` Sec. 16.4) |
| 19 | **Size-Specific Mappings** | Parent/content sized |
| 20 | **Light Theme Mappings** | `color.surface.overlay` -> #FFFFFF; `color.overlay.scrimBase` -> #020618; `color.text.primary` -> #0F172B; `color.text.secondary` -> #45556C |
| 21 | **Dark Theme Mappings** | `color.surface.overlay` -> #1D293D; `color.overlay.scrimBase` -> #000000; `color.text.primary` -> #F8FAFC; `color.text.secondary` -> #CAD5E2 |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-005`, `A11Y-009`, `A11Y-010`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Text `>= 4.5:1` (`SC 1.4.3`); interactive boundaries & focus rings `>= 3.0:1` (`SC 1.4.11` / `SC 2.4.11`); disabled exempt |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/06-advanced-layout/EVRA-COMP-107-bottom-sheet.md) (`EVRA-DOC-501`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | Confirm exact spring numeric stiffness/damping values after RN animation engine selection (`EVRA-DOC-590` Sec. 4); Exact scalar floats for `opacity.disabled` (`~0.50`) and `opacity.scrim` (`0.50` L / `0.70` D) require schema emission constant lock in M05.9 |
| 28 | **Mapping Validation Status** | `VALIDATED_WITH_CARRIED_SCALE_NOTES` |

## <a id="evra-comp-108"></a>`EVRA-COMP-108` — `ActionSheet`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-108` |
| 2 | **Component Name** | `ActionSheet` |
| 3 | **Domain** | `06-advanced-layout` |
| 4 | **Category** | `CAT-033` — Drawers & Bottom Sheets |
| 5 | **Architecture Classification (`ADR-003`)** | `HEADLESS_AND_STYLED` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 34`)** | `body.md`, `border.width.default`, `border.width.strong`, `bottomSheet.detents`, `bottomSheet.spring.gentle`, `bottomSheet.spring.snappy`, `bottomSheet.spring.standard`, `color.action.secondary.backgroundHover`, `color.border.strong`, `color.border.subtle`, `color.focus.ring`, `color.overlay.scrimBase`, `color.status.danger.foreground`, `color.surface.overlay`, `color.text.primary`, `color.text.secondary`, `drawer.width.lg`, `drawer.width.md`, `drawer.width.sm`, `elevation.4`, `focusRingWidth`, `heading.sm`, `label.md`, `motion.duration.normal`, `motion.duration.slow`, `motion.easing.decelerate`, `opacity.scrim`, `radius.none`, `radius.xl`, `space.3`, `space.4`, `space.6`, `zIndex.modal`, `zIndex.overlay` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | `color.surface.overlay`, `color.overlay.scrimBase`, `color.text.primary`, `color.text.secondary`, `color.border.subtle`, `color.border.strong`, `color.focus.ring`, `color.status.danger.foreground`, `color.action.secondary.backgroundHover` |
| 10 | **Typography Token Mappings** | `heading.sm`, `body.md`, `label.md` |
| 11 | **Spacing Token Mappings** | `space.3`, `space.4`, `space.6` |
| 12 | **Sizing Token Mappings** | `drawer.width.sm`, `drawer.width.md`, `drawer.width.lg`, `bottomSheet.detents`, `focusRingWidth` |
| 13 | **Radius Mappings** | `radius.xl`, `radius.none` |
| 14 | **Border Mappings** | `border.width.default`, `border.width.strong` |
| 15 | **Elevation & Z-Index Mappings** | `elevation.4`, `zIndex.modal`, `zIndex.overlay` |
| 16 | **Motion Token Mappings** | `motion.duration.normal`, `motion.duration.slow`, `motion.easing.decelerate`, `bottomSheet.spring.gentle`, `bottomSheet.spring.standard`, `bottomSheet.spring.snappy`, `opacity.scrim` |
| 17 | **Interactive State Mappings** | **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | Context/prop driven (`EVRA-COMP` Sec. 16.4) |
| 19 | **Size-Specific Mappings** | Parent/content sized |
| 20 | **Light Theme Mappings** | `color.surface.overlay` -> #FFFFFF; `color.overlay.scrimBase` -> #020618; `color.text.primary` -> #0F172B; `color.text.secondary` -> #45556C |
| 21 | **Dark Theme Mappings** | `color.surface.overlay` -> #1D293D; `color.overlay.scrimBase` -> #000000; `color.text.primary` -> #F8FAFC; `color.text.secondary` -> #CAD5E2 |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-005`, `A11Y-009`, `A11Y-010`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Text `>= 4.5:1` (`SC 1.4.3`); interactive boundaries & focus rings `>= 3.0:1` (`SC 1.4.11` / `SC 2.4.11`); disabled exempt |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/06-advanced-layout/EVRA-COMP-108-action-sheet.md) (`EVRA-DOC-502`, `v0.3.0`; subcomponents: `None` *(no frozen M2.2.5 standalone entry in `EVRA-DOC-370`)* — internal declarative sub-parts: `ActionSheet.Item` (`ActionSheetItem`)) |
| 27 | **Unresolved Issues** | Exact scalar floats for `opacity.disabled` (`~0.50`) and `opacity.scrim` (`0.50` L / `0.70` D) require schema emission constant lock in M05.9 |
| 28 | **Mapping Validation Status** | `VALIDATED_WITH_CARRIED_SCALE_NOTES` |

## <a id="evra-comp-109"></a>`EVRA-COMP-109` — `ScrollArea`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-109` |
| 2 | **Component Name** | `ScrollArea` |
| 3 | **Domain** | `06-advanced-layout` |
| 4 | **Category** | `CAT-034` — Scroll Areas & Virtualization |
| 5 | **Architecture Classification (`ADR-003`)** | `HEADLESS_AND_STYLED` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 16`)** | `border.width.default`, `border.width.hairline`, `breakpoint.lg`, `breakpoint.md`, `color.border.default`, `color.border.strong`, `color.border.subtle`, `color.surface.canvas`, `color.surface.default`, `color.surface.raised`, `color.surface.subtle`, `motion.duration.fast`, `radius.full`, `space.2`, `space.3`, `space.4` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | `color.surface.canvas`, `color.surface.default`, `color.surface.raised`, `color.border.subtle`, `color.border.default`, `color.border.strong`, `color.surface.subtle` |
| 10 | **Typography Token Mappings** | None (`0` rendered text styles owned directly) |
| 11 | **Spacing Token Mappings** | `space.2`, `space.3`, `space.4`, `breakpoint.md`, `breakpoint.lg` |
| 12 | **Sizing Token Mappings** | None |
| 13 | **Radius Mappings** | `radius.full` |
| 14 | **Border Mappings** | `border.width.hairline`, `border.width.default` |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | `motion.duration.fast` |
| 17 | **Interactive State Mappings** | **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | Context/prop driven (`EVRA-COMP` Sec. 16.4) |
| 19 | **Size-Specific Mappings** | Parent/content sized |
| 20 | **Light Theme Mappings** | `color.surface.canvas` -> #F8FAFC; `color.surface.default` -> #FFFFFF; `color.surface.raised` -> #FFFFFF; `color.border.subtle` -> #E2E8F0 |
| 21 | **Dark Theme Mappings** | `color.surface.canvas` -> #020618; `color.surface.default` -> #0F172B; `color.surface.raised` -> #1D293D; `color.border.subtle` -> #314158 |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-009`, `A11Y-010`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Text `>= 4.5:1` (`SC 1.4.3`); interactive boundaries & focus rings `>= 3.0:1` (`SC 1.4.11` / `SC 2.4.11`); disabled exempt |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/06-advanced-layout/EVRA-COMP-109-scroll-area.md) (`EVRA-DOC-503`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | None |
| 28 | **Mapping Validation Status** | `VALIDATED` |

## <a id="evra-comp-110"></a>`EVRA-COMP-110` — `VirtualList`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-110` |
| 2 | **Component Name** | `VirtualList` |
| 3 | **Domain** | `06-advanced-layout` |
| 4 | **Category** | `CAT-034` — Scroll Areas & Virtualization |
| 5 | **Architecture Classification (`ADR-003`)** | `HEADLESS_AND_STYLED` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 12`)** | `border.width.default`, `border.width.hairline`, `breakpoint.lg`, `breakpoint.md`, `color.border.default`, `color.border.subtle`, `color.surface.canvas`, `color.surface.default`, `color.surface.raised`, `space.2`, `space.3`, `space.4` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | `color.surface.canvas`, `color.surface.default`, `color.surface.raised`, `color.border.subtle`, `color.border.default` |
| 10 | **Typography Token Mappings** | None (`0` rendered text styles owned directly) |
| 11 | **Spacing Token Mappings** | `space.2`, `space.3`, `space.4`, `breakpoint.md`, `breakpoint.lg` |
| 12 | **Sizing Token Mappings** | None |
| 13 | **Radius Mappings** | None |
| 14 | **Border Mappings** | `border.width.hairline`, `border.width.default` |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | None (instantaneous) |
| 17 | **Interactive State Mappings** | **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | Context/prop driven (`EVRA-COMP` Sec. 16.4) |
| 19 | **Size-Specific Mappings** | Parent/content sized |
| 20 | **Light Theme Mappings** | `color.surface.canvas` -> #F8FAFC; `color.surface.default` -> #FFFFFF; `color.surface.raised` -> #FFFFFF; `color.border.subtle` -> #E2E8F0 |
| 21 | **Dark Theme Mappings** | `color.surface.canvas` -> #020618; `color.surface.default` -> #0F172B; `color.surface.raised` -> #1D293D; `color.border.subtle` -> #314158 |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-009`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Text `>= 4.5:1` (`SC 1.4.3`); interactive boundaries & focus rings `>= 3.0:1` (`SC 1.4.11` / `SC 2.4.11`); disabled exempt |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/06-advanced-layout/EVRA-COMP-110-virtual-list.md) (`EVRA-DOC-504`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | None |
| 28 | **Mapping Validation Status** | `VALIDATED` |

## <a id="evra-comp-111"></a>`EVRA-COMP-111` — `StickyHeaderSection`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-111` |
| 2 | **Component Name** | `StickyHeaderSection` |
| 3 | **Domain** | `06-advanced-layout` |
| 4 | **Category** | `CAT-034` — Scroll Areas & Virtualization |
| 5 | **Architecture Classification (`ADR-003`)** | `STYLED_WITH_BASIC_BEHAVIOR` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 14`)** | `border.width.default`, `border.width.hairline`, `breakpoint.lg`, `breakpoint.md`, `color.border.default`, `color.border.subtle`, `color.surface.canvas`, `color.surface.default`, `color.surface.raised`, `elevation.1`, `space.2`, `space.3`, `space.4`, `zIndex.sticky` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | `color.surface.canvas`, `color.surface.default`, `color.surface.raised`, `color.border.subtle`, `color.border.default` |
| 10 | **Typography Token Mappings** | None (`0` rendered text styles owned directly) |
| 11 | **Spacing Token Mappings** | `space.2`, `space.3`, `space.4`, `breakpoint.md`, `breakpoint.lg` |
| 12 | **Sizing Token Mappings** | None |
| 13 | **Radius Mappings** | None |
| 14 | **Border Mappings** | `border.width.hairline`, `border.width.default` |
| 15 | **Elevation & Z-Index Mappings** | `elevation.1`, `zIndex.sticky` |
| 16 | **Motion Token Mappings** | None (instantaneous) |
| 17 | **Interactive State Mappings** | **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | Context/prop driven (`EVRA-COMP` Sec. 16.4) |
| 19 | **Size-Specific Mappings** | Parent/content sized |
| 20 | **Light Theme Mappings** | `color.surface.canvas` -> #F8FAFC; `color.surface.default` -> #FFFFFF; `color.surface.raised` -> #FFFFFF; `color.border.subtle` -> #E2E8F0 |
| 21 | **Dark Theme Mappings** | `color.surface.canvas` -> #020618; `color.surface.default` -> #0F172B; `color.surface.raised` -> #1D293D; `color.border.subtle` -> #314158 |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-009`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Text `>= 4.5:1` (`SC 1.4.3`); interactive boundaries & focus rings `>= 3.0:1` (`SC 1.4.11` / `SC 2.4.11`); disabled exempt |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/06-advanced-layout/EVRA-COMP-111-sticky-header-section.md) (`EVRA-DOC-505`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | None |
| 28 | **Mapping Validation Status** | `VALIDATED` |

## <a id="evra-comp-112"></a>`EVRA-COMP-112` — `Container`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-112` |
| 2 | **Component Name** | `Container` |
| 3 | **Domain** | `06-advanced-layout` |
| 4 | **Category** | `CAT-035` — Responsive & Adaptive Containers |
| 5 | **Architecture Classification (`ADR-003`)** | `STYLED_ONLY` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 10`)** | `breakpoint.2xl`, `breakpoint.lg`, `breakpoint.md`, `breakpoint.sm`, `breakpoint.xl`, `space.10`, `space.12`, `space.4`, `space.6`, `space.8` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | None (`0` painted colors) |
| 10 | **Typography Token Mappings** | None (`0` rendered text styles owned directly) |
| 11 | **Spacing Token Mappings** | `space.4`, `space.6`, `space.8`, `space.10`, `space.12`, `breakpoint.sm`, `breakpoint.md`, `breakpoint.lg`, `breakpoint.xl`, `breakpoint.2xl` |
| 12 | **Sizing Token Mappings** | None |
| 13 | **Radius Mappings** | None |
| 14 | **Border Mappings** | None |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | None (instantaneous) |
| 17 | **Interactive State Mappings** | **Default**: Static layout flow geometry (`0` interactive visual state overrides) |
| 18 | **Variant-Specific Mappings** | None (single visual form) |
| 19 | **Size-Specific Mappings** | Max-width bounds aligned to `breakpoint.sm`–`2xl` with `space.4`–`space.12` horizontal gutter |
| 20 | **Light Theme Mappings** | N/A (transparent layout container) |
| 21 | **Dark Theme Mappings** | N/A (transparent layout container) |
| 22 | **Web-Specific Mappings** | CSS Flexbox / CSS Grid inside `@layer evra` using `var(--evra-space-*)` gap/padding tokens |
| 23 | **React Native-Specific Mappings** | React Native Yoga `<View>` flex/gap properties consuming numeric `space.*` dp tokens |
| 24 | **Accessibility Dependencies** | `WCAG 1.4.10 Reflow`, `WCAG 1.3.2 Meaningful Sequence` |
| 25 | **Contrast Requirements** | N/A (inherits parent background and child text contrast) |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/06-advanced-layout/EVRA-COMP-112-container.md) (`EVRA-DOC-506`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | Confirm `breakpoint.2xl` inclusion in `@evra-ui/tokens` schema |
| 28 | **Mapping Validation Status** | `VALIDATED_LAYOUT_ONLY` |

## <a id="evra-comp-113"></a>`EVRA-COMP-113` — `SafeAreaContainer`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-113` |
| 2 | **Component Name** | `SafeAreaContainer` |
| 3 | **Domain** | `06-advanced-layout` |
| 4 | **Category** | `CAT-035` — Responsive & Adaptive Containers |
| 5 | **Architecture Classification (`ADR-003`)** | `STYLED_ONLY` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 12`)** | `border.width.default`, `border.width.hairline`, `breakpoint.lg`, `breakpoint.md`, `color.border.default`, `color.border.subtle`, `color.surface.canvas`, `color.surface.default`, `color.surface.raised`, `space.2`, `space.3`, `space.4` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | `color.surface.canvas`, `color.surface.default`, `color.surface.raised`, `color.border.subtle`, `color.border.default` |
| 10 | **Typography Token Mappings** | None (`0` rendered text styles owned directly) |
| 11 | **Spacing Token Mappings** | `space.2`, `space.3`, `space.4`, `breakpoint.md`, `breakpoint.lg` |
| 12 | **Sizing Token Mappings** | None |
| 13 | **Radius Mappings** | None |
| 14 | **Border Mappings** | `border.width.hairline`, `border.width.default` |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | None (instantaneous) |
| 17 | **Interactive State Mappings** | **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | Context/prop driven (`EVRA-COMP` Sec. 16.4) |
| 19 | **Size-Specific Mappings** | Parent/content sized |
| 20 | **Light Theme Mappings** | `color.surface.canvas` -> #F8FAFC; `color.surface.default` -> #FFFFFF; `color.surface.raised` -> #FFFFFF; `color.border.subtle` -> #E2E8F0 |
| 21 | **Dark Theme Mappings** | `color.surface.canvas` -> #020618; `color.surface.default` -> #0F172B; `color.surface.raised` -> #1D293D; `color.border.subtle` -> #314158 |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-009`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Text `>= 4.5:1` (`SC 1.4.3`); interactive boundaries & focus rings `>= 3.0:1` (`SC 1.4.11` / `SC 2.4.11`); disabled exempt |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/06-advanced-layout/EVRA-COMP-113-safe-area-container.md) (`EVRA-DOC-507`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | None |
| 28 | **Mapping Validation Status** | `VALIDATED` |

## <a id="evra-comp-114"></a>`EVRA-COMP-114` — `MasterDetailLayout`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-114` |
| 2 | **Component Name** | `MasterDetailLayout` |
| 3 | **Domain** | `06-advanced-layout` |
| 4 | **Category** | `CAT-035` — Responsive & Adaptive Containers |
| 5 | **Architecture Classification (`ADR-003`)** | `HEADLESS_AND_STYLED` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 12`)** | `border.width.default`, `border.width.hairline`, `breakpoint.lg`, `breakpoint.md`, `color.border.default`, `color.border.subtle`, `color.surface.canvas`, `color.surface.default`, `color.surface.raised`, `space.2`, `space.3`, `space.4` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | `color.surface.canvas`, `color.surface.default`, `color.surface.raised`, `color.border.subtle`, `color.border.default` |
| 10 | **Typography Token Mappings** | None (`0` rendered text styles owned directly) |
| 11 | **Spacing Token Mappings** | `space.2`, `space.3`, `space.4`, `breakpoint.md`, `breakpoint.lg` |
| 12 | **Sizing Token Mappings** | None |
| 13 | **Radius Mappings** | None |
| 14 | **Border Mappings** | `border.width.hairline`, `border.width.default` |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | None (instantaneous) |
| 17 | **Interactive State Mappings** | **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | Context/prop driven (`EVRA-COMP` Sec. 16.4) |
| 19 | **Size-Specific Mappings** | Parent/content sized |
| 20 | **Light Theme Mappings** | `color.surface.canvas` -> #F8FAFC; `color.surface.default` -> #FFFFFF; `color.surface.raised` -> #FFFFFF; `color.border.subtle` -> #E2E8F0 |
| 21 | **Dark Theme Mappings** | `color.surface.canvas` -> #020618; `color.surface.default` -> #0F172B; `color.surface.raised` -> #1D293D; `color.border.subtle` -> #314158 |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-009`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Text `>= 4.5:1` (`SC 1.4.3`); interactive boundaries & focus rings `>= 3.0:1` (`SC 1.4.11` / `SC 2.4.11`); disabled exempt |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/06-advanced-layout/EVRA-COMP-114-master-detail-layout.md) (`EVRA-DOC-508`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | None |
| 28 | **Mapping Validation Status** | `VALIDATED` |

