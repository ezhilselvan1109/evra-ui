# Phase 03 M2.2.3 — Platform Coverage Reconciliation (`EVRA-DOC-151`)

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-266` |
| **Title** | Phase 03 M2.2.3 — Platform Coverage Reconciliation (`EVRA-DOC-151`) |
| **Version** | `1.1.0` |
| **Status** | `IN_REVIEW` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Cross-Platform Architect (Web & Native) |
| **Reviewer** | Maintainer (`Ezhil` — Pending M2.2.3.2 Verification & Formal M2.2.3 Rulings) |
| **Purpose** | Audit every candidate's `EVRA-DOC-151` platform classification (`SHARED_CONTRACT_WEB_NATIVE`, `WEB_PRIMARY_NATIVE_ADAPTED`, `WEB_ONLY`, `NATIVE_ONLY`), adjudicate cross-platform edge cases (`Q-M22-021` `HoverCard`, `Q-M22-035` `OutsidePressDetector`, `Q-M22-042` `Kbd`), and confirm strict Web/Native package separation. |
| **Scope** | Covers all `207` candidates (`162` projected retained records = `161` active + `1` `ProductCard`) and all `5` Web-Primary categories (`CAT-013`, `021`, `032`, `038`, `039`) + `WEB_ONLY` SSR/DOM components. |
| **Related Documents** | [05-PLATFORM-COVERAGE-STANDARD.md](../../01-governance/05-PLATFORM-COVERAGE-STANDARD.md), [03-QUESTION-ADJUDICATION-MATRIX.md](./03-QUESTION-ADJUDICATION-MATRIX.md), [08-ARCHITECTURE-CLASSIFICATION-RECONCILIATION.md](./08-ARCHITECTURE-CLASSIFICATION-RECONCILIATION.md), [09-M2-2-3-1-PLATFORM-COVERAGE-RECONCILIATION.md](./reconciliation/09-M2-2-3-1-PLATFORM-COVERAGE-RECONCILIATION.md) |

---

## 1. Projected Post-Adjudication Platform Distribution (`162` Retained Records)

| Platform Classification (`EVRA-DOC-151`) | Projected Count | Governing Notes |
|---|---:|---|
| `SHARED_CONTRACT_WEB_NATIVE` | `137` | Includes `CAND-207 OutsidePressDetector` (`M2231-FND-001` — RN view ref/hit-test verification open pre-spec) |
| `WEB_PRIMARY_NATIVE_ADAPTED` | `20` | Encompasses `CAT-013`, `021`, `032`, `038`, `039` + adapted pickers |
| `WEB_ONLY` | `4` | `CAND-161 Kbd` (`Q-M22-042` pending), `CAND-195 SkipLink`, `CAND-199 ClientOnly`, `CAND-202 ThemeInitScript` (`CAND-200 NoSsr` retired pre-v1) |
| `NATIVE_ONLY` | `0` | Cross-platform parity baseline (`CON-008`) |
| `N/A` (`OUT_OF_SCOPE`) | `1` | `CAND-092 ProductCard` (`DEC-P3-M1-003`) |

---

## 2. Platform Classification Verification Across M2.2.3 Questions

1. **Five Web-Primary/Native-Adapted Categories (`EVRA-DOC-121`):** `CAT-013` (`File Upload / Dropzone`), `CAT-021` (`Data Tables`), `CAT-032` (`Split Panes`), `CAT-038` (`Command Palette / Rich Utilities`), `CAT-039` (`Rich Text Editors`) retain native-adapted contracts in `@evra-ui/native` while keeping DOM/HTML/CSS Modules in `@evra-ui/react`.
2. **`CAND-161` `Kbd` (`Q-M22-042` — `REQUIRES_MAINTAINER_CLARIFICATION`):** Proposed default **`WEB_ONLY`** (`EVRA-DOC-151` semantic HTML `<kbd>`), with explicit Maintainer alternative to promote `SHARED_CONTRACT_WEB_NATIVE` if Native iPadOS/macOS keycap UIs are desired.
3. **`CAND-127` `HoverCard` (`Q-M22-021`):** Recommended **`MERGE_AS_ALIAS` into `CAND-126` `Popover`** (`SHARED_CONTRACT_WEB_NATIVE` with `trigger='hover'` on Web + keyboard focus parity & RN tap/long-press fallback).
4. **`CAND-207` `OutsidePressDetector` (`Q-M22-035` / `M2231-FND-001`):** Retained `SHARED_CONTRACT_WEB_NATIVE` non-modal wrapper in `CAT-050`; RN View ref/responder hit-testing flagged for Native integration verification.

---

## 3. Web vs. Native Boundary Confirmation (`EVRA-ADR-001`, `004`, `005`)

* Shared contracts, tokens, theme schemas, and pure platform-independent hooks/state reducers stay in `@evra-ui/tokens`, `@evra-ui/theme`, `@evra-ui/core` (`0` DOM/`window`/`document`/`react-native` leaks).
* Web implementations reside strictly in `@evra-ui/headless-web` and `@evra-ui/react` (`CSS Modules + --evra-* CSS Variables`, SSR helpers in `@evra-ui/react/server` per `EVRA-ADR-005`).
* Native implementations reside strictly in `@evra-ui/native` & `@evra-ui/native/headless` (`React Native StyleSheet` + LRU resolution cache per `EVRA-ADR-005`).
