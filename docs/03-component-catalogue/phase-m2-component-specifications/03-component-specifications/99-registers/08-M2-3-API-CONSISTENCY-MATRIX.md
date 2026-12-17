# Phase 04 M2.3 — Cross-Component API Consistency Matrix (`155` Specs)

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-560` |
| **Title** | Phase 04 M2.3 — Cross-Component API Consistency Matrix (`155` Specs) |
| **Version** | `1.0.0` |
| **Status** | `READY_FOR_REVIEW` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Component API Governance Architect |
| **Reviewer** | `Ezhil` *(Maintainer Review Gate)* |
| **Purpose** | Audit and lock cross-library naming symmetry, event signatures, controlled/uncontrolled trios, polymorphism boundaries, styling customization extension points, and explicitly documented justified exceptions across all `155` component specifications. |
| **Scope** | All `155` components (`EVRA-COMP-001`–`155`) grouped by shared pattern conventions. |
| **Related Documents** | [09-M2-3-ENHANCEMENT-GOVERNANCE-AND-METHODOLOGY.md](../00-governance/09-M2-3-ENHANCEMENT-GOVERNANCE-AND-METHODOLOGY.md), [09-M2-3-RISK-AND-PROPOSED-DECISION-REGISTER.md](./09-M2-3-RISK-AND-PROPOSED-DECISION-REGISTER.md) |

---

## 1. Library-Wide API Conventions & Verified Alignment

| API Pattern / Prop Family | Standardized EVRA UI Contract | Applicable Component Scope | Verified Compliance | Justified Intentional Exceptions (Documented) |
|---|---|---|---|---|
| **`size`** | Discrete token literal subset from `'xs' \| 'sm' \| 'md' \| 'lg' \| 'xl'` | Sized primitives, inputs, avatars, badges, overlays | `100%` | Non-sized infrastructure guards (`FocusScope`, `Portal`, `ScrollLock`) & pure spacers cleanly omit `size` rather than forcing dead props |
| **`variant` vs `color`/`status`** | `variant` controls chrome treatment (`solid`, `outline`, `soft`, `ghost`, `subtle`); `color`/`status` separates semantic palette | Action buttons, badges, tags, chips, inputs, feedback cards | `100%` | Semantic alert regions (`Alert`, `Banner`, `Toast`) use `status` (`info`/`success`/`warning`/`danger`) paired with `A11Y-002` icons |
| **`disabled` & `loading` (`FR-010`)** | Suppresses all interactive clicks, presses, value edits, and submissions synchronously; drives ARIA `aria-disabled`/`aria-busy` & RN `accessibilityState` | All interactive `C2`–`C5` controls | `100%` | Pure `C1` presentational boxes/typography omit `disabled`; action-safe `AlertDialog` blocks overlay dismissal cleanly on `closeOnOverlayClick={false}` |
| **Controlled / Uncontrolled Trio (`CBR-003`)** | Value inputs (`value`/`defaultValue`/`onChange` or `onValueChange`); toggles (`checked`/`defaultChecked`/`onCheckedChange`, `pressed`/`defaultPressed`/`onPressedChange`); overlays (`open`/`defaultOpen`/`onOpenChange`) | All `C3`–`C5` stateful components | `100%` | `DataTable`/`VirtualList` accept direct controlled `data`/`items` arrays; `default*` props remain immutable post-mount |
| **Platform Events (`ADR-007`, `CBR-005`)** | Web: DOM `onClick` / `React.ChangeEvent`; Native: `Pressable` `onPress` / `TextInput` `onChangeText` / `Modal` `onRequestClose` | Shared interactive controls (`136` + `15` adapted) | `100%` | Text fields (`Input`, `Textarea`, `SearchInput`) expose `onChangeText` on both Web & Native as ergonomic normalized callback alongside Web DOM `onChange`; `WEB_ONLY` (`120`, `146`, `149`, `151`) omit Native completely |
| **Polymorphism & Refs (`ADR-007`, `CBR-009`–`011`)** | Bounded `as` element unions (`Box`, `Typography`, `Card`, `VisuallyHidden`) or `asChild` trigger delegation; ref forwards cleanly to root DOM element / RN `View`/`Text`/`TextInput` | Layout & interactive triggers | `100%` | `Kbd` (`<kbd>`) forbids `as` tag replacement to protect strict HTML keyboard semantics |
| **Compound Subparts (`EVRA-DOC-149`, `370`)** | Dual export pattern (`Parent.Subpart` + `ParentSubpart`) + explicit `*Props` interfaces + detached `CBR-012` Error | All `7` frozen compound parents (`EVRA-DOC-370`) + internal composite families (`Select`, `Tabs`, `Menu`, `Dialog`, `Accordion`, `Table`) | `100%` | Single monolithic controls (`Badge`, `Spinner`, `Spacer`) cleanly omit compound wrappers |
| **Styling Extension (`ADR-004`, `005`, `007`)** | Web: `className` + `--evra-<slug>-*` CSS custom properties inside `@layer evra`; Native: `style` (`StyleProp<ViewStyle \| TextStyle>`) + `ThemeProvider`; `sx` prop strictly banned everywhere | All `155` specifications | `100%` | Zero CSS styling tokens emitted on pure behavior infra (`FocusScope`, `OutsidePressDetector`, `ScrollLock`, `ClientOnly`) |
