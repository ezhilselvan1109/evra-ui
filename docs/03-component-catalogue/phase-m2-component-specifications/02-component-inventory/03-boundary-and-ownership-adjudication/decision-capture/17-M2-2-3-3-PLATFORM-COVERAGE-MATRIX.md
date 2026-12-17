# Phase 03 M2.2.3.3 — Reconciled Platform Coverage Matrix (`155` `IN_SCOPE`)

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-324` |
| **Title** | Phase 03 M2.2.3.3 — Reconciled Platform Coverage Matrix (`155` `IN_SCOPE`) |
| **Version** | `1.0.0` |
| **Status** | `IN_REVIEW` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Cross-Platform Architect (Web & Native) |
| **Reviewer** | `Ezhil` *(Maintainer — `APPROVED — ALL REMAINING PHASE 03 MILESTONES`, `2026-12-17`)* |
| **Approval Status** | `DECISIONS_CAPTURED_AWAITING_M2234_VERIFICATION` |
| **Source References** | `EVRA-DOC-151`, `EVRA-ADR-001`, `EVRA-ADR-005`, `EVRA-ADR-009`, `EVRA-DOC-297` |
| **Related Documents** | [16-M2-2-3-3-ARCHITECTURE-CLASSIFICATION-MATRIX.md](./16-M2-2-3-3-ARCHITECTURE-CLASSIFICATION-MATRIX.md) |
| **Scope** | Final `EVRA-DOC-151` platform coverage across all `155` `IN_SCOPE` components (`DEC-M223-Q42 = WEB_ONLY` finalized). |
| **Purpose** | Ensure Web DOM/SSR isolation and RN Native parity boundaries remain clear. |

## Change History

| Version | Date | Author | Summary of Change | Approval Status |
|---|---|---|---|---|
| `1.0.0` | `2026-12-17` | Cross-Platform Architect (Web & Native) | Captured Maintainer-authorized M2.2.3.3 decisions & reconciled `207` candidates atop `eb0f3a9` (`0` canonical IDs allocated). | `IN_REVIEW` |

---

## 1. Final `IN_SCOPE` Platform Distribution (`155` Canonical Components)

* **`SHARED_CONTRACT_WEB_NATIVE`:** **`136`** | **`WEB_PRIMARY_NATIVE_ADAPTED`:** **`15`** | **`WEB_ONLY`:** **`4`** (`CAND-161 Kbd`, `CAND-195 SkipLink`, `CAND-199 ClientOnly`, `CAND-202 ThemeInitScript`) | **`NATIVE_ONLY`:** **`0`**.

---

## 2. Per-Component Platform Assignment (`155` `IN_SCOPE`)

| Cand ID | Component Name | `CAT-ID` | Platform Coverage | Package Dependencies | Decision Ref |
|---|---|---|---|---|---|
| `CAND-001` | `Box` | `CAT-001` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/tokens`, `@evra-ui/theme`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-002` | `Stack` | `CAT-001` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/tokens`, `@evra-ui/theme`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-005` | `Flex` | `CAT-001` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/tokens`, `@evra-ui/theme`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-007` | `Spacer` | `CAT-001` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/tokens`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-008` | `AspectRatio` | `CAT-001` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-009` | `Typography` | `CAT-002` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/tokens`, `@evra-ui/theme`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-011` | `Heading` | `CAT-002` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/tokens`, `@evra-ui/theme`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-014` | `InlineCode` | `CAT-002` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/tokens`, `@evra-ui/theme`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-015` | `Blockquote` | `CAT-002` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/tokens`, `@evra-ui/theme`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-016` | `HighlightText` | `CAT-002` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/tokens`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-017` | `Button` | `CAT-003` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/tokens`, `@evra-ui/theme`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-018` | `IconButton` | `CAT-003` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/tokens`, `@evra-ui/theme`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-019` | `ToggleButton` | `CAT-003` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/tokens`, `@evra-ui/theme`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-020` | `ButtonGroup` | `CAT-003` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/tokens`, `@evra-ui/theme`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-021` | `SplitButton` | `CAT-003` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`, `@evra-ui/theme`` | `DEC-M223-Q43` |
| `CAND-022` | `Icon` | `CAT-004` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/tokens`, `@evra-ui/theme`; optional peer `react-native-svg`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-024` | `Divider` | `CAT-005` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/tokens`, `@evra-ui/theme`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-027` | `Surface` | `CAT-006` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/tokens`, `@evra-ui/theme`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-030` | `Form` | `CAT-007` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/tokens`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-031` | `FormField` | `CAT-007` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/tokens`, `@evra-ui/theme`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-033` | `FormLabel` | `CAT-007` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/tokens`, `@evra-ui/theme`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-034` | `FormHelperText` | `CAT-007` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/tokens`, `@evra-ui/theme`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-035` | `FormErrorMessage` | `CAT-007` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/tokens`, `@evra-ui/theme`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-036` | `Fieldset` | `CAT-007` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/tokens`, `@evra-ui/theme`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-037` | `Input` | `CAT-008` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/tokens`, `@evra-ui/theme`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-038` | `TextField` | `CAT-008` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/tokens`, `@evra-ui/theme`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-039` | `Textarea` | `CAT-008` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/tokens`, `@evra-ui/theme`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-040` | `PasswordInput` | `CAT-008` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/tokens`, `@evra-ui/theme`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-041` | `SearchInput` | `CAT-008` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/tokens`, `@evra-ui/theme`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-042` | `MaskedInput` | `CAT-008` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-043` | `NumberInput` | `CAT-009` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`, `@evra-ui/theme`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-044` | `Slider` | `CAT-009` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`, `@evra-ui/theme`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-046` | `Rating` | `CAT-009` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`, `@evra-ui/theme`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-047` | `Checkbox` | `CAT-010` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`, `@evra-ui/theme`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-048` | `CheckboxGroup` | `CAT-010` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/tokens`, `@evra-ui/theme`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-049` | `Radio` | `CAT-010` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`, `@evra-ui/theme`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-050` | `RadioGroup` | `CAT-010` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`, `@evra-ui/theme`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-051` | `Switch` | `CAT-010` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`, `@evra-ui/theme`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-052` | `Select` | `CAT-011` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`, `@evra-ui/theme`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-053` | `Option` | `CAT-011` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/tokens`` | `DEC-M223-Q09` |
| `CAND-054` | `Autocomplete` | `CAT-011` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`, `@evra-ui/theme`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-055` | `Combobox` | `CAT-011` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`, `@evra-ui/theme`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-057` | `DatePicker` | `CAT-012` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`, `@evra-ui/theme`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-058` | `DateRangePicker` | `CAT-012` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-059` | `TimePicker` | `CAT-012` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-060` | `DateTimePicker` | `CAT-012` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-061` | `DateField` | `CAT-012` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-062` | `FileUpload` | `CAT-013` | `WEB_PRIMARY_NATIVE_ADAPTED` | ``@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`, `@evra-ui/theme`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-063` | `Dropzone` | `CAT-013` | `WEB_PRIMARY_NATIVE_ADAPTED` | ``@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-066` | `PinInput` | `CAT-014` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-068` | `TagInput` | `CAT-014` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`, `@evra-ui/theme`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-069` | `ColorInput` | `CAT-014` | `WEB_PRIMARY_NATIVE_ADAPTED` | ``@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-070` | `Link` | `CAT-015` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/tokens`, `@evra-ui/theme`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-071` | `NavBar` | `CAT-015` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`, `@evra-ui/theme`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-072` | `NavRail` | `CAT-015` | `WEB_PRIMARY_NATIVE_ADAPTED` | ``@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-073` | `BottomNavBar` | `CAT-015` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`, `@evra-ui/theme`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-074` | `Tabs` | `CAT-016` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`, `@evra-ui/theme`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-075` | `SegmentedControl` | `CAT-016` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`, `@evra-ui/theme`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-076` | `Breadcrumbs` | `CAT-016` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/tokens`, `@evra-ui/theme`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-077` | `Stepper` | `CAT-016` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`, `@evra-ui/theme`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-078` | `Menu` | `CAT-017` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`, `@evra-ui/theme`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-079` | `ContextMenu` | `CAT-017` | `WEB_PRIMARY_NATIVE_ADAPTED` | ``@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-081` | `Pagination` | `CAT-017` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`, `@evra-ui/theme`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-082` | `Avatar` | `CAT-018` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/tokens`, `@evra-ui/theme`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-083` | `AvatarGroup` | `CAT-018` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/tokens`, `@evra-ui/theme`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-084` | `Badge` | `CAT-018` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/tokens`, `@evra-ui/theme`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-086` | `Tag` | `CAT-018` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/tokens`, `@evra-ui/theme`, `@evra-ui/core`` | `DEC-M223-Q16` |
| `CAND-087` | `Chip` | `CAT-018` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/tokens`, `@evra-ui/theme`` | `DEC-M223-Q16` |
| `CAND-088` | `Card` | `CAT-019` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/tokens`, `@evra-ui/theme`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-089` | `StatCard` | `CAT-019` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/tokens`, `@evra-ui/theme`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-090` | `Accordion` | `CAT-019` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`, `@evra-ui/theme`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-091` | `Collapsible` | `CAT-019` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-093` | `List` | `CAT-020` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/tokens`, `@evra-ui/theme`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-094` | `DescriptionList` | `CAT-020` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/tokens`, `@evra-ui/theme`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-095` | `TreeView` | `CAT-020` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`, `@evra-ui/theme`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-096` | `Timeline` | `CAT-020` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/tokens`, `@evra-ui/theme`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-097` | `Table` | `CAT-021` | `WEB_PRIMARY_NATIVE_ADAPTED` | ``@evra-ui/tokens`, `@evra-ui/theme`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-098` | `DataTable` | `CAT-021` | `WEB_PRIMARY_NATIVE_ADAPTED` | ``@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`, `@evra-ui/theme`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-099` | `Image` | `CAT-022` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/tokens`, `@evra-ui/theme`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-100` | `Carousel` | `CAT-022` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`, `@evra-ui/theme`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-101` | `ImageGallery` | `CAT-022` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-103` | `ChartContainer` | `CAT-023` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`, `@evra-ui/theme`; optional peer `react-native-svg`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-104` | `BarChart` | `CAT-023` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`; optional `react-native-svg`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-105` | `LineChart` | `CAT-023` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`; optional `react-native-svg`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-106` | `AreaChart` | `CAT-023` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`; optional `react-native-svg`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-107` | `PieChart` | `CAT-023` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`; optional `react-native-svg`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-108` | `Sparkline` | `CAT-023` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/tokens`; optional `react-native-svg`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-110` | `Alert` | `CAT-024` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/tokens`, `@evra-ui/theme`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-111` | `Banner` | `CAT-024` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/tokens`, `@evra-ui/theme`, `@evra-ui/core`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-113` | `Toast` | `CAT-025` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`, `@evra-ui/theme`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-115` | `ToastProvider` | `CAT-025` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-117` | `Spinner` | `CAT-026` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/tokens`, `@evra-ui/theme`, `@evra-ui/core`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-118` | `Progress` | `CAT-026` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/tokens`, `@evra-ui/theme`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-121` | `Skeleton` | `CAT-026` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/tokens`, `@evra-ui/theme`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-122` | `LoadingOverlay` | `CAT-026` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/tokens`, `@evra-ui/theme`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-123` | `Dialog` | `CAT-027` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`, `@evra-ui/theme`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-124` | `AlertDialog` | `CAT-027` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`, `@evra-ui/theme`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-125` | `Tooltip` | `CAT-028` | `WEB_PRIMARY_NATIVE_ADAPTED` | ``@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`, `@evra-ui/theme`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-126` | `Popover` | `CAT-028` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`, `@evra-ui/theme`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-128` | `EmptyState` | `CAT-029` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/tokens`, `@evra-ui/theme`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-129` | `ErrorFallback` | `CAT-029` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/tokens`, `@evra-ui/theme`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-131` | `AppShell` | `CAT-030` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`, `@evra-ui/theme`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-132` | `Grid` | `CAT-031` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/tokens`, `@evra-ui/theme`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-134` | `MasonryGrid` | `CAT-031` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/tokens`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-136` | `SplitPane` | `CAT-032` | `WEB_PRIMARY_NATIVE_ADAPTED` | ``@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`, `@evra-ui/theme`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-138` | `Drawer` | `CAT-033` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`, `@evra-ui/theme`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-140` | `BottomSheet` | `CAT-033` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`, `@evra-ui/theme`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-141` | `ActionSheet` | `CAT-033` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`, `@evra-ui/theme`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-142` | `ScrollArea` | `CAT-034` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`, `@evra-ui/theme`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-143` | `VirtualList` | `CAT-034` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-145` | `StickyHeaderSection` | `CAT-034` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/tokens`, `@evra-ui/theme`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-146` | `Container` | `CAT-035` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/tokens`, `@evra-ui/theme`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-147` | `SafeAreaContainer` | `CAT-035` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/tokens`, `@evra-ui/theme`; optional RN `react-native-safe-area-context`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-148` | `MasterDetailLayout` | `CAT-035` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`, `@evra-ui/theme`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-150` | `Calendar` | `CAT-036` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`, `@evra-ui/theme`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-153` | `TimeClock` | `CAT-036` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`, `@evra-ui/theme`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-155` | `EventCalendar` | `CAT-037` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`, `@evra-ui/theme`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-159` | `TimeSlotPicker` | `CAT-037` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-160` | `CommandPalette` | `CAT-038` | `WEB_PRIMARY_NATIVE_ADAPTED` | ``@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`, `@evra-ui/theme`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-161` | `Kbd` | `CAT-038` | `WEB_ONLY` | ``@evra-ui/tokens`, `@evra-ui/theme`` | `DEC-M223-Q42` |
| `CAND-163` | `MarkdownEditor` | `CAT-039` | `WEB_PRIMARY_NATIVE_ADAPTED` | ``@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-164` | `MarkdownRenderer` | `CAT-039` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/tokens`, `@evra-ui/theme`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-165` | `CodeBlock` | `CAT-040` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/tokens`, `@evra-ui/theme`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-166` | `DiffViewer` | `CAT-040` | `WEB_PRIMARY_NATIVE_ADAPTED` | ``@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-167` | `JsonInspector` | `CAT-040` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-169` | `SortableList` | `CAT-041` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`, `@evra-ui/theme`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-171` | `FilterBar` | `CAT-042` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-172` | `FacetedFilterGroup` | `CAT-042` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-174` | `SortSelector` | `CAT-042` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-175` | `Tour` | `CAT-043` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`, `@evra-ui/theme`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-177` | `OnboardingChecklist` | `CAT-043` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/tokens`, `@evra-ui/theme`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-178` | `FeatureBeacon` | `CAT-043` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/tokens`, `@evra-ui/theme`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-179` | `ThemeProvider` | `CAT-044` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/tokens`, `@evra-ui/theme`, `@evra-ui/headless-web`, `@evra-ui/native/headless`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-180` | `EvraProvider` | `CAT-044` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/theme`, `@evra-ui/headless-web`, `@evra-ui/native/headless`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-181` | `DirectionProvider` | `CAT-044` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-182` | `ReducedMotionProvider` | `CAT-044` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-183` | `Portal` | `CAT-045` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-184` | `PortalHost` | `CAT-045` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-185` | `Overlay` | `CAT-045` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/tokens`, `@evra-ui/theme`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-188` | `FocusScope` | `CAT-046` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-189` | `RovingFocusGroup` | `CAT-046` | `WEB_PRIMARY_NATIVE_ADAPTED` | ``@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-190` | `DismissableLayer` | `CAT-046` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-191` | `ScrollLock` | `CAT-046` | `WEB_PRIMARY_NATIVE_ADAPTED` | ``@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-192` | `VisuallyHidden` | `CAT-047` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/tokens`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-193` | `LiveRegion` | `CAT-047` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-195` | `SkipLink` | `CAT-047` | `WEB_ONLY` | ``@evra-ui/tokens`, `@evra-ui/theme`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-196` | `FloatingAnchor` | `CAT-048` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-197` | `Positioner` | `CAT-048` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-199` | `ClientOnly` | `CAT-049` | `WEB_ONLY` | ``@evra-ui/core`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-201` | `ErrorBoundary` | `CAT-049` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-202` | `ThemeInitScript` | `CAT-049` | `WEB_ONLY` | ``@evra-ui/theme`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-203` | `BreakpointShow` | `CAT-050` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/theme`, `@evra-ui/tokens`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-205` | `ResizeObserverBox` | `CAT-050` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-206` | `ViewportSentinel` | `CAT-050` | `WEB_PRIMARY_NATIVE_ADAPTED` | ``@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-207` | `OutsidePressDetector` | `CAT-050` | `SHARED_CONTRACT_WEB_NATIVE` | ``@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`` | `DEC-M223-Q35` |
