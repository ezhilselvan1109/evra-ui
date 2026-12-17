# Phase 03 M2.2.3 — Source Audit & Evidence Methodology

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-259` |
| **Title** | Phase 03 M2.2.3 — Source Audit & Evidence Methodology |
| **Version** | `1.1.0` |
| **Status** | `IN_REVIEW` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Software Architect & Independent Boundary Auditor |
| **Reviewer** | Maintainer (`Ezhil` — Pending M2.2.3.2 Verification & Formal M2.2.3 Rulings) |
| **Purpose** | Document the six mandatory architectural criteria (`Identity`, `Composition`, `API Duplication`, `Platform`, `Accessibility`, `Maintenance`), source-verification discipline, controlled collision outcome taxonomy, pre-v1 alias retirement policy (`M2231-FND-005`), and strict distinction between verified facts and agent recommendations. |
| **Scope** | Applies to all `44` questions (`Q-M22-001`–`044`), `11` collision findings (`M22-FND-001`–`011`), and `207` candidate records inspected across `EVRA-DOC-207`–`217` and reconciled in `M2.2.3.1` (`EVRA-DOC-273`–`287`). |
| **Related Documents** | [02-CANONICAL-COMPONENT-IDENTIFICATION-METHODOLOGY.md](../01-governance/02-CANONICAL-COMPONENT-IDENTIFICATION-METHODOLOGY.md), [04-SCOPE-AND-PROVENANCE-RULES.md](../01-governance/04-SCOPE-AND-PROVENANCE-RULES.md), [03-QUESTION-ADJUDICATION-MATRIX.md](./03-QUESTION-ADJUDICATION-MATRIX.md), [04-COLLISION-FINDING-ADJUDICATION.md](./04-COLLISION-FINDING-ADJUDICATION.md), [02-M2-2-3-1-SEVEN-FINDING-CLOSURE-MATRIX.md](./reconciliation/02-M2-2-3-1-SEVEN-FINDING-CLOSURE-MATRIX.md) |

---

## 1. Source Verification Audit Findings

Every question (`Q-M22-001`–`044`) and collision (`M22-FND-001`–`011`) was cross-checked directly against committed `EVRA-DOC-207`–`214` (27 columns), `EVRA-DOC-215`, `EVRA-DOC-217`, `EVRA-DOC-130` (`41` `SRC-003` tracked symbols), `EVRA-DOC-027` (`186` requirements), `EVRA-DOC-150`/`151`, and `EVRA-ADR-001`–`011`:

1. **Zero Silent Contradictions Between Registers:** All `44` `Q-M22` entries map `100%` cleanly to all `49` `NEEDS_DECISION` candidates plus cross-cutting structural tensions (`Q-M22-010`, `038`–`044`), and all `11` `M22-FND` collision records link directly to `Q-M22-005`, `006`, `007`, `013`, `014`, `019`, `020`, `024`, `030`, `033`, and `035`.
2. **Evidence Gaps Flagged & Reconciled (`M2231-FND-001`–`007`):** Independent technical review identified non-modal separation for `OutsidePressDetector` (`Q-M22-035` -> `KEEP_SEPARATE` in `CAT-050`, `REJECT_RECOMMENDATION`), `OverlayLayer` -> `DismissableLayer` decoupling (`Q-M22-030`), elimination of `6` dual `/` targets (`M2231-FND-002`), deterministic `HStack`/`VStack`/`Icon`/`Slider` contracts (`M2231-FND-003`), explicit `71`-row `PROPOSED` gate disclosure (`M2231-FND-004`), and `CBR-011 (PROPOSED)` marking (`M2231-FND-006`).
3. **Controlled Outcome Vocabulary & Pre-v1 Alias Semantics (`M2231-FND-005`):**
   * Collision / Overlap dispositions use strictly: `KEEP_SEPARATE` \| `MERGE_AS_ALIAS` \| `COMPOUND_SUBCOMPONENT` \| `DEPRECATE_ALIAS`.
   * Under pre-v1 library governance (`0` shipped public runtime APIs), **`DEPRECATE_ALIAS`** represents **`RETIRED_PRE_V1_ALIAS`** — immediate exclusion prior to `M2.2.4` canonical ID allocation (`0` v1 deprecated runtime shims minted; zero consumer migration burden).
   * Non-collision questions (`Q-M22-036`–`044`, plus `Q-M22-010`, `039`, `040`) retain `Blocks M2.2.4 = Yes` wherever contract/slot/tier lock affects canonical specs.

---

## 2. Six-Dimension Evaluation Rubric Applied Per Question

| Criterion | Diagnostic Checks Enforced Across `Q-M22-001`–`044` |
|---|---|
| **A. Component Identity** | Distinct consumer-facing responsibility, independent TypeScript prop/event surface, usefulness outside a parent root, and genuine primitive vs. trivial CSS wrapper check. |
| **B. Composition Role** | Clean separation between standalone export, parent-owned `Compound Subcomponent` (e.g., `ChartTooltip`, `ToastViewport`, `FloatingArrow`), named slot, hook (`useAnnounce`), or utility. |
| **C. API Duplication** | Evaluates prop union complexity (e.g., `RangeSlider`), state-machine divergence (`Combobox` vs. `Autocomplete`), notification/ARIA conflicts (`Toast` vs. `Snackbar`), and test duplication without collapsing genuinely distinct semantics (`Tag` vs. `Chip`). |
| **D. Platform Architecture** | Enforces strict separation between `EVRA-ADR-003` architecture tiers and `EVRA-DOC-151` platform coverage (`Kbd`, `HoverCard`, `ClientOnly`, `FileUpload`, `SplitPane`, `TextField`). |
| **E. Accessibility (`WCAG 2.2 AA`)** | Evaluates keyboard navigation, focus containment (`FocusScope`/`DismissableLayer`), live regions (`A11Y-020`), ARIA `role`/`labelledby`/`describedby` wiring (`FormField`), and React Native `accessibilityRole`/`accessibilityLabel` semantics. |
| **F. Long-Term Maintenance** | Balances test surface duplication, `@evra-ui/*` acyclic package boundaries (`EVRA-ADR-001`), API clarity, documentation load, and future extensibility. |

---

## 3. Authority Distinction Matrix

Every statement across `EVRA-DOC-260`–`287` preserves:
* **`VERIFIED_SOURCE_FACT`:** Direct row fields, requirement IDs, line references in `EVRA-DOC-027`, `130`, `207`–`217`.
* **`ARCHITECTURAL_CONSTRAINT`:** Binding rules from `EVRA-ADR-001`–`011`, `EVRA-DOC-121`, `148`–`151`, `179`–`183`.
* **`AGENT_RECOMMENDATION` (`PENDING_MAINTAINER_DECISION`):** Technically justified proposed outcome awaiting Maintainer (`Ezhil`) confirmation — **never recorded as an approved ruling or canonical ID assignment**.
