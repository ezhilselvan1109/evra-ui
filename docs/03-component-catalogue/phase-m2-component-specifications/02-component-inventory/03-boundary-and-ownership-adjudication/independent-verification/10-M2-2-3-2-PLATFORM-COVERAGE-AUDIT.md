# Phase 03 M2.2.3.2 — Platform Coverage & Export Isolation Audit (`EVRA-DOC-151`)

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-297` |
| **Title** | Phase 03 M2.2.3.2 — Platform Coverage & Export Isolation Audit (`EVRA-DOC-151`) |
| **Version** | `1.0.0` |
| **Status** | `IN_REVIEW` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Cross-Platform Architect (Web & Native) |
| **Reviewer** | `Ezhil` *(Maintainer — Formal Approval Authority)* |
| **Approval Status** | `PENDING_MAINTAINER_REVIEW` |
| **Source References** | `EVRA-DOC-151`, `EVRA-ADR-001`, `EVRA-ADR-002`, `EVRA-ADR-004`, `EVRA-ADR-005`, `EVRA-ADR-009`, `EVRA-DOC-266`, `EVRA-DOC-281` |
| **Scope** | Audit Web vs Native isolation, conditional package exports, SSR/hydration safety, tree-shaking, and `137` / `20` / `4` / `0` / `1` platform arithmetic. |
| **Purpose** | Verify zero DOM/RN leakage in architectural contracts and flag open platform clarifications honestly. |

## Change History

| Version | Date | Author | Summary of Change | Approval Status |
|---|---|---|---|---|
| `1.0.0` | `2026-12-17` | Principal Cross-Platform Architect (Web & Native) | Initial independent M2.2.3.2 technical verification & audit deliverable. | `IN_REVIEW` |

---

## 1. Platform Distribution Verification (`162` Retained Records Verified)

| Platform Classification | `M2.2.2` Baseline (`207`) | Reconciled Simulation (`162` Retained)* | Primary Verification Evidence |
|---|---:|---:|---|
| `SHARED_CONTRACT_WEB_NATIVE` | `176` | `137` | Recomputed independently; includes `CAND-207 OutsidePressDetector` (`CAT-050`). |
| `WEB_PRIMARY_NATIVE_ADAPTED` | `25` | `20` | `CAT-013`, `021`, `032`, `038`, `039` adapted pickers/panes cleanly separated into `@evra-ui/native`. |
| `WEB_ONLY` | `5` | `4` | Verified exactly: `CAND-161 Kbd`, `CAND-195 SkipLink`, `CAND-199 ClientOnly`, `CAND-202 ThemeInitScript` (`CAND-200 NoSsr` retired pre-v1). |
| `NATIVE_ONLY` | `0` | `0` | Preserves cross-platform parity floor (`CON-008`). |
| `N/A` (`OUT_OF_SCOPE`) | `1` | `1` | `CAND-092 ProductCard`. |

*\*Simulation only — not an approved inventory (`M2.2.3` formal rulings pending).*

---

## 2. Boundary, SSR/Hydration & Tree-Shaking Checks

* **Conditional Exports & SSR (`EVRA-ADR-005`, `009`, `Q-M22-033`):** `@evra-ui/core` / `@evra-ui/tokens` / `@evra-ui/theme` stay DOM- and RN-free; `ClientOnly` (`useSyncExternalStore`) + `ThemeInitScript` remain strictly `WEB_ONLY` alongside `@evra-ui/react/server` RSC safe entrypoints.
* **Tree-Shaking (`EVRA-ADR-002`, `Q-M22-004`):** Decoupling generic `Icon` primitive from `@evra-ui/icons` prevents unrequested SVG sprite/path bloat; all `0` runtime bundles exist to measure statically yet (`Bundle Size Audit = NOT_EXECUTED`).
* **Open Platform Ruling (`Q-M22-042`):** `CAND-161 Kbd` remains `REQUIRES_MAINTAINER_CLARIFICATION` (`WEB_ONLY` HTML `<kbd>` vs cross-platform hardware-keyboard chip).
