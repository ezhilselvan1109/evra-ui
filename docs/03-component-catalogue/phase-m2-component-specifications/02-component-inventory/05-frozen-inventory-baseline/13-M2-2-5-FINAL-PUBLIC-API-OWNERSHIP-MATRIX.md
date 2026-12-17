# Phase 03 M2.2.5 — Final Public API Ownership Matrix

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-377` |
| **Title** | Phase 03 M2.2.5 — Final Public API Ownership Matrix |
| **Version** | `1.0.0` |
| **Status** | `APPROVED` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Approved Date** | `2026-12-17` |
| **Approved By** | `Ezhil` *(Maintainer — `APPROVE_M2_2_5` / `APPROVED — ALL REMAINING PHASE 03 MILESTONES`)* |
| **Owner** | Component API Architect |
| **Reviewer** | `Ezhil` *(Maintainer)* |
| **Approval Status** | `APPROVED` |
| **Baseline State** | `FROZEN` *(v1.0.0 Canonical Inventory Baseline)* |
| **Source References** | `EVRA-ADR-007`, `EVRA-ADR-009`, `EVRA-DOC-356` |
| **Related Documents** | [12-M2-2-5-FINAL-DEPENDENCY-AND-PACKAGE-OWNERSHIP-MATRIX.md](./12-M2-2-5-FINAL-DEPENDENCY-AND-PACKAGE-OWNERSHIP-MATRIX.md) |
| **Scope** | Defines canonical public exports, zero-ID JSX exports (`HStack`/`VStack`), & compound subpart exports. |
| **Purpose** | Prevent conflicting public exports. |

## Change History

| Version | Date | Author | Summary of Change | Approval Status |
|---|---|---|---|---|
| `1.0.0` | `2026-12-17` | Component API Architect | Established frozen v1.0.0 canonical component inventory baseline atop M2.2.4 SHA `3c1a7673fc0c2f6b4e92733adf2f178d52f9601e`. | `APPROVED` |

---

## 1. Frozen Public API Surface (`155` Roots)

| Comp ID | Canonical Name | Subpath / Export Ownership | Aliased Convenience Modes | Compound Subcomponents |
|---|---|---|---|---|
| `EVRA-COMP-001` | `Box` | `Public (Yes)`; `@evra-ui/01-foundation` subpath `box` | `None` | `None` |
| `EVRA-COMP-002` | `Stack` | `Public (Yes)`; `@evra-ui/01-foundation` subpath `stack` | `CAND-003 (HStack)`, `CAND-004 (VStack)` | `None` |
| `EVRA-COMP-003` | `Flex` | `Public (Proposed)`; `@evra-ui/01-foundation` subpath `flex` | `CAND-006 (Center)` | `None` |
| `EVRA-COMP-004` | `Spacer` | `Public (Proposed)`; `@evra-ui/01-foundation` subpath `spacer` | `None` | `None` |
| `EVRA-COMP-005` | `AspectRatio` | `Public (Proposed)`; `@evra-ui/01-foundation` subpath `aspect-ratio` | `None` | `None` |
| `EVRA-COMP-006` | `Typography` | `Public (Yes)`; `@evra-ui/01-foundation` subpath `typography` | `CAND-010 (Text)`, `CAND-012 (Paragraph)`, `CAND-013 (Caption)` | `None` |
| `EVRA-COMP-007` | `Heading` | `Public (Yes)`; `@evra-ui/01-foundation` subpath `heading` | `None` | `None` |
| `EVRA-COMP-008` | `InlineCode` | `Public (Proposed)`; `@evra-ui/01-foundation` subpath `inline-code` | `None` | `None` |
| `EVRA-COMP-009` | `Blockquote` | `Public (Proposed)`; `@evra-ui/01-foundation` subpath `blockquote` | `None` | `None` |
| `EVRA-COMP-010` | `HighlightText` | `Public (Proposed)`; `@evra-ui/01-foundation` subpath `highlight-text` | `None` | `None` |
| `EVRA-COMP-011` | `Button` | `Public (Yes)`; `@evra-ui/01-foundation` subpath `button` | `None` | `None` |
| `EVRA-COMP-012` | `IconButton` | `Public (Yes)`; `@evra-ui/01-foundation` subpath `icon-button` | `None` | `None` |
| `EVRA-COMP-013` | `ToggleButton` | `Public (Yes)`; `@evra-ui/01-foundation` subpath `toggle-button` | `None` | `None` |
| `EVRA-COMP-014` | `ButtonGroup` | `Public (Yes)`; `@evra-ui/01-foundation` subpath `button-group` | `None` | `None` |
| `EVRA-COMP-015` | `SplitButton` | `Public (Proposed)`; `@evra-ui/01-foundation` subpath `split-button` | `None` | `None` |
| `EVRA-COMP-016` | `Icon` | `Public (Yes)`; `@evra-ui/01-foundation` subpath `icon` | `CAND-023 (SvgIcon)` | `None` |
| `EVRA-COMP-017` | `Divider` | `Public (Yes)`; `@evra-ui/01-foundation` subpath `divider` | `CAND-026 (LabeledDivider)` | `None` |
| `EVRA-COMP-018` | `Surface` | `Public (Yes)`; `@evra-ui/01-foundation` subpath `surface` | `CAND-029 (ElevationFrame)` | `None` |
| `EVRA-COMP-019` | `Form` | `Public (Proposed)`; `@evra-ui/02-forms` subpath `form` | `None` | `None` |
| `EVRA-COMP-020` | `FormField` | `Public (Yes)`; `@evra-ui/02-forms` subpath `form-field` | `None` | `None` |
| `EVRA-COMP-021` | `FormLabel` | `Public (Yes)`; `@evra-ui/02-forms` subpath `form-label` | `None` | `None` |
| `EVRA-COMP-022` | `FormHelperText` | `Public (Yes)`; `@evra-ui/02-forms` subpath `form-helper-text` | `None` | `None` |
| `EVRA-COMP-023` | `FormErrorMessage` | `Public (Yes)`; `@evra-ui/02-forms` subpath `form-error-message` | `None` | `None` |
| `EVRA-COMP-024` | `Fieldset` | `Public (Proposed)`; `@evra-ui/02-forms` subpath `fieldset` | `None` | `None` |
| `EVRA-COMP-025` | `Input` | `Public (Yes)`; `@evra-ui/02-forms` subpath `input` | `None` | `None` |
| `EVRA-COMP-026` | `TextField` | `Public (Yes)`; `@evra-ui/02-forms` subpath `text-field` | `None` | `None` |
| `EVRA-COMP-027` | `Textarea` | `Public (Yes)`; `@evra-ui/02-forms` subpath `textarea` | `None` | `None` |
| `EVRA-COMP-028` | `PasswordInput` | `Public (Proposed)`; `@evra-ui/02-forms` subpath `password-input` | `None` | `None` |
| `EVRA-COMP-029` | `SearchInput` | `Public (Proposed)`; `@evra-ui/02-forms` subpath `search-input` | `None` | `None` |
| `EVRA-COMP-030` | `MaskedInput` | `Public (Proposed)`; `@evra-ui/02-forms` subpath `masked-input` | `None` | `None` |
| `EVRA-COMP-031` | `NumberInput` | `Public (Yes)`; `@evra-ui/02-forms` subpath `number-input` | `None` | `None` |
| `EVRA-COMP-032` | `Slider` | `Public (Yes)`; `@evra-ui/02-forms` subpath `slider` | `CAND-045 (RangeSlider)` | `None` |
| `EVRA-COMP-033` | `Rating` | `Public (Proposed)`; `@evra-ui/02-forms` subpath `rating` | `None` | `None` |
| `EVRA-COMP-034` | `Checkbox` | `Public (Yes)`; `@evra-ui/02-forms` subpath `checkbox` | `None` | `None` |
| `EVRA-COMP-035` | `CheckboxGroup` | `Public (Yes)`; `@evra-ui/02-forms` subpath `checkbox-group` | `None` | `None` |
| `EVRA-COMP-036` | `Radio` | `Public (Yes)`; `@evra-ui/02-forms` subpath `radio` | `None` | `None` |
| `EVRA-COMP-037` | `RadioGroup` | `Public (Yes)`; `@evra-ui/02-forms` subpath `radio-group` | `None` | `None` |
| `EVRA-COMP-038` | `Switch` | `Public (Yes)`; `@evra-ui/02-forms` subpath `switch` | `None` | `None` |
| `EVRA-COMP-039` | `Select` | `Public (Yes)`; `@evra-ui/02-forms` subpath `select` | `CAND-056 (MultiSelect)` | `None` |
| `EVRA-COMP-040` | `Option` | `Public (Proposed)`; `@evra-ui/02-forms` subpath `option` | `None` | `None` |
| `EVRA-COMP-041` | `Autocomplete` | `Public (Yes)`; `@evra-ui/02-forms` subpath `autocomplete` | `None` | `None` |
| `EVRA-COMP-042` | `Combobox` | `Public (Yes)`; `@evra-ui/02-forms` subpath `combobox` | `None` | `None` |
| `EVRA-COMP-043` | `DatePicker` | `Public (Yes)`; `@evra-ui/02-forms` subpath `date-picker` | `None` | `None` |
| `EVRA-COMP-044` | `DateRangePicker` | `Public (Proposed)`; `@evra-ui/02-forms` subpath `date-range-picker` | `None` | `None` |
| `EVRA-COMP-045` | `TimePicker` | `Public (Proposed)`; `@evra-ui/02-forms` subpath `time-picker` | `None` | `None` |
| `EVRA-COMP-046` | `DateTimePicker` | `Public (Proposed)`; `@evra-ui/02-forms` subpath `date-time-picker` | `None` | `None` |
| `EVRA-COMP-047` | `DateField` | `Public (Proposed)`; `@evra-ui/02-forms` subpath `date-field` | `None` | `None` |
| `EVRA-COMP-048` | `FileUpload` | `Public (Yes)`; `@evra-ui/02-forms` subpath `file-upload` | `CAND-064 (FileInput)` | `CAND-065 (FileAttachmentItem)` |
| `EVRA-COMP-049` | `Dropzone` | `Public (Yes)`; `@evra-ui/02-forms` subpath `dropzone` | `None` | `None` |
| `EVRA-COMP-050` | `PinInput` | `Public (Proposed)`; `@evra-ui/02-forms` subpath `pin-input` | `CAND-067 (OtpInput)` | `None` |
| `EVRA-COMP-051` | `TagInput` | `Public (Proposed)`; `@evra-ui/02-forms` subpath `tag-input` | `None` | `None` |
| `EVRA-COMP-052` | `ColorInput` | `Public (Proposed)`; `@evra-ui/02-forms` subpath `color-input` | `None` | `None` |
| `EVRA-COMP-053` | `Link` | `Public (Yes)`; `@evra-ui/03-navigation` subpath `link` | `None` | `None` |
| `EVRA-COMP-054` | `NavBar` | `Public (Yes)`; `@evra-ui/03-navigation` subpath `nav-bar` | `None` | `None` |
| `EVRA-COMP-055` | `NavRail` | `Public (Proposed)`; `@evra-ui/03-navigation` subpath `nav-rail` | `None` | `None` |
| `EVRA-COMP-056` | `BottomNavBar` | `Public (Proposed)`; `@evra-ui/03-navigation` subpath `bottom-nav-bar` | `None` | `None` |
| `EVRA-COMP-057` | `Tabs` | `Public (Yes)`; `@evra-ui/03-navigation` subpath `tabs` | `None` | `None` |
| `EVRA-COMP-058` | `SegmentedControl` | `Public (Proposed)`; `@evra-ui/03-navigation` subpath `segmented-control` | `None` | `None` |
| `EVRA-COMP-059` | `Breadcrumbs` | `Public (Yes)`; `@evra-ui/03-navigation` subpath `breadcrumbs` | `None` | `None` |
| `EVRA-COMP-060` | `Stepper` | `Public (Proposed)`; `@evra-ui/03-navigation` subpath `stepper` | `None` | `None` |
| `EVRA-COMP-061` | `Menu` | `Public (Yes)`; `@evra-ui/03-navigation` subpath `menu` | `None` | `None` |
| `EVRA-COMP-062` | `ContextMenu` | `Public (Proposed)`; `@evra-ui/03-navigation` subpath `context-menu` | `None` | `None` |
| `EVRA-COMP-063` | `Pagination` | `Public (Yes)`; `@evra-ui/03-navigation` subpath `pagination` | `None` | `None` |
| `EVRA-COMP-064` | `Avatar` | `Public (Yes)`; `@evra-ui/04-data-display` subpath `avatar` | `None` | `None` |
| `EVRA-COMP-065` | `AvatarGroup` | `Public (Proposed)`; `@evra-ui/04-data-display` subpath `avatar-group` | `None` | `None` |
| `EVRA-COMP-066` | `Badge` | `Public (Yes)`; `@evra-ui/04-data-display` subpath `badge` | `CAND-085 (StatusDot)` | `None` |
| `EVRA-COMP-067` | `Tag` | `Public (Proposed)`; `@evra-ui/04-data-display` subpath `tag` | `None` | `None` |
| `EVRA-COMP-068` | `Chip` | `Public (Proposed)`; `@evra-ui/04-data-display` subpath `chip` | `None` | `None` |
| `EVRA-COMP-069` | `Card` | `Public (Yes)`; `@evra-ui/04-data-display` subpath `card` | `None` | `None` |
| `EVRA-COMP-070` | `StatCard` | `Public (Proposed)`; `@evra-ui/04-data-display` subpath `stat-card` | `None` | `None` |
| `EVRA-COMP-071` | `Accordion` | `Public (Yes)`; `@evra-ui/04-data-display` subpath `accordion` | `None` | `None` |
| `EVRA-COMP-072` | `Collapsible` | `Public (Yes)`; `@evra-ui/04-data-display` subpath `collapsible` | `None` | `None` |
| `EVRA-COMP-073` | `List` | `Public (Yes)`; `@evra-ui/04-data-display` subpath `list` | `None` | `None` |
| `EVRA-COMP-074` | `DescriptionList` | `Public (Proposed)`; `@evra-ui/04-data-display` subpath `description-list` | `None` | `None` |
| `EVRA-COMP-075` | `TreeView` | `Public (Proposed)`; `@evra-ui/04-data-display` subpath `tree-view` | `None` | `None` |
| `EVRA-COMP-076` | `Timeline` | `Public (Proposed)`; `@evra-ui/04-data-display` subpath `timeline` | `None` | `None` |
| `EVRA-COMP-077` | `Table` | `Public (Yes)`; `@evra-ui/04-data-display` subpath `table` | `None` | `None` |
| `EVRA-COMP-078` | `DataTable` | `Public (Yes)`; `@evra-ui/04-data-display` subpath `data-table` | `None` | `None` |
| `EVRA-COMP-079` | `Image` | `Public (Yes)`; `@evra-ui/04-data-display` subpath `image` | `CAND-102 (MediaFrame)` | `None` |
| `EVRA-COMP-080` | `Carousel` | `Public (Proposed)`; `@evra-ui/04-data-display` subpath `carousel` | `None` | `None` |
| `EVRA-COMP-081` | `ImageGallery` | `Public (Proposed)`; `@evra-ui/04-data-display` subpath `image-gallery` | `None` | `None` |
| `EVRA-COMP-082` | `ChartContainer` | `Public (Proposed)`; `@evra-ui/04-data-display` subpath `chart-container` | `None` | `CAND-109 (ChartTooltip)` |
| `EVRA-COMP-083` | `BarChart` | `Public (Proposed)`; `@evra-ui/04-data-display` subpath `bar-chart` | `None` | `None` |
| `EVRA-COMP-084` | `LineChart` | `Public (Proposed)`; `@evra-ui/04-data-display` subpath `line-chart` | `None` | `None` |
| `EVRA-COMP-085` | `AreaChart` | `Public (Proposed)`; `@evra-ui/04-data-display` subpath `area-chart` | `None` | `None` |
| `EVRA-COMP-086` | `PieChart` | `Public (Proposed)`; `@evra-ui/04-data-display` subpath `pie-chart` | `None` | `None` |
| `EVRA-COMP-087` | `Sparkline` | `Public (Proposed)`; `@evra-ui/04-data-display` subpath `sparkline` | `None` | `None` |
| `EVRA-COMP-088` | `Alert` | `Public (Yes)`; `@evra-ui/05-feedback` subpath `alert` | `CAND-112 (Callout)` | `None` |
| `EVRA-COMP-089` | `Banner` | `Public (Proposed)`; `@evra-ui/05-feedback` subpath `banner` | `None` | `None` |
| `EVRA-COMP-090` | `Toast` | `Public (Yes)`; `@evra-ui/05-feedback` subpath `toast` | `None` | `None` |
| `EVRA-COMP-091` | `ToastProvider` | `Public (Yes)`; `@evra-ui/05-feedback` subpath `toast-provider` | `None` | `CAND-116 (ToastViewport)` |
| `EVRA-COMP-092` | `Spinner` | `Public (Yes)`; `@evra-ui/05-feedback` subpath `spinner` | `None` | `None` |
| `EVRA-COMP-093` | `Progress` | `Public (Yes)`; `@evra-ui/05-feedback` subpath `progress` | `CAND-119 (ProgressBar)`, `CAND-120 (CircularProgress)` | `None` |
| `EVRA-COMP-094` | `Skeleton` | `Public (Yes)`; `@evra-ui/05-feedback` subpath `skeleton` | `None` | `None` |
| `EVRA-COMP-095` | `LoadingOverlay` | `Public (Proposed)`; `@evra-ui/05-feedback` subpath `loading-overlay` | `None` | `None` |
| `EVRA-COMP-096` | `Dialog` | `Public (Yes)`; `@evra-ui/05-feedback` subpath `dialog` | `None` | `None` |
| `EVRA-COMP-097` | `AlertDialog` | `Public (Yes)`; `@evra-ui/05-feedback` subpath `alert-dialog` | `None` | `None` |
| `EVRA-COMP-098` | `Tooltip` | `Public (Yes)`; `@evra-ui/05-feedback` subpath `tooltip` | `None` | `None` |
| `EVRA-COMP-099` | `Popover` | `Public (Yes)`; `@evra-ui/05-feedback` subpath `popover` | `CAND-127 (HoverCard)` | `None` |
| `EVRA-COMP-100` | `EmptyState` | `Public (Yes)`; `@evra-ui/05-feedback` subpath `empty-state` | `None` | `None` |
| `EVRA-COMP-101` | `ErrorFallback` | `Public (Yes)`; `@evra-ui/05-feedback` subpath `error-fallback` | `None` | `None` |
| `EVRA-COMP-102` | `AppShell` | `Public (Proposed)`; `@evra-ui/06-advanced-layout` subpath `app-shell` | `None` | `None` |
| `EVRA-COMP-103` | `Grid` | `Public (Yes)`; `@evra-ui/06-advanced-layout` subpath `grid` | `CAND-133 (SimpleGrid)`, `CAND-135 (BentoGrid)` | `None` |
| `EVRA-COMP-104` | `MasonryGrid` | `Public (Proposed)`; `@evra-ui/06-advanced-layout` subpath `masonry-grid` | `None` | `None` |
| `EVRA-COMP-105` | `SplitPane` | `Public (Proposed)`; `@evra-ui/06-advanced-layout` subpath `split-pane` | `CAND-137 (ResizablePanelGroup)` | `None` |
| `EVRA-COMP-106` | `Drawer` | `Public (Yes)`; `@evra-ui/06-advanced-layout` subpath `drawer` | `None` | `None` |
| `EVRA-COMP-107` | `BottomSheet` | `Public (Yes)`; `@evra-ui/06-advanced-layout` subpath `bottom-sheet` | `None` | `None` |
| `EVRA-COMP-108` | `ActionSheet` | `Public (Proposed)`; `@evra-ui/06-advanced-layout` subpath `action-sheet` | `None` | `None` |
| `EVRA-COMP-109` | `ScrollArea` | `Public (Yes)`; `@evra-ui/06-advanced-layout` subpath `scroll-area` | `None` | `None` |
| `EVRA-COMP-110` | `VirtualList` | `Public (Proposed)`; `@evra-ui/06-advanced-layout` subpath `virtual-list` | `None` | `None` |
| `EVRA-COMP-111` | `StickyHeaderSection` | `Public (Proposed)`; `@evra-ui/06-advanced-layout` subpath `sticky-header-section` | `None` | `None` |
| `EVRA-COMP-112` | `Container` | `Public (Yes)`; `@evra-ui/06-advanced-layout` subpath `container` | `None` | `None` |
| `EVRA-COMP-113` | `SafeAreaContainer` | `Public (Proposed)`; `@evra-ui/06-advanced-layout` subpath `safe-area-container` | `None` | `None` |
| `EVRA-COMP-114` | `MasterDetailLayout` | `Public (Proposed)`; `@evra-ui/06-advanced-layout` subpath `master-detail-layout` | `None` | `None` |
| `EVRA-COMP-115` | `Calendar` | `Public (Yes)`; `@evra-ui/07-specialized` subpath `calendar` | `CAND-151 (RangeCalendar)` | `CAND-152 (MonthYearGrid)`, `CAND-154 (CalendarHeaderControls)` |
| `EVRA-COMP-116` | `TimeClock` | `Public (Proposed)`; `@evra-ui/07-specialized` subpath `time-clock` | `None` | `None` |
| `EVRA-COMP-117` | `EventCalendar` | `Public (Yes)`; `@evra-ui/07-specialized` subpath `event-calendar` | `None` | `CAND-156 (WeekScheduleGrid)`, `CAND-158 (AgendaView)` |
| `EVRA-COMP-118` | `TimeSlotPicker` | `Public (Proposed)`; `@evra-ui/07-specialized` subpath `time-slot-picker` | `None` | `None` |
| `EVRA-COMP-119` | `CommandPalette` | `Public (Proposed)`; `@evra-ui/07-specialized` subpath `command-palette` | `None` | `None` |
| `EVRA-COMP-120` | `Kbd` | `Public (Yes)`; `@evra-ui/07-specialized` subpath `kbd` | `None` | `None` |
| `EVRA-COMP-121` | `MarkdownEditor` | `Public (Proposed)`; `@evra-ui/07-specialized` subpath `markdown-editor` | `None` | `None` |
| `EVRA-COMP-122` | `MarkdownRenderer` | `Public (Proposed)`; `@evra-ui/07-specialized` subpath `markdown-renderer` | `None` | `None` |
| `EVRA-COMP-123` | `CodeBlock` | `Public (Proposed)`; `@evra-ui/07-specialized` subpath `code-block` | `None` | `None` |
| `EVRA-COMP-124` | `DiffViewer` | `Public (Proposed)`; `@evra-ui/07-specialized` subpath `diff-viewer` | `None` | `None` |
| `EVRA-COMP-125` | `JsonInspector` | `Public (Proposed)`; `@evra-ui/07-specialized` subpath `json-inspector` | `None` | `None` |
| `EVRA-COMP-126` | `SortableList` | `Public (Proposed)`; `@evra-ui/07-specialized` subpath `sortable-list` | `None` | `None` |
| `EVRA-COMP-127` | `FilterBar` | `Public (Proposed)`; `@evra-ui/07-specialized` subpath `filter-bar` | `None` | `None` |
| `EVRA-COMP-128` | `FacetedFilterGroup` | `Public (Proposed)`; `@evra-ui/07-specialized` subpath `faceted-filter-group` | `None` | `None` |
| `EVRA-COMP-129` | `SortSelector` | `Public (Proposed)`; `@evra-ui/07-specialized` subpath `sort-selector` | `None` | `None` |
| `EVRA-COMP-130` | `Tour` | `Public (Proposed)`; `@evra-ui/07-specialized` subpath `tour` | `CAND-176 (Coachmark)` | `None` |
| `EVRA-COMP-131` | `OnboardingChecklist` | `Public (Proposed)`; `@evra-ui/07-specialized` subpath `onboarding-checklist` | `None` | `None` |
| `EVRA-COMP-132` | `FeatureBeacon` | `Public (Proposed)`; `@evra-ui/07-specialized` subpath `feature-beacon` | `None` | `None` |
| `EVRA-COMP-133` | `ThemeProvider` | `Public (Yes)`; `@evra-ui/08-infrastructure` subpath `theme-provider` | `None` | `None` |
| `EVRA-COMP-134` | `EvraProvider` | `Public (Yes)`; `@evra-ui/08-infrastructure` subpath `evra-provider` | `None` | `None` |
| `EVRA-COMP-135` | `DirectionProvider` | `Public (Yes)`; `@evra-ui/08-infrastructure` subpath `direction-provider` | `None` | `None` |
| `EVRA-COMP-136` | `ReducedMotionProvider` | `Public (Yes)`; `@evra-ui/08-infrastructure` subpath `reduced-motion-provider` | `None` | `None` |
| `EVRA-COMP-137` | `Portal` | `Public (Yes)`; `@evra-ui/08-infrastructure` subpath `portal` | `None` | `None` |
| `EVRA-COMP-138` | `PortalHost` | `Public (Yes)`; `@evra-ui/08-infrastructure` subpath `portal-host` | `None` | `None` |
| `EVRA-COMP-139` | `Overlay` | `Public (Yes)`; `@evra-ui/08-infrastructure` subpath `overlay` | `None` | `None` |
| `EVRA-COMP-140` | `FocusScope` | `Public (Yes)`; `@evra-ui/08-infrastructure` subpath `focus-scope` | `None` | `None` |
| `EVRA-COMP-141` | `RovingFocusGroup` | `Public (Yes)`; `@evra-ui/08-infrastructure` subpath `roving-focus-group` | `None` | `None` |
| `EVRA-COMP-142` | `DismissableLayer` | `Public (Yes)`; `@evra-ui/08-infrastructure` subpath `dismissable-layer` | `None` | `CAND-187 (OverlayLayer)` |
| `EVRA-COMP-143` | `ScrollLock` | `Public (Yes)`; `@evra-ui/08-infrastructure` subpath `scroll-lock` | `None` | `None` |
| `EVRA-COMP-144` | `VisuallyHidden` | `Public (Yes)`; `@evra-ui/08-infrastructure` subpath `visually-hidden` | `None` | `None` |
| `EVRA-COMP-145` | `LiveRegion` | `Public (Yes)`; `@evra-ui/08-infrastructure` subpath `live-region` | `CAND-194 (AccessibilityAnnouncer)` | `None` |
| `EVRA-COMP-146` | `SkipLink` | `Public (Yes)`; `@evra-ui/08-infrastructure` subpath `skip-link` | `None` | `None` |
| `EVRA-COMP-147` | `FloatingAnchor` | `Public (Yes)`; `@evra-ui/08-infrastructure` subpath `floating-anchor` | `None` | `None` |
| `EVRA-COMP-148` | `Positioner` | `Public (Yes)`; `@evra-ui/08-infrastructure` subpath `positioner` | `None` | `CAND-198 (FloatingArrow)` |
| `EVRA-COMP-149` | `ClientOnly` | `Public (Yes)`; `@evra-ui/08-infrastructure` subpath `client-only` | `None` | `None` |
| `EVRA-COMP-150` | `ErrorBoundary` | `Public (Yes)`; `@evra-ui/08-infrastructure` subpath `error-boundary` | `None` | `None` |
| `EVRA-COMP-151` | `ThemeInitScript` | `Public (Yes)`; `@evra-ui/08-infrastructure` subpath `theme-init-script` | `None` | `None` |
| `EVRA-COMP-152` | `BreakpointShow` | `Public (Proposed)`; `@evra-ui/08-infrastructure` subpath `breakpoint-show` | `CAND-204 (BreakpointHide)` | `None` |
| `EVRA-COMP-153` | `ResizeObserverBox` | `Public (Proposed)`; `@evra-ui/08-infrastructure` subpath `resize-observer-box` | `None` | `None` |
| `EVRA-COMP-154` | `ViewportSentinel` | `Public (Proposed)`; `@evra-ui/08-infrastructure` subpath `viewport-sentinel` | `None` | `None` |
| `EVRA-COMP-155` | `OutsidePressDetector` | `Public (Proposed)`; `@evra-ui/08-infrastructure` subpath `outside-press-detector` | `None` | `None` |
