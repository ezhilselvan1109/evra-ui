# EVRA-ADR-008 — Accessibility Architecture (`WCAG 2.2 Level AA` Web & Native A11y)

| Field | Value |
|---|---|
| **ADR Identifier** | `EVRA-ADR-008` |
| **Title** | Cross-Platform Accessibility Adapter Architecture (`WCAG 2.2 Level AA` Web & VoiceOver/TalkBack Native) |
| **Status** | `PROPOSED` |
| **Date** | `2026-12-16` |
| **Related Requirements** | `FR-034`–`036`, `NFR-019`–`022`, `PLR-007`, `PLR-011`, `A11Y-001`–`020`, `DTR-004`, `DTR-011` |
| **Related Open Questions** | `DEC-P1-001` (`APPROVED`: `WCAG 2.2 AA`), `Q-003`, `Q-017` |
| **Related Architecture Documents** | [09-WEB-PLATFORM-ARCHITECTURE.md](../09-WEB-PLATFORM-ARCHITECTURE.md), [10-NATIVE-PLATFORM-ARCHITECTURE.md](../10-NATIVE-PLATFORM-ARCHITECTURE.md), [16-ACCESSIBILITY-ARCHITECTURE.md](../16-ACCESSIBILITY-ARCHITECTURE.md), [19-TESTING-ARCHITECTURE.md](../19-TESTING-ARCHITECTURE.md) |

---

## 1. Context
Maintainer decision **`DEC-P1-001`** (`APPROVED`, Option B, `2026-12-16` — `Ezhil`) locked **W3C WCAG 2.2 Level AA** as EVRA UI's Web accessibility engineering target alongside WAI-ARIA 1.2/APG, while keeping Native accessibility anchored to React Native Accessibility API, Apple HIG, and Android/Material Accessibility (`A11Y-001`–`020`). Automated checkers like `axe-core` alone cannot verify all `WCAG 2.2 AA` rules (`2.4.11` Focus Not Obscured, `2.5.7` Dragging Movements, `2.5.8` Target Size Minimum `24x24 CSS px`).

## 2. Problem Statement
How should EVRA UI architect accessibility primitives, default tokens, and verification layers across `@evra-ui/headless-web`, `@evra-ui/headless-native`, and CI gates so `WCAG 2.2 Level AA` and Native VoiceOver/TalkBack obligations are met reliably without false certification claims?

## 3. Decision Drivers
* Enforce `DEC-P1-001` (`WCAG 2.2 AA`) across interactive Web specs and tests (`NFR-019`, `DTR-011`).
* Separate DOM ARIA/keyboard/focus mechanics from RN `accessibility*`/`hitSlop`/`AccessibilityInfo` (`CON-005`, `CON-006`).
* Preserve `A11Y-009` shared token contrast validation (`>= 4.5:1` / `>= 3:1`).
* Maintain clear non-certification scope (`EVRA-DOC-023` Sec. 1).

## 4. Considered Options
* **Option A — Automated `axe-core` Only Without Adapter Contracts or Manual/Layout Checks:** Fails `2.4.11` focus-obscuring, `2.5.8` bounding-box geometry, keyboard roving navigation, and mobile screen readers (`DTR-011` violation).
* **Option B — Platform-Split Accessibility Adapters + Three-Stage Verification Architecture:**
  * Centralize DOM `FocusScope`, roving `tabIndex`, `aria-live`, and `:focus-visible` (`>= 3:1`) inside `@evra-ui/headless-web` & `@evra-ui/react` (`24x24 CSS px` interactive target baseline).
  * Centralize `accessibilityRole`/`State`/`Label`, `hitSlop` (`44pt`/`48dp`), and `AccessibilityInfo` inside `@evra-ui/headless-native` & `@evra-ui/native`.
  * Verify across: (1) pure Node contrast math (`A11Y-009`), (2) `vitest-axe` / `RNTL` automated suites + Playwright bounding-box/focus-obscured checks, and (3) documented manual keyboard & VoiceOver/TalkBack/NVDA checklists.

## 5. Decision *(Proposed — Awaiting Maintainer Ruling)*
**Proposed Recommendation: Option B — Adopt separated Web/Native accessibility adapters and the three-stage verification gate supporting `WCAG 2.2 Level AA` (`DEC-P1-001`).**

*(Note: `DEC-P1-001`'s choice of `WCAG 2.2 AA` is already `APPROVED`; this ADR proposes the concrete adapter architecture and 3-stage verification protocol realizing that standard.)*

## 6. Rationale
Centralizing accessibility mechanics inside `@evra-ui/headless-web` and `@evra-ui/headless-native` eliminates duplicated ARIA/focus bugs across components (`SRC-003` L677) while ensuring `WCAG 2.2 AA` visual/geometric criteria are verified via Playwright + manual checks alongside `axe-core`.

## 7. Advantages & Disadvantages
* **Advantages:** Consistent APG keyboard/focus behavior; prevents target-size regressions (`2.5.8`); covers native iOS/Android announcements honestly; avoids false legal compliance claims.
* **Disadvantages:** Requires manual screen-reader/keyboard checklist verification before promoting interactive components to `stable` (`DTR-011`).

## 8. Consequences
* Phase 04 `EVRA-COMP-xxx` specs must include explicit Web ARIA/Keyboard, `2.5.8` target sizing (or compact inline exception rationale), and Native VoiceOver/TalkBack sections.
* Keep `A11Y-011`, `A11Y-017`, and `A11Y-019` clearly flagged `PROPOSED` until separately authorized.

## 9. Alternatives Rejected
* **Option A (`axe-core` alone):** Insufficient for `WCAG 2.2 AA` (`2.4.11`, `2.5.7`, `2.5.8`) and Native platforms.

## 10. Review / Supersession History
* `2026-12-16` — `1.0.0` (`PROPOSED`): Phase 02 Accessibility ADR realizing `APPROVED` ruling `DEC-P1-001`.
