# Phase 03 M2.2.5 — Final 207-Candidate Reconciliation Baseline

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-367` |
| **Title** | Phase 03 M2.2.5 — Final 207-Candidate Reconciliation Baseline |
| **Version** | `1.0.0` |
| **Status** | `APPROVED` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Approved Date** | `2026-12-17` |
| **Approved By** | `Ezhil` *(Maintainer — `APPROVE_M2_2_5` / `APPROVED — ALL REMAINING PHASE 03 MILESTONES`)* |
| **Owner** | Principal Software Architect |
| **Reviewer** | `Ezhil` *(Maintainer)* |
| **Approval Status** | `APPROVED` |
| **Baseline State** | `FROZEN` *(v1.0.0 Canonical Inventory Baseline)* |
| **Source References** | `EVRA-DOC-327`, `EVRA-DOC-355` |
| **Related Documents** | [04-M2-2-5-FINAL-CANONICAL-COMPONENT-REGISTRY.md](./04-M2-2-5-FINAL-CANONICAL-COMPONENT-REGISTRY.md) |
| **Scope** | End-to-end traceability from `207` temporary candidates (`CAND-001`–`207`) to frozen canonical IDs & dispositions. |
| **Purpose** | Preserve permanent historical traceability. |

## Change History

| Version | Date | Author | Summary of Change | Approval Status |
|---|---|---|---|---|
| `1.0.0` | `2026-12-17` | Principal Software Architect | Established frozen v1.0.0 canonical component inventory baseline atop M2.2.4 SHA `3c1a7673fc0c2f6b4e92733adf2f178d52f9601e`. | `APPROVED` |

---

## 1. Complete `207`-Candidate Frozen Crosswalk

| Cand ID | Original Name | Category | Frozen Disposition | Resolved Owner (`EVRA-COMP-NNN` or Status) | Governing Decision |
|---|---|---|---|---|---|
| `CAND-001` | `Box` | `CAT-001` | `IN_SCOPE` | **`EVRA-COMP-001`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-002` | `Stack` | `CAT-001` | `IN_SCOPE` | **`EVRA-COMP-002`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-003` | `HStack` | `CAT-001` | `MERGED_INTO_CANONICAL` | **`EVRA-COMP-002`** | `DEC-M223-Q01` |
| `CAND-004` | `VStack` | `CAT-001` | `MERGED_INTO_CANONICAL` | **`EVRA-COMP-002`** | `DEC-M223-Q01` |
| `CAND-005` | `Flex` | `CAT-001` | `IN_SCOPE` | **`EVRA-COMP-003`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-006` | `Center` | `CAT-001` | `MERGED_INTO_CANONICAL` | **`EVRA-COMP-003`** | `DEC-M223-Q02` |
| `CAND-007` | `Spacer` | `CAT-001` | `IN_SCOPE` | **`EVRA-COMP-004`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-008` | `AspectRatio` | `CAT-001` | `IN_SCOPE` | **`EVRA-COMP-005`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-009` | `Typography` | `CAT-002` | `IN_SCOPE` | **`EVRA-COMP-006`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-010` | `Text` | `CAT-002` | `MERGED_INTO_CANONICAL` | **`EVRA-COMP-006`** | `DEC-M223-Q03` |
| `CAND-011` | `Heading` | `CAT-002` | `IN_SCOPE` | **`EVRA-COMP-007`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-012` | `Paragraph` | `CAT-002` | `MERGED_INTO_CANONICAL` | **`EVRA-COMP-006`** | `DEC-M223-Q03` |
| `CAND-013` | `Caption` | `CAT-002` | `MERGED_INTO_CANONICAL` | **`EVRA-COMP-006`** | `DEC-M223-Q03` |
| `CAND-014` | `InlineCode` | `CAT-002` | `IN_SCOPE` | **`EVRA-COMP-008`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-015` | `Blockquote` | `CAT-002` | `IN_SCOPE` | **`EVRA-COMP-009`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-016` | `HighlightText` | `CAT-002` | `IN_SCOPE` | **`EVRA-COMP-010`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-017` | `Button` | `CAT-003` | `IN_SCOPE` | **`EVRA-COMP-011`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-018` | `IconButton` | `CAT-003` | `IN_SCOPE` | **`EVRA-COMP-012`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-019` | `ToggleButton` | `CAT-003` | `IN_SCOPE` | **`EVRA-COMP-013`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-020` | `ButtonGroup` | `CAT-003` | `IN_SCOPE` | **`EVRA-COMP-014`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-021` | `SplitButton` | `CAT-003` | `IN_SCOPE` | **`EVRA-COMP-015`** | `DEC-M223-Q43` |
| `CAND-022` | `Icon` | `CAT-004` | `IN_SCOPE` | **`EVRA-COMP-016`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-023` | `SvgIcon` | `CAT-004` | `MERGED_INTO_CANONICAL` | **`EVRA-COMP-016`** | `DEC-M223-Q04` |
| `CAND-024` | `Divider` | `CAT-005` | `IN_SCOPE` | **`EVRA-COMP-017`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-025` | `Separator` | `CAT-005` | `RETIRED_PRE_V1_ALIAS` | **`EVRA-COMP-017`** | `DEC-M223-Q05` |
| `CAND-026` | `LabeledDivider` | `CAT-005` | `MERGED_INTO_CANONICAL` | **`EVRA-COMP-017`** | `DEC-M223-Q05` |
| `CAND-027` | `Surface` | `CAT-006` | `IN_SCOPE` | **`EVRA-COMP-018`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-028` | `Paper` | `CAT-006` | `RETIRED_PRE_V1_ALIAS` | **`EVRA-COMP-018`** | `DEC-M223-Q06` |
| `CAND-029` | `ElevationFrame` | `CAT-006` | `MERGED_INTO_CANONICAL` | **`EVRA-COMP-018`** | `DEC-M223-Q06` |
| `CAND-030` | `Form` | `CAT-007` | `IN_SCOPE` | **`EVRA-COMP-019`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-031` | `FormField` | `CAT-007` | `IN_SCOPE` | **`EVRA-COMP-020`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-032` | `FormControl` | `CAT-007` | `RETIRED_PRE_V1_ALIAS` | **`EVRA-COMP-020`** | `DEC-M223-Q07` |
| `CAND-033` | `FormLabel` | `CAT-007` | `IN_SCOPE` | **`EVRA-COMP-021`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-034` | `FormHelperText` | `CAT-007` | `IN_SCOPE` | **`EVRA-COMP-022`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-035` | `FormErrorMessage` | `CAT-007` | `IN_SCOPE` | **`EVRA-COMP-023`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-036` | `Fieldset` | `CAT-007` | `IN_SCOPE` | **`EVRA-COMP-024`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-037` | `Input` | `CAT-008` | `IN_SCOPE` | **`EVRA-COMP-025`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-038` | `TextField` | `CAT-008` | `IN_SCOPE` | **`EVRA-COMP-026`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-039` | `Textarea` | `CAT-008` | `IN_SCOPE` | **`EVRA-COMP-027`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-040` | `PasswordInput` | `CAT-008` | `IN_SCOPE` | **`EVRA-COMP-028`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-041` | `SearchInput` | `CAT-008` | `IN_SCOPE` | **`EVRA-COMP-029`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-042` | `MaskedInput` | `CAT-008` | `IN_SCOPE` | **`EVRA-COMP-030`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-043` | `NumberInput` | `CAT-009` | `IN_SCOPE` | **`EVRA-COMP-031`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-044` | `Slider` | `CAT-009` | `IN_SCOPE` | **`EVRA-COMP-032`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-045` | `RangeSlider` | `CAT-009` | `MERGED_INTO_CANONICAL` | **`EVRA-COMP-032`** | `DEC-M223-Q08` |
| `CAND-046` | `Rating` | `CAT-009` | `IN_SCOPE` | **`EVRA-COMP-033`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-047` | `Checkbox` | `CAT-010` | `IN_SCOPE` | **`EVRA-COMP-034`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-048` | `CheckboxGroup` | `CAT-010` | `IN_SCOPE` | **`EVRA-COMP-035`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-049` | `Radio` | `CAT-010` | `IN_SCOPE` | **`EVRA-COMP-036`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-050` | `RadioGroup` | `CAT-010` | `IN_SCOPE` | **`EVRA-COMP-037`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-051` | `Switch` | `CAT-010` | `IN_SCOPE` | **`EVRA-COMP-038`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-052` | `Select` | `CAT-011` | `IN_SCOPE` | **`EVRA-COMP-039`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-053` | `Option` | `CAT-011` | `IN_SCOPE` | **`EVRA-COMP-040`** | `DEC-M223-Q09` |
| `CAND-054` | `Autocomplete` | `CAT-011` | `IN_SCOPE` | **`EVRA-COMP-041`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-055` | `Combobox` | `CAT-011` | `IN_SCOPE` | **`EVRA-COMP-042`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-056` | `MultiSelect` | `CAT-011` | `MERGED_INTO_CANONICAL` | **`EVRA-COMP-039`** | `DEC-M223-Q11` |
| `CAND-057` | `DatePicker` | `CAT-012` | `IN_SCOPE` | **`EVRA-COMP-043`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-058` | `DateRangePicker` | `CAT-012` | `IN_SCOPE` | **`EVRA-COMP-044`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-059` | `TimePicker` | `CAT-012` | `IN_SCOPE` | **`EVRA-COMP-045`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-060` | `DateTimePicker` | `CAT-012` | `IN_SCOPE` | **`EVRA-COMP-046`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-061` | `DateField` | `CAT-012` | `IN_SCOPE` | **`EVRA-COMP-047`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-062` | `FileUpload` | `CAT-013` | `IN_SCOPE` | **`EVRA-COMP-048`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-063` | `Dropzone` | `CAT-013` | `IN_SCOPE` | **`EVRA-COMP-049`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-064` | `FileInput` | `CAT-013` | `MERGED_INTO_CANONICAL` | **`EVRA-COMP-048`** | `DEC-M223-Q12` |
| `CAND-065` | `FileAttachmentItem` | `CAT-013` | `COMPOUND_SUBCOMPONENT` | **`EVRA-COMP-048`** | `DEC-M223-Q12` |
| `CAND-066` | `PinInput` | `CAT-014` | `IN_SCOPE` | **`EVRA-COMP-050`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-067` | `OtpInput` | `CAT-014` | `MERGED_INTO_CANONICAL` | **`EVRA-COMP-050`** | `DEC-M223-Q13` |
| `CAND-068` | `TagInput` | `CAT-014` | `IN_SCOPE` | **`EVRA-COMP-051`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-069` | `ColorInput` | `CAT-014` | `IN_SCOPE` | **`EVRA-COMP-052`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-070` | `Link` | `CAT-015` | `IN_SCOPE` | **`EVRA-COMP-053`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-071` | `NavBar` | `CAT-015` | `IN_SCOPE` | **`EVRA-COMP-054`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-072` | `NavRail` | `CAT-015` | `IN_SCOPE` | **`EVRA-COMP-055`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-073` | `BottomNavBar` | `CAT-015` | `IN_SCOPE` | **`EVRA-COMP-056`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-074` | `Tabs` | `CAT-016` | `IN_SCOPE` | **`EVRA-COMP-057`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-075` | `SegmentedControl` | `CAT-016` | `IN_SCOPE` | **`EVRA-COMP-058`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-076` | `Breadcrumbs` | `CAT-016` | `IN_SCOPE` | **`EVRA-COMP-059`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-077` | `Stepper` | `CAT-016` | `IN_SCOPE` | **`EVRA-COMP-060`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-078` | `Menu` | `CAT-017` | `IN_SCOPE` | **`EVRA-COMP-061`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-079` | `ContextMenu` | `CAT-017` | `IN_SCOPE` | **`EVRA-COMP-062`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-080` | `DropdownMenu` | `CAT-017` | `RETIRED_PRE_V1_ALIAS` | **`EVRA-COMP-061`** | `DEC-M223-Q14` |
| `CAND-081` | `Pagination` | `CAT-017` | `IN_SCOPE` | **`EVRA-COMP-063`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-082` | `Avatar` | `CAT-018` | `IN_SCOPE` | **`EVRA-COMP-064`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-083` | `AvatarGroup` | `CAT-018` | `IN_SCOPE` | **`EVRA-COMP-065`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-084` | `Badge` | `CAT-018` | `IN_SCOPE` | **`EVRA-COMP-066`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-085` | `StatusDot` | `CAT-018` | `MERGED_INTO_CANONICAL` | **`EVRA-COMP-066`** | `DEC-M223-Q15` |
| `CAND-086` | `Tag` | `CAT-018` | `IN_SCOPE` | **`EVRA-COMP-067`** | `DEC-M223-Q16` |
| `CAND-087` | `Chip` | `CAT-018` | `IN_SCOPE` | **`EVRA-COMP-068`** | `DEC-M223-Q16` |
| `CAND-088` | `Card` | `CAT-019` | `IN_SCOPE` | **`EVRA-COMP-069`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-089` | `StatCard` | `CAT-019` | `IN_SCOPE` | **`EVRA-COMP-070`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-090` | `Accordion` | `CAT-019` | `IN_SCOPE` | **`EVRA-COMP-071`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-091` | `Collapsible` | `CAT-019` | `IN_SCOPE` | **`EVRA-COMP-072`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-092` | `ProductCard` | `CAT-019` | `OUT_OF_SCOPE` | **`NONE`** | `DEC-P3-M1-003` |
| `CAND-093` | `List` | `CAT-020` | `IN_SCOPE` | **`EVRA-COMP-073`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-094` | `DescriptionList` | `CAT-020` | `IN_SCOPE` | **`EVRA-COMP-074`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-095` | `TreeView` | `CAT-020` | `IN_SCOPE` | **`EVRA-COMP-075`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-096` | `Timeline` | `CAT-020` | `IN_SCOPE` | **`EVRA-COMP-076`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-097` | `Table` | `CAT-021` | `IN_SCOPE` | **`EVRA-COMP-077`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-098` | `DataTable` | `CAT-021` | `IN_SCOPE` | **`EVRA-COMP-078`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-099` | `Image` | `CAT-022` | `IN_SCOPE` | **`EVRA-COMP-079`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-100` | `Carousel` | `CAT-022` | `IN_SCOPE` | **`EVRA-COMP-080`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-101` | `ImageGallery` | `CAT-022` | `IN_SCOPE` | **`EVRA-COMP-081`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-102` | `MediaFrame` | `CAT-022` | `MERGED_INTO_CANONICAL` | **`EVRA-COMP-079`** | `DEC-M223-Q17` |
| `CAND-103` | `ChartContainer` | `CAT-023` | `IN_SCOPE` | **`EVRA-COMP-082`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-104` | `BarChart` | `CAT-023` | `IN_SCOPE` | **`EVRA-COMP-083`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-105` | `LineChart` | `CAT-023` | `IN_SCOPE` | **`EVRA-COMP-084`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-106` | `AreaChart` | `CAT-023` | `IN_SCOPE` | **`EVRA-COMP-085`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-107` | `PieChart` | `CAT-023` | `IN_SCOPE` | **`EVRA-COMP-086`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-108` | `Sparkline` | `CAT-023` | `IN_SCOPE` | **`EVRA-COMP-087`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-109` | `ChartTooltip` | `CAT-023` | `COMPOUND_SUBCOMPONENT` | **`EVRA-COMP-082`** | `DEC-M223-Q36` |
| `CAND-110` | `Alert` | `CAT-024` | `IN_SCOPE` | **`EVRA-COMP-088`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-111` | `Banner` | `CAT-024` | `IN_SCOPE` | **`EVRA-COMP-089`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-112` | `Callout` | `CAT-024` | `MERGED_INTO_CANONICAL` | **`EVRA-COMP-088`** | `DEC-M223-Q18` |
| `CAND-113` | `Toast` | `CAT-025` | `IN_SCOPE` | **`EVRA-COMP-090`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-114` | `Snackbar` | `CAT-025` | `RETIRED_PRE_V1_ALIAS` | **`EVRA-COMP-090`** | `DEC-M223-Q19` |
| `CAND-115` | `ToastProvider` | `CAT-025` | `IN_SCOPE` | **`EVRA-COMP-091`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-116` | `ToastViewport` | `CAT-025` | `COMPOUND_SUBCOMPONENT` | **`EVRA-COMP-091`** | `DEC-M223-Q37` |
| `CAND-117` | `Spinner` | `CAT-026` | `IN_SCOPE` | **`EVRA-COMP-092`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-118` | `Progress` | `CAT-026` | `IN_SCOPE` | **`EVRA-COMP-093`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-119` | `ProgressBar` | `CAT-026` | `MERGED_INTO_CANONICAL` | **`EVRA-COMP-093`** | `DEC-M223-Q20` |
| `CAND-120` | `CircularProgress` | `CAT-026` | `MERGED_INTO_CANONICAL` | **`EVRA-COMP-093`** | `DEC-M223-Q20` |
| `CAND-121` | `Skeleton` | `CAT-026` | `IN_SCOPE` | **`EVRA-COMP-094`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-122` | `LoadingOverlay` | `CAT-026` | `IN_SCOPE` | **`EVRA-COMP-095`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-123` | `Dialog` | `CAT-027` | `IN_SCOPE` | **`EVRA-COMP-096`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-124` | `AlertDialog` | `CAT-027` | `IN_SCOPE` | **`EVRA-COMP-097`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-125` | `Tooltip` | `CAT-028` | `IN_SCOPE` | **`EVRA-COMP-098`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-126` | `Popover` | `CAT-028` | `IN_SCOPE` | **`EVRA-COMP-099`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-127` | `HoverCard` | `CAT-028` | `MERGED_INTO_CANONICAL` | **`EVRA-COMP-099`** | `DEC-M223-Q21` |
| `CAND-128` | `EmptyState` | `CAT-029` | `IN_SCOPE` | **`EVRA-COMP-100`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-129` | `ErrorFallback` | `CAT-029` | `IN_SCOPE` | **`EVRA-COMP-101`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-130` | `StatusResult` | `CAT-029` | `RETIRED_PRE_V1_ALIAS` | **`EVRA-COMP-100`** | `DEC-M223-Q22` |
| `CAND-131` | `AppShell` | `CAT-030` | `IN_SCOPE` | **`EVRA-COMP-102`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-132` | `Grid` | `CAT-031` | `IN_SCOPE` | **`EVRA-COMP-103`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-133` | `SimpleGrid` | `CAT-031` | `MERGED_INTO_CANONICAL` | **`EVRA-COMP-103`** | `DEC-M223-Q23` |
| `CAND-134` | `MasonryGrid` | `CAT-031` | `IN_SCOPE` | **`EVRA-COMP-104`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-135` | `BentoGrid` | `CAT-031` | `MERGED_INTO_CANONICAL` | **`EVRA-COMP-103`** | `DEC-M223-Q23` |
| `CAND-136` | `SplitPane` | `CAT-032` | `IN_SCOPE` | **`EVRA-COMP-105`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-137` | `ResizablePanelGroup` | `CAT-032` | `MERGED_INTO_CANONICAL` | **`EVRA-COMP-105`** | `DEC-M223-Q24` |
| `CAND-138` | `Drawer` | `CAT-033` | `IN_SCOPE` | **`EVRA-COMP-106`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-139` | `SideSheet` | `CAT-033` | `RETIRED_PRE_V1_ALIAS` | **`EVRA-COMP-106`** | `DEC-M223-Q25` |
| `CAND-140` | `BottomSheet` | `CAT-033` | `IN_SCOPE` | **`EVRA-COMP-107`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-141` | `ActionSheet` | `CAT-033` | `IN_SCOPE` | **`EVRA-COMP-108`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-142` | `ScrollArea` | `CAT-034` | `IN_SCOPE` | **`EVRA-COMP-109`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-143` | `VirtualList` | `CAT-034` | `IN_SCOPE` | **`EVRA-COMP-110`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-144` | `VirtualGrid` | `CAT-034` | `DEFERRED` | **`NONE (DEFERRED)`** | `M223-SCOPE-GATE` |
| `CAND-145` | `StickyHeaderSection` | `CAT-034` | `IN_SCOPE` | **`EVRA-COMP-111`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-146` | `Container` | `CAT-035` | `IN_SCOPE` | **`EVRA-COMP-112`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-147` | `SafeAreaContainer` | `CAT-035` | `IN_SCOPE` | **`EVRA-COMP-113`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-148` | `MasterDetailLayout` | `CAT-035` | `IN_SCOPE` | **`EVRA-COMP-114`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-149` | `ResponsiveStack` | `CAT-035` | `RETIRED_PRE_V1_ALIAS` | **`EVRA-COMP-002`** | `DEC-M223-Q26` |
| `CAND-150` | `Calendar` | `CAT-036` | `IN_SCOPE` | **`EVRA-COMP-115`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-151` | `RangeCalendar` | `CAT-036` | `MERGED_INTO_CANONICAL` | **`EVRA-COMP-115`** | `DEC-M223-Q27` |
| `CAND-152` | `MonthYearGrid` | `CAT-036` | `COMPOUND_SUBCOMPONENT` | **`EVRA-COMP-115`** | `DEC-M223-Q27` |
| `CAND-153` | `TimeClock` | `CAT-036` | `IN_SCOPE` | **`EVRA-COMP-116`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-154` | `CalendarHeaderControls` | `CAT-036` | `COMPOUND_SUBCOMPONENT` | **`EVRA-COMP-115`** | `DEC-M223-Q27` |
| `CAND-155` | `EventCalendar` | `CAT-037` | `IN_SCOPE` | **`EVRA-COMP-117`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-156` | `WeekScheduleGrid` | `CAT-037` | `COMPOUND_SUBCOMPONENT` | **`EVRA-COMP-117`** | `DEC-M223-Q28` |
| `CAND-157` | `ResourceTimeline` | `CAT-037` | `DEFERRED` | **`NONE (DEFERRED)`** | `M223-SCOPE-GATE` |
| `CAND-158` | `AgendaView` | `CAT-037` | `COMPOUND_SUBCOMPONENT` | **`EVRA-COMP-117`** | `DEC-M223-Q28` |
| `CAND-159` | `TimeSlotPicker` | `CAT-037` | `IN_SCOPE` | **`EVRA-COMP-118`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-160` | `CommandPalette` | `CAT-038` | `IN_SCOPE` | **`EVRA-COMP-119`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-161` | `Kbd` | `CAT-038` | `IN_SCOPE` | **`EVRA-COMP-120`** | `DEC-M223-Q42` |
| `CAND-162` | `RichTextEditor` | `CAT-039` | `DEFERRED` | **`NONE (DEFERRED)`** | `M223-SCOPE-GATE` |
| `CAND-163` | `MarkdownEditor` | `CAT-039` | `IN_SCOPE` | **`EVRA-COMP-121`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-164` | `MarkdownRenderer` | `CAT-039` | `IN_SCOPE` | **`EVRA-COMP-122`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-165` | `CodeBlock` | `CAT-040` | `IN_SCOPE` | **`EVRA-COMP-123`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-166` | `DiffViewer` | `CAT-040` | `IN_SCOPE` | **`EVRA-COMP-124`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-167` | `JsonInspector` | `CAT-040` | `IN_SCOPE` | **`EVRA-COMP-125`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-168` | `TerminalLogViewer` | `CAT-040` | `DEFERRED` | **`NONE (DEFERRED)`** | `M223-SCOPE-GATE` |
| `CAND-169` | `SortableList` | `CAT-041` | `IN_SCOPE` | **`EVRA-COMP-126`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-170` | `SortableGrid` | `CAT-041` | `DEFERRED` | **`NONE (DEFERRED)`** | `M223-SCOPE-GATE` |
| `CAND-171` | `FilterBar` | `CAT-042` | `IN_SCOPE` | **`EVRA-COMP-127`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-172` | `FacetedFilterGroup` | `CAT-042` | `IN_SCOPE` | **`EVRA-COMP-128`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-173` | `QueryBuilder` | `CAT-042` | `DEFERRED` | **`NONE (DEFERRED)`** | `M223-SCOPE-GATE` |
| `CAND-174` | `SortSelector` | `CAT-042` | `IN_SCOPE` | **`EVRA-COMP-129`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-175` | `Tour` | `CAT-043` | `IN_SCOPE` | **`EVRA-COMP-130`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-176` | `Coachmark` | `CAT-043` | `MERGED_INTO_CANONICAL` | **`EVRA-COMP-130`** | `DEC-M223-Q29` |
| `CAND-177` | `OnboardingChecklist` | `CAT-043` | `IN_SCOPE` | **`EVRA-COMP-131`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-178` | `FeatureBeacon` | `CAT-043` | `IN_SCOPE` | **`EVRA-COMP-132`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-179` | `ThemeProvider` | `CAT-044` | `IN_SCOPE` | **`EVRA-COMP-133`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-180` | `EvraProvider` | `CAT-044` | `IN_SCOPE` | **`EVRA-COMP-134`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-181` | `DirectionProvider` | `CAT-044` | `IN_SCOPE` | **`EVRA-COMP-135`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-182` | `ReducedMotionProvider` | `CAT-044` | `IN_SCOPE` | **`EVRA-COMP-136`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-183` | `Portal` | `CAT-045` | `IN_SCOPE` | **`EVRA-COMP-137`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-184` | `PortalHost` | `CAT-045` | `IN_SCOPE` | **`EVRA-COMP-138`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-185` | `Overlay` | `CAT-045` | `IN_SCOPE` | **`EVRA-COMP-139`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-186` | `Backdrop` | `CAT-045` | `RETIRED_PRE_V1_ALIAS` | **`EVRA-COMP-139`** | `DEC-M223-Q30` |
| `CAND-187` | `OverlayLayer` | `CAT-046` | `COMPOUND_SUBCOMPONENT` | **`EVRA-COMP-142`** | `DEC-M223-Q30` |
| `CAND-188` | `FocusScope` | `CAT-046` | `IN_SCOPE` | **`EVRA-COMP-140`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-189` | `RovingFocusGroup` | `CAT-046` | `IN_SCOPE` | **`EVRA-COMP-141`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-190` | `DismissableLayer` | `CAT-046` | `IN_SCOPE` | **`EVRA-COMP-142`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-191` | `ScrollLock` | `CAT-046` | `IN_SCOPE` | **`EVRA-COMP-143`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-192` | `VisuallyHidden` | `CAT-047` | `IN_SCOPE` | **`EVRA-COMP-144`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-193` | `LiveRegion` | `CAT-047` | `IN_SCOPE` | **`EVRA-COMP-145`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-194` | `AccessibilityAnnouncer` | `CAT-047` | `MERGED_INTO_CANONICAL` | **`EVRA-COMP-145`** | `DEC-M223-Q31` |
| `CAND-195` | `SkipLink` | `CAT-047` | `IN_SCOPE` | **`EVRA-COMP-146`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-196` | `FloatingAnchor` | `CAT-048` | `IN_SCOPE` | **`EVRA-COMP-147`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-197` | `Positioner` | `CAT-048` | `IN_SCOPE` | **`EVRA-COMP-148`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-198` | `FloatingArrow` | `CAT-048` | `COMPOUND_SUBCOMPONENT` | **`EVRA-COMP-148`** | `DEC-M223-Q32` |
| `CAND-199` | `ClientOnly` | `CAT-049` | `IN_SCOPE` | **`EVRA-COMP-149`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-200` | `NoSsr` | `CAT-049` | `RETIRED_PRE_V1_ALIAS` | **`EVRA-COMP-149`** | `DEC-M223-Q33` |
| `CAND-201` | `ErrorBoundary` | `CAT-049` | `IN_SCOPE` | **`EVRA-COMP-150`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-202` | `ThemeInitScript` | `CAT-049` | `IN_SCOPE` | **`EVRA-COMP-151`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-203` | `BreakpointShow` | `CAT-050` | `IN_SCOPE` | **`EVRA-COMP-152`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-204` | `BreakpointHide` | `CAT-050` | `MERGED_INTO_CANONICAL` | **`EVRA-COMP-152`** | `DEC-M223-Q34` |
| `CAND-205` | `ResizeObserverBox` | `CAT-050` | `IN_SCOPE` | **`EVRA-COMP-153`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-206` | `ViewportSentinel` | `CAT-050` | `IN_SCOPE` | **`EVRA-COMP-154`** | `M223-SCOPE-GATE / BASELINE` |
| `CAND-207` | `OutsidePressDetector` | `CAT-050` | `IN_SCOPE` | **`EVRA-COMP-155`** | `DEC-M223-Q35` |
