# Phase 03 M2.2.2.1 — Finding Assessment & Reconciliation Recommendations

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-227` |
| **Title** | Phase 03 M2.2.2.1 — Finding Assessment & Reconciliation Recommendations |
| **Version** | `1.0.0` |
| **Status** | `IN_REVIEW` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Independent Principal Software Architect & Governance Auditor |
| **Reviewer** | Maintainer (`Ezhil` — Pending Formal Review) |
| **Purpose** | Independently assess all `11` existing M2.2 findings (`M22-FND-001`–`011`) in `EVRA-DOC-217` (Dimension G) and formally log `4` new M2.2.2.1 review findings (`M2221-FND-001`–`004`) with closure criteria and reconciliation steps. |
| **Scope** | Covers all existing M2.2 findings and new independent review findings under separate namespace `M2221-FND-NNN`; executes `0` edits against `EVRA-DOC-205`–`219`. |
| **Related Documents** | [13-UNRESOLVED-QUESTIONS-AND-OWNERSHIP-REGISTER.md](../13-UNRESOLVED-QUESTIONS-AND-OWNERSHIP-REGISTER.md), [04-SCOPE-AND-PROVENANCE-RULES.md](../../01-governance/04-SCOPE-AND-PROVENANCE-RULES.md), [09-FORMAL-M2-2-2-APPROVAL-RECOMMENDATION.md](./09-FORMAL-M2-2-2-APPROVAL-RECOMMENDATION.md) |

---

## 1. Independent Assessment of Existing Findings (`M22-FND-001`–`011`)

Inspection of `EVRA-DOC-217` Sec. 2 confirms all `11` existing findings comply with the `9`-field schema (`EVRA-DOC-182` Sec. 4), cite exact evidence, avoid silent closure, and accurately block `M2.2.4` ID allocation until resolved in `M2.2.3`:

| Finding Range | Severity & Count | Assessment Verdict | Observation / Advisory Note for `M2.2.3` |
|---|---|---|---|
| `M22-FND-001`–`003`, `005`–`009`, `011` | `MEDIUM` (`9` findings) | **VALIDATED — KEEP `BLOCKING` FOR `M2.2.4`** | All `9` (`Divider`/`Separator`, `Surface`/`Paper`, `FormField`/`FormControl`, `Menu`/`DropdownMenu`, `Toast`/`Snackbar`, `Progress` variants, `SplitPane`/`ResizablePanelGroup`, `Overlay`/`Backdrop`, `OutsidePressDetector`/`DismissableLayer`) require Maintainer decisions before ID allocation. |
| `M22-FND-004`, `010` | `LOW` (`2` findings) | **VALIDATED — RESOLVE IN `M2.2.3`** | `PinInput`/`OtpInput` and `ClientOnly`/`NoSsr` are appropriately logged cleanly (`NON_BLOCKING` for M2.2.2 acceptance, resolve at `M2.2.3` before ID minting). |
| **Additional Collision Parity Check** | Advisory Observation | **RECOMMEND TRACKING IN `M2.2.3`** | Ensure direct overlap pairs `CAND-138` `Drawer` vs `CAND-139` `SideSheet` (`Q-M22-025`) and `CAND-002` `Stack` vs `CAND-149` `ResponsiveStack` (`Q-M22-026`) also receive mandatory pre-`M2.2.4` adjudication alongside `M22-FND-001`–`011`. |

---

## 2. Independent M2.2.2.1 Review Findings Register (`M2221-FND-001`–`004`)

### `M2221-FND-001` — Scope-vs-Role Conflict on `CAND-109` (`ChartTooltip`) & Unmapped `NEEDS_DECISION` Candidate `CAND-116` (`ToastViewport`)
* **Finding ID:** `M2221-FND-001`
* **Title:** Scope-vs-Role Conflict on `CAND-109` (`ChartTooltip`) & Unmapped `NEEDS_DECISION` Candidate `CAND-116` (`ToastViewport`)
* **Severity:** `MEDIUM`
* **Affected documents:** `EVRA-DOC-210` (`06-DATA-DISPLAY-CANDIDATE-INVENTORY.md`), `EVRA-DOC-211` (`07-FEEDBACK-CANDIDATE-INVENTORY.md`), `EVRA-DOC-216`, `EVRA-DOC-217`, `EVRA-DOC-219`
* **Affected candidate references:** `CAND-109` (`ChartTooltip`), `CAND-116` (`ToastViewport`)
* **Evidence:** `EVRA-DOC-210` L48 sets `CAND-109` (`ChartTooltip`) to `Scope Status: IN_SCOPE`, `Public Component: Yes`, and `Composition Role: Compound Subcomponent` while Field `#24` asks whether it stays parent-owned or keeps a standalone `EVRA-COMP-NNN` ID (`M2.2.3`), conflicting with `EVRA-DOC-183` Sec. 3 (`Compound Subcomponent` -> `No` standalone ID unless promoted at `M2.2.3`). Meanwhile, `CAND-116` (`ToastViewport`, `Scope Status: NEEDS_DECISION` in `EVRA-DOC-211` L42) is the sole `NEEDS_DECISION` candidate omitted from `EVRA-DOC-217`'s `Q-M22-001`–`035` table despite `EVRA-DOC-217` L13 claiming coverage of all `48` `NEEDS_DECISION` candidates.
* **Impact:** Pre-judges standalone promotion of `ChartTooltip` ahead of `M2.2.3` and leaves `ToastViewport` unindexed in `Q-M22-001`–`035`.
* **Recommended correction:** During `M2.2.2.2`, add dedicated `Q-M22-036` (`ChartTooltip` + `ToastViewport`) in `EVRA-DOC-217`, shift `CAND-109` `Scope Status` to `NEEDS_DECISION` (`Public Component: Proposed`) pending `M2.2.3` ruling (or explicitly note parent-promoted rationale if `SRC-003` L109 is ratified standalone), and sync counts across `EVRA-DOC-216`/`219`.
* **Required authority:** Maintainer ratification of `M2.2.2.2` reconciliation + `M2.2.3` ownership ruling.
* **Closure criteria:** `100%` of `NEEDS_DECISION` items mapped 1:1 to `Q-M22-NNN` IDs and `0` `IN_SCOPE` rows marked `Compound Subcomponent` with unresolved standalone questions.
* **Status:** `OPEN`

### `M2221-FND-002` — Missing `PROPOSED` Qualifiers on `A11Y-019` and `TSR-016` Citations in Field `#21`
* **Finding ID:** `M2221-FND-002`
* **Title:** Missing `PROPOSED` Qualifiers on `A11Y-019` and `TSR-016` Citations in Field `#21`
* **Severity:** `MEDIUM`
* **Affected documents:** `EVRA-DOC-208` (`04-FORMS`), `EVRA-DOC-211` (`07-FEEDBACK`), `EVRA-DOC-213` (`09-SPECIALIZED`), `EVRA-DOC-214` (`10-INFRASTRUCTURE`)
* **Affected candidate references:** `CAND-051` (`Switch`), `CAND-117` (`Spinner`), `CAND-121` (`Skeleton`), `CAND-178` (`FeatureBeacon`), `CAND-179` (`ThemeProvider`)
* **Evidence:** `EVRA-DOC-027` (`L137`, `L218`) classifies `TSR-016` and `A11Y-019` as `PROPOSED` (not `APPROVED`). `EVRA-DOC-181` Field `#21` requires retaining `PROPOSED`/`DEFERRED`/`TARGET_PENDING` markers intact, yet `CAND-051`, `CAND-117`, `CAND-121`, `CAND-178` cite bare `A11Y-019`, and `CAND-179` cites range `TSR-001`–`016` without annotating `TSR-016 (PROPOSED)`.
* **Impact:** Risks downstream `M2.2.5`–`M2.3` specs treating unapproved Phase 01 requirements as `APPROVED`.
* **Recommended correction:** Append `(PROPOSED)` to `A11Y-019` across `CAND-051`, `117`, `121`, `178` and expand `CAND-179` Field `#21` to `` `TSR-001`–`015`, `TSR-016` (`PROPOSED`) `` during `M2.2.2.2`.
* **Required authority:** Documentation QA / `M2.2.2.2` Reconciliation (`0` requirement status changes).
* **Closure criteria:** Re-running automated traceability check finds `0` unmarked citations of `PROPOSED`/`DEFERRED` requirements across all `207` rows.
* **Status:** `OPEN`

### `M2221-FND-003` — Committed Baseline Delta (`59eea588` -> `664796d0`), Minor Editorial Typo & Document Reference Shorthand
* **Finding ID:** `M2221-FND-003`
* **Title:** Committed Baseline Delta (`59eea588` -> `664796d0`), Minor Editorial Typo & Document Reference Shorthand
* **Severity:** `LOW`
* **Affected documents:** `EVRA-DOC-207` (`CAND-001`), domain docs `EVRA-DOC-205`–`219` metadata/Field `#25`, `EVRA-DOC-218`/`219`
* **Affected candidate references:** `CAND-001` (`Box`) + `150` rows with abbreviated numeric refs in Field `#25`
* **Evidence:** (1) M2.2.2 reports reflect uncommitted `59eea588`, whereas `EVRA-DOC-205`–`219` are already committed at synchronized `HEAD = 664796d0`; (2) `EVRA-DOC-207` L37 (`CAND-001`) contains `"polymorhpic"`; (3) `150` Field `#25` cells use bare 3-digit shorthand (`003`, `130`, `149`, `180`) alongside `EVRA-ADR-*`/`EVRA-DOC-*`; (4) Domain files `EVRA-DOC-207`–`214` lack a `**Source References**` header metadata row (unlike `EVRA-DOC-122`–`129`) and use `Status: READY_FOR_REVIEW` (`M2.1`/`M2.2.1` convention vs. strict `EVRA-DOC-008` `IN_REVIEW` enum).
* **Impact:** Minor readability/audit traceability friction only; causes zero architectural ambiguity.
* **Recommended correction:** Fix `"polymorhpic"` -> `"polymorphic"` in `CAND-001`, expand bare shorthand tokens in Field `#25` where mixed (`EVRA-DOC-130`, etc.) or document convention explicitly, add `**Source References**` header rows to `EVRA-DOC-207`–`214`, and update baseline commit notes in `EVRA-DOC-218`/`219`.
* **Required authority:** Documentation QA / `M2.2.2.2` Reconciliation (status remains `READY_FOR_REVIEW` until Maintainer ratification).
* **Closure criteria:** Zero spelling typos, normalized `Decision Refs`, and updated baseline/metadata consistency verified across `EVRA-DOC-205`–`219`.
* **Status:** `OPEN`

### `M2221-FND-004` — Unindexed Cross-Category & Classification Tensions Requiring Formal `Q-M22` Questions (`Q-M22-037`–`040`)
* **Finding ID:** `M2221-FND-004`
* **Title:** Unindexed Cross-Category & Classification Tensions Requiring Formal `Q-M22` Questions (`Q-M22-037`–`040`)
* **Severity:** `MEDIUM`
* **Affected documents:** `EVRA-DOC-207`, `208`, `209`, `211`, `213`, `214`, `215`, `217`
* **Affected candidate references:** `CAND-021` (`SplitButton`), `CAND-033`–`035` (`FormLabel`/`HelperText`/`ErrorMessage`), `CAND-038` (`TextField`), `CAND-071`–`072` (`NavBar`/`NavRail`), `CAND-115` (`ToastProvider`), `CAND-161` (`Kbd`), `CAND-201` (`ErrorBoundary`)
* **Evidence:** Multiple rows explicitly flag `M2.2.3` ownership/tier/platform checks inside Field `#24` (forms composite/label export boundaries, `NavBar`/`NavRail` vs. `AppHeader`/`AppSidebar` slots, `ToastProvider` `CAT-025` vs. `CAT-044`, `Kbd` `WEB_ONLY` vs. Native decorative chip, `ErrorBoundary` `HEADLESS_AND_STYLED` without inline styling, `SplitButton` `HEADLESS_AND_STYLED` vs. pure `Button` + `Menu` wrapper), yet none are assigned tracked `Q-M22-NNN` IDs in `EVRA-DOC-217` Sec. 1.
* **Impact:** `M2.2.3` reviewers could overlook open questions hidden only inside individual domain Field `#24` cells.
* **Recommended correction:** Add `Q-M22-037`–`Q-M22-040` to `EVRA-DOC-217` Sec. 1 and cross-reference `NavBar`/`NavRail` vs. `AppShell` in `EVRA-DOC-215` Sec. 2 during `M2.2.2.2`.
* **Required authority:** `M2.2.2.2` Question Register reconciliation + Maintainer (`Ezhil`) rulings during `M2.2.3`.
* **Closure criteria:** Every non-trivial `M2.2.3` question raised in any domain Field `#24` traces directly to a tracked `Q-M22-NNN` row in `EVRA-DOC-217`.
* **Status:** `OPEN`
