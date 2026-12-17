# Phase 03 M2.2.3.3 — Final Alias & Pre-v1 Retirement Mapping

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-321` |
| **Title** | Phase 03 M2.2.3.3 — Final Alias & Pre-v1 Retirement Mapping |
| **Version** | `1.0.0` |
| **Status** | `IN_REVIEW` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Component API Architect |
| **Reviewer** | `Ezhil` *(Maintainer — `APPROVED — ALL REMAINING PHASE 03 MILESTONES`, `2026-12-17`)* |
| **Approval Status** | `DECISIONS_CAPTURED_AWAITING_M2234_VERIFICATION` |
| **Source References** | `EVRA-DOC-263`, `EVRA-DOC-278`, `EVRA-DOC-315` |
| **Related Documents** | [13-M2-2-3-3-FINAL-OWNERSHIP-MATRIX.md](./13-M2-2-3-3-FINAL-OWNERSHIP-MATRIX.md) |
| **Scope** | All `26` `MERGE_AS_ALIAS` + `10` `RETIRED_PRE_V1_ALIAS` (`36` records) with strict `1:1` canonical owners (`0` canonical IDs issued). |
| **Purpose** | Provide authoritative pre-allocation alias and retirement lookup. |

## Change History

| Version | Date | Author | Summary of Change | Approval Status |
|---|---|---|---|---|
| `1.0.0` | `2026-12-17` | Component API Architect | Captured Maintainer-authorized M2.2.3.3 decisions & reconciled `207` candidates atop `eb0f3a9` (`0` canonical IDs allocated). | `IN_REVIEW` |

---

## 1. Merged Variant & Convenience Aliases (`26` Records)

| Cand ID | Name | Outcome & Canonical Survivor (`1:1`) | API Absorption Contract | Decision Ref | Status |
|---|---|---|---|---|---|
| `CAND-003` | `HStack` | `MERGE_AS_ALIAS` -> **`CAND-002` `Stack`** | Zero-ID `<HStack>` JSX export (`direction='row'`) | `DEC-M223-Q01` | `DECIDED` |
| `CAND-004` | `VStack` | `MERGE_AS_ALIAS` -> **`CAND-002` `Stack`** | Zero-ID `<VStack>` JSX export (`direction='column'`) | `DEC-M223-Q01` | `DECIDED` |
| `CAND-006` | `Center` | `MERGE_AS_ALIAS` -> **`CAND-005` `Flex`** | `align='center' justify='center'` preset (`1:1` target) | `DEC-M223-Q02` | `DECIDED` |
| `CAND-010` | `Text` | `MERGE_AS_ALIAS` -> **`CAND-009` `Typography`** | Unified text alias/variant on `Typography` | `DEC-M223-Q03` | `DECIDED` |
| `CAND-012` | `Paragraph` | `MERGE_AS_ALIAS` -> **`CAND-009` `Typography`** | `variant='body'` prose variant on `Typography` | `DEC-M223-Q03` | `DECIDED` |
| `CAND-013` | `Caption` | `MERGE_AS_ALIAS` -> **`CAND-009` `Typography`** | `variant='caption'` variant on `Typography` | `DEC-M223-Q03` | `DECIDED` |
| `CAND-023` | `SvgIcon` | `MERGE_AS_ALIAS` -> **`CAND-022` `Icon`** | Generic `<svg>` `<path>`/`viewBox` prop mode (`ADR-002`) | `DEC-M223-Q04` | `DECIDED` |
| `CAND-026` | `LabeledDivider` | `MERGE_AS_ALIAS` -> **`CAND-024` `Divider`** | `children`/`labelPosition` slot on `Divider` | `DEC-M223-Q05` | `DECIDED` |
| `CAND-029` | `ElevationFrame` | `MERGE_AS_ALIAS` -> **`CAND-027` `Surface`** | `elevation` token prop on `Surface` | `DEC-M223-Q06` | `DECIDED` |
| `CAND-045` | `RangeSlider` | `MERGE_AS_ALIAS` -> **`CAND-044` `Slider`** | Discriminated `RangeSliderProps` TS overload on `Slider` | `DEC-M223-Q08` | `DECIDED` |
| `CAND-056` | `MultiSelect` | `MERGE_AS_ALIAS` -> **`CAND-052` `Select`** | `multiple` prop on `Select` (`1:1` target) | `DEC-M223-Q11` | `DECIDED` |
| `CAND-064` | `FileInput` | `MERGE_AS_ALIAS` -> **`CAND-062` `FileUpload`** | `variant='compact'` mode on `FileUpload` | `DEC-M223-Q12` | `DECIDED` |
| `CAND-067` | `OtpInput` | `MERGE_AS_ALIAS` -> **`CAND-066` `PinInput`** | `otp` / `autoComplete='one-time-code'` on `PinInput` | `DEC-M223-Q13` | `DECIDED` |
| `CAND-085` | `StatusDot` | `MERGE_AS_ALIAS` -> **`CAND-084` `Badge`** | `variant='dot'` mode on `Badge` | `DEC-M223-Q15` | `DECIDED` |
| `CAND-102` | `MediaFrame` | `MERGE_AS_ALIAS` -> **`CAND-099` `Image`** | `caption` `<figure>`/`<figcaption>` semantics on `Image` | `DEC-M223-Q17` | `DECIDED` |
| `CAND-112` | `Callout` | `MERGE_AS_ALIAS` -> **`CAND-110` `Alert`** | `live={false}` callout mode on `Alert` | `DEC-M223-Q18` | `DECIDED` |
| `CAND-119` | `ProgressBar` | `MERGE_AS_ALIAS` -> **`CAND-118` `Progress`** | `variant='linear'` mode on `Progress` | `DEC-M223-Q20` | `DECIDED` |
| `CAND-120` | `CircularProgress` | `MERGE_AS_ALIAS` -> **`CAND-118` `Progress`** | `variant='circular'` mode on `Progress` | `DEC-M223-Q20` | `DECIDED` |
| `CAND-127` | `HoverCard` | `MERGE_AS_ALIAS` -> **`CAND-126` `Popover`** | `trigger='hover'` + focus/Esc/RN tap fallback on `Popover` | `DEC-M223-Q21` | `DECIDED` |
| `CAND-133` | `SimpleGrid` | `MERGE_AS_ALIAS` -> **`CAND-132` `Grid`** | `minChildWidth` responsive grid prop on `Grid` | `DEC-M223-Q23` | `DECIDED` |
| `CAND-135` | `BentoGrid` | `MERGE_AS_ALIAS` -> **`CAND-132` `Grid`** | Asymmetric `Grid.Item` spans on `Grid` | `DEC-M223-Q23` | `DECIDED` |
| `CAND-137` | `ResizablePanelGroup` | `MERGE_AS_ALIAS` -> **`CAND-136` `SplitPane`** | Compound `SplitPane.Panel`/`Handle` API | `DEC-M223-Q24` | `DECIDED` |
| `CAND-151` | `RangeCalendar` | `MERGE_AS_ALIAS` -> **`CAND-150` `Calendar`** | `selectionMode='range'` mode on `Calendar` | `DEC-M223-Q27` | `DECIDED` |
| `CAND-176` | `Coachmark` | `MERGE_AS_ALIAS` -> **`CAND-175` `Tour`** | `steps={[singleStep]}` 1-step `Tour` (`1:1` target) | `DEC-M223-Q29` | `DECIDED` |
| `CAND-194` | `AccessibilityAnnouncer` | `MERGE_AS_ALIAS` -> **`CAND-193` `LiveRegion`** | `useAnnounce()` imperative bridge on `LiveRegion` | `DEC-M223-Q31` | `DECIDED` |
| `CAND-204` | `BreakpointHide` | `MERGE_AS_ALIAS` -> **`CAND-203` `BreakpointShow`** | `above`/`below` inverted range on `BreakpointShow` | `DEC-M223-Q34` | `DECIDED` |

---

## 2. Retired Pre-v1 Synonyms (`10` Records — Zero Runtime Shims)

| Cand ID | Retired Name | Pre-v1 Retirement & Canonical Target (`1:1`) | Decision / Collision Ref | Status |
|---|---|---|---|---|
| `CAND-025` | `Separator` | `RETIRED_PRE_V1_ALIAS` (`0` v1 shims) -> **`CAND-024` `Divider`** | DEC-M223-Q05 / `M22-FND-001` | `DECIDED` |
| `CAND-028` | `Paper` | `RETIRED_PRE_V1_ALIAS` (`0` v1 shims) -> **`CAND-027` `Surface`** | DEC-M223-Q06 / `M22-FND-002` | `DECIDED` |
| `CAND-032` | `FormControl` | `RETIRED_PRE_V1_ALIAS` (`0` v1 shims) -> **`CAND-031` `FormField`** | DEC-M223-Q07 / `M22-FND-003` | `DECIDED` |
| `CAND-080` | `DropdownMenu` | `RETIRED_PRE_V1_ALIAS` (`0` v1 shims) -> **`CAND-078` `Menu`** | DEC-M223-Q14 / `M22-FND-005` | `DECIDED` |
| `CAND-114` | `Snackbar` | `RETIRED_PRE_V1_ALIAS` (`0` v1 shims) -> **`CAND-113` `Toast`** | DEC-M223-Q19 / `M22-FND-006` | `DECIDED` |
| `CAND-130` | `StatusResult` | `RETIRED_PRE_V1_ALIAS` (`0` v1 shims) -> **`CAND-128` `EmptyState`** | DEC-M223-Q22 / `N/A` | `DECIDED` |
| `CAND-139` | `SideSheet` | `RETIRED_PRE_V1_ALIAS` (`0` v1 shims) -> **`CAND-138` `Drawer`** | DEC-M223-Q25 / `N/A` | `DECIDED` |
| `CAND-149` | `ResponsiveStack` | `RETIRED_PRE_V1_ALIAS` (`0` v1 shims) -> **`CAND-002` `Stack`** | DEC-M223-Q26 / `N/A` | `DECIDED` |
| `CAND-186` | `Backdrop` | `RETIRED_PRE_V1_ALIAS` (`0` v1 shims) -> **`CAND-185` `Overlay`** | DEC-M223-Q30 / `M22-FND-009` | `DECIDED` |
| `CAND-200` | `NoSsr` | `RETIRED_PRE_V1_ALIAS` (`0` v1 shims) -> **`CAND-199` `ClientOnly`** | DEC-M223-Q33 / `M22-FND-010` | `DECIDED` |
