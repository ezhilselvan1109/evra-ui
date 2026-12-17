# M05.6 Token Mapping — Domain 08 — Infrastructure (23 Components)

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-607` |
| **Title** | M05.6 Token Mapping — Domain 08 — Infrastructure (23 Components) |
| **Version** | `1.0.1` |
| **Status** | `APPROVED` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Design Systems Architect & Token Mapping Lead |
| **Reviewer** | `Ezhil` *(Maintainer Review Gate; authoritative approvals via `EVRA-DOC-597`)* |
| **Purpose** | Document complete 28-field Layer 1/2/3 token mappings, state behaviors, Light/Dark resolutions, Web/Native adaptations, and accessibility traceability for all 23 components in `08-infrastructure`. |
| **Scope** | EVRA-COMP-133 through EVRA-COMP-155 (`08-infrastructure`). |
| **Related Documents** | [00-COMPONENT-TOKEN-MAPPING-GOVERNANCE.md](./00-COMPONENT-TOKEN-MAPPING-GOVERNANCE.md), [01-MASTER-155-COMPONENT-TOKEN-MAPPING-MATRIX.md](./01-MASTER-155-COMPONENT-TOKEN-MAPPING-MATRIX.md) |

## Change History

| Version | Date | Author | Summary of Change | Approval Status |
|---|---|---|---|---|
| `1.0.0` | `2026-12-17` | Principal Design Systems Architect | Authored M05.6 component token mapping deliverable atop `EVRA-DOC-597` (`db12c9f`). | `IN_REVIEW` |
| `1.0.1` | `2026-12-17` | Documentation Governance Engineer *(Maintainer Authority: Ezhil)* | Promoted `IN_REVIEW` -> `APPROVED` under `DEC-P5-M058-001` (`ACCEPT_M05_8_CLOSURE`, [`EVRA-DOC-625`](../16-PHASE-05-MAINTAINER-FINAL-DECISION-RECORD.md)); technical content, carried scalar notes, technical risks, and `NOT_TESTED` runtime gates preserved. | `APPROVED` |

---
## <a id="evra-comp-133"></a>`EVRA-COMP-133` — `ThemeProvider`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-133` |
| 2 | **Component Name** | `ThemeProvider` |
| 3 | **Domain** | `08-infrastructure` |
| 4 | **Category** | `CAT-044` — Providers |
| 5 | **Architecture Classification (`ADR-003`)** | `HEADLESS_AND_STYLED` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 0`)** | None (non-visual wrapper) |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | None (`0` painted colors) |
| 10 | **Typography Token Mappings** | None (`0` rendered text styles owned directly) |
| 11 | **Spacing Token Mappings** | None |
| 12 | **Sizing Token Mappings** | None |
| 13 | **Radius Mappings** | None |
| 14 | **Border Mappings** | None |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | None (instantaneous) |
| 17 | **Interactive State Mappings** | **Default / Active**: Non-visual coordination state only; no color or geometry transitions |
| 18 | **Variant-Specific Mappings** | None (single visual form) |
| 19 | **Size-Specific Mappings** | Fixed / content-intrinsic (no `size` prop) |
| 20 | **Light Theme Mappings** | N/A (non-visual; passes child theme tokens unchanged) |
| 21 | **Dark Theme Mappings** | N/A (non-visual; passes child theme tokens unchanged) |
| 22 | **Web-Specific Mappings** | Theme context provider (`light`/`dark`/`system`); supplies Layer 2 runtime values without rendering styled chrome. (`@evra-ui/react` client/SSR safe boundary) |
| 23 | **React Native-Specific Mappings** | Theme context provider (`light`/`dark`/`system`); supplies Layer 2 runtime values without rendering styled chrome. (`@evra-ui/native` pure React/RN hook context) |
| 24 | **Accessibility Dependencies** | `PLR-006`, `NFR-003` |
| 25 | **Contrast Requirements** | N/A (non-visual primitive emits zero foreground/background paint pixels) |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/08-infrastructure/EVRA-COMP-133-theme-provider.md) (`EVRA-DOC-527`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | None |
| 28 | **Mapping Validation Status** | `VALIDATED_NON_VISUAL` |

## <a id="evra-comp-134"></a>`EVRA-COMP-134` — `EvraProvider`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-134` |
| 2 | **Component Name** | `EvraProvider` |
| 3 | **Domain** | `08-infrastructure` |
| 4 | **Category** | `CAT-044` — Providers |
| 5 | **Architecture Classification (`ADR-003`)** | `HEADLESS_AND_STYLED` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 0`)** | None (non-visual wrapper) |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | None (`0` painted colors) |
| 10 | **Typography Token Mappings** | None (`0` rendered text styles owned directly) |
| 11 | **Spacing Token Mappings** | None |
| 12 | **Sizing Token Mappings** | None |
| 13 | **Radius Mappings** | None |
| 14 | **Border Mappings** | None |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | None (instantaneous) |
| 17 | **Interactive State Mappings** | **Default / Active**: Non-visual coordination state only; no color or geometry transitions |
| 18 | **Variant-Specific Mappings** | None (single visual form) |
| 19 | **Size-Specific Mappings** | Fixed / content-intrinsic (no `size` prop) |
| 20 | **Light Theme Mappings** | N/A (non-visual; passes child theme tokens unchanged) |
| 21 | **Dark Theme Mappings** | N/A (non-visual; passes child theme tokens unchanged) |
| 22 | **Web-Specific Mappings** | Composite root provider composing Theme, Direction, ReducedMotion, and PortalHost contexts. (`@evra-ui/react` client/SSR safe boundary) |
| 23 | **React Native-Specific Mappings** | Composite root provider composing Theme, Direction, ReducedMotion, and PortalHost contexts. (`@evra-ui/native` pure React/RN hook context) |
| 24 | **Accessibility Dependencies** | `PLR-006`, `NFR-003` |
| 25 | **Contrast Requirements** | N/A (non-visual primitive emits zero foreground/background paint pixels) |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/08-infrastructure/EVRA-COMP-134-evra-provider.md) (`EVRA-DOC-528`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | None |
| 28 | **Mapping Validation Status** | `VALIDATED_NON_VISUAL` |

## <a id="evra-comp-135"></a>`EVRA-COMP-135` — `DirectionProvider`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-135` |
| 2 | **Component Name** | `DirectionProvider` |
| 3 | **Domain** | `08-infrastructure` |
| 4 | **Category** | `CAT-044` — Providers |
| 5 | **Architecture Classification (`ADR-003`)** | `HEADLESS_AND_STYLED` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 0`)** | None (non-visual wrapper) |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | None (`0` painted colors) |
| 10 | **Typography Token Mappings** | None (`0` rendered text styles owned directly) |
| 11 | **Spacing Token Mappings** | None |
| 12 | **Sizing Token Mappings** | None |
| 13 | **Radius Mappings** | None |
| 14 | **Border Mappings** | None |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | None (instantaneous) |
| 17 | **Interactive State Mappings** | **Default / Active**: Non-visual coordination state only; no color or geometry transitions |
| 18 | **Variant-Specific Mappings** | None (single visual form) |
| 19 | **Size-Specific Mappings** | Fixed / content-intrinsic (no `size` prop) |
| 20 | **Light Theme Mappings** | N/A (non-visual; passes child theme tokens unchanged) |
| 21 | **Dark Theme Mappings** | N/A (non-visual; passes child theme tokens unchanged) |
| 22 | **Web-Specific Mappings** | RTL/LTR layout direction provider (`dir`); mirrors logical edges in descendant components without own visual box. (`@evra-ui/react` client/SSR safe boundary) |
| 23 | **React Native-Specific Mappings** | RTL/LTR layout direction provider (`dir`); mirrors logical edges in descendant components without own visual box. (`@evra-ui/native` pure React/RN hook context) |
| 24 | **Accessibility Dependencies** | `PLR-006`, `NFR-003` |
| 25 | **Contrast Requirements** | N/A (non-visual primitive emits zero foreground/background paint pixels) |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/08-infrastructure/EVRA-COMP-135-direction-provider.md) (`EVRA-DOC-529`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | None |
| 28 | **Mapping Validation Status** | `VALIDATED_NON_VISUAL` |

## <a id="evra-comp-136"></a>`EVRA-COMP-136` — `ReducedMotionProvider`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-136` |
| 2 | **Component Name** | `ReducedMotionProvider` |
| 3 | **Domain** | `08-infrastructure` |
| 4 | **Category** | `CAT-044` — Providers |
| 5 | **Architecture Classification (`ADR-003`)** | `HEADLESS_AND_STYLED` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 1`)** | `motion.duration.instant` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | None (`0` painted colors) |
| 10 | **Typography Token Mappings** | None (`0` rendered text styles owned directly) |
| 11 | **Spacing Token Mappings** | None |
| 12 | **Sizing Token Mappings** | None |
| 13 | **Radius Mappings** | None |
| 14 | **Border Mappings** | None |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | `motion.duration.instant` |
| 17 | **Interactive State Mappings** | **Default / Active**: Non-visual coordination state only; no color or geometry transitions |
| 18 | **Variant-Specific Mappings** | None (single visual form) |
| 19 | **Size-Specific Mappings** | Fixed / content-intrinsic (no `size` prop) |
| 20 | **Light Theme Mappings** | N/A (non-visual; passes child theme tokens unchanged) |
| 21 | **Dark Theme Mappings** | N/A (non-visual; passes child theme tokens unchanged) |
| 22 | **Web-Specific Mappings** | Reduced-motion preference context provider supplying `motion.duration.instant` overrides (`A11Y-010`, `A11Y-019`). (`@evra-ui/react` client/SSR safe boundary) |
| 23 | **React Native-Specific Mappings** | Reduced-motion preference context provider supplying `motion.duration.instant` overrides (`A11Y-010`, `A11Y-019`). (`@evra-ui/native` pure React/RN hook context) |
| 24 | **Accessibility Dependencies** | `PLR-006`, `NFR-003` |
| 25 | **Contrast Requirements** | N/A (non-visual primitive emits zero foreground/background paint pixels) |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/08-infrastructure/EVRA-COMP-136-reduced-motion-provider.md) (`EVRA-DOC-530`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | None |
| 28 | **Mapping Validation Status** | `VALIDATED_NON_VISUAL` |

## <a id="evra-comp-137"></a>`EVRA-COMP-137` — `Portal`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-137` |
| 2 | **Component Name** | `Portal` |
| 3 | **Domain** | `08-infrastructure` |
| 4 | **Category** | `CAT-045` — Portals & Overlay Layers |
| 5 | **Architecture Classification (`ADR-003`)** | `HEADLESS_AND_STYLED` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 0`)** | None (non-visual wrapper) |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | None (`0` painted colors) |
| 10 | **Typography Token Mappings** | None (`0` rendered text styles owned directly) |
| 11 | **Spacing Token Mappings** | None |
| 12 | **Sizing Token Mappings** | None |
| 13 | **Radius Mappings** | None |
| 14 | **Border Mappings** | None |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | None (instantaneous) |
| 17 | **Interactive State Mappings** | **Default / Active**: Non-visual coordination state only; no color or geometry transitions |
| 18 | **Variant-Specific Mappings** | None (single visual form) |
| 19 | **Size-Specific Mappings** | Fixed / content-intrinsic (no `size` prop) |
| 20 | **Light Theme Mappings** | N/A (non-visual; passes child theme tokens unchanged) |
| 21 | **Dark Theme Mappings** | N/A (non-visual; passes child theme tokens unchanged) |
| 22 | **Web-Specific Mappings** | Out-of-tree DOM / RN PortalHost teleport wrapper; inherits rendered slot styles strictly from children. (`@evra-ui/react` client/SSR safe boundary) |
| 23 | **React Native-Specific Mappings** | Out-of-tree DOM / RN PortalHost teleport wrapper; inherits rendered slot styles strictly from children. (`@evra-ui/native` pure React/RN hook context) |
| 24 | **Accessibility Dependencies** | `PLR-006`, `NFR-003` |
| 25 | **Contrast Requirements** | N/A (non-visual primitive emits zero foreground/background paint pixels) |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/08-infrastructure/EVRA-COMP-137-portal.md) (`EVRA-DOC-531`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | None |
| 28 | **Mapping Validation Status** | `VALIDATED_NON_VISUAL` |

## <a id="evra-comp-138"></a>`EVRA-COMP-138` — `PortalHost`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-138` |
| 2 | **Component Name** | `PortalHost` |
| 3 | **Domain** | `08-infrastructure` |
| 4 | **Category** | `CAT-045` — Portals & Overlay Layers |
| 5 | **Architecture Classification (`ADR-003`)** | `HEADLESS_AND_STYLED` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 0`)** | None (non-visual wrapper) |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | None (`0` painted colors) |
| 10 | **Typography Token Mappings** | None (`0` rendered text styles owned directly) |
| 11 | **Spacing Token Mappings** | None |
| 12 | **Sizing Token Mappings** | None |
| 13 | **Radius Mappings** | None |
| 14 | **Border Mappings** | None |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | None (instantaneous) |
| 17 | **Interactive State Mappings** | **Default / Active**: Non-visual coordination state only; no color or geometry transitions |
| 18 | **Variant-Specific Mappings** | None (single visual form) |
| 19 | **Size-Specific Mappings** | Fixed / content-intrinsic (no `size` prop) |
| 20 | **Light Theme Mappings** | N/A (non-visual; passes child theme tokens unchanged) |
| 21 | **Dark Theme Mappings** | N/A (non-visual; passes child theme tokens unchanged) |
| 22 | **Web-Specific Mappings** | Native/Web portal mount target host container (`zIndex.overlay`..`toast` passthrough context; no own painted surface). (`@evra-ui/react` client/SSR safe boundary) |
| 23 | **React Native-Specific Mappings** | Native/Web portal mount target host container (`zIndex.overlay`..`toast` passthrough context; no own painted surface). (`@evra-ui/native` pure React/RN hook context) |
| 24 | **Accessibility Dependencies** | `PLR-006`, `NFR-003` |
| 25 | **Contrast Requirements** | N/A (non-visual primitive emits zero foreground/background paint pixels) |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/08-infrastructure/EVRA-COMP-138-portal-host.md) (`EVRA-DOC-532`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | None |
| 28 | **Mapping Validation Status** | `VALIDATED_NON_VISUAL` |

## <a id="evra-comp-139"></a>`EVRA-COMP-139` — `Overlay`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-139` |
| 2 | **Component Name** | `Overlay` |
| 3 | **Domain** | `08-infrastructure` |
| 4 | **Category** | `CAT-045` — Portals & Overlay Layers |
| 5 | **Architecture Classification (`ADR-003`)** | `STYLED_WITH_BASIC_BEHAVIOR` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 5`)** | `color.overlay.scrimBase`, `motion.duration.normal`, `motion.easing.standard`, `opacity.scrim`, `zIndex.overlay` |
| 8 | **Layer 3 Component Token Definitions** | `overlay.scrim` (`--evra-overlay-scrim` -> `color.overlay.scrimBase`) |
| 9 | **Color Token Mappings** | `color.overlay.scrimBase` |
| 10 | **Typography Token Mappings** | None (`0` rendered text styles owned directly) |
| 11 | **Spacing Token Mappings** | None |
| 12 | **Sizing Token Mappings** | None |
| 13 | **Radius Mappings** | None |
| 14 | **Border Mappings** | None |
| 15 | **Elevation & Z-Index Mappings** | `zIndex.overlay` |
| 16 | **Motion Token Mappings** | `motion.duration.normal`, `motion.easing.standard`, `opacity.scrim` |
| 17 | **Interactive State Mappings** | **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | Backdrop scrim surface (`transparent` / `dimmed`) |
| 19 | **Size-Specific Mappings** | Full viewport overlay bounds |
| 20 | **Light Theme Mappings** | `color.overlay.scrimBase` -> #020618 |
| 21 | **Dark Theme Mappings** | `color.overlay.scrimBase` -> #000000 |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-009`, `A11Y-010`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Maintains scrim contrast separation (`opacity.scrim`) without rendering legible text directly on scrim |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/08-infrastructure/EVRA-COMP-139-overlay.md) (`EVRA-DOC-533`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | Exact scalar floats for `opacity.disabled` (`~0.50`) and `opacity.scrim` (`0.50` L / `0.70` D) require schema emission constant lock in M05.9 |
| 28 | **Mapping Validation Status** | `VALIDATED_WITH_CARRIED_SCALE_NOTES` |

## <a id="evra-comp-140"></a>`EVRA-COMP-140` — `FocusScope`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-140` |
| 2 | **Component Name** | `FocusScope` |
| 3 | **Domain** | `08-infrastructure` |
| 4 | **Category** | `CAT-046` — Focus & Interaction Guards |
| 5 | **Architecture Classification (`ADR-003`)** | `HEADLESS_AND_STYLED` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 0`)** | None (non-visual wrapper) |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | None (`0` painted colors) |
| 10 | **Typography Token Mappings** | None (`0` rendered text styles owned directly) |
| 11 | **Spacing Token Mappings** | None |
| 12 | **Sizing Token Mappings** | None |
| 13 | **Radius Mappings** | None |
| 14 | **Border Mappings** | None |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | None (instantaneous) |
| 17 | **Interactive State Mappings** | **Default / Active**: Non-visual coordination state only; no color or geometry transitions |
| 18 | **Variant-Specific Mappings** | None (single visual form) |
| 19 | **Size-Specific Mappings** | Fixed / content-intrinsic (no `size` prop) |
| 20 | **Light Theme Mappings** | N/A (non-visual; passes child theme tokens unchanged) |
| 21 | **Dark Theme Mappings** | N/A (non-visual; passes child theme tokens unchanged) |
| 22 | **Web-Specific Mappings** | Keyboard focus trap and restore boundary (`FR-035`); delegates visible halo to focused child controls. (`@evra-ui/react` client/SSR safe boundary) |
| 23 | **React Native-Specific Mappings** | Keyboard focus trap and restore boundary (`FR-035`); delegates visible halo to focused child controls. (`@evra-ui/native` pure React/RN hook context) |
| 24 | **Accessibility Dependencies** | `A11Y-003`, `A11Y-004`, `A11Y-017` |
| 25 | **Contrast Requirements** | N/A (non-visual primitive emits zero foreground/background paint pixels) |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/08-infrastructure/EVRA-COMP-140-focus-scope.md) (`EVRA-DOC-534`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | None |
| 28 | **Mapping Validation Status** | `VALIDATED_NON_VISUAL` |

## <a id="evra-comp-141"></a>`EVRA-COMP-141` — `RovingFocusGroup`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-141` |
| 2 | **Component Name** | `RovingFocusGroup` |
| 3 | **Domain** | `08-infrastructure` |
| 4 | **Category** | `CAT-046` — Focus & Interaction Guards |
| 5 | **Architecture Classification (`ADR-003`)** | `HEADLESS_AND_STYLED` |
| 6 | **Platform Coverage (`DOC-151`)** | `WEB_PRIMARY_NATIVE_ADAPTED` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 0`)** | None (non-visual wrapper) |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | None (`0` painted colors) |
| 10 | **Typography Token Mappings** | None (`0` rendered text styles owned directly) |
| 11 | **Spacing Token Mappings** | None |
| 12 | **Sizing Token Mappings** | None |
| 13 | **Radius Mappings** | None |
| 14 | **Border Mappings** | None |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | None (instantaneous) |
| 17 | **Interactive State Mappings** | **Default / Active**: Non-visual coordination state only; no color or geometry transitions |
| 18 | **Variant-Specific Mappings** | None (single visual form) |
| 19 | **Size-Specific Mappings** | Fixed / content-intrinsic (no `size` prop) |
| 20 | **Light Theme Mappings** | N/A (non-visual; passes child theme tokens unchanged) |
| 21 | **Dark Theme Mappings** | N/A (non-visual; passes child theme tokens unchanged) |
| 22 | **Web-Specific Mappings** | Arrow-key roving `tabIndex` coordinator (`A11Y-003`); navigation behavior only (`0` own visual tokens). (DOM/window APIs) |
| 23 | **React Native-Specific Mappings** | Arrow-key roving `tabIndex` coordinator (`A11Y-003`); navigation behavior only (`0` own visual tokens). (RN Accessibility/Focus/Responder adaptation without DOM calls) |
| 24 | **Accessibility Dependencies** | `A11Y-003`, `A11Y-004`, `A11Y-017` |
| 25 | **Contrast Requirements** | N/A (non-visual primitive emits zero foreground/background paint pixels) |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/08-infrastructure/EVRA-COMP-141-roving-focus-group.md) (`EVRA-DOC-535`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | None |
| 28 | **Mapping Validation Status** | `VALIDATED_NON_VISUAL` |

## <a id="evra-comp-142"></a>`EVRA-COMP-142` — `DismissableLayer`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-142` |
| 2 | **Component Name** | `DismissableLayer` |
| 3 | **Domain** | `08-infrastructure` |
| 4 | **Category** | `CAT-046` — Focus & Interaction Guards |
| 5 | **Architecture Classification (`ADR-003`)** | `HEADLESS_AND_STYLED` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 0`)** | None (non-visual wrapper) |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | None (`0` painted colors) |
| 10 | **Typography Token Mappings** | None (`0` rendered text styles owned directly) |
| 11 | **Spacing Token Mappings** | None |
| 12 | **Sizing Token Mappings** | None |
| 13 | **Radius Mappings** | None |
| 14 | **Border Mappings** | None |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | None (instantaneous) |
| 17 | **Interactive State Mappings** | **Default / Active**: Non-visual coordination state only; no color or geometry transitions |
| 18 | **Variant-Specific Mappings** | None (single visual form) |
| 19 | **Size-Specific Mappings** | Fixed / content-intrinsic (no `size` prop) |
| 20 | **Light Theme Mappings** | N/A (non-visual; passes child theme tokens unchanged) |
| 21 | **Dark Theme Mappings** | N/A (non-visual; passes child theme tokens unchanged) |
| 22 | **Web-Specific Mappings** | Escape-key & outside-press dismissal layer; owns logical `DismissableLayer.OverlayLayer` coordinator slot. (`@evra-ui/react` client/SSR safe boundary) |
| 23 | **React Native-Specific Mappings** | Escape-key & outside-press dismissal layer; owns logical `DismissableLayer.OverlayLayer` coordinator slot. (`@evra-ui/native` pure React/RN hook context) |
| 24 | **Accessibility Dependencies** | `PLR-006`, `NFR-003` |
| 25 | **Contrast Requirements** | N/A (non-visual primitive emits zero foreground/background paint pixels) |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/08-infrastructure/EVRA-COMP-142-dismissable-layer.md) (`EVRA-DOC-536`, `v0.3.0`; subcomponents: `DismissableLayer.OverlayLayer` (`DismissableLayerOverlayLayer`)) |
| 27 | **Unresolved Issues** | None |
| 28 | **Mapping Validation Status** | `VALIDATED_NON_VISUAL` |

## <a id="evra-comp-143"></a>`EVRA-COMP-143` — `ScrollLock`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-143` |
| 2 | **Component Name** | `ScrollLock` |
| 3 | **Domain** | `08-infrastructure` |
| 4 | **Category** | `CAT-046` — Focus & Interaction Guards |
| 5 | **Architecture Classification (`ADR-003`)** | `HEADLESS_AND_STYLED` |
| 6 | **Platform Coverage (`DOC-151`)** | `WEB_PRIMARY_NATIVE_ADAPTED` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 0`)** | None (non-visual wrapper) |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | None (`0` painted colors) |
| 10 | **Typography Token Mappings** | None (`0` rendered text styles owned directly) |
| 11 | **Spacing Token Mappings** | None |
| 12 | **Sizing Token Mappings** | None |
| 13 | **Radius Mappings** | None |
| 14 | **Border Mappings** | None |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | None (instantaneous) |
| 17 | **Interactive State Mappings** | **Default / Active**: Non-visual coordination state only; no color or geometry transitions |
| 18 | **Variant-Specific Mappings** | None (single visual form) |
| 19 | **Size-Specific Mappings** | Fixed / content-intrinsic (no `size` prop) |
| 20 | **Light Theme Mappings** | N/A (non-visual; passes child theme tokens unchanged) |
| 21 | **Dark Theme Mappings** | N/A (non-visual; passes child theme tokens unchanged) |
| 22 | **Web-Specific Mappings** | Viewport body scroll locker during modal presentation (`0` own painted tokens). (DOM/window APIs) |
| 23 | **React Native-Specific Mappings** | Viewport body scroll locker during modal presentation (`0` own painted tokens). (RN Accessibility/Focus/Responder adaptation without DOM calls) |
| 24 | **Accessibility Dependencies** | `PLR-006`, `NFR-003` |
| 25 | **Contrast Requirements** | N/A (non-visual primitive emits zero foreground/background paint pixels) |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/08-infrastructure/EVRA-COMP-143-scroll-lock.md) (`EVRA-DOC-537`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | None |
| 28 | **Mapping Validation Status** | `VALIDATED_NON_VISUAL` |

## <a id="evra-comp-144"></a>`EVRA-COMP-144` — `VisuallyHidden`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-144` |
| 2 | **Component Name** | `VisuallyHidden` |
| 3 | **Domain** | `08-infrastructure` |
| 4 | **Category** | `CAT-047` — Accessibility Helpers |
| 5 | **Architecture Classification (`ADR-003`)** | `STYLED_ONLY` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 0`)** | None (non-visual wrapper) |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | None (`0` painted colors) |
| 10 | **Typography Token Mappings** | None (`0` rendered text styles owned directly) |
| 11 | **Spacing Token Mappings** | None |
| 12 | **Sizing Token Mappings** | None |
| 13 | **Radius Mappings** | None |
| 14 | **Border Mappings** | None |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | None (instantaneous) |
| 17 | **Interactive State Mappings** | **Default / Active**: Non-visual coordination state only; no color or geometry transitions |
| 18 | **Variant-Specific Mappings** | None (single visual form) |
| 19 | **Size-Specific Mappings** | Fixed / content-intrinsic (no `size` prop) |
| 20 | **Light Theme Mappings** | N/A (non-visual; passes child theme tokens unchanged) |
| 21 | **Dark Theme Mappings** | N/A (non-visual; passes child theme tokens unchanged) |
| 22 | **Web-Specific Mappings** | Screen-reader-only visually clipped utility box (`1x1px` clip rect; intentionally zero visible color/spacing tokens). (`@evra-ui/react` client/SSR safe boundary) |
| 23 | **React Native-Specific Mappings** | Screen-reader-only visually clipped utility box (`1x1px` clip rect; intentionally zero visible color/spacing tokens). (`@evra-ui/native` pure React/RN hook context) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-012` |
| 25 | **Contrast Requirements** | N/A (non-visual primitive emits zero foreground/background paint pixels) |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/08-infrastructure/EVRA-COMP-144-visually-hidden.md) (`EVRA-DOC-538`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | None |
| 28 | **Mapping Validation Status** | `VALIDATED_NON_VISUAL` |

## <a id="evra-comp-145"></a>`EVRA-COMP-145` — `LiveRegion`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-145` |
| 2 | **Component Name** | `LiveRegion` |
| 3 | **Domain** | `08-infrastructure` |
| 4 | **Category** | `CAT-047` — Accessibility Helpers |
| 5 | **Architecture Classification (`ADR-003`)** | `HEADLESS_AND_STYLED` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 0`)** | None (non-visual wrapper) |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | None (`0` painted colors) |
| 10 | **Typography Token Mappings** | None (`0` rendered text styles owned directly) |
| 11 | **Spacing Token Mappings** | None |
| 12 | **Sizing Token Mappings** | None |
| 13 | **Radius Mappings** | None |
| 14 | **Border Mappings** | None |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | None (instantaneous) |
| 17 | **Interactive State Mappings** | **Default / Active**: Non-visual coordination state only; no color or geometry transitions |
| 18 | **Variant-Specific Mappings** | None (single visual form) |
| 19 | **Size-Specific Mappings** | Fixed / content-intrinsic (no `size` prop) |
| 20 | **Light Theme Mappings** | N/A (non-visual; passes child theme tokens unchanged) |
| 21 | **Dark Theme Mappings** | N/A (non-visual; passes child theme tokens unchanged) |
| 22 | **Web-Specific Mappings** | ARIA live announcement region (`aria-live` / `AccessibilityInfo.announceForAccessibility`); zero visible rendering. (`@evra-ui/react` client/SSR safe boundary) |
| 23 | **React Native-Specific Mappings** | ARIA live announcement region (`aria-live` / `AccessibilityInfo.announceForAccessibility`); zero visible rendering. (`@evra-ui/native` pure React/RN hook context) |
| 24 | **Accessibility Dependencies** | `A11Y-007`, `A11Y-020` |
| 25 | **Contrast Requirements** | N/A (non-visual primitive emits zero foreground/background paint pixels) |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/08-infrastructure/EVRA-COMP-145-live-region.md) (`EVRA-DOC-539`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | None |
| 28 | **Mapping Validation Status** | `VALIDATED_NON_VISUAL` |

## <a id="evra-comp-146"></a>`EVRA-COMP-146` — `SkipLink`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-146` |
| 2 | **Component Name** | `SkipLink` |
| 3 | **Domain** | `08-infrastructure` |
| 4 | **Category** | `CAT-047` — Accessibility Helpers |
| 5 | **Architecture Classification (`ADR-003`)** | `STYLED_WITH_BASIC_BEHAVIOR` |
| 6 | **Platform Coverage (`DOC-151`)** | `WEB_ONLY` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 13`)** | `color.action.primary.background`, `color.action.primary.foreground`, `color.focus.ring`, `color.focus.ringOffset`, `control.height.md`, `elevation.3`, `focusRingOffset`, `focusRingWidth`, `label.md`, `radius.md`, `space.2`, `space.3`, `zIndex.tooltip` |
| 8 | **Layer 3 Component Token Definitions** | `skipLink.background` (`--evra-skip-link-background` -> `color.action.primary.background`); `skipLink.foreground` (`--evra-skip-link-foreground` -> `color.action.primary.foreground`) |
| 9 | **Color Token Mappings** | `color.action.primary.background`, `color.action.primary.foreground`, `color.focus.ring`, `color.focus.ringOffset` |
| 10 | **Typography Token Mappings** | `label.md` |
| 11 | **Spacing Token Mappings** | `space.2`, `space.3` |
| 12 | **Sizing Token Mappings** | `control.height.md`, `focusRingWidth`, `focusRingOffset` |
| 13 | **Radius Mappings** | `radius.md` |
| 14 | **Border Mappings** | None |
| 15 | **Elevation & Z-Index Mappings** | `elevation.3`, `zIndex.tooltip` |
| 16 | **Motion Token Mappings** | None (instantaneous) |
| 17 | **Interactive State Mappings** | **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | Context/prop driven (`EVRA-COMP` Sec. 16.4) |
| 19 | **Size-Specific Mappings** | Parent/content sized |
| 20 | **Light Theme Mappings** | `color.action.primary.background` -> #7F22FE; `color.action.primary.foreground` -> #FFFFFF; `color.focus.ring` -> #7F22FE; `color.focus.ringOffset` -> #FFFFFF |
| 21 | **Dark Theme Mappings** | `color.action.primary.background` -> #A684FF; `color.action.primary.foreground` -> #020618; `color.focus.ring` -> #A684FF; `color.focus.ringOffset` -> #020618 |
| 22 | **Web-Specific Mappings** | CSS Modules under `@layer evra` using `var(--evra-color-*)` & `--evra-skip-link-background` |
| 23 | **React Native-Specific Mappings** | N/A (`WEB_ONLY` — zero `@evra-ui/native` or `react-native` export) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-005` |
| 25 | **Contrast Requirements** | Label `5.89:1` (L) / `7.07:1` (D); focus halo `>= 5.13:1` on top of document (`zIndex.tooltip`) |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/08-infrastructure/EVRA-COMP-146-skip-link.md) (`EVRA-DOC-540`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | Numeric `zIndex` strata integers deferred to M05.9 CSS scale lock (`EVRA-DOC-590` Sec. 6) |
| 28 | **Mapping Validation Status** | `VALIDATED_WITH_CARRIED_SCALE_NOTES` |

## <a id="evra-comp-147"></a>`EVRA-COMP-147` — `FloatingAnchor`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-147` |
| 2 | **Component Name** | `FloatingAnchor` |
| 3 | **Domain** | `08-infrastructure` |
| 4 | **Category** | `CAT-048` — Positioning & Floating Anchors |
| 5 | **Architecture Classification (`ADR-003`)** | `HEADLESS_AND_STYLED` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 0`)** | None (non-visual wrapper) |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | None (`0` painted colors) |
| 10 | **Typography Token Mappings** | None (`0` rendered text styles owned directly) |
| 11 | **Spacing Token Mappings** | None |
| 12 | **Sizing Token Mappings** | None |
| 13 | **Radius Mappings** | None |
| 14 | **Border Mappings** | None |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | None (instantaneous) |
| 17 | **Interactive State Mappings** | **Default / Active**: Non-visual coordination state only; no color or geometry transitions |
| 18 | **Variant-Specific Mappings** | None (single visual form) |
| 19 | **Size-Specific Mappings** | Fixed / content-intrinsic (no `size` prop) |
| 20 | **Light Theme Mappings** | N/A (non-visual; passes child theme tokens unchanged) |
| 21 | **Dark Theme Mappings** | N/A (non-visual; passes child theme tokens unchanged) |
| 22 | **Web-Specific Mappings** | Non-visual virtual/DOM reference anchor coordinate provider for `Positioner` (`0` visual tokens). (`@evra-ui/react` client/SSR safe boundary) |
| 23 | **React Native-Specific Mappings** | Non-visual virtual/DOM reference anchor coordinate provider for `Positioner` (`0` visual tokens). (`@evra-ui/native` pure React/RN hook context) |
| 24 | **Accessibility Dependencies** | `PLR-006`, `NFR-003` |
| 25 | **Contrast Requirements** | N/A (non-visual primitive emits zero foreground/background paint pixels) |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/08-infrastructure/EVRA-COMP-147-floating-anchor.md) (`EVRA-DOC-541`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | None |
| 28 | **Mapping Validation Status** | `VALIDATED_NON_VISUAL` |

## <a id="evra-comp-148"></a>`EVRA-COMP-148` — `Positioner`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-148` |
| 2 | **Component Name** | `Positioner` |
| 3 | **Domain** | `08-infrastructure` |
| 4 | **Category** | `CAT-048` — Positioning & Floating Anchors |
| 5 | **Architecture Classification (`ADR-003`)** | `HEADLESS_AND_STYLED` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 8`)** | `color.border.subtle`, `color.surface.overlay`, `motion.duration.fast`, `motion.easing.standard`, `overlay.arrowSize`, `zIndex.dropdown`, `zIndex.popover`, `zIndex.tooltip` |
| 8 | **Layer 3 Component Token Definitions** | `positioner.arrowSize` (`--evra-positioner-arro\1-\2ize` -> `overlay.arrowSize`) |
| 9 | **Color Token Mappings** | `color.surface.overlay`, `color.border.subtle` |
| 10 | **Typography Token Mappings** | None (`0` rendered text styles owned directly) |
| 11 | **Spacing Token Mappings** | None |
| 12 | **Sizing Token Mappings** | `overlay.arrowSize` |
| 13 | **Radius Mappings** | None |
| 14 | **Border Mappings** | None |
| 15 | **Elevation & Z-Index Mappings** | `zIndex.dropdown`, `zIndex.popover`, `zIndex.tooltip` |
| 16 | **Motion Token Mappings** | `motion.duration.fast`, `motion.easing.standard` |
| 17 | **Interactive State Mappings** | **Focus-Visible (Web / AT)**: `color.focus.ring` + `focusRingWidth` (`>= 5.13:1` against Canvas/Default/Subtle/Raised, `SC 2.4.11` unobscured); **Hover (Web `@media(hover:hover)`) / Pressed (Native `Pressable`)**: `backgroundHover`/`border.strong` on Web pointer hover; `backgroundPressed`/pressed opacity/`android_ripple` on Native touch (`0` hover on touch) |
| 18 | **Variant-Specific Mappings** | Composite floating placement wrapper (`FloatingArrow` subcomponent) |
| 19 | **Size-Specific Mappings** | Parent/content sized |
| 20 | **Light Theme Mappings** | `color.surface.overlay` -> #FFFFFF; `color.border.subtle` -> #E2E8F0 |
| 21 | **Dark Theme Mappings** | `color.surface.overlay` -> #1D293D; `color.border.subtle` -> #314158 |
| 22 | **Web-Specific Mappings** | CSS Modules inside `@layer evra` consuming `--evra-color-*` & semantic typography/space CSS vars (`tokens.css`) |
| 23 | **React Native-Specific Mappings** | RN `StyleSheet.create` consuming `ThemeSchema.tokens` via `serializeThemeKey()` LRU cache; unitless dp sizing, `allowFontScaling`, iOS `shadow*`/Android `elevation` (`0` CSS vars) |
| 24 | **Accessibility Dependencies** | `A11Y-001`, `A11Y-009`, `A11Y-010`, `A11Y-012`, `A11Y-016`, `A11Y-018` |
| 25 | **Contrast Requirements** | Arrow inherits parent overlay (`Popover`/`Tooltip`) background and subtle border tokens cleanly |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/08-infrastructure/EVRA-COMP-148-positioner.md) (`EVRA-DOC-542`, `v0.3.0`; subcomponents: `Positioner.FloatingArrow` (`PositionerFloatingArrow`)) |
| 27 | **Unresolved Issues** | Numeric `zIndex` strata integers deferred to M05.9 CSS scale lock (`EVRA-DOC-590` Sec. 6) |
| 28 | **Mapping Validation Status** | `VALIDATED_WITH_CARRIED_SCALE_NOTES` |

## <a id="evra-comp-149"></a>`EVRA-COMP-149` — `ClientOnly`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-149` |
| 2 | **Component Name** | `ClientOnly` |
| 3 | **Domain** | `08-infrastructure` |
| 4 | **Category** | `CAT-049` — SSR, Hydration & Error Boundaries |
| 5 | **Architecture Classification (`ADR-003`)** | `STYLED_WITH_BASIC_BEHAVIOR` |
| 6 | **Platform Coverage (`DOC-151`)** | `WEB_ONLY` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 0`)** | None (non-visual wrapper) |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | None (`0` painted colors) |
| 10 | **Typography Token Mappings** | None (`0` rendered text styles owned directly) |
| 11 | **Spacing Token Mappings** | None |
| 12 | **Sizing Token Mappings** | None |
| 13 | **Radius Mappings** | None |
| 14 | **Border Mappings** | None |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | None (instantaneous) |
| 17 | **Interactive State Mappings** | **Default / Active**: Non-visual coordination state only; no color or geometry transitions |
| 18 | **Variant-Specific Mappings** | None (single visual form) |
| 19 | **Size-Specific Mappings** | Fixed / content-intrinsic (no `size` prop) |
| 20 | **Light Theme Mappings** | N/A (non-visual; passes child theme tokens unchanged) |
| 21 | **Dark Theme Mappings** | N/A (non-visual; passes child theme tokens unchanged) |
| 22 | **Web-Specific Mappings** | `WEB_ONLY` SSR-to-client hydration gate returning fallback/children (`0` own visual tokens). |
| 23 | **React Native-Specific Mappings** | N/A (`WEB_ONLY` — zero `@evra-ui/native` export; browser-only DOM/SSR primitive) |
| 24 | **Accessibility Dependencies** | `PLR-006`, `NFR-003` |
| 25 | **Contrast Requirements** | N/A (non-visual primitive emits zero foreground/background paint pixels) |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/08-infrastructure/EVRA-COMP-149-client-only.md) (`EVRA-DOC-543`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | None |
| 28 | **Mapping Validation Status** | `VALIDATED_NON_VISUAL` |

## <a id="evra-comp-150"></a>`EVRA-COMP-150` — `ErrorBoundary`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-150` |
| 2 | **Component Name** | `ErrorBoundary` |
| 3 | **Domain** | `08-infrastructure` |
| 4 | **Category** | `CAT-049` — SSR, Hydration & Error Boundaries |
| 5 | **Architecture Classification (`ADR-003`)** | `HEADLESS_AND_STYLED` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 0`)** | None (non-visual wrapper) |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | None (`0` painted colors) |
| 10 | **Typography Token Mappings** | None (`0` rendered text styles owned directly) |
| 11 | **Spacing Token Mappings** | None |
| 12 | **Sizing Token Mappings** | None |
| 13 | **Radius Mappings** | None |
| 14 | **Border Mappings** | None |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | None (instantaneous) |
| 17 | **Interactive State Mappings** | **Default / Active**: Non-visual coordination state only; no color or geometry transitions |
| 18 | **Variant-Specific Mappings** | None (single visual form) |
| 19 | **Size-Specific Mappings** | Fixed / content-intrinsic (no `size` prop) |
| 20 | **Light Theme Mappings** | N/A (non-visual; passes child theme tokens unchanged) |
| 21 | **Dark Theme Mappings** | N/A (non-visual; passes child theme tokens unchanged) |
| 22 | **Web-Specific Mappings** | React error boundary catching subtree throws and delegating visual fallback UI to consumer or `ErrorFallback` (`EVRA-COMP-101`). (`@evra-ui/react` client/SSR safe boundary) |
| 23 | **React Native-Specific Mappings** | React error boundary catching subtree throws and delegating visual fallback UI to consumer or `ErrorFallback` (`EVRA-COMP-101`). (`@evra-ui/native` pure React/RN hook context) |
| 24 | **Accessibility Dependencies** | `PLR-006`, `NFR-003` |
| 25 | **Contrast Requirements** | N/A (non-visual primitive emits zero foreground/background paint pixels) |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/08-infrastructure/EVRA-COMP-150-error-boundary.md) (`EVRA-DOC-544`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | None |
| 28 | **Mapping Validation Status** | `VALIDATED_NON_VISUAL` |

## <a id="evra-comp-151"></a>`EVRA-COMP-151` — `ThemeInitScript`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-151` |
| 2 | **Component Name** | `ThemeInitScript` |
| 3 | **Domain** | `08-infrastructure` |
| 4 | **Category** | `CAT-049` — SSR, Hydration & Error Boundaries |
| 5 | **Architecture Classification (`ADR-003`)** | `STYLED_WITH_BASIC_BEHAVIOR` |
| 6 | **Platform Coverage (`DOC-151`)** | `WEB_ONLY` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 0`)** | None (non-visual wrapper) |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | None (`0` painted colors) |
| 10 | **Typography Token Mappings** | None (`0` rendered text styles owned directly) |
| 11 | **Spacing Token Mappings** | None |
| 12 | **Sizing Token Mappings** | None |
| 13 | **Radius Mappings** | None |
| 14 | **Border Mappings** | None |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | None (instantaneous) |
| 17 | **Interactive State Mappings** | **Default / Active**: Non-visual coordination state only; no color or geometry transitions |
| 18 | **Variant-Specific Mappings** | None (single visual form) |
| 19 | **Size-Specific Mappings** | Fixed / content-intrinsic (no `size` prop) |
| 20 | **Light Theme Mappings** | N/A (non-visual; passes child theme tokens unchanged) |
| 21 | **Dark Theme Mappings** | N/A (non-visual; passes child theme tokens unchanged) |
| 22 | **Web-Specific Mappings** | `WEB_ONLY` pre-hydration inline `<script>` injecting `[data-evra-theme]` before first paint (`0` CSS tokens rendered directly). |
| 23 | **React Native-Specific Mappings** | N/A (`WEB_ONLY` — zero `@evra-ui/native` export; browser-only DOM/SSR primitive) |
| 24 | **Accessibility Dependencies** | `PLR-006`, `NFR-003` |
| 25 | **Contrast Requirements** | N/A (non-visual primitive emits zero foreground/background paint pixels) |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/08-infrastructure/EVRA-COMP-151-theme-init-script.md) (`EVRA-DOC-545`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | None |
| 28 | **Mapping Validation Status** | `VALIDATED_NON_VISUAL` |

## <a id="evra-comp-152"></a>`EVRA-COMP-152` — `BreakpointShow`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-152` |
| 2 | **Component Name** | `BreakpointShow` |
| 3 | **Domain** | `08-infrastructure` |
| 4 | **Category** | `CAT-050` — Responsive & Capability Primitives |
| 5 | **Architecture Classification (`ADR-003`)** | `STYLED_WITH_BASIC_BEHAVIOR` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 6`)** | `breakpoint.xs`, `breakpoint.sm`, `breakpoint.md`, `breakpoint.lg`, `breakpoint.xl`, `breakpoint.2xl` |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | None (`0` painted colors) |
| 10 | **Typography Token Mappings** | None (`0` rendered text styles owned directly) |
| 11 | **Spacing Token Mappings** | `breakpoint.xs`, `breakpoint.sm`, `breakpoint.md`, `breakpoint.lg`, `breakpoint.xl`, `breakpoint.2xl` |
| 12 | **Sizing Token Mappings** | None |
| 13 | **Radius Mappings** | None |
| 14 | **Border Mappings** | None |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | None (instantaneous) |
| 17 | **Interactive State Mappings** | **Viewport Match**: Conditionally mounts/renders children without altering painted colors |
| 18 | **Variant-Specific Mappings** | Conditional visibility per `above` / `below` breakpoint prop |
| 19 | **Size-Specific Mappings** | `breakpoint.xs` (`360px`) through `breakpoint.2xl` (`1536px`) |
| 20 | **Light Theme Mappings** | N/A (no color tokens) |
| 21 | **Dark Theme Mappings** | N/A (no color tokens) |
| 22 | **Web-Specific Mappings** | CSS media queries (`min-width` / `max-width`) or `matchMedia` client hook at `breakpoint.*` thresholds |
| 23 | **React Native-Specific Mappings** | `useWindowDimensions()` width check against unitless `breakpoint.*` numeric values (no CSS media queries) |
| 24 | **Accessibility Dependencies** | `WCAG 1.4.10 Reflow` |
| 25 | **Contrast Requirements** | N/A (visibility container only) |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/08-infrastructure/EVRA-COMP-152-breakpoint-show.md) (`EVRA-DOC-546`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | Confirm `breakpoint.2xl` schema extension noted in EVRA-DOC-589 Sec. 8 |
| 28 | **Mapping Validation Status** | `VALIDATED_GEOMETRY_ONLY` |

## <a id="evra-comp-153"></a>`EVRA-COMP-153` — `ResizeObserverBox`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-153` |
| 2 | **Component Name** | `ResizeObserverBox` |
| 3 | **Domain** | `08-infrastructure` |
| 4 | **Category** | `CAT-050` — Responsive & Capability Primitives |
| 5 | **Architecture Classification (`ADR-003`)** | `HEADLESS_AND_STYLED` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 0`)** | None (non-visual wrapper) |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | None (`0` painted colors) |
| 10 | **Typography Token Mappings** | None (`0` rendered text styles owned directly) |
| 11 | **Spacing Token Mappings** | None |
| 12 | **Sizing Token Mappings** | None |
| 13 | **Radius Mappings** | None |
| 14 | **Border Mappings** | None |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | None (instantaneous) |
| 17 | **Interactive State Mappings** | **Default / Active**: Non-visual coordination state only; no color or geometry transitions |
| 18 | **Variant-Specific Mappings** | None (single visual form) |
| 19 | **Size-Specific Mappings** | Fixed / content-intrinsic (no `size` prop) |
| 20 | **Light Theme Mappings** | N/A (non-visual; passes child theme tokens unchanged) |
| 21 | **Dark Theme Mappings** | N/A (non-visual; passes child theme tokens unchanged) |
| 22 | **Web-Specific Mappings** | Element resize observer telemetry primitive (`0` own visual tokens). (`@evra-ui/react` client/SSR safe boundary) |
| 23 | **React Native-Specific Mappings** | Element resize observer telemetry primitive (`0` own visual tokens). (`@evra-ui/native` pure React/RN hook context) |
| 24 | **Accessibility Dependencies** | `PLR-006`, `NFR-003` |
| 25 | **Contrast Requirements** | N/A (non-visual primitive emits zero foreground/background paint pixels) |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/08-infrastructure/EVRA-COMP-153-resize-observer-box.md) (`EVRA-DOC-547`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | None |
| 28 | **Mapping Validation Status** | `VALIDATED_NON_VISUAL` |

## <a id="evra-comp-154"></a>`EVRA-COMP-154` — `ViewportSentinel`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-154` |
| 2 | **Component Name** | `ViewportSentinel` |
| 3 | **Domain** | `08-infrastructure` |
| 4 | **Category** | `CAT-050` — Responsive & Capability Primitives |
| 5 | **Architecture Classification (`ADR-003`)** | `HEADLESS_AND_STYLED` |
| 6 | **Platform Coverage (`DOC-151`)** | `WEB_PRIMARY_NATIVE_ADAPTED` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 0`)** | None (non-visual wrapper) |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | None (`0` painted colors) |
| 10 | **Typography Token Mappings** | None (`0` rendered text styles owned directly) |
| 11 | **Spacing Token Mappings** | None |
| 12 | **Sizing Token Mappings** | None |
| 13 | **Radius Mappings** | None |
| 14 | **Border Mappings** | None |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | None (instantaneous) |
| 17 | **Interactive State Mappings** | **Default / Active**: Non-visual coordination state only; no color or geometry transitions |
| 18 | **Variant-Specific Mappings** | None (single visual form) |
| 19 | **Size-Specific Mappings** | Fixed / content-intrinsic (no `size` prop) |
| 20 | **Light Theme Mappings** | N/A (non-visual; passes child theme tokens unchanged) |
| 21 | **Dark Theme Mappings** | N/A (non-visual; passes child theme tokens unchanged) |
| 22 | **Web-Specific Mappings** | Intersection / viewport visibility sentinel observer (`0` own visual tokens). (DOM/window APIs) |
| 23 | **React Native-Specific Mappings** | Intersection / viewport visibility sentinel observer (`0` own visual tokens). (RN Accessibility/Focus/Responder adaptation without DOM calls) |
| 24 | **Accessibility Dependencies** | `PLR-006`, `NFR-003` |
| 25 | **Contrast Requirements** | N/A (non-visual primitive emits zero foreground/background paint pixels) |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/08-infrastructure/EVRA-COMP-154-viewport-sentinel.md) (`EVRA-DOC-548`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | None |
| 28 | **Mapping Validation Status** | `VALIDATED_NON_VISUAL` |

## <a id="evra-comp-155"></a>`EVRA-COMP-155` — `OutsidePressDetector`

| # | Mapping Dimension | Specification |
|---:|---|---|
| 1 | **Component ID** | `EVRA-COMP-155` |
| 2 | **Component Name** | `OutsidePressDetector` |
| 3 | **Domain** | `08-infrastructure` |
| 4 | **Category** | `CAT-050` — Responsive & Capability Primitives |
| 5 | **Architecture Classification (`ADR-003`)** | `STYLED_WITH_BASIC_BEHAVIOR` |
| 6 | **Platform Coverage (`DOC-151`)** | `SHARED_CONTRACT_WEB_NATIVE` |
| 7 | **Layer 2 Semantic Token Dependencies (`Count: 0`)** | None (non-visual wrapper) |
| 8 | **Layer 3 Component Token Definitions** | None (consumes Layer 2 semantic roles directly without redundant Layer 3 wrappers) |
| 9 | **Color Token Mappings** | None (`0` painted colors) |
| 10 | **Typography Token Mappings** | None (`0` rendered text styles owned directly) |
| 11 | **Spacing Token Mappings** | None |
| 12 | **Sizing Token Mappings** | None |
| 13 | **Radius Mappings** | None |
| 14 | **Border Mappings** | None |
| 15 | **Elevation & Z-Index Mappings** | None (`elevation.0` / unlayered) |
| 16 | **Motion Token Mappings** | None (instantaneous) |
| 17 | **Interactive State Mappings** | **Default / Active**: Non-visual coordination state only; no color or geometry transitions |
| 18 | **Variant-Specific Mappings** | None (single visual form) |
| 19 | **Size-Specific Mappings** | Fixed / content-intrinsic (no `size` prop) |
| 20 | **Light Theme Mappings** | N/A (non-visual; passes child theme tokens unchanged) |
| 21 | **Dark Theme Mappings** | N/A (non-visual; passes child theme tokens unchanged) |
| 22 | **Web-Specific Mappings** | Pointer/press outside-boundary detector (`0` own visual tokens). (`@evra-ui/react` client/SSR safe boundary) |
| 23 | **React Native-Specific Mappings** | Pointer/press outside-boundary detector (`0` own visual tokens). (`@evra-ui/native` pure React/RN hook context) |
| 24 | **Accessibility Dependencies** | `PLR-006`, `NFR-003` |
| 25 | **Contrast Requirements** | N/A (non-visual primitive emits zero foreground/background paint pixels) |
| 26 | **Source Specification References** | [EVRA-COMP Spec](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/08-infrastructure/EVRA-COMP-155-outside-press-detector.md) (`EVRA-DOC-549`, `v0.3.0`; subcomponents: `None` *(single monolithic component surface)*) |
| 27 | **Unresolved Issues** | None |
| 28 | **Mapping Validation Status** | `VALIDATED_NON_VISUAL` |

