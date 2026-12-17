# Phase 03 M2.2.3 — Accessibility & Behavioral Impact Assessment (`WCAG 2.2 AA`)

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-267` |
| **Title** | Phase 03 M2.2.3 — Accessibility & Behavioral Impact Assessment (`WCAG 2.2 AA`) |
| **Version** | `1.1.0` |
| **Status** | `IN_REVIEW` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Accessibility Specialist & Cross-Platform Interaction Lead |
| **Reviewer** | Maintainer (`Ezhil` — Pending M2.2.3.2 Verification & Formal M2.2.3 Rulings) |
| **Purpose** | Assess every proposed M2.2.3 / M2.2.3.1 consolidation, subcomponent ruling, non-modal listener separation (`M2231-FND-001`), and ownership decision against `DEC-P1-001` (`WCAG 2.2 Level AA`), APG keyboard/focus invariants, screen-reader live announcements (`A11Y-020`), reduced-motion rules, and React Native VoiceOver/TalkBack semantics. |
| **Scope** | Evaluates accessibility consequences across all `44` questions and `11` collision findings. |
| **Related Documents** | [14-REQUIREMENTS-TRACEABILITY-MATRIX.md](../../../../01-requirements/14-REQUIREMENTS-TRACEABILITY-MATRIX.md), [03-QUESTION-ADJUDICATION-MATRIX.md](./03-QUESTION-ADJUDICATION-MATRIX.md), [04-COLLISION-FINDING-ADJUDICATION.md](./04-COLLISION-FINDING-ADJUDICATION.md), [10-M2-2-3-1-ACCESSIBILITY-AND-BEHAVIOR-ASSESSMENT.md](./reconciliation/10-M2-2-3-1-ACCESSIBILITY-AND-BEHAVIOR-ASSESSMENT.md) |

---

## 1. High-Impact Accessibility Outcomes Across Adjudicated Families

| Issue Ref | Component Family | Observed Accessibility Risk if Left Unresolved | Accessibility Benefit of Reconciled Proposal |
|---|---|---|---|
| `Q-M22-007` / `M22-FND-003` | `FormField` vs. `FormControl` | Competing React Context providers break `aria-describedby` (helper + error IDs) & `aria-invalid` linking between labels and inputs. | Single `FormField` Context + `useId()` (`PLR-006`) guarantees deterministic ARIA and RN `nativeID` wiring (`A11Y-002`). |
| `Q-M22-016` | `Tag` vs. `Chip` (`CAT-018`) | Merging passive metadata labels with interactive filter toggles mixes `<span>` vs. `<button aria-pressed>` semantics. | Keeping `Tag` passive/removable and `Chip` an interactive toggle/filter preserves clean screen-reader expectations on Web & Native. |
| `Q-M22-019` / `M22-FND-006` | `Toast` vs. `Snackbar` | Dual notification managers mount competing `aria-live` regions, causing voiceover speech clipping (`A11Y-020`). | Unifying onto `ToastProvider` + single coordinated live queue preserves announcement order. |
| `Q-M22-021` | `HoverCard` vs. `Popover` | Hover-only popups fail `WCAG 2.2 AA` `1.4.13` (dismissable via Escape, hoverable trigger-to-panel, persistent) and fail touch-only Native devices. | Folding `HoverCard` into `Popover trigger='hover'` guarantees focus-trigger fallback, Esc dismiss, & RN tap fallback. |
| `Q-M22-030` & `Q-M22-035` / `M2231-FND-001` | `DismissableLayer`, `OverlayLayer`, & `OutsidePressDetector` | Conflating portal mount (`PortalHost`), scrim (`Overlay`), z-stack (`OverlayLayer`), and non-modal click-away (`OutsidePressDetector`) causes Esc/focus traps to swallow inline triggers or leak focus. | Strictly decouples `PortalHost` (mount), `Overlay` (scrim), `DismissableLayer` (modal Escape/focusout + `OverlayLayer` stack), and `OutsidePressDetector` (`KEEP_SEPARATE` non-modal `CAT-050` wrapper) sharing one `@evra-ui/core` listener stack. |
| `Q-M22-031` | `LiveRegion` vs. `AccessibilityAnnouncer` | Separate declarative and imperative announcers duplicate screen-reader speech bursts (`A11Y-020`). | Merging into single `<LiveRegion>` singleton + `useAnnounce()` / `AccessibilityInfo.announceForAccessibility()` eliminates announcement races. |
| `Q-M22-038` / `Q-M22-039` | `FormLabel`/`HelperText`/`ErrorMessage` & `TextField` | Duplicating `<input>` ARIA attributes between composite `TextField` and atomic `FormField` + `Input` creates inconsistent `role='alert'` error announcements. | Standalone shared atoms (`Q-M22-038`) + strict `TextField = FormField + Input` delegation (`Q-M22-039`) preserve single-source ARIA conformance. |

---

## 2. Reduced Motion & Native Accessibility Invariants (`EVRA-DOC-027`)

* Every `PROPOSED` Phase 01 citation (`A11Y-019` (`PROPOSED`), `CBR-011` (`PROPOSED`), `CBR-008` (`PROPOSED`), `TSR-016` (`PROPOSED`), `FR-041` (`PROPOSED`)) retains its explicit `PROPOSED` marker without silent promotion (`EVRA-DOC-269`).
* React Native `accessibilityRole` (`header`, `progressbar`, `switch`, `menu`, `alert`), focus-return, and `Pressable` contracts stay decoupled inside `@evra-ui/native` per `EVRA-ADR-003` and `EVRA-DOC-151`.
