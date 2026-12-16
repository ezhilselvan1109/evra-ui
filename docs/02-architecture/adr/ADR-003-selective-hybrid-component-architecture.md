# EVRA-ADR-003 — Selective Hybrid Component Architecture Enforcement

| Field | Value |
|---|---|
| **ADR Identifier** | `EVRA-ADR-003` |
| **Title** | Selective Hybrid Component Classification Enforcement (`STYLED_ONLY`, `STYLED_WITH_BASIC_BEHAVIOR`, `HEADLESS_AND_STYLED`) & Registry Normalization |
| **Status** | `ACCEPTED` |
| **Date** | `2026-12-16` |
| **Version** | `1.1.0` *(Phase 02.2 Refinement)* |

---

## 1. Context
`EVRA-DOC-005` Sec. 4 approved the selective 3-tier Hybrid model (`STYLED_ONLY`, `STYLED_WITH_BASIC_BEHAVIOR`, `HEADLESS_AND_STYLED`). However, `SRC-003` contained two structural ambiguities: `Sec. 4A` (`L273`) used an incompatible `ComponentLayer` slug `"styled" | "headless" | "both"` (`Q-020`), and `Sec. 8` (`L666–670`) placed DOM `Focus management` and `Keyboard handling` inside a generic `Headless Primitive` (`REC-013`). Additionally, Phase 02.2 (`COR-004`, `COR-006`) enforces pure zero-theme hooks in `@evra-ui/core` (`FR-042` `PROPOSED`) and evaluates Native headless consolidation under `@evra-ui/native/headless` (`EVRA-ADR-001`).

## 2. Problem Statement
How should Phase 02 enforce tier boundaries across Shared (`@evra-ui/core`), Web (`@evra-ui/headless-web` / `@evra-ui/react`), and Native (`@evra-ui/native/headless` or standalone `headless-native` / `@evra-ui/native`), and normalize future Phase 03/05 registry metadata (`Q-020`)?

## 3. Decision Drivers
* Reject forcing headless wrappers onto pure layout/visual controls (`FR-001`, `EVRA-DOC-005` Sec. 4).
* Guarantee DOM keyboard/focus code never enters `@evra-ui/core` or Native runtimes (`CON-005`, `REC-013`).
* Align verification scope proportionally with each component's tier (`DTR-008`).
* Standardize canonical registry tier identifiers ahead of Phase 03/04 (`Q-020`).

## 4. Considered Options
* **Option A — Uniform Headless Wrappers Everywhere:** Contradicts approved `EVRA-DOC-005` baseline and adds unnecessary wrapper overhead to static `Box`/`Divider`/`Typography` primitives.
* **Option B — Strict Tier-Bounded Split + Platform-Separated Headless Adapters:** Confines pure platform-independent state models (`FR-042` `PROPOSED`) and TypeScript contracts to `@evra-ui/core`, isolates DOM/ARIA/Focus primitives in `@evra-ui/headless-web` and RN/Press/Modal adapters in `@evra-ui/native/headless` (or standalone `headless-native` if Option D of `ADR-001` is chosen) **strictly** for complex `HEADLESS_AND_STYLED` components (plus internal reuse helpers), and normalizes Phase 03/05 registry metadata to `STYLED_ONLY | STYLED_WITH_BASIC_BEHAVIOR | HEADLESS_AND_STYLED`.

## 5. Accepted Decision *(Maintainer Approved — `Ezhil`, `2026-12-16`)*
**Accepted Decision: Option B — Enforce strict tier-bounded separation across `@evra-ui/core` (state/contracts), `@evra-ui/headless-web`, `@evra-ui/native/headless`, and styled UI shells while normalizing registry enum identifiers (`Q-020`) without touching Phase 03 category authoring (`Q-005`). Every component specification MUST document its classification rationale.**

## 6. Rationale
Separating `@evra-ui/core` (zero-theme pure state/types) from `@evra-ui/headless-web` and `@evra-ui/native/headless` eliminates `REC-013` platform leakage while preserving headless composability (`FR-040`, `NFR-008`) for genuinely stateful widgets (`Dialog`, `Select`, `Tabs`, `Menu`, `Popover`). Simple triggers and static layout boxes remain fast, ergonomic, and Next.js RSC-friendly.

## 7. Advantages
* Eliminates `REC-013` DOM/focus leakage into shared or native modules.
* Keeps `STYLED_ONLY` components hook-free and eligible for Next.js RSC (`@evra-ui/react/server`, `COR-008`).
* Aligns Phase 04 `EVRA-COMP-xxx` specs to proportional testing obligations (`DTR-008`).
* Unifies `Q-020` registry metadata with approved Phase 00 classification names.

## 8. Disadvantages
* Phase 04 spec authors must explicitly justify component tier selection (`STYLED_ONLY` vs. `STYLED_WITH_BASIC_BEHAVIOR` vs. `HEADLESS_AND_STYLED`) rather than applying a uniform boilerplate pattern.

## 9. Consequences
* Phase 04 component specification templates MUST require `Architectural Classification` (`STYLED_ONLY | STYLED_WITH_BASIC_BEHAVIOR | HEADLESS_AND_STYLED`).
* Phase 03/05 registry definitions adopt those three canonical enum values (`Q-020`), keeping the 50 component categories themselves deferred under approved `Q-005`.

## 10. Alternatives Rejected
* **Option A (Headless everywhere):** Directly contradicts `EVRA-DOC-005` Sec. 4.1 (`CON-009` selective hybrid baseline).

## 11. Related Requirements
* **Directly Addressed:** `FR-001` (`APPROVED`), `FR-040` (`APPROVED`), `CBR-014` (`APPROVED`), `DTR-008` (`APPROVED`).
* **Supporting:** `FR-003` (`APPROVED`), `FR-009` (`APPROVED`), `FR-022` (`APPROVED`), `FR-035` (`APPROVED`), `NFR-007` (`APPROVED`), `NFR-008` (`APPROVED`).
* **Related:** `FR-042` (`PROPOSED`), `Q-020` (`ComponentLayer` slug reconciliation).

## 12. Related Open Questions
* `Q-003` (Shared vs. platform package boundaries), `Q-020` (`SRC-003` `ComponentLayer` normalization). *(Note: `Q-005` 50-category enumeration remains `APPROVED` deferred to Phase 03 M1.)*

## 13. Related Architecture Documents
* [08-SHARED-FOUNDATION-ARCHITECTURE.md](../08-SHARED-FOUNDATION-ARCHITECTURE.md) (`EVRA-DOC-044`)
* [11-SELECTIVE-HYBRID-COMPONENT-ARCHITECTURE.md](../11-SELECTIVE-HYBRID-COMPONENT-ARCHITECTURE.md) (`EVRA-DOC-047`)
* [17-INTERACTION-AND-STATE-ARCHITECTURE.md](../17-INTERACTION-AND-STATE-ARCHITECTURE.md) (`EVRA-DOC-053`)

## 14. Validation Criteria
* Static `tsconfig` audit verifies `@evra-ui/core` excludes `lib.dom` and has zero `react-dom` / `react-native` / `@evra-ui/theme` imports (`NFR-005`, `PLR-014`).
* Phase 04 component review checklist verifies every `HEADLESS_AND_STYLED` spec isolates DOM primitives in `headless-web` and RN primitives in `native/headless`.

## 15. Review History
* `2026-12-16` — `1.0.0` (`PROPOSED`): Initial Phase 02 selective hybrid enforcement ADR.
* `2026-12-16` — `1.1.0` (`PROPOSED`): Reconciled `@evra-ui/native/headless` Option C wording (`COR-004`), RSC server compatibility (`COR-008`), `FR-042` (`PROPOSED`) linkage (`COR-006`), and 20-element ADR template (`COR-007`).
* `2026-12-16` — `1.1.0` (`ACCEPTED`): Explicitly **`ACCEPTED`** by Maintainer (`Ezhil`, Phase 02.3 ruling), affirming the three-tier selective hybrid model (`STYLED_ONLY`, `STYLED_WITH_BASIC_BEHAVIOR`, `HEADLESS_AND_STYLED`) and mandatory classification rationale in every Phase 04 component spec.

## 16. Supersession Information
* Supersedes `SRC-003` Sec. 4A `ComponentLayer` string values (`"styled" | "headless" | "both"`) and `SRC-003` Sec. 8 generic headless placement (`REC-013`). Status: `ACCEPTED` (`2026-12-16` — `Ezhil`).
