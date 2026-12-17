# Phase 03 M2.2.3.1 — Platform Coverage Reconciliation (`EVRA-DOC-151`)

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-281` |
| **Title** | Phase 03 M2.2.3.1 — Platform Coverage Reconciliation (`EVRA-DOC-151`) |
| **Version** | `1.0.0` |
| **Status** | `IN_REVIEW` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Cross-Platform Architect (Web & Native) |
| **Reviewer** | Maintainer (`Ezhil` — Pending Independent Verification & Final Rulings) |
| **Purpose** | Reconcile Web and React Native coverage boundaries (`137` `SHARED_CONTRACT_WEB_NATIVE`, `20` `WEB_PRIMARY_NATIVE_ADAPTED`, `4` `WEB_ONLY`, `0` `NATIVE_ONLY`, `1` `N/A` = `162` retained), explicitly separating `OutsidePressDetector` (`CAT-050`) non-modal RN hit-testing from `DismissableLayer` (`CAT-046`) and flagging `Q-M22-042` (`Kbd`) as `REQUIRES_MAINTAINER_CLARIFICATION`. |
| **Scope** | Covers Web/Native platform rules per `EVRA-DOC-151`; separates platform labels cleanly from `EVRA-ADR-003` architecture tiers. |
| **Related Documents** | [09-PLATFORM-COVERAGE-RECONCILIATION.md](../09-PLATFORM-COVERAGE-RECONCILIATION.md), [08-M2-2-3-1-ARCHITECTURE-CLASSIFICATION-RECONCILIATION.md](./08-M2-2-3-1-ARCHITECTURE-CLASSIFICATION-RECONCILIATION.md), [10-M2-2-3-1-ACCESSIBILITY-AND-BEHAVIOR-ASSESSMENT.md](./10-M2-2-3-1-ACCESSIBILITY-AND-BEHAVIOR-ASSESSMENT.md) |

---

## 1. Web & Native Boundary Updates (`M2231-FND-001`, `Q-M22-035`, `Q-M22-042`)

1. **`CAND-207` `OutsidePressDetector` (`Q-M22-035`, `SHARED_CONTRACT_WEB_NATIVE`):**
   * **Web Contract (`@evra-ui/react`):** Declarative wrapper registering its DOM `ref` onto `@evra-ui/core`'s singleton pointer-outside observer (`0` Escape-key bindings, `0` modal focus lock).
   * **Native Contract (`@evra-ui/native`):** Declarative wrapper attaching `View` ref/layout bounds inside root `PortalHost` / responder listener so inline popovers/dropdowns in React Native detect outside taps without forcing manual consumer `useRef` coordination (`runtime touch hit-test verification required in implementation phase`).
2. **`CAND-161` `Kbd` (`Q-M22-042` — `REQUIRES_MAINTAINER_CLARIFICATION`):** Retains default `WEB_ONLY` proposal (`<kbd>` HTML semantics in `EVRA-DOC-151`); awaiting explicit Maintainer ruling on whether React Native hardware-keyboard / documentation surfaces warrant `SHARED_CONTRACT_WEB_NATIVE`.
3. **Strict Non-Overlap with `EVRA-ADR-002` Runtime Verification:** Documented platform targets stay unverified at runtime (`Verified = NONE`) until future implementation CI passes.

---

## 2. Exact Baseline vs. Reconciled Platform Counts (`compute_m2231_metrics.py`)

| Platform Coverage Classification | `M2.2.2` Baseline (`207`) | Reconciled Retained Cohort (`162` = `90` `IN_SCOPE` + `71` `PROPOSED` + `1` `ProductCard`)* |
|---|---:|---:|
| `SHARED_CONTRACT_WEB_NATIVE` | `176` | `137` *(Includes `CAND-207` `OutsidePressDetector`)* |
| `WEB_PRIMARY_NATIVE_ADAPTED` | `25` | `20` |
| `WEB_ONLY` | `5` | `4` (`CAND-161` `Kbd`, `195` `SkipLink`, `199` `ClientOnly`, `202` `ThemeInitScript`) |
| `NATIVE_ONLY` | `0` | `0` |
| `N/A` (`OUT_OF_SCOPE`) | `1` | `1` (`CAND-092` `ProductCard`) |

*\*Final counts materialize in `M2.2.4` strictly after Maintainer rulings on `DEC-M223-Q42` & `71` `PROPOSED` candidates.*
