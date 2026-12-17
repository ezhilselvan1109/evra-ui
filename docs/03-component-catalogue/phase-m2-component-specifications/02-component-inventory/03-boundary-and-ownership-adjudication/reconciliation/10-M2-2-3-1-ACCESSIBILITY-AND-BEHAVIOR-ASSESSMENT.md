# Phase 03 M2.2.3.1 — Reconciled Accessibility & Behavioral Impact Assessment (`WCAG 2.2 AA`)

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-282` |
| **Title** | Phase 03 M2.2.3.1 — Reconciled Accessibility & Behavioral Impact Assessment (`WCAG 2.2 AA`) |
| **Version** | `1.0.0` |
| **Status** | `IN_REVIEW` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Accessibility Specialist & Cross-Platform Interaction Lead |
| **Reviewer** | Maintainer (`Ezhil` — Pending Independent Verification & Final Rulings) |
| **Purpose** | Reconcile `WCAG 2.2 AA` modal vs. non-modal interaction separation (`DismissableLayer` vs. `OutsidePressDetector`, `M2231-FND-001`), clarify Screen-Reader / keyboard / RN semantics across all affected families, and honestly flag runtime verification requirements. |
| **Scope** | Covers accessibility design impacts of `M2.2.3.1`; makes zero unsupported runtime accessibility conformance claims in a documentation-only repo. |
| **Related Documents** | [10-ACCESSIBILITY-AND-BEHAVIORAL-IMPACT-ASSESSMENT.md](../10-ACCESSIBILITY-AND-BEHAVIORAL-IMPACT-ASSESSMENT.md), [02-M2-2-3-1-SEVEN-FINDING-CLOSURE-MATRIX.md](./02-M2-2-3-1-SEVEN-FINDING-CLOSURE-MATRIX.md), [12-M2-2-3-1-REQUIREMENT-TRACEABILITY-AUDIT.md](./12-M2-2-3-1-REQUIREMENT-TRACEABILITY-AUDIT.md) |

---

## 1. Modal vs. Non-Modal Accessibility Separation (`M2231-FND-001`)

| Primitive | Semantic Responsibility | Keyboard / Focus Rule (`WCAG 2.2 AA`) | Native (`VoiceOver` / `TalkBack`) Rule |
|---|---|---|---|
| **`CAND-190` `DismissableLayer`** (`CAT-046`) | Modal & popup topmost stack dismissal + `CAND-187` `OverlayLayer` coordination | Handles topmost `Escape`, `focusout` restoration to trigger, & nested layer trapping | Intercepts Android `BackHandler` + `Modal` backdrop dismiss; coordinates `FocusScope` |
| **`CAND-207` `OutsidePressDetector`** (`CAT-050`) | Non-modal inline outside-pointer detection | Zero Escape interception, zero focus trapping (preserves tab order across inline widgets) | Wraps RN `View` ref/layout coordinates so non-modal panels close cleanly without stealing screen-reader focus |

---

## 2. Explicit Runtime Verification Boundary (Section 8 Rule)

* **Documentation-Only Constraint:** All `WCAG 2.2 AA` keyboard operability, focus restoration, live-region interruption order (`A11Y-020`), touch-target sizing, and React Native screen-reader roles analyzed here represent **specification design targets** — **NOT** runtime verification evidence.
* Full runtime testing (`axe-core`, Playwright keyboard/focus tests, VoiceOver/TalkBack smoke validation) remains deferred to future implementation phases (`M3`+).
