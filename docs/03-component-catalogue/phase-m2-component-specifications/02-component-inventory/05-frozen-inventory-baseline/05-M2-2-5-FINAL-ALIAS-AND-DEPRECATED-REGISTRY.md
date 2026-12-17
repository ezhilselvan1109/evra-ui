# Phase 03 M2.2.5 — Final Alias & Pre-v1 Deprecated Name Registry

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-369` |
| **Title** | Phase 03 M2.2.5 — Final Alias & Pre-v1 Deprecated Name Registry |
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
| **Source References** | `EVRA-DOC-357` |
| **Related Documents** | [04-M2-2-5-FINAL-CANONICAL-COMPONENT-REGISTRY.md](./04-M2-2-5-FINAL-CANONICAL-COMPONENT-REGISTRY.md) |
| **Scope** | Frozen register of `26` aliases & `10` retired pre-v1 synonyms (`0` canonical IDs issued). |
| **Purpose** | Prevent alias collisions or duplicate exports. |

## Change History

| Version | Date | Author | Summary of Change | Approval Status |
|---|---|---|---|---|
| `1.0.0` | `2026-12-17` | Component API Architect | Established frozen v1.0.0 canonical component inventory baseline atop M2.2.4 SHA `3c1a7673fc0c2f6b4e92733adf2f178d52f9601e`. | `APPROVED` |

---

## 1. Frozen Merged Aliases (`26`)

| Source `CAND-ID` | Name | Status | Canonical Survivor | Decision Ref |
|---|---|---|---|---|
| `CAND-003` | `HStack` | `MERGE_AS_ALIAS` | **`EVRA-COMP-002`** (`Stack`) | `DEC-M223-Q01` |
| `CAND-004` | `VStack` | `MERGE_AS_ALIAS` | **`EVRA-COMP-002`** (`Stack`) | `DEC-M223-Q01` |
| `CAND-006` | `Center` | `MERGE_AS_ALIAS` | **`EVRA-COMP-003`** (`Flex`) | `DEC-M223-Q02` |
| `CAND-010` | `Text` | `MERGE_AS_ALIAS` | **`EVRA-COMP-006`** (`Typography`) | `DEC-M223-Q03` |
| `CAND-012` | `Paragraph` | `MERGE_AS_ALIAS` | **`EVRA-COMP-006`** (`Typography`) | `DEC-M223-Q03` |
| `CAND-013` | `Caption` | `MERGE_AS_ALIAS` | **`EVRA-COMP-006`** (`Typography`) | `DEC-M223-Q03` |
| `CAND-023` | `SvgIcon` | `MERGE_AS_ALIAS` | **`EVRA-COMP-016`** (`Icon`) | `DEC-M223-Q04` |
| `CAND-026` | `LabeledDivider` | `MERGE_AS_ALIAS` | **`EVRA-COMP-017`** (`Divider`) | `DEC-M223-Q05` |
| `CAND-029` | `ElevationFrame` | `MERGE_AS_ALIAS` | **`EVRA-COMP-018`** (`Surface`) | `DEC-M223-Q06` |
| `CAND-045` | `RangeSlider` | `MERGE_AS_ALIAS` | **`EVRA-COMP-032`** (`Slider`) | `DEC-M223-Q08` |
| `CAND-056` | `MultiSelect` | `MERGE_AS_ALIAS` | **`EVRA-COMP-039`** (`Select`) | `DEC-M223-Q11` |
| `CAND-064` | `FileInput` | `MERGE_AS_ALIAS` | **`EVRA-COMP-048`** (`FileUpload`) | `DEC-M223-Q12` |
| `CAND-067` | `OtpInput` | `MERGE_AS_ALIAS` | **`EVRA-COMP-050`** (`PinInput`) | `DEC-M223-Q13` |
| `CAND-085` | `StatusDot` | `MERGE_AS_ALIAS` | **`EVRA-COMP-066`** (`Badge`) | `DEC-M223-Q15` |
| `CAND-102` | `MediaFrame` | `MERGE_AS_ALIAS` | **`EVRA-COMP-079`** (`Image`) | `DEC-M223-Q17` |
| `CAND-112` | `Callout` | `MERGE_AS_ALIAS` | **`EVRA-COMP-088`** (`Alert`) | `DEC-M223-Q18` |
| `CAND-119` | `ProgressBar` | `MERGE_AS_ALIAS` | **`EVRA-COMP-093`** (`Progress`) | `DEC-M223-Q20` |
| `CAND-120` | `CircularProgress` | `MERGE_AS_ALIAS` | **`EVRA-COMP-093`** (`Progress`) | `DEC-M223-Q20` |
| `CAND-127` | `HoverCard` | `MERGE_AS_ALIAS` | **`EVRA-COMP-099`** (`Popover`) | `DEC-M223-Q21` |
| `CAND-133` | `SimpleGrid` | `MERGE_AS_ALIAS` | **`EVRA-COMP-103`** (`Grid`) | `DEC-M223-Q23` |
| `CAND-135` | `BentoGrid` | `MERGE_AS_ALIAS` | **`EVRA-COMP-103`** (`Grid`) | `DEC-M223-Q23` |
| `CAND-137` | `ResizablePanelGroup` | `MERGE_AS_ALIAS` | **`EVRA-COMP-105`** (`SplitPane`) | `DEC-M223-Q24` |
| `CAND-151` | `RangeCalendar` | `MERGE_AS_ALIAS` | **`EVRA-COMP-115`** (`Calendar`) | `DEC-M223-Q27` |
| `CAND-176` | `Coachmark` | `MERGE_AS_ALIAS` | **`EVRA-COMP-130`** (`Tour`) | `DEC-M223-Q29` |
| `CAND-194` | `AccessibilityAnnouncer` | `MERGE_AS_ALIAS` | **`EVRA-COMP-145`** (`LiveRegion`) | `DEC-M223-Q31` |
| `CAND-204` | `BreakpointHide` | `MERGE_AS_ALIAS` | **`EVRA-COMP-152`** (`BreakpointShow`) | `DEC-M223-Q34` |

---

## 2. Frozen Retired Pre-v1 Deprecated Names (`10` — Zero Runtime Shims)

| Source `CAND-ID` | Name | Status | Canonical Survivor | Decision Ref |
|---|---|---|---|---|
| `CAND-025` | `Separator` | `RETIRED_PRE_V1_ALIAS` (`0` v1 shims) | **`EVRA-COMP-017`** (`Divider`) | `DEC-M223-Q05` |
| `CAND-028` | `Paper` | `RETIRED_PRE_V1_ALIAS` (`0` v1 shims) | **`EVRA-COMP-018`** (`Surface`) | `DEC-M223-Q06` |
| `CAND-032` | `FormControl` | `RETIRED_PRE_V1_ALIAS` (`0` v1 shims) | **`EVRA-COMP-020`** (`FormField`) | `DEC-M223-Q07` |
| `CAND-080` | `DropdownMenu` | `RETIRED_PRE_V1_ALIAS` (`0` v1 shims) | **`EVRA-COMP-061`** (`Menu`) | `DEC-M223-Q14` |
| `CAND-114` | `Snackbar` | `RETIRED_PRE_V1_ALIAS` (`0` v1 shims) | **`EVRA-COMP-090`** (`Toast`) | `DEC-M223-Q19` |
| `CAND-130` | `StatusResult` | `RETIRED_PRE_V1_ALIAS` (`0` v1 shims) | **`EVRA-COMP-100`** (`EmptyState`) | `DEC-M223-Q22` |
| `CAND-139` | `SideSheet` | `RETIRED_PRE_V1_ALIAS` (`0` v1 shims) | **`EVRA-COMP-106`** (`Drawer`) | `DEC-M223-Q25` |
| `CAND-149` | `ResponsiveStack` | `RETIRED_PRE_V1_ALIAS` (`0` v1 shims) | **`EVRA-COMP-002`** (`Stack`) | `DEC-M223-Q26` |
| `CAND-186` | `Backdrop` | `RETIRED_PRE_V1_ALIAS` (`0` v1 shims) | **`EVRA-COMP-139`** (`Overlay`) | `DEC-M223-Q30` |
| `CAND-200` | `NoSsr` | `RETIRED_PRE_V1_ALIAS` (`0` v1 shims) | **`EVRA-COMP-149`** (`ClientOnly`) | `DEC-M223-Q33` |
