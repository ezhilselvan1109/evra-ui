# Phase 03 M2.2.2.1 — Boundary, Duplicate, and Composition Review

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-225` |
| **Title** | Phase 03 M2.2.2.1 — Boundary, Duplicate, and Composition Review |
| **Version** | `1.0.0` |
| **Status** | `IN_REVIEW` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Independent Principal Software Architect & Boundary Auditor |
| **Reviewer** | Maintainer (`Ezhil` — Pending Formal Review) |
| **Purpose** | Independently evaluate all `35` boundary/duplicate questions (`Q-M22-001`–`035`), verify duplicate synonym clusters and compound subcomponent/helper exclusions (`EVRA-DOC-215`/`217`), and document unflagged boundary tensions requiring `M2.2.3` adjudication (`M2221-FND-001` & `004`). |
| **Scope** | Dimension F across `EVRA-DOC-207`–`215` and `EVRA-DOC-217`; makes `0` final canonical identity rulings (reserved for `M2.2.3`). |
| **Related Documents** | [11-CROSS-DOMAIN-RELATIONSHIP-AND-DUPLICATE-ANALYSIS.md](../11-CROSS-DOMAIN-RELATIONSHIP-AND-DUPLICATE-ANALYSIS.md), [13-UNRESOLVED-QUESTIONS-AND-OWNERSHIP-REGISTER.md](../13-UNRESOLVED-QUESTIONS-AND-OWNERSHIP-REGISTER.md), [11-COMPONENT-CATEGORY-OWNERSHIP-MATRIX.md](../../../../11-COMPONENT-CATEGORY-OWNERSHIP-MATRIX.md) |

---

## 1. Independent Assessment of All `35` Existing Questions (`Q-M22-001`–`035`)

Every single question `Q-M22-001`–`Q-M22-035` in `EVRA-DOC-217` was evaluated for genuineness, affected IDs, category ownership, competing responsibilities, source evidence, and resolution authority:

| Cluster Range | Categories | Candidate(s) Involved | Real Issue? | Resolution Path & Verification |
|---|---|---|---|---|
| `Q-M22-001`–`002` | `CAT-001` | `CAND-003` `HStack`, `CAND-004` `VStack`, `CAND-006` `Center` *(vs. `Stack`/`Flex`)* | **Yes** (thin ergonomic wrappers) | Carry into `M2.2.3` (`Maintainer Decision` — no source override). |
| `Q-M22-003` | `CAT-002` | `CAND-010` `Text`, `CAND-012` `Paragraph`, `CAND-013` `Caption` *(vs. `Typography`)* | **Yes** (typography API duplication; `SRC-003` L650 names `Typography`) | Carry into `M2.2.3` (`Maintainer Decision`). |
| `Q-M22-004` | `CAT-004` | `CAND-023` `SvgIcon` *(vs. `CAND-022` `Icon` `SRC-003` L337)* | **Yes** (duplicate vector wrapper) | Carry into `M2.2.3` (`Maintainer Decision`). |
| `Q-M22-005`–`007` | `CAT-005`–`007` | `Separator`/`LabeledDivider` vs `Divider`; `Paper`/`ElevationFrame` vs `Surface`; `FormControl` vs `FormField` | **Yes** (exact 1:1 synonyms; `SRC-003` L650/747 `Divider`; `EVRA-DOC-130` `Surface`) | Carry into `M2.2.3` alongside `M22-FND-001`–`003`. |
| `Q-M22-008`–`011` | `CAT-009`, `CAT-011` | `RangeSlider`; `Option` (`SRC-003` L569); `Autocomplete` vs `Combobox` (`SRC-003` L570/679); `MultiSelect` | **Yes** (`Option` multi-root ID rule `EVRA-DOC-183`; `Autocomplete` vs `Combobox` API split) | Carry into `M2.2.3` (`Maintainer Decision`). |
| `Q-M22-012`–`014` | `CAT-013`, `014`, `017` | `FileInput`/`FileAttachmentItem`; `OtpInput` vs `PinInput`; `DropdownMenu` vs `Menu` (`SRC-003` L679) | **Yes** (`Menu`/`PinInput` synonyms & child scoping) | Carry into `M2.2.3` (`M22-FND-004`–`005`). |
| `Q-M22-015`–`018` | `CAT-018`, `022`, `024` | `StatusDot` vs `Badge`; `Tag` vs `Chip`; `MediaFrame` vs `AspectRatio`; `Callout` vs `Alert` | **Yes** (display pill/box overlaps) | Carry into `M2.2.3` (`Maintainer Decision`). |
| `Q-M22-019`–`020` | `CAT-025`, `026` | `Snackbar` vs `Toast`; `ProgressBar`/`CircularProgress` vs `Progress` (`SRC-003` L575) | **Yes** (exact synonym/variant collisions) | Carry into `M2.2.3` (`M22-FND-006`–`007`). |
| `Q-M22-021`–`026` | `CAT-028`, `029`, `031`–`033`, `035` | `HoverCard`; `StatusResult`; `SimpleGrid`/`BentoGrid`; `SplitPane` vs `ResizablePanelGroup`; `SideSheet` vs `Drawer`; `ResponsiveStack` vs `Stack` | **Yes** (notice `SideSheet` & `ResponsiveStack` are 1:1 overlaps needing explicit `M2.2.3` consolidation rulings alongside `M22-FND-008`) | Carry into `M2.2.3` (`Maintainer Decision`). |
| `Q-M22-027`–`029` | `CAT-036`, `037`, `043` | `RangeCalendar`/`MonthYearGrid`/`CalendarHeaderControls` (`SRC-003` L571); `WeekScheduleGrid`/`AgendaView`; `Coachmark` vs `Tour` | **Yes** (compound child bundling vs. standalone export) | Carry into `M2.2.3` (`Maintainer Decision`). |
| `Q-M22-030`–`035` | `CAT-045`, `047`–`050` | `Backdrop`/`OverlayLayer` vs `Overlay`/`PortalHost`; `AccessibilityAnnouncer` vs `LiveRegion`; `FloatingArrow`; `NoSsr` vs `ClientOnly`; `BreakpointHide`; `OutsidePressDetector` vs `DismissableLayer` | **Yes** (`SRC-003` L572 `Overlay` vs `Backdrop`; `EVRA-DOC-130` L93 `OutsidePressDetector` vs `DismissableLayer`) | Carry into `M2.2.3` (`M22-FND-009`–`011`). |

---

## 2. Newly Identified Boundary & Question Register Gaps (`M2221-FND-001` & `M2221-FND-004`)

Independent review surfaced `6` additional boundary questions (`1` omitted `NEEDS_DECISION` row + `5` structural questions left in prose/Field `#24` without `Q-M22` tracking IDs):

| Proposed Question ID | Category | Candidate(s) | Unresolved Boundary / Structural Question | Related Finding |
|---|---|---|---|---|
| **Sync `Q-M22-019b` or `Q-M22-036`** | `CAT-023` & `CAT-025` | `CAND-109` `ChartTooltip`, `CAND-116` `ToastViewport` | `CAND-109` (`IN_SCOPE` + `Compound Subcomponent`) asks whether `SRC-003` L109 keeps a standalone ID vs. `ChartContainer` child; `CAND-116` (`NEEDS_DECISION`) lacks a `Q-M22` row in `EVRA-DOC-217`. | `M2221-FND-001` (`MEDIUM`) |
| **`Q-M22-037`** | `CAT-007`, `008` | `CAND-033` `FormLabel`, `CAND-034` `FormHelperText`, `CAND-035` `FormErrorMessage`, `CAND-038` `TextField` | Decide whether `FormLabel`/`HelperText`/`ErrorMessage` (`SRC-003` L568) stay standalone cross-form exports vs. `FormField` children, and formalize `TextField` delegation atop `FormField` + `Input`. | `M2221-FND-004` (`MEDIUM`) |
| **`Q-M22-038`** | `CAT-015` vs `CAT-030` | `CAND-071` `NavBar`, `CAND-072` `NavRail`, `CAND-131` `AppShell` | Clarify composition vs. slot overlap between standalone `NavBar`/`NavRail` (`CAT-015`) and `AppHeader`/`AppSidebar` (`CAT-030`). | `M2221-FND-004` (`MEDIUM`) |
| **`Q-M22-039`** | `CAT-025` vs `CAT-044` | `CAND-115` `ToastProvider` *(vs. `CAND-180` `EvraProvider`)* | Confirm `ToastProvider` retains primary ownership in `CAT-025` (while composed by `CAT-044` `EvraProvider`) or migrates to `CAT-044`. | `M2221-FND-004` (`MEDIUM`) |
| **`Q-M22-040`** | `CAT-003`, `038`, `049` | `CAND-021` `SplitButton`, `CAND-161` `Kbd`, `CAND-201` `ErrorBoundary` | Confirm `SplitButton` (`HEADLESS_AND_STYLED` vs. pure `Button` + `Menu` wrapper), `Kbd` (`WEB_ONLY` vs. Native decorative keycap), and `ErrorBoundary` `ADR-003` tier justification (`HEADLESS_AND_STYLED` lifecycle primitive without inline styling). | `M2221-FND-004` (`MEDIUM`) |

*(Note on `Compound Subcomponents & Helpers`: Audited all 8 domain Sec. 3 tables — tightly bound sub-parts like `DialogTitle`, `TabList`, `CardHeader`, `TableRow`, `AccordionItem`, `ReorderControls`, `QueryRuleRow`, `TourStep`, plus `useControllableState`, `clamp`, `getRootThemeProps`, and token sets remain cleanly excluded from standalone `CAND-NNN` scope.)*
