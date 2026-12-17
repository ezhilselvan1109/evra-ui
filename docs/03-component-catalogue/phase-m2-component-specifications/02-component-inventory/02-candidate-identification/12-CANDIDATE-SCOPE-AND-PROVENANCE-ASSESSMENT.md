# Phase 03 M2.2.2 — Candidate Scope, Provenance, Architecture & Platform Rollup

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-216` |
| **Title** | Phase 03 M2.2.2 — Candidate Scope, Provenance, Architecture & Platform Rollup |
| **Version** | `1.1.0` |
| **Status** | `APPROVED` |
| **Approved Date** | `2026-12-17` |
| **Approved By** | `Ezhil` *(Maintainer — `DEC-P3-M2-012` `APPROVE_M2_2_2`)* |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Software Architect & Governance Auditor |
| **Reviewer** | Maintainer (`Ezhil` — Approved `2026-12-17`) |
| **Purpose** | Provide machine-verified rollup statistics across all `207` candidate records (`CAND-001`–`CAND-207`) for Scope Status, Provenance (`EVRA-DOC-182` crosswalk), `ADR-003` tiering, Platform Coverage (`EVRA-DOC-151`), Composition Role, and `Q-021` priority decoupling. |
| **Scope** | Aggregated statistical and compliance verification across `EVRA-DOC-207`–`214`; `0` canonical `EVRA-COMP-NNN` IDs allocated. |
| **Related Documents** | [04-SCOPE-AND-PROVENANCE-RULES.md](../01-governance/04-SCOPE-AND-PROVENANCE-RULES.md), [04-ARCHITECTURE-CLASSIFICATION-STANDARD.md](../../01-governance/04-ARCHITECTURE-CLASSIFICATION-STANDARD.md), [05-PLATFORM-COVERAGE-STANDARD.md](../../01-governance/05-PLATFORM-COVERAGE-STANDARD.md), [04-M1-2-Q021-RESOLUTION.md](../../../phase-m1-2-ratification/04-M1-2-Q021-RESOLUTION.md) |

---

## 1. Domain-by-Domain Scope & Count Breakdown (`207` Candidate Records)

| Domain | Categories | Candidates Total | `IN_SCOPE` | `PROPOSED` | `NEEDS_DECISION` | `DEFERRED` | `OUT_OF_SCOPE` | `EVRA-COMP-NNN` Allocated |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| 1. Foundation | `CAT-001`–`CAT-006` (`6`) | `29` | `11` | `7` | `11` | `0` | `0` | `0` |
| 2. Forms | `CAT-007`–`CAT-014` (`8`) | `40` | `20` | `13` | `7` | `0` | `0` | `0` |
| 3. Navigation | `CAT-015`–`CAT-017` (`3`) | `12` | `6` | `5` | `1` | `0` | `0` | `0` |
| 4. Data Display | `CAT-018`–`CAT-023` (`6`) | `28` | `9` | `13` | `5` | `0` | **`1`** (`ProductCard`) | `0` |
| 5. Feedback | `CAT-024`–`CAT-029` (`6`) | `21` | `12` | `2` | `7` | `0` | `0` | `0` |
| 6. Advanced Layout | `CAT-030`–`CAT-035` (`6`) | `19` | `5` | `9` | `5` | `0` | `0` | `0` |
| 7. Specialized | `CAT-036`–`CAT-043` (`8`) | `29` | `3` | `20` | `6` | `0` | `0` | `0` |
| 8. Infrastructure | `CAT-044`–`CAT-050` (`7`) | `29` | `19` | `3` | `7` | `0` | `0` | `0` |
| **Totals** | **`50` / `50` (`100%`)** | **`207`** | **`85`** | **`72`** | **`49`** | **`0`** | **`1`** | **`0`** |

---

## 2. Authoritative Matrix Rollups (`100%` Traceable Across `207` Records)

### 2.1 Provenance Rollup (`EVRA-DOC-182` Sec. 2 Non-Inheritance Verification)
| Inventory Provenance (Field `#22`) | Count | Mapped M2.1 Spec Value (`EVRA-DOC-148`) | Verified Basis & Notes |
|---|---:|---|---|
| **`SOURCE_DERIVED`** | **`39`** | `SOURCE_DERIVED` (`38` active/pending; `1` `OUT_OF_SCOPE` excluded `ProductCard`) | Verbatim inspected `SRC-003` symbols tracked in `EVRA-DOC-130` (`Button`, `Input`, `Select`, `Dialog`, `Calendar`, `ThemeProvider`, etc.). Zero unverified claims. |
| **`SOURCE_ADAPTED`** | **`2`** | `SOURCE_ADAPTED` | `CAND-183` `Portal` (`SRC-003` L110 `DOM Utilities` normalized) & `CAND-154` `CalendarHeaderControls` (`SRC-003` L571 `"Navigation"` disambiguated). |
| **`PROPOSED`** | **`166`** | `NEW_CANONICAL` *(upon `M2.2.3` acceptance)* | Authored from ratified M1 domain catalogues (`EVRA-DOC-122`–`129`), Phase 01 requirements (`EVRA-DOC-027`), and Phase 02 architecture (`EVRA-ADR-001`–`011`). |
| **`UNRESOLVED`** | **`0`** | No automatic mapping | Zero ungrounded provenance records remain (`41` `SRC-003` tracked entries = `39 + 2`). |
| **Total** | **`207`** | — | Preserves M1 category provenance (`6` / `2` / `42`) separately without category-to-component inheritance. |

### 2.2 Architecture Classification Rollup (`EVRA-ADR-003` & `DEC-P3-M1-002` / `Q-020`)
| Classification Tier (Field `#9`) | Candidate Count | Percentage | Core Architectural Summary |
|---|---:|---:|---|
| **`STYLED_ONLY`** | **`54`** | `26.1%` | Static layout, typographic, card, surface, divider, skeleton, and visual presentation components (`./server` RSC eligible where static). |
| **`STYLED_WITH_BASIC_BEHAVIOR`** | **`39`** | `18.8%` | Single-control triggers/inputs/spinners/progress/alerts with localized press/fallback/copy state; zero public headless wrapper. |
| **`HEADLESS_AND_STYLED`** | **`113`** | `54.6%` | Stateful widgets, overlays, keyboard roving/trapping primitives, providers, portals, and heavy data/scheduling widgets (`REC-013` split). |
| **`N/A`** | **`1`** | `0.5%` | Strictly `CAND-092` `ProductCard` (`OUT_OF_SCOPE`). |
| **Total** | **`207`** | **`100.0%`** | Zero 4th-tier inventions (`HEADLESS_ONLY` = `0`). |

### 2.3 Platform Coverage Rollup (`EVRA-DOC-151`)
| Platform Coverage Label (Field `#11`) | Candidate Count | Explicit Entities / Justification |
|---|---:|---|
| **`SHARED_CONTRACT_WEB_NATIVE`** | **`176`** | Cross-platform contract backed by separate Web CSS Modules/`@evra-ui/react` and Native `StyleSheet`/`@evra-ui/native` implementations. |
| **`WEB_PRIMARY_NATIVE_ADAPTED`** | **`25`** | Desktop-ergonomic capabilities (`DataTable`, `FileUpload`, `Dropzone`, `Tooltip`, `HoverCard`, `ContextMenu`, `SplitPane`, `CommandPalette`, `RichTextEditor`, `DiffViewer`, `RovingFocusGroup`, `ScrollLock`, etc.) paired with adapted Native fallbacks (`PLR-009`, `CON-008`). |
| **`WEB_ONLY`** | **`5`** | Strictly DOM/browser primitives: `CAND-161` `Kbd`, `CAND-195` `SkipLink`, `CAND-199` `ClientOnly`, `CAND-200` `NoSsr`, `CAND-202` `ThemeInitScript`. |
| **`NATIVE_ONLY`** | **`0`** | Evaluated explicitly across `CAT-001`–`050` (`EVRA-DOC-214` Sec. 3.1): mobile UI patterns (`BottomSheet`, `ActionSheet`, `SafeAreaContainer`) keep clean Web counterparts; OS-native C++/Swift hardware bridges are `OUT_OF_SCOPE` (`CON-008`). |
| **`N/A`** | **`1`** | Strictly `CAND-092` `ProductCard` (`OUT_OF_SCOPE`). |

### 2.4 Composition Role & Public Export Rollup (`EVRA-DOC-181` Field `#12`–`#13`)
* `Standalone Component`: **`90`** | `Compound Root`: **`79`** | `Compound Subcomponent` (explicitly surfaced for `M2.2.3` ruling): **`9`** | `Provider`: **`6`** | `Infrastructure Primitive`: **`23`** (`Total = 207`).
* `Public Component`: `Yes` = **`85`** (`IN_SCOPE`), `Proposed` = **`121`** (`72` `PROPOSED` + `49` `NEEDS_DECISION`), `No` = **`1`** (`OUT_OF_SCOPE` `ProductCard`).

---

## 3. Permanent Exclusions & `Q-021` Heavy-Widget Priority Decoupling

1. **Permanent Domain Exclusion (`ProductCard`):** `CAND-092` `ProductCard` (`SRC-003` L576) is recorded cleanly in `CAT-019` (`EVRA-DOC-210`) as `Scope Status: OUT_OF_SCOPE`, `Component ID: NONE`, `Architecture Classification: N/A`, `Platform Coverage: N/A`, `Public Component: No`.
2. **Heavy-Widget Priority Decoupling (`DEC-P3-M1-003` / `Q-021`):** All candidate inclusions across `DataTable`, `Data Visualization`, `FileUpload`/`Dropzone`, `SplitPane`, `EventCalendar`, `CommandPalette`, `RichTextEditor`/`MarkdownEditor`, `DiffViewer`/`TerminalLogViewer`, `SortableList`/`SortableGrid`, `FilterBar`/`QueryBuilder`, and `Tour` establish **conceptual inventory coverage only** and carry `Wave Classification: PROPOSED (Wave 3 - Q-021)` with zero Wave-1 release commitment.
