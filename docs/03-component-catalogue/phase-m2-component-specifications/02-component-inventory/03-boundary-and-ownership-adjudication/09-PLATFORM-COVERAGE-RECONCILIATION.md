# Phase 03 M2.2.3 — Platform Coverage Reconciliation (`EVRA-DOC-151`)

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-266` |
| **Title** | Phase 03 M2.2.3 — Platform Coverage Reconciliation (`EVRA-DOC-151`) |
| **Version** | `1.0.0` |
| **Status** | `IN_REVIEW` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Cross-Platform Architect (Web & Native) |
| **Reviewer** | Maintainer (`Ezhil` — Pending Independent Review & M2.2.3 Rulings) |
| **Purpose** | Audit every candidate's `EVRA-DOC-151` platform classification (`SHARED_CONTRACT_WEB_NATIVE`, `WEB_PRIMARY_NATIVE_ADAPTED`, `WEB_ONLY`, `NATIVE_ONLY`), adjudicate cross-platform edge cases (`Q-M22-021` `HoverCard`, `Q-M22-042` `Kbd`), and confirm strict Web/Native package separation. |
| **Scope** | Covers all `207` candidates and all `5` Web-Primary categories (`CAT-013`, `021`, `032`, `038`, `039`) + `WEB_ONLY` SSR/DOM components. |
| **Related Documents** | [05-PLATFORM-COVERAGE-STANDARD.md](../../01-governance/05-PLATFORM-COVERAGE-STANDARD.md), [03-QUESTION-ADJUDICATION-MATRIX.md](./03-QUESTION-ADJUDICATION-MATRIX.md), [08-ARCHITECTURE-CLASSIFICATION-RECONCILIATION.md](./08-ARCHITECTURE-CLASSIFICATION-RECONCILIATION.md) |

---

## 1. Platform Classification Verification Across M2.2.3 Questions

1. **Five Web-Primary/Native-Adapted Categories (`EVRA-DOC-121`):** `CAT-013` (`File Upload / Dropzone`), `CAT-021` (`Data Tables`), `CAT-032` (`Split Panes`), `CAT-038` (`Command Palette / Rich Utilities`), `CAT-039` (`Rich Text Editors`) retain native-adapted contracts in `@evra-ui/native` while keeping DOM/HTML/CSS Modules in `@evra-ui/react`.
2. **`WEB_ONLY` Cohort (`5` Baseline Records -> `4` Pending):** `CAND-161` `Kbd`, `CAND-199` `ClientOnly`, `CAND-200` `NoSsr` *(recommended retired in `Q-M22-033`)*, `CAND-202` `ThemeInitScript` (`EVRA-ADR-005` HTML anti-FOUC inline script), plus `CAND-195` `SkipLink` (`CAT-047` DOM landmark jump anchor — zero native RN equivalent).
3. **`CAND-161` `Kbd` (`Q-M22-042`):** Recommended **`KEEP_WEB_ONLY` (`WEB_ONLY`)** (`PENDING_MAINTAINER_DECISION`). HTML `<kbd>` represents hardware keyboard shortcut combinations on Web (`EVRA-DOC-151`); touch-first React Native apps lack semantic `<kbd>` accessibility roles.
4. **`CAND-127` `HoverCard` (`Q-M22-021`):** Reclassified `WEB_PRIMARY_NATIVE_ADAPTED` in M2.2.2 because touch platforms lack hover; recommended **`MERGE_AS_ALIAS` into `CAND-126` `Popover`** (`SHARED_CONTRACT_WEB_NATIVE` with `trigger='hover'` on Web + keyboard focus parity & RN tap/long-press fallback).
5. **`NATIVE_ONLY` Count:** Remains **`0`** (cross-platform parity first; zero proprietary native-only widgets admitted per `EVRA-DOC-009` / `CON-008`).

---

## 2. Web vs. Native Boundary Confirmation (`EVRA-ADR-001`, `004`, `005`)

* Shared contracts, tokens, theme schemas, and pure platform-independent hooks/state reducers stay in `@evra-ui/tokens`, `@evra-ui/theme`, `@evra-ui/core` (`0` DOM/`window`/`document`/`react-native` leaks).
* Web implementations reside strictly in `@evra-ui/headless-web` and `@evra-ui/react` (`CSS Modules + --evra-* CSS Variables`, SSR helpers in `@evra-ui/react/server` per `EVRA-ADR-005`).
* Native implementations reside strictly in `@evra-ui/native` & `@evra-ui/native/headless` (`React Native StyleSheet` + LRU resolution cache per `EVRA-ADR-005`).
