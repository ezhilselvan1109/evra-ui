# Phase 03 M2.2.3.3 — Explicit `CAND-021` `SplitButton` Resolution

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-317` |
| **Title** | Phase 03 M2.2.3.3 — Explicit `CAND-021` `SplitButton` Resolution |
| **Version** | `1.0.0` |
| **Status** | `IN_REVIEW` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Senior TypeScript & Component API Architect |
| **Reviewer** | `Ezhil` *(Maintainer — `APPROVED — ALL REMAINING PHASE 03 MILESTONES`, `2026-12-17`)* |
| **Approval Status** | `DECISIONS_CAPTURED_AWAITING_M2234_VERIFICATION` |
| **Source References** | `EVRA-DOC-310` Batch 3, `EVRA-DOC-207`, `EVRA-ADR-003`, `DEC-M223-Q43` |
| **Related Documents** | [08-M2-2-3-3-FINAL-44-QUESTION-DECISION-REGISTER.md](./08-M2-2-3-3-FINAL-44-QUESTION-DECISION-REGISTER.md), [09-M2-2-3-3-FINAL-72-CANDIDATE-SCOPE-REGISTER.md](./09-M2-2-3-3-FINAL-72-CANDIDATE-SCOPE-REGISTER.md) |
| **Scope** | Explicit standalone resolution of all six dimensions of `CAND-021` `SplitButton` linking `DEC-M223-Q43` and scope confirmation (`M2232-FND-003`). |
| **Purpose** | Ensure tier classification (`STYLED_WITH_BASIC_BEHAVIOR`) and scope status (`IN_SCOPE`) are recorded separately and unambiguously. |

## Change History

| Version | Date | Author | Summary of Change | Approval Status |
|---|---|---|---|---|
| `1.0.0` | `2026-12-17` | Senior TypeScript & Component API Architect | Captured Maintainer-authorized M2.2.3.3 decisions & reconciled `207` candidates atop `eb0f3a9` (`0` canonical IDs allocated). | `IN_REVIEW` |

---

## 1. Explicit Six-Dimension Resolution Record (`CAND-021` `SplitButton` — `2026-12-17`)

| Dimension | Recorded Final Resolution | Evidence & Technical Rationale | Authorization |
|---|---|---|---|
| **1. Scope Status** | **`IN_SCOPE`** *(Wave 2)* | Domain-agnostic core action trigger in `CAT-003 Buttons`; satisfies `FR-001`, `CBR-007`, `A11Y-005`. | `Ezhil` (`2026-12-17`) |
| **2. Architecture Tier (`DEC-M223-Q43`)** | **`STYLED_WITH_BASIC_BEHAVIOR`** | Reclassified from `HEADLESS_AND_STYLED`: composes `CAND-017 Button` + `CAND-078 Menu` rather than duplicating popup/roving state logic (`EVRA-ADR-003`). | `Ezhil` (`2026-12-17`) |
| **3. Primary Ownership** | **`CAT-003` (`Buttons`)** | `@evra-ui/react` & `@evra-ui/native` composite wrapper atop `@evra-ui/tokens`, `@evra-ui/theme`, `@evra-ui/core`. | `Ezhil` (`2026-12-17`) |
| **4. Relationship to `Button` & `Menu`** | Strict Composition Delegate | Primary action fires `onPress`/`onClick` directly; secondary trigger toggles `CAND-078 Menu` dropdown. | `Ezhil` (`2026-12-17`) |
| **5. Public API Contract** | Unified joined control | Exposes primary button slot + secondary `menuTriggerLabel` (`aria-haspopup='menu'`, `aria-expanded`); zero duplicated menu props. | `Ezhil` (`2026-12-17`) |
| **6. Platform Coverage** | **`SHARED_CONTRACT_WEB_NATIVE`** | Web CSS Modules joined border radius + focus-visible ring; Native `View` joining `Pressable` + `Menu` modal. | `Ezhil` (`2026-12-17`) |
