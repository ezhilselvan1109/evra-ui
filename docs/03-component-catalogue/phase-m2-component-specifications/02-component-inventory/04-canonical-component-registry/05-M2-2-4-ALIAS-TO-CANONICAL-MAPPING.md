# Phase 03 M2.2.4 — Alias & Retired Name to Canonical Mapping

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-357` |
| **Title** | Phase 03 M2.2.4 — Alias & Retired Name to Canonical Mapping |
| **Version** | `1.0.0` |
| **Status** | `APPROVED` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Approved Date** | `2026-12-17` |
| **Approved By** | `Ezhil` *(Maintainer — `DEC-P3-M2-016` `AUTHORIZE_M2_2_4`)* |
| **Owner** | Component API Architect |
| **Reviewer** | `Ezhil` *(Maintainer)* |
| **Approval Status** | `APPROVED` |
| **Source References** | `EVRA-DOC-321`, `EVRA-DOC-355` |
| **Related Documents** | [04-M2-2-4-CANONICAL-COMPONENT-REGISTRY.md](./04-M2-2-4-CANONICAL-COMPONENT-REGISTRY.md) |
| **Scope** | Maps all `26` `MERGED_INTO_CANONICAL` aliases and `10` `RETIRED_PRE_V1_ALIAS` synonyms cleanly onto canonical `EVRA-COMP-NNN` survivors (`0` IDs assigned to aliases). |
| **Purpose** | Eliminate orphan alias strings. |

## Change History

| Version | Date | Author | Summary of Change | Approval Status |
|---|---|---|---|---|
| `1.0.0` | `2026-12-17` | Component API Architect | Executed M2.2.4 canonical component ID allocation (`EVRA-COMP-001`–`EVRA-COMP-155`) atop approved baseline `d0d0914ec7943daf1a26cc1faffd7a33599d4230`. | `APPROVED` |

---

## 1. Alias & Pre-v1 Retirement Canonical Resolution (`36` / `36`)

| Source `CAND-ID` | Candidate Name | Disposition (`0` Own IDs) | Canonical Owner (`EVRA-COMP-NNN`) | Decision Ref |
|---|---|---|---|---|
| `CAND-003` | `HStack` | `MERGED_INTO_CANONICAL` | **`EVRA-COMP-002`** (`CAND-002` `Stack`) | `DEC-M223-Q01` |
| `CAND-004` | `VStack` | `MERGED_INTO_CANONICAL` | **`EVRA-COMP-002`** (`CAND-002` `Stack`) | `DEC-M223-Q01` |
| `CAND-006` | `Center` | `MERGED_INTO_CANONICAL` | **`EVRA-COMP-003`** (`CAND-005` `Flex`) | `DEC-M223-Q02` |
| `CAND-010` | `Text` | `MERGED_INTO_CANONICAL` | **`EVRA-COMP-006`** (`CAND-009` `Typography`) | `DEC-M223-Q03` |
| `CAND-012` | `Paragraph` | `MERGED_INTO_CANONICAL` | **`EVRA-COMP-006`** (`CAND-009` `Typography`) | `DEC-M223-Q03` |
| `CAND-013` | `Caption` | `MERGED_INTO_CANONICAL` | **`EVRA-COMP-006`** (`CAND-009` `Typography`) | `DEC-M223-Q03` |
| `CAND-023` | `SvgIcon` | `MERGED_INTO_CANONICAL` | **`EVRA-COMP-016`** (`CAND-022` `Icon`) | `DEC-M223-Q04` |
| `CAND-025` | `Separator` | `RETIRED_PRE_V1_ALIAS` | **`EVRA-COMP-017`** (`CAND-024` `Divider`) | `DEC-M223-Q05` |
| `CAND-026` | `LabeledDivider` | `MERGED_INTO_CANONICAL` | **`EVRA-COMP-017`** (`CAND-024` `Divider`) | `DEC-M223-Q05` |
| `CAND-028` | `Paper` | `RETIRED_PRE_V1_ALIAS` | **`EVRA-COMP-018`** (`CAND-027` `Surface`) | `DEC-M223-Q06` |
| `CAND-029` | `ElevationFrame` | `MERGED_INTO_CANONICAL` | **`EVRA-COMP-018`** (`CAND-027` `Surface`) | `DEC-M223-Q06` |
| `CAND-032` | `FormControl` | `RETIRED_PRE_V1_ALIAS` | **`EVRA-COMP-020`** (`CAND-031` `FormField`) | `DEC-M223-Q07` |
| `CAND-045` | `RangeSlider` | `MERGED_INTO_CANONICAL` | **`EVRA-COMP-032`** (`CAND-044` `Slider`) | `DEC-M223-Q08` |
| `CAND-056` | `MultiSelect` | `MERGED_INTO_CANONICAL` | **`EVRA-COMP-039`** (`CAND-052` `Select`) | `DEC-M223-Q11` |
| `CAND-064` | `FileInput` | `MERGED_INTO_CANONICAL` | **`EVRA-COMP-048`** (`CAND-062` `FileUpload`) | `DEC-M223-Q12` |
| `CAND-067` | `OtpInput` | `MERGED_INTO_CANONICAL` | **`EVRA-COMP-050`** (`CAND-066` `PinInput`) | `DEC-M223-Q13` |
| `CAND-080` | `DropdownMenu` | `RETIRED_PRE_V1_ALIAS` | **`EVRA-COMP-061`** (`CAND-078` `Menu`) | `DEC-M223-Q14` |
| `CAND-085` | `StatusDot` | `MERGED_INTO_CANONICAL` | **`EVRA-COMP-066`** (`CAND-084` `Badge`) | `DEC-M223-Q15` |
| `CAND-102` | `MediaFrame` | `MERGED_INTO_CANONICAL` | **`EVRA-COMP-079`** (`CAND-099` `Image`) | `DEC-M223-Q17` |
| `CAND-112` | `Callout` | `MERGED_INTO_CANONICAL` | **`EVRA-COMP-088`** (`CAND-110` `Alert`) | `DEC-M223-Q18` |
| `CAND-114` | `Snackbar` | `RETIRED_PRE_V1_ALIAS` | **`EVRA-COMP-090`** (`CAND-113` `Toast`) | `DEC-M223-Q19` |
| `CAND-119` | `ProgressBar` | `MERGED_INTO_CANONICAL` | **`EVRA-COMP-093`** (`CAND-118` `Progress`) | `DEC-M223-Q20` |
| `CAND-120` | `CircularProgress` | `MERGED_INTO_CANONICAL` | **`EVRA-COMP-093`** (`CAND-118` `Progress`) | `DEC-M223-Q20` |
| `CAND-127` | `HoverCard` | `MERGED_INTO_CANONICAL` | **`EVRA-COMP-099`** (`CAND-126` `Popover`) | `DEC-M223-Q21` |
| `CAND-130` | `StatusResult` | `RETIRED_PRE_V1_ALIAS` | **`EVRA-COMP-100`** (`CAND-128` `EmptyState`) | `DEC-M223-Q22` |
| `CAND-133` | `SimpleGrid` | `MERGED_INTO_CANONICAL` | **`EVRA-COMP-103`** (`CAND-132` `Grid`) | `DEC-M223-Q23` |
| `CAND-135` | `BentoGrid` | `MERGED_INTO_CANONICAL` | **`EVRA-COMP-103`** (`CAND-132` `Grid`) | `DEC-M223-Q23` |
| `CAND-137` | `ResizablePanelGroup` | `MERGED_INTO_CANONICAL` | **`EVRA-COMP-105`** (`CAND-136` `SplitPane`) | `DEC-M223-Q24` |
| `CAND-139` | `SideSheet` | `RETIRED_PRE_V1_ALIAS` | **`EVRA-COMP-106`** (`CAND-138` `Drawer`) | `DEC-M223-Q25` |
| `CAND-149` | `ResponsiveStack` | `RETIRED_PRE_V1_ALIAS` | **`EVRA-COMP-002`** (`CAND-002` `Stack`) | `DEC-M223-Q26` |
| `CAND-151` | `RangeCalendar` | `MERGED_INTO_CANONICAL` | **`EVRA-COMP-115`** (`CAND-150` `Calendar`) | `DEC-M223-Q27` |
| `CAND-176` | `Coachmark` | `MERGED_INTO_CANONICAL` | **`EVRA-COMP-130`** (`CAND-175` `Tour`) | `DEC-M223-Q29` |
| `CAND-186` | `Backdrop` | `RETIRED_PRE_V1_ALIAS` | **`EVRA-COMP-139`** (`CAND-185` `Overlay`) | `DEC-M223-Q30` |
| `CAND-194` | `AccessibilityAnnouncer` | `MERGED_INTO_CANONICAL` | **`EVRA-COMP-145`** (`CAND-193` `LiveRegion`) | `DEC-M223-Q31` |
| `CAND-200` | `NoSsr` | `RETIRED_PRE_V1_ALIAS` | **`EVRA-COMP-149`** (`CAND-199` `ClientOnly`) | `DEC-M223-Q33` |
| `CAND-204` | `BreakpointHide` | `MERGED_INTO_CANONICAL` | **`EVRA-COMP-152`** (`CAND-203` `BreakpointShow`) | `DEC-M223-Q34` |
