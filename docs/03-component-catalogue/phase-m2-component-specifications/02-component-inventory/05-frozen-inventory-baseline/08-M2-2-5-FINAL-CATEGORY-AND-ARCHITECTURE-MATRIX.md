# Phase 03 M2.2.5 — Final Category & Architecture Classification Matrix

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-372` |
| **Title** | Phase 03 M2.2.5 — Final Category & Architecture Classification Matrix |
| **Version** | `1.0.0` |
| **Status** | `APPROVED` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Approved Date** | `2026-12-17` |
| **Approved By** | `Ezhil` *(Maintainer — `APPROVE_M2_2_5` / `APPROVED — ALL REMAINING PHASE 03 MILESTONES`)* |
| **Owner** | Principal Component Tier Architect |
| **Reviewer** | `Ezhil` *(Maintainer)* |
| **Approval Status** | `APPROVED` |
| **Baseline State** | `FROZEN` *(v1.0.0 Canonical Inventory Baseline)* |
| **Source References** | `EVRA-ADR-003`, `EVRA-DOC-323`, `EVRA-DOC-356` |
| **Related Documents** | [09-M2-2-5-FINAL-PLATFORM-COVERAGE-MATRIX.md](./09-M2-2-5-FINAL-PLATFORM-COVERAGE-MATRIX.md) |
| **Scope** | Frozen `EVRA-ADR-003` distribution: `35` `STYLED_ONLY`, `33` `STYLED_WITH_BASIC_BEHAVIOR`, `87` `HEADLESS_AND_STYLED`. |
| **Purpose** | Lock per-component hybrid architecture tiers. |

## Change History

| Version | Date | Author | Summary of Change | Approval Status |
|---|---|---|---|---|
| `1.0.0` | `2026-12-17` | Principal Component Tier Architect | Established frozen v1.0.0 canonical component inventory baseline atop M2.2.4 SHA `3c1a7673fc0c2f6b4e92733adf2f178d52f9601e`. | `APPROVED` |

---

## 1. Frozen `EVRA-ADR-003` Totals (`155` Canonical Components)

* `STYLED_ONLY`: **`35`** | `STYLED_WITH_BASIC_BEHAVIOR`: **`33`** | `HEADLESS_AND_STYLED`: **`87`**

| Comp ID | Name | `CAT-ID` | Architecture Tier |
|---|---|---|---|
| `EVRA-COMP-001` | `Box` | `CAT-001` | `STYLED_ONLY` |
| `EVRA-COMP-002` | `Stack` | `CAT-001` | `STYLED_ONLY` |
| `EVRA-COMP-003` | `Flex` | `CAT-001` | `STYLED_ONLY` |
| `EVRA-COMP-004` | `Spacer` | `CAT-001` | `STYLED_ONLY` |
| `EVRA-COMP-005` | `AspectRatio` | `CAT-001` | `STYLED_ONLY` |
| `EVRA-COMP-006` | `Typography` | `CAT-002` | `STYLED_ONLY` |
| `EVRA-COMP-007` | `Heading` | `CAT-002` | `STYLED_ONLY` |
| `EVRA-COMP-008` | `InlineCode` | `CAT-002` | `STYLED_ONLY` |
| `EVRA-COMP-009` | `Blockquote` | `CAT-002` | `STYLED_ONLY` |
| `EVRA-COMP-010` | `HighlightText` | `CAT-002` | `STYLED_ONLY` |
| `EVRA-COMP-011` | `Button` | `CAT-003` | `STYLED_WITH_BASIC_BEHAVIOR` |
| `EVRA-COMP-012` | `IconButton` | `CAT-003` | `STYLED_WITH_BASIC_BEHAVIOR` |
| `EVRA-COMP-013` | `ToggleButton` | `CAT-003` | `STYLED_WITH_BASIC_BEHAVIOR` |
| `EVRA-COMP-014` | `ButtonGroup` | `CAT-003` | `STYLED_WITH_BASIC_BEHAVIOR` |
| `EVRA-COMP-015` | `SplitButton` | `CAT-003` | `STYLED_WITH_BASIC_BEHAVIOR` |
| `EVRA-COMP-016` | `Icon` | `CAT-004` | `STYLED_ONLY` |
| `EVRA-COMP-017` | `Divider` | `CAT-005` | `STYLED_ONLY` |
| `EVRA-COMP-018` | `Surface` | `CAT-006` | `STYLED_ONLY` |
| `EVRA-COMP-019` | `Form` | `CAT-007` | `STYLED_WITH_BASIC_BEHAVIOR` |
| `EVRA-COMP-020` | `FormField` | `CAT-007` | `HEADLESS_AND_STYLED` |
| `EVRA-COMP-021` | `FormLabel` | `CAT-007` | `STYLED_ONLY` |
| `EVRA-COMP-022` | `FormHelperText` | `CAT-007` | `STYLED_ONLY` |
| `EVRA-COMP-023` | `FormErrorMessage` | `CAT-007` | `STYLED_ONLY` |
| `EVRA-COMP-024` | `Fieldset` | `CAT-007` | `STYLED_ONLY` |
| `EVRA-COMP-025` | `Input` | `CAT-008` | `STYLED_WITH_BASIC_BEHAVIOR` |
| `EVRA-COMP-026` | `TextField` | `CAT-008` | `STYLED_WITH_BASIC_BEHAVIOR` |
| `EVRA-COMP-027` | `Textarea` | `CAT-008` | `STYLED_WITH_BASIC_BEHAVIOR` |
| `EVRA-COMP-028` | `PasswordInput` | `CAT-008` | `STYLED_WITH_BASIC_BEHAVIOR` |
| `EVRA-COMP-029` | `SearchInput` | `CAT-008` | `STYLED_WITH_BASIC_BEHAVIOR` |
| `EVRA-COMP-030` | `MaskedInput` | `CAT-008` | `HEADLESS_AND_STYLED` |
| `EVRA-COMP-031` | `NumberInput` | `CAT-009` | `HEADLESS_AND_STYLED` |
| `EVRA-COMP-032` | `Slider` | `CAT-009` | `HEADLESS_AND_STYLED` |
| `EVRA-COMP-033` | `Rating` | `CAT-009` | `HEADLESS_AND_STYLED` |
| `EVRA-COMP-034` | `Checkbox` | `CAT-010` | `HEADLESS_AND_STYLED` |
| `EVRA-COMP-035` | `CheckboxGroup` | `CAT-010` | `HEADLESS_AND_STYLED` |
| `EVRA-COMP-036` | `Radio` | `CAT-010` | `HEADLESS_AND_STYLED` |
| `EVRA-COMP-037` | `RadioGroup` | `CAT-010` | `HEADLESS_AND_STYLED` |
| `EVRA-COMP-038` | `Switch` | `CAT-010` | `HEADLESS_AND_STYLED` |
| `EVRA-COMP-039` | `Select` | `CAT-011` | `HEADLESS_AND_STYLED` |
| `EVRA-COMP-040` | `Option` | `CAT-011` | `HEADLESS_AND_STYLED` |
| `EVRA-COMP-041` | `Autocomplete` | `CAT-011` | `HEADLESS_AND_STYLED` |
| `EVRA-COMP-042` | `Combobox` | `CAT-011` | `HEADLESS_AND_STYLED` |
| `EVRA-COMP-043` | `DatePicker` | `CAT-012` | `HEADLESS_AND_STYLED` |
| `EVRA-COMP-044` | `DateRangePicker` | `CAT-012` | `HEADLESS_AND_STYLED` |
| `EVRA-COMP-045` | `TimePicker` | `CAT-012` | `HEADLESS_AND_STYLED` |
| `EVRA-COMP-046` | `DateTimePicker` | `CAT-012` | `HEADLESS_AND_STYLED` |
| `EVRA-COMP-047` | `DateField` | `CAT-012` | `HEADLESS_AND_STYLED` |
| `EVRA-COMP-048` | `FileUpload` | `CAT-013` | `HEADLESS_AND_STYLED` |
| `EVRA-COMP-049` | `Dropzone` | `CAT-013` | `HEADLESS_AND_STYLED` |
| `EVRA-COMP-050` | `PinInput` | `CAT-014` | `HEADLESS_AND_STYLED` |
| `EVRA-COMP-051` | `TagInput` | `CAT-014` | `HEADLESS_AND_STYLED` |
| `EVRA-COMP-052` | `ColorInput` | `CAT-014` | `HEADLESS_AND_STYLED` |
| `EVRA-COMP-053` | `Link` | `CAT-015` | `STYLED_WITH_BASIC_BEHAVIOR` |
| `EVRA-COMP-054` | `NavBar` | `CAT-015` | `HEADLESS_AND_STYLED` |
| `EVRA-COMP-055` | `NavRail` | `CAT-015` | `HEADLESS_AND_STYLED` |
| `EVRA-COMP-056` | `BottomNavBar` | `CAT-015` | `HEADLESS_AND_STYLED` |
| `EVRA-COMP-057` | `Tabs` | `CAT-016` | `HEADLESS_AND_STYLED` |
| `EVRA-COMP-058` | `SegmentedControl` | `CAT-016` | `HEADLESS_AND_STYLED` |
| `EVRA-COMP-059` | `Breadcrumbs` | `CAT-016` | `STYLED_WITH_BASIC_BEHAVIOR` |
| `EVRA-COMP-060` | `Stepper` | `CAT-016` | `HEADLESS_AND_STYLED` |
| `EVRA-COMP-061` | `Menu` | `CAT-017` | `HEADLESS_AND_STYLED` |
| `EVRA-COMP-062` | `ContextMenu` | `CAT-017` | `HEADLESS_AND_STYLED` |
| `EVRA-COMP-063` | `Pagination` | `CAT-017` | `HEADLESS_AND_STYLED` |
| `EVRA-COMP-064` | `Avatar` | `CAT-018` | `STYLED_WITH_BASIC_BEHAVIOR` |
| `EVRA-COMP-065` | `AvatarGroup` | `CAT-018` | `STYLED_ONLY` |
| `EVRA-COMP-066` | `Badge` | `CAT-018` | `STYLED_ONLY` |
| `EVRA-COMP-067` | `Tag` | `CAT-018` | `STYLED_WITH_BASIC_BEHAVIOR` |
| `EVRA-COMP-068` | `Chip` | `CAT-018` | `STYLED_WITH_BASIC_BEHAVIOR` |
| `EVRA-COMP-069` | `Card` | `CAT-019` | `STYLED_ONLY` |
| `EVRA-COMP-070` | `StatCard` | `CAT-019` | `STYLED_ONLY` |
| `EVRA-COMP-071` | `Accordion` | `CAT-019` | `HEADLESS_AND_STYLED` |
| `EVRA-COMP-072` | `Collapsible` | `CAT-019` | `HEADLESS_AND_STYLED` |
| `EVRA-COMP-073` | `List` | `CAT-020` | `STYLED_ONLY` |
| `EVRA-COMP-074` | `DescriptionList` | `CAT-020` | `STYLED_ONLY` |
| `EVRA-COMP-075` | `TreeView` | `CAT-020` | `HEADLESS_AND_STYLED` |
| `EVRA-COMP-076` | `Timeline` | `CAT-020` | `STYLED_ONLY` |
| `EVRA-COMP-077` | `Table` | `CAT-021` | `STYLED_ONLY` |
| `EVRA-COMP-078` | `DataTable` | `CAT-021` | `HEADLESS_AND_STYLED` |
| `EVRA-COMP-079` | `Image` | `CAT-022` | `STYLED_WITH_BASIC_BEHAVIOR` |
| `EVRA-COMP-080` | `Carousel` | `CAT-022` | `HEADLESS_AND_STYLED` |
| `EVRA-COMP-081` | `ImageGallery` | `CAT-022` | `HEADLESS_AND_STYLED` |
| `EVRA-COMP-082` | `ChartContainer` | `CAT-023` | `HEADLESS_AND_STYLED` |
| `EVRA-COMP-083` | `BarChart` | `CAT-023` | `HEADLESS_AND_STYLED` |
| `EVRA-COMP-084` | `LineChart` | `CAT-023` | `HEADLESS_AND_STYLED` |
| `EVRA-COMP-085` | `AreaChart` | `CAT-023` | `HEADLESS_AND_STYLED` |
| `EVRA-COMP-086` | `PieChart` | `CAT-023` | `HEADLESS_AND_STYLED` |
| `EVRA-COMP-087` | `Sparkline` | `CAT-023` | `STYLED_ONLY` |
| `EVRA-COMP-088` | `Alert` | `CAT-024` | `STYLED_WITH_BASIC_BEHAVIOR` |
| `EVRA-COMP-089` | `Banner` | `CAT-024` | `STYLED_WITH_BASIC_BEHAVIOR` |
| `EVRA-COMP-090` | `Toast` | `CAT-025` | `HEADLESS_AND_STYLED` |
| `EVRA-COMP-091` | `ToastProvider` | `CAT-025` | `HEADLESS_AND_STYLED` |
| `EVRA-COMP-092` | `Spinner` | `CAT-026` | `STYLED_WITH_BASIC_BEHAVIOR` |
| `EVRA-COMP-093` | `Progress` | `CAT-026` | `STYLED_WITH_BASIC_BEHAVIOR` |
| `EVRA-COMP-094` | `Skeleton` | `CAT-026` | `STYLED_ONLY` |
| `EVRA-COMP-095` | `LoadingOverlay` | `CAT-026` | `STYLED_WITH_BASIC_BEHAVIOR` |
| `EVRA-COMP-096` | `Dialog` | `CAT-027` | `HEADLESS_AND_STYLED` |
| `EVRA-COMP-097` | `AlertDialog` | `CAT-027` | `HEADLESS_AND_STYLED` |
| `EVRA-COMP-098` | `Tooltip` | `CAT-028` | `HEADLESS_AND_STYLED` |
| `EVRA-COMP-099` | `Popover` | `CAT-028` | `HEADLESS_AND_STYLED` |
| `EVRA-COMP-100` | `EmptyState` | `CAT-029` | `STYLED_ONLY` |
| `EVRA-COMP-101` | `ErrorFallback` | `CAT-029` | `STYLED_WITH_BASIC_BEHAVIOR` |
| `EVRA-COMP-102` | `AppShell` | `CAT-030` | `HEADLESS_AND_STYLED` |
| `EVRA-COMP-103` | `Grid` | `CAT-031` | `STYLED_ONLY` |
| `EVRA-COMP-104` | `MasonryGrid` | `CAT-031` | `STYLED_WITH_BASIC_BEHAVIOR` |
| `EVRA-COMP-105` | `SplitPane` | `CAT-032` | `HEADLESS_AND_STYLED` |
| `EVRA-COMP-106` | `Drawer` | `CAT-033` | `HEADLESS_AND_STYLED` |
| `EVRA-COMP-107` | `BottomSheet` | `CAT-033` | `HEADLESS_AND_STYLED` |
| `EVRA-COMP-108` | `ActionSheet` | `CAT-033` | `HEADLESS_AND_STYLED` |
| `EVRA-COMP-109` | `ScrollArea` | `CAT-034` | `HEADLESS_AND_STYLED` |
| `EVRA-COMP-110` | `VirtualList` | `CAT-034` | `HEADLESS_AND_STYLED` |
| `EVRA-COMP-111` | `StickyHeaderSection` | `CAT-034` | `STYLED_WITH_BASIC_BEHAVIOR` |
| `EVRA-COMP-112` | `Container` | `CAT-035` | `STYLED_ONLY` |
| `EVRA-COMP-113` | `SafeAreaContainer` | `CAT-035` | `STYLED_ONLY` |
| `EVRA-COMP-114` | `MasterDetailLayout` | `CAT-035` | `HEADLESS_AND_STYLED` |
| `EVRA-COMP-115` | `Calendar` | `CAT-036` | `HEADLESS_AND_STYLED` |
| `EVRA-COMP-116` | `TimeClock` | `CAT-036` | `HEADLESS_AND_STYLED` |
| `EVRA-COMP-117` | `EventCalendar` | `CAT-037` | `HEADLESS_AND_STYLED` |
| `EVRA-COMP-118` | `TimeSlotPicker` | `CAT-037` | `HEADLESS_AND_STYLED` |
| `EVRA-COMP-119` | `CommandPalette` | `CAT-038` | `HEADLESS_AND_STYLED` |
| `EVRA-COMP-120` | `Kbd` | `CAT-038` | `STYLED_ONLY` |
| `EVRA-COMP-121` | `MarkdownEditor` | `CAT-039` | `HEADLESS_AND_STYLED` |
| `EVRA-COMP-122` | `MarkdownRenderer` | `CAT-039` | `STYLED_ONLY` |
| `EVRA-COMP-123` | `CodeBlock` | `CAT-040` | `STYLED_WITH_BASIC_BEHAVIOR` |
| `EVRA-COMP-124` | `DiffViewer` | `CAT-040` | `HEADLESS_AND_STYLED` |
| `EVRA-COMP-125` | `JsonInspector` | `CAT-040` | `HEADLESS_AND_STYLED` |
| `EVRA-COMP-126` | `SortableList` | `CAT-041` | `HEADLESS_AND_STYLED` |
| `EVRA-COMP-127` | `FilterBar` | `CAT-042` | `HEADLESS_AND_STYLED` |
| `EVRA-COMP-128` | `FacetedFilterGroup` | `CAT-042` | `HEADLESS_AND_STYLED` |
| `EVRA-COMP-129` | `SortSelector` | `CAT-042` | `HEADLESS_AND_STYLED` |
| `EVRA-COMP-130` | `Tour` | `CAT-043` | `HEADLESS_AND_STYLED` |
| `EVRA-COMP-131` | `OnboardingChecklist` | `CAT-043` | `STYLED_WITH_BASIC_BEHAVIOR` |
| `EVRA-COMP-132` | `FeatureBeacon` | `CAT-043` | `STYLED_ONLY` |
| `EVRA-COMP-133` | `ThemeProvider` | `CAT-044` | `HEADLESS_AND_STYLED` |
| `EVRA-COMP-134` | `EvraProvider` | `CAT-044` | `HEADLESS_AND_STYLED` |
| `EVRA-COMP-135` | `DirectionProvider` | `CAT-044` | `HEADLESS_AND_STYLED` |
| `EVRA-COMP-136` | `ReducedMotionProvider` | `CAT-044` | `HEADLESS_AND_STYLED` |
| `EVRA-COMP-137` | `Portal` | `CAT-045` | `HEADLESS_AND_STYLED` |
| `EVRA-COMP-138` | `PortalHost` | `CAT-045` | `HEADLESS_AND_STYLED` |
| `EVRA-COMP-139` | `Overlay` | `CAT-045` | `STYLED_WITH_BASIC_BEHAVIOR` |
| `EVRA-COMP-140` | `FocusScope` | `CAT-046` | `HEADLESS_AND_STYLED` |
| `EVRA-COMP-141` | `RovingFocusGroup` | `CAT-046` | `HEADLESS_AND_STYLED` |
| `EVRA-COMP-142` | `DismissableLayer` | `CAT-046` | `HEADLESS_AND_STYLED` |
| `EVRA-COMP-143` | `ScrollLock` | `CAT-046` | `HEADLESS_AND_STYLED` |
| `EVRA-COMP-144` | `VisuallyHidden` | `CAT-047` | `STYLED_ONLY` |
| `EVRA-COMP-145` | `LiveRegion` | `CAT-047` | `HEADLESS_AND_STYLED` |
| `EVRA-COMP-146` | `SkipLink` | `CAT-047` | `STYLED_WITH_BASIC_BEHAVIOR` |
| `EVRA-COMP-147` | `FloatingAnchor` | `CAT-048` | `HEADLESS_AND_STYLED` |
| `EVRA-COMP-148` | `Positioner` | `CAT-048` | `HEADLESS_AND_STYLED` |
| `EVRA-COMP-149` | `ClientOnly` | `CAT-049` | `STYLED_WITH_BASIC_BEHAVIOR` |
| `EVRA-COMP-150` | `ErrorBoundary` | `CAT-049` | `HEADLESS_AND_STYLED` |
| `EVRA-COMP-151` | `ThemeInitScript` | `CAT-049` | `STYLED_WITH_BASIC_BEHAVIOR` |
| `EVRA-COMP-152` | `BreakpointShow` | `CAT-050` | `STYLED_WITH_BASIC_BEHAVIOR` |
| `EVRA-COMP-153` | `ResizeObserverBox` | `CAT-050` | `HEADLESS_AND_STYLED` |
| `EVRA-COMP-154` | `ViewportSentinel` | `CAT-050` | `HEADLESS_AND_STYLED` |
| `EVRA-COMP-155` | `OutsidePressDetector` | `CAT-050` | `STYLED_WITH_BASIC_BEHAVIOR` |
