# Phase 03 M2.2.4 — Category-to-Canonical-Component Mapping (`50` Categories)

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-359` |
| **Title** | Phase 03 M2.2.4 — Category-to-Canonical-Component Mapping (`50` Categories) |
| **Version** | `1.0.0` |
| **Status** | `APPROVED` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Approved Date** | `2026-12-17` |
| **Approved By** | `Ezhil` *(Maintainer — `DEC-P3-M2-016` `AUTHORIZE_M2_2_4`)* |
| **Owner** | Component Taxonomy Specialist |
| **Reviewer** | `Ezhil` *(Maintainer)* |
| **Approval Status** | `APPROVED` |
| **Source References** | `EVRA-DOC-121`, `EVRA-DOC-355` |
| **Related Documents** | [04-M2-2-4-CANONICAL-COMPONENT-REGISTRY.md](./04-M2-2-4-CANONICAL-COMPONENT-REGISTRY.md) |
| **Scope** | Maps all `50` M1 taxonomy categories (`CAT-001`–`050`) cleanly onto `EVRA-COMP-001`–`EVRA-COMP-155` (`0` empty categories). |
| **Purpose** | Verify balanced taxonomy coverage. |

## Change History

| Version | Date | Author | Summary of Change | Approval Status |
|---|---|---|---|---|
| `1.0.0` | `2026-12-17` | Component Taxonomy Specialist | Executed M2.2.4 canonical component ID allocation (`EVRA-COMP-001`–`EVRA-COMP-155`) atop approved baseline `d0d0914ec7943daf1a26cc1faffd7a33599d4230`. | `APPROVED` |

---

## 1. `50`-Category Canonical Ownership Summary (`155` Total)

| `CAT-ID` | Category Name | Domain | Canonical Count | Assigned Canonical Components |
|---|---|---|---:|---|
| `CAT-001` | `Layout Primitives` | `Foundation` | `5` | `EVRA-COMP-001` `Box`, `EVRA-COMP-002` `Stack`, `EVRA-COMP-003` `Flex`, `EVRA-COMP-004` `Spacer`, `EVRA-COMP-005` `AspectRatio` |
| `CAT-002` | `Typography` | `Foundation` | `5` | `EVRA-COMP-006` `Typography`, `EVRA-COMP-007` `Heading`, `EVRA-COMP-008` `InlineCode`, `EVRA-COMP-009` `Blockquote`, `EVRA-COMP-010` `HighlightText` |
| `CAT-003` | `Buttons` | `Foundation` | `5` | `EVRA-COMP-011` `Button`, `EVRA-COMP-012` `IconButton`, `EVRA-COMP-013` `ToggleButton`, `EVRA-COMP-014` `ButtonGroup`, `EVRA-COMP-015` `SplitButton` |
| `CAT-004` | `Icons` | `Foundation` | `1` | `EVRA-COMP-016` `Icon` |
| `CAT-005` | `Dividers & Separators` | `Foundation` | `1` | `EVRA-COMP-017` `Divider` |
| `CAT-006` | `Surfaces & Elevation` | `Foundation` | `1` | `EVRA-COMP-018` `Surface` |
| `CAT-007` | `Form Structure & Validation` | `Forms` | `6` | `EVRA-COMP-019` `Form`, `EVRA-COMP-020` `FormField`, `EVRA-COMP-021` `FormLabel`, `EVRA-COMP-022` `FormHelperText`, `EVRA-COMP-023` `FormErrorMessage`, `EVRA-COMP-024` `Fieldset` |
| `CAT-008` | `Text Inputs` | `Forms` | `6` | `EVRA-COMP-025` `Input`, `EVRA-COMP-026` `TextField`, `EVRA-COMP-027` `Textarea`, `EVRA-COMP-028` `PasswordInput`, `EVRA-COMP-029` `SearchInput`, `EVRA-COMP-030` `MaskedInput` |
| `CAT-009` | `Numeric & Range Controls` | `Forms` | `3` | `EVRA-COMP-031` `NumberInput`, `EVRA-COMP-032` `Slider`, `EVRA-COMP-033` `Rating` |
| `CAT-010` | `Selection Controls` | `Forms` | `5` | `EVRA-COMP-034` `Checkbox`, `EVRA-COMP-035` `CheckboxGroup`, `EVRA-COMP-036` `Radio`, `EVRA-COMP-037` `RadioGroup`, `EVRA-COMP-038` `Switch` |
| `CAT-011` | `Select & Combobox` | `Forms` | `4` | `EVRA-COMP-039` `Select`, `EVRA-COMP-040` `Option`, `EVRA-COMP-041` `Autocomplete`, `EVRA-COMP-042` `Combobox` |
| `CAT-012` | `Date & Time Pickers` | `Forms` | `5` | `EVRA-COMP-043` `DatePicker`, `EVRA-COMP-044` `DateRangePicker`, `EVRA-COMP-045` `TimePicker`, `EVRA-COMP-046` `DateTimePicker`, `EVRA-COMP-047` `DateField` |
| `CAT-013` | `File Upload & Dropzones` | `Forms` | `2` | `EVRA-COMP-048` `FileUpload`, `EVRA-COMP-049` `Dropzone` |
| `CAT-014` | `Token & Verification Inputs` | `Forms` | `3` | `EVRA-COMP-050` `PinInput`, `EVRA-COMP-051` `TagInput`, `EVRA-COMP-052` `ColorInput` |
| `CAT-015` | `Navigation Bars & Links` | `Navigation` | `4` | `EVRA-COMP-053` `Link`, `EVRA-COMP-054` `NavBar`, `EVRA-COMP-055` `NavRail`, `EVRA-COMP-056` `BottomNavBar` |
| `CAT-016` | `Tabs, Breadcrumbs & Steppers` | `Navigation` | `4` | `EVRA-COMP-057` `Tabs`, `EVRA-COMP-058` `SegmentedControl`, `EVRA-COMP-059` `Breadcrumbs`, `EVRA-COMP-060` `Stepper` |
| `CAT-017` | `Menus & Pagination` | `Navigation` | `3` | `EVRA-COMP-061` `Menu`, `EVRA-COMP-062` `ContextMenu`, `EVRA-COMP-063` `Pagination` |
| `CAT-018` | `Avatars, Badges & Chips` | `Data Display` | `5` | `EVRA-COMP-064` `Avatar`, `EVRA-COMP-065` `AvatarGroup`, `EVRA-COMP-066` `Badge`, `EVRA-COMP-067` `Tag`, `EVRA-COMP-068` `Chip` |
| `CAT-019` | `Cards & Disclosure Content` | `Data Display` | `4` | `EVRA-COMP-069` `Card`, `EVRA-COMP-070` `StatCard`, `EVRA-COMP-071` `Accordion`, `EVRA-COMP-072` `Collapsible` |
| `CAT-020` | `Lists & Trees` | `Data Display` | `4` | `EVRA-COMP-073` `List`, `EVRA-COMP-074` `DescriptionList`, `EVRA-COMP-075` `TreeView`, `EVRA-COMP-076` `Timeline` |
| `CAT-021` | `Data Tables` | `Data Display` | `2` | `EVRA-COMP-077` `Table`, `EVRA-COMP-078` `DataTable` |
| `CAT-022` | `Media & Galleries` | `Data Display` | `3` | `EVRA-COMP-079` `Image`, `EVRA-COMP-080` `Carousel`, `EVRA-COMP-081` `ImageGallery` |
| `CAT-023` | `Data Visualization` | `Data Display` | `6` | `EVRA-COMP-082` `ChartContainer`, `EVRA-COMP-083` `BarChart`, `EVRA-COMP-084` `LineChart`, `EVRA-COMP-085` `AreaChart`, `EVRA-COMP-086` `PieChart`, `EVRA-COMP-087` `Sparkline` |
| `CAT-024` | `Alerts & Banners` | `Feedback` | `2` | `EVRA-COMP-088` `Alert`, `EVRA-COMP-089` `Banner` |
| `CAT-025` | `Toasts & Notifications` | `Feedback` | `2` | `EVRA-COMP-090` `Toast`, `EVRA-COMP-091` `ToastProvider` |
| `CAT-026` | `Progress & Loading` | `Feedback` | `4` | `EVRA-COMP-092` `Spinner`, `EVRA-COMP-093` `Progress`, `EVRA-COMP-094` `Skeleton`, `EVRA-COMP-095` `LoadingOverlay` |
| `CAT-027` | `Dialogs & Modals` | `Feedback` | `2` | `EVRA-COMP-096` `Dialog`, `EVRA-COMP-097` `AlertDialog` |
| `CAT-028` | `Tooltips & Popovers` | `Feedback` | `2` | `EVRA-COMP-098` `Tooltip`, `EVRA-COMP-099` `Popover` |
| `CAT-029` | `Empty States & Error Fallbacks` | `Feedback` | `2` | `EVRA-COMP-100` `EmptyState`, `EVRA-COMP-101` `ErrorFallback` |
| `CAT-030` | `Application Shells` | `Advanced Layout` | `1` | `EVRA-COMP-102` `AppShell` |
| `CAT-031` | `Grid Systems` | `Advanced Layout` | `2` | `EVRA-COMP-103` `Grid`, `EVRA-COMP-104` `MasonryGrid` |
| `CAT-032` | `Split & Resizable Panes` | `Advanced Layout` | `1` | `EVRA-COMP-105` `SplitPane` |
| `CAT-033` | `Drawers & Bottom Sheets` | `Advanced Layout` | `3` | `EVRA-COMP-106` `Drawer`, `EVRA-COMP-107` `BottomSheet`, `EVRA-COMP-108` `ActionSheet` |
| `CAT-034` | `Scroll Areas & Virtualization` | `Advanced Layout` | `3` | `EVRA-COMP-109` `ScrollArea`, `EVRA-COMP-110` `VirtualList`, `EVRA-COMP-111` `StickyHeaderSection` |
| `CAT-035` | `Responsive & Adaptive Containers` | `Advanced Layout` | `3` | `EVRA-COMP-112` `Container`, `EVRA-COMP-113` `SafeAreaContainer`, `EVRA-COMP-114` `MasterDetailLayout` |
| `CAT-036` | `Date and Time` | `Specialized` | `2` | `EVRA-COMP-115` `Calendar`, `EVRA-COMP-116` `TimeClock` |
| `CAT-037` | `Scheduling` | `Specialized` | `2` | `EVRA-COMP-117` `EventCalendar`, `EVRA-COMP-118` `TimeSlotPicker` |
| `CAT-038` | `Command & Shortcut Palettes` | `Specialized` | `2` | `EVRA-COMP-119` `CommandPalette`, `EVRA-COMP-120` `Kbd` |
| `CAT-039` | `Rich Text & Markdown` | `Specialized` | `2` | `EVRA-COMP-121` `MarkdownEditor`, `EVRA-COMP-122` `MarkdownRenderer` |
| `CAT-040` | `Code & Technical Content` | `Specialized` | `3` | `EVRA-COMP-123` `CodeBlock`, `EVRA-COMP-124` `DiffViewer`, `EVRA-COMP-125` `JsonInspector` |
| `CAT-041` | `Sortable & Drag-Reorder` | `Specialized` | `1` | `EVRA-COMP-126` `SortableList` |
| `CAT-042` | `Search, Filter & Query Builders` | `Specialized` | `3` | `EVRA-COMP-127` `FilterBar`, `EVRA-COMP-128` `FacetedFilterGroup`, `EVRA-COMP-129` `SortSelector` |
| `CAT-043` | `Guided Tours & Onboarding` | `Specialized` | `3` | `EVRA-COMP-130` `Tour`, `EVRA-COMP-131` `OnboardingChecklist`, `EVRA-COMP-132` `FeatureBeacon` |
| `CAT-044` | `Providers` | `Infrastructure` | `4` | `EVRA-COMP-133` `ThemeProvider`, `EVRA-COMP-134` `EvraProvider`, `EVRA-COMP-135` `DirectionProvider`, `EVRA-COMP-136` `ReducedMotionProvider` |
| `CAT-045` | `Portals & Overlay Layers` | `Infrastructure` | `3` | `EVRA-COMP-137` `Portal`, `EVRA-COMP-138` `PortalHost`, `EVRA-COMP-139` `Overlay` |
| `CAT-046` | `Focus & Interaction Guards` | `Infrastructure` | `4` | `EVRA-COMP-140` `FocusScope`, `EVRA-COMP-141` `RovingFocusGroup`, `EVRA-COMP-142` `DismissableLayer`, `EVRA-COMP-143` `ScrollLock` |
| `CAT-047` | `Accessibility Helpers` | `Infrastructure` | `3` | `EVRA-COMP-144` `VisuallyHidden`, `EVRA-COMP-145` `LiveRegion`, `EVRA-COMP-146` `SkipLink` |
| `CAT-048` | `Positioning & Floating Anchors` | `Infrastructure` | `2` | `EVRA-COMP-147` `FloatingAnchor`, `EVRA-COMP-148` `Positioner` |
| `CAT-049` | `SSR, Hydration & Error Boundaries` | `Infrastructure` | `3` | `EVRA-COMP-149` `ClientOnly`, `EVRA-COMP-150` `ErrorBoundary`, `EVRA-COMP-151` `ThemeInitScript` |
| `CAT-050` | `Responsive & Capability Primitives` | `Infrastructure` | `4` | `EVRA-COMP-152` `BreakpointShow`, `EVRA-COMP-153` `ResizeObserverBox`, `EVRA-COMP-154` `ViewportSentinel`, `EVRA-COMP-155` `OutsidePressDetector` |
