# Accessibility Architecture

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-052` |
| **Title** | Accessibility Architecture |
| **Version** | `1.0.0` |
| **Status** | `IN_REVIEW` |
| **Owner** | Accessibility Architect |
| **Reviewer** | Maintainer (Pending Review) |
| **Created Date** | `2026-12-16` |
| **Updated Date** | `2026-12-16` |
| **Purpose** | Define EVRA UI's cross-platform accessibility architecture targeting `WCAG 2.2 Level AA` and WAI-ARIA APG on Web alongside Apple VoiceOver and Android TalkBack accessibility semantics on Native, without claiming legal certification. |
| **Scope** | Shared contrast token defaults (`A11Y-009`), `@evra-ui/headless-web` & `@evra-ui/react` (`A11Y-001`–`011`), `@evra-ui/headless-native` & `@evra-ui/native` (`A11Y-012`–`020`), and verification gates (`DEC-P1-001`, `ADR-008`). |
| **Related Documents** | [10-ACCESSIBILITY-REQUIREMENTS.md](../01-requirements/10-ACCESSIBILITY-REQUIREMENTS.md), [09-WEB-PLATFORM-ARCHITECTURE.md](./09-WEB-PLATFORM-ARCHITECTURE.md), [10-NATIVE-PLATFORM-ARCHITECTURE.md](./10-NATIVE-PLATFORM-ARCHITECTURE.md), [14-DESIGN-TOKEN-ARCHITECTURE.md](./14-DESIGN-TOKEN-ARCHITECTURE.md), [19-TESTING-ARCHITECTURE.md](./19-TESTING-ARCHITECTURE.md), [ADR-008](./adr/ADR-008-accessibility-architecture-wcag-2-2-aa-and-native.md) |
| **Related Requirements** | `FR-034`–`FR-036`, `NFR-019`–`NFR-022`, `PLR-007`, `PLR-011`, `A11Y-001`–`A11Y-020`, `DTR-004`, `DTR-011` |

---

## 1. Conformance Baseline & Non-Certification Boundary (`DEC-P1-001` `APPROVED`)

Per maintainer ruling **`DEC-P1-001` (`APPROVED`, Option B, `2026-12-16` — `Ezhil`)**, EVRA UI anchors Web component engineering and verification on **W3C WCAG 2.2 Level AA** and **WAI-ARIA 1.2 / APG**, while Native components target **React Native Accessibility API**, **Apple HIG**, and **Android/Material Accessibility** guidelines. EVRA UI provides accessible component defaults, focus mechanics, and contrast-verified default tokens — final application-level accessibility and any legal compliance audits remain the responsibility of consuming application teams (`EVRA-DOC-023` Sec. 1).

---

## 2. Shared vs. Platform Accessibility Architecture

```mermaid
flowchart TB
    SH["Shared Foundation: Contrast-Paired Default Tokens (A11Y-009) and Accessible Name Contracts (FR-036)"]
    SH --> WEB["Web Accessibility Layer (WCAG 2.2 Level AA + WAI-ARIA APG)"]
    SH --> NAT["Native Accessibility Layer (VoiceOver + TalkBack + OS Scaling)"]

    WEB --> W1["Semantic HTML First (<button>, <input>, <dialog>)"]
    WEB --> W2["FocusScope, Roving tabIndex & Unobscured :focus-visible (2.4.11)"]
    WEB --> W3["Minimum Target Size 24x24 CSS px Baseline (2.5.8) & Reduced Motion"]

    NAT --> N1["accessibilityRole, accessibilityState, accessibilityLabel/Hint"]
    NAT --> N2["HitSlop Expansion >= 44x44 pt iOS / >= 48x48 dp Android (A11Y-016)"]
    NAT --> N3["allowFontScaling (A11Y-018) & AccessibilityInfo Announcements (A11Y-020)"]
```

---

## 3. Web `WCAG 2.2 Level AA` Responsibilities

| Architectural Concern | Implementation Mechanism (`@evra-ui/headless-web` / `@evra-ui/react`) | Traced Criteria |
|---|---|---|
| **Semantic Elements (`A11Y-001`)** | Use `<button>`, `<a href>`, `<input>`, `<label>`, `<nav>` before falling back to `<div>` + ARIA roles. | `A11Y-001`, WCAG 4.1.2 |
| **ARIA Roles, Labels & Errors (`A11Y-002`, `007`, `008`)** | Sync `aria-expanded`, `aria-selected`, `aria-checked`, `aria-invalid`, `aria-describedby`, and `aria-label` on icon-only controls (`FR-036`). | `A11Y-002`, `007`, `008` |
| **Keyboard & Focus Management (`A11Y-003`–`005`)** | Arrow-key roving focus in `Tabs`/`Menu`, `FocusScope` initial/trap/restore in overlays (`FR-035`), `:focus-visible` ring with `>= 3:1` contrast (`1.4.11`) and non-obscured sticky/overlay offsets (`WCAG 2.2 2.4.11`). | `A11Y-003`–`005`, `NFR-019` |
| **Target Geometry & Pointer Alternatives (`2.5.7`, `2.5.8`)** | Default interactive web control tokens maintain `>= 24x24 CSS px` interactive target area/spacing (except documented inline prose links), and drag/slider interactions provide click/step button/keyboard alternatives (`2.5.7`). | `DEC-P1-001`, `A11Y-016` |
| **Contrast, Motion & High Contrast (`A11Y-009`–`011`)** | Shared default light/dark semantic tokens enforce `>= 4.5:1` / `>= 3:1`; `@media (prefers-reduced-motion: reduce)` zeros EVRA animations; `@media (forced-colors: active)` (`A11Y-011` `PROPOSED`) preserves outlines/borders. | `A11Y-009`–`011` |

---

## 4. Native Accessibility Responsibilities (`A11Y-012`–`020`)

* **VoiceOver & TalkBack Parity (`A11Y-012`–`015`):** Bind `accessible`, `accessibilityRole`, `accessibilityLabel`, `accessibilityHint`, and dynamic `accessibilityState` (`disabled`, `selected`, `checked`, `busy`, `expanded`) cleanly inside `@evra-ui/headless-native`.
* **Expanded Tappable Area (`A11Y-016`):** Separate visual token dimensions from non-visual `hitSlop` padding to meet `>= 44x44 pt` (iOS) and `>= 48x48 dp` (Android) unless compact inline exceptions are documented in Phase 04 `EVRA-COMP-xxx`.
* **Dynamic Text & Reduced Motion (`A11Y-018`, `A11Y-019` `PROPOSED`):** Never disable `allowFontScaling` by default; avoid rigid pixel heights clipping enlarged text; manage `AccessibilityInfo.addEventListener("reduceMotionChanged", ...)` teardown cleanly where EVRA animates (`A11Y-019` `PROPOSED`).
* **Native Modal & Live Feedback (`A11Y-017` `PROPOSED`, `A11Y-020`):** Set `accessibilityViewIsModal` on iOS overlays and route critical toast/validation messages via `AccessibilityInfo.announceForAccessibility()` (+ Android `accessibilityLiveRegion`), throttling high-frequency updates.

---

## 5. Verification & Evidence Architecture (`DTR-011`)

1. **Token Contrast Check (`A11Y-009`):** Pure Node build-time test across all semantic token pairs.
2. **Automated Web & Native Suites:** `axe-core` / `vitest-axe` zero critical/serious violation checks + RNTL `accessibility*` prop assertions (`ADR-010`).
3. **Manual & Playwright 2.2 Supplement:** Custom focus-obscured / target-size bounding-box assertions + documented keyboard + VoiceOver/TalkBack/NVDA checklists before marking any interactive component stable (`DTR-011`).
