# Phase 03 M2.2.2.3 — Cross-Document Consistency & Metadata Audit

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-244` |
| **Title** | Phase 03 M2.2.2.3 — Cross-Document Consistency & Metadata Audit |
| **Version** | `1.0.0` |
| **Status** | `APPROVED` |
| **Approved Date** | `2026-12-17` |
| **Approved By** | `Ezhil` *(Maintainer — `DEC-P3-M2-012` `APPROVE_M2_2_2`)* |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Independent Principal Software Architect & Verification Auditor |
| **Reviewer** | Maintainer (`Ezhil` — Approved `2026-12-17`) |
| **Purpose** | Independently recalculate all candidate scope, provenance, architecture, platform, and rollup metrics directly from `EVRA-DOC-207`–`214`, cross-check parity across `EVRA-DOC-205`–`238`, verify document registry continuity (`EVRA-DOC-001`–`247`), and audit metadata & automated QA scripts. |
| **Scope** | Full repository cross-check across all `258` `.md` docs/ADRs (`EVRA-DOC-001`–`247` + `11` ADRs) with `0` modified baseline files. |
| **Related Documents** | [12-CANDIDATE-SCOPE-AND-PROVENANCE-ASSESSMENT.md](../12-CANDIDATE-SCOPE-AND-PROVENANCE-ASSESSMENT.md), [14-M2-2-2-VALIDATION-AND-QA-REPORT.md](../14-M2-2-2-VALIDATION-AND-QA-REPORT.md), [09-M2-2-2-2-COMPLETION-AND-HANDOVER-REPORT.md](../ratification/09-M2-2-2-2-COMPLETION-AND-HANDOVER-REPORT.md) |

---

## 1. Independently Recalculated Parity Table (`100%` Match Across All Documents)

Recalculated programmatically via `independent_m2223_verify.py` directly from `EVRA-DOC-207`–`214` and compared against `EVRA-DOC-205`, `216`, `217`, `218`, `219`, and `EVRA-DOC-230`–`238`:

| Attribute | Independently Recalculated Count | Reported Count in `EVRA-DOC-216`/`219`/`238` | Exact Match? |
|---|---:|---:|---|
| Taxonomy categories | `50` (`6`/`8`/`3`/`6`/`6`/`6`/`8`/`7`) | `50` | Yes |
| Candidate records | `207` (`CAND-001`–`CAND-207`) | `207` | Yes |
| `IN_SCOPE` | `85` (`11`,`20`,`6`,`9`,`12`,`5`,`3`,`19`) | `85` | Yes |
| `PROPOSED` | `72` (`7`,`13`,`5`,`13`,`2`,`9`,`20`,`3`) | `72` | Yes |
| `NEEDS_DECISION` | `49` (`11`,`7`,`1`,`5`,`7`,`5`,`6`,`7`) | `49` | Yes |
| `DEFERRED` | `0` | `0` | Yes |
| `OUT_OF_SCOPE` | `1` (`CAND-092` `ProductCard`) | `1` | Yes |
| `Public Component` (`Yes` / `Proposed` / `No`) | `85` / `121` / `1` | `85` / `121` / `1` | Yes |
| `SOURCE_DERIVED` | `39` | `39` | Yes |
| `SOURCE_ADAPTED` | `2` (`Portal`, `CalendarHeaderControls`) | `2` | Yes |
| `PROPOSED` provenance | `166` | `166` | Yes |
| `UNRESOLVED` provenance | `0` | `0` | Yes |
| `ADR-003` (`STYLED_ONLY` / `BASIC` / `HEADLESS` / `N/A`) | `54` / `39` / `113` / `1` | `54` / `39` / `113` / `1` | Yes |
| `EVRA-DOC-151` (`SHARED` / `WEB_PRIM` / `WEB` / `NATIVE` / `N/A`) | `176` / `25` / `5` / `0` / `1` | `176` / `25` / `5` / `0` / `1` | Yes |
| Open questions (`Q-M22-001`–`044`) | `44` | `44` | Yes |
| Collision findings (`M22-FND-001`–`011`) | `11` | `11` | Yes |
| Canonical component IDs allocated | `0` (`206` `UNASSIGNED` + `1` `NONE`) | `0` | Yes |

---

## 2. Metadata, Baseline Immutability & QA Script Inspection

1. **Registry & Lifecycle Verification:** `258` `.md` artifacts under `docs/`: `247` unique sequential `EVRA-DOC-001`–`247` (`0` duplicates, `0` gaps) + `11` unique `ACCEPTED` `EVRA-ADR-001`–`011`. Zero `EVRA-DOC-205`–`247` files claim `APPROVED` or include `Approved Date`/`Approved By`.
2. **Existing QA Script (`audit_m2222_qa.py`) Inspection Result:** Inspected the script's exact implementation prior to running it: all content assertions (27-column parsing, Phase 01 Req ID/qualifier validation, `0` shorthand refs, `44` 9-column questions, `49`/`49` `NEEDS_DECISION` coverage, `0` `EVRA-COMP-NNN` allocations, link resolution, table alignment, fence balance, `git diff --check`) passed with zero errors; its only failure (`Expected 16 git status entries, got 0`) reflects Maintainer commit `f32ea751` landing prior to `M2.2.2.3` (`M2223-FND-001` `LOW`).
3. **Baseline Immutability Verified via `git show --stat f32ea751`:** Zero diffs across Phase 00–02, `EVRA-ADR-001`–`011`, M1 taxonomy (`CAT-001`–`050`), M2.1, M2.2.1, and `review/` (`EVRA-DOC-220`–`229`).
4. **Markdown Hygiene:** Zero broken local links, zero unbalanced code fences, exact table columns, `git diff --check` exit `0`; `markdownlint` / `markdownlint-cli2` = **`NOT_RUN`** (tool unavailable).
