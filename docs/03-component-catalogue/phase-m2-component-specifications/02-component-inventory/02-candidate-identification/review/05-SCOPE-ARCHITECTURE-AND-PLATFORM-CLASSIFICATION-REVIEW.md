# Phase 03 M2.2.2.1 — Scope, Architecture, and Platform Classification Review

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-224` |
| **Title** | Phase 03 M2.2.2.1 — Scope, Architecture, and Platform Classification Review |
| **Version** | `1.0.0` |
| **Status** | `IN_REVIEW` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Independent Principal Software Architect & Cross-Platform Specialist |
| **Reviewer** | Maintainer (`Ezhil` — Pending Formal Review) |
| **Purpose** | Independently evaluate Field `#8 Scope Status` (Dimension D), `ProductCard` permanent exclusion, Field `#9 Architecture Classification` (`EVRA-ADR-003`), and Field `#11 Platform Coverage` (`EVRA-DOC-151`) across all `207` candidate records (Dimension E). |
| **Scope** | Dimensions D & E across `EVRA-DOC-207`–`214` and `EVRA-DOC-216`. |
| **Related Documents** | [04-ARCHITECTURE-CLASSIFICATION-STANDARD.md](../../../01-governance/04-ARCHITECTURE-CLASSIFICATION-STANDARD.md), [05-PLATFORM-COVERAGE-STANDARD.md](../../../01-governance/05-PLATFORM-COVERAGE-STANDARD.md), [04-SCOPE-AND-PROVENANCE-RULES.md](../../01-governance/04-SCOPE-AND-PROVENANCE-RULES.md), [12-CANDIDATE-SCOPE-AND-PROVENANCE-ASSESSMENT.md](../12-CANDIDATE-SCOPE-AND-PROVENANCE-ASSESSMENT.md) |

---

## 1. Dimension D — Scope Status & Exclusions Review

| Scope Value (`#8`) | Observed Count | Governance Verification Result |
|---|---:|---|
| **`IN_SCOPE`** | `86` | `85` of `86` hold clear M1/`EVRA-DOC-130` consensus. **Exception (`M2221-FND-001`):** `CAND-109` `ChartTooltip` sits at `IN_SCOPE` + `Public Component: Yes` while simultaneously marked `Compound Subcomponent` with Field `#24` asking whether it remains parent-owned or gets a standalone ID. Additionally, `CAND-033`–`035` (`FormLabel`/`HelperText`/`ErrorMessage`) & `CAND-038` (`TextField`) warrant `M2.2.3` export clarity (`M2221-FND-004`). |
| **`PROPOSED`** | `72` | Valid architecture/catalogue proposals cleanly marked `Public Component: Proposed`; `0` premature `EVRA-COMP-NNN` allocations; `Q-021` heavy widgets carry `PROPOSED (Wave 3 - Q-021)` decoupling accurately. |
| **`NEEDS_DECISION`** | `48` | Properly flags duplicate synonyms and compound boundary questions without silent merges; **`1` mapping omission** (`CAND-116` `ToastViewport` lacks a `Q-M22-NNN` ID in `EVRA-DOC-217`, logged in `M2221-FND-001`). |
| **`DEFERRED`** | `0` | Valid outcome (`Q-021` kept heavy widgets as `PROPOSED`/`IN_SCOPE` architectural catalog items without binding them to Wave-1 release). |
| **`OUT_OF_SCOPE`** | **`1`** | **`CAND-092` `ProductCard` (`SRC-003` L576):** Permanently `OUT_OF_SCOPE`, `Component ID: NONE`, `Architecture Classification: N/A`, `Platform Coverage: N/A`, `Public Component: No` (`EVRA-DOC-009` Sec. 4 & `DEC-P3-M1-003`). Verified `100%` compliant. |

---

## 2. Dimension E — Architecture (`EVRA-ADR-003`) & Platform (`EVRA-DOC-151`) Review

### 2.1 Per-Component Architecture Tier Audit (`EVRA-ADR-003` & `Q-020`)
* **Counts Verified:** `STYLED_ONLY` = `54` | `STYLED_WITH_BASIC_BEHAVIOR` = `39` | `HEADLESS_AND_STYLED` = `113` | `N/A` = `1` (`ProductCard`). Zero prohibited 4th-tier values (`HEADLESS_ONLY` = `0`).
* **Mixed-Tier Category Rule Verified:** Mixed categories prove individual component classification rather than category cloning (e.g., `CAT-019` mixes `Card`/`StatCard` `STYLED_ONLY` vs. `Accordion`/`Collapsible` `HEADLESS_AND_STYLED`; `CAT-021` mixes `Table` `STYLED_ONLY` vs. `DataTable` `HEADLESS_AND_STYLED`; `CAT-045` mixes `Overlay` `STYLED_WITH_BASIC_BEHAVIOR` vs. `Portal` `HEADLESS_AND_STYLED`; `CAT-049` mixes `ClientOnly` `STYLED_WITH_BASIC_BEHAVIOR` vs. `ErrorBoundary` `HEADLESS_AND_STYLED`).
* **Targeted Review Question Logged (`M2221-FND-004`):** Non-styled lifecycle/infrastructure primitives (`CAND-201` `ErrorBoundary`, `CAND-183` `Portal`, `CAND-188` `FocusScope`, `CAND-193` `LiveRegion`, `CAND-196` `FloatingAnchor`) carry `"0 direct styling"` under Field `#20` while typed `HEADLESS_AND_STYLED` because `EVRA-ADR-003` intentionally admits no `HEADLESS_ONLY` tier. Because `CAND-201` `ErrorBoundary` itself asks in Field `#24` (`Confirm HEADLESS_AND_STYLED vs. pure React ErrorBoundary primitive`), this tier mapping should be formally confirmed in `M2.2.3`. Similarly, check `CAND-021` `SplitButton` and `CAND-178` `FeatureBeacon` dismiss/composition boundary in `M2.2.3`.

### 2.2 Platform Coverage Audit (`EVRA-DOC-151`)
* **Counts Verified:** `SHARED_CONTRACT_WEB_NATIVE` = `176` | `WEB_PRIMARY_NATIVE_ADAPTED` = `25` | `WEB_ONLY` = `5` | `NATIVE_ONLY` = `0` | `N/A` = `1`.
* **Runtime Boundary Separation:** All `206` active/pending entries strictly avoid DOM/CSS imports in `@evra-ui/core` (`#16`), separate CSS Modules + `--evra-*` Web rendering (`#17`) from RN `Pressable`/`Modal`/`StyleSheet` + `CON-008`-compliant fallbacks (`#18`), and treat `WEB_ONLY` justifications (`Kbd`, `SkipLink`, `ClientOnly`, `NoSsr`, `ThemeInitScript`) plus `NATIVE_ONLY = 0` evaluation (`EVRA-DOC-214` Sec. 3.1) accurately.
* **Minor Platform Check:** `CAND-161` `Kbd` (`WEB_ONLY`) flags an open check against an optional Native decorative keycap chip (`Field #24`); routed to `Q-M22-039` in `M2221-FND-004`.
