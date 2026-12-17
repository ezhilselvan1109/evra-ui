# Phase 03 M2.2.3 — Source Audit & Evidence Methodology

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-259` |
| **Title** | Phase 03 M2.2.3 — Source Audit & Evidence Methodology |
| **Version** | `1.0.0` |
| **Status** | `IN_REVIEW` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Software Architect & Independent Boundary Auditor |
| **Reviewer** | Maintainer (`Ezhil` — Pending Independent Review & M2.2.3 Rulings) |
| **Purpose** | Document the six mandatory architectural criteria (`Identity`, `Composition`, `API Duplication`, `Platform`, `Accessibility`, `Maintenance`), source-verification discipline, controlled collision outcome taxonomy, and strict distinction between verified facts and agent recommendations. |
| **Scope** | Applies to all `44` questions (`Q-M22-001`–`044`), `11` collision findings (`M22-FND-001`–`011`), and `207` candidate records inspected across `EVRA-DOC-207`–`217`. |
| **Related Documents** | [02-CANONICAL-COMPONENT-IDENTIFICATION-METHODOLOGY.md](../01-governance/02-CANONICAL-COMPONENT-IDENTIFICATION-METHODOLOGY.md), [04-SCOPE-AND-PROVENANCE-RULES.md](../01-governance/04-SCOPE-AND-PROVENANCE-RULES.md), [03-QUESTION-ADJUDICATION-MATRIX.md](./03-QUESTION-ADJUDICATION-MATRIX.md), [04-COLLISION-FINDING-ADJUDICATION.md](./04-COLLISION-FINDING-ADJUDICATION.md) |

---

## 1. Source Verification Audit Findings

Every question (`Q-M22-001`–`044`) and collision (`M22-FND-001`–`011`) was cross-checked directly against committed `EVRA-DOC-207`–`214` (27 columns), `EVRA-DOC-215`, `EVRA-DOC-217`, `EVRA-DOC-130` (`41` `SRC-003` tracked symbols), `EVRA-DOC-027` (`186` requirements), `EVRA-DOC-150`/`151`, and `EVRA-ADR-001`–`011`:

1. **Zero Silent Contradictions Between Registers:** All `44` `Q-M22` entries map `100%` cleanly to all `49` `NEEDS_DECISION` candidates plus cross-cutting structural tensions (`Q-M22-010`, `038`–`044`), and all `11` `M22-FND` collision records link directly to `Q-M22-005`, `006`, `007`, `013`, `014`, `019`, `020`, `024`, `030`, `033`, and `035`.
2. **Evidence Gaps Flagged Transparently:** Where `M2.2.2` proposed consolidation purely for export trimming without evaluating independent prop ergonomics or native fallback behavior (`Q-M22-016` `Tag` vs. `Chip`, `Q-M22-021` `HoverCard` Native tap fallback, `Q-M22-024` `SplitPane` vs. `ResizablePanelGroup`, `Q-M22-035` `DismissableLayer` vs. `OutsidePressDetector`, `Q-M22-042` `Kbd`), independent analysis explicitly surfaces both sides rather than rubber-stamping existing recommendations.
3. **Controlled Outcome Vocabulary (`EVRA-DOC-259` Sec. 2):**
   * Collision / Overlap dispositions use strictly: `KEEP_SEPARATE` \| `MERGE_AS_ALIAS` \| `COMPOUND_SUBCOMPONENT` \| `DEPRECATE_ALIAS`.
   * Where a question strictly concerns **architecture tier**, **platform label**, **composition slot delegation**, or **scope promotion** (`Q-M22-036`–`044`) rather than a duplicate collision, this package pairs any applicable boundary value with explicit classification/contract recommendations (`PROMOTE_TO_IN_SCOPE` / `COMPOUND_SUBCOMPONENT`, `KEEP_WEB_ONLY` / `SHARED_CONTRACT_WEB_NATIVE`, `RECLASSIFY_TIER` / `KEEP_TIER`), always labeled `PENDING_MAINTAINER_DECISION`.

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

Every statement across `EVRA-DOC-260`–`272` preserves:
* **`VERIFIED_SOURCE_FACT`:** Direct row fields, requirement IDs, line references in `EVRA-DOC-027`, `130`, `207`–`217`.
* **`ARCHITECTURAL_CONSTRAINT`:** Binding rules from `EVRA-ADR-001`–`011`, `EVRA-DOC-121`, `148`–`151`, `179`–`183`.
* **`AGENT_RECOMMENDATION` (`PENDING_MAINTAINER_DECISION`):** Technically justified proposed outcome awaiting Maintainer (`Ezhil`) confirmation — **never recorded as an approved ruling or canonical ID assignment**.
