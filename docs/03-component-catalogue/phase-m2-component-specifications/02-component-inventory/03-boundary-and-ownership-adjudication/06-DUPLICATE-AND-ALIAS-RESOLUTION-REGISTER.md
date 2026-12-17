# Phase 03 M2.2.3 — Duplicate & Alias Resolution Register

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-263` |
| **Title** | Phase 03 M2.2.3 — Duplicate & Alias Resolution Register |
| **Version** | `1.0.0` |
| **Status** | `IN_REVIEW` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Software Architect & Duplicate Boundary Auditor |
| **Reviewer** | Maintainer (`Ezhil` — Pending Independent Review & M2.2.3 Rulings) |
| **Purpose** | Consolidate every synonym duplicate, variant overlap, and convenience wrapper analyzed across `Q-M22-001`–`044` and `M22-FND-001`–`011`, clearly mapping canonical surviving exports vs. proposed alias deprecations or merges (`PENDING_MAINTAINER_DECISION`). |
| **Scope** | Covers all `37` candidate records (`11` `DEPRECATE_ALIAS` + `26` `MERGE_AS_ALIAS`) plus retained `KEEP_SEPARATE` collision pairs; performs `0` unilateral deletions or ID allocations. |
| **Related Documents** | [03-QUESTION-ADJUDICATION-MATRIX.md](./03-QUESTION-ADJUDICATION-MATRIX.md), [04-COLLISION-FINDING-ADJUDICATION.md](./04-COLLISION-FINDING-ADJUDICATION.md), [13-UNRESOLVED-DECISIONS-AND-MAINTAINER-RULING-REGISTER.md](./13-UNRESOLVED-DECISIONS-AND-MAINTAINER-RULING-REGISTER.md) |

---

## 1. Proposed Synonym Deprecations (`DEPRECATE_ALIAS` — `11` Records Pending)

| Retired Candidate | Canonical Target (`EVRA-DOC-130` / `151` Anchor) | Question / Finding | Technical Elimination Rationale | Decision Status |
|---|---|---|---|---|
| `CAND-025` `Separator` | `CAND-024` `Divider` (`CAT-005`) | `Q-M22-005` / `M22-FND-001` | Verbatim `SRC-003` L650/L747 & `EVRA-DOC-130` L71 standardize `Divider`. | `PENDING_MAINTAINER_DECISION` |
| `CAND-028` `Paper` | `CAND-027` `Surface` (`CAT-006`) | `Q-M22-006` / `M22-FND-002` | `EVRA-DOC-130` L85 locks EVRA semantic `Surface` over Material `Paper`. | `PENDING_MAINTAINER_DECISION` |
| `CAND-032` `FormControl` | `CAND-031` `FormField` (`CAT-007`) | `Q-M22-007` / `M22-FND-003` | Dual context wrappers fragment field `useId()` / `aria-describedby` Context. | `PENDING_MAINTAINER_DECISION` |
| `CAND-080` `DropdownMenu` | `CAND-078` `Menu` (`CAT-017`) | `Q-M22-014` / `M22-FND-005` | `SRC-003` L679 (`EVRA-DOC-130` L75) anchors `Menu` alongside `ContextMenu`. | `PENDING_MAINTAINER_DECISION` |
| `CAND-114` `Snackbar` | `CAND-113` `Toast` (`CAT-025`) | `Q-M22-019` / `M22-FND-006` | Single queue/live-region coordinator avoids root `aria-live` races. | `PENDING_MAINTAINER_DECISION` |
| `CAND-130` `StatusResult` | `CAND-128` `EmptyState` (`CAT-029`) | `Q-M22-022` | `EmptyState` (`tone`) + `ErrorFallback` cover full placeholder matrix. | `PENDING_MAINTAINER_DECISION` |
| `CAND-139` `SideSheet` | `CAND-138` `Drawer` (`CAT-033`) | `Q-M22-025` | `SideSheet` duplicates `Drawer placement='left' \| 'right'`. | `PENDING_MAINTAINER_DECISION` |
| `CAND-149` `ResponsiveStack` | `CAND-002` `Stack` (`CAT-001`) | `Q-M22-026` | Responsive breakpoint tokens belong natively on `Stack` `direction`. | `PENDING_MAINTAINER_DECISION` |
| `CAND-186` `Backdrop` | `CAND-185` `Overlay` (`CAT-045`) | `Q-M22-030` / `M22-FND-009` | `SRC-003` L572 (`EVRA-DOC-130` L59) anchors canonical `Overlay`. | `PENDING_MAINTAINER_DECISION` |
| `CAND-200` `NoSsr` | `CAND-199` `ClientOnly` (`CAT-049`) | `Q-M22-033` / `M22-FND-010` | `EVRA-DOC-151` L28 anchors `ClientOnly` hydration guard. | `PENDING_MAINTAINER_DECISION` |
| `CAND-207` `OutsidePressDetector` | `CAND-190` `DismissableLayer` (`CAT-046`) + hook | `Q-M22-035` / `M22-FND-011` | Eliminates conflicting document pointer-outside listeners (`useOutsidePress` hook). | `PENDING_MAINTAINER_DECISION` |

---

## 2. Proposed Variant & Convenience Merges (`MERGE_AS_ALIAS` — `26` Records Pending)

| Merged Candidate | Folded Target & API Absorption Mechanism | Question Ref | Decision Status |
|---|---|---|---|
| `CAND-003` `HStack`, `CAND-004` `VStack` | `CAND-002` `Stack` (`direction='row' \| 'column'` prop or thin alias) | `Q-M22-001` | `PENDING_MAINTAINER_DECISION` |
| `CAND-006` `Center` | `CAND-001` `Box` / `CAND-005` `Flex` alignment props | `Q-M22-002` | `PENDING_MAINTAINER_DECISION` |
| `CAND-010` `Text`, `CAND-012` `Paragraph`, `CAND-013` `Caption` | `CAND-009` `Typography` (`variant='body' \| 'caption'`; optional `Text` alias) | `Q-M22-003` | `PENDING_MAINTAINER_DECISION` |
| `CAND-023` `SvgIcon` | `CAND-022` `Icon` (accepting inline `<path>`/`viewBox`) | `Q-M22-004` | `PENDING_MAINTAINER_DECISION` |
| `CAND-026` `LabeledDivider` | `CAND-024` `Divider` (`children` / `labelPosition` slot) | `Q-M22-005` | `PENDING_MAINTAINER_DECISION` |
| `CAND-029` `ElevationFrame` | `CAND-027` `Surface` (`elevation` token prop) | `Q-M22-006` | `PENDING_MAINTAINER_DECISION` |
| `CAND-045` `RangeSlider` | `CAND-044` `Slider` (`value?: number \| [number, number]`) | `Q-M22-008` | `PENDING_MAINTAINER_DECISION` |
| `CAND-056` `MultiSelect` | `CAND-052` `Select` / `CAND-055` `Combobox` (`multiple` prop) | `Q-M22-011` | `PENDING_MAINTAINER_DECISION` |
| `CAND-064` `FileInput` | `CAND-062` `FileUpload` (`variant='compact'`) | `Q-M22-012` | `PENDING_MAINTAINER_DECISION` |
| `CAND-067` `OtpInput` | `CAND-066` `PinInput` (`otp` / `autoComplete='one-time-code'`) | `Q-M22-013` | `PENDING_MAINTAINER_DECISION` |
| `CAND-085` `StatusDot` | `CAND-084` `Badge` (`variant='dot'`) | `Q-M22-015` | `PENDING_MAINTAINER_DECISION` |
| `CAND-102` `MediaFrame` | `CAND-099` `Image` + `CAND-008` `AspectRatio` (`caption` pattern) | `Q-M22-017` | `PENDING_MAINTAINER_DECISION` |
| `CAND-112` `Callout` | `CAND-110` `Alert` (`variant`, optional `live={false}`) | `Q-M22-018` | `PENDING_MAINTAINER_DECISION` |
| `CAND-119` `ProgressBar`, `CAND-120` `CircularProgress` | `CAND-118` `Progress` (`variant='linear' \| 'circular'`) | `Q-M22-020` | `PENDING_MAINTAINER_DECISION` |
| `CAND-127` `HoverCard` | `CAND-126` `Popover` (`trigger='hover'` + Esc/touch fallback) | `Q-M22-021` | `PENDING_MAINTAINER_DECISION` |
| `CAND-133` `SimpleGrid`, `CAND-135` `BentoGrid` | `CAND-132` `Grid` (`minChildWidth` + span pattern) | `Q-M22-023` | `PENDING_MAINTAINER_DECISION` |
| `CAND-137` `ResizablePanelGroup` | `CAND-136` `SplitPane` compound API (`Panel`, `Handle`) | `Q-M22-024` | `PENDING_MAINTAINER_DECISION` |
| `CAND-151` `RangeCalendar` | `CAND-150` `Calendar` (`selectionMode='single' \| 'range'`) | `Q-M22-027` | `PENDING_MAINTAINER_DECISION` |
| `CAND-176` `Coachmark` | `CAND-175` `Tour` (1-step `Tour`) / `CAND-126` `Popover` | `Q-M22-029` | `PENDING_MAINTAINER_DECISION` |
| `CAND-194` `AccessibilityAnnouncer` | `CAND-193` `LiveRegion` + imperative `useAnnounce()` helper | `Q-M22-031` | `PENDING_MAINTAINER_DECISION` |
| `CAND-204` `BreakpointHide` | `CAND-203` `BreakpointShow` (`above` / `below` visibility props) | `Q-M22-034` | `PENDING_MAINTAINER_DECISION` |

---

## 3. Retained Distinct Exports Within Questioned Pairs (`KEEP_SEPARATE`)

`CAND-053` `Option` (`Q-M22-009`), `CAND-054`/`055` `Autocomplete` + `Combobox` (`Q-M22-010`), `CAND-086`/`087` `Tag` + `Chip` (`Q-M22-016`), `CAND-033`–`035` `FormLabel`/`FormHelperText`/`FormErrorMessage` (`Q-M22-038`), `CAND-038` `TextField` (`Q-M22-039`), `CAND-071`/`072` `NavBar`/`NavRail` (`Q-M22-040`), `CAND-115` `ToastProvider` (`Q-M22-041`), `CAND-161` `Kbd` (`Q-M22-042`), and `CAND-021` `SplitButton` (`Q-M22-043`) remain recommended `KEEP_SEPARATE` standalone exports (`PENDING_MAINTAINER_DECISION`).
