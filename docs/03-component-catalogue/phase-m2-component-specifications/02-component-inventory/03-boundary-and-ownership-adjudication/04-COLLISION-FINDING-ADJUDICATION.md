# Phase 03 M2.2.3 — Collision Finding Adjudication (`M22-FND-001`–`M22-FND-011`)

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-261` |
| **Title** | Phase 03 M2.2.3 — Collision Finding Adjudication (`M22-FND-001`–`M22-FND-011`) |
| **Version** | `1.0.0` |
| **Status** | `IN_REVIEW` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Software Architect & Duplicate Boundary Lead |
| **Reviewer** | Maintainer (`Ezhil` — Pending Independent Review & Final M2.2.3 Rulings) |
| **Purpose** | Provide full 12-attribute collision adjudication records across all `11` M2.2.2 findings (`M22-FND-001`–`011`) using the controlled disposition vocabulary (`KEEP_SEPARATE`, `MERGE_AS_ALIAS`, `COMPOUND_SUBCOMPONENT`, `DEPRECATE_ALIAS`). |
| **Scope** | All `11` collision clusters in `EVRA-DOC-217` Sec. `2`; maintains `PENDING_MAINTAINER_DECISION` and `0` canonical ID allocations. |
| **Related Documents** | [13-UNRESOLVED-QUESTIONS-AND-OWNERSHIP-REGISTER.md](../02-candidate-identification/13-UNRESOLVED-QUESTIONS-AND-OWNERSHIP-REGISTER.md), [03-QUESTION-ADJUDICATION-MATRIX.md](./03-QUESTION-ADJUDICATION-MATRIX.md), [06-DUPLICATE-AND-ALIAS-RESOLUTION-REGISTER.md](./06-DUPLICATE-AND-ALIAS-RESOLUTION-REGISTER.md) |

---

## 1. Collision Summary Table (`M22-FND-001`–`M22-FND-011`)

| Finding ID | Severity | Blocking `M2.2.4`? | Linked Question | Affected Candidates | Recommended Controlled Outcome *(Pending)* | Final Status |
|---|---|---|---|---|---|---|

| `M22-FND-001` | `MEDIUM` | `Yes` | `Q-M22-005` | `CAND-024`, `CAND-025`, `CAND-026` (`UNASSIGNED`) | `DEPRECATE_ALIAS` (`Separator`) + `MERGE_AS_ALIAS` (`LabeledDivider` -> `Divider`) | **`PENDING_MAINTAINER_DECISION`** |
| `M22-FND-002` | `MEDIUM` | `Yes` | `Q-M22-006` | `CAND-027`, `CAND-028`, `CAND-029` (`UNASSIGNED`) | `DEPRECATE_ALIAS` (`Paper`) + `MERGE_AS_ALIAS` (`ElevationFrame` -> `Surface`) | **`PENDING_MAINTAINER_DECISION`** |
| `M22-FND-003` | `MEDIUM` | `Yes` | `Q-M22-007` | `CAND-031`, `CAND-032` (`UNASSIGNED`) | `DEPRECATE_ALIAS` (`FormControl` -> `FormField`) | **`PENDING_MAINTAINER_DECISION`** |
| `M22-FND-004` | `LOW` | `No (NON_BLOCKING)` | `Q-M22-013` | `CAND-066`, `CAND-067` (`UNASSIGNED`) | `MERGE_AS_ALIAS` (`OtpInput` -> `PinInput` `otp`/`autoComplete` prop) | **`PENDING_MAINTAINER_DECISION`** |
| `M22-FND-005` | `MEDIUM` | `Yes` | `Q-M22-014` | `CAND-078`, `CAND-080` (`UNASSIGNED`) | `DEPRECATE_ALIAS` (`DropdownMenu` -> `Menu`) | **`PENDING_MAINTAINER_DECISION`** |
| `M22-FND-006` | `MEDIUM` | `Yes` | `Q-M22-019` | `CAND-113`, `CAND-114` (`UNASSIGNED`) | `DEPRECATE_ALIAS` (`Snackbar` -> `Toast` `placement`) | **`PENDING_MAINTAINER_DECISION`** |
| `M22-FND-007` | `MEDIUM` | `Yes` | `Q-M22-020` | `CAND-118`, `CAND-119`, `CAND-120` (`UNASSIGNED`) | `MERGE_AS_ALIAS` (`ProgressBar`, `CircularProgress` -> `Progress` variants) | **`PENDING_MAINTAINER_DECISION`** |
| `M22-FND-008` | `MEDIUM` | `Yes` | `Q-M22-024` | `CAND-136`, `CAND-137` (`UNASSIGNED`) | `MERGE_AS_ALIAS` (`ResizablePanelGroup` compound pattern under canonical `SplitPane`) | **`PENDING_MAINTAINER_DECISION`** |
| `M22-FND-009` | `MEDIUM` | `Yes` | `Q-M22-030` | `CAND-185`, `CAND-186` (`UNASSIGNED`) | `DEPRECATE_ALIAS` (`Backdrop` -> `Overlay`) | **`PENDING_MAINTAINER_DECISION`** |
| `M22-FND-010` | `LOW` | `No (NON_BLOCKING)` | `Q-M22-033` | `CAND-199`, `CAND-200` (`UNASSIGNED`) | `DEPRECATE_ALIAS` (`NoSsr` -> `ClientOnly`) | **`PENDING_MAINTAINER_DECISION`** |
| `M22-FND-011` | `MEDIUM` | `Yes` | `Q-M22-035` | `CAND-207`, `CAND-190` (`UNASSIGNED`) | `MERGE_AS_ALIAS` (consolidate onto `CAT-046` `DismissableLayer` + `useOutsidePress` hook) | **`PENDING_MAINTAINER_DECISION`** |

---

## 2. Detailed 12-Attribute Collision Adjudications

### `M22-FND-001` — Synonym duplication across `Divider` (`SRC-003`), `Separator`, & `LabeledDivider`

| Field # | Attribute | Recorded Analysis |
|---:|---|---|
| 1 | **Collision Description** | Synonym duplication across `Divider` (`SRC-003`), `Separator`, & `LabeledDivider` |
| 2 | **Affected Candidates** | `CAND-024`, `CAND-025`, `CAND-026` (`UNASSIGNED`) |
| 3 | **Source Evidence** | `EVRA-DOC-122` Sec. 2.5, `EVRA-DOC-130` L71 |
| 4 | **Overlap Classification** | True duplicate (`Separator`) + foldable variant (`LabeledDivider`) |
| 5 | **Recommended Canonical Outcome** | `DEPRECATE_ALIAS` (`Separator`) + `MERGE_AS_ALIAS` (`LabeledDivider` -> `Divider`) |
| 6 | **Ownership Decision** | Single canonical owner: `CAT-005` `Foundation` (`CAND-024` `Divider`) *(Pending Maintainer confirmation)* |
| 7 | **Public API Implications** | Single `<Divider orientation children />` export |
| 8 | **Accessibility Implications** | Consistent `aria-orientation` & semantic `<hr>`/`separator` |
| 9 | **Web / Native Differences** | Web `<hr>`/flexbox vs. RN hairline `View` + `<Text>` |
| 10 | **Migration & Compatibility Implications** | Replaces synonymous `Separator` before first public API (`0` breaking migrations yet) |
| 11 | **Required Maintainer Ruling** | Approve `DEPRECATE_ALIAS`/`MERGE_AS_ALIAS` or `KEEP_SEPARATE` (linked `Q-M22-005`) |
| 12 | **Final Disposition & Evidence** | **`PENDING_MAINTAINER_DECISION`** (`0` IDs allocated; source evidence preserved in `EVRA-DOC-217` Sec. `2`) |

### `M22-FND-002` — Elevation container duplication (`Surface` vs. `Paper` vs. `ElevationFrame`)

| Field # | Attribute | Recorded Analysis |
|---:|---|---|
| 1 | **Collision Description** | Elevation container duplication (`Surface` vs. `Paper` vs. `ElevationFrame`) |
| 2 | **Affected Candidates** | `CAND-027`, `CAND-028`, `CAND-029` (`UNASSIGNED`) |
| 3 | **Source Evidence** | `EVRA-DOC-122` Sec. 2.6, `EVRA-DOC-130` L85 |
| 4 | **Overlap Classification** | True synonym duplicate (`Paper`) + redundant elevation wrapper (`ElevationFrame`) |
| 5 | **Recommended Canonical Outcome** | `DEPRECATE_ALIAS` (`Paper`) + `MERGE_AS_ALIAS` (`ElevationFrame` -> `Surface`) |
| 6 | **Ownership Decision** | Single canonical owner: `CAT-006` `Foundation` (`CAND-027` `Surface`) *(Pending Maintainer confirmation)* |
| 7 | **Public API Implications** | Single `<Surface elevation tone radius />` primitive |
| 8 | **Accessibility Implications** | Neutral container; consumer controls semantic landmark if needed |
| 9 | **Web / Native Differences** | Web CSS elevation shadows vs. RN Android `elevation` + iOS `shadow*` |
| 10 | **Migration & Compatibility Implications** | Avoids Material `Paper` legacy naming before v1 release |
| 11 | **Required Maintainer Ruling** | Approve `Surface` consolidation or retain Material `Paper` (linked `Q-M22-006`) |
| 12 | **Final Disposition & Evidence** | **`PENDING_MAINTAINER_DECISION`** (`0` IDs allocated; source evidence preserved in `EVRA-DOC-217` Sec. `2`) |

### `M22-FND-003` — Duplicate field Context providers (`FormField` vs. `FormControl`)

| Field # | Attribute | Recorded Analysis |
|---:|---|---|
| 1 | **Collision Description** | Duplicate field Context providers (`FormField` vs. `FormControl`) |
| 2 | **Affected Candidates** | `CAND-031`, `CAND-032` (`UNASSIGNED`) |
| 3 | **Source Evidence** | `EVRA-DOC-123` Sec. 2.1 |
| 4 | **Overlap Classification** | True functional duplicate Context provider |
| 5 | **Recommended Canonical Outcome** | `DEPRECATE_ALIAS` (`FormControl` -> `FormField`) |
| 6 | **Ownership Decision** | Single canonical owner: `CAT-007` `Forms` (`CAND-031` `FormField`) *(Pending Maintainer confirmation)* |
| 7 | **Public API Implications** | One `<FormField>` root wrapping `<FormLabel>`, control, `<FormHelperText>`, `<FormErrorMessage>` |
| 8 | **Accessibility Implications** | Prevents split Context IDs breaking `aria-labelledby`/`aria-describedby`/`aria-invalid` |
| 9 | **Web / Native Differences** | Shared Context + Web `useId()`; RN `nativeID` label wiring |
| 10 | **Migration & Compatibility Implications** | Single clean context pre-v1 (`0` consumer breakage) |
| 11 | **Required Maintainer Ruling** | Approve `FormField` canonicalization or retain `FormControl` (linked `Q-M22-007`) |
| 12 | **Final Disposition & Evidence** | **`PENDING_MAINTAINER_DECISION`** (`0` IDs allocated; source evidence preserved in `EVRA-DOC-217` Sec. `2`) |

### `M22-FND-004` — Segmented token input duplication (`PinInput` vs. `OtpInput`)

| Field # | Attribute | Recorded Analysis |
|---:|---|---|
| 1 | **Collision Description** | Segmented token input duplication (`PinInput` vs. `OtpInput`) |
| 2 | **Affected Candidates** | `CAND-066`, `CAND-067` (`UNASSIGNED`) |
| 3 | **Source Evidence** | `EVRA-DOC-123` Sec. 2.8 |
| 4 | **Overlap Classification** | True duplicate differing solely by `autocomplete` / SMS autofill default |
| 5 | **Recommended Canonical Outcome** | `MERGE_AS_ALIAS` (`OtpInput` -> `PinInput` `otp`/`autoComplete` prop) |
| 6 | **Ownership Decision** | Single canonical owner: `CAT-014` `Forms` (`CAND-066` `PinInput`) *(Pending Maintainer confirmation)* |
| 7 | **Public API Implications** | Single `<PinInput length otp mask />` |
| 8 | **Accessibility Implications** | Unified multi-cell digit focus, Backspace retreat, & `Digit X of N` SR labels |
| 9 | **Web / Native Differences** | Web `<input inputMode>` vs. RN `TextInput` `oneTimeCode` |
| 10 | **Migration & Compatibility Implications** | Low friction merge before specs begin |
| 11 | **Required Maintainer Ruling** | Approve `PinInput` merge or keep dual exports (linked `Q-M22-013`) |
| 12 | **Final Disposition & Evidence** | **`PENDING_MAINTAINER_DECISION`** (`0` IDs allocated; source evidence preserved in `EVRA-DOC-217` Sec. `2`) |

### `M22-FND-005` — Popup menu collision (`Menu` `SRC-003` vs. `DropdownMenu`)

| Field # | Attribute | Recorded Analysis |
|---:|---|---|
| 1 | **Collision Description** | Popup menu collision (`Menu` `SRC-003` vs. `DropdownMenu`) |
| 2 | **Affected Candidates** | `CAND-078`, `CAND-080` (`UNASSIGNED`) |
| 3 | **Source Evidence** | `EVRA-DOC-124` Sec. 2.3, `EVRA-DOC-130` L75 |
| 4 | **Overlap Classification** | True duplicate command popup trigger + list |
| 5 | **Recommended Canonical Outcome** | `DEPRECATE_ALIAS` (`DropdownMenu` -> `Menu`) |
| 6 | **Ownership Decision** | Single canonical owner: `CAT-017` `Navigation` (`CAND-078` `Menu`) *(Pending Maintainer confirmation)* |
| 7 | **Public API Implications** | Canonical `Menu` (`Menu.Trigger`, `Menu.Item`, etc.) distinct from `ContextMenu` |
| 8 | **Accessibility Implications** | Single APG `role='menu'` roving focus & Esc/outside-click model |
| 9 | **Web / Native Differences** | Web anchored floating menu vs. RN ActionSheet/modal menu |
| 10 | **Migration & Compatibility Implications** | Follows `SRC-003` `Menu` naming prior to v1 specs |
| 11 | **Required Maintainer Ruling** | Approve `Menu` canonicalization or keep `DropdownMenu` (linked `Q-M22-014`) |
| 12 | **Final Disposition & Evidence** | **`PENDING_MAINTAINER_DECISION`** (`0` IDs allocated; source evidence preserved in `EVRA-DOC-217` Sec. `2`) |

### `M22-FND-006` — Notification queue collision (`Toast` vs. `Snackbar`)

| Field # | Attribute | Recorded Analysis |
|---:|---|---|
| 1 | **Collision Description** | Notification queue collision (`Toast` vs. `Snackbar`) |
| 2 | **Affected Candidates** | `CAND-113`, `CAND-114` (`UNASSIGNED`) |
| 3 | **Source Evidence** | `EVRA-DOC-126` Sec. 2.2 |
| 4 | **Overlap Classification** | True duplicate transient notification & live-region manager |
| 5 | **Recommended Canonical Outcome** | `DEPRECATE_ALIAS` (`Snackbar` -> `Toast` `placement`) |
| 6 | **Ownership Decision** | Single canonical owner: `CAT-025` `Feedback` (`CAND-113` `Toast`) *(Pending Maintainer confirmation)* |
| 7 | **Public API Implications** | Single `<ToastProvider>` / `toast()` controller supporting bottom-center placement |
| 8 | **Accessibility Implications** | Prevents dual `aria-live` announcement interruptions (`A11Y-020`) |
| 9 | **Web / Native Differences** | Web floating portal queue vs. RN top/bottom overlay queue |
| 10 | **Migration & Compatibility Implications** | Eliminates Material/Web dual-naming confusion pre-v1 |
| 11 | **Required Maintainer Ruling** | Approve `Toast` unification or dual exports (linked `Q-M22-019`) |
| 12 | **Final Disposition & Evidence** | **`PENDING_MAINTAINER_DECISION`** (`0` IDs allocated; source evidence preserved in `EVRA-DOC-217` Sec. `2`) |

### `M22-FND-007` — Progress indicator split (`Progress` `SRC-003` vs. `ProgressBar` / `CircularProgress`)

| Field # | Attribute | Recorded Analysis |
|---:|---|---|
| 1 | **Collision Description** | Progress indicator split (`Progress` `SRC-003` vs. `ProgressBar` / `CircularProgress`) |
| 2 | **Affected Candidates** | `CAND-118`, `CAND-119`, `CAND-120` (`UNASSIGNED`) |
| 3 | **Source Evidence** | `EVRA-DOC-126` Sec. 2.3, `EVRA-DOC-130` L64 |
| 4 | **Overlap Classification** | Variant split duplicating `role='progressbar'` clamping & reduced-motion |
| 5 | **Recommended Canonical Outcome** | `MERGE_AS_ALIAS` (`ProgressBar`, `CircularProgress` -> `Progress` variants) |
| 6 | **Ownership Decision** | Single canonical owner: `CAT-026` `Feedback` (`CAND-118` `Progress`) *(Pending Maintainer confirmation)* |
| 7 | **Public API Implications** | Single `<Progress variant='linear'\|'circular' value min max />` |
| 8 | **Accessibility Implications** | Uniform `aria-valuenow`/`valuetext` clamping & indeterminate animation pause (`A11Y-019`) |
| 9 | **Web / Native Differences** | Web CSS bar / SVG ring vs. RN `Animated.View` / SVG ring |
| 10 | **Migration & Compatibility Implications** | Matches `SRC-003` `L575` cleanly pre-v1 |
| 11 | **Required Maintainer Ruling** | Approve `Progress` consolidation or separate exports (linked `Q-M22-020`) |
| 12 | **Final Disposition & Evidence** | **`PENDING_MAINTAINER_DECISION`** (`0` IDs allocated; source evidence preserved in `EVRA-DOC-217` Sec. `2`) |

### `M22-FND-008` — Competing splitter architectures (`SplitPane` vs. `ResizablePanelGroup`)

| Field # | Attribute | Recorded Analysis |
|---:|---|---|
| 1 | **Collision Description** | Competing splitter architectures (`SplitPane` vs. `ResizablePanelGroup`) |
| 2 | **Affected Candidates** | `CAND-136`, `CAND-137` (`UNASSIGNED`) |
| 3 | **Source Evidence** | `EVRA-DOC-127` Sec. 2.3 |
| 4 | **Overlap Classification** | Competing single-split vs. compound multi-pane splitter APIs in `CAT-032` |
| 5 | **Recommended Canonical Outcome** | `MERGE_AS_ALIAS` (`ResizablePanelGroup` compound pattern under canonical `SplitPane`) |
| 6 | **Ownership Decision** | Single canonical owner: `CAT-032` `Advanced Layout` (`CAND-136` `SplitPane`) *(Pending Maintainer confirmation)* |
| 7 | **Public API Implications** | Single compound `SplitPane` (`SplitPane.Panel`, `SplitPane.Handle` — Wave 3 `Q-021`) |
| 8 | **Accessibility Implications** | Standard `role='separator'` window-splitter keyboard controls |
| 9 | **Web / Native Differences** | Web pointer drag/keyboard vs. RN gesture/fallback (`WEB_PRIMARY_NATIVE_ADAPTED`) |
| 10 | **Migration & Compatibility Implications** | Avoids shipping two splitter engines in `CAT-032` |
| 11 | **Required Maintainer Ruling** | Approve `SplitPane` compound unification or choose `ResizablePanelGroup` (linked `Q-M22-024`) |
| 12 | **Final Disposition & Evidence** | **`PENDING_MAINTAINER_DECISION`** (`0` IDs allocated; source evidence preserved in `EVRA-DOC-217` Sec. `2`) |

### `M22-FND-009` — Scrim collision (`Overlay` `SRC-003` vs. `Backdrop`)

| Field # | Attribute | Recorded Analysis |
|---:|---|---|
| 1 | **Collision Description** | Scrim collision (`Overlay` `SRC-003` vs. `Backdrop`) |
| 2 | **Affected Candidates** | `CAND-185`, `CAND-186` (`UNASSIGNED`) |
| 3 | **Source Evidence** | `EVRA-DOC-129` Sec. 2.2, `EVRA-DOC-130` L59 |
| 4 | **Overlap Classification** | True duplicate modal background scrim |
| 5 | **Recommended Canonical Outcome** | `DEPRECATE_ALIAS` (`Backdrop` -> `Overlay`) |
| 6 | **Ownership Decision** | Single canonical owner: `CAT-045` `Infrastructure` (`CAND-185` `Overlay`) *(Pending Maintainer confirmation)* |
| 7 | **Public API Implications** | Canonical `Overlay` primitive shared by `Dialog`, `Drawer`, `Modal` |
| 8 | **Accessibility Implications** | Coordinates `aria-hidden`/backdrop press pass-through uniformly |
| 9 | **Web / Native Differences** | Web fixed portal scrim vs. RN `Modal`/`Animated` pressable backdrop |
| 10 | **Migration & Compatibility Implications** | Follows `SRC-003` L572 `Overlay` cleanly pre-v1 |
| 11 | **Required Maintainer Ruling** | Approve `Overlay` canonicalization or keep `Backdrop` (linked `Q-M22-030`) |
| 12 | **Final Disposition & Evidence** | **`PENDING_MAINTAINER_DECISION`** (`0` IDs allocated; source evidence preserved in `EVRA-DOC-217` Sec. `2`) |

### `M22-FND-010` — SSR mount-guard collision (`ClientOnly` vs. `NoSsr`)

| Field # | Attribute | Recorded Analysis |
|---:|---|---|
| 1 | **Collision Description** | SSR mount-guard collision (`ClientOnly` vs. `NoSsr`) |
| 2 | **Affected Candidates** | `CAND-199`, `CAND-200` (`UNASSIGNED`) |
| 3 | **Source Evidence** | `EVRA-DOC-129` Sec. 2.6, `EVRA-DOC-151` L28 |
| 4 | **Overlap Classification** | True duplicate `WEB_ONLY` hydration guard |
| 5 | **Recommended Canonical Outcome** | `DEPRECATE_ALIAS` (`NoSsr` -> `ClientOnly`) |
| 6 | **Ownership Decision** | Single canonical owner: `CAT-049` `Infrastructure` (`CAND-199` `ClientOnly`) *(Pending Maintainer confirmation)* |
| 7 | **Public API Implications** | Single `<ClientOnly fallback={...}>` matching `EVRA-DOC-151` |
| 8 | **Accessibility Implications** | Consistent fallback focus/layout stability during hydration |
| 9 | **Web / Native Differences** | Web hydration safe (`useSyncExternalStore`); Native pass-through (`WEB_ONLY`) |
| 10 | **Migration & Compatibility Implications** | Matches `EVRA-DOC-151` terminology before v1 |
| 11 | **Required Maintainer Ruling** | Approve `ClientOnly` canonicalization or keep `NoSsr` (linked `Q-M22-033`) |
| 12 | **Final Disposition & Evidence** | **`PENDING_MAINTAINER_DECISION`** (`0` IDs allocated; source evidence preserved in `EVRA-DOC-217` Sec. `2`) |

### `M22-FND-011` — Cross-domain outside-press collision (`DismissableLayer` `CAT-046` vs. `OutsidePressDetector` `CAT-050`)

| Field # | Attribute | Recorded Analysis |
|---:|---|---|
| 1 | **Collision Description** | Cross-domain outside-press collision (`DismissableLayer` `CAT-046` vs. `OutsidePressDetector` `CAT-050`) |
| 2 | **Affected Candidates** | `CAND-207`, `CAND-190` (`UNASSIGNED`) |
| 3 | **Source Evidence** | `EVRA-DOC-129` Sec. 2.7, `EVRA-DOC-130` L93 |
| 4 | **Overlap Classification** | Overlapping global outside-click listener risking stacked popup regressions |
| 5 | **Recommended Canonical Outcome** | `MERGE_AS_ALIAS` (consolidate onto `CAT-046` `DismissableLayer` + `useOutsidePress` hook) |
| 6 | **Ownership Decision** | Single canonical owner: `CAT-046` `Infrastructure` (`CAND-190` `DismissableLayer`) *(Pending Maintainer confirmation)* |
| 7 | **Public API Implications** | Export `DismissableLayer` + non-component hook `useOutsidePress` |
| 8 | **Accessibility Implications** | Guarantees Escape + outside-press close strictly topmost popup layer (`WCAG 2.2 AA`) |
| 9 | **Web / Native Differences** | Web pointerdown stack vs. RN Pressable overlay/BackHandler stack |
| 10 | **Migration & Compatibility Implications** | Removes broken multi-listener conflicts cleanly pre-v1 |
| 11 | **Required Maintainer Ruling** | Approve consolidation into `CAT-046` or retain separate `CAT-050` utility (linked `Q-M22-035`) |
| 12 | **Final Disposition & Evidence** | **`PENDING_MAINTAINER_DECISION`** (`0` IDs allocated; source evidence preserved in `EVRA-DOC-217` Sec. `2`) |
