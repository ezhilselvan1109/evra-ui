# Phase 03 M2.2.3 — Collision Finding Adjudication (`M22-FND-001`–`M22-FND-011`)

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-261` |
| **Title** | Phase 03 M2.2.3 — Collision Finding Adjudication (`M22-FND-001`–`M22-FND-011`) |
| **Version** | `1.1.0` |
| **Status** | `IN_REVIEW` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Software Architect & Duplicate Boundary Lead |
| **Reviewer** | Maintainer (`Ezhil` — Pending Independent Verification & Formal M2.2.3 Rulings) |
| **Purpose** | Reconcile all `11` M2.2.2 collision findings (`M22-FND-001`–`011`) closing `M2231-FND-001`, `002`, and `005` (`M22-FND-011` switched to `KEEP_SEPARATE`; pre-v1 deprecation clarified; `0` `EVRA-COMP-NNN` IDs allocated). |
| **Scope** | Covers `11` / `11` findings in `EVRA-DOC-217` Sec. `2`; preserves `PENDING_MAINTAINER_DECISION`. |
| **Related Documents** | [03-QUESTION-ADJUDICATION-MATRIX.md](./03-QUESTION-ADJUDICATION-MATRIX.md) |


---

## 1. Reconciled Collision Summary (`M22-FND-001`–`M22-FND-011`)

| Finding ID | Severity | Blocking `M2.2.4`? | Linked Question | Affected Candidates | Reconciled Recommended Outcome *(Pending Maintainer)* | Final Status |
|---|---|---|---|---|---|---|
| `M22-FND-001` | `MEDIUM` | `Yes` *(Contract/ID lock)* | `Q-M22-005` | `CAND-024`, `CAND-025`, `CAND-026` (`UNASSIGNED`) | `DEPRECATE_ALIAS` (`Separator` pre-v1 retired) + `MERGE_AS_ALIAS` (`LabeledDivider` -> `CAND-024`) | **`PENDING_MAINTAINER_DECISION`** |
| `M22-FND-002` | `MEDIUM` | `Yes` *(Contract/ID lock)* | `Q-M22-006` | `CAND-027`, `CAND-028`, `CAND-029` (`UNASSIGNED`) | `DEPRECATE_ALIAS` (`Paper` pre-v1 retired) + `MERGE_AS_ALIAS` (`ElevationFrame` -> `CAND-027`) | **`PENDING_MAINTAINER_DECISION`** |
| `M22-FND-003` | `MEDIUM` | `Yes` *(Contract/ID lock)* | `Q-M22-007` | `CAND-031`, `CAND-032` (`UNASSIGNED`) | `DEPRECATE_ALIAS` (`FormControl` pre-v1 retired -> `CAND-031`) | **`PENDING_MAINTAINER_DECISION`** |
| `M22-FND-004` | `LOW` | `Yes` *(Contract/ID lock)* | `Q-M22-013` | `CAND-066`, `CAND-067` (`UNASSIGNED`) | `MERGE_AS_ALIAS` (`OtpInput` -> `CAND-066` `PinInput`) | **`PENDING_MAINTAINER_DECISION`** |
| `M22-FND-005` | `MEDIUM` | `Yes` *(Contract/ID lock)* | `Q-M22-014` | `CAND-078`, `CAND-080` (`UNASSIGNED`) | `DEPRECATE_ALIAS` (`DropdownMenu` pre-v1 retired -> `CAND-078`) | **`PENDING_MAINTAINER_DECISION`** |
| `M22-FND-006` | `MEDIUM` | `Yes` *(Contract/ID lock)* | `Q-M22-019` | `CAND-113`, `CAND-114` (`UNASSIGNED`) | `DEPRECATE_ALIAS` (`Snackbar` pre-v1 retired -> `CAND-113`) | **`PENDING_MAINTAINER_DECISION`** |
| `M22-FND-007` | `MEDIUM` | `Yes` *(Contract/ID lock)* | `Q-M22-020` | `CAND-118`, `CAND-119`, `CAND-120` (`UNASSIGNED`) | `MERGE_AS_ALIAS` -> `CAND-118` `Progress` | **`PENDING_MAINTAINER_DECISION`** |
| `M22-FND-008` | `MEDIUM` | `Yes` *(Contract/ID lock)* | `Q-M22-024` | `CAND-136`, `CAND-137` (`UNASSIGNED`) | `MERGE_AS_ALIAS` -> `CAND-136` `SplitPane` compound | **`PENDING_MAINTAINER_DECISION`** |
| `M22-FND-009` | `MEDIUM` | `Yes` *(Contract/ID lock)* | `Q-M22-030` | `CAND-185`, `CAND-186` (`UNASSIGNED`) | `DEPRECATE_ALIAS` (`Backdrop` pre-v1 retired -> `CAND-185`) | **`PENDING_MAINTAINER_DECISION`** |
| `M22-FND-010` | `LOW` | `Yes` *(Contract/ID lock)* | `Q-M22-033` | `CAND-199`, `CAND-200` (`UNASSIGNED`) | `DEPRECATE_ALIAS` (`NoSsr` pre-v1 retired -> `CAND-199`) | **`PENDING_MAINTAINER_DECISION`** |
| `M22-FND-011` | `MEDIUM` | `Yes` *(Contract/ID lock)* | `Q-M22-035` | `CAND-207`, `CAND-190` (`UNASSIGNED`) | `KEEP_SEPARATE` (`CAND-207` `OutsidePressDetector` retained in `CAT-050` `STYLED_WITH_BASIC_BEHAVIOR`) | **`PENDING_MAINTAINER_DECISION`** |

---

## 2. Detailed 12-Attribute Collision Dispositions

### `M22-FND-001` — Synonym duplication across `Divider` (`SRC-003`), `Separator`, & `LabeledDivider`

| Field # | Attribute | Reconciled Analysis |
|---:|---|---|
| 1 | **Collision Description** | Synonym duplication across `Divider` (`SRC-003`), `Separator`, & `LabeledDivider` |
| 2 | **Affected Candidates** | `CAND-024`, `CAND-025`, `CAND-026` (`UNASSIGNED`) |
| 3 | **Source Evidence** | `EVRA-DOC-122` Sec. 2.5, `EVRA-DOC-130` L71 |
| 4 | **Overlap Classification** | True duplicate (`Separator`) + foldable variant (`LabeledDivider`) |
| 5 | **Recommended Canonical Outcome** | `DEPRECATE_ALIAS` (`Separator` pre-v1 retired) + `MERGE_AS_ALIAS` (`LabeledDivider` -> `CAND-024`) |
| 6 | **Ownership Decision** | Deterministic single owner: `CAT-005` `Foundation` (`CAND-024` `Divider`) |
| 7 | **Public API Implications** | Single `<Divider orientation children />` export; zero v1 runtime alias for `Separator` |
| 8 | **Accessibility Implications** | Consistent `aria-orientation` & semantic `<hr>`/`separator` |
| 9 | **Web / Native Differences** | Web `<hr>`/flexbox vs. RN hairline `View` + `<Text>` |
| 10 | **Migration & Compatibility Implications** | Pre-v1 retirement: zero public API deprecation shim needed prior to v1 (`M2231-FND-005`) |
| 11 | **Required Maintainer Ruling** | Approve pre-v1 `Separator` retirement & `LabeledDivider` fold or `KEEP_SEPARATE` (linked `Q-M22-005`) |
| 12 | **Final Disposition & Evidence** | **`PENDING_MAINTAINER_DECISION`** (`0` IDs allocated) |

### `M22-FND-002` — Elevation container duplication (`Surface` vs. `Paper` vs. `ElevationFrame`)

| Field # | Attribute | Reconciled Analysis |
|---:|---|---|
| 1 | **Collision Description** | Elevation container duplication (`Surface` vs. `Paper` vs. `ElevationFrame`) |
| 2 | **Affected Candidates** | `CAND-027`, `CAND-028`, `CAND-029` (`UNASSIGNED`) |
| 3 | **Source Evidence** | `EVRA-DOC-122` Sec. 2.6, `EVRA-DOC-130` L85 |
| 4 | **Overlap Classification** | True synonym (`Paper`) + redundant wrapper (`ElevationFrame`) |
| 5 | **Recommended Canonical Outcome** | `DEPRECATE_ALIAS` (`Paper` pre-v1 retired) + `MERGE_AS_ALIAS` (`ElevationFrame` -> `CAND-027`) |
| 6 | **Ownership Decision** | Deterministic single owner: `CAT-006` `Foundation` (`CAND-027` `Surface`) |
| 7 | **Public API Implications** | Single `<Surface elevation tone radius />`; zero v1 runtime alias for `Paper` |
| 8 | **Accessibility Implications** | Neutral container; consumer controls semantic landmark if needed |
| 9 | **Web / Native Differences** | Web CSS elevation shadows vs. RN Android `elevation` + iOS `shadow*` |
| 10 | **Migration & Compatibility Implications** | Pre-v1 retirement prior to initial API (`M2231-FND-005`) |
| 11 | **Required Maintainer Ruling** | Approve `Surface` consolidation or retain Material `Paper` (linked `Q-M22-006`) |
| 12 | **Final Disposition & Evidence** | **`PENDING_MAINTAINER_DECISION`** (`0` IDs allocated) |

### `M22-FND-003` — Duplicate field Context providers (`FormField` vs. `FormControl`)

| Field # | Attribute | Reconciled Analysis |
|---:|---|---|
| 1 | **Collision Description** | Duplicate field Context providers (`FormField` vs. `FormControl`) |
| 2 | **Affected Candidates** | `CAND-031`, `CAND-032` (`UNASSIGNED`) |
| 3 | **Source Evidence** | `EVRA-DOC-123` Sec. 2.1 |
| 4 | **Overlap Classification** | True functional duplicate Context provider |
| 5 | **Recommended Canonical Outcome** | `DEPRECATE_ALIAS` (`FormControl` pre-v1 retired -> `CAND-031`) |
| 6 | **Ownership Decision** | Deterministic single owner: `CAT-007` `Forms` (`CAND-031` `FormField`) |
| 7 | **Public API Implications** | One `<FormField>` root; zero v1 runtime alias for `FormControl` |
| 8 | **Accessibility Implications** | Prevents split Context IDs breaking ARIA linkage |
| 9 | **Web / Native Differences** | Shared Context + Web `useId()`; RN `nativeID` label wiring |
| 10 | **Migration & Compatibility Implications** | Pre-v1 retirement cleanly (`0` consumer breakage, `M2231-FND-005`) |
| 11 | **Required Maintainer Ruling** | Approve `FormField` canonicalization or retain `FormControl` (linked `Q-M22-007`) |
| 12 | **Final Disposition & Evidence** | **`PENDING_MAINTAINER_DECISION`** (`0` IDs allocated) |

### `M22-FND-004` — Segmented token input duplication (`PinInput` vs. `OtpInput`)

| Field # | Attribute | Reconciled Analysis |
|---:|---|---|
| 1 | **Collision Description** | Segmented token input duplication (`PinInput` vs. `OtpInput`) |
| 2 | **Affected Candidates** | `CAND-066`, `CAND-067` (`UNASSIGNED`) |
| 3 | **Source Evidence** | `EVRA-DOC-123` Sec. 2.8 |
| 4 | **Overlap Classification** | True duplicate differing solely by `autocomplete` / SMS autofill default |
| 5 | **Recommended Canonical Outcome** | `MERGE_AS_ALIAS` (`OtpInput` -> `CAND-066` `PinInput`) |
| 6 | **Ownership Decision** | Deterministic single owner: `CAT-014` `Forms` (`CAND-066` `PinInput`) |
| 7 | **Public API Implications** | Single `<PinInput length otp mask />` |
| 8 | **Accessibility Implications** | Unified multi-cell digit focus, Backspace retreat, & `Digit X of N` SR labels |
| 9 | **Web / Native Differences** | Web `<input inputMode>` vs. RN `TextInput` `oneTimeCode` |
| 10 | **Migration & Compatibility Implications** | Low friction merge before specs begin (resolve `PinInput` scope under `M2231-FND-004`) |
| 11 | **Required Maintainer Ruling** | Approve `PinInput` merge or keep dual exports (linked `Q-M22-013`) |
| 12 | **Final Disposition & Evidence** | **`PENDING_MAINTAINER_DECISION`** (`0` IDs allocated) |

### `M22-FND-005` — Popup menu collision (`Menu` `SRC-003` vs. `DropdownMenu`)

| Field # | Attribute | Reconciled Analysis |
|---:|---|---|
| 1 | **Collision Description** | Popup menu collision (`Menu` `SRC-003` vs. `DropdownMenu`) |
| 2 | **Affected Candidates** | `CAND-078`, `CAND-080` (`UNASSIGNED`) |
| 3 | **Source Evidence** | `EVRA-DOC-124` Sec. 2.3, `EVRA-DOC-130` L75 |
| 4 | **Overlap Classification** | True duplicate command popup trigger + list |
| 5 | **Recommended Canonical Outcome** | `DEPRECATE_ALIAS` (`DropdownMenu` pre-v1 retired -> `CAND-078`) |
| 6 | **Ownership Decision** | Deterministic single owner: `CAT-017` `Navigation` (`CAND-078` `Menu`) |
| 7 | **Public API Implications** | Canonical `Menu` alongside `ContextMenu`; zero v1 alias for `DropdownMenu` |
| 8 | **Accessibility Implications** | Single APG `role='menu'` roving focus & Esc/outside-click model |
| 9 | **Web / Native Differences** | Web anchored floating menu vs. RN ActionSheet/modal menu |
| 10 | **Migration & Compatibility Implications** | Pre-v1 retirement follows `SRC-003` `Menu` (`M2231-FND-005`) |
| 11 | **Required Maintainer Ruling** | Approve `Menu` canonicalization or keep `DropdownMenu` (linked `Q-M22-014`) |
| 12 | **Final Disposition & Evidence** | **`PENDING_MAINTAINER_DECISION`** (`0` IDs allocated) |

### `M22-FND-006` — Notification queue collision (`Toast` vs. `Snackbar`)

| Field # | Attribute | Reconciled Analysis |
|---:|---|---|
| 1 | **Collision Description** | Notification queue collision (`Toast` vs. `Snackbar`) |
| 2 | **Affected Candidates** | `CAND-113`, `CAND-114` (`UNASSIGNED`) |
| 3 | **Source Evidence** | `EVRA-DOC-126` Sec. 2.2 |
| 4 | **Overlap Classification** | True duplicate transient notification & live-region manager |
| 5 | **Recommended Canonical Outcome** | `DEPRECATE_ALIAS` (`Snackbar` pre-v1 retired -> `CAND-113`) |
| 6 | **Ownership Decision** | Deterministic single owner: `CAT-025` `Feedback` (`CAND-113` `Toast`) |
| 7 | **Public API Implications** | Single `<ToastProvider>` / `toast()` controller; zero v1 alias for `Snackbar` |
| 8 | **Accessibility Implications** | Prevents dual `aria-live` announcement interruptions (`A11Y-020`) |
| 9 | **Web / Native Differences** | Web floating portal queue vs. RN top/bottom overlay queue |
| 10 | **Migration & Compatibility Implications** | Pre-v1 retirement removes dual naming cleanly (`M2231-FND-005`) |
| 11 | **Required Maintainer Ruling** | Approve `Toast` unification or dual exports (linked `Q-M22-019`) |
| 12 | **Final Disposition & Evidence** | **`PENDING_MAINTAINER_DECISION`** (`0` IDs allocated) |

### `M22-FND-007` — Progress indicator split (`Progress` `SRC-003` vs. `ProgressBar` / `CircularProgress`)

| Field # | Attribute | Reconciled Analysis |
|---:|---|---|
| 1 | **Collision Description** | Progress indicator split (`Progress` `SRC-003` vs. `ProgressBar` / `CircularProgress`) |
| 2 | **Affected Candidates** | `CAND-118`, `CAND-119`, `CAND-120` (`UNASSIGNED`) |
| 3 | **Source Evidence** | `EVRA-DOC-126` Sec. 2.3, `EVRA-DOC-130` L64 |
| 4 | **Overlap Classification** | Variant split duplicating `role='progressbar'` clamping & reduced-motion |
| 5 | **Recommended Canonical Outcome** | `MERGE_AS_ALIAS` -> `CAND-118` `Progress` |
| 6 | **Ownership Decision** | Deterministic single owner: `CAT-026` `Feedback` (`CAND-118` `Progress`) |
| 7 | **Public API Implications** | Single `<Progress variant='linear'\|'circular' value min max />` |
| 8 | **Accessibility Implications** | Uniform `aria-valuenow`/`valuetext` clamping & indeterminate animation pause (`A11Y-019` (`PROPOSED`)) |
| 9 | **Web / Native Differences** | Web CSS bar / SVG ring vs. RN `Animated.View` / SVG ring |
| 10 | **Migration & Compatibility Implications** | Matches `SRC-003` `L575` cleanly pre-v1 |
| 11 | **Required Maintainer Ruling** | Approve `Progress` consolidation or separate exports (linked `Q-M22-020`) |
| 12 | **Final Disposition & Evidence** | **`PENDING_MAINTAINER_DECISION`** (`0` IDs allocated) |

### `M22-FND-008` — Competing splitter architectures (`SplitPane` vs. `ResizablePanelGroup`)

| Field # | Attribute | Reconciled Analysis |
|---:|---|---|
| 1 | **Collision Description** | Competing splitter architectures (`SplitPane` vs. `ResizablePanelGroup`) |
| 2 | **Affected Candidates** | `CAND-136`, `CAND-137` (`UNASSIGNED`) |
| 3 | **Source Evidence** | `EVRA-DOC-127` Sec. 2.3 |
| 4 | **Overlap Classification** | Competing single-split vs. compound multi-pane splitter APIs in `CAT-032` |
| 5 | **Recommended Canonical Outcome** | `MERGE_AS_ALIAS` -> `CAND-136` `SplitPane` compound |
| 6 | **Ownership Decision** | Deterministic single owner: `CAT-032` `Advanced Layout` (`CAND-136` `SplitPane`) |
| 7 | **Public API Implications** | Single compound `SplitPane` (`Panel`, `Handle` — Wave 3 `Q-021`) |
| 8 | **Accessibility Implications** | Standard `role='separator'` window-splitter keyboard controls |
| 9 | **Web / Native Differences** | Web pointer drag/keyboard vs. RN gesture/fallback (`WEB_PRIMARY_NATIVE_ADAPTED`) |
| 10 | **Migration & Compatibility Implications** | Avoids shipping two splitter engines in `CAT-032` |
| 11 | **Required Maintainer Ruling** | Approve `SplitPane` compound unification or choose `ResizablePanelGroup` (linked `Q-M22-024`) |
| 12 | **Final Disposition & Evidence** | **`PENDING_MAINTAINER_DECISION`** (`0` IDs allocated) |

### `M22-FND-009` — Scrim collision (`Overlay` `SRC-003` vs. `Backdrop`)

| Field # | Attribute | Reconciled Analysis |
|---:|---|---|
| 1 | **Collision Description** | Scrim collision (`Overlay` `SRC-003` vs. `Backdrop`) |
| 2 | **Affected Candidates** | `CAND-185`, `CAND-186` (`UNASSIGNED`) |
| 3 | **Source Evidence** | `EVRA-DOC-129` Sec. 2.2, `EVRA-DOC-130` L59 |
| 4 | **Overlap Classification** | True duplicate modal background scrim |
| 5 | **Recommended Canonical Outcome** | `DEPRECATE_ALIAS` (`Backdrop` pre-v1 retired -> `CAND-185`) |
| 6 | **Ownership Decision** | Deterministic single owner: `CAT-045` `Infrastructure` (`CAND-185` `Overlay`) |
| 7 | **Public API Implications** | Canonical `Overlay` scrim strictly separate from `PortalHost` mount & `DismissableLayer` stack (`M2231-FND-001`) |
| 8 | **Accessibility Implications** | Coordinates `aria-hidden`/backdrop press pass-through uniformly |
| 9 | **Web / Native Differences** | Web fixed portal scrim vs. RN `Modal`/`Animated` pressable backdrop |
| 10 | **Migration & Compatibility Implications** | Pre-v1 retirement follows `SRC-003` L572 `Overlay` (`M2231-FND-005`) |
| 11 | **Required Maintainer Ruling** | Approve `Overlay` canonicalization & `OverlayLayer` -> `DismissableLayer` (linked `Q-M22-030`) |
| 12 | **Final Disposition & Evidence** | **`PENDING_MAINTAINER_DECISION`** (`0` IDs allocated) |

### `M22-FND-010` — SSR mount-guard collision (`ClientOnly` vs. `NoSsr`)

| Field # | Attribute | Reconciled Analysis |
|---:|---|---|
| 1 | **Collision Description** | SSR mount-guard collision (`ClientOnly` vs. `NoSsr`) |
| 2 | **Affected Candidates** | `CAND-199`, `CAND-200` (`UNASSIGNED`) |
| 3 | **Source Evidence** | `EVRA-DOC-129` Sec. 2.6, `EVRA-DOC-151` L28 |
| 4 | **Overlap Classification** | True duplicate `WEB_ONLY` hydration guard |
| 5 | **Recommended Canonical Outcome** | `DEPRECATE_ALIAS` (`NoSsr` pre-v1 retired -> `CAND-199`) |
| 6 | **Ownership Decision** | Deterministic single owner: `CAT-049` `Infrastructure` (`CAND-199` `ClientOnly`) |
| 7 | **Public API Implications** | Single `<ClientOnly fallback={...}>` matching `EVRA-DOC-151`; zero v1 alias for `NoSsr` |
| 8 | **Accessibility Implications** | Consistent fallback focus/layout stability during hydration |
| 9 | **Web / Native Differences** | Web hydration safe (`useSyncExternalStore`); omitted Native (`WEB_ONLY`) |
| 10 | **Migration & Compatibility Implications** | Pre-v1 retirement aligns with `EVRA-DOC-151` (`M2231-FND-005`) |
| 11 | **Required Maintainer Ruling** | Approve `ClientOnly` canonicalization or keep `NoSsr` (linked `Q-M22-033`) |
| 12 | **Final Disposition & Evidence** | **`PENDING_MAINTAINER_DECISION`** (`0` IDs allocated) |

### `M22-FND-011` — Outside-press vs. modal layer boundary (`DismissableLayer` `CAT-046` vs. `OutsidePressDetector` `CAT-050` — Reconciled `M2231-FND-001`)

| Field # | Attribute | Reconciled Analysis |
|---:|---|---|
| 1 | **Collision Description** | Outside-press vs. modal layer boundary (`DismissableLayer` `CAT-046` vs. `OutsidePressDetector` `CAT-050` — Reconciled `M2231-FND-001`) |
| 2 | **Affected Candidates** | `CAND-207`, `CAND-190` (`UNASSIGNED`) |
| 3 | **Source Evidence** | `EVRA-DOC-129` Sec. 2.7, `EVRA-DOC-130` L93 |
| 4 | **Overlap Classification** | Distinct non-modal JSX pointer observer (`CAT-050`) vs. modal Escape/focus stack (`CAT-046`) sharing internal core coordinator |
| 5 | **Recommended Canonical Outcome** | `KEEP_SEPARATE` (`CAND-207` `OutsidePressDetector` retained in `CAT-050` `STYLED_WITH_BASIC_BEHAVIOR`) |
| 6 | **Ownership Decision** | Deterministic single owner: `CAT-046` (`CAND-190`) + `CAT-050` (`CAND-207`) |
| 7 | **Public API Implications** | Retain declarative `<OutsidePressDetector onOutsidePress>` separate from `<DismissableLayer>`; both share one `@evra-ui/core` listener stack |
| 8 | **Accessibility Implications** | Prevents conflating modal Esc/focus restoration with non-modal inline dismissal (`WCAG 2.2 AA`) |
| 9 | **Web / Native Differences** | Web single document capture stack vs. RN View ref/responder hit-test (`RN runtime check required`) |
| 10 | **Migration & Compatibility Implications** | Preserves ergonomic non-modal React/RN JSX wrapper without hook breaking changes |
| 11 | **Required Maintainer Ruling** | Approve `KEEP_SEPARATE` reconciling `M2231-FND-001` (`Q-M22-035` `REJECT_RECOMMENDATION`) (linked `Q-M22-035`) |
| 12 | **Final Disposition & Evidence** | **`PENDING_MAINTAINER_DECISION`** (`0` IDs allocated) |
