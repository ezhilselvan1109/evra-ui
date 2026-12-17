# Phase 04 M2.3 — Verification and Quality Assurance Procedure

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-393` |
| **Title** | Phase 04 M2.3 — Verification and Quality Assurance Procedure |
| **Version** | `1.0.0` |
| **Status** | `READY_FOR_REVIEW` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Independent Quality Auditor & Specification Governance Lead |
| **Reviewer** | `Ezhil` *(Maintainer Review Gate)* |
| **Scope** | Automated and manual quality verification protocol covering all `155` component specs against all `15` template sections and all `18` `M2-GATE` criteria. |
| **Purpose** | Provide reproducible, non-fabricated QA validation across syntax, structural completeness, cross-component symmetry, cycle freedom, and governance compliance. |
| **Source References** | [06-SPECIFICATION-ACCEPTANCE-CHECKLIST.md](../../01-governance/06-SPECIFICATION-ACCEPTANCE-CHECKLIST.md) (`EVRA-DOC-152`), [02-COMPONENT-SPECIFICATION-TEMPLATE.md](../../01-governance/02-COMPONENT-SPECIFICATION-TEMPLATE.md) (`EVRA-DOC-148`) |
| **Related Documents** | [03-M2-3-VERIFICATION-AND-QA-REPORT.md](../99-registers/03-M2-3-VERIFICATION-AND-QA-REPORT.md), [05-M2-3-RISKS-AND-NON-EXECUTED-GATES.md](../99-registers/05-M2-3-RISKS-AND-NON-EXECUTED-GATES.md) |

---

## 1. Automated Structural & Governance Checks

Every commit batch and final Stage E QA pass runs programmatic verification asserting zero defects across all `155` specs + governance/register files:

1. **Exact Inventory Parity:** `155` files exist matching `EVRA-COMP-001`–`155` (`EVRA-DOC-368`), named `EVRA-COMP-<NNN>-<slug>.md` inside their exact domain folder (`01-foundation/` .. `08-infrastructure/`).
2. **Sequential `EVRA-DOC` Integrity:** Zero missing or duplicate `EVRA-DOC-XXX` IDs across the entire `docs/` tree (`EVRA-DOC-001`–`556`).
3. **15-Section Template Completeness (`M2-GATE-01`–`18`):** Every spec contains balanced governance metadata (`Status: READY_FOR_REVIEW` — never `APPROVED` without Maintainer authorization), `Section 1 Component Identity`, and exact headings `## 1.` through `## 15.`.
4. **Placeholder & Ambiguity Ban:** Zero unresolved template placeholders (`<ComponentName>`, `<Prop>`, `<Condition>`), `TBD`, or `TODO` markers.
5. **Platform Isolation (`M2-GATE-08`, `CBR-015`):** All `4` `WEB_ONLY` components (`Kbd`, `SkipLink`, `ClientOnly`, `ThemeInitScript`) state `N/A (WEB_ONLY)` for Native layers and emit zero `react-native` TypeScript imports/code blocks; all `15` `WEB_PRIMARY_NATIVE_ADAPTED` and `136` `SHARED_CONTRACT_WEB_NATIVE` specs specify concrete Native contracts.
6. **Cross-Component Symmetry Audit:** Shared props (`variant`, `color`, `size`, `disabled`, `loading`, `value`/`defaultValue`/`onChange`, `open`/`defaultOpen`/`onOpenChange`, `className`, `style`), ref forwarding, `sx` prohibition, compound context throws (`EVRA-DOC-370`), and alias/retired annotations (`EVRA-DOC-369`) align consistently across families.
7. **Dependency & Link Integrity:** Component dependency graph contains `0` cycles; `100%` of relative Markdown links resolve to existing repository targets; balanced Markdown table columns and fenced code blocks.
8. **Protected Baseline Verification:** `git diff dbf283276b5b3946e3669a4f9c7f7313d4eff2f3 -- docs/00-overview docs/01-requirements docs/02-architecture docs/03-component-catalogue/02-* docs/03-component-catalogue/phase-m1-* docs/03-component-catalogue/phase-m2-component-specifications/01-governance docs/03-component-catalogue/phase-m2-component-specifications/02-component-inventory` confirms `0` unauthorized mutations to frozen Phase 00–03 deliverables.

---

## 2. Explicit Reporting of Non-Executed External Gates

Per strict engineering governance, if an external CLI linter (`markdownlint-cli2`) or runtime TypeScript compiler workspace is absent in this documentation-only repository, QA reports MUST mark `markdownlint` / build/runtime checks explicitly as `NOT_RUN` — never fabricated as passed.
