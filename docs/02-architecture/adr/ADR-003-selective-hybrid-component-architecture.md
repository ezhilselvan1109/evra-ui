# EVRA-ADR-003 — Selective Hybrid Component Architecture Enforcement

| Field | Value |
|---|---|
| **ADR Identifier** | `EVRA-ADR-003` |
| **Title** | Enforcement Rules for Selective Hybrid Component Classification (`STYLED_ONLY`, `STYLED_WITH_BASIC_BEHAVIOR`, `HEADLESS_AND_STYLED`) |
| **Status** | `PROPOSED` |
| **Date** | `2026-12-16` |
| **Related Requirements** | `FR-001`–`FR-003`, `FR-009`, `FR-022`, `FR-035`, `FR-040`, `CBR-014`, `NFR-007`–`008`, `DTR-008` |
| **Related Open Questions** | `Q-003`, `Q-020` |
| **Related Architecture Documents** | [08-SHARED-FOUNDATION-ARCHITECTURE.md](../08-SHARED-FOUNDATION-ARCHITECTURE.md), [11-SELECTIVE-HYBRID-COMPONENT-ARCHITECTURE.md](../11-SELECTIVE-HYBRID-COMPONENT-ARCHITECTURE.md), [17-INTERACTION-AND-STATE-ARCHITECTURE.md](../17-INTERACTION-AND-STATE-ARCHITECTURE.md) |

---

## 1. Context
`EVRA-DOC-005` Sec. 4 approved the selective 3-tier Hybrid model (`STYLED_ONLY`, `STYLED_WITH_BASIC_BEHAVIOR`, `HEADLESS_AND_STYLED`). However, `SRC-003` contained two structural ambiguities: `Sec. 4A` (`L273`) used an incompatible `ComponentLayer` slug `"styled" | "headless" | "both"` (`Q-020`), and `Sec. 8` (`L666–670`) placed DOM `Focus management` and `Keyboard handling` inside a generic `Headless Primitive` (`REC-013`).

## 2. Problem Statement
How should Phase 02 formalize operational boundaries across the three tiers, map them onto `@evra-ui/core` / `headless-web` / `headless-native` / `react` / `native` (`Q-003`), and normalize future registry metadata (`Q-020`)?

## 3. Decision Drivers
* Avoid forcing headless primitives onto static or simple visual controls (`FR-001`, `EVRA-DOC-005` Sec. 4).
* Guarantee DOM focus/keyboard code never enters `@evra-ui/core` or Native (`CON-005`, `REC-013`).
* Align proportional testing obligations per tier (`DTR-008`).

## 4. Considered Options
* **Option A — Uniform Headless Wrappers Everywhere:** Contradicts approved `EVRA-DOC-005` baseline and adds boilerplate onto dividers/typography.
* **Option B — Strict Tier-Bounded Implementation & Separated Platform Headless Packages:** Confines pure state models to `@evra-ui/core`, assigns DOM/ARIA/Focus mechanics to `@evra-ui/headless-web` and RN/Touch/A11y to `@evra-ui/headless-native` **only** for `HEADLESS_AND_STYLED` components (plus shared internal primitive helpers where reused), and normalizes Phase 03/05 registry schemas to `STYLED_ONLY` | `STYLED_WITH_BASIC_BEHAVIOR` | `HEADLESS_AND_STYLED`.

## 5. Decision *(Proposed — Awaiting Maintainer Ruling)*
**Proposed Recommendation: Option B — Codify strict tier-bounded split and normalize registry classification enum (`Q-020`) while keeping Phase 03 M1 category authoring deferred (`Q-005`).**

## 6. Rationale
Separating `@evra-ui/core` (state/types) from `@evra-ui/headless-web` and `@evra-ui/headless-native` resolves `REC-013` cleanly without losing headless reusability (`FR-040`, `NFR-008`) on complex interactive components (`Dialog`, `Select`, `Tabs`, `Menu`), while leaving simple triggers and static boxes lightweight.

## 7. Advantages & Disadvantages
* **Advantages:** Eliminates `REC-013` platform leakage, aligns Phase 04 `EVRA-COMP-xxx` specs to exact testing scopes (`DTR-008`), and preserves consumer ergonomics (`FR-040`).
* **Disadvantages:** Phase 04 spec authors must explicitly justify each component's tier rather than defaulting blindly.

## 8. Consequences
* Phase 04 component specification template MUST mandate `Architectural Classification` (`STYLED_ONLY` | `STYLED_WITH_BASIC_BEHAVIOR` | `HEADLESS_AND_STYLED`).
* Phase 03/05 registry implementation uses the 3-tier classification enum rather than `"styled" | "headless" | "both"` (`Q-020`).

## 9. Alternatives Rejected
* **Option A:** Explicitly violates `EVRA-DOC-005` Sec. 4.1 (`CON-009` / selective hybrid baseline).

## 10. Review / Supersession History
* `2026-12-16` — `1.0.0` (`PROPOSED`): Phase 02 operationalization of `EVRA-DOC-005` Sec. 4 & `REC-013`/`Q-020`.
