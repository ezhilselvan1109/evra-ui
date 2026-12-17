# Phase 04 M2.3 — Specification Authoring Procedure

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-388` |
| **Title** | Phase 04 M2.3 — Specification Authoring Procedure |
| **Version** | `1.0.0` |
| **Status** | `READY_FOR_REVIEW` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Component Architecture Lead & Technical Documentation Engineer |
| **Reviewer** | `Ezhil` *(Maintainer Review Gate)* |
| **Scope** | End-to-end staged workflow for authoring, reviewing, cross-validating, and committing all `155` EVRA UI component specifications in dependency-safe order. |
| **Purpose** | Prevent shallow template boilerplate, preserve cross-component API symmetry, and guarantee acyclic dependency resolution across all `8` domains. |
| **Source References** | [01-M2-3-SPECIFICATION-GOVERNANCE-OVERVIEW.md](./01-M2-3-SPECIFICATION-GOVERNANCE-OVERVIEW.md) (`EVRA-DOC-387`), [03-M2-3-VALIDATED-SPECIFICATION-TEMPLATE.md](./03-M2-3-VALIDATED-SPECIFICATION-TEMPLATE.md) (`EVRA-DOC-389`) |
| **Related Documents** | [06-M2-3-DEPENDENCY-AND-TRACEABILITY-RULES.md](./06-M2-3-DEPENDENCY-AND-TRACEABILITY-RULES.md), [07-M2-3-VERIFICATION-AND-QA-PROCEDURE.md](./07-M2-3-VERIFICATION-AND-QA-PROCEDURE.md) |

---

## 1. Staged Execution Sequence

M2.3 executes strictly in six deterministic stages so architectural patterns stabilize before high-volume specification generation:

| Stage | Scope | Entry Gate | Exit Gate & Commit Boundary |
|---|---|---|---|
| **Stage A** | Author Deliverable A Governance & Validated Template (`EVRA-DOC-387`–`394`) | Frozen Phase 03 `dbf2832` verified clean | Governance QA check passes; **Commit 1** |
| **Stage B** | Construct Component Dependency Graph & Author **7 Pilot Component Specs** (`EVRA-COMP-001`, `011`, `048`, `082`, `120`, `140`, `155`) | Stage A committed | Pilot specs pass `15`-section & `M2-GATE-01`–`18` audit; **Commit 2** |
| **Stage C1** | Domain Batch 1: Remaining **Foundation** (`01-foundation/`, `16` left) + **Infrastructure** (`08-infrastructure/`, `21` left) | Pilot audit verified | Automated structural + cross-component QA passes; **Commit 3** |
| **Stage C2** | Domain Batch 2: **Forms** (`02-forms/`, `33` left) + **Navigation** (`03-navigation/`, `11`) | Batch 1 verified | Automated structural + cross-component QA passes; **Commit 4** |
| **Stage C3** | Domain Batch 3: **Data Display** (`04-data-display/`, `23` left) + **Feedback** (`05-feedback/`, `14`) | Batch 2 verified | Automated structural + cross-component QA passes; **Commit 5** |
| **Stage C4** | Domain Batch 4: **Advanced Layout** (`06-advanced-layout/`, `13`) + **Specialized** (`07-specialized/`, `17` left) | Batch 3 verified | Automated structural + `155/155` completeness QA passes; **Commit 6** |
| **Stage D** | Author Deliverables C, D, E (`Index`, `Dependency Register`, `Bidirectional RTM`, `EVRA-DOC-550`–`552`) | `155/155` specs complete & acyclic | Crosswalk counts match `155` specs & `186` reqs; **Commit 7** |
| **Stage E** | Execute Independent QA Verification, Audit All `18` `M2-GATE`s, Author Deliverable F (`EVRA-DOC-553`–`556`), Verify Remote Sync | Stages C–D complete | Final QA 0 errors, frozen baseline diff `0`; **Commit 8 & Push** |

---

## 2. Pilot Component Selection Rationale (`7` Representative Archetypes)

The seven Stage B pilot specs validate every architectural variation across EVRA UI before bulk domain authoring:

1. `EVRA-COMP-001` **`Box`** (`01-foundation`, `STYLED_ONLY`, `SHARED_CONTRACT_WEB_NATIVE`) — Pure foundational layout primitive, `as`/render polymorphism boundary, zero internal component deps.
2. `EVRA-COMP-011` **`Button`** (`01-foundation`, `STYLED_WITH_BASIC_BEHAVIOR`, `SHARED_CONTRACT_WEB_NATIVE`) — Interactive action primitive, `onClick` vs `onPress` idiomatic event split, `loading`/`disabled` `FR-010` suppression, SC `2.5.8`/`A11Y-016` target geometry.
3. `EVRA-COMP-048` **`FileUpload`** (`02-forms`, `HEADLESS_AND_STYLED`, `WEB_PRIMARY_NATIVE_ADAPTED`) — Compound parent owning `FileAttachmentItem` (`EVRA-DOC-370`), absorbed alias `FileInput` (`EVRA-DOC-369`), native document-picker adaptation.
4. `EVRA-COMP-082` **`ChartContainer`** (`04-data-display`, `HEADLESS_AND_STYLED`, `SHARED_CONTRACT_WEB_NATIVE`) — Heavy data visualization parent owning `ChartTooltip` (`EVRA-DOC-370`), optional `react-native-svg` peer, colorblind-safe legend/pattern accessibility (`A11Y-002`).
5. `EVRA-COMP-120` **`Kbd`** (`07-specialized`, `STYLED_ONLY`, `WEB_ONLY`) — Validates strict `WEB_ONLY` contract exclusions (`@evra-ui/react` only, `Native: N/A (WEB_ONLY)`, zero React Native code examples).
6. `EVRA-COMP-140` **`FocusScope`** (`08-infrastructure`, `HEADLESS_AND_STYLED`, `SHARED_CONTRACT_WEB_NATIVE`) — Headless accessibility primitive governing focus containment/restoration and SC `2.4.11` non-obscured focus coordination.
7. `EVRA-COMP-155` **`OutsidePressDetector`** (`08-infrastructure`, `STYLED_WITH_BASIC_BEHAVIOR`, `SHARED_CONTRACT_WEB_NATIVE`) — Pointer/touch outside dismissal utility bridging DOM pointer events and Native `TouchableWithoutFeedback`/`Pressable` responder hooks.

---

## 3. Mandatory Per-Component Authoring Rules

1. **No Placeholder Prose:** Never leave `<...>`, `TBD`, `TODO`, or generic copy-paste blocks across Section 1–15. Every component must define bespoke TypeScript prop interfaces, variant/size unions, state transitions, keyboard keys (for interactive Web components), token `--evra-<slug>-*` prefixes, and runnable Web/Native usage examples.
2. **Compound Subcomponent Coverage (`EVRA-DOC-370`):** If a component owns frozen subcomponents (`FileUpload`, `ChartContainer`, `ToastProvider`, `Calendar`, `EventCalendar`, `DismissableLayer`, `Positioner`), Section 4 and Section 10 MUST explicitly document the dot-namespace (`Parent.Subpart`) AND parent-prefixed exports, shared context fail-fast `Error` on detached usage (`CBR-012`), and per-subpart TypeScript prop contracts.
3. **Alias & Retired Name Cross-Referencing (`EVRA-DOC-369`):** Components absorbing any of the `26` `MERGE_AS_ALIAS` names or `10` `RETIRED_PRE_V1_ALIAS` names must document the exact consolidation status in Section 1 and Section 4 (explicitly confirming `0` runtime shims for retired pre-v1 names).
4. **Domain-Scoped `0` Leakage (`WEB_ONLY`):** `WEB_ONLY` components (`Kbd`, `SkipLink`, `ClientOnly`, `ThemeInitScript`) MUST explicitly declare `N/A (WEB_ONLY)` across Native cells and emit **only Web TypeScript snippets** in Section 4.
