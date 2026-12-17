# Phase 03 M2.2.3 — Question Adjudication Matrix (`Q-M22-001`–`Q-M22-044`)

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-260` |
| **Title** | Phase 03 M2.2.3 — Question Adjudication Matrix (`Q-M22-001`–`Q-M22-044`) |
| **Version** | `1.1.0` |
| **Status** | `IN_REVIEW` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Software Architect & Boundary Auditor |
| **Reviewer** | Maintainer (`Ezhil` — Pending Independent Verification & Formal M2.2.3 Rulings) |
| **Purpose** | Reconcile all `44` M2.2.2 questions (`Q-M22-001`–`044`) closing `M2231-FND-001`–`007`, preserving exact source evidence, independent reviewer classifications (`31`/`10`/`1`/`2`/`0`), strict TS/package boundaries, and `PENDING_MAINTAINER_DECISION`. |
| **Scope** | `44` / `44` questions; resolves `OverlayLayer`/`OutsidePressDetector`, `6` multi-target items, `HStack`/`SvgIcon`/`Slider` contracts, `Blocks M2.2.4` parity, & `CBR-011` (`PROPOSED`); `0` `EVRA-COMP-NNN` IDs allocated. |
| **Related Documents** | [13-UNRESOLVED-QUESTIONS-AND-OWNERSHIP-REGISTER.md](../02-candidate-identification/13-UNRESOLVED-QUESTIONS-AND-OWNERSHIP-REGISTER.md), [02-M2-2-3-1-SEVEN-FINDING-CLOSURE-MATRIX.md](./reconciliation/02-M2-2-3-1-SEVEN-FINDING-CLOSURE-MATRIX.md) |


---

## 1. Reconciled 44-Question 23-Attribute Adjudication Matrix (`Q-M22-001`–`Q-M22-044`)

### `Q-M22-001` (`Stack`, `HStack`, `VStack`) — Independent Review: `ACCEPT_WITH_MODIFICATION`

| Field # | Attribute | Recorded Evidence / Reconciled Analysis |
|---:|---|---|
| 1 | **Question ID** | `Q-M22-001` |
| 2 | **Affected Candidate IDs** | `CAND-002` `Stack`, `CAND-003` `HStack`, `CAND-004` `VStack` |
| 3 | **Candidate Names** | `Stack`, `HStack`, `VStack` |
| 4 | **Primary Taxonomy Category** | `CAT-001` *(Ref: `CAT-001`)* |
| 5 | **Existing Scope Classification** | `CAND-002`=`IN_SCOPE`; `CAND-003`=`NEEDS_DECISION`; `CAND-004`=`NEEDS_DECISION` |
| 6 | **Existing Provenance** | `CAND-002`=`PROPOSED`; `CAND-003`=`PROPOSED`; `CAND-004`=`PROPOSED` |
| 7 | **Existing Architecture Classification** | `CAND-002`=`STYLED_ONLY`; `CAND-003`=`STYLED_ONLY`; `CAND-004`=`STYLED_ONLY` |
| 8 | **Existing Platform Classification** | `CAND-002`=`SHARED_CONTRACT_WEB_NATIVE`; `CAND-003`=`SHARED_CONTRACT_WEB_NATIVE`; `CAND-004`=`SHARED_CONTRACT_WEB_NATIVE` |
| 9 | **Source Evidence** | `EVRA-DOC-122` Sec. 2.1 (`0` direct `SRC-003` entries) *(Reqs verified: `FR-001`, `FR-004`, `PLR-001`)* |
| 10 | **Architectural Constraints** | `EVRA-ADR-001` (no cycles), `EVRA-ADR-003` (3 tiers), `EVRA-DOC-151` (platform), `EVRA-DOC-180` (1 owner / `CAT-001`–`050`) |
| 11 | **Duplicate / Boundary Concern** | Wrapper ergonomics (`HStack`/`VStack` vs. `Stack`) |
| 12 | **Resolution Alternatives** | `MERGE_AS_ALIAS` (`Stack` 1 `EVRA-COMP` ID + zero-ID convenience `<HStack>`/`<VStack>` JSX exports) \| `KEEP_SEPARATE` (3 `EVRA-COMP` IDs) |
| 13 | **Recommended Outcome** | `MERGE_AS_ALIAS` (1 `EVRA-COMP` ID + zero-ID `<HStack>`/`<VStack>` aliases) *(Independent Review Outcome preserved: `ACCEPT_WITH_MODIFICATION`)* |
| 14 | **Technical Rationale** | `Stack` holds 1 canonical identity while thin zero-logic `HStack`/`VStack` exports preserve readable JSX & literal TS `direction` inference (`M2231-FND-003`). |
| 15 | **Consumer API Impact** | Primary `<Stack direction>` plus `<HStack>`/`<VStack>` aliased exports. |
| 16 | **Web Implementation Implications** | CSS Modules flex-direction modifier. |
| 17 | **Native Implementation Implications** | RN StyleSheet `flexDirection` style. |
| 18 | **Accessibility Implications (`WCAG 2.2 AA`)** | Zero semantic role change (non-interactive layout container). |
| 19 | **Testing Implications** | Cuts 2 redundant layout spec/test suites. |
| 20 | **Scope & Release Implications** | Consolidates `CAND-003`/`004` under `CAND-002` (`IN_SCOPE`). *(Blocks `M2.2.4` IDs: `Yes`)* |
| 21 | **Required Maintainer Ruling** | Explicit Maintainer selection between alternatives on `DEC-M223-Q01` |
| 22 | **Final Decision Status** | **`PENDING_MAINTAINER_DECISION`** |
| 23 | **Decision Provenance** | `RECONCILED_M2231_PROPOSAL` *(Maintainer ruling pending)* |

### `Q-M22-002` (`Box`, `Flex`, `Center`) — Independent Review: `ACCEPT_WITH_MODIFICATION`

| Field # | Attribute | Recorded Evidence / Reconciled Analysis |
|---:|---|---|
| 1 | **Question ID** | `Q-M22-002` |
| 2 | **Affected Candidate IDs** | `CAND-001` `Box`, `CAND-005` `Flex`, `CAND-006` `Center` |
| 3 | **Candidate Names** | `Box`, `Flex`, `Center` |
| 4 | **Primary Taxonomy Category** | `CAT-001` *(Ref: `CAT-001`)* |
| 5 | **Existing Scope Classification** | `CAND-001`=`IN_SCOPE`; `CAND-005`=`PROPOSED`; `CAND-006`=`NEEDS_DECISION` |
| 6 | **Existing Provenance** | `CAND-001`=`SOURCE_DERIVED`; `CAND-005`=`PROPOSED`; `CAND-006`=`PROPOSED` |
| 7 | **Existing Architecture Classification** | `CAND-001`=`STYLED_ONLY`; `CAND-005`=`STYLED_ONLY`; `CAND-006`=`STYLED_ONLY` |
| 8 | **Existing Platform Classification** | `CAND-001`=`SHARED_CONTRACT_WEB_NATIVE`; `CAND-005`=`SHARED_CONTRACT_WEB_NATIVE`; `CAND-006`=`SHARED_CONTRACT_WEB_NATIVE` |
| 9 | **Source Evidence** | `EVRA-DOC-122` Sec. 2.1 (`0` `SRC-003` mandate) *(Reqs verified: `FR-001`, `PLR-001`)* |
| 10 | **Architectural Constraints** | `EVRA-ADR-001` (no cycles), `EVRA-ADR-003` (3 tiers), `EVRA-DOC-151` (platform), `EVRA-DOC-180` (1 owner / `CAT-001`–`050`) |
| 11 | **Duplicate / Boundary Concern** | Deterministic alignment target (`Center` -> `CAND-005` `Flex` vs. `CAND-001` `Box`) |
| 12 | **Resolution Alternatives** | `MERGE_AS_ALIAS` (into `CAND-005` `Flex`) \| `KEEP_SEPARATE` |
| 13 | **Recommended Outcome** | `MERGE_AS_ALIAS` -> `CAND-005` `Flex` *(Pending `Flex` `IN_SCOPE` check)* *(Independent Review Outcome preserved: `ACCEPT_WITH_MODIFICATION`)* |
| 14 | **Technical Rationale** | `Center` centers flex children (`align='center' justify='center'`), matching `Flex` directly (`M2231-FND-002`); `Box` remains raw unopinionated container. |
| 15 | **Consumer API Impact** | Align via `<Flex align='center' justify='center'>` (`CAND-005`). |
| 16 | **Web Implementation Implications** | CSS Modules flex centering. |
| 17 | **Native Implementation Implications** | RN `StyleSheet` flex alignment pair. |
| 18 | **Accessibility Implications (`WCAG 2.2 AA`)** | Non-interactive; no ARIA divergence. |
| 19 | **Testing Implications** | Avoids testing a trivial centering wrapper separately. |
| 20 | **Scope & Release Implications** | Absorbs `CAND-006` deterministically into `CAND-005` `Flex`. *(Blocks `M2.2.4` IDs: `Yes`)* |
| 21 | **Required Maintainer Ruling** | Explicit Maintainer selection between alternatives on `DEC-M223-Q02` |
| 22 | **Final Decision Status** | **`PENDING_MAINTAINER_DECISION`** |
| 23 | **Decision Provenance** | `RECONCILED_M2231_PROPOSAL` *(Maintainer ruling pending)* |

### `Q-M22-003` (`Typography`, `Text`, `Heading`, `Paragraph`, `Caption`) — Independent Review: `ACCEPT_RECOMMENDATION`

| Field # | Attribute | Recorded Evidence / Reconciled Analysis |
|---:|---|---|
| 1 | **Question ID** | `Q-M22-003` |
| 2 | **Affected Candidate IDs** | `CAND-009` `Typography`, `CAND-010` `Text`, `CAND-011` `Heading`, `CAND-012` `Paragraph`, `CAND-013` `Caption` |
| 3 | **Candidate Names** | `Typography`, `Text`, `Heading`, `Paragraph`, `Caption` |
| 4 | **Primary Taxonomy Category** | `CAT-002` *(Ref: `CAT-002`)* |
| 5 | **Existing Scope Classification** | `CAND-009`=`IN_SCOPE`; `CAND-010`=`NEEDS_DECISION`; `CAND-011`=`IN_SCOPE`; `CAND-012`=`NEEDS_DECISION`; `CAND-013`=`NEEDS_DECISION` |
| 6 | **Existing Provenance** | `CAND-009`=`SOURCE_DERIVED`; `CAND-010`=`PROPOSED`; `CAND-011`=`PROPOSED`; `CAND-012`=`PROPOSED`; `CAND-013`=`PROPOSED` |
| 7 | **Existing Architecture Classification** | `CAND-009`=`STYLED_ONLY`; `CAND-010`=`STYLED_ONLY`; `CAND-011`=`STYLED_ONLY`; `CAND-012`=`STYLED_ONLY`; `CAND-013`=`STYLED_ONLY` |
| 8 | **Existing Platform Classification** | `CAND-009`=`SHARED_CONTRACT_WEB_NATIVE`; `CAND-010`=`SHARED_CONTRACT_WEB_NATIVE`; `CAND-011`=`SHARED_CONTRACT_WEB_NATIVE`; `CAND-012`=`SHARED_CONTRACT_WEB_NATIVE`; `CAND-013`=`SHARED_CONTRACT_WEB_NATIVE` |
| 9 | **Source Evidence** | `SRC-003` L650, L764 (`Typography`); `EVRA-DOC-122` Sec. 2.2 *(Reqs verified: `FR-001`, `FR-004`, `A11Y-001`, `DTR-003`)* |
| 10 | **Architectural Constraints** | `EVRA-ADR-001` (no cycles), `EVRA-ADR-003` (3 tiers), `EVRA-DOC-151` (platform), `EVRA-DOC-180` (1 owner / `CAT-001`–`050`) |
| 11 | **Duplicate / Boundary Concern** | Typography export sprawl (`Text`, `Paragraph`, `Caption` vs. `Typography`, `Heading`) |
| 12 | **Resolution Alternatives** | `MERGE_AS_ALIAS` (`Paragraph`/`Caption` into `Typography`; align `Text`) \| `KEEP_SEPARATE` |
| 13 | **Recommended Outcome** | `MERGE_AS_ALIAS` -> `CAND-009` `Typography` *(Independent Review Outcome preserved: `ACCEPT_RECOMMENDATION`)* |
| 14 | **Technical Rationale** | `SRC-003` specifies `Typography` (`L650`, `L764`); `Paragraph`/`Caption` are typographic variants (`EVRA-DOC-180`), while `Heading` retains semantic heading levels. |
| 15 | **Consumer API Impact** | Keep `Typography` + `Heading` (`as`/`level`); pass `variant='body'\|'caption'`. |
| 16 | **Web Implementation Implications** | Maps `<p>`, `<span>`, `<h1>`–`<h6>` semantic tags. |
| 17 | **Native Implementation Implications** | Maps RN `<Text>` + `accessibilityRole='header'` on `Heading`. |
| 18 | **Accessibility Implications (`WCAG 2.2 AA`)** | Preserves `Heading` landmark/level hierarchy (`WCAG 2.2 AA`). |
| 19 | **Testing Implications** | Focuses variant/truncation tests on two core specs. |
| 20 | **Scope & Release Implications** | Merges `CAND-010`/`012`/`013` into `CAND-009` (`IN_SCOPE`). *(Blocks `M2.2.4` IDs: `Yes`)* |
| 21 | **Required Maintainer Ruling** | Explicit Maintainer selection between alternatives on `DEC-M223-Q03` |
| 22 | **Final Decision Status** | **`PENDING_MAINTAINER_DECISION`** |
| 23 | **Decision Provenance** | `RECONCILED_M2231_PROPOSAL` *(Maintainer ruling pending)* |

### `Q-M22-004` (`Icon`, `SvgIcon`) — Independent Review: `ACCEPT_WITH_MODIFICATION`

| Field # | Attribute | Recorded Evidence / Reconciled Analysis |
|---:|---|---|
| 1 | **Question ID** | `Q-M22-004` |
| 2 | **Affected Candidate IDs** | `CAND-022` `Icon`, `CAND-023` `SvgIcon` |
| 3 | **Candidate Names** | `Icon`, `SvgIcon` |
| 4 | **Primary Taxonomy Category** | `CAT-004` *(Ref: `CAT-004`)* |
| 5 | **Existing Scope Classification** | `CAND-022`=`IN_SCOPE`; `CAND-023`=`NEEDS_DECISION` |
| 6 | **Existing Provenance** | `CAND-022`=`SOURCE_DERIVED`; `CAND-023`=`PROPOSED` |
| 7 | **Existing Architecture Classification** | `CAND-022`=`STYLED_ONLY`; `CAND-023`=`STYLED_ONLY` |
| 8 | **Existing Platform Classification** | `CAND-022`=`SHARED_CONTRACT_WEB_NATIVE`; `CAND-023`=`SHARED_CONTRACT_WEB_NATIVE` |
| 9 | **Source Evidence** | `SRC-003` L337, L537 (`Icon`); `EVRA-DOC-122` Sec. 2.4 *(Reqs verified: `FR-001`, `PLR-010`, `A11Y-001`)* |
| 10 | **Architectural Constraints** | `EVRA-ADR-001` (no cycles), `EVRA-ADR-003` (3 tiers), `EVRA-DOC-151` (platform), `EVRA-DOC-180` (1 owner / `CAT-001`–`050`) |
| 11 | **Duplicate / Boundary Concern** | Package boundary & tree-shaking (`SvgIcon` vs. `Icon`, `EVRA-ADR-002`) |
| 12 | **Resolution Alternatives** | `MERGE_AS_ALIAS` (`CAND-022` `Icon` primitive in `@evra-ui/react`/`native`, catalog decoupled in `@evra-ui/icons`) \| `KEEP_SEPARATE` |
| 13 | **Recommended Outcome** | `MERGE_AS_ALIAS` -> `CAND-022` `Icon` (Decoupled from icon-set catalog) *(Independent Review Outcome preserved: `ACCEPT_WITH_MODIFICATION`)* |
| 14 | **Technical Rationale** | Generic `<path>`/`viewBox` `Icon` stays inside `@evra-ui/react`+`native` so consumers never bundle `@evra-ui/icons` glyph catalog unless imported separately (`EVRA-ADR-002`, `M2231-FND-003`). |
| 15 | **Consumer API Impact** | Single `<Icon>` primitive accepting `@evra-ui/icons` glyph or inline `<path>`. |
| 16 | **Web Implementation Implications** | Renders `<svg>` + `--evra-icon-*` CSS Vars (`ADR-002`). |
| 17 | **Native Implementation Implications** | Renders `react-native-svg` or icon subpath per `EVRA-ADR-002`. |
| 18 | **Accessibility Implications (`WCAG 2.2 AA`)** | Single `aria-hidden` / `aria-label` + RN `accessible` rule. |
| 19 | **Testing Implications** | Enforces tree-shaking & `@evra-ui/icons` peer test isolation. |
| 20 | **Scope & Release Implications** | Merges `CAND-023` into `CAND-022` (`IN_SCOPE`). *(Blocks `M2.2.4` IDs: `Yes`)* |
| 21 | **Required Maintainer Ruling** | Explicit Maintainer selection between alternatives on `DEC-M223-Q04` |
| 22 | **Final Decision Status** | **`PENDING_MAINTAINER_DECISION`** |
| 23 | **Decision Provenance** | `RECONCILED_M2231_PROPOSAL` *(Maintainer ruling pending)* |

### `Q-M22-005` (`Divider`, `Separator`, `LabeledDivider`) — Independent Review: `ACCEPT_RECOMMENDATION`

| Field # | Attribute | Recorded Evidence / Reconciled Analysis |
|---:|---|---|
| 1 | **Question ID** | `Q-M22-005` |
| 2 | **Affected Candidate IDs** | `CAND-024` `Divider`, `CAND-025` `Separator`, `CAND-026` `LabeledDivider` |
| 3 | **Candidate Names** | `Divider`, `Separator`, `LabeledDivider` |
| 4 | **Primary Taxonomy Category** | `CAT-005` *(Ref: `CAT-005`)* |
| 5 | **Existing Scope Classification** | `CAND-024`=`IN_SCOPE`; `CAND-025`=`NEEDS_DECISION`; `CAND-026`=`NEEDS_DECISION` |
| 6 | **Existing Provenance** | `CAND-024`=`SOURCE_DERIVED`; `CAND-025`=`PROPOSED`; `CAND-026`=`PROPOSED` |
| 7 | **Existing Architecture Classification** | `CAND-024`=`STYLED_ONLY`; `CAND-025`=`STYLED_ONLY`; `CAND-026`=`STYLED_ONLY` |
| 8 | **Existing Platform Classification** | `CAND-024`=`SHARED_CONTRACT_WEB_NATIVE`; `CAND-025`=`SHARED_CONTRACT_WEB_NATIVE`; `CAND-026`=`SHARED_CONTRACT_WEB_NATIVE` |
| 9 | **Source Evidence** | `SRC-003` L650, L747 (`Divider`); `EVRA-DOC-130` L71 *(Reqs verified: `FR-001`, `A11Y-001`)* |
| 10 | **Architectural Constraints** | `EVRA-ADR-001` (no cycles), `EVRA-ADR-003` (3 tiers), `EVRA-DOC-151` (platform), `EVRA-DOC-180` (1 owner / `CAT-001`–`050`) |
| 11 | **Duplicate / Boundary Concern** | Synonym collision `M22-FND-001` (`Divider` vs. `Separator` vs. `LabeledDivider`) |
| 12 | **Resolution Alternatives** | `DEPRECATE_ALIAS` (`Separator` pre-v1 retired) + `MERGE_AS_ALIAS` (`LabeledDivider` -> `Divider`) \| `KEEP_SEPARATE` |
| 13 | **Recommended Outcome** | `DEPRECATE_ALIAS` (`Separator`) + `MERGE_AS_ALIAS` (`LabeledDivider` -> `CAND-024`) *(Independent Review Outcome preserved: `ACCEPT_RECOMMENDATION`)* |
| 14 | **Technical Rationale** | `SRC-003` L650/L747 & `EVRA-DOC-130` L71 standardize `Divider`; optional `children` slot absorbs `LabeledDivider`; zero v1 runtime alias minted for `Separator` (`M2231-FND-005`). |
| 15 | **Consumer API Impact** | Canonical `Divider` (`orientation`, optional `children`/`labelPosition`). |
| 16 | **Web Implementation Implications** | Semantic `<hr>` or `<div role='separator'>` with label flex. |
| 17 | **Native Implementation Implications** | RN `View` hairline border + `accessibilityRole='none'` or `text`. |
| 18 | **Accessibility Implications (`WCAG 2.2 AA`)** | Preserves `aria-orientation` per `WCAG 2.2 AA`. |
| 19 | **Testing Implications** | Consolidates `CAT-005` into 1 canonical spec. |
| 20 | **Scope & Release Implications** | Retires `CAND-025`/`026` pre-v1 cleanly under `CAND-024` (`IN_SCOPE`). *(Blocks `M2.2.4` IDs: `Yes`)* |
| 21 | **Required Maintainer Ruling** | Explicit Maintainer selection between alternatives on `DEC-M223-Q05` |
| 22 | **Final Decision Status** | **`PENDING_MAINTAINER_DECISION`** |
| 23 | **Decision Provenance** | `RECONCILED_M2231_PROPOSAL` *(Maintainer ruling pending)* |

### `Q-M22-006` (`Surface`, `Paper`, `ElevationFrame`) — Independent Review: `ACCEPT_RECOMMENDATION`

| Field # | Attribute | Recorded Evidence / Reconciled Analysis |
|---:|---|---|
| 1 | **Question ID** | `Q-M22-006` |
| 2 | **Affected Candidate IDs** | `CAND-027` `Surface`, `CAND-028` `Paper`, `CAND-029` `ElevationFrame` |
| 3 | **Candidate Names** | `Surface`, `Paper`, `ElevationFrame` |
| 4 | **Primary Taxonomy Category** | `CAT-006` *(Ref: `CAT-006`)* |
| 5 | **Existing Scope Classification** | `CAND-027`=`IN_SCOPE`; `CAND-028`=`NEEDS_DECISION`; `CAND-029`=`NEEDS_DECISION` |
| 6 | **Existing Provenance** | `CAND-027`=`PROPOSED`; `CAND-028`=`PROPOSED`; `CAND-029`=`PROPOSED` |
| 7 | **Existing Architecture Classification** | `CAND-027`=`STYLED_ONLY`; `CAND-028`=`STYLED_ONLY`; `CAND-029`=`STYLED_ONLY` |
| 8 | **Existing Platform Classification** | `CAND-027`=`SHARED_CONTRACT_WEB_NATIVE`; `CAND-028`=`SHARED_CONTRACT_WEB_NATIVE`; `CAND-029`=`SHARED_CONTRACT_WEB_NATIVE` |
| 9 | **Source Evidence** | `EVRA-DOC-122` Sec. 2.6, `EVRA-DOC-130` L85 *(Reqs verified: `FR-001`, `TSR-003`, `DTR-004`)* |
| 10 | **Architectural Constraints** | `EVRA-ADR-001` (no cycles), `EVRA-ADR-003` (3 tiers), `EVRA-DOC-151` (platform), `EVRA-DOC-180` (1 owner / `CAT-001`–`050`) |
| 11 | **Duplicate / Boundary Concern** | Synonym collision `M22-FND-002` (`Surface` vs. `Paper` vs. `ElevationFrame`) |
| 12 | **Resolution Alternatives** | `DEPRECATE_ALIAS` (`Paper` pre-v1 retired) + `MERGE_AS_ALIAS` (`ElevationFrame` -> `Surface`) \| `KEEP_SEPARATE` |
| 13 | **Recommended Outcome** | `DEPRECATE_ALIAS` (`Paper`) + `MERGE_AS_ALIAS` (`ElevationFrame` -> `CAND-027`) *(Independent Review Outcome preserved: `ACCEPT_RECOMMENDATION`)* |
| 14 | **Technical Rationale** | `EVRA-DOC-130` L85 locks EVRA semantic `Surface`; Material `Paper` retired pre-v1 & `ElevationFrame` absorbed via `elevation` prop (`M2231-FND-005`). |
| 15 | **Consumer API Impact** | Single `Surface` (`elevation`, `tone`, `radius`, `bordered`). |
| 16 | **Web Implementation Implications** | CSS Modules using `--evra-surface-*` & elevation shadow tokens. |
| 17 | **Native Implementation Implications** | RN `View` with Android `elevation` + iOS `shadow*` tokens. |
| 18 | **Accessibility Implications (`WCAG 2.2 AA`)** | Passive container unless consumer sets semantic role. |
| 19 | **Testing Implications** | Eliminates Material legacy synonym drift. |
| 20 | **Scope & Release Implications** | Retires `CAND-028`/`029` pre-v1 under `CAND-027` (`IN_SCOPE`). *(Blocks `M2.2.4` IDs: `Yes`)* |
| 21 | **Required Maintainer Ruling** | Explicit Maintainer selection between alternatives on `DEC-M223-Q06` |
| 22 | **Final Decision Status** | **`PENDING_MAINTAINER_DECISION`** |
| 23 | **Decision Provenance** | `RECONCILED_M2231_PROPOSAL` *(Maintainer ruling pending)* |

### `Q-M22-007` (`FormField`, `FormControl`) — Independent Review: `ACCEPT_RECOMMENDATION`

| Field # | Attribute | Recorded Evidence / Reconciled Analysis |
|---:|---|---|
| 1 | **Question ID** | `Q-M22-007` |
| 2 | **Affected Candidate IDs** | `CAND-031` `FormField`, `CAND-032` `FormControl` |
| 3 | **Candidate Names** | `FormField`, `FormControl` |
| 4 | **Primary Taxonomy Category** | `CAT-007` *(Ref: `CAT-007`)* |
| 5 | **Existing Scope Classification** | `CAND-031`=`IN_SCOPE`; `CAND-032`=`NEEDS_DECISION` |
| 6 | **Existing Provenance** | `CAND-031`=`PROPOSED`; `CAND-032`=`PROPOSED` |
| 7 | **Existing Architecture Classification** | `CAND-031`=`HEADLESS_AND_STYLED`; `CAND-032`=`HEADLESS_AND_STYLED` |
| 8 | **Existing Platform Classification** | `CAND-031`=`SHARED_CONTRACT_WEB_NATIVE`; `CAND-032`=`SHARED_CONTRACT_WEB_NATIVE` |
| 9 | **Source Evidence** | `EVRA-DOC-123` Sec. 2.1 *(Reqs verified: `FR-001`, `FR-009`, `PLR-006`, `A11Y-002`)* |
| 10 | **Architectural Constraints** | `EVRA-ADR-001` (no cycles), `EVRA-ADR-003` (3 tiers), `EVRA-DOC-151` (platform), `EVRA-DOC-180` (1 owner / `CAT-001`–`050`) |
| 11 | **Duplicate / Boundary Concern** | Context provider collision `M22-FND-003` (`FormField` vs. `FormControl`) |
| 12 | **Resolution Alternatives** | `DEPRECATE_ALIAS` (`FormControl` pre-v1 retired -> `FormField`) \| `KEEP_SEPARATE` |
| 13 | **Recommended Outcome** | `DEPRECATE_ALIAS` -> `CAND-031` `FormField` *(Independent Review Outcome preserved: `ACCEPT_RECOMMENDATION`)* |
| 14 | **Technical Rationale** | Two field-context wrappers fragment `useId()` / `aria-describedby` / `aria-invalid` Context lookup across form inputs; `FormControl` retired pre-v1 (`M2231-FND-005`). |
| 15 | **Consumer API Impact** | Canonical `FormField` Context consumed by `Input`, `Select`, etc. |
| 16 | **Web Implementation Implications** | Generates `useId()` (`PLR-006`) wiring `for`/`aria-describedby`. |
| 17 | **Native Implementation Implications** | Provides React Context error/disabled/label links for RN fields. |
| 18 | **Accessibility Implications (`WCAG 2.2 AA`)** | Single Context avoids broken ARIA invalid/error announcement. |
| 19 | **Testing Implications** | Halves form context integration testing. |
| 20 | **Scope & Release Implications** | Retires `CAND-032` pre-v1 into `CAND-031` (`IN_SCOPE`). *(Blocks `M2.2.4` IDs: `Yes`)* |
| 21 | **Required Maintainer Ruling** | Explicit Maintainer selection between alternatives on `DEC-M223-Q07` |
| 22 | **Final Decision Status** | **`PENDING_MAINTAINER_DECISION`** |
| 23 | **Decision Provenance** | `RECONCILED_M2231_PROPOSAL` *(Maintainer ruling pending)* |

### `Q-M22-008` (`Slider`, `RangeSlider`) — Independent Review: `ACCEPT_WITH_MODIFICATION`

| Field # | Attribute | Recorded Evidence / Reconciled Analysis |
|---:|---|---|
| 1 | **Question ID** | `Q-M22-008` |
| 2 | **Affected Candidate IDs** | `CAND-044` `Slider`, `CAND-045` `RangeSlider` |
| 3 | **Candidate Names** | `Slider`, `RangeSlider` |
| 4 | **Primary Taxonomy Category** | `CAT-009` *(Ref: `CAT-009`)* |
| 5 | **Existing Scope Classification** | `CAND-044`=`IN_SCOPE`; `CAND-045`=`NEEDS_DECISION` |
| 6 | **Existing Provenance** | `CAND-044`=`PROPOSED`; `CAND-045`=`PROPOSED` |
| 7 | **Existing Architecture Classification** | `CAND-044`=`HEADLESS_AND_STYLED`; `CAND-045`=`HEADLESS_AND_STYLED` |
| 8 | **Existing Platform Classification** | `CAND-044`=`SHARED_CONTRACT_WEB_NATIVE`; `CAND-045`=`SHARED_CONTRACT_WEB_NATIVE` |
| 9 | **Source Evidence** | `EVRA-DOC-123` Sec. 2.3 *(Reqs verified: `FR-009`, `NFR-025`, `A11Y-004`, `A11Y-005`, `PLR-008`)* |
| 10 | **Architectural Constraints** | `EVRA-ADR-001` (no cycles), `EVRA-ADR-003` (3 tiers), `EVRA-DOC-151` (platform), `EVRA-DOC-180` (1 owner / `CAT-001`–`050`) |
| 11 | **Duplicate / Boundary Concern** | Strict TS overload contract (`RangeSlider` vs. `Slider`) |
| 12 | **Resolution Alternatives** | `MERGE_AS_ALIAS` (`Slider` with strict discriminated TS overloads `SingleSliderProps \| RangeSliderProps`) \| `KEEP_SEPARATE` |
| 13 | **Recommended Outcome** | `MERGE_AS_ALIAS` -> `CAND-044` `Slider` (Strict TS Overloads) *(Independent Review Outcome preserved: `ACCEPT_WITH_MODIFICATION`)* |
| 14 | **Technical Rationale** | Track geometry & gesture math match, **conditioned on** strict discriminated TS overloads (`range?: false` scalar vs. `range: true` tuple `[number, number]`) preventing unsound union narrowing under `skipLibCheck: false` (`NFR-025`, `M2231-FND-003`). |
| 15 | **Consumer API Impact** | Overloaded `<Slider value={n} onChange={(v: number) => ...}>` vs `<Slider range value={[a,b]} onChange={(v: [number, number]) => ...}>`. |
| 16 | **Web Implementation Implications** | Pointer capture + keyboard arrow/Home/End/PageUp per thumb. |
| 17 | **Native Implementation Implications** | RN Gesture/Responder pan handling per thumb. |
| 18 | **Accessibility Implications (`WCAG 2.2 AA`)** | Multi-thumb `role='slider'` (`aria-valuenow`/`valuemin`/`valuemax`). |
| 19 | **Testing Implications** | Validates compile-time TS strictness + touch/keyboard tests. |
| 20 | **Scope & Release Implications** | Consolidates `CAND-045` into `CAND-044` (`IN_SCOPE`). *(Blocks `M2.2.4` IDs: `Yes`)* |
| 21 | **Required Maintainer Ruling** | Explicit Maintainer selection between alternatives on `DEC-M223-Q08` |
| 22 | **Final Decision Status** | **`PENDING_MAINTAINER_DECISION`** |
| 23 | **Decision Provenance** | `RECONCILED_M2231_PROPOSAL` *(Maintainer ruling pending)* |

### `Q-M22-009` (`Option`, `Select`) — Independent Review: `REQUIRES_MAINTAINER_CLARIFICATION`

| Field # | Attribute | Recorded Evidence / Reconciled Analysis |
|---:|---|---|
| 1 | **Question ID** | `Q-M22-009` |
| 2 | **Affected Candidate IDs** | `CAND-053` `Option` *(used by `CAND-052`/`054`/`055`)* |
| 3 | **Candidate Names** | `Option`, `Select` |
| 4 | **Primary Taxonomy Category** | `CAT-011` *(Ref: `CAT-011`)* |
| 5 | **Existing Scope Classification** | `CAND-053`=`NEEDS_DECISION`; `CAND-052`=`IN_SCOPE` |
| 6 | **Existing Provenance** | `CAND-053`=`SOURCE_DERIVED`; `CAND-052`=`SOURCE_DERIVED` |
| 7 | **Existing Architecture Classification** | `CAND-053`=`HEADLESS_AND_STYLED`; `CAND-052`=`HEADLESS_AND_STYLED` |
| 8 | **Existing Platform Classification** | `CAND-053`=`SHARED_CONTRACT_WEB_NATIVE`; `CAND-052`=`SHARED_CONTRACT_WEB_NATIVE` |
| 9 | **Source Evidence** | `SRC-003` L569 (`Option`), `EVRA-DOC-130` L53, `EVRA-DOC-183` Sec. 3 *(Reqs verified: `FR-009`, `A11Y-004`)* |
| 10 | **Architectural Constraints** | `EVRA-ADR-001` (no cycles), `EVRA-ADR-003` (3 tiers), `EVRA-DOC-151` (platform), `EVRA-DOC-180` (1 owner / `CAT-001`–`050`) |
| 11 | **Duplicate / Boundary Concern** | Shared child vs. per-root identity (`Option` across `Select`, `Autocomplete`, `Combobox`) |
| 12 | **Resolution Alternatives** | `KEEP_SEPARATE` (shared standalone `Option`) \| `COMPOUND_SUBCOMPONENT` (per-root) |
| 13 | **Recommended Outcome** | `REQUIRES_MAINTAINER_CLARIFICATION` (Proposed: `KEEP_SEPARATE`) *(Independent Review Outcome preserved: `REQUIRES_MAINTAINER_CLARIFICATION`)* |
| 14 | **Technical Rationale** | `SRC-003` L569 names `Option` shared across 3 pickers vs. parent-bound subcomponent Context isolation (`EVRA-DOC-180` Sec. `1`); Maintainer ruling required. |
| 15 | **Consumer API Impact** | Export `<Option value>` cleanly OR bind `<Select.Option>`/`<Combobox.Option>`. |
| 16 | **Web Implementation Implications** | Renders `role='option'` with `aria-selected`/`aria-disabled`. |
| 17 | **Native Implementation Implications** | Renders touchable list item with `accessibilityState={{ selected }}`. |
| 18 | **Accessibility Implications (`WCAG 2.2 AA`)** | Consistent active-descendant / roving selection semantics. |
| 19 | **Testing Implications** | Tests `Option` once vs. per-picker harness. |
| 20 | **Scope & Release Implications** | Promotes `CAND-053` to `IN_SCOPE` standalone (`KEEP_SEPARATE`) vs parent-owned. *(Blocks `M2.2.4` IDs: `Yes`)* |
| 21 | **Required Maintainer Ruling** | Explicit Maintainer selection between alternatives on `DEC-M223-Q09` |
| 22 | **Final Decision Status** | **`PENDING_MAINTAINER_DECISION`** |
| 23 | **Decision Provenance** | `RECONCILED_M2231_PROPOSAL` *(Maintainer ruling pending)* |

### `Q-M22-010` (`Autocomplete`, `Combobox`) — Independent Review: `ACCEPT_RECOMMENDATION`

| Field # | Attribute | Recorded Evidence / Reconciled Analysis |
|---:|---|---|
| 1 | **Question ID** | `Q-M22-010` |
| 2 | **Affected Candidate IDs** | `CAND-054` `Autocomplete`, `CAND-055` `Combobox` |
| 3 | **Candidate Names** | `Autocomplete`, `Combobox` |
| 4 | **Primary Taxonomy Category** | `CAT-011` *(Ref: `CAT-011`)* |
| 5 | **Existing Scope Classification** | `CAND-054`=`IN_SCOPE`; `CAND-055`=`IN_SCOPE` |
| 6 | **Existing Provenance** | `CAND-054`=`SOURCE_DERIVED`; `CAND-055`=`SOURCE_DERIVED` |
| 7 | **Existing Architecture Classification** | `CAND-054`=`HEADLESS_AND_STYLED`; `CAND-055`=`HEADLESS_AND_STYLED` |
| 8 | **Existing Platform Classification** | `CAND-054`=`SHARED_CONTRACT_WEB_NATIVE`; `CAND-055`=`SHARED_CONTRACT_WEB_NATIVE` |
| 9 | **Source Evidence** | `SRC-003` L570 (`Autocomplete`), L679 (`Combobox`), `EVRA-DOC-130` L54, L74 *(Reqs verified: `FR-009`, `A11Y-004`, `A11Y-005`)* |
| 10 | **Architectural Constraints** | `EVRA-ADR-001` (no cycles), `EVRA-ADR-003` (3 tiers), `EVRA-DOC-151` (platform), `EVRA-DOC-180` (1 owner / `CAT-001`–`050`) |
| 11 | **Duplicate / Boundary Concern** | Composite layering (`Autocomplete` vs. `Combobox`) |
| 12 | **Resolution Alternatives** | `KEEP_SEPARATE` (strict `Combobox` base + `Autocomplete` layer) \| `MERGE_AS_ALIAS` |
| 13 | **Recommended Outcome** | `KEEP_SEPARATE` (`Combobox` base + `Autocomplete` convenience) *(Independent Review Outcome preserved: `ACCEPT_RECOMMENDATION`)* |
| 14 | **Technical Rationale** | Both `Autocomplete` (`L570`) & `Combobox` (`L679`) appear verbatim in `SRC-003`; confirming explicit layering (`Blocks M2.2.4 = Yes` for spec contract binding, `M2231-FND-005`) prevents diverging state machines. |
| 15 | **Consumer API Impact** | `Combobox` owns trigger/input/listbox; `Autocomplete` layers async filtering. |
| 16 | **Web Implementation Implications** | Shares single `role='combobox'` / `aria-controls` hook. |
| 17 | **Native Implementation Implications** | Shares `@evra-ui/core` selection state with RN dropdown sheet. |
| 18 | **Accessibility Implications (`WCAG 2.2 AA`)** | Unified APG Combobox keyboard & announcement pattern. |
| 19 | **Testing Implications** | Strict delegation ensures zero diverging ARIA logic. |
| 20 | **Scope & Release Implications** | Retains both `CAND-054` & `CAND-055` (`IN_SCOPE`). *(Blocks `M2.2.4` IDs: `Yes`)* |
| 21 | **Required Maintainer Ruling** | Explicit Maintainer selection between alternatives on `DEC-M223-Q10` |
| 22 | **Final Decision Status** | **`PENDING_MAINTAINER_DECISION`** |
| 23 | **Decision Provenance** | `RECONCILED_M2231_PROPOSAL` *(Maintainer ruling pending)* |

### `Q-M22-011` (`Select`, `Combobox`, `MultiSelect`) — Independent Review: `ACCEPT_WITH_MODIFICATION`

| Field # | Attribute | Recorded Evidence / Reconciled Analysis |
|---:|---|---|
| 1 | **Question ID** | `Q-M22-011` |
| 2 | **Affected Candidate IDs** | `CAND-052` `Select`, `CAND-055` `Combobox`, `CAND-056` `MultiSelect` |
| 3 | **Candidate Names** | `Select`, `Combobox`, `MultiSelect` |
| 4 | **Primary Taxonomy Category** | `CAT-011` *(Ref: `CAT-011`)* |
| 5 | **Existing Scope Classification** | `CAND-052`=`IN_SCOPE`; `CAND-055`=`IN_SCOPE`; `CAND-056`=`NEEDS_DECISION` |
| 6 | **Existing Provenance** | `CAND-052`=`SOURCE_DERIVED`; `CAND-055`=`SOURCE_DERIVED`; `CAND-056`=`PROPOSED` |
| 7 | **Existing Architecture Classification** | `CAND-052`=`HEADLESS_AND_STYLED`; `CAND-055`=`HEADLESS_AND_STYLED`; `CAND-056`=`HEADLESS_AND_STYLED` |
| 8 | **Existing Platform Classification** | `CAND-052`=`SHARED_CONTRACT_WEB_NATIVE`; `CAND-055`=`SHARED_CONTRACT_WEB_NATIVE`; `CAND-056`=`SHARED_CONTRACT_WEB_NATIVE` |
| 9 | **Source Evidence** | `EVRA-DOC-123` Sec. 2.5 *(Reqs verified: `FR-009`, `A11Y-004`)* |
| 10 | **Architectural Constraints** | `EVRA-ADR-001` (no cycles), `EVRA-ADR-003` (3 tiers), `EVRA-DOC-151` (platform), `EVRA-DOC-180` (1 owner / `CAT-001`–`050`) |
| 11 | **Duplicate / Boundary Concern** | Deterministic target for `MultiSelect` (`Select` vs. `Combobox`) |
| 12 | **Resolution Alternatives** | `MERGE_AS_ALIAS` -> `CAND-052` `Select` (`multiple` prop) \| `KEEP_SEPARATE` |
| 13 | **Recommended Outcome** | `MERGE_AS_ALIAS` -> `CAND-052` `Select` *(Independent Review Outcome preserved: `ACCEPT_WITH_MODIFICATION`)* |
| 14 | **Technical Rationale** | Consolidates `MultiSelect` deterministically into `CAND-052 Select multiple` (`M2231-FND-002`); `Combobox` separately handles searchable multi-token pickers cleanly. |
| 15 | **Consumer API Impact** | `<Select multiple renderValue>` replaces standalone `MultiSelect`. |
| 16 | **Web Implementation Implications** | `aria-multiselectable='true'` + Backspace chip removal. |
| 17 | **Native Implementation Implications** | RN modal/bottom-sheet multi-check list + chip row. |
| 18 | **Accessibility Implications (`WCAG 2.2 AA`)** | Announces selection count & chip removal cleanly. |
| 19 | **Testing Implications** | Shares all `Select` popup positioning/dismiss tests. |
| 20 | **Scope & Release Implications** | Merges `CAND-056` deterministically into `CAND-052` (`IN_SCOPE`). *(Blocks `M2.2.4` IDs: `Yes`)* |
| 21 | **Required Maintainer Ruling** | Explicit Maintainer selection between alternatives on `DEC-M223-Q11` |
| 22 | **Final Decision Status** | **`PENDING_MAINTAINER_DECISION`** |
| 23 | **Decision Provenance** | `RECONCILED_M2231_PROPOSAL` *(Maintainer ruling pending)* |

### `Q-M22-012` (`FileUpload`, `Dropzone`, `FileInput`, `FileAttachmentItem`) — Independent Review: `ACCEPT_RECOMMENDATION`

| Field # | Attribute | Recorded Evidence / Reconciled Analysis |
|---:|---|---|
| 1 | **Question ID** | `Q-M22-012` |
| 2 | **Affected Candidate IDs** | `CAND-062` `FileUpload`, `CAND-063` `Dropzone`, `CAND-064` `FileInput`, `CAND-065` `FileAttachmentItem` |
| 3 | **Candidate Names** | `FileUpload`, `Dropzone`, `FileInput`, `FileAttachmentItem` |
| 4 | **Primary Taxonomy Category** | `CAT-013` *(Ref: `CAT-013`)* |
| 5 | **Existing Scope Classification** | `CAND-062`=`IN_SCOPE`; `CAND-063`=`IN_SCOPE`; `CAND-064`=`NEEDS_DECISION`; `CAND-065`=`NEEDS_DECISION` |
| 6 | **Existing Provenance** | `CAND-062`=`SOURCE_DERIVED`; `CAND-063`=`SOURCE_DERIVED`; `CAND-064`=`PROPOSED`; `CAND-065`=`PROPOSED` |
| 7 | **Existing Architecture Classification** | `CAND-062`=`HEADLESS_AND_STYLED`; `CAND-063`=`HEADLESS_AND_STYLED`; `CAND-064`=`STYLED_WITH_BASIC_BEHAVIOR`; `CAND-065`=`STYLED_WITH_BASIC_BEHAVIOR` |
| 8 | **Existing Platform Classification** | `CAND-062`=`WEB_PRIMARY_NATIVE_ADAPTED`; `CAND-063`=`WEB_PRIMARY_NATIVE_ADAPTED`; `CAND-064`=`WEB_PRIMARY_NATIVE_ADAPTED`; `CAND-065`=`SHARED_CONTRACT_WEB_NATIVE` |
| 9 | **Source Evidence** | `SRC-003` L575 (`FileUpload`, `Dropzone`), `EVRA-DOC-123` Sec. 2.7 *(Reqs verified: `FR-009`, `PLR-009`, `CBR-011` (`PROPOSED`))* |
| 10 | **Architectural Constraints** | `EVRA-ADR-001` (no cycles), `EVRA-ADR-003` (3 tiers), `EVRA-DOC-151` (platform), `EVRA-DOC-180` (1 owner / `CAT-001`–`050`) |
| 11 | **Duplicate / Boundary Concern** | Picker & child boundary (`FileUpload`, `Dropzone`, `FileInput`, `FileAttachmentItem`) |
| 12 | **Resolution Alternatives** | `KEEP_SEPARATE` (`FileUpload`, `Dropzone`) + `MERGE_AS_ALIAS` (`FileInput` -> `FileUpload`) + `COMPOUND_SUBCOMPONENT` (`FileAttachmentItem` -> `FileUpload`) |
| 13 | **Recommended Outcome** | `KEEP_SEPARATE` (`FileUpload`, `Dropzone`) + `MERGE`/`SUBCOMPONENT` *(Independent Review Outcome preserved: `ACCEPT_RECOMMENDATION`)* |
| 14 | **Technical Rationale** | `FileUpload` & `Dropzone` match `SRC-003` L575 (`Q-021` Wave 3); compact trigger folds into `CAND-062` `FileUpload` & `CAND-065` is parent-owned child (`M2231-FND-006` fixes `CBR-011` (`PROPOSED`) qualifier). |
| 15 | **Consumer API Impact** | `FileUpload` (`variant='compact'`) owns `<FileUpload.Item>`; `Dropzone` standalone. |
| 16 | **Web Implementation Implications** | Web `<input type='file'>` & drag-and-drop dataTransfer events. |
| 17 | **Native Implementation Implications** | Expo `DocumentPicker`/`ImagePicker` adapter boundary (`WEB_PRIMARY_NATIVE_ADAPTED`). |
| 18 | **Accessibility Implications (`WCAG 2.2 AA`)** | Keyboard file-picker activation + live upload status updates. |
| 19 | **Testing Implications** | Focuses heavy `Q-021` file tests on 2 canonical roots. |
| 20 | **Scope & Release Implications** | `CAND-064` merged; `CAND-065` subcomponent of `CAND-062`; `CAND-062`/`063` stay scoped cleanly. *(Blocks `M2.2.4` IDs: `Yes`)* |
| 21 | **Required Maintainer Ruling** | Explicit Maintainer selection between alternatives on `DEC-M223-Q12` |
| 22 | **Final Decision Status** | **`PENDING_MAINTAINER_DECISION`** |
| 23 | **Decision Provenance** | `RECONCILED_M2231_PROPOSAL` *(Maintainer ruling pending)* |

### `Q-M22-013` (`PinInput`, `OtpInput`) — Independent Review: `ACCEPT_RECOMMENDATION`

| Field # | Attribute | Recorded Evidence / Reconciled Analysis |
|---:|---|---|
| 1 | **Question ID** | `Q-M22-013` |
| 2 | **Affected Candidate IDs** | `CAND-066` `PinInput`, `CAND-067` `OtpInput` |
| 3 | **Candidate Names** | `PinInput`, `OtpInput` |
| 4 | **Primary Taxonomy Category** | `CAT-014` *(Ref: `CAT-014`)* |
| 5 | **Existing Scope Classification** | `CAND-066`=`PROPOSED`; `CAND-067`=`NEEDS_DECISION` |
| 6 | **Existing Provenance** | `CAND-066`=`PROPOSED`; `CAND-067`=`PROPOSED` |
| 7 | **Existing Architecture Classification** | `CAND-066`=`HEADLESS_AND_STYLED`; `CAND-067`=`HEADLESS_AND_STYLED` |
| 8 | **Existing Platform Classification** | `CAND-066`=`SHARED_CONTRACT_WEB_NATIVE`; `CAND-067`=`SHARED_CONTRACT_WEB_NATIVE` |
| 9 | **Source Evidence** | `EVRA-DOC-123` Sec. 2.8 *(Reqs verified: `FR-009`, `A11Y-005`)* |
| 10 | **Architectural Constraints** | `EVRA-ADR-001` (no cycles), `EVRA-ADR-003` (3 tiers), `EVRA-DOC-151` (platform), `EVRA-DOC-180` (1 owner / `CAT-001`–`050`) |
| 11 | **Duplicate / Boundary Concern** | Synonym collision `M22-FND-004` (`PinInput` vs. `OtpInput`) |
| 12 | **Resolution Alternatives** | `MERGE_AS_ALIAS` (`OtpInput` -> `CAND-066` `PinInput`) \| `KEEP_SEPARATE` |
| 13 | **Recommended Outcome** | `MERGE_AS_ALIAS` -> `CAND-066` `PinInput` *(Independent Review Outcome preserved: `ACCEPT_RECOMMENDATION`)* |
| 14 | **Technical Rationale** | Segmented character boxes, paste splitting, and Backspace focus retreat are identical; only `autocomplete='one-time-code'` differs. |
| 15 | **Consumer API Impact** | Canonical `PinInput` (`otp`, `autoComplete='one-time-code'`, `mask`). |
| 16 | **Web Implementation Implications** | Per-cell `<input inputMode>` + `one-time-code` autofill. |
| 17 | **Native Implementation Implications** | RN segmented `TextInput` with `textContentType='oneTimeCode'`. |
| 18 | **Accessibility Implications (`WCAG 2.2 AA`)** | Group `aria-label` + `Digit 1 of N` announcement. |
| 19 | **Testing Implications** | Halves segmented focus/paste edge-case matrix. |
| 20 | **Scope & Release Implications** | Consolidates `CAND-067` into `CAND-066` (`PROPOSED` pending Maintainer scope ruling). *(Blocks `M2.2.4` IDs: `Yes`)* |
| 21 | **Required Maintainer Ruling** | Explicit Maintainer selection between alternatives on `DEC-M223-Q13` |
| 22 | **Final Decision Status** | **`PENDING_MAINTAINER_DECISION`** |
| 23 | **Decision Provenance** | `RECONCILED_M2231_PROPOSAL` *(Maintainer ruling pending)* |

### `Q-M22-014` (`Menu`, `DropdownMenu`) — Independent Review: `ACCEPT_RECOMMENDATION`

| Field # | Attribute | Recorded Evidence / Reconciled Analysis |
|---:|---|---|
| 1 | **Question ID** | `Q-M22-014` |
| 2 | **Affected Candidate IDs** | `CAND-078` `Menu`, `CAND-080` `DropdownMenu` |
| 3 | **Candidate Names** | `Menu`, `DropdownMenu` |
| 4 | **Primary Taxonomy Category** | `CAT-017` *(Ref: `CAT-017`)* |
| 5 | **Existing Scope Classification** | `CAND-078`=`IN_SCOPE`; `CAND-080`=`NEEDS_DECISION` |
| 6 | **Existing Provenance** | `CAND-078`=`SOURCE_DERIVED`; `CAND-080`=`PROPOSED` |
| 7 | **Existing Architecture Classification** | `CAND-078`=`HEADLESS_AND_STYLED`; `CAND-080`=`HEADLESS_AND_STYLED` |
| 8 | **Existing Platform Classification** | `CAND-078`=`SHARED_CONTRACT_WEB_NATIVE`; `CAND-080`=`SHARED_CONTRACT_WEB_NATIVE` |
| 9 | **Source Evidence** | `SRC-003` L679 (`Menu`), `EVRA-DOC-130` L75 *(Reqs verified: `FR-008`, `A11Y-004`, `A11Y-005`)* |
| 10 | **Architectural Constraints** | `EVRA-ADR-001` (no cycles), `EVRA-ADR-003` (3 tiers), `EVRA-DOC-151` (platform), `EVRA-DOC-180` (1 owner / `CAT-001`–`050`) |
| 11 | **Duplicate / Boundary Concern** | Synonym collision `M22-FND-005` (`Menu` vs. `DropdownMenu`) |
| 12 | **Resolution Alternatives** | `DEPRECATE_ALIAS` (`DropdownMenu` pre-v1 retired -> `CAND-078` `Menu`) \| `KEEP_SEPARATE` |
| 13 | **Recommended Outcome** | `DEPRECATE_ALIAS` -> `CAND-078` `Menu` *(Independent Review Outcome preserved: `ACCEPT_RECOMMENDATION`)* |
| 14 | **Technical Rationale** | `SRC-003` L679 (`EVRA-DOC-130` L75) anchors `Menu`; `DropdownMenu` duplicates trigger/list popup root and is retired pre-v1 (`M2231-FND-005`). |
| 15 | **Consumer API Impact** | Canonical `Menu` (`Menu.Trigger`, `Menu.Item`) alongside `ContextMenu`. |
| 16 | **Web Implementation Implications** | APG `role='menu'`/`menuitem` roving tabindex + typeahead. |
| 17 | **Native Implementation Implications** | RN ActionSheet / modal menu list with native focus return. |
| 18 | **Accessibility Implications (`WCAG 2.2 AA`)** | Single APG menu keyboard state machine prevents focus leaks. |
| 19 | **Testing Implications** | Eliminates duplicate menu popup tests. |
| 20 | **Scope & Release Implications** | Retires `CAND-080` pre-v1 under `CAND-078` (`IN_SCOPE`). *(Blocks `M2.2.4` IDs: `Yes`)* |
| 21 | **Required Maintainer Ruling** | Explicit Maintainer selection between alternatives on `DEC-M223-Q14` |
| 22 | **Final Decision Status** | **`PENDING_MAINTAINER_DECISION`** |
| 23 | **Decision Provenance** | `RECONCILED_M2231_PROPOSAL` *(Maintainer ruling pending)* |

### `Q-M22-015` (`Badge`, `StatusDot`) — Independent Review: `ACCEPT_RECOMMENDATION`

| Field # | Attribute | Recorded Evidence / Reconciled Analysis |
|---:|---|---|
| 1 | **Question ID** | `Q-M22-015` |
| 2 | **Affected Candidate IDs** | `CAND-084` `Badge`, `CAND-085` `StatusDot` |
| 3 | **Candidate Names** | `Badge`, `StatusDot` |
| 4 | **Primary Taxonomy Category** | `CAT-018` *(Ref: `CAT-018`)* |
| 5 | **Existing Scope Classification** | `CAND-084`=`IN_SCOPE`; `CAND-085`=`NEEDS_DECISION` |
| 6 | **Existing Provenance** | `CAND-084`=`PROPOSED`; `CAND-085`=`PROPOSED` |
| 7 | **Existing Architecture Classification** | `CAND-084`=`STYLED_ONLY`; `CAND-085`=`STYLED_ONLY` |
| 8 | **Existing Platform Classification** | `CAND-084`=`SHARED_CONTRACT_WEB_NATIVE`; `CAND-085`=`SHARED_CONTRACT_WEB_NATIVE` |
| 9 | **Source Evidence** | `EVRA-DOC-125` Sec. 2.1 *(Reqs verified: `FR-001`, `DTR-003`)* |
| 10 | **Architectural Constraints** | `EVRA-ADR-001` (no cycles), `EVRA-ADR-003` (3 tiers), `EVRA-DOC-151` (platform), `EVRA-DOC-180` (1 owner / `CAT-001`–`050`) |
| 11 | **Duplicate / Boundary Concern** | Micro-variant split (`StatusDot` vs. `Badge`) |
| 12 | **Resolution Alternatives** | `MERGE_AS_ALIAS` (`CAND-085` `StatusDot` -> `CAND-084` `Badge`) \| `KEEP_SEPARATE` |
| 13 | **Recommended Outcome** | `MERGE_AS_ALIAS` -> `CAND-084` `Badge` *(Independent Review Outcome preserved: `ACCEPT_RECOMMENDATION`)* |
| 14 | **Technical Rationale** | A colored status dot shares the exact tone tokens and positioning anchor logic of `Badge` (`CAND-084`). |
| 15 | **Consumer API Impact** | `<Badge variant='dot' tone='success' />` replaces standalone `StatusDot`. |
| 16 | **Web Implementation Implications** | Styled inline/anchored span with CSS Vars. |
| 17 | **Native Implementation Implications** | RN `View` circle styled via `StyleSheet` tokens. |
| 18 | **Accessibility Implications (`WCAG 2.2 AA`)** | Supports optional `aria-label` when conveying status without text. |
| 19 | **Testing Implications** | Zero separate spec overhead. |
| 20 | **Scope & Release Implications** | Merges `CAND-085` into `CAND-084` (`IN_SCOPE`). *(Blocks `M2.2.4` IDs: `Yes`)* |
| 21 | **Required Maintainer Ruling** | Explicit Maintainer selection between alternatives on `DEC-M223-Q15` |
| 22 | **Final Decision Status** | **`PENDING_MAINTAINER_DECISION`** |
| 23 | **Decision Provenance** | `RECONCILED_M2231_PROPOSAL` *(Maintainer ruling pending)* |

### `Q-M22-016` (`Tag`, `Chip`) — Independent Review: `ACCEPT_RECOMMENDATION`

| Field # | Attribute | Recorded Evidence / Reconciled Analysis |
|---:|---|---|
| 1 | **Question ID** | `Q-M22-016` |
| 2 | **Affected Candidate IDs** | `CAND-086` `Tag`, `CAND-087` `Chip` |
| 3 | **Candidate Names** | `Tag`, `Chip` |
| 4 | **Primary Taxonomy Category** | `CAT-018` *(Ref: `CAT-018`)* |
| 5 | **Existing Scope Classification** | `CAND-086`=`NEEDS_DECISION`; `CAND-087`=`NEEDS_DECISION` |
| 6 | **Existing Provenance** | `CAND-086`=`PROPOSED`; `CAND-087`=`PROPOSED` |
| 7 | **Existing Architecture Classification** | `CAND-086`=`STYLED_WITH_BASIC_BEHAVIOR`; `CAND-087`=`STYLED_WITH_BASIC_BEHAVIOR` |
| 8 | **Existing Platform Classification** | `CAND-086`=`SHARED_CONTRACT_WEB_NATIVE`; `CAND-087`=`SHARED_CONTRACT_WEB_NATIVE` |
| 9 | **Source Evidence** | `EVRA-DOC-125` Sec. 2.1, `EVRA-DOC-130` L87 *(Reqs verified: `FR-001`, `FR-009`, `A11Y-004`)* |
| 10 | **Architectural Constraints** | `EVRA-ADR-001` (no cycles), `EVRA-ADR-003` (3 tiers), `EVRA-DOC-151` (platform), `EVRA-DOC-180` (1 owner / `CAT-001`–`050`) |
| 11 | **Duplicate / Boundary Concern** | Semantic & behavioral distinction (`Tag` vs. `Chip`) |
| 12 | **Resolution Alternatives** | `KEEP_SEPARATE` (`Tag` passive/removable vs. `Chip` selectable toggle) \| `MERGE_AS_ALIAS` |
| 13 | **Recommended Outcome** | `KEEP_SEPARATE` *(Independent Review Outcome preserved: `ACCEPT_RECOMMENDATION`)* |
| 14 | **Technical Rationale** | `Tag` is passive/removable metadata label; `Chip` is an interactive selectable/clickable toggle pill (`aria-pressed` / `accessibilityState={{ selected }}`). |
| 15 | **Consumer API Impact** | Distinct props: `Tag` (`onRemove`); `Chip` (`selected`, `onSelectedChange`, `onPress`). |
| 16 | **Web Implementation Implications** | `Tag` = `<span>` + optional remove `<button>`; `Chip` = `<button aria-pressed>`. |
| 17 | **Native Implementation Implications** | `Tag` = non-interactive `View`; `Chip` = `Pressable` + selected state. |
| 18 | **Accessibility Implications (`WCAG 2.2 AA`)** | Prevents mixing static label semantics with toggle-button semantics. |
| 19 | **Testing Implications** | Clearer unit behavior separation vs. overloaded single pill. |
| 20 | **Scope & Release Implications** | Promotes `CAND-086` & `CAND-087` to `IN_SCOPE`. *(Blocks `M2.2.4` IDs: `Yes`)* |
| 21 | **Required Maintainer Ruling** | Explicit Maintainer selection between alternatives on `DEC-M223-Q16` |
| 22 | **Final Decision Status** | **`PENDING_MAINTAINER_DECISION`** |
| 23 | **Decision Provenance** | `RECONCILED_M2231_PROPOSAL` *(Maintainer ruling pending)* |

### `Q-M22-017` (`AspectRatio`, `Image`, `MediaFrame`) — Independent Review: `ACCEPT_WITH_MODIFICATION`

| Field # | Attribute | Recorded Evidence / Reconciled Analysis |
|---:|---|---|
| 1 | **Question ID** | `Q-M22-017` |
| 2 | **Affected Candidate IDs** | `CAND-008` `AspectRatio`, `CAND-099` `Image`, `CAND-102` `MediaFrame` |
| 3 | **Candidate Names** | `AspectRatio`, `Image`, `MediaFrame` |
| 4 | **Primary Taxonomy Category** | `CAT-022` *(Ref: `CAT-022`, `CAT-001`)* |
| 5 | **Existing Scope Classification** | `CAND-008`=`PROPOSED`; `CAND-099`=`IN_SCOPE`; `CAND-102`=`NEEDS_DECISION` |
| 6 | **Existing Provenance** | `CAND-008`=`PROPOSED`; `CAND-099`=`SOURCE_DERIVED`; `CAND-102`=`PROPOSED` |
| 7 | **Existing Architecture Classification** | `CAND-008`=`STYLED_ONLY`; `CAND-099`=`STYLED_WITH_BASIC_BEHAVIOR`; `CAND-102`=`STYLED_ONLY` |
| 8 | **Existing Platform Classification** | `CAND-008`=`SHARED_CONTRACT_WEB_NATIVE`; `CAND-099`=`SHARED_CONTRACT_WEB_NATIVE`; `CAND-102`=`SHARED_CONTRACT_WEB_NATIVE` |
| 9 | **Source Evidence** | `SRC-003` L576 (`Image`), `EVRA-DOC-125` Sec. 2.5 *(Reqs verified: `FR-001`, `A11Y-001`)* |
| 10 | **Architectural Constraints** | `EVRA-ADR-001` (no cycles), `EVRA-ADR-003` (3 tiers), `EVRA-DOC-151` (platform), `EVRA-DOC-180` (1 owner / `CAT-001`–`050`) |
| 11 | **Duplicate / Boundary Concern** | Deterministic media owner (`MediaFrame` -> `CAND-099` `Image`) |
| 12 | **Resolution Alternatives** | `MERGE_AS_ALIAS` -> `CAND-099` `Image` (`caption` slot) \| `KEEP_SEPARATE` |
| 13 | **Recommended Outcome** | `MERGE_AS_ALIAS` -> `CAND-099` `Image` *(Independent Review Outcome preserved: `ACCEPT_WITH_MODIFICATION`)* |
| 14 | **Technical Rationale** | Eliminates cross-category dual target (`M2231-FND-002`): semantic `<figure>`/`<figcaption>` captioning belongs on `CAND-099 Image` (composed externally with `AspectRatio` when constrained). |
| 15 | **Consumer API Impact** | `<Image caption='...' />` owns figure semantics without dual ownership. |
| 16 | **Web Implementation Implications** | Semantic `<figure>` / `<figcaption>` markup when caption present. |
| 17 | **Native Implementation Implications** | RN `View` wrapper over `Image` + caption `<Text>`. |
| 18 | **Accessibility Implications (`WCAG 2.2 AA`)** | Associates `aria-labelledby`/`figcaption` cleanly. |
| 19 | **Testing Implications** | Avoids a 3rd media layout spec. |
| 20 | **Scope & Release Implications** | Merges `CAND-102` deterministically into `CAND-099` (`IN_SCOPE`). *(Blocks `M2.2.4` IDs: `Yes`)* |
| 21 | **Required Maintainer Ruling** | Explicit Maintainer selection between alternatives on `DEC-M223-Q17` |
| 22 | **Final Decision Status** | **`PENDING_MAINTAINER_DECISION`** |
| 23 | **Decision Provenance** | `RECONCILED_M2231_PROPOSAL` *(Maintainer ruling pending)* |

### `Q-M22-018` (`Alert`, `Callout`) — Independent Review: `ACCEPT_RECOMMENDATION`

| Field # | Attribute | Recorded Evidence / Reconciled Analysis |
|---:|---|---|
| 1 | **Question ID** | `Q-M22-018` |
| 2 | **Affected Candidate IDs** | `CAND-110` `Alert`, `CAND-112` `Callout` |
| 3 | **Candidate Names** | `Alert`, `Callout` |
| 4 | **Primary Taxonomy Category** | `CAT-024` *(Ref: `CAT-024`)* |
| 5 | **Existing Scope Classification** | `CAND-110`=`IN_SCOPE`; `CAND-112`=`NEEDS_DECISION` |
| 6 | **Existing Provenance** | `CAND-110`=`PROPOSED`; `CAND-112`=`PROPOSED` |
| 7 | **Existing Architecture Classification** | `CAND-110`=`STYLED_WITH_BASIC_BEHAVIOR`; `CAND-112`=`STYLED_ONLY` |
| 8 | **Existing Platform Classification** | `CAND-110`=`SHARED_CONTRACT_WEB_NATIVE`; `CAND-112`=`SHARED_CONTRACT_WEB_NATIVE` |
| 9 | **Source Evidence** | `EVRA-DOC-126` Sec. 2.1 *(Reqs verified: `FR-001`, `A11Y-020`)* |
| 10 | **Architectural Constraints** | `EVRA-ADR-001` (no cycles), `EVRA-ADR-003` (3 tiers), `EVRA-DOC-151` (platform), `EVRA-DOC-180` (1 owner / `CAT-001`–`050`) |
| 11 | **Duplicate / Boundary Concern** | Notice overlap (`Callout` vs. `Alert`) |
| 12 | **Resolution Alternatives** | `MERGE_AS_ALIAS` (`Callout` -> `CAND-110` `Alert`) \| `KEEP_SEPARATE` |
| 13 | **Recommended Outcome** | `MERGE_AS_ALIAS` -> `CAND-110` `Alert` *(Independent Review Outcome preserved: `ACCEPT_RECOMMENDATION`)* |
| 14 | **Technical Rationale** | `Callout` shares identical icon/title/description anatomy & severity tokens with `Alert` (`live={false}` handles static editorial boxes). |
| 15 | **Consumer API Impact** | Single `Alert` (`role='alert'\|'status'\|'note'`, `live` prop). |
| 16 | **Web Implementation Implications** | CSS Modules severity & accent-border variants. |
| 17 | **Native Implementation Implications** | RN `StyleSheet` banner card. |
| 18 | **Accessibility Implications (`WCAG 2.2 AA`)** | Avoids redundant live-region vs. static notice confusion via explicit `live` prop. |
| 19 | **Testing Implications** | Single test suite for severity announcements. |
| 20 | **Scope & Release Implications** | Merges `CAND-112` into `CAND-110` (`IN_SCOPE`). *(Blocks `M2.2.4` IDs: `Yes`)* |
| 21 | **Required Maintainer Ruling** | Explicit Maintainer selection between alternatives on `DEC-M223-Q18` |
| 22 | **Final Decision Status** | **`PENDING_MAINTAINER_DECISION`** |
| 23 | **Decision Provenance** | `RECONCILED_M2231_PROPOSAL` *(Maintainer ruling pending)* |

### `Q-M22-019` (`Toast`, `Snackbar`) — Independent Review: `ACCEPT_RECOMMENDATION`

| Field # | Attribute | Recorded Evidence / Reconciled Analysis |
|---:|---|---|
| 1 | **Question ID** | `Q-M22-019` |
| 2 | **Affected Candidate IDs** | `CAND-113` `Toast`, `CAND-114` `Snackbar` |
| 3 | **Candidate Names** | `Toast`, `Snackbar` |
| 4 | **Primary Taxonomy Category** | `CAT-025` *(Ref: `CAT-025`)* |
| 5 | **Existing Scope Classification** | `CAND-113`=`IN_SCOPE`; `CAND-114`=`NEEDS_DECISION` |
| 6 | **Existing Provenance** | `CAND-113`=`PROPOSED`; `CAND-114`=`PROPOSED` |
| 7 | **Existing Architecture Classification** | `CAND-113`=`HEADLESS_AND_STYLED`; `CAND-114`=`HEADLESS_AND_STYLED` |
| 8 | **Existing Platform Classification** | `CAND-113`=`SHARED_CONTRACT_WEB_NATIVE`; `CAND-114`=`SHARED_CONTRACT_WEB_NATIVE` |
| 9 | **Source Evidence** | `EVRA-DOC-126` Sec. 2.2 *(Reqs verified: `FR-008`, `A11Y-012`, `A11Y-020`)* |
| 10 | **Architectural Constraints** | `EVRA-ADR-001` (no cycles), `EVRA-ADR-003` (3 tiers), `EVRA-DOC-151` (platform), `EVRA-DOC-180` (1 owner / `CAT-001`–`050`) |
| 11 | **Duplicate / Boundary Concern** | Synonym collision `M22-FND-006` (`Toast` vs. `Snackbar`) |
| 12 | **Resolution Alternatives** | `DEPRECATE_ALIAS` (`Snackbar` pre-v1 retired -> `CAND-113` `Toast`) \| `KEEP_SEPARATE` |
| 13 | **Recommended Outcome** | `DEPRECATE_ALIAS` -> `CAND-113` `Toast` *(Independent Review Outcome preserved: `ACCEPT_RECOMMENDATION`)* |
| 14 | **Technical Rationale** | Both own transient notification queues & live-region timers; two managers conflict at app root; `Snackbar` retired pre-v1 (`M2231-FND-005`). |
| 15 | **Consumer API Impact** | Canonical `Toast` supporting bottom-center snackbar `placement`. |
| 16 | **Web Implementation Implications** | Shared `ToastProvider` + `aria-live` region (`A11Y-020`). |
| 17 | **Native Implementation Implications** | RN animated overlay banner + `AccessibilityInfo.announceForAccessibility`. |
| 18 | **Accessibility Implications (`WCAG 2.2 AA`)** | Prevents duplicate overlapping screen-reader live regions. |
| 19 | **Testing Implications** | Halves queue/timer testing matrix. |
| 20 | **Scope & Release Implications** | Retires `CAND-114` pre-v1 under `CAND-113` (`IN_SCOPE`). *(Blocks `M2.2.4` IDs: `Yes`)* |
| 21 | **Required Maintainer Ruling** | Explicit Maintainer selection between alternatives on `DEC-M223-Q19` |
| 22 | **Final Decision Status** | **`PENDING_MAINTAINER_DECISION`** |
| 23 | **Decision Provenance** | `RECONCILED_M2231_PROPOSAL` *(Maintainer ruling pending)* |

### `Q-M22-020` (`Progress`, `ProgressBar`, `CircularProgress`) — Independent Review: `ACCEPT_RECOMMENDATION`

| Field # | Attribute | Recorded Evidence / Reconciled Analysis |
|---:|---|---|
| 1 | **Question ID** | `Q-M22-020` |
| 2 | **Affected Candidate IDs** | `CAND-118` `Progress`, `CAND-119` `ProgressBar`, `CAND-120` `CircularProgress` |
| 3 | **Candidate Names** | `Progress`, `ProgressBar`, `CircularProgress` |
| 4 | **Primary Taxonomy Category** | `CAT-026` *(Ref: `CAT-026`)* |
| 5 | **Existing Scope Classification** | `CAND-118`=`IN_SCOPE`; `CAND-119`=`NEEDS_DECISION`; `CAND-120`=`NEEDS_DECISION` |
| 6 | **Existing Provenance** | `CAND-118`=`SOURCE_DERIVED`; `CAND-119`=`PROPOSED`; `CAND-120`=`PROPOSED` |
| 7 | **Existing Architecture Classification** | `CAND-118`=`STYLED_WITH_BASIC_BEHAVIOR`; `CAND-119`=`STYLED_WITH_BASIC_BEHAVIOR`; `CAND-120`=`STYLED_WITH_BASIC_BEHAVIOR` |
| 8 | **Existing Platform Classification** | `CAND-118`=`SHARED_CONTRACT_WEB_NATIVE`; `CAND-119`=`SHARED_CONTRACT_WEB_NATIVE`; `CAND-120`=`SHARED_CONTRACT_WEB_NATIVE` |
| 9 | **Source Evidence** | `SRC-003` L575 (`Progress`), `EVRA-DOC-130` L64 *(Reqs verified: `FR-001`, `A11Y-019` (`PROPOSED`))* |
| 10 | **Architectural Constraints** | `EVRA-ADR-001` (no cycles), `EVRA-ADR-003` (3 tiers), `EVRA-DOC-151` (platform), `EVRA-DOC-180` (1 owner / `CAT-001`–`050`) |
| 11 | **Duplicate / Boundary Concern** | Variant duplication `M22-FND-007` (`Progress` vs. `ProgressBar` vs. `CircularProgress`) |
| 12 | **Resolution Alternatives** | `MERGE_AS_ALIAS` (variants of `CAND-118` `Progress`) \| `KEEP_SEPARATE` |
| 13 | **Recommended Outcome** | `MERGE_AS_ALIAS` -> `CAND-118` `Progress` *(Independent Review Outcome preserved: `ACCEPT_RECOMMENDATION`)* |
| 14 | **Technical Rationale** | `SRC-003` L575 anchors `Progress`; linear & circular share identical value/min/max/indeterminate clamping. |
| 15 | **Consumer API Impact** | Single `Progress` (`variant='linear' \| 'circular'`). |
| 16 | **Web Implementation Implications** | Semantic `<div role='progressbar'>` (linear bar or SVG ring). |
| 17 | **Native Implementation Implications** | RN Animated `View` bar / SVG ring with `accessibilityRole='progressbar'`. |
| 18 | **Accessibility Implications (`WCAG 2.2 AA`)** | Unified `aria-valuenow`/`valuetext` clamping & reduced-motion handling. |
| 19 | **Testing Implications** | Consolidates 3 specs into 1 `Progress` spec. |
| 20 | **Scope & Release Implications** | Folds `CAND-119`/`120` into `CAND-118` (`IN_SCOPE`). *(Blocks `M2.2.4` IDs: `Yes`)* |
| 21 | **Required Maintainer Ruling** | Explicit Maintainer selection between alternatives on `DEC-M223-Q20` |
| 22 | **Final Decision Status** | **`PENDING_MAINTAINER_DECISION`** |
| 23 | **Decision Provenance** | `RECONCILED_M2231_PROPOSAL` *(Maintainer ruling pending)* |

### `Q-M22-021` (`Popover`, `HoverCard`) — Independent Review: `ACCEPT_RECOMMENDATION`

| Field # | Attribute | Recorded Evidence / Reconciled Analysis |
|---:|---|---|
| 1 | **Question ID** | `Q-M22-021` |
| 2 | **Affected Candidate IDs** | `CAND-126` `Popover`, `CAND-127` `HoverCard` |
| 3 | **Candidate Names** | `Popover`, `HoverCard` |
| 4 | **Primary Taxonomy Category** | `CAT-028` *(Ref: `CAT-028`)* |
| 5 | **Existing Scope Classification** | `CAND-126`=`IN_SCOPE`; `CAND-127`=`NEEDS_DECISION` |
| 6 | **Existing Provenance** | `CAND-126`=`SOURCE_DERIVED`; `CAND-127`=`PROPOSED` |
| 7 | **Existing Architecture Classification** | `CAND-126`=`HEADLESS_AND_STYLED`; `CAND-127`=`HEADLESS_AND_STYLED` |
| 8 | **Existing Platform Classification** | `CAND-126`=`SHARED_CONTRACT_WEB_NATIVE`; `CAND-127`=`WEB_PRIMARY_NATIVE_ADAPTED` |
| 9 | **Source Evidence** | `SRC-003` L569–571 (`Popover`), `EVRA-DOC-151` (`PLR-009`) *(Reqs verified: `FR-008`, `PLR-009`, `A11Y-004`)* |
| 10 | **Architectural Constraints** | `EVRA-ADR-001` (no cycles), `EVRA-ADR-003` (3 tiers), `EVRA-DOC-151` (platform), `EVRA-DOC-180` (1 owner / `CAT-001`–`050`) |
| 11 | **Duplicate / Boundary Concern** | Hover-only accessibility & RN gap (`HoverCard` vs. `Popover`) |
| 12 | **Resolution Alternatives** | `MERGE_AS_ALIAS` (`HoverCard` -> `CAND-126` `Popover trigger='hover'`) \| `KEEP_SEPARATE` |
| 13 | **Recommended Outcome** | `MERGE_AS_ALIAS` -> `CAND-126` `Popover` *(Independent Review Outcome preserved: `ACCEPT_RECOMMENDATION`)* |
| 14 | **Technical Rationale** | Pure hover surfaces violate `WCAG 2.2 AA` `1.4.13` & lack native touch hover; unifying under `Popover` ensures keyboard focus + RN tap fallback. |
| 15 | **Consumer API Impact** | Use `<Popover trigger='hover' />` (focus parity + RN tap/long-press). |
| 16 | **Web Implementation Implications** | Manages hover-intent delays, Esc dismiss (`1.4.13`), and focus-trigger parity. |
| 17 | **Native Implementation Implications** | RN falls back to long-press / tap trigger. |
| 18 | **Accessibility Implications (`WCAG 2.2 AA`)** | Guarantees Esc dismissal, pointer hover persistence, and SR parity. |
| 19 | **Testing Implications** | Eliminates parallel floating positioning/dismiss suites. |
| 20 | **Scope & Release Implications** | Merges `CAND-127` into `CAND-126` (`IN_SCOPE`). *(Blocks `M2.2.4` IDs: `Yes`)* |
| 21 | **Required Maintainer Ruling** | Explicit Maintainer selection between alternatives on `DEC-M223-Q21` |
| 22 | **Final Decision Status** | **`PENDING_MAINTAINER_DECISION`** |
| 23 | **Decision Provenance** | `RECONCILED_M2231_PROPOSAL` *(Maintainer ruling pending)* |

### `Q-M22-022` (`EmptyState`, `ErrorFallback`, `StatusResult`) — Independent Review: `ACCEPT_RECOMMENDATION`

| Field # | Attribute | Recorded Evidence / Reconciled Analysis |
|---:|---|---|
| 1 | **Question ID** | `Q-M22-022` |
| 2 | **Affected Candidate IDs** | `CAND-128` `EmptyState`, `CAND-129` `ErrorFallback`, `CAND-130` `StatusResult` |
| 3 | **Candidate Names** | `EmptyState`, `ErrorFallback`, `StatusResult` |
| 4 | **Primary Taxonomy Category** | `CAT-029` *(Ref: `CAT-029`)* |
| 5 | **Existing Scope Classification** | `CAND-128`=`IN_SCOPE`; `CAND-129`=`IN_SCOPE`; `CAND-130`=`NEEDS_DECISION` |
| 6 | **Existing Provenance** | `CAND-128`=`PROPOSED`; `CAND-129`=`PROPOSED`; `CAND-130`=`PROPOSED` |
| 7 | **Existing Architecture Classification** | `CAND-128`=`STYLED_ONLY`; `CAND-129`=`STYLED_WITH_BASIC_BEHAVIOR`; `CAND-130`=`STYLED_ONLY` |
| 8 | **Existing Platform Classification** | `CAND-128`=`SHARED_CONTRACT_WEB_NATIVE`; `CAND-129`=`SHARED_CONTRACT_WEB_NATIVE`; `CAND-130`=`SHARED_CONTRACT_WEB_NATIVE` |
| 9 | **Source Evidence** | `EVRA-DOC-126` Sec. 2.6, `EVRA-DOC-130` L91 *(Reqs verified: `FR-001`, `CBR-002`)* |
| 10 | **Architectural Constraints** | `EVRA-ADR-001` (no cycles), `EVRA-ADR-003` (3 tiers), `EVRA-DOC-151` (platform), `EVRA-DOC-180` (1 owner / `CAT-001`–`050`) |
| 11 | **Duplicate / Boundary Concern** | Status screen overlap (`EmptyState`, `ErrorFallback`, `StatusResult`) |
| 12 | **Resolution Alternatives** | `KEEP_SEPARATE` (`EmptyState`, `ErrorFallback`) + `DEPRECATE_ALIAS` (`StatusResult` pre-v1 retired -> `CAND-128` `EmptyState`) \| `KEEP_SEPARATE` all 3 |
| 13 | **Recommended Outcome** | `DEPRECATE_ALIAS` -> `CAND-128` `EmptyState` *(Independent Review Outcome preserved: `ACCEPT_RECOMMENDATION`)* |
| 14 | **Technical Rationale** | `EmptyState` (`tone`) + `ErrorFallback` (`ErrorBoundary` companion) cover status placeholders cleanly; `StatusResult` retired pre-v1 (`M2231-FND-005`). |
| 15 | **Consumer API Impact** | Keep `EmptyState` & `ErrorFallback`; support `tone` on `EmptyState`. |
| 16 | **Web Implementation Implications** | Styled placeholder sections with optional action slots. |
| 17 | **Native Implementation Implications** | RN flex centered card + retry `Button`. |
| 18 | **Accessibility Implications (`WCAG 2.2 AA`)** | Maintains clear heading & live/error role semantics. |
| 19 | **Testing Implications** | Avoids a generic 3rd screen wrapper. |
| 20 | **Scope & Release Implications** | Retires `CAND-130` pre-v1 cleanly under `CAND-128` (`IN_SCOPE`). *(Blocks `M2.2.4` IDs: `Yes`)* |
| 21 | **Required Maintainer Ruling** | Explicit Maintainer selection between alternatives on `DEC-M223-Q22` |
| 22 | **Final Decision Status** | **`PENDING_MAINTAINER_DECISION`** |
| 23 | **Decision Provenance** | `RECONCILED_M2231_PROPOSAL` *(Maintainer ruling pending)* |

### `Q-M22-023` (`Grid`, `SimpleGrid`, `BentoGrid`) — Independent Review: `ACCEPT_RECOMMENDATION`

| Field # | Attribute | Recorded Evidence / Reconciled Analysis |
|---:|---|---|
| 1 | **Question ID** | `Q-M22-023` |
| 2 | **Affected Candidate IDs** | `CAND-132` `Grid`, `CAND-133` `SimpleGrid`, `CAND-135` `BentoGrid` |
| 3 | **Candidate Names** | `Grid`, `SimpleGrid`, `BentoGrid` |
| 4 | **Primary Taxonomy Category** | `CAT-031` *(Ref: `CAT-031`)* |
| 5 | **Existing Scope Classification** | `CAND-132`=`IN_SCOPE`; `CAND-133`=`NEEDS_DECISION`; `CAND-135`=`NEEDS_DECISION` |
| 6 | **Existing Provenance** | `CAND-132`=`PROPOSED`; `CAND-133`=`PROPOSED`; `CAND-135`=`PROPOSED` |
| 7 | **Existing Architecture Classification** | `CAND-132`=`STYLED_ONLY`; `CAND-133`=`STYLED_ONLY`; `CAND-135`=`STYLED_ONLY` |
| 8 | **Existing Platform Classification** | `CAND-132`=`SHARED_CONTRACT_WEB_NATIVE`; `CAND-133`=`SHARED_CONTRACT_WEB_NATIVE`; `CAND-135`=`SHARED_CONTRACT_WEB_NATIVE` |
| 9 | **Source Evidence** | `EVRA-DOC-127` Sec. 2.2 *(Reqs verified: `FR-001`, `PLR-001`)* |
| 10 | **Architectural Constraints** | `EVRA-ADR-001` (no cycles), `EVRA-ADR-003` (3 tiers), `EVRA-DOC-151` (platform), `EVRA-DOC-180` (1 owner / `CAT-001`–`050`) |
| 11 | **Duplicate / Boundary Concern** | Grid wrapper sprawl (`Grid`, `SimpleGrid`, `BentoGrid`) |
| 12 | **Resolution Alternatives** | `MERGE_AS_ALIAS` (props/patterns on `CAND-132` `Grid`) \| `KEEP_SEPARATE` |
| 13 | **Recommended Outcome** | `MERGE_AS_ALIAS` -> `CAND-132` `Grid` *(Independent Review Outcome preserved: `ACCEPT_RECOMMENDATION`)* |
| 14 | **Technical Rationale** | `minChildWidth`/`columns` props cover `SimpleGrid`; `BentoGrid` is strictly asymmetric `Grid.Item` spans. |
| 15 | **Consumer API Impact** | Single `Grid` + `Grid.Item` compound API (`columns`, `minChildWidth`). |
| 16 | **Web Implementation Implications** | CSS Grid (`auto-fit` / `minmax` / spans). |
| 17 | **Native Implementation Implications** | RN flex-wrap grid approximation per shared column count contract. |
| 18 | **Accessibility Implications (`WCAG 2.2 AA`)** | Non-interactive structural layout. |
| 19 | **Testing Implications** | Single responsive grid test suite. |
| 20 | **Scope & Release Implications** | Merges `CAND-133`/`135` into `CAND-132` (`IN_SCOPE`). *(Blocks `M2.2.4` IDs: `Yes`)* |
| 21 | **Required Maintainer Ruling** | Explicit Maintainer selection between alternatives on `DEC-M223-Q23` |
| 22 | **Final Decision Status** | **`PENDING_MAINTAINER_DECISION`** |
| 23 | **Decision Provenance** | `RECONCILED_M2231_PROPOSAL` *(Maintainer ruling pending)* |

### `Q-M22-024` (`SplitPane`, `ResizablePanelGroup`) — Independent Review: `ACCEPT_RECOMMENDATION`

| Field # | Attribute | Recorded Evidence / Reconciled Analysis |
|---:|---|---|
| 1 | **Question ID** | `Q-M22-024` |
| 2 | **Affected Candidate IDs** | `CAND-136` `SplitPane`, `CAND-137` `ResizablePanelGroup` |
| 3 | **Candidate Names** | `SplitPane`, `ResizablePanelGroup` |
| 4 | **Primary Taxonomy Category** | `CAT-032` *(Ref: `CAT-032`)* |
| 5 | **Existing Scope Classification** | `CAND-136`=`PROPOSED`; `CAND-137`=`NEEDS_DECISION` |
| 6 | **Existing Provenance** | `CAND-136`=`PROPOSED`; `CAND-137`=`PROPOSED` |
| 7 | **Existing Architecture Classification** | `CAND-136`=`HEADLESS_AND_STYLED`; `CAND-137`=`HEADLESS_AND_STYLED` |
| 8 | **Existing Platform Classification** | `CAND-136`=`WEB_PRIMARY_NATIVE_ADAPTED`; `CAND-137`=`WEB_PRIMARY_NATIVE_ADAPTED` |
| 9 | **Source Evidence** | `EVRA-DOC-127` Sec. 2.3 *(Reqs verified: `FR-008`, `PLR-009`, `A11Y-004`)* |
| 10 | **Architectural Constraints** | `EVRA-ADR-001` (no cycles), `EVRA-ADR-003` (3 tiers), `EVRA-DOC-151` (platform), `EVRA-DOC-180` (1 owner / `CAT-001`–`050`) |
| 11 | **Duplicate / Boundary Concern** | Competing splitter families `M22-FND-008` (`SplitPane` vs. `ResizablePanelGroup`) |
| 12 | **Resolution Alternatives** | `MERGE_AS_ALIAS` (`ResizablePanelGroup` compound pattern under `CAND-136` `SplitPane`) \| `KEEP_SEPARATE` |
| 13 | **Recommended Outcome** | `MERGE_AS_ALIAS` -> `CAND-136` `SplitPane` *(Independent Review Outcome preserved: `ACCEPT_RECOMMENDATION`)* |
| 14 | **Technical Rationale** | `CAT-032` avoids two incompatible splitters by giving M1 canonical `SplitPane` the multi-pane `Panel` + `Handle` compound API. |
| 15 | **Consumer API Impact** | Single compound `SplitPane` (`SplitPane.Panel`, `SplitPane.Handle` — Wave 3 `Q-021`). |
| 16 | **Web Implementation Implications** | Window-splitter ARIA `role='separator'` + keyboard arrow/Home/End/Enter resize. |
| 17 | **Native Implementation Implications** | RN PanResponder drag handle fallback (`WEB_PRIMARY_NATIVE_ADAPTED`). |
| 18 | **Accessibility Implications (`WCAG 2.2 AA`)** | Consistent ARIA `separator` `aria-valuenow`/`controls` semantics. |
| 19 | **Testing Implications** | Eliminates duplicate splitter resize/persistence specs. |
| 20 | **Scope & Release Implications** | Folds `CAND-137` into `CAND-136` (`PROPOSED` pending Maintainer scope ruling). *(Blocks `M2.2.4` IDs: `Yes`)* |
| 21 | **Required Maintainer Ruling** | Explicit Maintainer selection between alternatives on `DEC-M223-Q24` |
| 22 | **Final Decision Status** | **`PENDING_MAINTAINER_DECISION`** |
| 23 | **Decision Provenance** | `RECONCILED_M2231_PROPOSAL` *(Maintainer ruling pending)* |

### `Q-M22-025` (`Drawer`, `SideSheet`) — Independent Review: `ACCEPT_RECOMMENDATION`

| Field # | Attribute | Recorded Evidence / Reconciled Analysis |
|---:|---|---|
| 1 | **Question ID** | `Q-M22-025` |
| 2 | **Affected Candidate IDs** | `CAND-138` `Drawer`, `CAND-139` `SideSheet` |
| 3 | **Candidate Names** | `Drawer`, `SideSheet` |
| 4 | **Primary Taxonomy Category** | `CAT-033` *(Ref: `CAT-033`)* |
| 5 | **Existing Scope Classification** | `CAND-138`=`IN_SCOPE`; `CAND-139`=`NEEDS_DECISION` |
| 6 | **Existing Provenance** | `CAND-138`=`PROPOSED`; `CAND-139`=`PROPOSED` |
| 7 | **Existing Architecture Classification** | `CAND-138`=`HEADLESS_AND_STYLED`; `CAND-139`=`HEADLESS_AND_STYLED` |
| 8 | **Existing Platform Classification** | `CAND-138`=`SHARED_CONTRACT_WEB_NATIVE`; `CAND-139`=`WEB_PRIMARY_NATIVE_ADAPTED` |
| 9 | **Source Evidence** | `EVRA-DOC-127` Sec. 2.4 *(Reqs verified: `FR-008`, `A11Y-004`, `A11Y-005`)* |
| 10 | **Architectural Constraints** | `EVRA-ADR-001` (no cycles), `EVRA-ADR-003` (3 tiers), `EVRA-DOC-151` (platform), `EVRA-DOC-180` (1 owner / `CAT-001`–`050`) |
| 11 | **Duplicate / Boundary Concern** | Synonym duplicate (`Drawer` vs. `SideSheet`) |
| 12 | **Resolution Alternatives** | `DEPRECATE_ALIAS` (`SideSheet` pre-v1 retired -> `CAND-138` `Drawer`) \| `KEEP_SEPARATE` |
| 13 | **Recommended Outcome** | `DEPRECATE_ALIAS` -> `CAND-138` `Drawer` *(Independent Review Outcome preserved: `ACCEPT_RECOMMENDATION`)* |
| 14 | **Technical Rationale** | `SideSheet` is a 1:1 edge-anchored alias of `Drawer placement='left'\|'right'` and is retired pre-v1 (`M2231-FND-005`). |
| 15 | **Consumer API Impact** | Canonical `Drawer` (`placement='left'\|'right'\|'top'\|'bottom'`). |
| 16 | **Web Implementation Implications** | Dialog/FocusScope/Portal + slide transition. |
| 17 | **Native Implementation Implications** | RN modal/animated slide drawer. |
| 18 | **Accessibility Implications (`WCAG 2.2 AA`)** | Single modal focus-trap & Escape-dismiss lifecycle. |
| 19 | **Testing Implications** | Removes redundant sheet spec. |
| 20 | **Scope & Release Implications** | Retires `CAND-139` pre-v1 into `CAND-138` (`IN_SCOPE`). *(Blocks `M2.2.4` IDs: `Yes`)* |
| 21 | **Required Maintainer Ruling** | Explicit Maintainer selection between alternatives on `DEC-M223-Q25` |
| 22 | **Final Decision Status** | **`PENDING_MAINTAINER_DECISION`** |
| 23 | **Decision Provenance** | `RECONCILED_M2231_PROPOSAL` *(Maintainer ruling pending)* |

### `Q-M22-026` (`Stack`, `ResponsiveStack`) — Independent Review: `ACCEPT_RECOMMENDATION`

| Field # | Attribute | Recorded Evidence / Reconciled Analysis |
|---:|---|---|
| 1 | **Question ID** | `Q-M22-026` |
| 2 | **Affected Candidate IDs** | `CAND-002` `Stack`, `CAND-149` `ResponsiveStack` |
| 3 | **Candidate Names** | `Stack`, `ResponsiveStack` |
| 4 | **Primary Taxonomy Category** | `CAT-035` *(Ref: `CAT-035`, `CAT-001`)* |
| 5 | **Existing Scope Classification** | `CAND-002`=`IN_SCOPE`; `CAND-149`=`NEEDS_DECISION` |
| 6 | **Existing Provenance** | `CAND-002`=`PROPOSED`; `CAND-149`=`PROPOSED` |
| 7 | **Existing Architecture Classification** | `CAND-002`=`STYLED_ONLY`; `CAND-149`=`STYLED_ONLY` |
| 8 | **Existing Platform Classification** | `CAND-002`=`SHARED_CONTRACT_WEB_NATIVE`; `CAND-149`=`SHARED_CONTRACT_WEB_NATIVE` |
| 9 | **Source Evidence** | `EVRA-DOC-127` Sec. 2.6 *(Reqs verified: `FR-001`, `FR-005`, `PLR-001`)* |
| 10 | **Architectural Constraints** | `EVRA-ADR-001` (no cycles), `EVRA-ADR-003` (3 tiers), `EVRA-DOC-151` (platform), `EVRA-DOC-180` (1 owner / `CAT-001`–`050`) |
| 11 | **Duplicate / Boundary Concern** | Cross-domain duplicate (`ResponsiveStack` `CAT-035` vs. `Stack` `CAT-001`) |
| 12 | **Resolution Alternatives** | `DEPRECATE_ALIAS` (`ResponsiveStack` pre-v1 retired -> `CAND-002` `Stack`) \| `KEEP_SEPARATE` |
| 13 | **Recommended Outcome** | `DEPRECATE_ALIAS` -> `CAND-002` `Stack` *(Independent Review Outcome preserved: `ACCEPT_RECOMMENDATION`)* |
| 14 | **Technical Rationale** | Breaking responsive `direction` out of `CAT-001` `Stack` violates M1 responsive-by-default design; `ResponsiveStack` retired pre-v1 (`M2231-FND-005`). |
| 15 | **Consumer API Impact** | Use `<Stack direction={{ base: 'column', md: 'row' }}>` in `CAT-001`. |
| 16 | **Web Implementation Implications** | CSS media-query/container CSS Var switching. |
| 17 | **Native Implementation Implications** | RN dimension/window-size breakpoint hook resolution. |
| 18 | **Accessibility Implications (`WCAG 2.2 AA`)** | Zero semantic divergence. |
| 19 | **Testing Implications** | Reconciles `CAT-001` vs. `CAT-035` cleanly. |
| 20 | **Scope & Release Implications** | Retires `CAND-149` pre-v1 cleanly under `CAND-002` (`IN_SCOPE`). *(Blocks `M2.2.4` IDs: `Yes`)* |
| 21 | **Required Maintainer Ruling** | Explicit Maintainer selection between alternatives on `DEC-M223-Q26` |
| 22 | **Final Decision Status** | **`PENDING_MAINTAINER_DECISION`** |
| 23 | **Decision Provenance** | `RECONCILED_M2231_PROPOSAL` *(Maintainer ruling pending)* |

### `Q-M22-027` (`Calendar`, `RangeCalendar`, `MonthYearGrid`, `CalendarHeaderControls`) — Independent Review: `ACCEPT_RECOMMENDATION`

| Field # | Attribute | Recorded Evidence / Reconciled Analysis |
|---:|---|---|
| 1 | **Question ID** | `Q-M22-027` |
| 2 | **Affected Candidate IDs** | `CAND-150` `Calendar`, `CAND-151` `RangeCalendar`, `CAND-152` `MonthYearGrid`, `CAND-154` `CalendarHeaderControls` |
| 3 | **Candidate Names** | `Calendar`, `RangeCalendar`, `MonthYearGrid`, `CalendarHeaderControls` |
| 4 | **Primary Taxonomy Category** | `CAT-036` *(Ref: `CAT-036`)* |
| 5 | **Existing Scope Classification** | `CAND-150`=`IN_SCOPE`; `CAND-151`=`NEEDS_DECISION`; `CAND-152`=`NEEDS_DECISION`; `CAND-154`=`NEEDS_DECISION` |
| 6 | **Existing Provenance** | `CAND-150`=`SOURCE_DERIVED`; `CAND-151`=`PROPOSED`; `CAND-152`=`PROPOSED`; `CAND-154`=`SOURCE_ADAPTED` |
| 7 | **Existing Architecture Classification** | `CAND-150`=`HEADLESS_AND_STYLED`; `CAND-151`=`HEADLESS_AND_STYLED`; `CAND-152`=`HEADLESS_AND_STYLED`; `CAND-154`=`STYLED_WITH_BASIC_BEHAVIOR` |
| 8 | **Existing Platform Classification** | `CAND-150`=`SHARED_CONTRACT_WEB_NATIVE`; `CAND-151`=`SHARED_CONTRACT_WEB_NATIVE`; `CAND-152`=`SHARED_CONTRACT_WEB_NATIVE`; `CAND-154`=`SHARED_CONTRACT_WEB_NATIVE` |
| 9 | **Source Evidence** | `SRC-003` L106, L571 (`Navigation`), `EVRA-DOC-130` L56, `EVRA-DOC-182` *(Reqs verified: `FR-008`, `A11Y-004`, `A11Y-005`)* |
| 10 | **Architectural Constraints** | `EVRA-ADR-001` (no cycles), `EVRA-ADR-003` (3 tiers), `EVRA-DOC-151` (platform), `EVRA-DOC-180` (1 owner / `CAT-001`–`050`) |
| 11 | **Duplicate / Boundary Concern** | Calendar family decomposition (`Calendar`, `RangeCalendar`, `MonthYearGrid`, `CalendarHeaderControls`) |
| 12 | **Resolution Alternatives** | `COMPOUND_SUBCOMPONENT` (`CAND-152`, `CAND-154` -> `CAND-150`) + `MERGE_AS_ALIAS` (`CAND-151` -> `CAND-150`) \| `KEEP_SEPARATE` |
| 13 | **Recommended Outcome** | `COMPOUND_SUBCOMPONENT` + `MERGE_AS_ALIAS` -> `CAND-150` `Calendar` *(Independent Review Outcome preserved: `ACCEPT_RECOMMENDATION`)* |
| 14 | **Technical Rationale** | `MonthYearGrid` & `CalendarHeaderControls` (`SRC-003` L571) only work inside `Calendar` state; folding `RangeCalendar` via `selectionMode` avoids dual date engines. |
| 15 | **Consumer API Impact** | Single canonical `Calendar` (`selectionMode='single'\|'range'`). |
| 16 | **Web Implementation Implications** | Full APG 2D date-grid roving keyboard & ARIA live month announcements. |
| 17 | **Native Implementation Implications** | Touch calendar grid + accessible date selection labels. |
| 18 | **Accessibility Implications (`WCAG 2.2 AA`)** | Consistent keyboard & screen-reader grid navigation across modes. |
| 19 | **Testing Implications** | Halves date-grid localization/boundary test matrix. |
| 20 | **Scope & Release Implications** | `CAND-151` merged; `CAND-152`/`154` subcomponents of `CAND-150` (`IN_SCOPE`). *(Blocks `M2.2.4` IDs: `Yes`)* |
| 21 | **Required Maintainer Ruling** | Explicit Maintainer selection between alternatives on `DEC-M223-Q27` |
| 22 | **Final Decision Status** | **`PENDING_MAINTAINER_DECISION`** |
| 23 | **Decision Provenance** | `RECONCILED_M2231_PROPOSAL` *(Maintainer ruling pending)* |

### `Q-M22-028` (`EventCalendar`, `WeekScheduleGrid`, `AgendaView`) — Independent Review: `ACCEPT_RECOMMENDATION`

| Field # | Attribute | Recorded Evidence / Reconciled Analysis |
|---:|---|---|
| 1 | **Question ID** | `Q-M22-028` |
| 2 | **Affected Candidate IDs** | `CAND-155` `EventCalendar`, `CAND-156` `WeekScheduleGrid`, `CAND-158` `AgendaView` |
| 3 | **Candidate Names** | `EventCalendar`, `WeekScheduleGrid`, `AgendaView` |
| 4 | **Primary Taxonomy Category** | `CAT-037` *(Ref: `CAT-037`)* |
| 5 | **Existing Scope Classification** | `CAND-155`=`IN_SCOPE`; `CAND-156`=`NEEDS_DECISION`; `CAND-158`=`NEEDS_DECISION` |
| 6 | **Existing Provenance** | `CAND-155`=`SOURCE_DERIVED`; `CAND-156`=`PROPOSED`; `CAND-158`=`PROPOSED` |
| 7 | **Existing Architecture Classification** | `CAND-155`=`HEADLESS_AND_STYLED`; `CAND-156`=`HEADLESS_AND_STYLED`; `CAND-158`=`HEADLESS_AND_STYLED` |
| 8 | **Existing Platform Classification** | `CAND-155`=`SHARED_CONTRACT_WEB_NATIVE`; `CAND-156`=`WEB_PRIMARY_NATIVE_ADAPTED`; `CAND-158`=`SHARED_CONTRACT_WEB_NATIVE` |
| 9 | **Source Evidence** | `SRC-003` L107 (`EventCalendar`), `EVRA-DOC-128` Sec. 2.2 *(Reqs verified: `FR-008`, `PLR-009`, `A11Y-004`)* |
| 10 | **Architectural Constraints** | `EVRA-ADR-001` (no cycles), `EVRA-ADR-003` (3 tiers), `EVRA-DOC-151` (platform), `EVRA-DOC-180` (1 owner / `CAT-001`–`050`) |
| 11 | **Duplicate / Boundary Concern** | Scheduler child views (`WeekScheduleGrid`, `AgendaView` -> `CAND-155` `EventCalendar`) |
| 12 | **Resolution Alternatives** | `COMPOUND_SUBCOMPONENT` (both owned by `CAND-155` `EventCalendar`) \| `KEEP_SEPARATE` |
| 13 | **Recommended Outcome** | `COMPOUND_SUBCOMPONENT` -> `CAND-155` `EventCalendar` *(Independent Review Outcome preserved: `ACCEPT_RECOMMENDATION`)* |
| 14 | **Technical Rationale** | View panels inside `EventCalendar` (`SRC-003` L107, `Q-021` Wave 3) rely on parent event store, timezone, & view switcher. |
| 15 | **Consumer API Impact** | `EventCalendar` exports subviews (`view='month'\|'week'\|'day'\|'agenda'`). |
| 16 | **Web Implementation Implications** | Responsive multi-view grid & scrollable agenda list. |
| 17 | **Native Implementation Implications** | Native defaults to `AgendaView`/day list (`WEB_PRIMARY`). |
| 18 | **Accessibility Implications (`WCAG 2.2 AA`)** | Preserves unified keyboard event navigation. |
| 19 | **Testing Implications** | Keeps heavy Wave 3 scheduler surface cohesive. |
| 20 | **Scope & Release Implications** | `CAND-156`/`158` become subcomponents of `CAND-155` (`IN_SCOPE`). *(Blocks `M2.2.4` IDs: `Yes`)* |
| 21 | **Required Maintainer Ruling** | Explicit Maintainer selection between alternatives on `DEC-M223-Q28` |
| 22 | **Final Decision Status** | **`PENDING_MAINTAINER_DECISION`** |
| 23 | **Decision Provenance** | `RECONCILED_M2231_PROPOSAL` *(Maintainer ruling pending)* |

### `Q-M22-029` (`Tour`, `Coachmark`, `Popover`) — Independent Review: `ACCEPT_WITH_MODIFICATION`

| Field # | Attribute | Recorded Evidence / Reconciled Analysis |
|---:|---|---|
| 1 | **Question ID** | `Q-M22-029` |
| 2 | **Affected Candidate IDs** | `CAND-175` `Tour`, `CAND-176` `Coachmark`, `CAND-126` `Popover` |
| 3 | **Candidate Names** | `Tour`, `Coachmark`, `Popover` |
| 4 | **Primary Taxonomy Category** | `CAT-043` *(Ref: `CAT-043`, `CAT-028`)* |
| 5 | **Existing Scope Classification** | `CAND-175`=`PROPOSED`; `CAND-176`=`NEEDS_DECISION`; `CAND-126`=`IN_SCOPE` |
| 6 | **Existing Provenance** | `CAND-175`=`PROPOSED`; `CAND-176`=`PROPOSED`; `CAND-126`=`SOURCE_DERIVED` |
| 7 | **Existing Architecture Classification** | `CAND-175`=`HEADLESS_AND_STYLED`; `CAND-176`=`HEADLESS_AND_STYLED`; `CAND-126`=`HEADLESS_AND_STYLED` |
| 8 | **Existing Platform Classification** | `CAND-175`=`SHARED_CONTRACT_WEB_NATIVE`; `CAND-176`=`SHARED_CONTRACT_WEB_NATIVE`; `CAND-126`=`SHARED_CONTRACT_WEB_NATIVE` |
| 9 | **Source Evidence** | `EVRA-DOC-128` Sec. 2.8 *(Reqs verified: `FR-008`, `A11Y-004`)* |
| 10 | **Architectural Constraints** | `EVRA-ADR-001` (no cycles), `EVRA-ADR-003` (3 tiers), `EVRA-DOC-151` (platform), `EVRA-DOC-180` (1 owner / `CAT-001`–`050`) |
| 11 | **Duplicate / Boundary Concern** | Deterministic onboarding target (`Coachmark` -> `CAND-175` `Tour` vs. `Popover`) |
| 12 | **Resolution Alternatives** | `MERGE_AS_ALIAS` -> `CAND-175` `Tour` (`steps={[singleStep]}`) \| `KEEP_SEPARATE` |
| 13 | **Recommended Outcome** | `MERGE_AS_ALIAS` -> `CAND-175` `Tour` *(Resolve `Tour` Wave 3 scope)* *(Independent Review Outcome preserved: `ACCEPT_WITH_MODIFICATION`)* |
| 14 | **Technical Rationale** | Locks deterministic target `CAND-175` `Tour` inside `CAT-043` (`M2231-FND-002`): 1-step `Tour` reuses spotlight backdrop/dismissal without splitting `CAT-043` vs `CAT-028`. |
| 15 | **Consumer API Impact** | Author `<Tour steps={[singleStep]} />`. |
| 16 | **Web Implementation Implications** | Spotlight overlay + `Positioner` + dismiss. |
| 17 | **Native Implementation Implications** | RN overlay spotlight modal + step card. |
| 18 | **Accessibility Implications (`WCAG 2.2 AA`)** | Single step announcement & focus-return model. |
| 19 | **Testing Implications** | Avoids a 3rd spotlight popup engine. |
| 20 | **Scope & Release Implications** | Merges `CAND-176` deterministically into `CAND-175` (`PROPOSED` pending Maintainer scope ruling). *(Blocks `M2.2.4` IDs: `Yes`)* |
| 21 | **Required Maintainer Ruling** | Explicit Maintainer selection between alternatives on `DEC-M223-Q29` |
| 22 | **Final Decision Status** | **`PENDING_MAINTAINER_DECISION`** |
| 23 | **Decision Provenance** | `RECONCILED_M2231_PROPOSAL` *(Maintainer ruling pending)* |

### `Q-M22-030` (`PortalHost`, `Overlay`, `Backdrop`, `OverlayLayer`) — Independent Review: `ACCEPT_WITH_MODIFICATION`

| Field # | Attribute | Recorded Evidence / Reconciled Analysis |
|---:|---|---|
| 1 | **Question ID** | `Q-M22-030` |
| 2 | **Affected Candidate IDs** | `CAND-184` `PortalHost`, `CAND-185` `Overlay`, `CAND-186` `Backdrop`, `CAND-187` `OverlayLayer` |
| 3 | **Candidate Names** | `PortalHost`, `Overlay`, `Backdrop`, `OverlayLayer` |
| 4 | **Primary Taxonomy Category** | `CAT-045` *(Ref: `CAT-045`)* |
| 5 | **Existing Scope Classification** | `CAND-184`=`IN_SCOPE`; `CAND-185`=`IN_SCOPE`; `CAND-186`=`NEEDS_DECISION`; `CAND-187`=`NEEDS_DECISION` |
| 6 | **Existing Provenance** | `CAND-184`=`PROPOSED`; `CAND-185`=`SOURCE_DERIVED`; `CAND-186`=`PROPOSED`; `CAND-187`=`PROPOSED` |
| 7 | **Existing Architecture Classification** | `CAND-184`=`HEADLESS_AND_STYLED`; `CAND-185`=`STYLED_WITH_BASIC_BEHAVIOR`; `CAND-186`=`STYLED_WITH_BASIC_BEHAVIOR`; `CAND-187`=`HEADLESS_AND_STYLED` |
| 8 | **Existing Platform Classification** | `CAND-184`=`SHARED_CONTRACT_WEB_NATIVE`; `CAND-185`=`SHARED_CONTRACT_WEB_NATIVE`; `CAND-186`=`SHARED_CONTRACT_WEB_NATIVE`; `CAND-187`=`SHARED_CONTRACT_WEB_NATIVE` |
| 9 | **Source Evidence** | `SRC-003` L572 (`Overlay`), `EVRA-DOC-130` L59 *(Reqs verified: `FR-001`, `FR-038`, `PLR-004`, `A11Y-007`)* |
| 10 | **Architectural Constraints** | `EVRA-ADR-001` (no cycles), `EVRA-ADR-003` (3 tiers), `EVRA-DOC-151` (platform), `EVRA-DOC-180` (1 owner / `CAT-001`–`050`) |
| 11 | **Duplicate / Boundary Concern** | Overlay stack separation (`M22-FND-009`: `Backdrop` -> `Overlay`; `OverlayLayer` -> `DismissableLayer` NOT `PortalHost`) |
| 12 | **Resolution Alternatives** | `DEPRECATE_ALIAS` (`Backdrop` -> `CAND-185` `Overlay`) + `COMPOUND_SUBCOMPONENT` (`OverlayLayer` -> `CAND-190` `DismissableLayer` stack) \| `KEEP_SEPARATE` |
| 13 | **Recommended Outcome** | `DEPRECATE_ALIAS` (`Backdrop`) + `COMPOUND_SUBCOMPONENT` (`OverlayLayer` -> `CAND-190`) *(Independent Review Outcome preserved: `ACCEPT_WITH_MODIFICATION`)* |
| 14 | **Technical Rationale** | Closes `M2231-FND-001` & `002`: `PortalHost` strictly owns mount location; modal/overlay z-stack coordination (`OverlayLayer`) belongs strictly inside `CAND-190` `DismissableLayer` (`CAT-046` / `@evra-ui/core` layer stack) while `Overlay` owns backdrop scrim (`Backdrop` retired pre-v1). |
| 15 | **Consumer API Impact** | Mount (`Portal`/`PortalHost`), Scrim (`Overlay`), Dismissal+Z-Stack (`DismissableLayer`). |
| 16 | **Web Implementation Implications** | CSS Var `--evra-z-*` stacking coordinated by active `DismissableLayer` stack. |
| 17 | **Native Implementation Implications** | RN `Modal` / `PortalHost` mount separate from `DismissableLayer` stack order. |
| 18 | **Accessibility Implications (`WCAG 2.2 AA`)** | Eliminates conflating portal targets with focus/backdrop layers. |
| 19 | **Testing Implications** | Clean 3-boundary separation (`PortalHost` vs `Overlay` vs `DismissableLayer`). |
| 20 | **Scope & Release Implications** | `CAND-186` retired pre-v1 under `CAND-185`; `CAND-187` owned by `CAND-190`. *(Blocks `M2.2.4` IDs: `Yes`)* |
| 21 | **Required Maintainer Ruling** | Explicit Maintainer selection between alternatives on `DEC-M223-Q30` |
| 22 | **Final Decision Status** | **`PENDING_MAINTAINER_DECISION`** |
| 23 | **Decision Provenance** | `RECONCILED_M2231_PROPOSAL` *(Maintainer ruling pending)* |

### `Q-M22-031` (`LiveRegion`, `AccessibilityAnnouncer`) — Independent Review: `ACCEPT_RECOMMENDATION`

| Field # | Attribute | Recorded Evidence / Reconciled Analysis |
|---:|---|---|
| 1 | **Question ID** | `Q-M22-031` |
| 2 | **Affected Candidate IDs** | `CAND-193` `LiveRegion`, `CAND-194` `AccessibilityAnnouncer` |
| 3 | **Candidate Names** | `LiveRegion`, `AccessibilityAnnouncer` |
| 4 | **Primary Taxonomy Category** | `CAT-047` *(Ref: `CAT-047`)* |
| 5 | **Existing Scope Classification** | `CAND-193`=`IN_SCOPE`; `CAND-194`=`NEEDS_DECISION` |
| 6 | **Existing Provenance** | `CAND-193`=`PROPOSED`; `CAND-194`=`PROPOSED` |
| 7 | **Existing Architecture Classification** | `CAND-193`=`HEADLESS_AND_STYLED`; `CAND-194`=`HEADLESS_AND_STYLED` |
| 8 | **Existing Platform Classification** | `CAND-193`=`SHARED_CONTRACT_WEB_NATIVE`; `CAND-194`=`SHARED_CONTRACT_WEB_NATIVE` |
| 9 | **Source Evidence** | `EVRA-DOC-129` Sec. 2.4, `EVRA-DOC-027` `A11Y-020` *(Reqs verified: `FR-024`, `A11Y-020`, `DEC-P1-001`)* |
| 10 | **Architectural Constraints** | `EVRA-ADR-001` (no cycles), `EVRA-ADR-003` (3 tiers), `EVRA-DOC-151` (platform), `EVRA-DOC-180` (1 owner / `CAT-001`–`050`) |
| 11 | **Duplicate / Boundary Concern** | Live announcement overlap (`LiveRegion` vs. `AccessibilityAnnouncer`) |
| 12 | **Resolution Alternatives** | `MERGE_AS_ALIAS` (`CAND-194` -> `CAND-193` `LiveRegion` + `useAnnounce()`) \| `KEEP_SEPARATE` |
| 13 | **Recommended Outcome** | `MERGE_AS_ALIAS` -> `CAND-193` `LiveRegion` *(Independent Review Outcome preserved: `ACCEPT_RECOMMENDATION`)* |
| 14 | **Technical Rationale** | Multiple live regions cause announcement clipping (`A11Y-020`); pairing imperative `useAnnounce()` with `LiveRegion` singleton solves both. |
| 15 | **Consumer API Impact** | `<LiveRegion>` declarative node + `useAnnounce()` helper (`@evra-ui/react`/`native`). |
| 16 | **Web Implementation Implications** | Single shared `aria-live='polite'\|'assertive'` portal region. |
| 17 | **Native Implementation Implications** | RN `AccessibilityInfo.announceForAccessibility()` bridge. |
| 18 | **Accessibility Implications (`WCAG 2.2 AA`)** | Directly resolves concurrent SR announcement race (`WCAG 2.2 AA`). |
| 19 | **Testing Implications** | Single announcement queue test suite. |
| 20 | **Scope & Release Implications** | Unifies `CAND-194` into `CAND-193` (`IN_SCOPE`). *(Blocks `M2.2.4` IDs: `Yes`)* |
| 21 | **Required Maintainer Ruling** | Explicit Maintainer selection between alternatives on `DEC-M223-Q31` |
| 22 | **Final Decision Status** | **`PENDING_MAINTAINER_DECISION`** |
| 23 | **Decision Provenance** | `RECONCILED_M2231_PROPOSAL` *(Maintainer ruling pending)* |

### `Q-M22-032` (`Positioner`, `FloatingArrow`) — Independent Review: `ACCEPT_RECOMMENDATION`

| Field # | Attribute | Recorded Evidence / Reconciled Analysis |
|---:|---|---|
| 1 | **Question ID** | `Q-M22-032` |
| 2 | **Affected Candidate IDs** | `CAND-197` `Positioner`, `CAND-198` `FloatingArrow` |
| 3 | **Candidate Names** | `Positioner`, `FloatingArrow` |
| 4 | **Primary Taxonomy Category** | `CAT-048` *(Ref: `CAT-048`)* |
| 5 | **Existing Scope Classification** | `CAND-197`=`IN_SCOPE`; `CAND-198`=`NEEDS_DECISION` |
| 6 | **Existing Provenance** | `CAND-197`=`PROPOSED`; `CAND-198`=`PROPOSED` |
| 7 | **Existing Architecture Classification** | `CAND-197`=`HEADLESS_AND_STYLED`; `CAND-198`=`STYLED_ONLY` |
| 8 | **Existing Platform Classification** | `CAND-197`=`SHARED_CONTRACT_WEB_NATIVE`; `CAND-198`=`SHARED_CONTRACT_WEB_NATIVE` |
| 9 | **Source Evidence** | `EVRA-DOC-129` Sec. 2.5, `EVRA-DOC-183` Sec. 3 *(Reqs verified: `FR-001`, `PLR-004`)* |
| 10 | **Architectural Constraints** | `EVRA-ADR-001` (no cycles), `EVRA-ADR-003` (3 tiers), `EVRA-DOC-151` (platform), `EVRA-DOC-180` (1 owner / `CAT-001`–`050`) |
| 11 | **Duplicate / Boundary Concern** | Subcomponent identity check (`FloatingArrow` -> `CAND-197` `Positioner`) |
| 12 | **Resolution Alternatives** | `COMPOUND_SUBCOMPONENT` (`FloatingArrow` -> `CAND-197` `Positioner`) \| `KEEP_SEPARATE` |
| 13 | **Recommended Outcome** | `COMPOUND_SUBCOMPONENT` -> `CAND-197` `Positioner` *(Independent Review Outcome preserved: `ACCEPT_RECOMMENDATION`)* |
| 14 | **Technical Rationale** | `FloatingArrow` reads middleware arrow coordinates purely from `Positioner` context; zero standalone meaning (`EVRA-DOC-180` Sec. 3). |
| 15 | **Consumer API Impact** | Exported as `Positioner.Arrow` (composed inside `Tooltip`/`Popover`). |
| 16 | **Web Implementation Implications** | Dynamic top/left/transform CSS arrow placement. |
| 17 | **Native Implementation Implications** | RN rotated border/View arrow inside floating layer. |
| 18 | **Accessibility Implications (`WCAG 2.2 AA`)** | `aria-hidden='true'` decorative pointer. |
| 19 | **Testing Implications** | Tested directly within `Positioner`. |
| 20 | **Scope & Release Implications** | Assigns `CAND-198` parent-owned under `CAND-197` (`IN_SCOPE`). *(Blocks `M2.2.4` IDs: `Yes`)* |
| 21 | **Required Maintainer Ruling** | Explicit Maintainer selection between alternatives on `DEC-M223-Q32` |
| 22 | **Final Decision Status** | **`PENDING_MAINTAINER_DECISION`** |
| 23 | **Decision Provenance** | `RECONCILED_M2231_PROPOSAL` *(Maintainer ruling pending)* |

### `Q-M22-033` (`ClientOnly`, `NoSsr`) — Independent Review: `ACCEPT_RECOMMENDATION`

| Field # | Attribute | Recorded Evidence / Reconciled Analysis |
|---:|---|---|
| 1 | **Question ID** | `Q-M22-033` |
| 2 | **Affected Candidate IDs** | `CAND-199` `ClientOnly`, `CAND-200` `NoSsr` |
| 3 | **Candidate Names** | `ClientOnly`, `NoSsr` |
| 4 | **Primary Taxonomy Category** | `CAT-049` *(Ref: `CAT-049`)* |
| 5 | **Existing Scope Classification** | `CAND-199`=`IN_SCOPE`; `CAND-200`=`NEEDS_DECISION` |
| 6 | **Existing Provenance** | `CAND-199`=`PROPOSED`; `CAND-200`=`PROPOSED` |
| 7 | **Existing Architecture Classification** | `CAND-199`=`STYLED_WITH_BASIC_BEHAVIOR`; `CAND-200`=`STYLED_WITH_BASIC_BEHAVIOR` |
| 8 | **Existing Platform Classification** | `CAND-199`=`WEB_ONLY`; `CAND-200`=`WEB_ONLY` |
| 9 | **Source Evidence** | `EVRA-DOC-129` Sec. 2.6, `EVRA-DOC-151` L28 *(Reqs verified: `FR-038`, `PLR-002`, `PLR-005`)* |
| 10 | **Architectural Constraints** | `EVRA-ADR-001` (no cycles), `EVRA-ADR-003` (3 tiers), `EVRA-DOC-151` (platform), `EVRA-DOC-180` (1 owner / `CAT-001`–`050`) |
| 11 | **Duplicate / Boundary Concern** | SSR collision `M22-FND-010` (`ClientOnly` vs. `NoSsr`) |
| 12 | **Resolution Alternatives** | `DEPRECATE_ALIAS` (`NoSsr` pre-v1 retired -> `CAND-199` `ClientOnly`) \| `KEEP_SEPARATE` |
| 13 | **Recommended Outcome** | `DEPRECATE_ALIAS` -> `CAND-199` `ClientOnly` *(Independent Review Outcome preserved: `ACCEPT_RECOMMENDATION`)* |
| 14 | **Technical Rationale** | `EVRA-DOC-151` L28 anchors `ClientOnly`; `NoSsr` is retired pre-v1 cleanly (`M2231-FND-005`). |
| 15 | **Consumer API Impact** | Canonical `ClientOnly` (`fallback?: ReactNode`). |
| 16 | **Web Implementation Implications** | Safe `useSyncExternalStore` / hydration-mismatch-free post-mount render (`ADR-005`). |
| 17 | **Native Implementation Implications** | Omitted (`WEB_ONLY`). |
| 18 | **Accessibility Implications (`WCAG 2.2 AA`)** | Fallback placeholder avoids sudden focus shift during hydration. |
| 19 | **Testing Implications** | Eliminates duplicate Next.js App Router tests. |
| 20 | **Scope & Release Implications** | Retires `CAND-200` pre-v1 under `CAND-199` (`IN_SCOPE`). *(Blocks `M2.2.4` IDs: `Yes`)* |
| 21 | **Required Maintainer Ruling** | Explicit Maintainer selection between alternatives on `DEC-M223-Q33` |
| 22 | **Final Decision Status** | **`PENDING_MAINTAINER_DECISION`** |
| 23 | **Decision Provenance** | `RECONCILED_M2231_PROPOSAL` *(Maintainer ruling pending)* |

### `Q-M22-034` (`BreakpointShow`, `BreakpointHide`) — Independent Review: `ACCEPT_RECOMMENDATION`

| Field # | Attribute | Recorded Evidence / Reconciled Analysis |
|---:|---|---|
| 1 | **Question ID** | `Q-M22-034` |
| 2 | **Affected Candidate IDs** | `CAND-203` `BreakpointShow`, `CAND-204` `BreakpointHide` |
| 3 | **Candidate Names** | `BreakpointShow`, `BreakpointHide` |
| 4 | **Primary Taxonomy Category** | `CAT-050` *(Ref: `CAT-050`)* |
| 5 | **Existing Scope Classification** | `CAND-203`=`PROPOSED`; `CAND-204`=`NEEDS_DECISION` |
| 6 | **Existing Provenance** | `CAND-203`=`PROPOSED`; `CAND-204`=`PROPOSED` |
| 7 | **Existing Architecture Classification** | `CAND-203`=`STYLED_WITH_BASIC_BEHAVIOR`; `CAND-204`=`STYLED_WITH_BASIC_BEHAVIOR` |
| 8 | **Existing Platform Classification** | `CAND-203`=`SHARED_CONTRACT_WEB_NATIVE`; `CAND-204`=`SHARED_CONTRACT_WEB_NATIVE` |
| 9 | **Source Evidence** | `EVRA-DOC-129` Sec. 2.7, `EVRA-DOC-130` L93 *(Reqs verified: `FR-001`, `FR-005`, `PLR-001`)* |
| 10 | **Architectural Constraints** | `EVRA-ADR-001` (no cycles), `EVRA-ADR-003` (3 tiers), `EVRA-DOC-151` (platform), `EVRA-DOC-180` (1 owner / `CAT-001`–`050`) |
| 11 | **Duplicate / Boundary Concern** | Utility pair check (`BreakpointShow` vs. `BreakpointHide`) |
| 12 | **Resolution Alternatives** | `MERGE_AS_ALIAS` (`BreakpointHide` -> `CAND-203` `BreakpointShow`) \| `KEEP_SEPARATE` |
| 13 | **Recommended Outcome** | `MERGE_AS_ALIAS` -> `CAND-203` `BreakpointShow` *(Independent Review Outcome preserved: `ACCEPT_RECOMMENDATION`)* |
| 14 | **Technical Rationale** | Conditional visibility above vs. below a breakpoint shares 100% of breakpoint matching logic; boolean invert avoids dual exports. |
| 15 | **Consumer API Impact** | Single responsive visibility guard (`BreakpointShow` `above`/`below`). |
| 16 | **Web Implementation Implications** | Evaluates CSS/matchMedia consistently. |
| 17 | **Native Implementation Implications** | Uses RN `useWindowDimensions()` + theme breakpoints. |
| 18 | **Accessibility Implications (`WCAG 2.2 AA`)** | Ensures hidden content removes focusable elements cleanly. |
| 19 | **Testing Implications** | Single responsive visibility test suite. |
| 20 | **Scope & Release Implications** | Merges `CAND-204` into `CAND-203` (`PROPOSED` pending Maintainer scope ruling). *(Blocks `M2.2.4` IDs: `Yes`)* |
| 21 | **Required Maintainer Ruling** | Explicit Maintainer selection between alternatives on `DEC-M223-Q34` |
| 22 | **Final Decision Status** | **`PENDING_MAINTAINER_DECISION`** |
| 23 | **Decision Provenance** | `RECONCILED_M2231_PROPOSAL` *(Maintainer ruling pending)* |

### `Q-M22-035` (`DismissableLayer`, `OutsidePressDetector`) — Independent Review: `REJECT_RECOMMENDATION`

| Field # | Attribute | Recorded Evidence / Reconciled Analysis |
|---:|---|---|
| 1 | **Question ID** | `Q-M22-035` |
| 2 | **Affected Candidate IDs** | `CAND-190` `DismissableLayer`, `CAND-207` `OutsidePressDetector` |
| 3 | **Candidate Names** | `DismissableLayer`, `OutsidePressDetector` |
| 4 | **Primary Taxonomy Category** | `CAT-050` *(Ref: `CAT-050`, `CAT-046`)* |
| 5 | **Existing Scope Classification** | `CAND-190`=`IN_SCOPE`; `CAND-207`=`NEEDS_DECISION` |
| 6 | **Existing Provenance** | `CAND-190`=`PROPOSED`; `CAND-207`=`PROPOSED` |
| 7 | **Existing Architecture Classification** | `CAND-190`=`HEADLESS_AND_STYLED`; `CAND-207`=`HEADLESS_AND_STYLED` |
| 8 | **Existing Platform Classification** | `CAND-190`=`SHARED_CONTRACT_WEB_NATIVE`; `CAND-207`=`SHARED_CONTRACT_WEB_NATIVE` |
| 9 | **Source Evidence** | `EVRA-DOC-129` Sec. 2.7, `EVRA-DOC-130` L93 *(Reqs verified: `FR-008`, `PLR-001`, `A11Y-004`)* |
| 10 | **Architectural Constraints** | `EVRA-ADR-001` (no cycles), `EVRA-ADR-003` (3 tiers), `EVRA-DOC-151` (platform), `EVRA-DOC-180` (1 owner / `CAT-001`–`050`) |
| 11 | **Duplicate / Boundary Concern** | Non-modal vs. modal separation `M22-FND-011` (`OutsidePressDetector` `CAT-050` vs. `DismissableLayer` `CAT-046` — `M2231-FND-001`) |
| 12 | **Resolution Alternatives** | `KEEP_SEPARATE` (`CAND-207` `OutsidePressDetector` retained as `CAT-050` non-modal wrapper over shared `@evra-ui/core` listener) \| `MERGE_AS_ALIAS` (to hook) |
| 13 | **Recommended Outcome** | `KEEP_SEPARATE` (`STYLED_WITH_BASIC_BEHAVIOR`, `CAT-050`) *(Independent Review Outcome preserved: `REJECT_RECOMMENDATION`)* |
| 14 | **Technical Rationale** | Adopts Independent Review `REJECT_RECOMMENDATION` (`M2231-FND-001`): `DismissableLayer` (`CAT-046`, `HEADLESS_AND_STYLED`) owns modal Escape + focusout stacks, while `OutsidePressDetector` (`CAT-050`, `STYLED_WITH_BASIC_BEHAVIOR`) provides a clean declarative non-modal wrapper for inline search/cards without forcing manual RN view refs onto consumers; both coordinate cleanly via one `@evra-ui/core` listener. |
| 15 | **Consumer API Impact** | Keep `<OutsidePressDetector onOutsidePress>` distinct from modal `<DismissableLayer>`. |
| 16 | **Web Implementation Implications** | Shares single document pointerdown listener registry (`0` listener conflicts). |
| 17 | **Native Implementation Implications** | Wraps non-modal RN `View` ref/responder cleanly (`RN runtime verification required`). |
| 18 | **Accessibility Implications (`WCAG 2.2 AA`)** | Avoids conflating Escape modal focus layers with non-modal inline dismissal (`WCAG 2.2 AA`). |
| 19 | **Testing Implications** | Independent tests verify inline click-away + layered Esc priority. |
| 20 | **Scope & Release Implications** | Promotes `CAND-207` to `IN_SCOPE` in `CAT-050` (`STYLED_WITH_BASIC_BEHAVIOR`, `SHARED_CONTRACT_WEB_NATIVE`). *(Blocks `M2.2.4` IDs: `Yes`)* |
| 21 | **Required Maintainer Ruling** | Explicit Maintainer selection between alternatives on `DEC-M223-Q35` |
| 22 | **Final Decision Status** | **`PENDING_MAINTAINER_DECISION`** |
| 23 | **Decision Provenance** | `RECONCILED_M2231_PROPOSAL` *(Maintainer ruling pending)* |

### `Q-M22-036` (`ChartTooltip`, `ChartContainer`) — Independent Review: `ACCEPT_WITH_MODIFICATION`

| Field # | Attribute | Recorded Evidence / Reconciled Analysis |
|---:|---|---|
| 1 | **Question ID** | `Q-M22-036` |
| 2 | **Affected Candidate IDs** | `CAND-109` `ChartTooltip`, `CAND-103` `ChartContainer` |
| 3 | **Candidate Names** | `ChartTooltip`, `ChartContainer` |
| 4 | **Primary Taxonomy Category** | `CAT-023` *(Ref: `CAT-023`)* |
| 5 | **Existing Scope Classification** | `CAND-109`=`NEEDS_DECISION`; `CAND-103`=`PROPOSED` |
| 6 | **Existing Provenance** | `CAND-109`=`SOURCE_DERIVED`; `CAND-103`=`PROPOSED` |
| 7 | **Existing Architecture Classification** | `CAND-109`=`HEADLESS_AND_STYLED`; `CAND-103`=`HEADLESS_AND_STYLED` |
| 8 | **Existing Platform Classification** | `CAND-109`=`SHARED_CONTRACT_WEB_NATIVE`; `CAND-103`=`SHARED_CONTRACT_WEB_NATIVE` |
| 9 | **Source Evidence** | `SRC-003` L109 (`ChartTooltip`), `EVRA-DOC-130` L38, `EVRA-DOC-183` Sec. 3 *(Reqs verified: `FR-008`, `PLR-009`, `A11Y-004`)* |
| 10 | **Architectural Constraints** | `EVRA-ADR-001` (no cycles), `EVRA-ADR-003` (3 tiers), `EVRA-DOC-151` (platform), `EVRA-DOC-180` (1 owner / `CAT-001`–`050`) |
| 11 | **Duplicate / Boundary Concern** | Subcomponent ownership (`ChartTooltip` -> `CAND-103` `ChartContainer`, `M2221-FND-001`) |
| 12 | **Resolution Alternatives** | `COMPOUND_SUBCOMPONENT` (`CAND-109` -> `CAND-103` `ChartContainer`) \| `KEEP_SEPARATE` |
| 13 | **Recommended Outcome** | `COMPOUND_SUBCOMPONENT` -> `CAND-103` `ChartContainer` *(Independent Review Outcome preserved: `ACCEPT_WITH_MODIFICATION`)* |
| 14 | **Technical Rationale** | Depends entirely on `ChartContainer` series coordinate Context; retains `SRC-003` L109 provenance trace inside `ChartContainer` (`CAND-103` scope requires Maintainer `IN_SCOPE` vs `DEFERRED` ruling under `M2231-FND-004`). |
| 15 | **Consumer API Impact** | Consume as `<ChartContainer.Tooltip>` (`Q-021` Wave 3). |
| 16 | **Web Implementation Implications** | Positioned chart scrub readout + shared tooltip formatting. |
| 17 | **Native Implementation Implications** | RN touch-scrub readout overlay inside chart container. |
| 18 | **Accessibility Implications (`WCAG 2.2 AA`)** | Keyboard-accessible data point focus scrub readout. |
| 19 | **Testing Implications** | Tested tightly against `ChartContainer` scales. |
| 20 | **Scope & Release Implications** | `CAND-109` parent-owned under `CAND-103` (`SRC-003` L109 preserved). *(Blocks `M2.2.4` IDs: `Yes`)* |
| 21 | **Required Maintainer Ruling** | Explicit Maintainer selection between alternatives on `DEC-M223-Q36` |
| 22 | **Final Decision Status** | **`PENDING_MAINTAINER_DECISION`** |
| 23 | **Decision Provenance** | `RECONCILED_M2231_PROPOSAL` *(Maintainer ruling pending)* |

### `Q-M22-037` (`ToastViewport`, `Toast`, `ToastProvider`) — Independent Review: `ACCEPT_WITH_MODIFICATION`

| Field # | Attribute | Recorded Evidence / Reconciled Analysis |
|---:|---|---|
| 1 | **Question ID** | `Q-M22-037` |
| 2 | **Affected Candidate IDs** | `CAND-116` `ToastViewport`, `CAND-113` `Toast`, `CAND-115` `ToastProvider` |
| 3 | **Candidate Names** | `ToastViewport`, `Toast`, `ToastProvider` |
| 4 | **Primary Taxonomy Category** | `CAT-025` *(Ref: `CAT-025`)* |
| 5 | **Existing Scope Classification** | `CAND-116`=`NEEDS_DECISION`; `CAND-113`=`IN_SCOPE`; `CAND-115`=`IN_SCOPE` |
| 6 | **Existing Provenance** | `CAND-116`=`PROPOSED`; `CAND-113`=`PROPOSED`; `CAND-115`=`PROPOSED` |
| 7 | **Existing Architecture Classification** | `CAND-116`=`HEADLESS_AND_STYLED`; `CAND-113`=`HEADLESS_AND_STYLED`; `CAND-115`=`HEADLESS_AND_STYLED` |
| 8 | **Existing Platform Classification** | `CAND-116`=`SHARED_CONTRACT_WEB_NATIVE`; `CAND-113`=`SHARED_CONTRACT_WEB_NATIVE`; `CAND-115`=`SHARED_CONTRACT_WEB_NATIVE` |
| 9 | **Source Evidence** | `EVRA-DOC-126` Sec. 2.2, `EVRA-DOC-183` Sec. 3 *(Reqs verified: `FR-008`, `PLR-004`, `A11Y-012`)* |
| 10 | **Architectural Constraints** | `EVRA-ADR-001` (no cycles), `EVRA-ADR-003` (3 tiers), `EVRA-DOC-151` (platform), `EVRA-DOC-180` (1 owner / `CAT-001`–`050`) |
| 11 | **Duplicate / Boundary Concern** | Single deterministic owner (`ToastViewport` -> `CAND-115` `ToastProvider` only, `M2221-FND-001`) |
| 12 | **Resolution Alternatives** | `COMPOUND_SUBCOMPONENT` (`CAND-116` -> `CAND-115` `ToastProvider` strictly) \| `KEEP_SEPARATE` |
| 13 | **Recommended Outcome** | `COMPOUND_SUBCOMPONENT` -> `CAND-115` `ToastProvider` *(Independent Review Outcome preserved: `ACCEPT_WITH_MODIFICATION`)* |
| 14 | **Technical Rationale** | Closes `M2231-FND-002`: `CAND-115 ToastProvider` owns notification queue & viewport mount; `CAND-113 Toast` is the card item rendered inside it. |
| 15 | **Consumer API Impact** | Rendered automatically or via `<ToastProvider.Viewport>`. |
| 16 | **Web Implementation Implications** | Fixed portal region `<ol aria-label='Notifications'>`. |
| 17 | **Native Implementation Implications** | RN safe-area absolute floating overlay container. |
| 18 | **Accessibility Implications (`WCAG 2.2 AA`)** | Preserves `F6`/landmark region navigation & `WCAG 2.2 AA` reflow. |
| 19 | **Testing Implications** | Tested within `ToastProvider` integration suite. |
| 20 | **Scope & Release Implications** | `CAND-116` deterministically parent-owned by `CAND-115` (`IN_SCOPE`). *(Blocks `M2.2.4` IDs: `Yes`)* |
| 21 | **Required Maintainer Ruling** | Explicit Maintainer selection between alternatives on `DEC-M223-Q37` |
| 22 | **Final Decision Status** | **`PENDING_MAINTAINER_DECISION`** |
| 23 | **Decision Provenance** | `RECONCILED_M2231_PROPOSAL` *(Maintainer ruling pending)* |

### `Q-M22-038` (`FormLabel`, `FormHelperText`, `FormErrorMessage`, `FormField`) — Independent Review: `ACCEPT_RECOMMENDATION`

| Field # | Attribute | Recorded Evidence / Reconciled Analysis |
|---:|---|---|
| 1 | **Question ID** | `Q-M22-038` |
| 2 | **Affected Candidate IDs** | `CAND-033` `FormLabel`, `CAND-034` `FormHelperText`, `CAND-035` `FormErrorMessage`, `CAND-031` `FormField` |
| 3 | **Candidate Names** | `FormLabel`, `FormHelperText`, `FormErrorMessage`, `FormField` |
| 4 | **Primary Taxonomy Category** | `CAT-007` *(Ref: `CAT-007`)* |
| 5 | **Existing Scope Classification** | `CAND-033`=`IN_SCOPE`; `CAND-034`=`IN_SCOPE`; `CAND-035`=`IN_SCOPE`; `CAND-031`=`IN_SCOPE` |
| 6 | **Existing Provenance** | `CAND-033`=`SOURCE_DERIVED`; `CAND-034`=`SOURCE_DERIVED`; `CAND-035`=`PROPOSED`; `CAND-031`=`PROPOSED` |
| 7 | **Existing Architecture Classification** | `CAND-033`=`STYLED_ONLY`; `CAND-034`=`STYLED_ONLY`; `CAND-035`=`STYLED_ONLY`; `CAND-031`=`HEADLESS_AND_STYLED` |
| 8 | **Existing Platform Classification** | `CAND-033`=`SHARED_CONTRACT_WEB_NATIVE`; `CAND-034`=`SHARED_CONTRACT_WEB_NATIVE`; `CAND-035`=`SHARED_CONTRACT_WEB_NATIVE`; `CAND-031`=`SHARED_CONTRACT_WEB_NATIVE` |
| 9 | **Source Evidence** | `SRC-003` L568 (`FormLabel`, `FormHelperText`), `EVRA-DOC-130` L48–49 *(Reqs verified: `FR-001`, `FR-009`, `A11Y-002`, `PLR-006`)* |
| 10 | **Architectural Constraints** | `EVRA-ADR-001` (no cycles), `EVRA-ADR-003` (3 tiers), `EVRA-DOC-151` (platform), `EVRA-DOC-180` (1 owner / `CAT-001`–`050`) |
| 11 | **Duplicate / Boundary Concern** | Cross-form atoms vs. parent children (`FormLabel`, `FormHelperText`, `FormErrorMessage` vs. `FormField`) |
| 12 | **Resolution Alternatives** | `KEEP_SEPARATE` (standalone shared form atoms in `CAT-007`) \| `COMPOUND_SUBCOMPONENT` |
| 13 | **Recommended Outcome** | `KEEP_SEPARATE` *(Independent Review Outcome preserved: `ACCEPT_RECOMMENDATION`)* |
| 14 | **Technical Rationale** | `SRC-003` L568 explicitly mandates `FormLabel` & `FormHelperText`; all 3 are reused across `CAT-008`–`014` without forcing `FormField`. |
| 15 | **Consumer API Impact** | Export standalone AND auto-wire cleanly inside `FormField`. |
| 16 | **Web Implementation Implications** | Renders `<label>`, `<p>`/`<div>`, & `<p role='alert'>`. |
| 17 | **Native Implementation Implications** | RN `<Text>` + `nativeID` / `accessibilityLiveRegion`. |
| 18 | **Accessibility Implications (`WCAG 2.2 AA`)** | Guarantees `for`/`aria-describedby`/`aria-errormessage` compliance. |
| 19 | **Testing Implications** | Retains focused atomic ARIA & required-indicator tests. |
| 20 | **Scope & Release Implications** | `CAND-033`/`034`/`035` stay `IN_SCOPE` standalone in `CAT-007`. *(Blocks `M2.2.4` IDs: `Yes`)* |
| 21 | **Required Maintainer Ruling** | Explicit Maintainer selection between alternatives on `DEC-M223-Q38` |
| 22 | **Final Decision Status** | **`PENDING_MAINTAINER_DECISION`** |
| 23 | **Decision Provenance** | `RECONCILED_M2231_PROPOSAL` *(Maintainer ruling pending)* |

### `Q-M22-039` (`TextField`, `FormField`, `Input`) — Independent Review: `ACCEPT_RECOMMENDATION`

| Field # | Attribute | Recorded Evidence / Reconciled Analysis |
|---:|---|---|
| 1 | **Question ID** | `Q-M22-039` |
| 2 | **Affected Candidate IDs** | `CAND-038` `TextField`, `CAND-031` `FormField`, `CAND-037` `Input` |
| 3 | **Candidate Names** | `TextField`, `FormField`, `Input` |
| 4 | **Primary Taxonomy Category** | `CAT-008` *(Ref: `CAT-008`, `CAT-007`)* |
| 5 | **Existing Scope Classification** | `CAND-038`=`IN_SCOPE`; `CAND-031`=`IN_SCOPE`; `CAND-037`=`IN_SCOPE` |
| 6 | **Existing Provenance** | `CAND-038`=`SOURCE_DERIVED`; `CAND-031`=`PROPOSED`; `CAND-037`=`SOURCE_DERIVED` |
| 7 | **Existing Architecture Classification** | `CAND-038`=`STYLED_WITH_BASIC_BEHAVIOR`; `CAND-031`=`HEADLESS_AND_STYLED`; `CAND-037`=`STYLED_WITH_BASIC_BEHAVIOR` |
| 8 | **Existing Platform Classification** | `CAND-038`=`SHARED_CONTRACT_WEB_NATIVE`; `CAND-031`=`SHARED_CONTRACT_WEB_NATIVE`; `CAND-037`=`SHARED_CONTRACT_WEB_NATIVE` |
| 9 | **Source Evidence** | `SRC-003` L568 (`TextField`, `Input`), `EVRA-DOC-130` L46–47 *(Reqs verified: `FR-009`, `CBR-011` (`PROPOSED`), `A11Y-002`)* |
| 10 | **Architectural Constraints** | `EVRA-ADR-001` (no cycles), `EVRA-ADR-003` (3 tiers), `EVRA-DOC-151` (platform), `EVRA-DOC-180` (1 owner / `CAT-001`–`050`) |
| 11 | **Duplicate / Boundary Concern** | Composition contract (`TextField` vs. `FormField` + `Input`) |
| 12 | **Resolution Alternatives** | `KEEP_SEPARATE` (`TextField` strictly composes `FormField` + `Input`) \| `MERGE_AS_ALIAS` |
| 13 | **Recommended Outcome** | `KEEP_SEPARATE` (Strict Composition Contract) *(Independent Review Outcome preserved: `ACCEPT_RECOMMENDATION`)* |
| 14 | **Technical Rationale** | Both `TextField` & `Input` appear in `SRC-003` L568; gating `Blocks M2.2.4 = Yes` confirms spec delegation contract before canonical IDs are locked (`M2231-FND-005`). |
| 15 | **Consumer API Impact** | Atomic `<Input>` + convenience `<TextField>` delegating to `FormField` + `Input`. |
| 16 | **Web Implementation Implications** | Zero duplicated DOM `<input>` refs or focus rings. |
| 17 | **Native Implementation Implications** | RN `<TextInput>` shared across `Input` and `TextField`. |
| 18 | **Accessibility Implications (`WCAG 2.2 AA`)** | Single ARIA `useId()` wiring source in `FormField`. |
| 19 | **Testing Implications** | Avoids testing validation state twice. |
| 20 | **Scope & Release Implications** | Both `CAND-038` & `CAND-037` stay `IN_SCOPE` in `CAT-008`. *(Blocks `M2.2.4` IDs: `Yes`)* |
| 21 | **Required Maintainer Ruling** | Explicit Maintainer selection between alternatives on `DEC-M223-Q39` |
| 22 | **Final Decision Status** | **`PENDING_MAINTAINER_DECISION`** |
| 23 | **Decision Provenance** | `RECONCILED_M2231_PROPOSAL` *(Maintainer ruling pending)* |

### `Q-M22-040` (`NavBar`, `NavRail`, `AppShell`) — Independent Review: `ACCEPT_RECOMMENDATION`

| Field # | Attribute | Recorded Evidence / Reconciled Analysis |
|---:|---|---|
| 1 | **Question ID** | `Q-M22-040` |
| 2 | **Affected Candidate IDs** | `CAND-071` `NavBar`, `CAND-072` `NavRail`, `CAND-131` `AppShell` |
| 3 | **Candidate Names** | `NavBar`, `NavRail`, `AppShell` |
| 4 | **Primary Taxonomy Category** | `CAT-015` *(Ref: `CAT-015`, `CAT-030`)* |
| 5 | **Existing Scope Classification** | `CAND-071`=`IN_SCOPE`; `CAND-072`=`PROPOSED`; `CAND-131`=`PROPOSED` |
| 6 | **Existing Provenance** | `CAND-071`=`PROPOSED`; `CAND-072`=`PROPOSED`; `CAND-131`=`PROPOSED` |
| 7 | **Existing Architecture Classification** | `CAND-071`=`HEADLESS_AND_STYLED`; `CAND-072`=`HEADLESS_AND_STYLED`; `CAND-131`=`HEADLESS_AND_STYLED` |
| 8 | **Existing Platform Classification** | `CAND-071`=`SHARED_CONTRACT_WEB_NATIVE`; `CAND-072`=`WEB_PRIMARY_NATIVE_ADAPTED`; `CAND-131`=`SHARED_CONTRACT_WEB_NATIVE` |
| 9 | **Source Evidence** | `EVRA-DOC-124` Sec. 2.1, `EVRA-DOC-127` Sec. 2.1 *(Reqs verified: `FR-001`, `FR-008`, `A11Y-004`)* |
| 10 | **Architectural Constraints** | `EVRA-ADR-001` (no cycles), `EVRA-ADR-003` (3 tiers), `EVRA-DOC-151` (platform), `EVRA-DOC-180` (1 owner / `CAT-001`–`050`) |
| 11 | **Duplicate / Boundary Concern** | Slot integration contract (`NavBar`, `NavRail` `CAT-015` inside `AppShell` `CAT-030`) |
| 12 | **Resolution Alternatives** | `KEEP_SEPARATE` (strict slot contract, `CAT-015` vs. `CAT-030`) \| `COMPOUND_SUBCOMPONENT` |
| 13 | **Recommended Outcome** | `KEEP_SEPARATE` (Strict Slot Contract) *(Independent Review Outcome preserved: `ACCEPT_RECOMMENDATION`)* |
| 14 | **Technical Rationale** | `NavRail` (`PROPOSED`) & `AppShell` (`PROPOSED`) + `NavBar` (`IN_SCOPE`) require finalized slot ownership before `M2.2.4` IDs (`M2231-FND-005`). |
| 15 | **Consumer API Impact** | Pass `<NavBar>`/`<NavRail>` into `<AppShell header nav>` slots. |
| 16 | **Web Implementation Implications** | Enforces single `<header>`/`<nav>` landmark without nested `<nav>`. |
| 17 | **Native Implementation Implications** | Adapts smoothly to bottom/drawer navigation shells in RN. |
| 18 | **Accessibility Implications (`WCAG 2.2 AA`)** | Landmark & `SkipLink` compatibility verified across shell + nav. |
| 19 | **Testing Implications** | Clean separation keeps `CAT-015` free of shell layout. |
| 20 | **Scope & Release Implications** | Retains primary ownership in `CAT-015` & `CAT-030`. *(Blocks `M2.2.4` IDs: `Yes`)* |
| 21 | **Required Maintainer Ruling** | Explicit Maintainer selection between alternatives on `DEC-M223-Q40` |
| 22 | **Final Decision Status** | **`PENDING_MAINTAINER_DECISION`** |
| 23 | **Decision Provenance** | `RECONCILED_M2231_PROPOSAL` *(Maintainer ruling pending)* |

### `Q-M22-041` (`ToastProvider`, `EvraProvider`) — Independent Review: `ACCEPT_RECOMMENDATION`

| Field # | Attribute | Recorded Evidence / Reconciled Analysis |
|---:|---|---|
| 1 | **Question ID** | `Q-M22-041` |
| 2 | **Affected Candidate IDs** | `CAND-115` `ToastProvider`, `CAND-180` `EvraProvider` |
| 3 | **Candidate Names** | `ToastProvider`, `EvraProvider` |
| 4 | **Primary Taxonomy Category** | `CAT-025` *(Ref: `CAT-025`, `CAT-044`)* |
| 5 | **Existing Scope Classification** | `CAND-115`=`IN_SCOPE`; `CAND-180`=`IN_SCOPE` |
| 6 | **Existing Provenance** | `CAND-115`=`PROPOSED`; `CAND-180`=`PROPOSED` |
| 7 | **Existing Architecture Classification** | `CAND-115`=`HEADLESS_AND_STYLED`; `CAND-180`=`HEADLESS_AND_STYLED` |
| 8 | **Existing Platform Classification** | `CAND-115`=`SHARED_CONTRACT_WEB_NATIVE`; `CAND-180`=`SHARED_CONTRACT_WEB_NATIVE` |
| 9 | **Source Evidence** | `EVRA-DOC-126` Sec. 2.2, `EVRA-DOC-129` Sec. 2.1 *(Reqs verified: `FR-001`, `PLR-004`, `A11Y-012`)* |
| 10 | **Architectural Constraints** | `EVRA-ADR-001` (no cycles), `EVRA-ADR-003` (3 tiers), `EVRA-DOC-151` (platform), `EVRA-DOC-180` (1 owner / `CAT-001`–`050`) |
| 11 | **Duplicate / Boundary Concern** | Provider ownership (`ToastProvider` `CAT-025` vs. `EvraProvider` `CAT-044`) |
| 12 | **Resolution Alternatives** | `KEEP_SEPARATE` (`CAT-025` primary owner, composed optionally by `EvraProvider`) \| Migrate to `CAT-044` |
| 13 | **Recommended Outcome** | `KEEP_SEPARATE` *(Independent Review Outcome preserved: `ACCEPT_RECOMMENDATION`)* |
| 14 | **Technical Rationale** | Notification queue semantics belong squarely to `CAT-025` (`Feedback`); `EvraProvider` (`CAT-044`) is a convenience root aggregator. |
| 15 | **Consumer API Impact** | `ToastProvider` lives in `CAT-025`; `<EvraProvider withToast />` composes it. |
| 16 | **Web Implementation Implications** | Preserves strict downward `Feedback -> Infrastructure` dependency (`ADR-001`). |
| 17 | **Native Implementation Implications** | Mirrors identical React Context aggregation on Native. |
| 18 | **Accessibility Implications (`WCAG 2.2 AA`)** | Single mounted live-region queue when composed once at root. |
| 19 | **Testing Implications** | Prevents pulling `Toast` bundle into apps using only `ThemeProvider`. |
| 20 | **Scope & Release Implications** | Confirms `CAND-115` stays `IN_SCOPE` in `CAT-025`. *(Blocks `M2.2.4` IDs: `Yes`)* |
| 21 | **Required Maintainer Ruling** | Explicit Maintainer selection between alternatives on `DEC-M223-Q41` |
| 22 | **Final Decision Status** | **`PENDING_MAINTAINER_DECISION`** |
| 23 | **Decision Provenance** | `RECONCILED_M2231_PROPOSAL` *(Maintainer ruling pending)* |

### `Q-M22-042` (`Kbd`) — Independent Review: `REQUIRES_MAINTAINER_CLARIFICATION`

| Field # | Attribute | Recorded Evidence / Reconciled Analysis |
|---:|---|---|
| 1 | **Question ID** | `Q-M22-042` |
| 2 | **Affected Candidate IDs** | `CAND-161` `Kbd` |
| 3 | **Candidate Names** | `Kbd` |
| 4 | **Primary Taxonomy Category** | `CAT-038` *(Ref: `CAT-038`)* |
| 5 | **Existing Scope Classification** | `CAND-161`=`IN_SCOPE` |
| 6 | **Existing Provenance** | `CAND-161`=`PROPOSED` |
| 7 | **Existing Architecture Classification** | `CAND-161`=`STYLED_ONLY` |
| 8 | **Existing Platform Classification** | `CAND-161`=`WEB_ONLY` |
| 9 | **Source Evidence** | `EVRA-DOC-128` Sec. 2.3, `EVRA-DOC-151` *(Reqs verified: `FR-001`, `PLR-009`, `TSR-003`)* |
| 10 | **Architectural Constraints** | `EVRA-ADR-001` (no cycles), `EVRA-ADR-003` (3 tiers), `EVRA-DOC-151` (platform), `EVRA-DOC-180` (1 owner / `CAT-001`–`050`) |
| 11 | **Duplicate / Boundary Concern** | Platform clarification (`Kbd` `WEB_ONLY` vs. Native desktop/doc chip) |
| 12 | **Resolution Alternatives** | `KEEP_SEPARATE` (`WEB_ONLY`) \| Reclassify `SHARED_CONTRACT_WEB_NATIVE` (Native styled keycap) |
| 13 | **Recommended Outcome** | `REQUIRES_MAINTAINER_CLARIFICATION` (Proposed: `WEB_ONLY`) *(Independent Review Outcome preserved: `REQUIRES_MAINTAINER_CLARIFICATION`)* |
| 14 | **Technical Rationale** | Defensible `<kbd>` semantic Web-only control (`EVRA-DOC-151`), yet macOS Catalyst / iPad hardware-keyboard or RN doc UIs could optionally use a keycap badge; Maintainer platform ruling required. |
| 15 | **Consumer API Impact** | Export `@evra-ui/react/kbd` (`WEB_ONLY`) OR cross-platform keycap chip. |
| 16 | **Web Implementation Implications** | Semantic `<kbd>` tag with keycap border CSS Vars. |
| 17 | **Native Implementation Implications** | Omitted if `WEB_ONLY`; `<Text>` badge chip if Native-adapted. |
| 18 | **Accessibility Implications (`WCAG 2.2 AA`)** | Screen readers recognize `<kbd>` semantics cleanly on Web. |
| 19 | **Testing Implications** | Web-only snapshot/a11y test coverage. |
| 20 | **Scope & Release Implications** | Maintainer confirms `WEB_ONLY` vs `SHARED_CONTRACT_WEB_NATIVE` for `CAND-161`. *(Blocks `M2.2.4` IDs: `Yes`)* |
| 21 | **Required Maintainer Ruling** | Explicit Maintainer selection between alternatives on `DEC-M223-Q42` |
| 22 | **Final Decision Status** | **`PENDING_MAINTAINER_DECISION`** |
| 23 | **Decision Provenance** | `RECONCILED_M2231_PROPOSAL` *(Maintainer ruling pending)* |

### `Q-M22-043` (`SplitButton`, `Button`, `Menu`) — Independent Review: `ACCEPT_RECOMMENDATION`

| Field # | Attribute | Recorded Evidence / Reconciled Analysis |
|---:|---|---|
| 1 | **Question ID** | `Q-M22-043` |
| 2 | **Affected Candidate IDs** | `CAND-021` `SplitButton`, `CAND-017` `Button`, `CAND-078` `Menu` |
| 3 | **Candidate Names** | `SplitButton`, `Button`, `Menu` |
| 4 | **Primary Taxonomy Category** | `CAT-003` *(Ref: `CAT-003`, `CAT-017`)* |
| 5 | **Existing Scope Classification** | `CAND-021`=`PROPOSED`; `CAND-017`=`IN_SCOPE`; `CAND-078`=`IN_SCOPE` |
| 6 | **Existing Provenance** | `CAND-021`=`PROPOSED`; `CAND-017`=`SOURCE_DERIVED`; `CAND-078`=`SOURCE_DERIVED` |
| 7 | **Existing Architecture Classification** | `CAND-021`=`HEADLESS_AND_STYLED`; `CAND-017`=`STYLED_WITH_BASIC_BEHAVIOR`; `CAND-078`=`HEADLESS_AND_STYLED` |
| 8 | **Existing Platform Classification** | `CAND-021`=`SHARED_CONTRACT_WEB_NATIVE`; `CAND-017`=`SHARED_CONTRACT_WEB_NATIVE`; `CAND-078`=`SHARED_CONTRACT_WEB_NATIVE` |
| 9 | **Source Evidence** | `EVRA-DOC-122` Sec. 2.3, `EVRA-DOC-182` (`PROPOSED`) *(Reqs verified: `FR-001`, `FR-008`, `A11Y-004`)* |
| 10 | **Architectural Constraints** | `EVRA-ADR-001` (no cycles), `EVRA-ADR-003` (3 tiers), `EVRA-DOC-151` (platform), `EVRA-DOC-180` (1 owner / `CAT-001`–`050`) |
| 11 | **Duplicate / Boundary Concern** | Architecture tier (`SplitButton`: `HEADLESS_AND_STYLED` vs. `STYLED_WITH_BASIC_BEHAVIOR` wrapper) |
| 12 | **Resolution Alternatives** | `STYLED_WITH_BASIC_BEHAVIOR` (composing `Button` + `Menu`) \| Keep `HEADLESS_AND_STYLED` |
| 13 | **Recommended Outcome** | `STYLED_WITH_BASIC_BEHAVIOR` (Wrapper) *(Independent Review Outcome preserved: `ACCEPT_RECOMMENDATION`)* |
| 14 | **Technical Rationale** | Composing `CAND-017` `Button` + `CAND-078` `Menu` prevents duplicating `Menu` popup/roving state inside `CAT-003` (`EVRA-ADR-003`). |
| 15 | **Consumer API Impact** | Dual-action `<SplitButton>` delegating popup/roving behavior directly to `Menu`. |
| 16 | **Web Implementation Implications** | CSS Modules joined-button group + focus ring alignment. |
| 17 | **Native Implementation Implications** | RN `View` joined `Pressable` + `Menu` modal. |
| 18 | **Accessibility Implications (`WCAG 2.2 AA`)** | Preserves separate labeled primary action + menu trigger (`aria-haspopup='menu'`). |
| 19 | **Testing Implications** | Avoids duplicating `Menu` keyboard tests in `CAT-003`. |
| 20 | **Scope & Release Implications** | Recommends promoting `CAND-021` to `IN_SCOPE` as `STYLED_WITH_BASIC_BEHAVIOR`. *(Blocks `M2.2.4` IDs: `Yes`)* |
| 21 | **Required Maintainer Ruling** | Explicit Maintainer selection between alternatives on `DEC-M223-Q43` |
| 22 | **Final Decision Status** | **`PENDING_MAINTAINER_DECISION`** |
| 23 | **Decision Provenance** | `RECONCILED_M2231_PROPOSAL` *(Maintainer ruling pending)* |

### `Q-M22-044` (`ErrorBoundary`, `Portal`) — Independent Review: `ACCEPT_RECOMMENDATION`

| Field # | Attribute | Recorded Evidence / Reconciled Analysis |
|---:|---|---|
| 1 | **Question ID** | `Q-M22-044` |
| 2 | **Affected Candidate IDs** | `CAND-201` `ErrorBoundary` *(plus non-styled infrastructure primitives `CAND-183`/`188`/`193`/`196`)* |
| 3 | **Candidate Names** | `ErrorBoundary`, `Portal` |
| 4 | **Primary Taxonomy Category** | `CAT-049` *(Ref: `CAT-049` *(and `CAT-045`–`048`)*)* |
| 5 | **Existing Scope Classification** | `CAND-201`=`IN_SCOPE`; `CAND-183`=`IN_SCOPE` |
| 6 | **Existing Provenance** | `CAND-201`=`PROPOSED`; `CAND-183`=`SOURCE_ADAPTED` |
| 7 | **Existing Architecture Classification** | `CAND-201`=`HEADLESS_AND_STYLED`; `CAND-183`=`HEADLESS_AND_STYLED` |
| 8 | **Existing Platform Classification** | `CAND-201`=`SHARED_CONTRACT_WEB_NATIVE`; `CAND-183`=`SHARED_CONTRACT_WEB_NATIVE` |
| 9 | **Source Evidence** | `EVRA-ADR-003`, `EVRA-DOC-150`, `EVRA-DOC-130` L91 *(Reqs verified: `FR-001`, `PLR-001`, `PLR-002`, `NFR-025`)* |
| 10 | **Architectural Constraints** | `EVRA-ADR-001` (no cycles), `EVRA-ADR-003` (3 tiers), `EVRA-DOC-151` (platform), `EVRA-DOC-180` (1 owner / `CAT-001`–`050`) |
| 11 | **Duplicate / Boundary Concern** | Tier taxonomy compliance (`ErrorBoundary` + headless infra primitives under `EVRA-ADR-003`) |
| 12 | **Resolution Alternatives** | `KEEP_SEPARATE` (`HEADLESS_AND_STYLED` per `ADR-003`, 0 inline visual styles) \| Create 4th tier (FORBIDDEN) |
| 13 | **Recommended Outcome** | `HEADLESS_AND_STYLED` (`KEEP_TIER`) *(Independent Review Outcome preserved: `ACCEPT_RECOMMENDATION`)* |
| 14 | **Technical Rationale** | `EVRA-ADR-003` explicitly locks `3` tiers (forbidding `HEADLESS_ONLY`); behavioral infrastructure primitives belong in `HEADLESS_AND_STYLED` with `0` required visual CSS unless an optional fallback UI slot is provided. |
| 15 | **Consumer API Impact** | Behavior-only exports (`Portal`, `FocusScope`, `RovingFocusGroup`, `ErrorBoundary`) with optional `fallback` UI slot. |
| 16 | **Web Implementation Implications** | Zero CSS Modules required on pure behavioral guards. |
| 17 | **Native Implementation Implications** | Zero StyleSheet styles required unless `ErrorFallback` passed. |
| 18 | **Accessibility Implications (`WCAG 2.2 AA`)** | Enforces focus/live/error boundary recovery cleanly across Web/Native. |
| 19 | **Testing Implications** | Verifies class-error catch, focus restoration, and cleanup. |
| 20 | **Scope & Release Implications** | Confirms `CAND-201` (`IN_SCOPE`) and `CAND-183`/`188`/`193`/`196` retain `HEADLESS_AND_STYLED`. *(Blocks `M2.2.4` IDs: `Yes`)* |
| 21 | **Required Maintainer Ruling** | Explicit Maintainer selection between alternatives on `DEC-M223-Q44` |
| 22 | **Final Decision Status** | **`PENDING_MAINTAINER_DECISION`** |
| 23 | **Decision Provenance** | `RECONCILED_M2231_PROPOSAL` *(Maintainer ruling pending)* |
