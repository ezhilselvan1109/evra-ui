# Phase 03 M2.2.2.2 — Question Register Amendment & Cross-Domain Traceability Report

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-234` |
| **Title** | Phase 03 M2.2.2.2 — Question Register Amendment & Cross-Domain Traceability Report |
| **Version** | `1.0.0` |
| **Status** | `APPROVED` |
| **Approved Date** | `2026-12-17` |
| **Approved By** | `Ezhil` *(Maintainer — `DEC-P3-M2-012` `APPROVE_M2_2_2`)* |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Software Architect & Boundary Auditor |
| **Reviewer** | Maintainer (`Ezhil` — Approved `2026-12-17`) |
| **Purpose** | Document the addition and fine-grained separation of `Q-M22-036`–`Q-M22-044` in `EVRA-DOC-217` (`v1.1.0`), upgrade of all `44` questions to full 9-column decision specifications, and synchronized cross-domain updates in `EVRA-DOC-215` (`v1.1.0`). |
| **Scope** | Closes question-register and cross-reference gaps under `M2221-FND-001` and `M2221-FND-004` while deferring all final ownership rulings strictly to `M2.2.3`. |
| **Related Documents** | [11-CROSS-DOMAIN-RELATIONSHIP-AND-DUPLICATE-ANALYSIS.md](../11-CROSS-DOMAIN-RELATIONSHIP-AND-DUPLICATE-ANALYSIS.md), [13-UNRESOLVED-QUESTIONS-AND-OWNERSHIP-REGISTER.md](../13-UNRESOLVED-QUESTIONS-AND-OWNERSHIP-REGISTER.md), [06-BOUNDARY-DUPLICATE-AND-COMPOSITION-REVIEW.md](../review/06-BOUNDARY-DUPLICATE-AND-COMPOSITION-REVIEW.md) |

---

## 1. Question Splitting & Sequential Identifier Verification (`Q-M22-036`–`Q-M22-044`)

Per M2.2.2.2 Section 5B & Section 8 instructions, combined review proposals were separated cleanly into independent single-topic decisions:

| Question ID | Split Source / Trigger | Domain(s) & Category(ies) | Affected Candidates | Independent Decision Scope |
|---|---|---|---|---|
| **`Q-M22-036`** | `M2221-FND-001` (split from ToastViewport) | Data Display (`CAT-023`) | `CAND-109` `ChartTooltip`, `CAND-103` `ChartContainer` | Standalone `EVRA-COMP-NNN` (`SRC-003` L109) vs. parent-owned subcomponent under `ChartContainer` |
| **`Q-M22-037`** | `M2221-FND-001` (split from ChartTooltip) | Feedback (`CAT-025`) | `CAND-116` `ToastViewport`, `CAND-113` `Toast`, `CAND-115` `ToastProvider` | Parent-owned subcomponent under `ToastProvider`/`Toast` vs. standalone export |
| **`Q-M22-038`** | `M2221-FND-004` (split Form slots from TextField) | Forms (`CAT-007`) | `CAND-033` `FormLabel`, `CAND-034` `FormHelperText`, `CAND-035` `FormErrorMessage`, `CAND-031` `FormField` | Standalone cross-category exports (`SRC-003` L568) vs. `FormField` compound children |
| **`Q-M22-039`** | `M2221-FND-004` (split TextField delegation) | Forms (`CAT-008`, `CAT-007`) | `CAND-038` `TextField`, `CAND-031` `FormField`, `CAND-037` `Input` | Composition/delegation boundary between convenience `TextField` and `FormField` + `Input` |
| **`Q-M22-040`** | `M2221-FND-004` | Navigation (`CAT-015`) vs. Advanced Layout (`CAT-030`) | `CAND-071` `NavBar`, `CAND-072` `NavRail`, `CAND-131` `AppShell` | Slot-composition boundaries with `AppHeader` / `AppSidebar` |
| **`Q-M22-041`** | `M2221-FND-004` | Feedback (`CAT-025`) vs. Infrastructure (`CAT-044`) | `CAND-115` `ToastProvider`, `CAND-180` `EvraProvider` | Primary category owner (`CAT-025` vs. `CAT-044`) |
| **`Q-M22-042`** | `M2221-FND-004` (split from SplitButton/ErrorBoundary) | Specialized (`CAT-038`) | `CAND-161` `Kbd` | Strict `WEB_ONLY` (`EVRA-DOC-151`) vs. optional decorative Native keycap |
| **`Q-M22-043`** | `M2221-FND-004` (split from Kbd/ErrorBoundary) | Foundation (`CAT-003`) vs. Navigation (`CAT-017`) | `CAND-021` `SplitButton`, `CAND-017` `Button`, `CAND-078` `Menu` | Standalone `HEADLESS_AND_STYLED` tier vs. lightweight composition atop `Button` + `Menu` |
| **`Q-M22-044`** | `M2221-FND-004` (split from Kbd/SplitButton) | Infrastructure (`CAT-049`, `CAT-045`–`048`) | `CAND-201` `ErrorBoundary` *(+ infra peers)* | `EVRA-ADR-003` tier justification (`HEADLESS_AND_STYLED` with `0` direct styling) |

---

## 2. Schema Upgrade & Cross-Reference Parity Verification

* **All `44` Questions Standardized (`EVRA-DOC-217` `v1.1.0`):** Every row `Q-M22-001`–`Q-M22-044` supplies all `9` required dimensions (`Question ID`, `Affected Candidate IDs`, `Affected Taxonomy Categories`, `Competing Interpretations`, `Available Source Evidence`, `Impact`, `Decision Required`, `Maintainer Ruling Mandatory`, `Target Milestone = M2.2.3`).
* **`EVRA-DOC-215` (`v1.1.0`) Cross-Domain Sync:** Added explicit cross-domain boundary rows for `FormLabel`/`HelperText`/`ErrorMessage` vs. `FormField`, `TextField` vs. `FormField` + `Input`, `NavBar`/`NavRail` vs. `AppHeader`/`AppSidebar`, `ChartTooltip` (`Q-M22-036`), `ToastViewport` (`Q-M22-037`), `ToastProvider` (`Q-M22-041`), `SplitButton` (`Q-M22-043`), `Kbd` (`Q-M22-042`), and `ErrorBoundary` (`Q-M22-044`).
* **`NEEDS_DECISION` 100% Mapped:** `49` / `49` `NEEDS_DECISION` candidates trace directly to `Q-M22-001`–`Q-M22-037` with zero unindexed items.
