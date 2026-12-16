# Source Input Register

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-004` |
| **Title** | Source Input Register |
| **Version** | `1.5.0` |
| **Status** | `APPROVED` |
| **Approved Date** | `2026-12-16` |
| **Approved By** | Maintainer (`MANUAL` approval) |
| **Created Date** | `2026-12-16` |
| **Updated Date** | `2026-12-16` |
| **Purpose** | Inventory every project input for Phase 00, record verified availability and full inspection evidence for `SRC-002` and `SRC-003`, preserve line-level reconciliation against approved architecture, and document remaining source discrepancies. |
| **Scope** | All project source documents, repository artifacts, external engineering references, and maintainer baseline instructions evaluated through Phase 00.6. |
| **Related Documents** | [00-PROJECT-OVERVIEW.md](./00-PROJECT-OVERVIEW.md), [02-PRODUCT-SCOPE-AND-GOALS.md](./02-PRODUCT-SCOPE-AND-GOALS.md), [04-ARCHITECTURE-BASELINE.md](./04-ARCHITECTURE-BASELINE.md), [05-ASSUMPTIONS-AND-CONSTRAINTS.md](./05-ASSUMPTIONS-AND-CONSTRAINTS.md), [07-DOCUMENTATION-GOVERNANCE.md](./07-DOCUMENTATION-GOVERNANCE.md), [PHASE-00-COMPLETION-REPORT.md](./PHASE-00-COMPLETION-REPORT.md), [PHASE-00-REVIEW-REPORT.md](./PHASE-00-REVIEW-REPORT.md), [PHASE-00.2-SOURCE-RECONCILIATION-REPORT.md](./PHASE-00.2-SOURCE-RECONCILIATION-REPORT.md), [50-CATEGORY-TAXONOMY-VALIDATION.md](./50-CATEGORY-TAXONOMY-VALIDATION.md) |

---

## 1. Classification Taxonomies

* **`PROJECT_AVAILABILITY` / `AGENT_AVAILABILITY`:** `AVAILABLE`, `PARTIALLY_AVAILABLE`, `UNAVAILABLE`, `NOT_APPLICABLE`.
* **`INSPECTION_STATUS`:** `INSPECTED`, `PARTIALLY_INSPECTED`, `NOT_INSPECTED`, `DEFERRED`.
* **Statement Governance Status:** `APPROVED`, `PROPOSED`, `UNVERIFIED`, `DEFERRED`, `CONFLICT`, `MISSING`.
* **Reconciliation Classification:** `ALIGNED`, `CONFLICT`, `PARTIALLY_ALIGNED`, `DEFERRED`, `NOT_APPLICABLE` (plus `OUTDATED` / `SUPERSEDED` / `REQUIRES_CLARIFICATION` where applicable).

---

## 2. Source Input Inventory

Verified on branch `dev/create-document` at commit `71b634dc7e16d8a353fa11004270dbd14d3e518b` (`71b634d`):

| Source ID | File / Input Name | Location / Size / Lines | Project Availability | Agent Availability | Inspection Status | Authority | Key Findings | Related Documents |
|---|---|---|---|---|---|---|---|---|
| `SRC-001` | `MASTER PROMPT 00 — EVRA UI` | Session instruction | `AVAILABLE` | `AVAILABLE` | `INSPECTED` | `APPROVED` | Confirmed project identity, baseline technology decisions, cross-platform separation, Phase 00 doc layout, governance, strict no-code rule | `EVRA-DOC-001`, `EVRA-DOC-005`, `EVRA-DOC-008` |
| `SRC-002` | `Creating a UI Library.txt` | `D:\learning\evra-ui\docs\resource\Creating a UI Library.txt` (`17,133` bytes, `625` lines, committed at `98416e9`) | `AVAILABLE` | **`AVAILABLE`** | **`INSPECTED`** | Reference / Proposals | Web-only React UI library design guide (`@ez-ui/*` 4-package layout, Vite/Rollup, ESM-first v1, CSS Modules + CSS Variables, `createTheme`, `sx` prop, Vitest/Storybook/Playwright). Reconciled against EVRA cross-platform baseline in Section 4 | `EVRA-DOC-004`, `005`, `006`, `010`, `011`, `012` |
| `SRC-003` | `UI Component Categories.txt` | `D:\learning\evra-ui\docs\resource\UI Component Categories.txt` (`24,237` bytes, `877` lines, committed at `98416e9`) | `AVAILABLE` | **`AVAILABLE`** | **`INSPECTED`** | Reference / Blueprint | `# EVRA UI — Foundation Engineering Blueprint`: confirms 8 domain ranges (`01–50`), component spec template, TypeScript registry, shared/web/native contract split, 3-tier classification, 10 milestones (`M1`–`M10`), 13-pkg layout; **does NOT enumerate the 50 numbered categories** (`NOT_SPECIFIED_IN_SOURCE`, cites missing `<FileCite ref_id="turn0file2"/>`) | `EVRA-DOC-001`, `003`, `004`, `005`, `006`, `009`, `010`, `011`, `012`, `013` |
| `SRC-004` | `README.md` | `D:\learning\evra-ui\README.md` (`9` bytes, `9561d39`) | `AVAILABLE` | `AVAILABLE` | `INSPECTED` | Reference | `# evra-ui`; preserved unchanged | `EVRA-DOC-001`, `010`, `011` |
| `SRC-005` | `LICENSE` | `D:\learning\evra-ui\LICENSE` (`1,092` bytes, `9561d39`) | `AVAILABLE` | `AVAILABLE` | `INSPECTED` | `APPROVED` | MIT License (`Copyright (c) 2026 Ezhil Selvan P`); preserved unchanged | `EVRA-DOC-001`, `006`, `011` |
| `SRC-006` | Reference OSS Ecosystems (MUI, Radix UI, Base UI, React Aria, RN Paper, Tamagui) | Public GitHub URLs (`SRC-001` Sec. 8) | `AVAILABLE` | `PARTIALLY_AVAILABLE` (Scope/URLs only) | `PARTIALLY_INSPECTED` (`DEFERRED`) | `PROPOSED` / Reference | Defines OSS architectural study areas; ADR evaluations deferred to Phase 02 | `EVRA-DOC-005` |
| `SRC-007` | FlowPilot Workspace Task Schema | `D:\learning\flowpilot\tasks\phase-00\TASK-001.md`, `.flowpilot\project.yaml` | `AVAILABLE` | `AVAILABLE` | `INSPECTED` | Reference | Sequential execution, YAML task schema, verification gates; external repo untouched | `EVRA-DOC-008`, `009` |
| `SRC-008` | `MASTER PROMPT 00.1` | Session instruction (`dc00c26`) | `AVAILABLE` | `AVAILABLE` | `INSPECTED` | `APPROVED` | Shared-contract vs. platform-interaction separation, 3-tier component classification, 7-column open questions, `EVRA-DOC-011` | `EVRA-DOC-001`–`011` |
| `SRC-009` | `MASTER PROMPT 00.2` | Session instruction (`18999fc`) | `AVAILABLE` | `AVAILABLE` | `INSPECTED` | `APPROVED` | Dual availability tracking, reconciliation rules, `EVRA-DOC-012` | `EVRA-DOC-001`, `004`, `006`–`008`, `010`–`012` |
| `SRC-010` | `MASTER PROMPT 00.5`–`00.8` (with `SRC-002` & `SRC-003` in `docs/resource/`) | Session instructions + `docs/resource/` (`98416e9` / `71b634d`) | `AVAILABLE` | `AVAILABLE` | `INSPECTED` | `APPROVED` | Complete inspection of `SRC-002` & `SRC-003`, `EVRA-DOC-013`, maintainer `APPROVED` `Q-005` (Option A deferral to Phase 03 `M1`), and Phase 00.8 approval of `EVRA-DOC-001`–`013` | `EVRA-DOC-001`–`013` |

---

## 3. Source Inspection Evidence

* **`SRC-002` (`Creating a UI Library.txt`):** Read completely (`lines 1–625`, `17,133` bytes) via `read_file`. Covers `# Step 1: System design for your React UI library` through `Section 11` (`Your first architectural assignment`). Note: contains interactive UI widget markup (`<box>`, `<grid>`, `<radio-group>`, `<button>`) from its original tutorial origin.
* **`SRC-003` (`UI Component Categories.txt`):** Read completely (`lines 1–800` and `801–877`, `24,237` bytes) via `read_file`. Covers `# EVRA UI — Foundation Engineering Blueprint` through `Section 13`. Note: line 24 contains an unresolved citation `<FileCite ref_id="turn0file2"/>`, and the 50 individual numbered categories `01`–`50` are not enumerated inside `SRC-003` (see [50-CATEGORY-TAXONOMY-VALIDATION.md](./50-CATEGORY-TAXONOMY-VALIDATION.md)).

---

## 4. Source Reconciliation Evidence Register (`SRC-002` & `SRC-003`)

| Finding ID | Source | Section / Lines | Original Statement | EVRA UI Baseline | Classification | Required Action |
|---|---|---|---|---|---|---|
| `REC-001` | `SRC-002` | Intro, L3–14 | TypeScript, Monorepo, CSS Modules + CSS Variables; UI library as platform (tokens, theming, utilities, DX) | TypeScript + Monorepo (`pnpm`, Turborepo) + CSS Modules + CSS Variables | `ALIGNED` | Preserve baseline |
| `REC-002` | `SRC-002` | Sec. 1, L20–45 | Functional reqs (Components, Theme, Styling, Provider, Hooks, Utilities, Icons, Customization, Docs) & NFRs (Tree shaking, Type safety, Performance, A11y, Extensibility, Consistency, Maintainability) | Matches EVRA UI scope & quality goals (`EVRA-DOC-002`, `003`), except web-only DOM assumptions (`DOM helpers`, `useMediaQuery`) | `PARTIALLY_ALIGNED` | Carry NFRs/reqs into Phase 01; ensure cross-platform web+native framing |
| `REC-003` | `SRC-002` | Sec. 2–4, L46–208 | Web-only React architecture (`@ez-ui/react`, `@ez-ui/theme`, `@ez-ui/styles`, `@ez-ui/icons`); `npm install @ez-ui/react`; React-only consumer target | Cross-platform Web (React/Next.js) + Native (RN/Expo); official package names & boundaries deferred to Phase 02 ADRs | `CONFLICT` (web-only & `@ez-ui/*` naming) / `DEFERRED` (pkg boundaries) | Reject web-only restriction & `@ez-ui/*` auto-adoption (`CONF-003`, `CONF-005`); resolve packages in Phase 02 ADR (`Q-002`, `Q-003`) |
| `REC-004` | `SRC-002` | Sec. 4 & 9, L199–205, L523–532 | Theme independent of components; utilities independent of components; separate styling & behavior; no circular deps; explicit public exports | Directly matches EVRA UI dependency invariants (`EVRA-DOC-005` Sec. 2.5) | `ALIGNED` | Preserve in Phase 02/05 architecture specs |
| `REC-005` | `SRC-002` | Sec. 5–6, L213–388 | `createTheme()`, `ThemeProvider` via Context + scoped CSS custom properties (`--ez-palette-*`), light/dark modes, TS theme augmentation | Conceptual theme contracts aligned; web uses CSS Variables while native uses `StyleSheet` + JS theme objects (`EVRA-DOC-005` Sec. 5.3) | `PARTIALLY_ALIGNED` / `DEFERRED` | Replace `--ez-*` prefix; defer concrete theme engine & resolution implementation to Phase 02 ADR (`Q-015`) |
| `REC-006` | `SRC-002` | Sec. 7, L389–443 | Consistent props (`variant`, `color`, `size`, `disabled`, `className`, `sx`, `ref`) + controlled/uncontrolled (`value`/`onChange`, `defaultValue`) | Controlled/uncontrolled & `variant`/`size`/`disabled` aligned; `className`/`ref` web-only; `sx` prop conflicts with zero-runtime CSS Modules/StyleSheet baseline | `PARTIALLY_ALIGNED` (`sx` `CONFLICT` / `DEFERRED`) | Keep `className`/`ref` web-scoped; log `sx` API rejection/deferral as `Q-019` |
| `REC-007` | `SRC-002` | Sec. 8, L444–518 | `pnpm`, `Turborepo`, `TypeScript` (`ALIGNED`); `Vite / Rollup`, `"For the first version, ESM is sufficient"`, `Vitest`, `Storybook`, `Playwright`, compiled CSS distribution | `pnpm`, Turborepo, TS `ALIGNED`; bundler, ESM/CJS, `.d.ts`, CSS distribution, test/doc tools are `DEFERRED` to Phase 02/06 ADRs | `PARTIALLY_ALIGNED` / `DEFERRED` | Do NOT lock Vite/Rollup or ESM-first v1; track under `Q-013`, `Q-014`, `Q-016`, `Q-017` |
| `REC-008` | `SRC-003` | Intro & Sec. 1, L1–84 | EVRA UI cross-platform baseline (`50-category ecosystem`, React/Next.js/RN/Expo, TS, pnpm, Turborepo, CSS Modules+Vars, RN StyleSheet, Hybrid); 6 engineering layers | Matches EVRA UI approved baseline (`EVRA-DOC-005`) | `ALIGNED` | Preserve; track missing `<FileCite ref_id="turn0file2"/>` (`L24`) |
| `REC-009` | `SRC-003` | Sec. 2, L85–113 | 8 domains (`01–50`), single canonical category rule, 6 illustrative mappings; **missing individual 01–50 category list** | 8-domain structural grouping `ALIGNED`; 50 numbered category list missing from `SRC-003` | `PARTIALLY_ALIGNED` (`BLOCKED` on 50-cat list) | Captured in `EVRA-DOC-013`; `Q-005` (`APPROVED`, `2026-12-16`) defers 50-category authoring to Phase 03 `M1` |
| `REC-010` | `SRC-003` | Sec. 3–4, L115–376 | Spec-first component spec template + TypeScript `component-registry` (`ComponentDefinition`, `ComponentLayer = "styled" \| "headless" \| "both"`) | Spec-first workflow `ALIGNED`; `"headless"` slug in `ComponentLayer` mismatches Sec. 8 & EVRA 3-tier classification (`STYLED_ONLY`, `STYLED_WITH_BASIC_BEHAVIOR`, `HEADLESS_AND_STYLED`) | `PARTIALLY_ALIGNED` / `DEFERRED` | Registry deferred to Phase 03–05; reconcile `ComponentLayer` naming via `Q-020` |
| `REC-011` | `SRC-003` | Sec. 5, L377–518 | Shared contracts (`core`), Web contracts (`react`), Native contracts (`native`) without `react-dom`/`react-native` in core; **`onPress` common action callback** | Shared vs. platform contract split `ALIGNED`; universal `onPress` on web unapproved | `PARTIALLY_ALIGNED` (`onPress` `DEFERRED`) | Log `onPress` vs. `onClick` under `Q-019` / `Q-021` for Phase 02/04 |
| `REC-012` | `SRC-003` | Sec. 6, L519–589 | Component dependency rules 1–7 (`ALIGNED`); example compositions include **`ProductCard`** (L576) & `IconButton` dep mismatch vs. L337 | Dependency rules `ALIGNED`; `ProductCard` violates domain-agnostic library boundary (`EVRA-DOC-009`) | `CONFLICT` (`ProductCard`) / `ALIGNED` (rules) | Exclude domain-specific components from core library (`EVRA-DOC-009`) |
| `REC-013` | `SRC-003` | Sec. 7–8, L590–680 | Component folder layouts & 3-tier classification (`Styled only`, `Headless + Styled`, `Styled with optional behavior`); `Dialog` puts `Focus management` & `Keyboard handling` inside `Headless Primitive` | 3-tier classification `ALIGNED`; DOM focus & keyboard handling belong in Web adapter (`EVRA-DOC-005`), not platform-agnostic headless layer | `PARTIALLY_ALIGNED` (`Dialog` L666–670 `CONFLICT`) | Keep DOM focus/keyboard in Web adapter (`EVRA-DOC-005`); defer folder structure to Phase 02/04 |
| `REC-014` | `SRC-003` | Sec. 9–13, L681–877 | 8-step lifecycle, acceptance criteria, `M1`–`M10` milestones, 13-pkg foundation (`core`, `types`, `tokens`, `theme`, etc.), `docs/architecture/` folders | Lifecycle & spec-first `ALIGNED`; 13-pkg layout `DEFERRED` (`Q-003`); `docs/architecture/` superseded by `docs/00`–`08/` (`EVRA-DOC-008`) | `DEFERRED` (pkgs) / `SUPERSEDED` (docs layout) | Keep package layout deferred; preserve `docs/00`–`08/` |

---

## 5. Source Conflict Register

| Conflict ID | Involved Sources | Description | Resolution Status | Notes |
|---|---|---|---|---|
| `CONF-001` | `SRC-001`/`008`/`009` vs. `SRC-002`/`003` | `SRC-002` and `SRC-003` were previously `UNAVAILABLE` to the coding agent. | **`RESOLVED`** (Phase 00.6) | Both files attached in repo root and completely inspected (`625` & `877` lines). |
| `CONF-002` | Phase 00 `v1.0.0` vs. `SRC-008` Sec. 7 | Initial drafts blurred platform interaction adapters into shared layers and omitted 3-tier classification. | `RESOLVED` (in `v1.1.0`) | Corrected across `EVRA-DOC-001`–`009`. |
| `CONF-003` | `SRC-002` (`@ez-ui/*`) vs. `EVRA UI` | `SRC-002` uses `@ez-ui/react`, `@ez-ui/theme`, `--ez-*` prefixes. | `SUPERSEDED` / `DEFERRED` | Rejected for automatic adoption; official package naming deferred to Phase 02 ADR (`Q-002`). |
| `CONF-004` | `SRC-003` (`UI Component Categories.txt`) vs. 50-category validation goal | `SRC-003` confirms the 8-domain ranges (`01–50`) and cites `<FileCite ref_id="turn0file2"/>`, but does **not** enumerate the 50 numbered categories (listing `"Define all 50 component categories"` as M1). | **`DEFERRED` (`Q-005` `APPROVED`, `2026-12-16`)** | `EVRA-DOC-013` keeps taxonomy enumeration `BLOCKED` / not validated; `Q-005` Option A (`APPROVED`) defers 50-category authoring & validation to Phase 03 Milestone `M1`. |
| `CONF-005` | `SRC-002` (web-only React, `sx`, Vite/ESM-first) vs. `EVRA UI` baseline (`SRC-001`/`003`) | `SRC-002` is a web-only React tutorial omitting React Native/Expo, proposing optional `sx` prop, and suggesting ESM-first v1 with Vite/Rollup. | `RESOLVED` (`SRC-001`/`003` baseline governs) / `DEFERRED` | Cross-platform baseline governs; bundler, ESM/CJS, and `sx` prop remain deferred/unapproved (`Q-013`, `Q-016`, `Q-019`). |
