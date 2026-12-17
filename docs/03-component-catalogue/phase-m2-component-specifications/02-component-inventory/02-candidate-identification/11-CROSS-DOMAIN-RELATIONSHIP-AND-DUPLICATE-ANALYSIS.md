# Phase 03 M2.2.2 — Cross-Domain Relationship & Duplicate Candidate Analysis

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-215` |
| **Title** | Phase 03 M2.2.2 — Cross-Domain Relationship & Duplicate Candidate Analysis |
| **Version** | `1.1.0` |
| **Status** | `APPROVED` |
| **Approved Date** | `2026-12-17` |
| **Approved By** | `Ezhil` *(Maintainer — `DEC-P3-M2-012` `APPROVE_M2_2_2`)* |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Software Architect & Taxonomy Ownership Lead |
| **Reviewer** | Maintainer (`Ezhil` — Approved `2026-12-17`) |
| **Purpose** | Consolidate all intra-category duplicate synonym clusters, cross-domain functional overlaps, and architectural composition dependency chains uncovered across `CAND-001`–`CAND-207` ahead of `M2.2.3` boundary resolution. |
| **Scope** | Cross-domain analysis of all `207` candidates across `8` domains (`EVRA-DOC-207`–`214`); performs `0` unilateral merges (`Q-M22-001`–`044` routed to `M2.2.3`). |
| **Related Documents** | [11-COMPONENT-CATEGORY-OWNERSHIP-MATRIX.md](../../../11-COMPONENT-CATEGORY-OWNERSHIP-MATRIX.md), [02-CANONICAL-COMPONENT-IDENTIFICATION-METHODOLOGY.md](../01-governance/02-CANONICAL-COMPONENT-IDENTIFICATION-METHODOLOGY.md), [13-UNRESOLVED-QUESTIONS-AND-OWNERSHIP-REGISTER.md](./13-UNRESOLVED-QUESTIONS-AND-OWNERSHIP-REGISTER.md) |

---

## 1. Exact Synonym & Consolidatable Duplicate Clusters (Routed to `M2.2.3`)

Every synonym/duplicate pair surfaced across `EVRA-DOC-122`–`129` is preserved transparently rather than silently collapsed during identification:

| Duplicate Cluster | Candidate IDs Involved | Category / Domain | Nature of Collision | `M2.2.3` Resolution Target |
|---|---|---|---|---|
| **Divider synonyms** | `CAND-024` `Divider` vs. `CAND-025` `Separator` vs. `CAND-026` `LabeledDivider` | `CAT-005` (`Foundation`) | Identical hairline primitive (`SRC-003` L650/L747 `Divider` vs. ARIA `Separator`); label mode fold check | `Q-M22-005` (`M22-FND-001`) |
| **Surface synonyms** | `CAND-027` `Surface` vs. `CAND-028` `Paper` vs. `CAND-029` `ElevationFrame` | `CAT-006` (`Foundation`) | EVRA `Surface` (`EVRA-DOC-130`) vs. Material legacy `Paper`; shadow wrapper vs. prop | `Q-M22-006` (`M22-FND-002`) |
| **Form field wrapper** | `CAND-031` `FormField` vs. `CAND-032` `FormControl` | `CAT-007` (`Forms`) | Dual field-context wrappers naming the exact same label/hint/error accessibility wiring | `Q-M22-007` (`M22-FND-003`) |
| **OTP / PIN synonyms** | `CAND-066` `PinInput` vs. `CAND-067` `OtpInput` | `CAT-014` (`Forms`) | Identical segmented input cell architecture differing only by HTML `autocomplete` attribute | `Q-M22-013` (`M22-FND-004`) |
| **Menu synonyms** | `CAND-078` `Menu` vs. `CAND-080` `DropdownMenu` | `CAT-017` (`Navigation`) | Identical action popup trigger (`SRC-003` L679 `Menu` vs. Radix-style `DropdownMenu`) | `Q-M22-014` (`M22-FND-005`) |
| **Toast synonyms** | `CAND-113` `Toast` vs. `CAND-114` `Snackbar` | `CAT-025` (`Feedback`) | Identical notification queue/timer/live-region system differing only by Material edge name | `Q-M22-019` (`M22-FND-006`) |
| **Progress duplicates** | `CAND-118` `Progress` vs. `CAND-119` `ProgressBar` vs. `CAND-120` `CircularProgress` | `CAT-026` (`Feedback`) | `SRC-003` L575 `Progress` collides directly with linear/circular sub-variants | `Q-M22-020` (`M22-FND-007`) |
| **Splitter families** | `CAND-136` `SplitPane` vs. `CAND-137` `ResizablePanelGroup` | `CAT-032` (`Advanced Layout`) | Single-split vs. compound multi-pane splitter duplicating window-splitter mechanics | `Q-M22-024` (`M22-FND-008`) |
| **Edge sheet synonym** | `CAND-138` `Drawer` vs. `CAND-139` `SideSheet` | `CAT-033` (`Advanced Layout`) | `SideSheet` duplicates `Drawer` (`placement="right"` / `"left"`) | `Q-M22-025` |
| **Overlay scrim synonym** | `CAND-185` `Overlay` vs. `CAND-186` `Backdrop` | `CAT-045` (`Infrastructure`) | Identical modal backdrop scrim (`SRC-003` L572 `Overlay` vs. MUI `Backdrop`) | `Q-M22-030` (`M22-FND-009`) |
| **SSR gate synonym** | `CAND-199` `ClientOnly` vs. `CAND-200` `NoSsr` | `CAT-049` (`Infrastructure`) | Identical `'use client'` hydration deferral gate (`EVRA-DOC-151` uses `ClientOnly`) | `Q-M22-033` (`M22-FND-010`) |
| **Layout/Visibility convenience presets** | `HStack`/`VStack`/`Center` (`CAT-001`), `Paragraph`/`Caption` (`CAT-002`), `SimpleGrid`/`BentoGrid` (`CAT-031`), `ResponsiveStack` (`CAT-035` vs. `CAT-001` `Stack`), `BreakpointHide` (`CAT-050`) | `CAT-001`, `002`, `031`, `035`, `050` | Convenience thin wrappers over single primary primitives (`Stack`, `Typography`, `Grid`, `BreakpointShow`) | `Q-M22-001`–`003`, `023`, `026`, `034` |
| **Live announcement overlap** | `CAND-193` `LiveRegion` vs. `CAND-194` `AccessibilityAnnouncer` | `CAT-047` (`Infrastructure`) | Declarative live node vs. imperative `announce()` dispatcher | `Q-M22-031` |

---

## 2. Cross-Domain Functional & Ownership Boundaries Verified Against `EVRA-DOC-130`

| Boundary Pair | Canonical Owner 1 | Canonical Owner 2 | Enforced Ownership Distinction | Open Verification Note |
|---|---|---|---|---|
| `ToggleButton` vs. `Switch` | `CAND-019` `ToggleButton` (`CAT-003`) | `CAND-051` `Switch` (`CAT-010`) | Pressed toolbar action (`aria-pressed`) vs. boolean form/setting (`role="switch"`) (`EVRA-DOC-130`) | Clean — keep distinct |
| `Surface` vs. `Card` | `CAND-027` `Surface` (`CAT-006`) | `CAND-088` `Card` (`CAT-019`) | Unopinionated elevation surface vs. structured multi-slot informational card (`EVRA-DOC-130`) | Clean — keep distinct |
| `Tag`/`Chip` vs. `TagInput` | `CAND-086`/`087` (`CAT-018`) | `CAND-068` `TagInput` (`CAT-014`) | Display/filter metadata pills vs. editable multi-token text input (`EVRA-DOC-130`) | Resolve `Tag` vs. `Chip` (`Q-M22-016`) |
| `Calendar` vs. `DatePicker` | `CAND-150` `Calendar` (`CAT-036`) | `CAND-057` `DatePicker` (`CAT-012`) | Embedded 2D calendar grid (`Specialized`) vs. form field + `Popover` trigger (`Forms`) (`EVRA-DOC-130`) | Resolve `RangeCalendar` & sub-views (`Q-M22-027`) |
| `CalendarHeaderControls` (`SRC-003` L571) | `CAND-154` (`CAT-036`) | Excluded from `CAT-015`–`017` | Disambiguates `SRC-003` L571 `"Navigation"` into `Calendar` header controls (`EVRA-DOC-130` L56) | Confirm subcomponent vs. ID (`Q-M22-027`) |
| `FormLabel`/`HelperText`/`ErrorMessage` vs. `FormField` | `CAND-033`–`035` (`CAT-007`) | `CAND-031` `FormField` (`CAT-007`) | Cross-category shared field primitives (`SRC-003` L568) vs. parent-owned compound children | Open `Q-M22-038` (`M2.2.3`) |
| `TextField` vs. `FormField` + `Input` | `CAND-038` (`CAT-008`) | `CAND-031` + `CAND-037` (`CAT-007`/`008`) | Convenience composite (`SRC-003` L568) vs. lower-level composable field primitives | Open `Q-M22-039` (`M2.2.3`) |
| `NavBar`/`NavRail` vs. `AppHeader`/`AppSidebar` | `CAND-071`, `CAND-072` (`CAT-015`) | `CAND-131` `AppShell` (`CAT-030`) | Navigation destination controls vs. persistent app layout shell slots | Open `Q-M22-040` (`M2.2.3`) |
| `Tooltip` vs. `ChartTooltip` | `CAND-125` `Tooltip` (`CAT-028`) | `CAND-109` `ChartTooltip` (`CAT-023`) | General DOM hover/focus hint (`Feedback`) vs. data-series scrub readout (`Data Visualization`) (`EVRA-DOC-130`) | Open `Q-M22-036` (`M2.2.3`: standalone vs. `ChartContainer` child) |
| `Menu` vs. `Select` vs. `Combobox` vs. `Autocomplete` | `CAND-078` `Menu` (`CAT-017`) | `CAND-052`/`054`/`055` (`CAT-011`) | Action commands (`role="menu"`) vs. value selection (`role="listbox"` / `combobox`) (`EVRA-DOC-130`) | Clarify `Autocomplete` vs. `Combobox` (`Q-M22-010`) |
| `Dialog` vs. `Drawer` / `BottomSheet` | `CAND-123` `Dialog` (`CAT-027`) | `CAND-138`/`140` (`CAT-033`) | Centered modal dialogs (`Feedback`) vs. edge/snap-point transient sheets (`Advanced Layout`) | Clean — keep distinct |
| `ErrorBoundary` vs. `ErrorFallback` | `CAND-201` `ErrorBoundary` (`CAT-049`) | `CAND-129` `ErrorFallback` (`CAT-029`) | React render-error catcher (`Infrastructure`) vs. visual recovery UI card (`Feedback`) (`EVRA-DOC-130`) | Tier note tracked at `Q-M22-044` (`M2.2.3`) |
| `ToastProvider` vs. `EvraProvider` & `ToastViewport` | `CAND-115`/`116` (`CAT-025`) | `CAND-180` `EvraProvider` (`CAT-044`) | Domain notification queue controller vs. optional root app-provider aggregator (`ToastViewport` child check) | Open `Q-M22-037` & `Q-M22-041` (`M2.2.3`) |
| `SplitButton`, `Kbd` cross-platform/tier checks | `CAND-021` (`CAT-003`), `CAND-161` (`CAT-038`) | `CAT-017` (`Menu`), `EVRA-DOC-151` | Composition wrapper vs. headless tier (`SplitButton`); `WEB_ONLY` vs. Native decorative keycap (`Kbd`) | Open `Q-M22-042` & `Q-M22-043` (`M2.2.3`) |
| `DismissableLayer` vs. `OutsidePressDetector` | `CAND-190` (`CAT-046`) | `CAND-207` (`CAT-050`) | Global stack-aware Escape+outside modal layer (`CAT-046`) vs. non-stacking observer (`CAT-050`) (`EVRA-DOC-130` L93) | Resolve overlap (`Q-M22-035`, `M22-FND-011`) |
| `Container` vs. `BreakpointShow` | `CAND-146` (`CAT-035`) | `CAND-203` (`CAT-050`) | Max-width layout container vs. conditional breakpoint visibility helper (`EVRA-DOC-130` L93) | Clean — keep distinct |

---

## 3. Core Cross-Domain Acyclic Dependency Pyramid (`EVRA-ADR-001`)

Candidate dependencies flow strictly **downward/laterally toward Foundation and Infrastructure**, with zero circular cross-domain cycles:

```text
Tier 0 (Tokens & Pure Core — Zero UI Components):
  @evra-ui/tokens  <--  @evra-ui/theme  <--  @evra-ui/core (useControllableState, clamp, scales, portal registry)

Tier 1 (Infrastructure Primitives & Guards):
  CAT-044 Providers (ThemeProvider, DirectionProvider, ReducedMotionProvider)
  CAT-045 Portals/Layers (Portal, PortalHost, Overlay)
  CAT-046 Focus/Interaction (FocusScope, RovingFocusGroup, DismissableLayer, ScrollLock)
  CAT-047 A11y Helpers (VisuallyHidden, LiveRegion, SkipLink)
  CAT-048 Floating Anchors (FloatingAnchor, Positioner)
  CAT-049/050 SSR & Observers (ClientOnly, ErrorBoundary, ThemeInitScript, BreakpointShow, ResizeObserverBox)

Tier 2 (Atomic Foundation & Base Inputs):
  CAT-001..006 (Box, Stack, Typography, Heading, Button, IconButton, ToggleButton, Icon, Divider, Surface)
  CAT-007/008/010 (FormField, FormLabel, Input, Textarea, Checkbox, Radio, Switch)
  CAT-015/020/026 (Link, List, Spinner, Progress, Skeleton)

Tier 3 (Floating Overlays, Navigation Composites & Pickers):
  CAT-027/028/033 (Dialog, AlertDialog, Popover, Tooltip, Drawer, BottomSheet -> compose Tier 1 Portal/Overlay/FocusScope/Positioner)
  CAT-016/017 (Tabs, Breadcrumbs, Menu, Pagination -> compose RovingFocusGroup, FloatingAnchor, Portal)
  CAT-011/012/036 (Select, Autocomplete, Combobox, DatePicker -> compose Input, Popover, Calendar, LiveRegion)

Tier 4 (Rich / Specialized Heavy Widgets — Decoupled via Q-021):
  CAT-021 DataTable (Table + Checkbox + Pagination + SortSelector + VirtualList)
  CAT-023 Charts (ChartContainer + ResizeObserverBox + ChartTooltip + FloatingAnchor)
  CAT-013/037/038/039/041/042/043 (FileUpload, EventCalendar, CommandPalette, RichTextEditor, SortableList, QueryBuilder, Tour)
```
