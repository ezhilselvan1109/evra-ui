# Phase 04 M2.3-D — Initial Component Design Gap Assessment (`v0.2.0` Baseline)

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-576` |
| **Title** | Phase 04 M2.3-D — Initial Component Design Gap Assessment (`v0.2.0` Baseline) |
| **Version** | `1.0.0` |
| **Status** | `READY_FOR_REVIEW` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Design Systems Architect & UX Auditor |
| **Reviewer** | `Ezhil` *(Maintainer Review Gate)* |
| **Purpose** | Record exact live pre-enhancement visual design audit findings across all 155 v0.2.0 component specs atop commit `a835680e`. |
| **Scope** | Full baseline inspection across `EVRA-COMP-001`–`155` establishing objective need for Section 16 (`v0.3.0`). |
| **Related Documents** | [01-M2-3D-DESIGN-ENHANCEMENT-OVERVIEW.md](../00-governance/design-governance/01-M2-3D-DESIGN-ENHANCEMENT-OVERVIEW.md), [14-DESIGN-TOKEN-ARCHITECTURE.md](../../../../02-architecture/14-DESIGN-TOKEN-ARCHITECTURE.md) |

## Change History

| Version | Date | Author | Summary of Change | Approval Status |
|---|---|---|---|---|
| `1.0.0` | `2026-12-17` | Principal Design Systems Architect | Initial M2.3-D design governance artifact atop `a835680e` (`EVRA-DOC-050` / `EVRA-ADR-006` compliant). | `READY_FOR_REVIEW` |

---
## 1. Baseline Design Audit Summary (`a835680e`)

* **Components Audited:** `155 / 155` (`v0.2.0` Deep Engineering specs intact).
* **Dedicated `## 16. Component Design Specification` Count:** **`0 / 155`** (`100%` missing).
* **Pre-Enhancement Mean Design Score:** **`0.99 / 5.0`** (`155 / 155` classified `NEEDS_MAJOR_DESIGN_REVISION` on visual design readiness).
* **Core Design Gaps Identified:**
  1. Zero visual part anatomy diagrams or `14`-attribute visual part breakdowns (`16.2`).
  2. Incomplete geometric box-model, optical alignment, truncation, and `zIndex` stacking specifications (`16.3`).
  3. Variant & size sections lacked per-variant visual comparisons, domain-appropriate size scales (`Avatar` vs `Dialog` vs `Table` density), and token gap classifications (`16.4`–`16.5`, `16.10`).
  4. State visual styling (`opacity`, borders, focus outlines, error non-color cues, reduced motion choreography) lacked concrete before/after visual tables (`16.6`, `16.11`).
  5. Web CSS Module / DOM structure vs Native iOS `shadow*`, Android `elevation`/`ripple`, `SafeAreaContainer` insets, and RN `StyleSheet` visual breakdowns were omitted (`16.13`–`16.14`).

## 2. Per-Component Pre-Enhancement Baseline Audit (`155 / 155`)

| Comp ID | Name | Domain | Design Archetype | Engineering Tier | Existing Sec. 16 | Pre-Design Score (`0.2.0`) | Pre-Enhancement Readiness |
|---|---|---|---|---|---|---:|---|
| `EVRA-COMP-001` | `Box` | `01-foundation` | `Layout Container` | `C1` | `No (0 / 16 subsections)` | `1.1 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-002` | `Stack` | `01-foundation` | `Layout Container` | `C1` | `No (0 / 16 subsections)` | `1.1 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-003` | `Flex` | `01-foundation` | `Layout Container` | `C1` | `No (0 / 16 subsections)` | `1.1 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-004` | `Spacer` | `01-foundation` | `Layout Utility` | `C1` | `No (0 / 16 subsections)` | `1.1 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-005` | `AspectRatio` | `01-foundation` | `Layout Container` | `C1` | `No (0 / 16 subsections)` | `1.1 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-006` | `Typography` | `01-foundation` | `Typography Surface` | `C1` | `No (0 / 16 subsections)` | `1.1 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-007` | `Heading` | `01-foundation` | `Typography Surface` | `C1` | `No (0 / 16 subsections)` | `1.1 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-008` | `InlineCode` | `01-foundation` | `Typography Surface` | `C1` | `No (0 / 16 subsections)` | `1.1 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-009` | `Blockquote` | `01-foundation` | `Typography Surface` | `C1` | `No (0 / 16 subsections)` | `1.1 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-010` | `HighlightText` | `01-foundation` | `Typography Surface` | `C1` | `No (0 / 16 subsections)` | `1.1 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-011` | `Button` | `01-foundation` | `Action Control` | `C2` | `No (0 / 16 subsections)` | `1.1 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-012` | `IconButton` | `01-foundation` | `Action Control` | `C2` | `No (0 / 16 subsections)` | `1.1 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-013` | `ToggleButton` | `01-foundation` | `Action Control` | `C2` | `No (0 / 16 subsections)` | `1.1 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-014` | `ButtonGroup` | `01-foundation` | `Action Composite` | `C2` | `No (0 / 16 subsections)` | `1.1 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-015` | `SplitButton` | `01-foundation` | `Action Composite` | `C4` | `No (0 / 16 subsections)` | `0.9 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-016` | `Icon` | `01-foundation` | `Iconography Primitive` | `C1` | `No (0 / 16 subsections)` | `1.1 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-017` | `Divider` | `01-foundation` | `Divider Surface` | `C1` | `No (0 / 16 subsections)` | `1.1 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-018` | `Surface` | `01-foundation` | `Surface Container` | `C1` | `No (0 / 16 subsections)` | `1.1 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-019` | `Form` | `02-forms` | `Form Structure` | `C2` | `No (0 / 16 subsections)` | `1.1 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-020` | `FormField` | `02-forms` | `Form Structure` | `C4` | `No (0 / 16 subsections)` | `0.9 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-021` | `FormLabel` | `02-forms` | `Form Structure` | `C1` | `No (0 / 16 subsections)` | `1.1 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-022` | `FormHelperText` | `02-forms` | `Form Structure` | `C1` | `No (0 / 16 subsections)` | `1.1 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-023` | `FormErrorMessage` | `02-forms` | `Form Structure` | `C1` | `No (0 / 16 subsections)` | `1.1 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-024` | `Fieldset` | `02-forms` | `Form Structure` | `C1` | `No (0 / 16 subsections)` | `1.1 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-025` | `Input` | `02-forms` | `Form Control` | `C2` | `No (0 / 16 subsections)` | `1.1 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-026` | `TextField` | `02-forms` | `Form Control` | `C2` | `No (0 / 16 subsections)` | `1.1 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-027` | `Textarea` | `02-forms` | `Form Control` | `C2` | `No (0 / 16 subsections)` | `1.1 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-028` | `PasswordInput` | `02-forms` | `Form Control` | `C2` | `No (0 / 16 subsections)` | `1.1 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-029` | `SearchInput` | `02-forms` | `Form Control` | `C2` | `No (0 / 16 subsections)` | `1.1 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-030` | `MaskedInput` | `02-forms` | `Form Control` | `C4` | `No (0 / 16 subsections)` | `0.9 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-031` | `NumberInput` | `02-forms` | `Form Control` | `C4` | `No (0 / 16 subsections)` | `0.9 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-032` | `Slider` | `02-forms` | `Form Control` | `C4` | `No (0 / 16 subsections)` | `0.9 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-033` | `Rating` | `02-forms` | `Form Control` | `C3` | `No (0 / 16 subsections)` | `0.9 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-034` | `Checkbox` | `02-forms` | `Form Control` | `C3` | `No (0 / 16 subsections)` | `0.9 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-035` | `CheckboxGroup` | `02-forms` | `Form Control` | `C4` | `No (0 / 16 subsections)` | `0.9 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-036` | `Radio` | `02-forms` | `Form Control` | `C3` | `No (0 / 16 subsections)` | `0.9 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-037` | `RadioGroup` | `02-forms` | `Form Control` | `C4` | `No (0 / 16 subsections)` | `0.9 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-038` | `Switch` | `02-forms` | `Form Control` | `C3` | `No (0 / 16 subsections)` | `0.9 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-039` | `Select` | `02-forms` | `Composite Input / Picker` | `C5` | `No (0 / 16 subsections)` | `0.9 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-040` | `Option` | `02-forms` | `Composite Input / Picker` | `C3` | `No (0 / 16 subsections)` | `0.9 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-041` | `Autocomplete` | `02-forms` | `Composite Input / Picker` | `C5` | `No (0 / 16 subsections)` | `0.9 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-042` | `Combobox` | `02-forms` | `Composite Input / Picker` | `C5` | `No (0 / 16 subsections)` | `0.9 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-043` | `DatePicker` | `02-forms` | `Composite Input / Picker` | `C5` | `No (0 / 16 subsections)` | `0.9 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-044` | `DateRangePicker` | `02-forms` | `Composite Input / Picker` | `C5` | `No (0 / 16 subsections)` | `0.9 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-045` | `TimePicker` | `02-forms` | `Composite Input / Picker` | `C5` | `No (0 / 16 subsections)` | `0.9 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-046` | `DateTimePicker` | `02-forms` | `Composite Input / Picker` | `C5` | `No (0 / 16 subsections)` | `0.9 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-047` | `DateField` | `02-forms` | `Form Control` | `C4` | `No (0 / 16 subsections)` | `0.9 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-048` | `FileUpload` | `02-forms` | `Composite Input / Picker` | `C5` | `No (0 / 16 subsections)` | `0.9 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-049` | `Dropzone` | `02-forms` | `Composite Input / Picker` | `C4` | `No (0 / 16 subsections)` | `0.9 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-050` | `PinInput` | `02-forms` | `Form Control` | `C4` | `No (0 / 16 subsections)` | `0.9 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-051` | `TagInput` | `02-forms` | `Form Control` | `C4` | `No (0 / 16 subsections)` | `0.9 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-052` | `ColorInput` | `02-forms` | `Composite Input / Picker` | `C4` | `No (0 / 16 subsections)` | `0.9 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-053` | `Link` | `03-navigation` | `Navigation Control` | `C2` | `No (0 / 16 subsections)` | `1.1 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-054` | `NavBar` | `03-navigation` | `Navigation Bar / Composite` | `C4` | `No (0 / 16 subsections)` | `0.9 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-055` | `NavRail` | `03-navigation` | `Navigation Bar / Composite` | `C4` | `No (0 / 16 subsections)` | `0.9 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-056` | `BottomNavBar` | `03-navigation` | `Navigation Bar / Composite` | `C4` | `No (0 / 16 subsections)` | `0.9 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-057` | `Tabs` | `03-navigation` | `Navigation Bar / Composite` | `C4` | `No (0 / 16 subsections)` | `0.9 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-058` | `SegmentedControl` | `03-navigation` | `Navigation Control` | `C3` | `No (0 / 16 subsections)` | `0.9 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-059` | `Breadcrumbs` | `03-navigation` | `Navigation Control` | `C2` | `No (0 / 16 subsections)` | `1.1 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-060` | `Stepper` | `03-navigation` | `Navigation Control` | `C3` | `No (0 / 16 subsections)` | `0.9 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-061` | `Menu` | `03-navigation` | `Navigation Bar / Composite` | `C5` | `No (0 / 16 subsections)` | `0.9 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-062` | `ContextMenu` | `03-navigation` | `Navigation Bar / Composite` | `C4` | `No (0 / 16 subsections)` | `0.9 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-063` | `Pagination` | `03-navigation` | `Navigation Control` | `C4` | `No (0 / 16 subsections)` | `0.9 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-064` | `Avatar` | `04-data-display` | `Media & Identity Display` | `C2` | `No (0 / 16 subsections)` | `1.1 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-065` | `AvatarGroup` | `04-data-display` | `Media & Identity Display` | `C1` | `No (0 / 16 subsections)` | `1.1 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-066` | `Badge` | `04-data-display` | `Content / Badge Surface` | `C1` | `No (0 / 16 subsections)` | `1.1 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-067` | `Tag` | `04-data-display` | `Content / Badge Surface` | `C2` | `No (0 / 16 subsections)` | `1.1 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-068` | `Chip` | `04-data-display` | `Content / Badge Surface` | `C2` | `No (0 / 16 subsections)` | `1.1 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-069` | `Card` | `04-data-display` | `Content / Badge Surface` | `C1` | `No (0 / 16 subsections)` | `1.1 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-070` | `StatCard` | `04-data-display` | `Content / Badge Surface` | `C1` | `No (0 / 16 subsections)` | `1.1 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-071` | `Accordion` | `04-data-display` | `Content / Badge Surface` | `C4` | `No (0 / 16 subsections)` | `0.9 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-072` | `Collapsible` | `04-data-display` | `Content / Badge Surface` | `C3` | `No (0 / 16 subsections)` | `0.9 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-073` | `List` | `04-data-display` | `Content / Badge Surface` | `C1` | `No (0 / 16 subsections)` | `1.1 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-074` | `DescriptionList` | `04-data-display` | `Content / Badge Surface` | `C1` | `No (0 / 16 subsections)` | `1.1 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-075` | `TreeView` | `04-data-display` | `Structured Data Grid / Tree` | `C5` | `No (0 / 16 subsections)` | `0.9 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-076` | `Timeline` | `04-data-display` | `Content / Badge Surface` | `C1` | `No (0 / 16 subsections)` | `1.1 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-077` | `Table` | `04-data-display` | `Structured Data Grid / Tree` | `C1` | `No (0 / 16 subsections)` | `1.1 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-078` | `DataTable` | `04-data-display` | `Structured Data Grid / Tree` | `C5` | `No (0 / 16 subsections)` | `0.9 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-079` | `Image` | `04-data-display` | `Media & Identity Display` | `C2` | `No (0 / 16 subsections)` | `1.1 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-080` | `Carousel` | `04-data-display` | `Media & Identity Display` | `C4` | `No (0 / 16 subsections)` | `0.9 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-081` | `ImageGallery` | `04-data-display` | `Media & Identity Display` | `C4` | `No (0 / 16 subsections)` | `0.9 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-082` | `ChartContainer` | `04-data-display` | `Data Visualization` | `C5` | `No (0 / 16 subsections)` | `0.9 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-083` | `BarChart` | `04-data-display` | `Data Visualization` | `C4` | `No (0 / 16 subsections)` | `0.9 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-084` | `LineChart` | `04-data-display` | `Data Visualization` | `C4` | `No (0 / 16 subsections)` | `0.9 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-085` | `AreaChart` | `04-data-display` | `Data Visualization` | `C4` | `No (0 / 16 subsections)` | `0.9 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-086` | `PieChart` | `04-data-display` | `Data Visualization` | `C4` | `No (0 / 16 subsections)` | `0.9 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-087` | `Sparkline` | `04-data-display` | `Data Visualization` | `C1` | `No (0 / 16 subsections)` | `1.1 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-088` | `Alert` | `05-feedback` | `Status & Notification Surface` | `C2` | `No (0 / 16 subsections)` | `1.1 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-089` | `Banner` | `05-feedback` | `Status & Notification Surface` | `C2` | `No (0 / 16 subsections)` | `1.1 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-090` | `Toast` | `05-feedback` | `Status & Notification Surface` | `C4` | `No (0 / 16 subsections)` | `0.9 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-091` | `ToastProvider` | `05-feedback` | `Status & Notification Surface` | `C4` | `No (0 / 16 subsections)` | `0.9 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-092` | `Spinner` | `05-feedback` | `Progress & Loading` | `C2` | `No (0 / 16 subsections)` | `1.1 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-093` | `Progress` | `05-feedback` | `Progress & Loading` | `C2` | `No (0 / 16 subsections)` | `1.1 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-094` | `Skeleton` | `05-feedback` | `Progress & Loading` | `C1` | `No (0 / 16 subsections)` | `1.1 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-095` | `LoadingOverlay` | `05-feedback` | `Progress & Loading` | `C2` | `No (0 / 16 subsections)` | `1.1 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-096` | `Dialog` | `05-feedback` | `Floating / Modal Overlay` | `C5` | `No (0 / 16 subsections)` | `0.9 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-097` | `AlertDialog` | `05-feedback` | `Floating / Modal Overlay` | `C4` | `No (0 / 16 subsections)` | `0.9 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-098` | `Tooltip` | `05-feedback` | `Floating / Modal Overlay` | `C4` | `No (0 / 16 subsections)` | `0.9 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-099` | `Popover` | `05-feedback` | `Floating / Modal Overlay` | `C4` | `No (0 / 16 subsections)` | `0.9 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-100` | `EmptyState` | `05-feedback` | `Status & Notification Surface` | `C1` | `No (0 / 16 subsections)` | `1.1 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-101` | `ErrorFallback` | `05-feedback` | `Status & Notification Surface` | `C2` | `No (0 / 16 subsections)` | `1.1 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-102` | `AppShell` | `06-advanced-layout` | `Adaptive Layout Shell` | `C4` | `No (0 / 16 subsections)` | `0.9 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-103` | `Grid` | `06-advanced-layout` | `Adaptive Layout Shell` | `C1` | `No (0 / 16 subsections)` | `1.1 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-104` | `MasonryGrid` | `06-advanced-layout` | `Geometry & Virtualization Layout` | `C4` | `No (0 / 16 subsections)` | `0.9 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-105` | `SplitPane` | `06-advanced-layout` | `Geometry & Virtualization Layout` | `C5` | `No (0 / 16 subsections)` | `0.9 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-106` | `Drawer` | `06-advanced-layout` | `Sliding Overlay Sheet` | `C4` | `No (0 / 16 subsections)` | `0.9 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-107` | `BottomSheet` | `06-advanced-layout` | `Sliding Overlay Sheet` | `C4` | `No (0 / 16 subsections)` | `0.9 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-108` | `ActionSheet` | `06-advanced-layout` | `Sliding Overlay Sheet` | `C4` | `No (0 / 16 subsections)` | `0.9 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-109` | `ScrollArea` | `06-advanced-layout` | `Geometry & Virtualization Layout` | `C3` | `No (0 / 16 subsections)` | `0.9 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-110` | `VirtualList` | `06-advanced-layout` | `Geometry & Virtualization Layout` | `C5` | `No (0 / 16 subsections)` | `0.9 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-111` | `StickyHeaderSection` | `06-advanced-layout` | `Adaptive Layout Shell` | `C2` | `No (0 / 16 subsections)` | `1.1 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-112` | `Container` | `06-advanced-layout` | `Adaptive Layout Shell` | `C1` | `No (0 / 16 subsections)` | `1.1 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-113` | `SafeAreaContainer` | `06-advanced-layout` | `Adaptive Layout Shell` | `C1` | `No (0 / 16 subsections)` | `1.1 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-114` | `MasterDetailLayout` | `06-advanced-layout` | `Adaptive Layout Shell` | `C4` | `No (0 / 16 subsections)` | `0.9 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-115` | `Calendar` | `07-specialized` | `Specialized Rich Widget` | `C5` | `No (0 / 16 subsections)` | `0.9 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-116` | `TimeClock` | `07-specialized` | `Specialized Rich Widget` | `C4` | `No (0 / 16 subsections)` | `0.9 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-117` | `EventCalendar` | `07-specialized` | `Specialized Rich Widget` | `C5` | `No (0 / 16 subsections)` | `0.9 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-118` | `TimeSlotPicker` | `07-specialized` | `Specialized Rich Widget` | `C4` | `No (0 / 16 subsections)` | `0.9 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-119` | `CommandPalette` | `07-specialized` | `Specialized Rich Widget` | `C5` | `No (0 / 16 subsections)` | `0.9 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-120` | `Kbd` | `07-specialized` | `Specialized Rich Widget` | `C1` | `No (0 / 16 subsections)` | `1.1 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-121` | `MarkdownEditor` | `07-specialized` | `Specialized Rich Widget` | `C5` | `No (0 / 16 subsections)` | `0.9 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-122` | `MarkdownRenderer` | `07-specialized` | `Specialized Rich Widget` | `C1` | `No (0 / 16 subsections)` | `1.1 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-123` | `CodeBlock` | `07-specialized` | `Specialized Rich Widget` | `C2` | `No (0 / 16 subsections)` | `1.1 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-124` | `DiffViewer` | `07-specialized` | `Specialized Rich Widget` | `C4` | `No (0 / 16 subsections)` | `0.9 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-125` | `JsonInspector` | `07-specialized` | `Specialized Rich Widget` | `C4` | `No (0 / 16 subsections)` | `0.9 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-126` | `SortableList` | `07-specialized` | `Specialized Rich Widget` | `C5` | `No (0 / 16 subsections)` | `0.9 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-127` | `FilterBar` | `07-specialized` | `Specialized Rich Widget` | `C4` | `No (0 / 16 subsections)` | `0.9 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-128` | `FacetedFilterGroup` | `07-specialized` | `Specialized Rich Widget` | `C4` | `No (0 / 16 subsections)` | `0.9 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-129` | `SortSelector` | `07-specialized` | `Specialized Rich Widget` | `C3` | `No (0 / 16 subsections)` | `0.9 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-130` | `Tour` | `07-specialized` | `Specialized Rich Widget` | `C5` | `No (0 / 16 subsections)` | `0.9 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-131` | `OnboardingChecklist` | `07-specialized` | `Specialized Rich Widget` | `C2` | `No (0 / 16 subsections)` | `1.1 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-132` | `FeatureBeacon` | `07-specialized` | `Specialized Rich Widget` | `C1` | `No (0 / 16 subsections)` | `1.1 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-133` | `ThemeProvider` | `08-infrastructure` | `Behavioral Infrastructure` | `C5` | `No (0 / 16 subsections)` | `0.9 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-134` | `EvraProvider` | `08-infrastructure` | `Behavioral Infrastructure` | `C4` | `No (0 / 16 subsections)` | `0.9 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-135` | `DirectionProvider` | `08-infrastructure` | `Behavioral Infrastructure` | `C3` | `No (0 / 16 subsections)` | `0.9 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-136` | `ReducedMotionProvider` | `08-infrastructure` | `Behavioral Infrastructure` | `C3` | `No (0 / 16 subsections)` | `0.9 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-137` | `Portal` | `08-infrastructure` | `Behavioral Infrastructure` | `C4` | `No (0 / 16 subsections)` | `0.9 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-138` | `PortalHost` | `08-infrastructure` | `Behavioral Infrastructure` | `C4` | `No (0 / 16 subsections)` | `0.9 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-139` | `Overlay` | `08-infrastructure` | `Behavioral Infrastructure` | `C2` | `No (0 / 16 subsections)` | `1.1 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-140` | `FocusScope` | `08-infrastructure` | `Behavioral Infrastructure` | `C5` | `No (0 / 16 subsections)` | `0.9 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-141` | `RovingFocusGroup` | `08-infrastructure` | `Behavioral Infrastructure` | `C4` | `No (0 / 16 subsections)` | `0.9 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-142` | `DismissableLayer` | `08-infrastructure` | `Behavioral Infrastructure` | `C5` | `No (0 / 16 subsections)` | `0.9 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-143` | `ScrollLock` | `08-infrastructure` | `Behavioral Infrastructure` | `C4` | `No (0 / 16 subsections)` | `0.9 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-144` | `VisuallyHidden` | `08-infrastructure` | `Behavioral Infrastructure` | `C1` | `No (0 / 16 subsections)` | `1.1 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-145` | `LiveRegion` | `08-infrastructure` | `Behavioral Infrastructure` | `C3` | `No (0 / 16 subsections)` | `0.9 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-146` | `SkipLink` | `08-infrastructure` | `Behavioral Infrastructure` | `C2` | `No (0 / 16 subsections)` | `1.1 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-147` | `FloatingAnchor` | `08-infrastructure` | `Behavioral Infrastructure` | `C4` | `No (0 / 16 subsections)` | `0.9 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-148` | `Positioner` | `08-infrastructure` | `Behavioral Infrastructure` | `C5` | `No (0 / 16 subsections)` | `0.9 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-149` | `ClientOnly` | `08-infrastructure` | `Behavioral Infrastructure` | `C2` | `No (0 / 16 subsections)` | `1.1 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-150` | `ErrorBoundary` | `08-infrastructure` | `Behavioral Infrastructure` | `C4` | `No (0 / 16 subsections)` | `0.9 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-151` | `ThemeInitScript` | `08-infrastructure` | `Behavioral Infrastructure` | `C2` | `No (0 / 16 subsections)` | `1.1 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-152` | `BreakpointShow` | `08-infrastructure` | `Behavioral Infrastructure` | `C2` | `No (0 / 16 subsections)` | `1.1 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-153` | `ResizeObserverBox` | `08-infrastructure` | `Behavioral Infrastructure` | `C3` | `No (0 / 16 subsections)` | `0.9 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-154` | `ViewportSentinel` | `08-infrastructure` | `Behavioral Infrastructure` | `C3` | `No (0 / 16 subsections)` | `0.9 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
| `EVRA-COMP-155` | `OutsidePressDetector` | `08-infrastructure` | `Behavioral Infrastructure` | `C2` | `No (0 / 16 subsections)` | `1.1 / 5.0` | `NEEDS_MAJOR_DESIGN_REVISION` |
