# EVRA-ADR-006 — Design-Token Architecture and Layering

| Field | Value |
|---|---|
| **ADR Identifier** | `EVRA-ADR-006` |
| **Title** | Three-Layer Design-Token Hierarchy (`Primitive` -> `Semantic` -> `Component`) & Build-Time Validation |
| **Status** | `PROPOSED` |
| **Date** | `2026-12-16` |
| **Related Requirements** | `FR-025`, `FR-028`, `TSR-001`–`004`, `TSR-007`, `TSR-012`–`015`, `NFR-006`–`007`, `NFR-018`, `A11Y-005`, `A11Y-009` |
| **Related Open Questions** | `Q-003`, `Q-014`, `Q-015` |
| **Related Architecture Documents** | [14-DESIGN-TOKEN-ARCHITECTURE.md](../14-DESIGN-TOKEN-ARCHITECTURE.md), [15-THEME-ARCHITECTURE.md](../15-THEME-ARCHITECTURE.md), [16-ACCESSIBILITY-ARCHITECTURE.md](../16-ACCESSIBILITY-ARCHITECTURE.md) |

---

## 1. Context
`TSR-001` and `TSR-002` mandate platform-agnostic raw design tokens separated cleanly from semantic intent (`surface`, `text`, `border`, `primary`, `success`, `warning`, `error`), `light`/`dark` switching (`TSR-004`), and contrast-verified pairs (`A11Y-009`), while keeping components decoupled from hardcoded literals (`NFR-007`).

## 2. Problem Statement
What layered token schema and generation model should govern `@evra-ui/tokens` across Web CSS Variables and Native JS theme objects without coupling core tokens to future component implementations (`SRC-003` L583) or fabricating premature visual palette hex values?

## 3. Decision Drivers
* Support seamless `light`/`dark` mode switching via semantic indirection (`TSR-002`, `TSR-004`).
* Prevent adding a new component from requiring breaking core schema edits (`NFR-007`).
* Automate WCAG contrast checking across default token pairings (`A11Y-009`).
* Avoid coupling `@evra-ui/tokens` to `@evra-ui/react` or `@evra-ui/native` (`NFR-005`).

## 4. Considered Options
* **Option A — Flat Single-Layer Token Dictionary (`--evra-blue`, `--evra-gray`):** Forces components to hardcode color names directly, breaking dark mode and brand theme swaps.
* **Option B — Mandatory Central Component-Token Overrides in `@evra-ui/tokens` for All 50 Categories:** Couples core tokens directly to every future widget, violating `NFR-007` and creating premature churn before Phase 03/04 specs.
* **Option C — Three-Layer Architecture with Optional Component Layer Mapped to Stable Semantic Core:**
  1. **Primitive Tokens** (`@evra-ui/tokens`): context-free numeric & hue scales.
  2. **Semantic Tokens** (`@evra-ui/tokens` + `@evra-ui/theme`): mode-aware intent & contrast pairs (`surface.*`, `text.*`, `action.*`, `status.*`, `focus.ring`).
  3. **Component-Level CSS Vars / Token Slots** (owned alongside component modules in `react`/`native`, defaulting cleanly to semantic tokens without mutating core schemas).

## 5. Decision *(Proposed — Awaiting Maintainer Ruling)*
**Proposed Recommendation: Option C — Adopt the three-layer model keeping Primitive + Semantic contracts in `@evra-ui/tokens` and binding component-level overrides locally to semantic defaults.**

## 6. Rationale
Keeping primitive scales and semantic contracts inside `@evra-ui/tokens` preserves single-source contrast validation (`A11Y-009`) and `light`/`dark` parity (`TSR-004`), while defaulting component variables to semantic tokens keeps core packages completely insulated as 50 categories scale (`NFR-007`).

## 7. Advantages & Disadvantages
* **Advantages:** Zero breaking edits to `@evra-ui/tokens` when new components ship; enforces contrast invariants in pure Node CI; emits static `--evra-*` CSS variables and strict TS types deterministically.
* **Disadvantages:** Component specs in Phase 04 must document component-level `--evra-*` custom properties consistently to prevent naming drift.

## 8. Consequences
* Final visual palette hex codes and numeric ramps will be authored and visually approved in Phase 05 Foundation M5 using this schema.
* Every `--evra-*` semantic pair carries automated contrast verification in CI (`A11Y-009`).

## 9. Alternatives Rejected
* **Option A:** Breaks dark mode and consumer theming (`TSR-004`, `TSR-005`).
* **Option B:** Couples `@evra-ui/tokens` prematurely to downstream components (`SRC-003` L583).

## 10. Review / Supersession History
* `2026-12-16` — `1.0.0` (`PROPOSED`): Phase 02 design-token layering ADR.
