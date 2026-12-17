# Phase 03 M2.2.5 — Final Package Ownership & Dependency Matrix

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-376` |
| **Title** | Phase 03 M2.2.5 — Final Package Ownership & Dependency Matrix |
| **Version** | `1.0.0` |
| **Status** | `APPROVED` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Approved Date** | `2026-12-17` |
| **Approved By** | `Ezhil` *(Maintainer — `APPROVE_M2_2_5` / `APPROVED — ALL REMAINING PHASE 03 MILESTONES`)* |
| **Owner** | Package & Monorepo Architect |
| **Reviewer** | `Ezhil` *(Maintainer)* |
| **Approval Status** | `APPROVED` |
| **Baseline State** | `FROZEN` *(v1.0.0 Canonical Inventory Baseline)* |
| **Source References** | `EVRA-ADR-001`, `EVRA-ADR-002`, `EVRA-ADR-009`, `EVRA-DOC-356` |
| **Related Documents** | [13-M2-2-5-FINAL-PUBLIC-API-OWNERSHIP-MATRIX.md](./13-M2-2-5-FINAL-PUBLIC-API-OWNERSHIP-MATRIX.md) |
| **Scope** | Locks acyclic package ownership across `@evra-ui/tokens`, `theme`, `core`, `headless-web`, `react`, `native`, & `icons`. |
| **Purpose** | Enforce dependency layering ahead of implementation. |

## Change History

| Version | Date | Author | Summary of Change | Approval Status |
|---|---|---|---|---|
| `1.0.0` | `2026-12-17` | Package & Monorepo Architect | Established frozen v1.0.0 canonical component inventory baseline atop M2.2.4 SHA `3c1a7673fc0c2f6b4e92733adf2f178d52f9601e`. | `APPROVED` |

---

## 1. Package Ownership & Dependencies (`EVRA-COMP-001`–`155`)

| Comp ID | Component Name | Package Owner | Internal Dependencies |
|---|---|---|---|
| `EVRA-COMP-001` | `Box` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/tokens`, `@evra-ui/theme` |
| `EVRA-COMP-002` | `Stack` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/tokens`, `@evra-ui/theme` |
| `EVRA-COMP-003` | `Flex` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/tokens`, `@evra-ui/theme` |
| `EVRA-COMP-004` | `Spacer` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/tokens` |
| `EVRA-COMP-005` | `AspectRatio` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core` |
| `EVRA-COMP-006` | `Typography` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/tokens`, `@evra-ui/theme` |
| `EVRA-COMP-007` | `Heading` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/tokens`, `@evra-ui/theme` |
| `EVRA-COMP-008` | `InlineCode` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/tokens`, `@evra-ui/theme` |
| `EVRA-COMP-009` | `Blockquote` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/tokens`, `@evra-ui/theme` |
| `EVRA-COMP-010` | `HighlightText` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/tokens` |
| `EVRA-COMP-011` | `Button` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/tokens`, `@evra-ui/theme` |
| `EVRA-COMP-012` | `IconButton` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/tokens`, `@evra-ui/theme` |
| `EVRA-COMP-013` | `ToggleButton` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/tokens`, `@evra-ui/theme` |
| `EVRA-COMP-014` | `ButtonGroup` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/tokens`, `@evra-ui/theme` |
| `EVRA-COMP-015` | `SplitButton` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`, `@evra-ui/theme` |
| `EVRA-COMP-016` | `Icon` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/tokens`, `@evra-ui/theme`; optional peer `react-native-svg` |
| `EVRA-COMP-017` | `Divider` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/tokens`, `@evra-ui/theme` |
| `EVRA-COMP-018` | `Surface` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/tokens`, `@evra-ui/theme` |
| `EVRA-COMP-019` | `Form` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/tokens` |
| `EVRA-COMP-020` | `FormField` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/tokens`, `@evra-ui/theme` |
| `EVRA-COMP-021` | `FormLabel` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/tokens`, `@evra-ui/theme` |
| `EVRA-COMP-022` | `FormHelperText` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/tokens`, `@evra-ui/theme` |
| `EVRA-COMP-023` | `FormErrorMessage` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/tokens`, `@evra-ui/theme` |
| `EVRA-COMP-024` | `Fieldset` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/tokens`, `@evra-ui/theme` |
| `EVRA-COMP-025` | `Input` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/tokens`, `@evra-ui/theme` |
| `EVRA-COMP-026` | `TextField` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/tokens`, `@evra-ui/theme` |
| `EVRA-COMP-027` | `Textarea` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/tokens`, `@evra-ui/theme` |
| `EVRA-COMP-028` | `PasswordInput` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/tokens`, `@evra-ui/theme` |
| `EVRA-COMP-029` | `SearchInput` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/tokens`, `@evra-ui/theme` |
| `EVRA-COMP-030` | `MaskedInput` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens` |
| `EVRA-COMP-031` | `NumberInput` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`, `@evra-ui/theme` |
| `EVRA-COMP-032` | `Slider` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`, `@evra-ui/theme` |
| `EVRA-COMP-033` | `Rating` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`, `@evra-ui/theme` |
| `EVRA-COMP-034` | `Checkbox` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`, `@evra-ui/theme` |
| `EVRA-COMP-035` | `CheckboxGroup` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/tokens`, `@evra-ui/theme` |
| `EVRA-COMP-036` | `Radio` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`, `@evra-ui/theme` |
| `EVRA-COMP-037` | `RadioGroup` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`, `@evra-ui/theme` |
| `EVRA-COMP-038` | `Switch` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`, `@evra-ui/theme` |
| `EVRA-COMP-039` | `Select` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`, `@evra-ui/theme` |
| `EVRA-COMP-040` | `Option` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/tokens` |
| `EVRA-COMP-041` | `Autocomplete` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`, `@evra-ui/theme` |
| `EVRA-COMP-042` | `Combobox` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`, `@evra-ui/theme` |
| `EVRA-COMP-043` | `DatePicker` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`, `@evra-ui/theme` |
| `EVRA-COMP-044` | `DateRangePicker` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens` |
| `EVRA-COMP-045` | `TimePicker` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens` |
| `EVRA-COMP-046` | `DateTimePicker` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens` |
| `EVRA-COMP-047` | `DateField` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens` |
| `EVRA-COMP-048` | `FileUpload` | @evra-ui/react + @evra-ui/native (Web-Primary) | `@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`, `@evra-ui/theme` |
| `EVRA-COMP-049` | `Dropzone` | @evra-ui/react + @evra-ui/native (Web-Primary) | `@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens` |
| `EVRA-COMP-050` | `PinInput` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens` |
| `EVRA-COMP-051` | `TagInput` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`, `@evra-ui/theme` |
| `EVRA-COMP-052` | `ColorInput` | @evra-ui/react + @evra-ui/native (Web-Primary) | `@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens` |
| `EVRA-COMP-053` | `Link` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/tokens`, `@evra-ui/theme` |
| `EVRA-COMP-054` | `NavBar` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`, `@evra-ui/theme` |
| `EVRA-COMP-055` | `NavRail` | @evra-ui/react + @evra-ui/native (Web-Primary) | `@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens` |
| `EVRA-COMP-056` | `BottomNavBar` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`, `@evra-ui/theme` |
| `EVRA-COMP-057` | `Tabs` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`, `@evra-ui/theme` |
| `EVRA-COMP-058` | `SegmentedControl` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`, `@evra-ui/theme` |
| `EVRA-COMP-059` | `Breadcrumbs` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/tokens`, `@evra-ui/theme` |
| `EVRA-COMP-060` | `Stepper` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`, `@evra-ui/theme` |
| `EVRA-COMP-061` | `Menu` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`, `@evra-ui/theme` |
| `EVRA-COMP-062` | `ContextMenu` | @evra-ui/react + @evra-ui/native (Web-Primary) | `@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens` |
| `EVRA-COMP-063` | `Pagination` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`, `@evra-ui/theme` |
| `EVRA-COMP-064` | `Avatar` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/tokens`, `@evra-ui/theme` |
| `EVRA-COMP-065` | `AvatarGroup` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/tokens`, `@evra-ui/theme` |
| `EVRA-COMP-066` | `Badge` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/tokens`, `@evra-ui/theme` |
| `EVRA-COMP-067` | `Tag` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/tokens`, `@evra-ui/theme`, `@evra-ui/core` |
| `EVRA-COMP-068` | `Chip` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/tokens`, `@evra-ui/theme` |
| `EVRA-COMP-069` | `Card` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/tokens`, `@evra-ui/theme` |
| `EVRA-COMP-070` | `StatCard` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/tokens`, `@evra-ui/theme` |
| `EVRA-COMP-071` | `Accordion` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`, `@evra-ui/theme` |
| `EVRA-COMP-072` | `Collapsible` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens` |
| `EVRA-COMP-073` | `List` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/tokens`, `@evra-ui/theme` |
| `EVRA-COMP-074` | `DescriptionList` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/tokens`, `@evra-ui/theme` |
| `EVRA-COMP-075` | `TreeView` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`, `@evra-ui/theme` |
| `EVRA-COMP-076` | `Timeline` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/tokens`, `@evra-ui/theme` |
| `EVRA-COMP-077` | `Table` | @evra-ui/react + @evra-ui/native (Web-Primary) | `@evra-ui/tokens`, `@evra-ui/theme` |
| `EVRA-COMP-078` | `DataTable` | @evra-ui/react + @evra-ui/native (Web-Primary) | `@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`, `@evra-ui/theme` |
| `EVRA-COMP-079` | `Image` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/tokens`, `@evra-ui/theme` |
| `EVRA-COMP-080` | `Carousel` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`, `@evra-ui/theme` |
| `EVRA-COMP-081` | `ImageGallery` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens` |
| `EVRA-COMP-082` | `ChartContainer` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`, `@evra-ui/theme`; optional peer `react-native-svg` |
| `EVRA-COMP-083` | `BarChart` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`; optional `react-native-svg` |
| `EVRA-COMP-084` | `LineChart` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`; optional `react-native-svg` |
| `EVRA-COMP-085` | `AreaChart` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`; optional `react-native-svg` |
| `EVRA-COMP-086` | `PieChart` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`; optional `react-native-svg` |
| `EVRA-COMP-087` | `Sparkline` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/tokens`; optional `react-native-svg` |
| `EVRA-COMP-088` | `Alert` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/tokens`, `@evra-ui/theme` |
| `EVRA-COMP-089` | `Banner` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/tokens`, `@evra-ui/theme`, `@evra-ui/core` |
| `EVRA-COMP-090` | `Toast` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`, `@evra-ui/theme` |
| `EVRA-COMP-091` | `ToastProvider` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless` |
| `EVRA-COMP-092` | `Spinner` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/tokens`, `@evra-ui/theme`, `@evra-ui/core` |
| `EVRA-COMP-093` | `Progress` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/tokens`, `@evra-ui/theme` |
| `EVRA-COMP-094` | `Skeleton` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/tokens`, `@evra-ui/theme` |
| `EVRA-COMP-095` | `LoadingOverlay` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/tokens`, `@evra-ui/theme` |
| `EVRA-COMP-096` | `Dialog` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`, `@evra-ui/theme` |
| `EVRA-COMP-097` | `AlertDialog` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`, `@evra-ui/theme` |
| `EVRA-COMP-098` | `Tooltip` | @evra-ui/react + @evra-ui/native (Web-Primary) | `@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`, `@evra-ui/theme` |
| `EVRA-COMP-099` | `Popover` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`, `@evra-ui/theme` |
| `EVRA-COMP-100` | `EmptyState` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/tokens`, `@evra-ui/theme` |
| `EVRA-COMP-101` | `ErrorFallback` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/tokens`, `@evra-ui/theme` |
| `EVRA-COMP-102` | `AppShell` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`, `@evra-ui/theme` |
| `EVRA-COMP-103` | `Grid` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/tokens`, `@evra-ui/theme` |
| `EVRA-COMP-104` | `MasonryGrid` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/tokens` |
| `EVRA-COMP-105` | `SplitPane` | @evra-ui/react + @evra-ui/native (Web-Primary) | `@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`, `@evra-ui/theme` |
| `EVRA-COMP-106` | `Drawer` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`, `@evra-ui/theme` |
| `EVRA-COMP-107` | `BottomSheet` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`, `@evra-ui/theme` |
| `EVRA-COMP-108` | `ActionSheet` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`, `@evra-ui/theme` |
| `EVRA-COMP-109` | `ScrollArea` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`, `@evra-ui/theme` |
| `EVRA-COMP-110` | `VirtualList` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens` |
| `EVRA-COMP-111` | `StickyHeaderSection` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/tokens`, `@evra-ui/theme` |
| `EVRA-COMP-112` | `Container` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/tokens`, `@evra-ui/theme` |
| `EVRA-COMP-113` | `SafeAreaContainer` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/tokens`, `@evra-ui/theme`; optional RN `react-native-safe-area-context` |
| `EVRA-COMP-114` | `MasterDetailLayout` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`, `@evra-ui/theme` |
| `EVRA-COMP-115` | `Calendar` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`, `@evra-ui/theme` |
| `EVRA-COMP-116` | `TimeClock` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`, `@evra-ui/theme` |
| `EVRA-COMP-117` | `EventCalendar` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`, `@evra-ui/theme` |
| `EVRA-COMP-118` | `TimeSlotPicker` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens` |
| `EVRA-COMP-119` | `CommandPalette` | @evra-ui/react + @evra-ui/native (Web-Primary) | `@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`, `@evra-ui/theme` |
| `EVRA-COMP-120` | `Kbd` | @evra-ui/react (WEB_ONLY) | `@evra-ui/tokens`, `@evra-ui/theme` |
| `EVRA-COMP-121` | `MarkdownEditor` | @evra-ui/react + @evra-ui/native (Web-Primary) | `@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens` |
| `EVRA-COMP-122` | `MarkdownRenderer` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/tokens`, `@evra-ui/theme` |
| `EVRA-COMP-123` | `CodeBlock` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/tokens`, `@evra-ui/theme` |
| `EVRA-COMP-124` | `DiffViewer` | @evra-ui/react + @evra-ui/native (Web-Primary) | `@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens` |
| `EVRA-COMP-125` | `JsonInspector` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens` |
| `EVRA-COMP-126` | `SortableList` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`, `@evra-ui/theme` |
| `EVRA-COMP-127` | `FilterBar` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens` |
| `EVRA-COMP-128` | `FacetedFilterGroup` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens` |
| `EVRA-COMP-129` | `SortSelector` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens` |
| `EVRA-COMP-130` | `Tour` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless`, `@evra-ui/tokens`, `@evra-ui/theme` |
| `EVRA-COMP-131` | `OnboardingChecklist` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/tokens`, `@evra-ui/theme` |
| `EVRA-COMP-132` | `FeatureBeacon` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/tokens`, `@evra-ui/theme` |
| `EVRA-COMP-133` | `ThemeProvider` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/tokens`, `@evra-ui/theme`, `@evra-ui/headless-web`, `@evra-ui/native/headless` |
| `EVRA-COMP-134` | `EvraProvider` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/theme`, `@evra-ui/headless-web`, `@evra-ui/native/headless` |
| `EVRA-COMP-135` | `DirectionProvider` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core` |
| `EVRA-COMP-136` | `ReducedMotionProvider` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless` |
| `EVRA-COMP-137` | `Portal` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless` |
| `EVRA-COMP-138` | `PortalHost` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless` |
| `EVRA-COMP-139` | `Overlay` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/tokens`, `@evra-ui/theme` |
| `EVRA-COMP-140` | `FocusScope` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless` |
| `EVRA-COMP-141` | `RovingFocusGroup` | @evra-ui/react + @evra-ui/native (Web-Primary) | `@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless` |
| `EVRA-COMP-142` | `DismissableLayer` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless` |
| `EVRA-COMP-143` | `ScrollLock` | @evra-ui/react + @evra-ui/native (Web-Primary) | `@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless` |
| `EVRA-COMP-144` | `VisuallyHidden` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/tokens` |
| `EVRA-COMP-145` | `LiveRegion` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless` |
| `EVRA-COMP-146` | `SkipLink` | @evra-ui/react (WEB_ONLY) | `@evra-ui/tokens`, `@evra-ui/theme` |
| `EVRA-COMP-147` | `FloatingAnchor` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless` |
| `EVRA-COMP-148` | `Positioner` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless` |
| `EVRA-COMP-149` | `ClientOnly` | @evra-ui/react (WEB_ONLY) | `@evra-ui/core` |
| `EVRA-COMP-150` | `ErrorBoundary` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core` |
| `EVRA-COMP-151` | `ThemeInitScript` | @evra-ui/react (WEB_ONLY) | `@evra-ui/theme` |
| `EVRA-COMP-152` | `BreakpointShow` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/theme`, `@evra-ui/tokens` |
| `EVRA-COMP-153` | `ResizeObserverBox` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless` |
| `EVRA-COMP-154` | `ViewportSentinel` | @evra-ui/react + @evra-ui/native (Web-Primary) | `@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless` |
| `EVRA-COMP-155` | `OutsidePressDetector` | @evra-ui/core + @evra-ui/react + @evra-ui/native | `@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/native/headless` |
