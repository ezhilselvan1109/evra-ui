# Phase 02.5.6 Findings Correction Report (`P255-FND-001` – `P255-FND-010`)

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-098` |
| **Title** | Phase 02.5.6 Findings Correction Report (`P255-FND-001` – `P255-FND-010`) |
| **Version** | `1.0.0` |
| **Status** | `IN_REVIEW` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Software Architect |
| **Reviewer** | Maintainer (`Ezhil` — Pending Review) |
| **Purpose** | Document exact root cause, authoritative resolution, and updated target files for each finding (`P255-FND-001` through `P255-FND-010`) from the Phase 02.5.5 review (`REQUIRES_CORRECTIONS`). |
| **Scope** | All 10 Phase 02.5.5 findings across `ADR-002`, `ADR-005`, `ADR-009`, `ADR-011`, and companion architecture/audit documents under `docs/02-architecture/`. |
| **Source References** | Phase 02.5.5 Independent Technical Maintainer Review (`P255-FND-001`–`010`); [ADR-002](../adr/ADR-002-runtime-compatibility-floors-and-peer-dependencies.md), [ADR-005](../adr/ADR-005-native-styling-and-theme-resolution-engine.md), [ADR-009](../adr/ADR-009-build-distribution-esm-cjs-and-package-exports.md), [ADR-011](../adr/ADR-011-versioning-compatibility-and-supply-chain-governance.md). |
| **Related ADRs** | `EVRA-ADR-002` (`v1.4.1`), `EVRA-ADR-005` (`v1.5.0`), `EVRA-ADR-009` (`v1.5.0`), `EVRA-ADR-011` (`v1.5.0`). |
| **Related Documents** | [63-PHASE-02-5-6-SSR-AND-NATIVE-THEME-RECONCILIATION.md](./63-PHASE-02-5-6-SSR-AND-NATIVE-THEME-RECONCILIATION.md), [64-PHASE-02-5-6-TS-DECLARATION-AND-RESOLUTION-REPORT.md](./64-PHASE-02-5-6-TS-DECLARATION-AND-RESOLUTION-REPORT.md), [65-PHASE-02-5-6-ROLLUP-VITE-CONTEXT-RECONCILIATION.md](./65-PHASE-02-5-6-ROLLUP-VITE-CONTEXT-RECONCILIATION.md), [66-PHASE-02-5-6-CHANGESETS-AUTHORITATIVE-MATRIX.md](./66-PHASE-02-5-6-CHANGESETS-AUTHORITATIVE-MATRIX.md), [67-PHASE-02-5-6-CROSS-DOCUMENT-CONSISTENCY-REPORT.md](./67-PHASE-02-5-6-CROSS-DOCUMENT-CONSISTENCY-REPORT.md). |
| **Related Requirements** | `FR-005`, `FR-028`–`032`, `FR-037`, `FR-039`, `FR-047`, `NFR-002`, `NFR-013`, `NFR-014`, `PLR-006`, `PLR-015`, `TSR-003`–`009`, `RCR-001`–`009`, `DTR-014`. |
| **Decisions and Unresolved Assumptions** | Remediation is strictly documentation-level; runtime smoke checks (`SMK-01`–`12`, `DVG-008`, `DTR-014` Changesets fixture suite) remain `TEST_PENDING` (`TARGET_PENDING` / `UNVERIFIED`). |
| **Traceability** | Direct `1:1` closure mapping of `P255-FND-001`–`010` to deliverables `EVRA-DOC-099`–`103` and ADR revisions. |
| **Review Requirements** | Maintainer verification that every technical contradiction cited in Phase 02.5.5 is cleanly resolved without unverified runtime claims. |

---

## 1. Master Remediation Summary (`P255-FND-001` – `P255-FND-010`)

| Finding | Severity | Defect Summary | Authoritative Correction Applied | Primary Files Updated | Status |
|---|---|---|---|---|---|
| `P255-FND-001` | `HIGH` | `ADR-011` `v1.4.0` vs. `EVRA-DOC-091` (`55-`) 10-scenario divergence & `linked` group alignment mistake | Unified `ADR-011` `v1.5.0`, `EVRA-DOC-091` (`55-`), `21-`, and `EVRA-DOC-102` (`66-`) on one identical `10`-scenario matrix reflecting `linked` unification when broken-range dependents release together (`Scenarios 4 & 8`) + `0.1.0+` + `"minor"`. | `ADR-011`, `55-`, `21-`, `66-` | `RESOLVED_IN_DOCS` |
| `P255-FND-002` | `HIGH` | `ADR-005` `v1.4.0` (`TypeError`) vs. `EVRA-DOC-092` (`56-`) (`"undefined"` on sparse holes) + dense `undefined` gap | Unified all serialization docs (`ADR-005` `v1.5.0`, `10-`, `15-`, `56-`, `63-`) on strict `6`-case array rules throwing `TypeError` on BOTH sparse holes (`!(i in arr)`) and dense `undefined` elements (`[1, undefined, 2]`), keeping object `undefined` omission distinct. | `ADR-005`, `10-`, `15-`, `56-`, `63-` | `RESOLVED_IN_DOCS` |
| `P255-FND-003` | `HIGH` | Static `mode="light" \| "dark"` `<html>` SSR gap; Stage 2 JSX `{str}` vs. `dangerouslySetInnerHTML` & no-JS fallback gap | Added server-safe `getRootThemeProps(mode, theme?)` in `@evra-ui/react/server`; specified explicit consumer `<script dangerouslySetInnerHTML>` / Next `<Script>` usage and deterministic CSS no-JS fallback (`tokens.css` `:root` + optional media query). | `ADR-005`, `09-`, `15-`, `56-`, `63-` | `RESOLVED_IN_DOCS` |
| `P255-FND-004` | `HIGH` | `.d.mts`/`.d.cts` `export * from './<entry>.js'` fails `nodenext` (`TS1479`) | Replaced with format-native `.d.mts`/`.d.cts` declarations importing shared types and `unique symbol` brands from non-exported neutral `./dist/types/_shared/<pkg>.types.d.cts`; kept `SMK-02`/`03` strictly `TEST_PENDING`. | `ADR-009`, `06-`, `18-`, `56-`, `64-` | `RESOLVED_IN_DOCS` |
| `P255-FND-005` | `HIGH` | Hardcoded `../../cjs/_internal/context.cjs` fails under `preserveModules: true`; unsafe Vite `optimizeDeps.exclude` | Mandated Rollup `makeAbsoluteExternalsRelative: true` + dynamic per-chunk `path.relative` external resolution; replaced raw `.cjs` exclusion with cohesive Vite subpath pre-bundling + `SMK-06` verification. | `ADR-009`, `06-`, `09-`, `18-`, `56-`, `65-` | `RESOLVED_IN_DOCS` |
| `P255-FND-006` | `MEDIUM` | `@evra-ui/icons` `"."` exports put `"react-native"` ahead of `"browser"`, risking Web shadowing | Reordered `"."` `"exports"` Web-first: `"browser"` -> `"react-native"` -> `"import"` -> `"require"` -> `"default"`, keeping `"./native"` explicit and documenting legacy Metro `resolverMainFields` caveat. | `ADR-002`, `ADR-009`, `06-`, `07-`, `10-`, `18-`, `56-`, `64-` | `RESOLVED_IN_DOCS` |
| `P255-FND-007` | `MEDIUM` | `ThemeProvider` `display: contents` fallback closed allowlist vs. partial blacklist ambiguity | Standardized strict closed allowlist `{ children, theme, mode, target, defaultMode }` on TS types & runtime stripping `role`, `aria-*`, `tabIndex`, `id`, `style`, `className`, `ref`, `hidden`, `inert`, `data-*`, handlers, & unknown props; `NODE_ENV` dev warning; Web-only. | `ADR-005`, `09-`, `15-`, `56-`, `63-` | `RESOLVED_IN_DOCS` |
| `P255-FND-008` | `MEDIUM` | Historical status/version/count inconsistencies in `17-`, `25-`, `26-`, `54-`, `59-` | Synchronized `ADR-007` `ACCEPTED` notes in `17-` & `26-`; aligned `25-`, `26-`, `30-`, `37-` to current ADR versions (`002` `v1.4.1`; `005`/`009`/`011` `v1.5.0`); clarified `54-` & `59-` `ea9b2c7` commit counts and external `audit_p254.py` provenance. | `17-`, `25-`, `26-`, `30-`, `37-`, `54-`, `59-`, `67-` | `RESOLVED_IN_DOCS` |
| `P255-FND-009` | `LOW` | External non-repo `audit_p254.py` citation in `EVRA-DOC-095` | Explained clearly in `59-` and `67-` that `audit_p254.py` ran as an external Windows scratch validation script outside Git, queuing Phase 05 `tooling/scripts/` QA tooling migration under `Q-006` without creating code/scripts now. | `59-`, `67-` | `RESOLVED_IN_DOCS` |
| `P255-FND-010` | `INFO` | Preserve `@evra-ui/icons` `0` Foundation runtime deps note | Preserved explicit `@evra-ui/icons` `0` runtime Foundation dependency & package-boundary invariant across `ADR-009`, `ADR-011`, `06-`, `07-`, `55-`, and `66-`. | `ADR-009`, `ADR-011`, `06-`, `07-`, `55-`, `66-` | `PRESERVED` |
