# Phase 03 M2.2.3.3 — Reconciled Architecture Classification Matrix (`155` `IN_SCOPE`)

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-323` |
| **Title** | Phase 03 M2.2.3.3 — Reconciled Architecture Classification Matrix (`155` `IN_SCOPE`) |
| **Version** | `1.0.0` |
| **Status** | `IN_REVIEW` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Component Tier Architect |
| **Reviewer** | `Ezhil` *(Maintainer — `APPROVED — ALL REMAINING PHASE 03 MILESTONES`, `2026-12-17`)* |
| **Approval Status** | `DECISIONS_CAPTURED_AWAITING_M2234_VERIFICATION` |
| **Source References** | `EVRA-ADR-003`, `EVRA-DOC-265`, `EVRA-DOC-280`, `EVRA-DOC-296` |
| **Related Documents** | [17-M2-2-3-3-PLATFORM-COVERAGE-MATRIX.md](./17-M2-2-3-3-PLATFORM-COVERAGE-MATRIX.md) |
| **Scope** | Per-component `EVRA-ADR-003` 3-tier classification across all `155` final `IN_SCOPE` components (`35`/`33`/`87`). |
| **Purpose** | Confirm strict 3-tier separation independent of platform coverage. |

## Change History

| Version | Date | Author | Summary of Change | Approval Status |
|---|---|---|---|---|
| `1.0.0` | `2026-12-17` | Principal Component Tier Architect | Captured Maintainer-authorized M2.2.3.3 decisions & reconciled `207` candidates atop `eb0f3a9` (`0` canonical IDs allocated). | `IN_REVIEW` |

---

## 1. Final `IN_SCOPE` Architecture Tier Distribution (`155` Canonical Components)

* **`STYLED_ONLY`:** **`35`** | **`STYLED_WITH_BASIC_BEHAVIOR`:** **`33`** *(includes `CAND-021 SplitButton` & `CAND-207 OutsidePressDetector`)* | **`HEADLESS_AND_STYLED`:** **`87`** (`0` fourth tier).

---

## 2. Per-Component Tier Assignment (`155` `IN_SCOPE`)

| Cand ID | Component Name | `CAT-ID` | `EVRA-ADR-003` Tier | Composition Role | Decision Ref |
|---|---|---|---|---|---|
| `CAND-001` | `Box` | `CAT-001` | `STYLED_ONLY` | `Standalone Component` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-002` | `Stack` | `CAT-001` | `STYLED_ONLY` | `Standalone Component` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-005` | `Flex` | `CAT-001` | `STYLED_ONLY` | `Standalone Component` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-007` | `Spacer` | `CAT-001` | `STYLED_ONLY` | `Standalone Component` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-008` | `AspectRatio` | `CAT-001` | `STYLED_ONLY` | `Standalone Component` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-009` | `Typography` | `CAT-002` | `STYLED_ONLY` | `Standalone Component` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-011` | `Heading` | `CAT-002` | `STYLED_ONLY` | `Standalone Component` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-014` | `InlineCode` | `CAT-002` | `STYLED_ONLY` | `Standalone Component` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-015` | `Blockquote` | `CAT-002` | `STYLED_ONLY` | `Standalone Component` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-016` | `HighlightText` | `CAT-002` | `STYLED_ONLY` | `Standalone Component` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-017` | `Button` | `CAT-003` | `STYLED_WITH_BASIC_BEHAVIOR` | `Standalone Component` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-018` | `IconButton` | `CAT-003` | `STYLED_WITH_BASIC_BEHAVIOR` | `Standalone Component` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-019` | `ToggleButton` | `CAT-003` | `STYLED_WITH_BASIC_BEHAVIOR` | `Standalone Component` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-020` | `ButtonGroup` | `CAT-003` | `STYLED_WITH_BASIC_BEHAVIOR` | `Compound Root` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-021` | `SplitButton` | `CAT-003` | `STYLED_WITH_BASIC_BEHAVIOR` | `Compound Root` | `DEC-M223-Q43` |
| `CAND-022` | `Icon` | `CAT-004` | `STYLED_ONLY` | `Standalone Component` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-024` | `Divider` | `CAT-005` | `STYLED_ONLY` | `Standalone Component` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-027` | `Surface` | `CAT-006` | `STYLED_ONLY` | `Standalone Component` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-030` | `Form` | `CAT-007` | `STYLED_WITH_BASIC_BEHAVIOR` | `Compound Root` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-031` | `FormField` | `CAT-007` | `HEADLESS_AND_STYLED` | `Compound Root` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-033` | `FormLabel` | `CAT-007` | `STYLED_ONLY` | `Standalone Component` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-034` | `FormHelperText` | `CAT-007` | `STYLED_ONLY` | `Standalone Component` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-035` | `FormErrorMessage` | `CAT-007` | `STYLED_ONLY` | `Standalone Component` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-036` | `Fieldset` | `CAT-007` | `STYLED_ONLY` | `Compound Root` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-037` | `Input` | `CAT-008` | `STYLED_WITH_BASIC_BEHAVIOR` | `Standalone Component` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-038` | `TextField` | `CAT-008` | `STYLED_WITH_BASIC_BEHAVIOR` | `Compound Root` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-039` | `Textarea` | `CAT-008` | `STYLED_WITH_BASIC_BEHAVIOR` | `Standalone Component` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-040` | `PasswordInput` | `CAT-008` | `STYLED_WITH_BASIC_BEHAVIOR` | `Standalone Component` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-041` | `SearchInput` | `CAT-008` | `STYLED_WITH_BASIC_BEHAVIOR` | `Standalone Component` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-042` | `MaskedInput` | `CAT-008` | `HEADLESS_AND_STYLED` | `Standalone Component` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-043` | `NumberInput` | `CAT-009` | `HEADLESS_AND_STYLED` | `Compound Root` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-044` | `Slider` | `CAT-009` | `HEADLESS_AND_STYLED` | `Standalone Component` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-046` | `Rating` | `CAT-009` | `HEADLESS_AND_STYLED` | `Standalone Component` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-047` | `Checkbox` | `CAT-010` | `HEADLESS_AND_STYLED` | `Standalone Component` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-048` | `CheckboxGroup` | `CAT-010` | `HEADLESS_AND_STYLED` | `Compound Root` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-049` | `Radio` | `CAT-010` | `HEADLESS_AND_STYLED` | `Standalone Component` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-050` | `RadioGroup` | `CAT-010` | `HEADLESS_AND_STYLED` | `Compound Root` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-051` | `Switch` | `CAT-010` | `HEADLESS_AND_STYLED` | `Standalone Component` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-052` | `Select` | `CAT-011` | `HEADLESS_AND_STYLED` | `Compound Root` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-053` | `Option` | `CAT-011` | `HEADLESS_AND_STYLED` | `Compound Subcomponent` | `DEC-M223-Q09` |
| `CAND-054` | `Autocomplete` | `CAT-011` | `HEADLESS_AND_STYLED` | `Compound Root` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-055` | `Combobox` | `CAT-011` | `HEADLESS_AND_STYLED` | `Compound Root` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-057` | `DatePicker` | `CAT-012` | `HEADLESS_AND_STYLED` | `Compound Root` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-058` | `DateRangePicker` | `CAT-012` | `HEADLESS_AND_STYLED` | `Compound Root` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-059` | `TimePicker` | `CAT-012` | `HEADLESS_AND_STYLED` | `Compound Root` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-060` | `DateTimePicker` | `CAT-012` | `HEADLESS_AND_STYLED` | `Compound Root` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-061` | `DateField` | `CAT-012` | `HEADLESS_AND_STYLED` | `Standalone Component` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-062` | `FileUpload` | `CAT-013` | `HEADLESS_AND_STYLED` | `Compound Root` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-063` | `Dropzone` | `CAT-013` | `HEADLESS_AND_STYLED` | `Standalone Component` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-066` | `PinInput` | `CAT-014` | `HEADLESS_AND_STYLED` | `Compound Root` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-068` | `TagInput` | `CAT-014` | `HEADLESS_AND_STYLED` | `Standalone Component` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-069` | `ColorInput` | `CAT-014` | `HEADLESS_AND_STYLED` | `Compound Root` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-070` | `Link` | `CAT-015` | `STYLED_WITH_BASIC_BEHAVIOR` | `Standalone Component` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-071` | `NavBar` | `CAT-015` | `HEADLESS_AND_STYLED` | `Compound Root` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-072` | `NavRail` | `CAT-015` | `HEADLESS_AND_STYLED` | `Compound Root` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-073` | `BottomNavBar` | `CAT-015` | `HEADLESS_AND_STYLED` | `Compound Root` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-074` | `Tabs` | `CAT-016` | `HEADLESS_AND_STYLED` | `Compound Root` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-075` | `SegmentedControl` | `CAT-016` | `HEADLESS_AND_STYLED` | `Compound Root` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-076` | `Breadcrumbs` | `CAT-016` | `STYLED_WITH_BASIC_BEHAVIOR` | `Compound Root` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-077` | `Stepper` | `CAT-016` | `HEADLESS_AND_STYLED` | `Compound Root` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-078` | `Menu` | `CAT-017` | `HEADLESS_AND_STYLED` | `Compound Root` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-079` | `ContextMenu` | `CAT-017` | `HEADLESS_AND_STYLED` | `Compound Root` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-081` | `Pagination` | `CAT-017` | `HEADLESS_AND_STYLED` | `Compound Root` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-082` | `Avatar` | `CAT-018` | `STYLED_WITH_BASIC_BEHAVIOR` | `Standalone Component` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-083` | `AvatarGroup` | `CAT-018` | `STYLED_ONLY` | `Compound Root` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-084` | `Badge` | `CAT-018` | `STYLED_ONLY` | `Standalone Component` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-086` | `Tag` | `CAT-018` | `STYLED_WITH_BASIC_BEHAVIOR` | `Standalone Component` | `DEC-M223-Q16` |
| `CAND-087` | `Chip` | `CAT-018` | `STYLED_WITH_BASIC_BEHAVIOR` | `Standalone Component` | `DEC-M223-Q16` |
| `CAND-088` | `Card` | `CAT-019` | `STYLED_ONLY` | `Compound Root` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-089` | `StatCard` | `CAT-019` | `STYLED_ONLY` | `Standalone Component` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-090` | `Accordion` | `CAT-019` | `HEADLESS_AND_STYLED` | `Compound Root` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-091` | `Collapsible` | `CAT-019` | `HEADLESS_AND_STYLED` | `Compound Root` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-093` | `List` | `CAT-020` | `STYLED_ONLY` | `Compound Root` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-094` | `DescriptionList` | `CAT-020` | `STYLED_ONLY` | `Compound Root` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-095` | `TreeView` | `CAT-020` | `HEADLESS_AND_STYLED` | `Compound Root` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-096` | `Timeline` | `CAT-020` | `STYLED_ONLY` | `Compound Root` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-097` | `Table` | `CAT-021` | `STYLED_ONLY` | `Compound Root` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-098` | `DataTable` | `CAT-021` | `HEADLESS_AND_STYLED` | `Compound Root` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-099` | `Image` | `CAT-022` | `STYLED_WITH_BASIC_BEHAVIOR` | `Standalone Component` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-100` | `Carousel` | `CAT-022` | `HEADLESS_AND_STYLED` | `Compound Root` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-101` | `ImageGallery` | `CAT-022` | `HEADLESS_AND_STYLED` | `Compound Root` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-103` | `ChartContainer` | `CAT-023` | `HEADLESS_AND_STYLED` | `Compound Root` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-104` | `BarChart` | `CAT-023` | `HEADLESS_AND_STYLED` | `Standalone Component` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-105` | `LineChart` | `CAT-023` | `HEADLESS_AND_STYLED` | `Standalone Component` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-106` | `AreaChart` | `CAT-023` | `HEADLESS_AND_STYLED` | `Standalone Component` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-107` | `PieChart` | `CAT-023` | `HEADLESS_AND_STYLED` | `Standalone Component` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-108` | `Sparkline` | `CAT-023` | `STYLED_ONLY` | `Standalone Component` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-110` | `Alert` | `CAT-024` | `STYLED_WITH_BASIC_BEHAVIOR` | `Compound Root` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-111` | `Banner` | `CAT-024` | `STYLED_WITH_BASIC_BEHAVIOR` | `Standalone Component` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-113` | `Toast` | `CAT-025` | `HEADLESS_AND_STYLED` | `Compound Root` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-115` | `ToastProvider` | `CAT-025` | `HEADLESS_AND_STYLED` | `Provider` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-117` | `Spinner` | `CAT-026` | `STYLED_WITH_BASIC_BEHAVIOR` | `Standalone Component` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-118` | `Progress` | `CAT-026` | `STYLED_WITH_BASIC_BEHAVIOR` | `Standalone Component` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-121` | `Skeleton` | `CAT-026` | `STYLED_ONLY` | `Standalone Component` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-122` | `LoadingOverlay` | `CAT-026` | `STYLED_WITH_BASIC_BEHAVIOR` | `Standalone Component` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-123` | `Dialog` | `CAT-027` | `HEADLESS_AND_STYLED` | `Compound Root` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-124` | `AlertDialog` | `CAT-027` | `HEADLESS_AND_STYLED` | `Compound Root` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-125` | `Tooltip` | `CAT-028` | `HEADLESS_AND_STYLED` | `Standalone Component` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-126` | `Popover` | `CAT-028` | `HEADLESS_AND_STYLED` | `Compound Root` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-128` | `EmptyState` | `CAT-029` | `STYLED_ONLY` | `Standalone Component` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-129` | `ErrorFallback` | `CAT-029` | `STYLED_WITH_BASIC_BEHAVIOR` | `Standalone Component` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-131` | `AppShell` | `CAT-030` | `HEADLESS_AND_STYLED` | `Compound Root` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-132` | `Grid` | `CAT-031` | `STYLED_ONLY` | `Compound Root` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-134` | `MasonryGrid` | `CAT-031` | `STYLED_WITH_BASIC_BEHAVIOR` | `Standalone Component` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-136` | `SplitPane` | `CAT-032` | `HEADLESS_AND_STYLED` | `Compound Root` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-138` | `Drawer` | `CAT-033` | `HEADLESS_AND_STYLED` | `Compound Root` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-140` | `BottomSheet` | `CAT-033` | `HEADLESS_AND_STYLED` | `Compound Root` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-141` | `ActionSheet` | `CAT-033` | `HEADLESS_AND_STYLED` | `Compound Root` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-142` | `ScrollArea` | `CAT-034` | `HEADLESS_AND_STYLED` | `Standalone Component` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-143` | `VirtualList` | `CAT-034` | `HEADLESS_AND_STYLED` | `Standalone Component` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-145` | `StickyHeaderSection` | `CAT-034` | `STYLED_WITH_BASIC_BEHAVIOR` | `Standalone Component` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-146` | `Container` | `CAT-035` | `STYLED_ONLY` | `Standalone Component` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-147` | `SafeAreaContainer` | `CAT-035` | `STYLED_ONLY` | `Standalone Component` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-148` | `MasterDetailLayout` | `CAT-035` | `HEADLESS_AND_STYLED` | `Compound Root` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-150` | `Calendar` | `CAT-036` | `HEADLESS_AND_STYLED` | `Compound Root` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-153` | `TimeClock` | `CAT-036` | `HEADLESS_AND_STYLED` | `Standalone Component` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-155` | `EventCalendar` | `CAT-037` | `HEADLESS_AND_STYLED` | `Compound Root` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-159` | `TimeSlotPicker` | `CAT-037` | `HEADLESS_AND_STYLED` | `Standalone Component` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-160` | `CommandPalette` | `CAT-038` | `HEADLESS_AND_STYLED` | `Compound Root` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-161` | `Kbd` | `CAT-038` | `STYLED_ONLY` | `Standalone Component` | `DEC-M223-Q42` |
| `CAND-163` | `MarkdownEditor` | `CAT-039` | `HEADLESS_AND_STYLED` | `Compound Root` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-164` | `MarkdownRenderer` | `CAT-039` | `STYLED_ONLY` | `Standalone Component` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-165` | `CodeBlock` | `CAT-040` | `STYLED_WITH_BASIC_BEHAVIOR` | `Standalone Component` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-166` | `DiffViewer` | `CAT-040` | `HEADLESS_AND_STYLED` | `Standalone Component` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-167` | `JsonInspector` | `CAT-040` | `HEADLESS_AND_STYLED` | `Compound Root` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-169` | `SortableList` | `CAT-041` | `HEADLESS_AND_STYLED` | `Compound Root` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-171` | `FilterBar` | `CAT-042` | `HEADLESS_AND_STYLED` | `Compound Root` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-172` | `FacetedFilterGroup` | `CAT-042` | `HEADLESS_AND_STYLED` | `Compound Root` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-174` | `SortSelector` | `CAT-042` | `HEADLESS_AND_STYLED` | `Standalone Component` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-175` | `Tour` | `CAT-043` | `HEADLESS_AND_STYLED` | `Compound Root` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-177` | `OnboardingChecklist` | `CAT-043` | `STYLED_WITH_BASIC_BEHAVIOR` | `Compound Root` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-178` | `FeatureBeacon` | `CAT-043` | `STYLED_ONLY` | `Standalone Component` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-179` | `ThemeProvider` | `CAT-044` | `HEADLESS_AND_STYLED` | `Provider` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-180` | `EvraProvider` | `CAT-044` | `HEADLESS_AND_STYLED` | `Provider` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-181` | `DirectionProvider` | `CAT-044` | `HEADLESS_AND_STYLED` | `Provider` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-182` | `ReducedMotionProvider` | `CAT-044` | `HEADLESS_AND_STYLED` | `Provider` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-183` | `Portal` | `CAT-045` | `HEADLESS_AND_STYLED` | `Infrastructure Primitive` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-184` | `PortalHost` | `CAT-045` | `HEADLESS_AND_STYLED` | `Provider` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-185` | `Overlay` | `CAT-045` | `STYLED_WITH_BASIC_BEHAVIOR` | `Infrastructure Primitive` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-188` | `FocusScope` | `CAT-046` | `HEADLESS_AND_STYLED` | `Infrastructure Primitive` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-189` | `RovingFocusGroup` | `CAT-046` | `HEADLESS_AND_STYLED` | `Infrastructure Primitive` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-190` | `DismissableLayer` | `CAT-046` | `HEADLESS_AND_STYLED` | `Infrastructure Primitive` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-191` | `ScrollLock` | `CAT-046` | `HEADLESS_AND_STYLED` | `Infrastructure Primitive` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-192` | `VisuallyHidden` | `CAT-047` | `STYLED_ONLY` | `Infrastructure Primitive` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-193` | `LiveRegion` | `CAT-047` | `HEADLESS_AND_STYLED` | `Infrastructure Primitive` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-195` | `SkipLink` | `CAT-047` | `STYLED_WITH_BASIC_BEHAVIOR` | `Infrastructure Primitive` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-196` | `FloatingAnchor` | `CAT-048` | `HEADLESS_AND_STYLED` | `Infrastructure Primitive` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-197` | `Positioner` | `CAT-048` | `HEADLESS_AND_STYLED` | `Infrastructure Primitive` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-199` | `ClientOnly` | `CAT-049` | `STYLED_WITH_BASIC_BEHAVIOR` | `Infrastructure Primitive` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-201` | `ErrorBoundary` | `CAT-049` | `HEADLESS_AND_STYLED` | `Infrastructure Primitive` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-202` | `ThemeInitScript` | `CAT-049` | `STYLED_WITH_BASIC_BEHAVIOR` | `Infrastructure Primitive` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-203` | `BreakpointShow` | `CAT-050` | `STYLED_WITH_BASIC_BEHAVIOR` | `Infrastructure Primitive` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-205` | `ResizeObserverBox` | `CAT-050` | `HEADLESS_AND_STYLED` | `Infrastructure Primitive` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-206` | `ViewportSentinel` | `CAT-050` | `HEADLESS_AND_STYLED` | `Infrastructure Primitive` | `M223-SCOPE-GATE / BASELINE` |
| `CAND-207` | `OutsidePressDetector` | `CAT-050` | `STYLED_WITH_BASIC_BEHAVIOR` | `Infrastructure Primitive` | `DEC-M223-Q35` |
