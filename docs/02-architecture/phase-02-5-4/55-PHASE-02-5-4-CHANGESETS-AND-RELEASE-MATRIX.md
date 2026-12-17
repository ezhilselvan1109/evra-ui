# Phase 02.5.4 Changesets and Release Propagation Matrix (`ADR-011` `v1.4.0`)

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-091` |
| **Title** | Phase 02.5.4 Changesets and Release Propagation Matrix (`ADR-011` `v1.4.0`) |
| **Version** | `1.0.0` |
| **Status** | `IN_REVIEW` |
| **Owner** | Release & Supply-Chain Architect |
| **Reviewer** | Maintainer (`Ezhil` — Pending Re-Review) |
| **Created Date** | `2026-12-16` |
| **Updated Date** | `2026-12-16` |
| **Purpose** | Specify binding `.changeset/config.json` `"updateInternalDependencies": "minor"` semantics, `0.1.0+` release floor governance, the `10`-scenario `Changesets` propagation matrix (`Decision A`), `4`-tier license/NOTICE boundaries, and the Phase 05–07 isolated `changeset version` test workspace plan (`P253-FND-004`, `P253-FND-011`). |
| **Scope** | Architecture & validation specification under [EVRA-ADR-011](../adr/ADR-011-versioning-compatibility-and-supply-chain-governance.md) (`v1.4.0` `PROPOSED`) and [21-VERSIONING-AND-COMPATIBILITY-ARCHITECTURE.md](../21-VERSIONING-AND-COMPATIBILITY-ARCHITECTURE.md); creates zero actual `.changeset/config.json` or package manifests in Phase 02. |
| **Related Documents** | [ADR-011](../adr/ADR-011-versioning-compatibility-and-supply-chain-governance.md), [21-VERSIONING-AND-COMPATIBILITY-ARCHITECTURE.md](../21-VERSIONING-AND-COMPATIBILITY-ARCHITECTURE.md), [22-ARCHITECTURE-SECURITY-AND-RISK-REVIEW.md](../22-ARCHITECTURE-SECURITY-AND-RISK-REVIEW.md), [37-ADR-MAINTAINER-DECISION-REGISTER.md](../37-ADR-MAINTAINER-DECISION-REGISTER.md), [54-PHASE-02-5-4-FINDING-CORRECTION-REPORT.md](./54-PHASE-02-5-4-FINDING-CORRECTION-REPORT.md) |
| **Related Requirements** | `FR-047`, `NFR-014`, `NFR-029`–`030`, `DXR-013`, `DTR-007`, `DTR-014`, `RCR-001`–`RCR-010` |

---

## 1. Binding `Changesets` Policy & `"updateInternalDependencies": "minor"`

Under Maintainer **Decision A** and official `@changesets/cli` (`changesets.dev` / `@changesets/assemble-release-plan`, `2026-12-16`), EVRA UI specifies:

1. **`fixed` Foundation Group:** `[["@evra-ui/tokens", "@evra-ui/theme", "@evra-ui/core"]]` — all three publish together on any Foundation bump at the shared highest calculated SemVer level (`0` Foundation version skew).
2. **`linked` Web Group:** `[["@evra-ui/headless-web", "@evra-ui/react"]]` — **Web-only** linkage (`@evra-ui/native` is explicitly **excluded**); untouched member does not publish solely because the sibling changed, **unless** `@evra-ui/headless-web` is bumped directly and `@evra-ui/react` depends on it across an unsatisfied `workspace:^` threshold (or both receive changesets and unify to the higher bump).
3. **`independent` Packages (omitted from `fixed` & `linked`):** `@evra-ui/native` and `@evra-ui/icons` advance purely on their own SemVer lines (`@evra-ui/react` reaching `2.0.0` never pulls `@evra-ui/native` to `2.0.0`).
4. **Binding **`"updateInternalDependencies": "minor"`** + `0.1.0+` Baseline:**
   * Why **`"minor"`** instead of `"patch"`: setting `"patch"` forces a cascading release of every consumer package whenever `@evra-ui/tokens`/`theme`/`core` receives even an internal documentation or bugfix `patch` bump (`0.1.0 -> 0.1.1`) whose API contract still satisfies `^0.1.0`. Setting **`"minor"`** updates internal `workspace:^` ranges **only** when a dependency bump is at least a `minor` bump **or** exceeds the consumer's rewritten `^x.y.z` SemVer range.
   * Why initial published releases start at **`0.1.0+` (never `0.0.x`)**: under strict SemVer rules used by `@changesets/assemble-release-plan`, `^0.0.z` treats every `patch` as breaking (`^0.0.1` rejects `0.0.2`), which would accidentally re-introduce cascading UI bumps on `0.0.x` fixes. Starting at `0.1.0` ensures `0.1.0 -> 0.1.1` stays compatible with `^0.1.0` while `0.1.x -> 0.2.0` accurately triggers dependent `patch` releases (`TEST_PENDING` — validated in `Section 3`).

---

## 2. Complete `10`-Scenario Release Propagation Matrix (`Decision A` + `minor` Policy)

All internal dependencies in git use `"workspace:^"`. Scenario statuses remain `DESIGN_PROPOSED` / `TEST_PENDING` until verified by the isolated `changeset version` fixture runner in Phase 05–07:

| Scenario ID | Trigger Package(s) | Requested Change Type | Direct Bumps | Fixed Group Co-Bumps | Linked Group Co-Bumps | `updateInternalDependencies` Propagation | Packages Explicitly Unchanged | Rationale |
|---|---|---|---|---|---|---|---|---|
| **Scenario 1** | `@evra-ui/tokens` | `patch` (`0.1.0 -> 0.1.1`) | `tokens@0.1.1` | `theme@0.1.1`, `core@0.1.1` | None (both stay `0.1.0` / `0.2.0` if untouched) | `0` cascading UI bumps (`0.1.1` satisfies `^0.1.0`) | `headless-web`, `react`, `native`, `icons` | `updateInternalDependencies: "minor"` avoids noisy UI patch releases on compatible `0.1.x` Foundation fixes while `fixed` syncs tokens/theme/core. |
| **Scenario 2** | `@evra-ui/tokens` | `minor` (`0.1.0 -> 0.2.0`) | `tokens@0.2.0` | `theme@0.2.0`, `core@0.2.0` | `[headless-web, react]` unify if triggered | Updates `workspace:^` (`^0.2.0`) across UI consumers; `0.1.0` UI packages get `patch` (since pre-`1.0` `minor` breaks `^0.1.0`) | `@evra-ui/icons` (`0` runtime EVRA dep) | Pre-`1.0.0` `0.1 -> 0.2` violates `^0.1.0`, forcing synchronized `patch` dependency-update bumps on `headless-web`, `react`, and `native` (`^0.2.0`). |
| **Scenario 3** | `@evra-ui/headless-web` | `minor` (`0.1.0 -> 0.2.0`) | `headless-web@0.2.0` | None (`tokens`/`theme`/`core` untouched) | `@evra-ui/react` (`linked` sibling) stays synchronized when touched (`^0.2.0` breaks `^0.1.0`, bumping `react` `patch`) | Rewrites `react`'s `@evra-ui/headless-web` dep to `^0.2.0` | `tokens`, `theme`, `core`, `native`, `icons` | Web-only `linked` + dependency threshold keeps `@evra-ui/native` and Foundation completely insulated from Web DOM changes. |
| **Scenario 4** | `@evra-ui/react` | `major` (`1.2.0 -> 2.0.0`) | `react@2.0.0` | None | `headless-web` untouched unless it ALSO holds a changeset (if touched, unifies to `2.0.0`) | None (`react` is a leaf consumer) | `tokens`, `theme`, `core`, `native`, `icons` (+ untouched `headless-web`) | Decision A Web `linked` isolation guarantees `@evra-ui/react` `2.0.0` never pulls `@evra-ui/native` (`1.x`) to `2.0.0`. |
| **Scenario 5** | `@evra-ui/native` | `minor` (`1.0.0 -> 1.1.0`) | `native@1.1.0` | None | None (`native` excluded from `linked`) | None (`native` is leaf) | `tokens`, `theme`, `core`, `headless-web`, `react`, `icons` | Independent `@evra-ui/native` ships Expo/RN features cleanly with zero Web churn. |
| **Scenario 6** | `@evra-ui/icons` | `minor` (`1.0.0 -> 1.1.0`) | `icons@1.1.0` | None | None (`icons` omitted from `fixed` & `linked`) | Optional `peerDependencies` on `react`/`native` remain range-compatible (`^1.0.0`) without forced UI releases | `tokens`, `theme`, `core`, `headless-web`, `react`, `native` | Independent `@evra-ui/icons` expands icon paths without churning core or UI packages. |
| **Scenario 7** | `@evra-ui/headless-web` + `@evra-ui/react` | `patch` + `minor` (`1.0.0` base -> `1.1.0`) | `headless-web@1.1.0`, `react@1.1.0` | None | Both advance to `1.1.0` (Web-only `linked` alignment) | `react`'s `headless-web` dep updates cleanly to `^1.1.0` | `tokens`, `theme`, `core`, `native`, `icons` | Demonstrates standard Web `linked` group convergence (`1.0.x + 1.1.0 -> 1.1.0` each). |
| **Scenario 8** | `@evra-ui/core` (post-`1.0`) | `minor` (`1.0.0 -> 1.1.0`) | `core@1.1.0` | `tokens@1.1.0`, `theme@1.1.0` | Dependent UI checks `^1.0.0` | `"updateInternalDependencies": "minor"` bumps `headless-web`, `react`, `native` internal ranges cleanly (`^1.1.0`) + publishes `patch` updates | `@evra-ui/icons` | Verifies post-`1.0.0` `"minor"` trigger propagates updated Foundation ranges (`^1.1.0`) uniformly across Web & Native. |
| **Scenario 9** | `@evra-ui/core` (cross-stream, post-`1.0`) | `major` (`1.1.0 -> 2.0.0`) | `core@2.0.0` | `tokens@2.0.0`, `theme@2.0.0` | `headless-web` & `react` receive `patch` bumps with `^2.0.0` deps (unless `headless-web`/`react` hold separate changesets) | Dependency-range break (`2.0.0` breaks `^1.1.0`) updates `headless-web`, `react`, `native` deps cleanly | `@evra-ui/icons` (`0` Foundation runtime dep) | Cross-platform major Foundation release keeps Web & Native on matching contract lines without coupling `react` (`2.x`) to `native` (`1.x`) versions. |
| **Scenario 10** | `@evra-ui/core` (graduation) | `major` (`0.3.0 -> 1.0.0`) | `core@1.0.0` | `tokens@1.0.0`, `theme@1.0.0` | `headless-web` & `react` receive `patch` (`^1.0.0` dep rewrite unless explicitly promoted to `1.0.0`) | `1.0.0` breaks `^0.3.0`, cleanly updating internal `workspace:^` constraints (`^1.0.0`) in Web & Native manifests | `@evra-ui/icons` | Proves `0.x -> 1.0.0` graduation preserves independent Native/Web versioning while keeping dependency manifests exact. |

---

## 3. Isolated `changeset version` Test Workspace Validation Protocol (`TEST_PENDING`)

Before Phase 07 executes live npm releases, Phase 05–06 CI provisioning MUST execute automated verification against an **isolated temporary workspace fixture** matching EVRA UI's exact 7-package graph (`0` edits or tags against live npm or repository branches):

1. Copy minimal skeleton manifests (`@evra-ui/tokens`, `theme`, `core`, `headless-web`, `react`, `native`, `icons`) at `0.1.0` / `1.0.0` plus the `.changeset/config.json` specification (`fixed`, `linked`, `"updateInternalDependencies": "minor"`, `"access": "public"`) into a temporary CI scratch directory (`mktemp -d`).
2. Seed synthetic `.changeset/*.md` fixtures for Scenarios `1`–`10` sequentially in isolated sub-copies.
3. Run `pnpm changeset version` inside each temporary fixture directory and assert JSON `version` + `dependencies` outputs for all `7` packages against Section 2 **exactly** (including verifying zero `^0.0.x` patch breaks, zero `@evra-ui/native` linkage to Web `react`, and exact `"^..."` rewritten internal bounds).
4. Current verification status: **`TEST_PENDING`** (to be executed once `.changeset/config.json` and root `package.json` manifests are created in Phase 05–07).

---

## Clear Decision Authority

* **Versioning Policy Authoring:** Release & Supply-Chain Architect (Phase 02.5.4).
* **Approval Authority:** Maintainer (`Ezhil` — pending `MANUAL` acceptance of `EVRA-ADR-011` `v1.4.0`).

## Review History

| Revision | Date | Author | Reviewer | Notes |
|---|---|---|---|---|
| `1.0.0` | `2026-12-16` | Architect (`Phase 02.5.4`) | `Ezhil` (`Pending`) | Locked `"updateInternalDependencies": "minor"`, `0.1.0+` floor, `10` release scenarios, and isolated `changeset version` fixture protocol. |
