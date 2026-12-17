# Phase 03 M1.2 — `Q-020` Binding Resolution: Per-Component Three-Tier Classification

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-142` |
| **Title** | Phase 03 M1.2 — `Q-020` Binding Resolution: Per-Component Three-Tier Classification |
| **Version** | `1.0.0` |
| **Status** | `APPROVED` |
| **Approved Date** | `2026-12-17` |
| **Approved By** | `Ezhil` *(Maintainer — `DEC-P3-M1-002` `ACCEPT`)* |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Software Architect & Component Architecture Lead |
| **Reviewer** | Maintainer (`Ezhil` — Approved `2026-12-17`) |
| **Purpose** | Codify the approved `Q-020` / `DEC-P3-M1-002` binding governance rule aligning component classifications (`STYLED_ONLY`, `STYLED_WITH_BASIC_BEHAVIOR`, `HEADLESS_AND_STYLED`) cleanly per individual component without altering `EVRA-ADR-003`. |
| **Scope** | All future component specifications (`M2` / Phase 04) and registry schemas (`M3` / Phase 05) across all `50` ratified categories (`CAT-001`–`CAT-050`). |
| **Related Documents** | [ADR-003](../../02-architecture/adr/ADR-003-selective-hybrid-component-architecture.md), [03-M1-1-Q020-THREE-TIER-CLASSIFICATION-REVIEW.md](../phase-m1-1-review/03-M1-1-Q020-THREE-TIER-CLASSIFICATION-REVIEW.md), [02-M1-2-FORMAL-M1-DECISION-RECORD.md](./02-M1-2-FORMAL-M1-DECISION-RECORD.md) |

---

## 1. Approved Resolution (`DEC-P3-M1-002` — `ACCEPT`, `2026-12-17`)

`Q-020` is formally **`RESOLVED — ACCEPTED`** without modifying accepted [EVRA-ADR-003](../../02-architecture/adr/ADR-003-selective-hybrid-component-architecture.md):

1. **Authoritative Classifications:**
   * `STYLED_ONLY`
   * `STYLED_WITH_BASIC_BEHAVIOR`
   * `HEADLESS_AND_STYLED`
   *(Legacy `SRC-003` L273 `"styled" | "headless" | "both"` slug is permanently retired.)*
2. **Mandatory Per-Component Binding Rule (`M11-FND-001` Resolved):**
   > **Architecture classification belongs to an individual component, not its category.**
   * A single taxonomy category may contain components spanning different tiers (e.g., `CAT-019`: static `Card` = `STYLED_ONLY`, interactive `Accordion` = `HEADLESS_AND_STYLED`; `CAT-021`: `Table` = `STYLED_ONLY`, `DataTable` = `HEADLESS_AND_STYLED`; `CAT-045`: `Overlay` = `STYLED_WITH_BASIC_BEHAVIOR`, `Portal` = `HEADLESS_AND_STYLED`).
   * Field 14 tier notes in `EVRA-DOC-122`–`129` act purely as advisory summaries and never override per-component classification.

---

## 2. Mandatory M2 & Downstream Specification Checklist

Every component specification authored in Phase 03 `M2` (`EVRA-COMP-xxx`) and beyond **must explicitly document**:
1. **Individual Component Classification** (`STYLED_ONLY` | `STYLED_WITH_BASIC_BEHAVIOR` | `HEADLESS_AND_STYLED`).
2. **Classification Rationale** explaining why that tier fits the component's interaction state and accessibility requirements.
3. **Shared Behavior** strictly confined to `@evra-ui/core` / `@evra-ui/tokens` / `@evra-ui/theme` (zero DOM/RN leakage).
4. **Web-Specific Behavior** (`@evra-ui/headless-web`, `@evra-ui/react`, DOM/ARIA/focus/keyboard/`onClick`/`CSS Modules`).
5. **Native-Specific Behavior** (`@evra-ui/native/headless`, `@evra-ui/native`, RN primitives/`onPress`/VoiceOver/TalkBack/`StyleSheet`).
6. **Headless Justification** stating explicitly whether headless extraction is justified (`HEADLESS_AND_STYLED`) or intentionally omitted (`STYLED_ONLY` / `STYLED_WITH_BASIC_BEHAVIOR`).
