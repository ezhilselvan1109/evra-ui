# EVRA-ADR-008 — Accessibility Architecture (`WCAG 2.2 Level AA` Web & Native A11y)

| Field | Value |
|---|---|
| **ADR Identifier** | `EVRA-ADR-008` |
| **Title** | Cross-Platform Accessibility Adapter Architecture (`WCAG 2.2 Level AA` Web & VoiceOver/TalkBack Native) |
| **Status** | `ACCEPTED` |
| **Date** | `2026-12-16` |
| **Version** | `1.1.0` *(Phase 02.2 Refinement)* |

---

## 1. Context
Maintainer decision **`DEC-P1-001`** (`APPROVED`, Option B, `2026-12-16` — `Ezhil`) locked **W3C WCAG 2.2 Level AA** (`https://www.w3.org/TR/WCAG22/`, verified `2026-12-16`) as EVRA UI's Web accessibility target alongside WAI-ARIA 1.2/APG, while keeping Native accessibility anchored to React Native Accessibility API, Apple HIG, and Android/Material Accessibility (`A11Y-001`–`020`). Phase 02.1 audit (`FND-011`, `COR-009` Part B) noted missing architectural details for WCAG 2.2 `SC 2.4.11 Focus Not Obscured (Minimum)` and `SC 2.5.8 Target Size (Minimum)` (specifically its `24 CSS px` spacing circle and `Inline`/`Equivalent`/`User Agent Control`/`Essential` exceptions), plus unclear `PROPOSED` boundary separation on `A11Y-017` (`Native Focus & Keyboard/Switch Support`).

## 2. Problem Statement
How should EVRA UI architect accessibility adapters, default geometry/scroll tokens, `@evra-ui/theme` contrast checks (`A11Y-009`), and 3-stage verification across Web (`WCAG 2.2 AA`) and Native (VoiceOver/TalkBack) without conflating `PROPOSED` requirements (`A11Y-011`, `A11Y-017`, `A11Y-019`) with `APPROVED` baseline rules or claiming legal certification?

## 3. Decision Drivers
* Realize `DEC-P1-001` (`WCAG 2.2 AA`) cleanly in Web architecture, covering `2.4.11`, `2.5.7`, and `2.5.8` (`https://www.w3.org/TR/WCAG22/`, verified `2026-12-16`).
* Isolate DOM ARIA/keyboard/focus primitives (`@evra-ui/headless-web`) from RN `accessibility*`/`hitSlop`/`AccessibilityInfo` (`@evra-ui/native/headless`, or `headless-native`).
* Assign canonical WCAG contrast math (`A11Y-009`) exclusively to `@evra-ui/theme` (`COR-009`).
* Keep `A11Y-017` (`PROPOSED`), `A11Y-011` (`PROPOSED`), and `A11Y-019` (`PROPOSED`) accurately tracked as unapproved pending separate authorization (`Section 8` rule).
* Preserve clear non-certification scope (`EVRA-DOC-023` Sec. 1).

## 4. Considered Options
* **Option A — Automated `axe-core` Only Without Adapter Contracts or Geometry/Manual Checks:** Misses `SC 2.4.11` unobscured focus, `SC 2.5.7` pointer alternatives, `SC 2.5.8` `24x24 CSS px` target/spacing verification, keyboard navigation, and mobile screen readers (`DTR-011` violation).
* **Option B — Platform-Split Accessibility Adapters + WCAG 2.2 Design Guardrails + Three-Stage Verification (`PROPOSED` Recommendation):**
  * **Web (`@evra-ui/headless-web` / `@evra-ui/react`):** Centralize `FocusScope`, roving `tabIndex`, `aria-live`, and `:focus-visible` (`>= 3:1`); mitigate **`SC 2.4.11 Focus Not Obscured`** with CSS `scroll-margin` / `scroll-padding` offsets for sticky regions + smart overlay placement (`Dialog`/`Toast`); enforce **`SC 2.5.8 Target Size (Minimum)`** via `>= 24x24 CSS px` default control targets OR **`24 CSS px` centered non-intersecting spacing circle** with documented `Inline`, `Equivalent`, `User Agent Control`, and `Essential` exceptions (`SC 2.5.7` dragging alternatives via buttons/keyboard).
  * **Native (`@evra-ui/native/headless` / `@evra-ui/native`):** Centralize `accessibilityRole`/`State`/`Label`/`Hint`, `>= 44x44 pt` (iOS) / `>= 48x48 dp` (Android) `hitSlop` expansion (`A11Y-016`), `allowFontScaling` (`A11Y-018`), and `AccessibilityInfo` (`A11Y-020`), while holding optional `A11Y-017` (`PROPOSED`) & `A11Y-019` (`PROPOSED`) gated behind Maintainer authorization.
  * **Three-Stage Verification:** (1) `@evra-ui/theme` pure Node contrast validation (`A11Y-009`), (2) `vitest-axe` / `RNTL` + `Playwright` `SC 2.4.11` & `2.5.8` layout assertions, and (3) documented manual keyboard & VoiceOver/TalkBack/NVDA checklists (`DTR-011`).

## 5. Accepted Decision *(Maintainer Approved — `Ezhil`, `2026-12-16`)*
**Accepted Decision: Option B — Adopt separated Web/Native accessibility adapters, WCAG 2.2 `2.4.11`/`2.5.7`/`2.5.8` design guardrails, component-level accessibility specifications, and the three-stage verification gate (including manual verification), while preserving `A11Y-011`, `A11Y-017`, and `A11Y-019` strictly as `PROPOSED`.**

*(`DEC-P1-001` selecting `WCAG 2.2 AA` is already `APPROVED`; this ADR proposes the engineering architecture implementing that standard while keeping `A11Y-011`, `A11Y-017`, and `A11Y-019` `PROPOSED`.)*

## 6. Rationale
Centralizing accessibility mechanics inside `@evra-ui/headless-web` and `@evra-ui/native/headless` prevents per-component ARIA/focus defects (`SRC-003` L677), explicitly encoding `SC 2.4.11` and `SC 2.5.8` geometry/spacing rules prevents `WCAG 2.2 AA` regressions that `axe-core` cannot catch, and keeping `A11Y-017` clearly flagged `PROPOSED` honors Phase 01 baseline governance.

## 7. Advantages
* Consistent WAI-ARIA APG keyboard and focus-restoration behavior across Web components.
* Explicit `SC 2.4.11` scroll-margin/overlay non-obscuring & `SC 2.5.8` `24px` target/spacing guarantees.
* Clean VoiceOver/TalkBack semantic parity and `hitSlop` separation on Native (`A11Y-012`–`016`).
* Single contrast validator in `@evra-ui/theme`; honest non-certification stance.

## 8. Disadvantages
* Requires manual screen-reader and keyboard verification checklists alongside CI (`axe-core`/`Playwright`) before promoting interactive components to `stable` (`DTR-011`).

## 9. Consequences
* Phase 04 `EVRA-COMP-xxx` specs MUST document Web ARIA/keyboard contracts, `SC 2.5.8` sizing/exception notes, `SC 2.4.11` focus-visibility notes (where scrollable/overlay), and Native VoiceOver/TalkBack/Dynamic Type behavior.
* Keep `A11Y-011`, `A11Y-017`, and `A11Y-019` labeled `PROPOSED` until separately authorized.

## 10. Alternatives Rejected
* **Option A (`axe-core` alone):** Insufficient for `WCAG 2.2 AA` (`2.4.11`, `2.5.7`, `2.5.8`), keyboard traversal, and Native accessibility.

## 11. Related Requirements
* **Directly Addressed:** `A11Y-001`–`A11Y-010` (`APPROVED`), `A11Y-012`–`A11Y-016` (`APPROVED`), `A11Y-018` (`APPROVED`), `A11Y-020` (`APPROVED`), `DTR-011` (`APPROVED`).
* **Supporting:** `FR-034`–`036` (`APPROVED`), `NFR-019`–`022` (`APPROVED`), `PLR-007` (`APPROVED`), `PLR-011` (`APPROVED`), `DTR-004` (`APPROVED`).
* **Related (`PROPOSED` Extensions):** `A11Y-011` (`PROPOSED`), `A11Y-017` (`PROPOSED`), `A11Y-019` (`PROPOSED`).

## 12. Related Open Questions
* `DEC-P1-001` (`APPROVED` WCAG 2.2 AA standard decision), `Q-003` (Shared vs. platform package boundaries), `Q-017` (Testing harness tooling).

## 13. Related Architecture Documents
* [09-WEB-PLATFORM-ARCHITECTURE.md](../09-WEB-PLATFORM-ARCHITECTURE.md) (`EVRA-DOC-045`)
* [10-NATIVE-PLATFORM-ARCHITECTURE.md](../10-NATIVE-PLATFORM-ARCHITECTURE.md) (`EVRA-DOC-046`)
* [16-ACCESSIBILITY-ARCHITECTURE.md](../16-ACCESSIBILITY-ARCHITECTURE.md) (`EVRA-DOC-052`)
* [19-TESTING-ARCHITECTURE.md](../19-TESTING-ARCHITECTURE.md) (`EVRA-DOC-055`)

## 14. Validation Criteria
* Pure Node CI verifies `@evra-ui/theme` contrast checks (`>= 4.5:1` / `>= 3:1`).
* `vitest-axe` / `RNTL` + `Playwright` verify `WCAG 2.2 SC 2.4.11` & `SC 2.5.8` bounding boxes and keyboard focus paths (`DTR-011`).

## 15. Review History
* `2026-12-16` — `1.0.0` (`PROPOSED`): Initial Phase 02 Accessibility ADR.
* `2026-12-16` — `1.1.0` (`PROPOSED`): Added WCAG 2.2 `SC 2.4.11` & `SC 2.5.8` (`24 CSS px` spacing & exceptions) verified `2026-12-16` against `https://www.w3.org/TR/WCAG22/` (`COR-009` / `FND-011`), clarified `A11Y-017` `PROPOSED` status, and standardized 20-element ADR template (`COR-007`).
* `2026-12-16` — `1.1.0` (`ACCEPTED`): Explicitly **`ACCEPTED`** by Maintainer (`Ezhil`, Phase 02.3 ruling), affirming platform-separated adapters, 3-stage verification with component-level a11y specs & manual verification, and strict `PROPOSED` preservation of `A11Y-011`, `A11Y-017`, and `A11Y-019`.

## 16. Supersession Information
* No prior ADR superseded. Status: `ACCEPTED` (`2026-12-16` — `Ezhil`).
