# Phase 03 M2.2.3.1 — Reconciled 207-Candidate Boundary & Ownership Matrix

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-277` |
| **Title** | Phase 03 M2.2.3.1 — Reconciled 207-Candidate Boundary & Ownership Matrix |
| **Version** | `1.0.0` |
| **Status** | `IN_REVIEW` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Software Architect & Taxonomy Ownership Lead |
| **Reviewer** | Maintainer (`Ezhil` — Pending Independent Verification & Formal M2.2.3 Rulings) |
| **Purpose** | Reconcile all `207` candidates (`CAND-001`–`207`) to strict 1:1 deterministic primary category/parent targets eliminating all `6` dual-target ambiguities (`M2231-FND-002`) while keeping `0` canonical `EVRA-COMP-NNN` allocations. |
| **Scope** | `207` / `207` candidates across `50` categories (`CAT-001`–`050`); zero unresolved multi-target mappings. |
| **Related Documents** | [02-M2-2-3-1-SEVEN-FINDING-CLOSURE-MATRIX.md](./02-M2-2-3-1-SEVEN-FINDING-CLOSURE-MATRIX.md), [06-M2-2-3-1-DUPLICATE-AND-PRE-V1-ALIAS-REGISTER.md](./06-M2-2-3-1-DUPLICATE-AND-PRE-V1-ALIAS-REGISTER.md) |


---

## 1. Reconciled 207-Candidate Boundary & Single-Target Ownership Matrix

| Cand ID | Candidate Name | M2.2.2 Scope | Primary `CAT-ID` | Reconciled Role | Reconciled Deterministic Proposal *(Pending Maintainer)* | Q-Refs |
|---|---|---|---|---|---|---|
| `CAND-001` | `Box` | `IN_SCOPE` | `CAT-001` | `Standalone Component` | Retain `IN_SCOPE` canonical owner in `CAT-001` | `Q-M22-002` |
| `CAND-002` | `Stack` | `IN_SCOPE` | `CAT-001` | `Standalone Component` | Retain `IN_SCOPE` canonical owner in `CAT-001` | `Q-M22-001`, `Q-M22-026` |
| `CAND-003` | `HStack` | `NEEDS_DECISION` | `CAT-001` | `Zero-ID JSX Alias (`CAND-002`)` | `MERGE_AS_ALIAS` -> `CAND-002` `Stack` (`Q-M22-001`; optional `HStack` alias) | `Q-M22-001` |
| `CAND-004` | `VStack` | `NEEDS_DECISION` | `CAT-001` | `Zero-ID JSX Alias (`CAND-002`)` | `MERGE_AS_ALIAS` -> `CAND-002` `Stack` (`Q-M22-001`; optional `VStack` alias) | `Q-M22-001` |
| `CAND-005` | `Flex` | `PROPOSED` | `CAT-001` | `Standalone Component` | Retain `PROPOSED` in `CAT-001` | `Q-M22-002` |
| `CAND-006` | `Center` | `NEEDS_DECISION` | `CAT-001` | `Prop Preset (`CAND-005`)` | `MERGE_AS_ALIAS` -> `CAND-005` `Flex` (`Q-M22-002`, `M2231-FND-002`) | `Q-M22-002` |
| `CAND-007` | `Spacer` | `PROPOSED` | `CAT-001` | `Standalone Component` | Retain `PROPOSED` in `CAT-001` | `NONE` |
| `CAND-008` | `AspectRatio` | `PROPOSED` | `CAT-001` | `Standalone Component` | Retain `PROPOSED` in `CAT-001` | `Q-M22-017` |
| `CAND-009` | `Typography` | `IN_SCOPE` | `CAT-002` | `Standalone Component` | Retain `IN_SCOPE` canonical owner in `CAT-002` | `Q-M22-003` |
| `CAND-010` | `Text` | `NEEDS_DECISION` | `CAT-002` | `Alias (`CAND-009`)` | `MERGE_AS_ALIAS` -> `CAND-009` `Typography` (`Q-M22-003`) | `Q-M22-003` |
| `CAND-011` | `Heading` | `IN_SCOPE` | `CAT-002` | `Standalone Component` | Retain `IN_SCOPE` canonical owner in `CAT-002` | `Q-M22-003` |
| `CAND-012` | `Paragraph` | `NEEDS_DECISION` | `CAT-002` | `Variant (`CAND-009`)` | `MERGE_AS_ALIAS` -> `CAND-009` `Typography` (`Q-M22-003`) | `Q-M22-003` |
| `CAND-013` | `Caption` | `NEEDS_DECISION` | `CAT-002` | `Variant (`CAND-009`)` | `MERGE_AS_ALIAS` -> `CAND-009` `Typography` (`Q-M22-003`) | `Q-M22-003` |
| `CAND-014` | `InlineCode` | `PROPOSED` | `CAT-002` | `Standalone Component` | Retain `PROPOSED` in `CAT-002` | `NONE` |
| `CAND-015` | `Blockquote` | `PROPOSED` | `CAT-002` | `Standalone Component` | Retain `PROPOSED` in `CAT-002` | `NONE` |
| `CAND-016` | `HighlightText` | `PROPOSED` | `CAT-002` | `Standalone Component` | Retain `PROPOSED` in `CAT-002` | `NONE` |
| `CAND-017` | `Button` | `IN_SCOPE` | `CAT-003` | `Standalone Component` | Retain `IN_SCOPE` canonical owner in `CAT-003` | `Q-M22-043` |
| `CAND-018` | `IconButton` | `IN_SCOPE` | `CAT-003` | `Standalone Component` | Retain `IN_SCOPE` canonical owner in `CAT-003` | `NONE` |
| `CAND-019` | `ToggleButton` | `IN_SCOPE` | `CAT-003` | `Standalone Component` | Retain `IN_SCOPE` canonical owner in `CAT-003` | `NONE` |
| `CAND-020` | `ButtonGroup` | `IN_SCOPE` | `CAT-003` | `Compound Root` | Retain `IN_SCOPE` canonical owner in `CAT-003` | `NONE` |
| `CAND-021` | `SplitButton` | `PROPOSED` | `CAT-003` | `Wrapper Root (`CAT-003`)` | Reclassify `STYLED_WITH_BASIC_BEHAVIOR` & promote `IN_SCOPE` (`Q-M22-043`) | `Q-M22-043` |
| `CAND-022` | `Icon` | `IN_SCOPE` | `CAT-004` | `Standalone Component` | Retain `IN_SCOPE` canonical owner in `CAT-004` | `Q-M22-004` |
| `CAND-023` | `SvgIcon` | `NEEDS_DECISION` | `CAT-004` | `Primitive Mode (`CAND-022`)` | `MERGE_AS_ALIAS` -> `CAND-022` `Icon` (`Q-M22-004`, `EVRA-ADR-002` boundary) | `Q-M22-004` |
| `CAND-024` | `Divider` | `IN_SCOPE` | `CAT-005` | `Standalone Component` | Retain `IN_SCOPE` canonical owner in `CAT-005` | `Q-M22-005` |
| `CAND-025` | `Separator` | `NEEDS_DECISION` | `CAT-005` | `Pre-v1 Retired Alias (`CAND-024`)` | `DEPRECATE_ALIAS` -> `CAND-024` `Divider` (`Q-M22-005` / `M22-FND-001`) | `Q-M22-005` |
| `CAND-026` | `LabeledDivider` | `NEEDS_DECISION` | `CAT-005` | `Slot Variant (`CAND-024`)` | `MERGE_AS_ALIAS` -> `CAND-024` `Divider` (`Q-M22-005` / `M22-FND-001`) | `Q-M22-005` |
| `CAND-027` | `Surface` | `IN_SCOPE` | `CAT-006` | `Standalone Component` | Retain `IN_SCOPE` canonical owner in `CAT-006` | `Q-M22-006` |
| `CAND-028` | `Paper` | `NEEDS_DECISION` | `CAT-006` | `Pre-v1 Retired Alias (`CAND-027`)` | `DEPRECATE_ALIAS` -> `CAND-027` `Surface` (`Q-M22-006` / `M22-FND-002`) | `Q-M22-006` |
| `CAND-029` | `ElevationFrame` | `NEEDS_DECISION` | `CAT-006` | `Prop Variant (`CAND-027`)` | `MERGE_AS_ALIAS` -> `CAND-027` `Surface` (`Q-M22-006` / `M22-FND-002`) | `Q-M22-006` |
| `CAND-030` | `Form` | `PROPOSED` | `CAT-007` | `Compound Root` | Retain `PROPOSED` in `CAT-007` | `NONE` |
| `CAND-031` | `FormField` | `IN_SCOPE` | `CAT-007` | `Compound Root` | Retain `IN_SCOPE` canonical owner in `CAT-007` | `Q-M22-007`, `Q-M22-038`, `Q-M22-039` |
| `CAND-032` | `FormControl` | `NEEDS_DECISION` | `CAT-007` | `Pre-v1 Retired Alias (`CAND-031`)` | `DEPRECATE_ALIAS` -> `CAND-031` `FormField` (`Q-M22-007` / `M22-FND-003`) | `Q-M22-007` |
| `CAND-033` | `FormLabel` | `IN_SCOPE` | `CAT-007` | `Standalone Shared Atom` | `KEEP_SEPARATE` (`IN_SCOPE` in `CAT-007`, `Q-M22-038`) | `Q-M22-038` |
| `CAND-034` | `FormHelperText` | `IN_SCOPE` | `CAT-007` | `Standalone Shared Atom` | `KEEP_SEPARATE` (`IN_SCOPE` in `CAT-007`, `Q-M22-038`) | `Q-M22-038` |
| `CAND-035` | `FormErrorMessage` | `IN_SCOPE` | `CAT-007` | `Standalone Shared Atom` | `KEEP_SEPARATE` (`IN_SCOPE` in `CAT-007`, `Q-M22-038`) | `Q-M22-038` |
| `CAND-036` | `Fieldset` | `PROPOSED` | `CAT-007` | `Compound Root` | Retain `PROPOSED` in `CAT-007` | `NONE` |
| `CAND-037` | `Input` | `IN_SCOPE` | `CAT-008` | `Standalone Component` | Retain `IN_SCOPE` canonical owner in `CAT-008` | `Q-M22-039` |
| `CAND-038` | `TextField` | `IN_SCOPE` | `CAT-008` | `Convenience Composite` | `KEEP_SEPARATE` delegating `FormField` + `Input` (`Q-M22-039`) | `Q-M22-039` |
| `CAND-039` | `Textarea` | `IN_SCOPE` | `CAT-008` | `Standalone Component` | Retain `IN_SCOPE` canonical owner in `CAT-008` | `NONE` |
| `CAND-040` | `PasswordInput` | `PROPOSED` | `CAT-008` | `Standalone Component` | Retain `PROPOSED` in `CAT-008` | `NONE` |
| `CAND-041` | `SearchInput` | `PROPOSED` | `CAT-008` | `Standalone Component` | Retain `PROPOSED` in `CAT-008` | `NONE` |
| `CAND-042` | `MaskedInput` | `PROPOSED` | `CAT-008` | `Standalone Component` | Retain `PROPOSED` in `CAT-008` | `NONE` |
| `CAND-043` | `NumberInput` | `IN_SCOPE` | `CAT-009` | `Compound Root` | Retain `IN_SCOPE` canonical owner in `CAT-009` | `NONE` |
| `CAND-044` | `Slider` | `IN_SCOPE` | `CAT-009` | `Standalone Component` | Retain `IN_SCOPE` canonical owner in `CAT-009` | `Q-M22-008` |
| `CAND-045` | `RangeSlider` | `NEEDS_DECISION` | `CAT-009` | `Mode (`CAND-044`)` | `MERGE_AS_ALIAS` -> `CAND-044` `Slider` (`Q-M22-008` strict TS overloads) | `Q-M22-008` |
| `CAND-046` | `Rating` | `PROPOSED` | `CAT-009` | `Standalone Component` | Retain `PROPOSED` in `CAT-009` | `NONE` |
| `CAND-047` | `Checkbox` | `IN_SCOPE` | `CAT-010` | `Standalone Component` | Retain `IN_SCOPE` canonical owner in `CAT-010` | `NONE` |
| `CAND-048` | `CheckboxGroup` | `IN_SCOPE` | `CAT-010` | `Compound Root` | Retain `IN_SCOPE` canonical owner in `CAT-010` | `NONE` |
| `CAND-049` | `Radio` | `IN_SCOPE` | `CAT-010` | `Standalone Component` | Retain `IN_SCOPE` canonical owner in `CAT-010` | `NONE` |
| `CAND-050` | `RadioGroup` | `IN_SCOPE` | `CAT-010` | `Compound Root` | Retain `IN_SCOPE` canonical owner in `CAT-010` | `NONE` |
| `CAND-051` | `Switch` | `IN_SCOPE` | `CAT-010` | `Standalone Component` | Retain `IN_SCOPE` canonical owner in `CAT-010` | `NONE` |
| `CAND-052` | `Select` | `IN_SCOPE` | `CAT-011` | `Compound Root` | Retain `IN_SCOPE` canonical owner in `CAT-011` | `Q-M22-009`, `Q-M22-011` |
| `CAND-053` | `Option` | `NEEDS_DECISION` | `CAT-011` | `Standalone Shared Child` | `KEEP_SEPARATE` vs parent (`REQUIRES_MAINTAINER_CLARIFICATION`, `Q-M22-009`) | `Q-M22-009` |
| `CAND-054` | `Autocomplete` | `IN_SCOPE` | `CAT-011` | `Layered Convenience Root` | `KEEP_SEPARATE` atop `CAND-055` `Combobox` (`Q-M22-010`) | `Q-M22-010` |
| `CAND-055` | `Combobox` | `IN_SCOPE` | `CAT-011` | `Base Combo Root` | `KEEP_SEPARATE` (`Combobox` base + `Autocomplete` layer, `Q-M22-010`) | `Q-M22-010`, `Q-M22-011` |
| `CAND-056` | `MultiSelect` | `NEEDS_DECISION` | `CAT-011` | `Prop Mode (`CAND-052`)` | `MERGE_AS_ALIAS` -> `CAND-052` `Select` (`Q-M22-011`, `M2231-FND-002`) | `Q-M22-011` |
| `CAND-057` | `DatePicker` | `IN_SCOPE` | `CAT-012` | `Compound Root` | Retain `IN_SCOPE` canonical owner in `CAT-012` | `NONE` |
| `CAND-058` | `DateRangePicker` | `PROPOSED` | `CAT-012` | `Compound Root` | Retain `PROPOSED` in `CAT-012` | `NONE` |
| `CAND-059` | `TimePicker` | `PROPOSED` | `CAT-012` | `Compound Root` | Retain `PROPOSED` in `CAT-012` | `NONE` |
| `CAND-060` | `DateTimePicker` | `PROPOSED` | `CAT-012` | `Compound Root` | Retain `PROPOSED` in `CAT-012` | `NONE` |
| `CAND-061` | `DateField` | `PROPOSED` | `CAT-012` | `Standalone Component` | Retain `PROPOSED` in `CAT-012` | `NONE` |
| `CAND-062` | `FileUpload` | `IN_SCOPE` | `CAT-013` | `Compound Root` | Retain `IN_SCOPE` canonical owner in `CAT-013` | `Q-M22-012` |
| `CAND-063` | `Dropzone` | `IN_SCOPE` | `CAT-013` | `Standalone Component` | Retain `IN_SCOPE` canonical owner in `CAT-013` | `Q-M22-012` |
| `CAND-064` | `FileInput` | `NEEDS_DECISION` | `CAT-013` | `Variant (`CAND-062`)` | `MERGE_AS_ALIAS` -> `CAND-062` `FileUpload` (`Q-M22-012`) | `Q-M22-012` |
| `CAND-065` | `FileAttachmentItem` | `NEEDS_DECISION` | `CAT-013` | `Compound Subcomponent (`CAND-062`)` | `COMPOUND_SUBCOMPONENT` -> `CAND-062` `FileUpload` (`Q-M22-012`) | `Q-M22-012` |
| `CAND-066` | `PinInput` | `PROPOSED` | `CAT-014` | `Compound Root` | Retain `PROPOSED` in `CAT-014` | `Q-M22-013` |
| `CAND-067` | `OtpInput` | `NEEDS_DECISION` | `CAT-014` | `Mode (`CAND-066`)` | `MERGE_AS_ALIAS` -> `CAND-066` `PinInput` (`Q-M22-013` / `M22-FND-004`) | `Q-M22-013` |
| `CAND-068` | `TagInput` | `PROPOSED` | `CAT-014` | `Standalone Component` | Retain `PROPOSED` in `CAT-014` | `NONE` |
| `CAND-069` | `ColorInput` | `PROPOSED` | `CAT-014` | `Compound Root` | Retain `PROPOSED` in `CAT-014` | `NONE` |
| `CAND-070` | `Link` | `IN_SCOPE` | `CAT-015` | `Standalone Component` | Retain `IN_SCOPE` canonical owner in `CAT-015` | `NONE` |
| `CAND-071` | `NavBar` | `IN_SCOPE` | `CAT-015` | `Standalone Nav Root` | `KEEP_SEPARATE` in `CAT-015` (mounted in `AppShell` slots, `Q-M22-040`) | `Q-M22-040` |
| `CAND-072` | `NavRail` | `PROPOSED` | `CAT-015` | `Standalone Nav Root` | `KEEP_SEPARATE` in `CAT-015` (pending `PROPOSED` scope ruling, `Q-M22-040`) | `Q-M22-040` |
| `CAND-073` | `BottomNavBar` | `PROPOSED` | `CAT-015` | `Compound Root` | Retain `PROPOSED` in `CAT-015` | `NONE` |
| `CAND-074` | `Tabs` | `IN_SCOPE` | `CAT-016` | `Compound Root` | Retain `IN_SCOPE` canonical owner in `CAT-016` | `NONE` |
| `CAND-075` | `SegmentedControl` | `PROPOSED` | `CAT-016` | `Compound Root` | Retain `PROPOSED` in `CAT-016` | `NONE` |
| `CAND-076` | `Breadcrumbs` | `IN_SCOPE` | `CAT-016` | `Compound Root` | Retain `IN_SCOPE` canonical owner in `CAT-016` | `NONE` |
| `CAND-077` | `Stepper` | `PROPOSED` | `CAT-016` | `Compound Root` | Retain `PROPOSED` in `CAT-016` | `NONE` |
| `CAND-078` | `Menu` | `IN_SCOPE` | `CAT-017` | `Compound Root` | Retain `IN_SCOPE` canonical owner in `CAT-017` | `Q-M22-014`, `Q-M22-043` |
| `CAND-079` | `ContextMenu` | `PROPOSED` | `CAT-017` | `Compound Root` | Retain `PROPOSED` in `CAT-017` | `NONE` |
| `CAND-080` | `DropdownMenu` | `NEEDS_DECISION` | `CAT-017` | `Pre-v1 Retired Alias (`CAND-078`)` | `DEPRECATE_ALIAS` -> `CAND-078` `Menu` (`Q-M22-014` / `M22-FND-005`) | `Q-M22-014` |
| `CAND-081` | `Pagination` | `IN_SCOPE` | `CAT-017` | `Compound Root` | Retain `IN_SCOPE` canonical owner in `CAT-017` | `NONE` |
| `CAND-082` | `Avatar` | `IN_SCOPE` | `CAT-018` | `Standalone Component` | Retain `IN_SCOPE` canonical owner in `CAT-018` | `NONE` |
| `CAND-083` | `AvatarGroup` | `PROPOSED` | `CAT-018` | `Compound Root` | Retain `PROPOSED` in `CAT-018` | `NONE` |
| `CAND-084` | `Badge` | `IN_SCOPE` | `CAT-018` | `Standalone Component` | Retain `IN_SCOPE` canonical owner in `CAT-018` | `Q-M22-015` |
| `CAND-085` | `StatusDot` | `NEEDS_DECISION` | `CAT-018` | `Variant (`CAND-084`)` | `MERGE_AS_ALIAS` -> `CAND-084` `Badge` (`Q-M22-015`) | `Q-M22-015` |
| `CAND-086` | `Tag` | `NEEDS_DECISION` | `CAT-018` | `Standalone Label` | `KEEP_SEPARATE` (`Tag` passive/removable -> promote `IN_SCOPE`, `Q-M22-016`) | `Q-M22-016` |
| `CAND-087` | `Chip` | `NEEDS_DECISION` | `CAT-018` | `Standalone Interactive Pill` | `KEEP_SEPARATE` (`Chip` selectable -> promote `IN_SCOPE`, `Q-M22-016`) | `Q-M22-016` |
| `CAND-088` | `Card` | `IN_SCOPE` | `CAT-019` | `Compound Root` | Retain `IN_SCOPE` canonical owner in `CAT-019` | `NONE` |
| `CAND-089` | `StatCard` | `PROPOSED` | `CAT-019` | `Standalone Component` | Retain `PROPOSED` in `CAT-019` | `NONE` |
| `CAND-090` | `Accordion` | `IN_SCOPE` | `CAT-019` | `Compound Root` | Retain `IN_SCOPE` canonical owner in `CAT-019` | `NONE` |
| `CAND-091` | `Collapsible` | `IN_SCOPE` | `CAT-019` | `Compound Root` | Retain `IN_SCOPE` canonical owner in `CAT-019` | `NONE` |
| `CAND-092` | `ProductCard` | `OUT_OF_SCOPE` | `CAT-019` | `Excluded Domain Widget` | PERMANENT `OUT_OF_SCOPE` / `NONE` (`DEC-P3-M1-003`) | `NONE` |
| `CAND-093` | `List` | `IN_SCOPE` | `CAT-020` | `Compound Root` | Retain `IN_SCOPE` canonical owner in `CAT-020` | `NONE` |
| `CAND-094` | `DescriptionList` | `PROPOSED` | `CAT-020` | `Compound Root` | Retain `PROPOSED` in `CAT-020` | `NONE` |
| `CAND-095` | `TreeView` | `PROPOSED` | `CAT-020` | `Compound Root` | Retain `PROPOSED` in `CAT-020` | `NONE` |
| `CAND-096` | `Timeline` | `PROPOSED` | `CAT-020` | `Compound Root` | Retain `PROPOSED` in `CAT-020` | `NONE` |
| `CAND-097` | `Table` | `IN_SCOPE` | `CAT-021` | `Compound Root` | Retain `IN_SCOPE` canonical owner in `CAT-021` | `NONE` |
| `CAND-098` | `DataTable` | `IN_SCOPE` | `CAT-021` | `Compound Root` | Retain `IN_SCOPE` canonical owner in `CAT-021` | `NONE` |
| `CAND-099` | `Image` | `IN_SCOPE` | `CAT-022` | `Standalone Component` | Retain `IN_SCOPE` canonical owner in `CAT-022` | `Q-M22-017` |
| `CAND-100` | `Carousel` | `PROPOSED` | `CAT-022` | `Compound Root` | Retain `PROPOSED` in `CAT-022` | `NONE` |
| `CAND-101` | `ImageGallery` | `PROPOSED` | `CAT-022` | `Compound Root` | Retain `PROPOSED` in `CAT-022` | `NONE` |
| `CAND-102` | `MediaFrame` | `NEEDS_DECISION` | `CAT-022` | `Slot Variant (`CAND-099`)` | `MERGE_AS_ALIAS` -> `CAND-099` `Image` (`Q-M22-017`, `M2231-FND-002`) | `Q-M22-017` |
| `CAND-103` | `ChartContainer` | `PROPOSED` | `CAT-023` | `Compound Root` | Retain `PROPOSED` in `CAT-023` | `Q-M22-036` |
| `CAND-104` | `BarChart` | `PROPOSED` | `CAT-023` | `Standalone Component` | Retain `PROPOSED` in `CAT-023` | `NONE` |
| `CAND-105` | `LineChart` | `PROPOSED` | `CAT-023` | `Standalone Component` | Retain `PROPOSED` in `CAT-023` | `NONE` |
| `CAND-106` | `AreaChart` | `PROPOSED` | `CAT-023` | `Standalone Component` | Retain `PROPOSED` in `CAT-023` | `NONE` |
| `CAND-107` | `PieChart` | `PROPOSED` | `CAT-023` | `Standalone Component` | Retain `PROPOSED` in `CAT-023` | `NONE` |
| `CAND-108` | `Sparkline` | `PROPOSED` | `CAT-023` | `Standalone Component` | Retain `PROPOSED` in `CAT-023` | `NONE` |
| `CAND-109` | `ChartTooltip` | `NEEDS_DECISION` | `CAT-023` | `Compound Subcomponent (`CAND-103`)` | `COMPOUND_SUBCOMPONENT` -> `CAND-103` `ChartContainer` (`Q-M22-036`) | `Q-M22-036` |
| `CAND-110` | `Alert` | `IN_SCOPE` | `CAT-024` | `Compound Root` | Retain `IN_SCOPE` canonical owner in `CAT-024` | `Q-M22-018` |
| `CAND-111` | `Banner` | `PROPOSED` | `CAT-024` | `Standalone Component` | Retain `PROPOSED` in `CAT-024` | `NONE` |
| `CAND-112` | `Callout` | `NEEDS_DECISION` | `CAT-024` | `Variant (`CAND-110`)` | `MERGE_AS_ALIAS` -> `CAND-110` `Alert` (`Q-M22-018`) | `Q-M22-018` |
| `CAND-113` | `Toast` | `IN_SCOPE` | `CAT-025` | `Compound Root` | Retain `IN_SCOPE` canonical owner in `CAT-025` | `Q-M22-019`, `Q-M22-037` |
| `CAND-114` | `Snackbar` | `NEEDS_DECISION` | `CAT-025` | `Pre-v1 Retired Alias (`CAND-113`)` | `DEPRECATE_ALIAS` -> `CAND-113` `Toast` (`Q-M22-019` / `M22-FND-006`) | `Q-M22-019` |
| `CAND-115` | `ToastProvider` | `IN_SCOPE` | `CAT-025` | `Domain Provider` | `KEEP_SEPARATE` in `CAT-025` (owns `CAND-116`, `Q-M22-037`, `041`) | `Q-M22-037`, `Q-M22-041` |
| `CAND-116` | `ToastViewport` | `NEEDS_DECISION` | `CAT-025` | `Compound Subcomponent (`CAND-115`)` | `COMPOUND_SUBCOMPONENT` -> `CAND-115` `ToastProvider` (`Q-M22-037`, `M2231-FND-002`) | `Q-M22-037` |
| `CAND-117` | `Spinner` | `IN_SCOPE` | `CAT-026` | `Standalone Component` | Retain `IN_SCOPE` canonical owner in `CAT-026` | `NONE` |
| `CAND-118` | `Progress` | `IN_SCOPE` | `CAT-026` | `Standalone Component` | Retain `IN_SCOPE` canonical owner in `CAT-026` | `Q-M22-020` |
| `CAND-119` | `ProgressBar` | `NEEDS_DECISION` | `CAT-026` | `Variant (`CAND-118`)` | `MERGE_AS_ALIAS` -> `CAND-118` `Progress` (`Q-M22-020` / `M22-FND-007`) | `Q-M22-020` |
| `CAND-120` | `CircularProgress` | `NEEDS_DECISION` | `CAT-026` | `Variant (`CAND-118`)` | `MERGE_AS_ALIAS` -> `CAND-118` `Progress` (`Q-M22-020` / `M22-FND-007`) | `Q-M22-020` |
| `CAND-121` | `Skeleton` | `IN_SCOPE` | `CAT-026` | `Standalone Component` | Retain `IN_SCOPE` canonical owner in `CAT-026` | `NONE` |
| `CAND-122` | `LoadingOverlay` | `PROPOSED` | `CAT-026` | `Standalone Component` | Retain `PROPOSED` in `CAT-026` | `NONE` |
| `CAND-123` | `Dialog` | `IN_SCOPE` | `CAT-027` | `Compound Root` | Retain `IN_SCOPE` canonical owner in `CAT-027` | `NONE` |
| `CAND-124` | `AlertDialog` | `IN_SCOPE` | `CAT-027` | `Compound Root` | Retain `IN_SCOPE` canonical owner in `CAT-027` | `NONE` |
| `CAND-125` | `Tooltip` | `IN_SCOPE` | `CAT-028` | `Standalone Component` | Retain `IN_SCOPE` canonical owner in `CAT-028` | `NONE` |
| `CAND-126` | `Popover` | `IN_SCOPE` | `CAT-028` | `Compound Root` | Retain `IN_SCOPE` canonical owner in `CAT-028` | `Q-M22-021`, `Q-M22-029` |
| `CAND-127` | `HoverCard` | `NEEDS_DECISION` | `CAT-028` | `Trigger Mode (`CAND-126`)` | `MERGE_AS_ALIAS` -> `CAND-126` `Popover` (`Q-M22-021`) | `Q-M22-021` |
| `CAND-128` | `EmptyState` | `IN_SCOPE` | `CAT-029` | `Standalone Component` | Retain `IN_SCOPE` canonical owner in `CAT-029` | `Q-M22-022` |
| `CAND-129` | `ErrorFallback` | `IN_SCOPE` | `CAT-029` | `Standalone Component` | Retain `IN_SCOPE` canonical owner in `CAT-029` | `Q-M22-022` |
| `CAND-130` | `StatusResult` | `NEEDS_DECISION` | `CAT-029` | `Pre-v1 Retired Redundant Screen (`CAND-128`)` | `DEPRECATE_ALIAS` -> `CAND-128` `EmptyState` (`Q-M22-022`) | `Q-M22-022` |
| `CAND-131` | `AppShell` | `PROPOSED` | `CAT-030` | `Compound Root` | Retain `PROPOSED` in `CAT-030` | `Q-M22-040` |
| `CAND-132` | `Grid` | `IN_SCOPE` | `CAT-031` | `Compound Root` | Retain `IN_SCOPE` canonical owner in `CAT-031` | `Q-M22-023` |
| `CAND-133` | `SimpleGrid` | `NEEDS_DECISION` | `CAT-031` | `Prop Mode (`CAND-132`)` | `MERGE_AS_ALIAS` -> `CAND-132` `Grid` (`Q-M22-023`) | `Q-M22-023` |
| `CAND-134` | `MasonryGrid` | `PROPOSED` | `CAT-031` | `Standalone Component` | Retain `PROPOSED` in `CAT-031` | `NONE` |
| `CAND-135` | `BentoGrid` | `NEEDS_DECISION` | `CAT-031` | `Span Pattern (`CAND-132`)` | `MERGE_AS_ALIAS` -> `CAND-132` `Grid` (`Q-M22-023`) | `Q-M22-023` |
| `CAND-136` | `SplitPane` | `PROPOSED` | `CAT-032` | `Compound Root` | Retain `PROPOSED` in `CAT-032` | `Q-M22-024` |
| `CAND-137` | `ResizablePanelGroup` | `NEEDS_DECISION` | `CAT-032` | `Compound Pattern (`CAND-136`)` | `MERGE_AS_ALIAS` -> `CAND-136` `SplitPane` (`Q-M22-024` / `M22-FND-008`) | `Q-M22-024` |
| `CAND-138` | `Drawer` | `IN_SCOPE` | `CAT-033` | `Compound Root` | Retain `IN_SCOPE` canonical owner in `CAT-033` | `Q-M22-025` |
| `CAND-139` | `SideSheet` | `NEEDS_DECISION` | `CAT-033` | `Pre-v1 Retired Alias (`CAND-138`)` | `DEPRECATE_ALIAS` -> `CAND-138` `Drawer` (`Q-M22-025`) | `Q-M22-025` |
| `CAND-140` | `BottomSheet` | `IN_SCOPE` | `CAT-033` | `Compound Root` | Retain `IN_SCOPE` canonical owner in `CAT-033` | `NONE` |
| `CAND-141` | `ActionSheet` | `PROPOSED` | `CAT-033` | `Compound Root` | Retain `PROPOSED` in `CAT-033` | `NONE` |
| `CAND-142` | `ScrollArea` | `IN_SCOPE` | `CAT-034` | `Standalone Component` | Retain `IN_SCOPE` canonical owner in `CAT-034` | `NONE` |
| `CAND-143` | `VirtualList` | `PROPOSED` | `CAT-034` | `Standalone Component` | Retain `PROPOSED` in `CAT-034` | `NONE` |
| `CAND-144` | `VirtualGrid` | `PROPOSED` | `CAT-034` | `Standalone Component` | Retain `PROPOSED` in `CAT-034` | `NONE` |
| `CAND-145` | `StickyHeaderSection` | `PROPOSED` | `CAT-034` | `Standalone Component` | Retain `PROPOSED` in `CAT-034` | `NONE` |
| `CAND-146` | `Container` | `IN_SCOPE` | `CAT-035` | `Standalone Component` | Retain `IN_SCOPE` canonical owner in `CAT-035` | `NONE` |
| `CAND-147` | `SafeAreaContainer` | `PROPOSED` | `CAT-035` | `Standalone Component` | Retain `PROPOSED` in `CAT-035` | `NONE` |
| `CAND-148` | `MasterDetailLayout` | `PROPOSED` | `CAT-035` | `Compound Root` | Retain `PROPOSED` in `CAT-035` | `NONE` |
| `CAND-149` | `ResponsiveStack` | `NEEDS_DECISION` | `CAT-035` | `Pre-v1 Retired Alias (`CAND-002`)` | `DEPRECATE_ALIAS` -> `CAND-002` `Stack` (`Q-M22-026`) | `Q-M22-026` |
| `CAND-150` | `Calendar` | `IN_SCOPE` | `CAT-036` | `Compound Root` | Retain `IN_SCOPE` canonical owner in `CAT-036` | `Q-M22-027` |
| `CAND-151` | `RangeCalendar` | `NEEDS_DECISION` | `CAT-036` | `Mode (`CAND-150`)` | `MERGE_AS_ALIAS` -> `CAND-150` `Calendar` (`Q-M22-027`) | `Q-M22-027` |
| `CAND-152` | `MonthYearGrid` | `NEEDS_DECISION` | `CAT-036` | `Compound Subcomponent (`CAND-150`)` | `COMPOUND_SUBCOMPONENT` -> `CAND-150` `Calendar` (`Q-M22-027`) | `Q-M22-027` |
| `CAND-153` | `TimeClock` | `PROPOSED` | `CAT-036` | `Standalone Component` | Retain `PROPOSED` in `CAT-036` | `NONE` |
| `CAND-154` | `CalendarHeaderControls` | `NEEDS_DECISION` | `CAT-036` | `Compound Subcomponent (`CAND-150`)` | `COMPOUND_SUBCOMPONENT` -> `CAND-150` `Calendar` (`Q-M22-027`) | `Q-M22-027` |
| `CAND-155` | `EventCalendar` | `IN_SCOPE` | `CAT-037` | `Compound Root` | Retain `IN_SCOPE` canonical owner in `CAT-037` | `Q-M22-028` |
| `CAND-156` | `WeekScheduleGrid` | `NEEDS_DECISION` | `CAT-037` | `Compound Subcomponent (`CAND-155`)` | `COMPOUND_SUBCOMPONENT` -> `CAND-155` `EventCalendar` (`Q-M22-028`) | `Q-M22-028` |
| `CAND-157` | `ResourceTimeline` | `PROPOSED` | `CAT-037` | `Compound Root` | Retain `PROPOSED` in `CAT-037` | `NONE` |
| `CAND-158` | `AgendaView` | `NEEDS_DECISION` | `CAT-037` | `Compound Subcomponent (`CAND-155`)` | `COMPOUND_SUBCOMPONENT` -> `CAND-155` `EventCalendar` (`Q-M22-028`) | `Q-M22-028` |
| `CAND-159` | `TimeSlotPicker` | `PROPOSED` | `CAT-037` | `Standalone Component` | Retain `PROPOSED` in `CAT-037` | `NONE` |
| `CAND-160` | `CommandPalette` | `PROPOSED` | `CAT-038` | `Compound Root` | Retain `PROPOSED` in `CAT-038` | `NONE` |
| `CAND-161` | `Kbd` | `IN_SCOPE` | `CAT-038` | `Web-Only Component` | `REQUIRES_MAINTAINER_CLARIFICATION` (`WEB_ONLY` vs Native keycap, `Q-M22-042`) | `Q-M22-042` |
| `CAND-162` | `RichTextEditor` | `PROPOSED` | `CAT-039` | `Compound Root` | Retain `PROPOSED` in `CAT-039` | `NONE` |
| `CAND-163` | `MarkdownEditor` | `PROPOSED` | `CAT-039` | `Compound Root` | Retain `PROPOSED` in `CAT-039` | `NONE` |
| `CAND-164` | `MarkdownRenderer` | `PROPOSED` | `CAT-039` | `Standalone Component` | Retain `PROPOSED` in `CAT-039` | `NONE` |
| `CAND-165` | `CodeBlock` | `PROPOSED` | `CAT-040` | `Standalone Component` | Retain `PROPOSED` in `CAT-040` | `NONE` |
| `CAND-166` | `DiffViewer` | `PROPOSED` | `CAT-040` | `Standalone Component` | Retain `PROPOSED` in `CAT-040` | `NONE` |
| `CAND-167` | `JsonInspector` | `PROPOSED` | `CAT-040` | `Compound Root` | Retain `PROPOSED` in `CAT-040` | `NONE` |
| `CAND-168` | `TerminalLogViewer` | `PROPOSED` | `CAT-040` | `Standalone Component` | Retain `PROPOSED` in `CAT-040` | `NONE` |
| `CAND-169` | `SortableList` | `PROPOSED` | `CAT-041` | `Compound Root` | Retain `PROPOSED` in `CAT-041` | `NONE` |
| `CAND-170` | `SortableGrid` | `PROPOSED` | `CAT-041` | `Compound Root` | Retain `PROPOSED` in `CAT-041` | `NONE` |
| `CAND-171` | `FilterBar` | `PROPOSED` | `CAT-042` | `Compound Root` | Retain `PROPOSED` in `CAT-042` | `NONE` |
| `CAND-172` | `FacetedFilterGroup` | `PROPOSED` | `CAT-042` | `Compound Root` | Retain `PROPOSED` in `CAT-042` | `NONE` |
| `CAND-173` | `QueryBuilder` | `PROPOSED` | `CAT-042` | `Compound Root` | Retain `PROPOSED` in `CAT-042` | `NONE` |
| `CAND-174` | `SortSelector` | `PROPOSED` | `CAT-042` | `Standalone Component` | Retain `PROPOSED` in `CAT-042` | `NONE` |
| `CAND-175` | `Tour` | `PROPOSED` | `CAT-043` | `Compound Root` | Retain `PROPOSED` in `CAT-043` | `Q-M22-029` |
| `CAND-176` | `Coachmark` | `NEEDS_DECISION` | `CAT-043` | `Mode (`CAND-175`)` | `MERGE_AS_ALIAS` -> `CAND-175` `Tour` (`Q-M22-029`, `M2231-FND-002`) | `Q-M22-029` |
| `CAND-177` | `OnboardingChecklist` | `PROPOSED` | `CAT-043` | `Compound Root` | Retain `PROPOSED` in `CAT-043` | `NONE` |
| `CAND-178` | `FeatureBeacon` | `PROPOSED` | `CAT-043` | `Standalone Component` | Retain `PROPOSED` in `CAT-043` | `NONE` |
| `CAND-179` | `ThemeProvider` | `IN_SCOPE` | `CAT-044` | `Provider` | Retain `IN_SCOPE` canonical owner in `CAT-044` | `NONE` |
| `CAND-180` | `EvraProvider` | `IN_SCOPE` | `CAT-044` | `Provider` | Retain `IN_SCOPE` canonical owner in `CAT-044` | `Q-M22-041` |
| `CAND-181` | `DirectionProvider` | `IN_SCOPE` | `CAT-044` | `Provider` | Retain `IN_SCOPE` canonical owner in `CAT-044` | `NONE` |
| `CAND-182` | `ReducedMotionProvider` | `IN_SCOPE` | `CAT-044` | `Provider` | Retain `IN_SCOPE` canonical owner in `CAT-044` | `NONE` |
| `CAND-183` | `Portal` | `IN_SCOPE` | `CAT-045` | `Infrastructure Primitive` | Retain `IN_SCOPE` canonical owner in `CAT-045` | `Q-M22-044` |
| `CAND-184` | `PortalHost` | `IN_SCOPE` | `CAT-045` | `Provider` | Retain `IN_SCOPE` canonical owner in `CAT-045` | `Q-M22-030` |
| `CAND-185` | `Overlay` | `IN_SCOPE` | `CAT-045` | `Infrastructure Primitive` | Retain `IN_SCOPE` canonical owner in `CAT-045` | `Q-M22-030` |
| `CAND-186` | `Backdrop` | `NEEDS_DECISION` | `CAT-045` | `Pre-v1 Retired Alias (`CAND-185`)` | `DEPRECATE_ALIAS` -> `CAND-185` `Overlay` (`Q-M22-030` / `M22-FND-009`) | `Q-M22-030` |
| `CAND-187` | `OverlayLayer` | `NEEDS_DECISION` | `CAT-046` | `Stack Coordinator (`CAND-190` — `M2232-FND-001` fixed from `CAT-045`)` | `COMPOUND_SUBCOMPONENT` -> `CAND-190` `DismissableLayer` (`Q-M22-030`, `M2231-FND-001`, `002`) | `Q-M22-030` |
| `CAND-188` | `FocusScope` | `IN_SCOPE` | `CAT-046` | `Infrastructure Primitive` | Retain `IN_SCOPE` canonical owner in `CAT-046` | `NONE` |
| `CAND-189` | `RovingFocusGroup` | `IN_SCOPE` | `CAT-046` | `Infrastructure Primitive` | Retain `IN_SCOPE` canonical owner in `CAT-046` | `NONE` |
| `CAND-190` | `DismissableLayer` | `IN_SCOPE` | `CAT-046` | `Infrastructure Primitive` | Retain `IN_SCOPE` canonical owner in `CAT-046` (owns `CAND-187` stack) | `Q-M22-030`, `Q-M22-035` |
| `CAND-191` | `ScrollLock` | `IN_SCOPE` | `CAT-046` | `Infrastructure Primitive` | Retain `IN_SCOPE` canonical owner in `CAT-046` | `NONE` |
| `CAND-192` | `VisuallyHidden` | `IN_SCOPE` | `CAT-047` | `Infrastructure Primitive` | Retain `IN_SCOPE` canonical owner in `CAT-047` | `NONE` |
| `CAND-193` | `LiveRegion` | `IN_SCOPE` | `CAT-047` | `Infrastructure Primitive` | Retain `IN_SCOPE` canonical owner in `CAT-047` | `Q-M22-031` |
| `CAND-194` | `AccessibilityAnnouncer` | `NEEDS_DECISION` | `CAT-047` | `Hook + Singleton (`CAND-193`)` | `MERGE_AS_ALIAS` -> `CAND-193` `LiveRegion` (`Q-M22-031`) | `Q-M22-031` |
| `CAND-195` | `SkipLink` | `IN_SCOPE` | `CAT-047` | `Infrastructure Primitive` | Retain `IN_SCOPE` canonical owner in `CAT-047` | `NONE` |
| `CAND-196` | `FloatingAnchor` | `IN_SCOPE` | `CAT-048` | `Infrastructure Primitive` | Retain `IN_SCOPE` canonical owner in `CAT-048` | `NONE` |
| `CAND-197` | `Positioner` | `IN_SCOPE` | `CAT-048` | `Infrastructure Primitive` | Retain `IN_SCOPE` canonical owner in `CAT-048` | `Q-M22-032` |
| `CAND-198` | `FloatingArrow` | `NEEDS_DECISION` | `CAT-048` | `Compound Subcomponent (`CAND-197`)` | `COMPOUND_SUBCOMPONENT` -> `CAND-197` `Positioner` (`Q-M22-032`) | `Q-M22-032` |
| `CAND-199` | `ClientOnly` | `IN_SCOPE` | `CAT-049` | `Infrastructure Primitive` | Retain `IN_SCOPE` canonical owner in `CAT-049` | `Q-M22-033` |
| `CAND-200` | `NoSsr` | `NEEDS_DECISION` | `CAT-049` | `Pre-v1 Retired Alias (`CAND-199`)` | `DEPRECATE_ALIAS` -> `CAND-199` `ClientOnly` (`Q-M22-033` / `M22-FND-010`) | `Q-M22-033` |
| `CAND-201` | `ErrorBoundary` | `IN_SCOPE` | `CAT-049` | `Behavioral Infra Guard` | Confirm `HEADLESS_AND_STYLED` under `EVRA-ADR-003` (`Q-M22-044`) | `Q-M22-044` |
| `CAND-202` | `ThemeInitScript` | `IN_SCOPE` | `CAT-049` | `Infrastructure Primitive` | Retain `IN_SCOPE` canonical owner in `CAT-049` | `NONE` |
| `CAND-203` | `BreakpointShow` | `PROPOSED` | `CAT-050` | `Infrastructure Primitive` | Retain `PROPOSED` in `CAT-050` | `Q-M22-034` |
| `CAND-204` | `BreakpointHide` | `NEEDS_DECISION` | `CAT-050` | `Prop Mode (`CAND-203`)` | `MERGE_AS_ALIAS` -> `CAND-203` `BreakpointShow` (`Q-M22-034`) | `Q-M22-034` |
| `CAND-205` | `ResizeObserverBox` | `PROPOSED` | `CAT-050` | `Infrastructure Primitive` | Retain `PROPOSED` in `CAT-050` | `NONE` |
| `CAND-206` | `ViewportSentinel` | `PROPOSED` | `CAT-050` | `Infrastructure Primitive` | Retain `PROPOSED` in `CAT-050` | `NONE` |
| `CAND-207` | `OutsidePressDetector` | `NEEDS_DECISION` | `CAT-050` | `Non-Modal Interaction Wrapper` | `KEEP_SEPARATE` (`IN_SCOPE` `CAT-050`, `STYLED_WITH_BASIC_BEHAVIOR`, `Q-M22-035` / `M2231-FND-001`) | `Q-M22-035` |
