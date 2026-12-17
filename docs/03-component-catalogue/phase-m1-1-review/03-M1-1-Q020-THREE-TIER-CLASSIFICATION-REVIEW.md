# Phase 03 M1.1 — Q-020 Review: Three-Tier Component Classification (`ADR-003`)

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-135` |
| **Title** | Phase 03 M1.1 — Q-020 Review: Three-Tier Component Classification (`ADR-003`) |
| **Version** | `1.0.0` |
| **Status** | `APPROVED` |
| **Approved Date** | `2026-12-17` |
| **Approved By** | `Ezhil` *(Maintainer — `DEC-P3-M1-002` `ACCEPT`)* |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Software Architect & Component Architecture Reviewer |
| **Reviewer** | Maintainer (`Ezhil` — Approved `2026-12-17`) |
| **Purpose** | Audit M1's conformance to `EVRA-ADR-003`'s three component classifications (`STYLED_ONLY`, `STYLED_WITH_BASIC_BEHAVIOR`, `HEADLESS_AND_STYLED`), resolve `Q-020`, and recommend the binding per-component classification rule ahead of `M2` and `M3`. |
| **Scope** | Evaluates `Q-020` across `SRC-003` (`L273` vs `L648`), `EVRA-ADR-003`, `EVRA-DOC-047`, domain docs `EVRA-DOC-122`–`129`, and ownership matrix `EVRA-DOC-130`. |
| **Related Documents** | [ADR-003](../../02-architecture/adr/ADR-003-selective-hybrid-component-architecture.md), [11-SELECTIVE-HYBRID-COMPONENT-ARCHITECTURE.md](../../02-architecture/11-SELECTIVE-HYBRID-COMPONENT-ARCHITECTURE.md), [11-COMPONENT-CATEGORY-OWNERSHIP-MATRIX.md](../11-COMPONENT-CATEGORY-OWNERSHIP-MATRIX.md), [06-M1-1-FORMAL-MAINTAINER-DECISIONS.md](./06-M1-1-FORMAL-MAINTAINER-DECISIONS.md) |

---

## 1. Question Under Review (`Q-020`)

`Q-020` (`EVRA-DOC-006`, `EVRA-DOC-013` Sec. 16.2) asks whether `SRC-003` Section 4A's ambiguous `ComponentLayer` union (`"styled" | "headless" | "both"`) should be retired in favor of EVRA UI's accepted three-tier taxonomy (`STYLED_ONLY`, `STYLED_WITH_BASIC_BEHAVIOR`, `HEADLESS_AND_STYLED`), and how M1 categories relate to component tiers under `EVRA-ADR-003`.

---

## 2. Independent Audit Findings Against `EVRA-ADR-003`

1. **Full Adoption of Canonical 3-Tier Labels (`PASS`):** Every one of the `50` category specs in `EVRA-DOC-122`–`129` and every component row in `EVRA-DOC-130` exclusively uses `STYLED_ONLY`, `STYLED_WITH_BASIC_BEHAVIOR`, and `HEADLESS_AND_STYLED`. The rejected legacy `"styled" | "headless" | "both"` slug does not leak into any M1 contract.
2. **Heterogeneous Categories Must Not Lock One Tier (`M11-FND-001` — `LOW`, Clarification Required):**
   * *Observation:* Several categories naturally combine components across tiers—for example: `CAT-019` (`Card` = `STYLED_ONLY`, `Accordion` = `HEADLESS_AND_STYLED`), `CAT-020` (`List` = `STYLED_ONLY`, `TreeView` = `HEADLESS_AND_STYLED`), `CAT-021` (`Table` = `STYLED_ONLY`, `DataTable` = `HEADLESS_AND_STYLED`), `CAT-024` (`Banner` static vs dismissible `Alert`), and `CAT-045` (`Overlay` = `STYLED_WITH_BASIC_BEHAVIOR` vs `Portal` = `HEADLESS_AND_STYLED` in `EVRA-DOC-130`).
   * *Governance Rule Required:* Domain Field 14 tier notes summarize dominant patterns only. **A category is a taxonomy grouping; an individual component (`EVRA-COMP-xxx`) is the architectural classification unit.** Static visual widgets (`Box`, `Typography`, `Divider`, `Surface`, `Card`, `Table`) never inherit unnecessary headless hooks merely by sharing a domain or related category.
3. **Platform Separation (`REC-013`):** Shared state contracts (`useControllableState`, collection indexing, numeric clamping) stay inside `@evra-ui/core`; DOM focus/ARIA/keyboard stays in `@evra-ui/headless-web`; RN touch/modal/a11y stays in `@evra-ui/native/headless`.

---

## 3. Recommendation & Binding Decision (`Q-020` / `DEC-P3-M1-002`)

* **Reviewer Recommendation (M1.1 Historical):** **`ACCEPT`** *(with explicit binding per-component rule)*
* **Formal Maintainer Ruling (M1.2 — `2026-12-17`):** **`ACCEPT` (`APPROVED` by `Ezhil`, `DEC-P3-M1-002` — resolves `M11-FND-001` without altering `EVRA-ADR-003`)**
* **Proposed Binding Rule Once Accepted:**
  1. Retire `SRC-003` L273 `ComponentLayer = "styled" | "headless" | "both"` permanently in favor of `STYLED_ONLY | STYLED_WITH_BASIC_BEHAVIOR | HEADLESS_AND_STYLED` (`Q-020` resolved).
  2. Assign architectural tier **per component** in Phase 03 `M2` specifications and Phase 03 `M3` TypeScript registry entries—never forcing every component in a category into a single tier (`M11-FND-001`).
  3. Require every `HEADLESS_AND_STYLED` component spec in `M2` to justify headless extraction and preserve `@evra-ui/core` vs `@evra-ui/headless-web` vs `@evra-ui/native/headless` separation (`ADR-003`).
