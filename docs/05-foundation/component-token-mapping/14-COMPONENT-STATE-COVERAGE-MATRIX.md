# Component Interaction-State Coverage Matrix

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-612` |
| **Title** | Component Interaction-State Coverage Matrix |
| **Version** | `1.0.1` |
| **Status** | `APPROVED` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Design Systems Architect & Token Mapping Lead |
| **Reviewer** | `Ezhil` *(Maintainer Review Gate; authoritative approvals via `EVRA-DOC-597`)* |
| **Purpose** | Document applicable interactive states (`Disabled`, `Loading`, `Error/Invalid`, `ReadOnly`, `Selected/Checked`, `Focus-Visible`, `Hover [Web] / Pressed [Native]`) across all 155 components without assigning irrelevant states to static or non-visual primitives. |
| **Scope** | Interaction-state token coverage across `EVRA-COMP-001`–`155`. |
| **Related Documents** | [01-MASTER-155-COMPONENT-TOKEN-MAPPING-MATRIX.md](./01-MASTER-155-COMPONENT-TOKEN-MAPPING-MATRIX.md), [15-ACCESSIBILITY-AND-CONTRAST-TRACEABILITY-MATRIX.md](./15-ACCESSIBILITY-AND-CONTRAST-TRACEABILITY-MATRIX.md) |

## Change History

| Version | Date | Author | Summary of Change | Approval Status |
|---|---|---|---|---|
| `1.0.0` | `2026-12-17` | Principal Design Systems Architect | Authored M05.6 component token mapping deliverable atop `EVRA-DOC-597` (`db12c9f`). | `IN_REVIEW` |
| `1.0.1` | `2026-12-17` | Documentation Governance Engineer *(Maintainer Authority: Ezhil)* | Promoted `IN_REVIEW` -> `APPROVED` under `DEC-P5-M058-001` (`ACCEPT_M05_8_CLOSURE`, [`EVRA-DOC-625`](../16-PHASE-05-MAINTAINER-FINAL-DECISION-RECORD.md)); technical content, carried scalar notes, technical risks, and `NOT_TESTED` runtime gates preserved. | `APPROVED` |

---
| Comp ID | Component | Disabled | Loading | Error / Invalid | ReadOnly | Selected / Checked | Focus-Visible | Web Hover / RN Pressed |
|---|---|---|---|---|---|---|---|---|
| `EVRA-COMP-001` | `Box` | — | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-002` | `Stack` | N/A | N/A | N/A | N/A | N/A | N/A | N/A |
| `EVRA-COMP-003` | `Flex` | N/A | N/A | N/A | N/A | N/A | N/A | N/A |
| `EVRA-COMP-004` | `Spacer` | N/A | N/A | N/A | N/A | N/A | N/A | N/A |
| `EVRA-COMP-005` | `AspectRatio` | N/A | N/A | N/A | N/A | N/A | N/A | N/A |
| `EVRA-COMP-006` | `Typography` | — | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-007` | `Heading` | — | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-008` | `InlineCode` | — | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-009` | `Blockquote` | — | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-010` | `HighlightText` | — | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-011` | `Button` | Mapped | Mapped | — | — | — | Mapped | Mapped |
| `EVRA-COMP-012` | `IconButton` | Mapped | Mapped | — | — | — | Mapped | Mapped |
| `EVRA-COMP-013` | `ToggleButton` | Mapped | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-014` | `ButtonGroup` | Mapped | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-015` | `SplitButton` | Mapped | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-016` | `Icon` | — | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-017` | `Divider` | — | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-018` | `Surface` | — | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-019` | `Form` | Mapped | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-020` | `FormField` | Mapped | — | Mapped | Mapped | — | Mapped | Mapped |
| `EVRA-COMP-021` | `FormLabel` | — | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-022` | `FormHelperText` | — | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-023` | `FormErrorMessage` | — | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-024` | `Fieldset` | Mapped | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-025` | `Input` | Mapped | — | Mapped | Mapped | — | Mapped | Mapped |
| `EVRA-COMP-026` | `TextField` | Mapped | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-027` | `Textarea` | Mapped | — | — | Mapped | — | Mapped | Mapped |
| `EVRA-COMP-028` | `PasswordInput` | Mapped | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-029` | `SearchInput` | Mapped | Mapped | — | — | — | Mapped | Mapped |
| `EVRA-COMP-030` | `MaskedInput` | Mapped | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-031` | `NumberInput` | Mapped | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-032` | `Slider` | Mapped | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-033` | `Rating` | Mapped | — | — | Mapped | — | Mapped | Mapped |
| `EVRA-COMP-034` | `Checkbox` | Mapped | — | Mapped | — | Mapped | Mapped | Mapped |
| `EVRA-COMP-035` | `CheckboxGroup` | Mapped | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-036` | `Radio` | Mapped | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-037` | `RadioGroup` | Mapped | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-038` | `Switch` | Mapped | — | — | — | Mapped | Mapped | Mapped |
| `EVRA-COMP-039` | `Select` | Mapped | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-040` | `Option` | Mapped | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-041` | `Autocomplete` | Mapped | Mapped | — | — | — | Mapped | Mapped |
| `EVRA-COMP-042` | `Combobox` | Mapped | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-043` | `DatePicker` | Mapped | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-044` | `DateRangePicker` | Mapped | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-045` | `TimePicker` | Mapped | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-046` | `DateTimePicker` | Mapped | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-047` | `DateField` | Mapped | — | — | Mapped | — | Mapped | Mapped |
| `EVRA-COMP-048` | `FileUpload` | Mapped | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-049` | `Dropzone` | Mapped | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-050` | `PinInput` | Mapped | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-051` | `TagInput` | Mapped | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-052` | `ColorInput` | Mapped | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-053` | `Link` | Mapped | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-054` | `NavBar` | — | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-055` | `NavRail` | — | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-056` | `BottomNavBar` | — | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-057` | `Tabs` | — | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-058` | `SegmentedControl` | Mapped | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-059` | `Breadcrumbs` | — | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-060` | `Stepper` | — | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-061` | `Menu` | — | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-062` | `ContextMenu` | Mapped | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-063` | `Pagination` | Mapped | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-064` | `Avatar` | — | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-065` | `AvatarGroup` | — | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-066` | `Badge` | — | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-067` | `Tag` | Mapped | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-068` | `Chip` | Mapped | — | — | — | Mapped | Mapped | Mapped |
| `EVRA-COMP-069` | `Card` | — | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-070` | `StatCard` | — | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-071` | `Accordion` | Mapped | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-072` | `Collapsible` | Mapped | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-073` | `List` | — | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-074` | `DescriptionList` | — | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-075` | `TreeView` | — | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-076` | `Timeline` | — | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-077` | `Table` | — | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-078` | `DataTable` | — | Mapped | — | — | — | Mapped | Mapped |
| `EVRA-COMP-079` | `Image` | — | Mapped | — | — | — | Mapped | Mapped |
| `EVRA-COMP-080` | `Carousel` | — | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-081` | `ImageGallery` | — | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-082` | `ChartContainer` | — | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-083` | `BarChart` | — | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-084` | `LineChart` | — | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-085` | `AreaChart` | — | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-086` | `PieChart` | — | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-087` | `Sparkline` | — | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-088` | `Alert` | — | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-089` | `Banner` | — | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-090` | `Toast` | — | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-091` | `ToastProvider` | — | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-092` | `Spinner` | — | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-093` | `Progress` | — | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-094` | `Skeleton` | — | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-095` | `LoadingOverlay` | — | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-096` | `Dialog` | — | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-097` | `AlertDialog` | — | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-098` | `Tooltip` | Mapped | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-099` | `Popover` | — | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-100` | `EmptyState` | — | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-101` | `ErrorFallback` | — | — | Mapped | — | — | Mapped | Mapped |
| `EVRA-COMP-102` | `AppShell` | — | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-103` | `Grid` | N/A | N/A | N/A | N/A | N/A | N/A | N/A |
| `EVRA-COMP-104` | `MasonryGrid` | N/A | N/A | N/A | N/A | N/A | N/A | N/A |
| `EVRA-COMP-105` | `SplitPane` | — | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-106` | `Drawer` | — | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-107` | `BottomSheet` | — | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-108` | `ActionSheet` | — | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-109` | `ScrollArea` | — | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-110` | `VirtualList` | — | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-111` | `StickyHeaderSection` | — | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-112` | `Container` | N/A | N/A | N/A | N/A | N/A | N/A | N/A |
| `EVRA-COMP-113` | `SafeAreaContainer` | — | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-114` | `MasterDetailLayout` | — | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-115` | `Calendar` | — | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-116` | `TimeClock` | Mapped | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-117` | `EventCalendar` | — | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-118` | `TimeSlotPicker` | Mapped | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-119` | `CommandPalette` | — | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-120` | `Kbd` | — | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-121` | `MarkdownEditor` | Mapped | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-122` | `MarkdownRenderer` | — | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-123` | `CodeBlock` | — | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-124` | `DiffViewer` | — | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-125` | `JsonInspector` | — | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-126` | `SortableList` | Mapped | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-127` | `FilterBar` | — | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-128` | `FacetedFilterGroup` | — | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-129` | `SortSelector` | — | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-130` | `Tour` | — | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-131` | `OnboardingChecklist` | — | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-132` | `FeatureBeacon` | — | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-133` | `ThemeProvider` | N/A | N/A | N/A | N/A | N/A | N/A | N/A |
| `EVRA-COMP-134` | `EvraProvider` | N/A | N/A | N/A | N/A | N/A | N/A | N/A |
| `EVRA-COMP-135` | `DirectionProvider` | N/A | N/A | N/A | N/A | N/A | N/A | N/A |
| `EVRA-COMP-136` | `ReducedMotionProvider` | N/A | N/A | N/A | N/A | N/A | N/A | N/A |
| `EVRA-COMP-137` | `Portal` | N/A | N/A | N/A | N/A | N/A | N/A | N/A |
| `EVRA-COMP-138` | `PortalHost` | N/A | N/A | N/A | N/A | N/A | N/A | N/A |
| `EVRA-COMP-139` | `Overlay` | — | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-140` | `FocusScope` | N/A | N/A | N/A | N/A | N/A | N/A | N/A |
| `EVRA-COMP-141` | `RovingFocusGroup` | N/A | N/A | N/A | N/A | N/A | N/A | N/A |
| `EVRA-COMP-142` | `DismissableLayer` | N/A | N/A | N/A | N/A | N/A | N/A | N/A |
| `EVRA-COMP-143` | `ScrollLock` | N/A | N/A | N/A | N/A | N/A | N/A | N/A |
| `EVRA-COMP-144` | `VisuallyHidden` | N/A | N/A | N/A | N/A | N/A | N/A | N/A |
| `EVRA-COMP-145` | `LiveRegion` | N/A | N/A | N/A | N/A | N/A | N/A | N/A |
| `EVRA-COMP-146` | `SkipLink` | — | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-147` | `FloatingAnchor` | N/A | N/A | N/A | N/A | N/A | N/A | N/A |
| `EVRA-COMP-148` | `Positioner` | — | — | — | — | — | Mapped | Mapped |
| `EVRA-COMP-149` | `ClientOnly` | N/A | N/A | N/A | N/A | N/A | N/A | N/A |
| `EVRA-COMP-150` | `ErrorBoundary` | N/A | N/A | N/A | N/A | N/A | N/A | N/A |
| `EVRA-COMP-151` | `ThemeInitScript` | N/A | N/A | N/A | N/A | N/A | N/A | N/A |
| `EVRA-COMP-152` | `BreakpointShow` | N/A | N/A | N/A | N/A | N/A | N/A | N/A |
| `EVRA-COMP-153` | `ResizeObserverBox` | N/A | N/A | N/A | N/A | N/A | N/A | N/A |
| `EVRA-COMP-154` | `ViewportSentinel` | N/A | N/A | N/A | N/A | N/A | N/A | N/A |
| `EVRA-COMP-155` | `OutsidePressDetector` | N/A | N/A | N/A | N/A | N/A | N/A | N/A |
