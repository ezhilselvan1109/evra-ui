# M05.7 Independent Quality Assurance Strategy

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-616` |
| **Title** | M05.7 Independent Quality Assurance Strategy |
| **Version** | `1.0.1` |
| **Status** | `APPROVED` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Independent Documentation QA Engineer |
| **Reviewer** | `Ezhil` *(Maintainer Review Gate)* |
| **Purpose** | Define the independent audit methodology, verification dimensions, automated Markdown verification gates, and strict status reporting classifications (`PASS`, `FAIL`, `BLOCKED`, `NOT_TESTED`, `NOT_APPLICABLE`) for EVRA UI Phase 05 Milestone M05.7. |
| **Scope** | Independent verification across `EVRA-DOC-587`–`597` and M05.6 mapping deliverables `EVRA-DOC-598`–`615`, plus all `155` upstream specs `EVRA-COMP-001`–`155`. |
| **Related Documents** | [10-PHASE-05-MAINTAINER-APPROVAL-RECORD.md](../10-PHASE-05-MAINTAINER-APPROVAL-RECORD.md), [00-COMPONENT-TOKEN-MAPPING-GOVERNANCE.md](../component-token-mapping/00-COMPONENT-TOKEN-MAPPING-GOVERNANCE.md), [04-M05-7-INDEPENDENT-QA-FINAL-REPORT.md](./04-M05-7-INDEPENDENT-QA-FINAL-REPORT.md) |

## Change History

| Version | Date | Author | Summary of Change | Approval Status |
|---|---|---|---|---|
| `1.0.0` | `2026-12-17` | Independent Documentation QA Engineer | Initial M05.7 QA strategy covering inventory, token hierarchy, theme/platform isolation, accessibility, traceability, and non-executed test rules. | `IN_REVIEW` |
| `1.0.1` | `2026-12-17` | Documentation Governance Engineer *(Maintainer Authority: Ezhil)* | Promoted `IN_REVIEW` -> `APPROVED` under `DEC-P5-M058-001` (`ACCEPT_M05_8_CLOSURE`, [`EVRA-DOC-625`](../16-PHASE-05-MAINTAINER-FINAL-DECISION-RECORD.md)); technical content, carried scalar notes, technical risks, and `NOT_TESTED` runtime gates preserved. | `APPROVED` |

---

## 1. Independence & Evidence Principles

1. **Direct Artifact Parsing:** Independent QA inspects the persisted Markdown files directly (`component-token-mapping/*.md`, `docs/05-foundation/*.md`, `03-component-specifications/*.md`, and `git diff` against frozen `dbf28327`) rather than trusting author summary scripts or M05.6 completion narratives.
2. **Strict Classification Taxonomy:**
   * **`PASS`**: Direct, repeatable evidence confirms every tested instance satisfies its rule (`0` failures).
   * **`FAIL`**: One or more concrete defects identified; blocks M05.7 closure until remediated and re-audited.
   * **`BLOCKED`**: Execution prevented by missing upstream decision or access gate.
   * **`NOT_TESTED`**: Intentionally unexecuted because runtime monorepo code (`M05.9`), Node/Playwright/RNTL runners, or external package registries do not exist in this documentation-only phase; **MUST NEVER** be reported as `PASS`.
   * **`NOT_APPLICABLE`**: Dimension structurally omitted for non-visual/layout/WEB_ONLY components per architectural rules.

## 2. Six-Pillar Audit Scope

| Pillar | Verification Target | Primary Checks |
|---|---|---|
| **1. Inventory Integrity** | `EVRA-COMP-001`–`155`, frozen `dbf28327` | Exact `155` unique IDs across `8` domains & `25` archetypes; zero frozen baseline diffs |
| **2. Token Integrity** | `EVRA-DOC-588`–`591`, `598`–`609` | Layer 1->2->3 direction, `0` cycles, `80` unique L3 keys, `182` L2 roles covered (`0` orphans), `0` raw hexes in L2/L3 tables |
| **3. Theme Integrity** | `EVRA-DOC-588`, `592`, `595`, `610` | Exact `84`-key Light/Dark parity, consistent full-word naming, `TSR-016`/`FR-041` alignment |
| **4. Accessibility Integrity** | `EVRA-DOC-590`, `595`, `613` | `>= 4.5:1` text / `>= 3.0:1` UI & focus ratios, `DES-PROP-010` subtle-surface guard, chart gap/pattern encoding, `A11Y-010`/`011`/`016`–`020` |
| **5. Platform Integrity** | `EVRA-DOC-592`, `611` | `136` Shared / `15` Web-Primary / `4` `WEB_ONLY` isolation; zero CSS vars in Native specs |
| **6. Traceability & Governance** | `EVRA-DOC-596`, `598`–`615` | `9`-field metadata schema, `0` broken relative links/anchors, `M05.9` zero-code boundary |
