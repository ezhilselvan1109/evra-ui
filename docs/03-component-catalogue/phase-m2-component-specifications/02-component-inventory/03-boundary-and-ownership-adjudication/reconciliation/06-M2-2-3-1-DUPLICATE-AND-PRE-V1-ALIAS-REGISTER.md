# Phase 03 M2.2.3.1 — Duplicate & Pre-v1 Alias Resolution Register

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-278` |
| **Title** | Phase 03 M2.2.3.1 — Duplicate & Pre-v1 Alias Resolution Register |
| **Version** | `1.0.0` |
| **Status** | `IN_REVIEW` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Software Architect & Duplicate Boundary Auditor |
| **Reviewer** | Maintainer (`Ezhil` — Pending Independent Verification & Final Rulings) |
| **Purpose** | Reconcile all `10` pre-v1 retired alias entries (`DEPRECATE_ALIAS`), all `26` `1:1` variant/wrapper merges (`MERGE_AS_ALIAS`), and retained `KEEP_SEPARATE` exports (`M2231-FND-001`, `002`, `003`, `005`). |
| **Scope** | Eliminates all dual `/` merge targets; confirms `0` deprecated runtime aliases minted pre-v1; restores `CAND-207` `OutsidePressDetector` to `KEEP_SEPARATE`; allocates `0` canonical IDs. |
| **Related Documents** | [02-M2-2-3-1-SEVEN-FINDING-CLOSURE-MATRIX.md](./02-M2-2-3-1-SEVEN-FINDING-CLOSURE-MATRIX.md), [05-M2-2-3-1-RECONCILED-207-CANDIDATE-OWNERSHIP-MATRIX.md](./05-M2-2-3-1-RECONCILED-207-CANDIDATE-OWNERSHIP-MATRIX.md), [13-M2-2-3-1-MAINTAINER-RULING-REGISTER.md](./13-M2-2-3-1-MAINTAINER-RULING-REGISTER.md) |

---

## 1. Pre-v1 `DEPRECATE_ALIAS` Policy (`M2231-FND-005`)

Every `DEPRECATE_ALIAS` entry below identifies an **unimplemented v0 candidate** retired before canonical ID assignment (`M2.2.4`) and initial public package export (`v1.0.0`). **Zero deprecated runtime compatibility shims** will be minted in `@evra-ui/*` v1 (`0` SemVer removal schedule fabricated per `EVRA-ADR-011`).

| Retired Candidate (`10`) | Single Canonical Target (`1:1`) | Question / Finding | Technical Elimination Rationale | Decision Status |
|---|---|---|---|---|
| `CAND-025` `Separator` | `CAND-024` `Divider` (`CAT-005`) | `Q-M22-005` / `M22-FND-001` | `SRC-003` L650/L747 anchors `Divider` (`0` v1 alias needed). | `PENDING_MAINTAINER_DECISION` |
| `CAND-028` `Paper` | `CAND-027` `Surface` (`CAT-006`) | `Q-M22-006` / `M22-FND-002` | `EVRA-DOC-130` L85 anchors semantic `Surface`. | `PENDING_MAINTAINER_DECISION` |
| `CAND-032` `FormControl` | `CAND-031` `FormField` (`CAT-007`) | `Q-M22-007` / `M22-FND-003` | Dual context providers fracture ARIA linkage. | `PENDING_MAINTAINER_DECISION` |
| `CAND-080` `DropdownMenu` | `CAND-078` `Menu` (`CAT-017`) | `Q-M22-014` / `M22-FND-005` | `SRC-003` L679 (`EVRA-DOC-130` L75) anchors `Menu`. | `PENDING_MAINTAINER_DECISION` |
| `CAND-114` `Snackbar` | `CAND-113` `Toast` (`CAT-025`) | `Q-M22-019` / `M22-FND-006` | Single notification queue prevents root `aria-live` races. | `PENDING_MAINTAINER_DECISION` |
| `CAND-130` `StatusResult` | `CAND-128` `EmptyState` (`CAT-029`) | `Q-M22-022` | `EmptyState` (`tone`) + `ErrorFallback` cover matrix cleanly. | `PENDING_MAINTAINER_DECISION` |
| `CAND-139` `SideSheet` | `CAND-138` `Drawer` (`CAT-033`) | `Q-M22-025` | `Drawer placement='left' \| 'right'` supersedes synonym. | `PENDING_MAINTAINER_DECISION` |
| `CAND-149` `ResponsiveStack` | `CAND-002` `Stack` (`CAT-001`) | `Q-M22-026` | Responsive `direction` props belong natively on `Stack`. | `PENDING_MAINTAINER_DECISION` |
| `CAND-186` `Backdrop` | `CAND-185` `Overlay` (`CAT-045`) | `Q-M22-030` / `M22-FND-009` | `SRC-003` L572 (`EVRA-DOC-130` L59) anchors `Overlay`. | `PENDING_MAINTAINER_DECISION` |
| `CAND-200` `NoSsr` | `CAND-199` `ClientOnly` (`CAT-049`) | `Q-M22-033` / `M22-FND-010` | `EVRA-DOC-151` L28 anchors `ClientOnly`. | `PENDING_MAINTAINER_DECISION` |

---

## 2. Reconciled Deterministic `1:1` Variant & Wrapper Merges (`MERGE_AS_ALIAS` — `26` Records)

| Merged Candidate (`26`) | Single Canonical Target (`1:1`) | API / TS / Package Resolution Note | Question Ref |
|---|---|---|---|
| `CAND-003` `HStack` | `CAND-002` `Stack` | Convenience zero-ID JSX export (`direction='row'`, `M2231-FND-003`) | `Q-M22-001` |
| `CAND-004` `VStack` | `CAND-002` `Stack` | Convenience zero-ID JSX export (`direction='column'`, `M2231-FND-003`) | `Q-M22-001` |
| `CAND-006` `Center` | `CAND-005` `Flex` | Alignment props (`M2231-FND-002` removes `Box` ambiguity) | `Q-M22-002` |
| `CAND-010` `Text` | `CAND-009` `Typography` | `Typography` primary (`as`, `variant`) | `Q-M22-003` |
| `CAND-012` `Paragraph` | `CAND-009` `Typography` | `variant='body'` | `Q-M22-003` |
| `CAND-013` `Caption` | `CAND-009` `Typography` | `variant='caption'` | `Q-M22-003` |
| `CAND-023` `SvgIcon` | `CAND-022` `Icon` | `@evra-ui/react`+`native` inline `<path>` primitive; `@evra-ui/icons` catalog decoupled (`M2231-FND-003`) | `Q-M22-004` |
| `CAND-026` `LabeledDivider` | `CAND-024` `Divider` | `children` / `labelPosition` slot | `Q-M22-005` |
| `CAND-029` `ElevationFrame` | `CAND-027` `Surface` | `elevation` token prop | `Q-M22-006` |
| `CAND-045` `RangeSlider` | `CAND-044` `Slider` | Strict discriminated TS overloads (`M2231-FND-003`, `NFR-025`) | `Q-M22-008` |
| `CAND-056` `MultiSelect` | `CAND-052` `Select` | `Select multiple` prop (`M2231-FND-002` removes `Combobox` ambiguity) | `Q-M22-011` |
| `CAND-064` `FileInput` | `CAND-062` `FileUpload` | `variant='compact'` mode | `Q-M22-012` |
| `CAND-067` `OtpInput` | `CAND-066` `PinInput` | `otp` / `autoComplete='one-time-code'` prop | `Q-M22-013` |
| `CAND-085` `StatusDot` | `CAND-084` `Badge` | `variant='dot'` mode | `Q-M22-015` |
| `CAND-102` `MediaFrame` | `CAND-099` `Image` | `<figure>` / `caption` slot on `Image` (`M2231-FND-002`) | `Q-M22-017` |
| `CAND-112` `Callout` | `CAND-110` `Alert` | `variant` + `live={false}` option | `Q-M22-018` |
| `CAND-119` `ProgressBar` | `CAND-118` `Progress` | `variant='linear'` | `Q-M22-020` |
| `CAND-120` `CircularProgress` | `CAND-118` `Progress` | `variant='circular'` | `Q-M22-020` |
| `CAND-127` `HoverCard` | `CAND-126` `Popover` | `trigger='hover'` + `WCAG 2.2` Esc + RN tap fallback | `Q-M22-021` |
| `CAND-133` `SimpleGrid` | `CAND-132` `Grid` | `minChildWidth` prop | `Q-M22-023` |
| `CAND-135` `BentoGrid` | `CAND-132` `Grid` | `Grid.Item` span composition pattern | `Q-M22-023` |
| `CAND-137` `ResizablePanelGroup` | `CAND-136` `SplitPane` | Compound `SplitPane.Panel` / `Handle` pattern (`Q-021`) | `Q-M22-024` |
| `CAND-151` `RangeCalendar` | `CAND-150` `Calendar` | `selectionMode='single' \| 'range'` | `Q-M22-027` |
| `CAND-176` `Coachmark` | `CAND-175` `Tour` | Single-step `Tour` (`steps={[step]}`, `M2231-FND-002`) | `Q-M22-029` |
| `CAND-194` `AccessibilityAnnouncer` | `CAND-193` `LiveRegion` | Shared `<LiveRegion>` + `useAnnounce()` (`A11Y-020`) | `Q-M22-031` |
| `CAND-204` `BreakpointHide` | `CAND-203` `BreakpointShow` | `above` / `below` responsive props | `Q-M22-034` |

---

## 3. Reconciled Retained Exports (`KEEP_SEPARATE` — Includes `CAND-207`)

Includes `CAND-207` `OutsidePressDetector` (`Q-M22-035` / `M22-FND-011` reconciled via `M2231-FND-001`), alongside `CAND-053` `Option` *(Maintainer clarification)*, `CAND-054`/`055`, `CAND-086`/`087`, `CAND-033`–`035`, `CAND-038`, `CAND-071`/`072`, `CAND-115`, `CAND-161` `Kbd` *(Maintainer clarification)*, and `CAND-021` `SplitButton`.
