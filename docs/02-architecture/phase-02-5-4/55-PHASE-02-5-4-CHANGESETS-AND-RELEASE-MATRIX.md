# Phase 02.5.4 Changesets and Release Propagation Matrix (`ADR-011` `v1.4.0`)

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-091` |
| **Title** | Phase 02.5.4 Changesets and Release Propagation Matrix (`ADR-011` `v1.4.0`) |
| **Version** | `1.1.0` |
| **Status** | `IN_REVIEW` |
| **Owner** | Release & Supply-Chain Architect |
| **Reviewer** | Maintainer (`Ezhil` — Pending Re-Review) |
| **Created Date** | `2026-12-16` |
| **Updated Date** | `2026-12-17` |
| **Purpose** | Specify binding `.changeset/config.json` `"updateInternalDependencies": "minor"` semantics, `0.1.0+` release floor governance, the authoritative unified `10`-scenario `Changesets` propagation matrix (`Decision A`, aligned verbatim with `ADR-011` `v1.5.0` & `EVRA-DOC-102`), `4`-tier license/NOTICE boundaries, and the Phase 05–07 isolated `changeset version` test workspace plan (`P255-FND-001`, `P255-FND-010`). |
| **Scope** | Architecture & validation specification under [EVRA-ADR-011](../adr/ADR-011-versioning-compatibility-and-supply-chain-governance.md) (`v1.5.0` `PROPOSED`), [EVRA-DOC-102](../phase-02-5-6/66-PHASE-02-5-6-CHANGESETS-AUTHORITATIVE-MATRIX.md), and [21-VERSIONING-AND-COMPATIBILITY-ARCHITECTURE.md](../21-VERSIONING-AND-COMPATIBILITY-ARCHITECTURE.md); creates zero actual `.changeset/config.json` or package manifests in Phase 02. |
| **Related Documents** | [ADR-011](../adr/ADR-011-versioning-compatibility-and-supply-chain-governance.md), [21-VERSIONING-AND-COMPATIBILITY-ARCHITECTURE.md](../21-VERSIONING-AND-COMPATIBILITY-ARCHITECTURE.md), [22-ARCHITECTURE-SECURITY-AND-RISK-REVIEW.md](../22-ARCHITECTURE-SECURITY-AND-RISK-REVIEW.md), [37-ADR-MAINTAINER-DECISION-REGISTER.md](../37-ADR-MAINTAINER-DECISION-REGISTER.md), [54-PHASE-02-5-4-FINDING-CORRECTION-REPORT.md](./54-PHASE-02-5-4-FINDING-CORRECTION-REPORT.md) |
| **Related Requirements** | `FR-047`, `NFR-014`, `NFR-029`–`030`, `DXR-013`, `DTR-007`, `DTR-014`, `RCR-001`–`RCR-010` |

---

## 1. Binding `Changesets` Policy & `"updateInternalDependencies": "minor"`

Under Maintainer **Decision A** and official `@changesets/cli` (`changesets.dev` / `@changesets/assemble-release-plan`, `2026-12-16`), EVRA UI specifies:

1. **`fixed` Foundation Group:** `[["@evra-ui/tokens", "@evra-ui/theme", "@evra-ui/core"]]` — all three publish together on any Foundation bump at the shared highest calculated SemVer level (`0` Foundation version skew).
2. **`linked` Web Group:** `[["@evra-ui/headless-web", "@evra-ui/react"]]` — **Web-only** linkage (`@evra-ui/native` is explicitly **excluded**); untouched member does not publish solely because its sibling changed; **however, whenever both members enter the same release plan — including via a broken internal dependency range evaluated by `determineDependents` — `linked` unifies their releasing versions to the highest group version rather than leaving the dependent at an independent `patch`**.
3. **`independent` Packages (omitted from `fixed` & `linked`):** `@evra-ui/native` and `@evra-ui/icons` advance purely on their own SemVer lines (`@evra-ui/react` reaching `2.0.0` never pulls `@evra-ui/native` to `2.0.0`; `@evra-ui/icons` retains `0` runtime Foundation dependencies per `P255-FND-010`).
4. **Binding **`"updateInternalDependencies": "minor"`** + `0.1.0+` Baseline:**
   * Why **`"minor"`** instead of `"patch"`: setting `"patch"` forces a cascading release of every consumer package whenever `@evra-ui/tokens`/`theme`/`core` receives even an internal documentation or bugfix `patch` bump (`0.1.0 -> 0.1.1`) whose API contract still satisfies `^0.1.0`. Setting **`"minor"`** updates internal `workspace:^` ranges **only** when a dependency bump is at least a `minor` bump **or** exceeds the consumer's rewritten `^x.y.z` SemVer range.
   * Why initial published releases start at **`0.1.0+` (never `0.0.x`)**: under strict SemVer rules used by `@changesets/assemble-release-plan`, `^0.0.z` treats every `patch` as breaking (`^0.0.1` rejects `0.0.2`), which would accidentally re-introduce cascading UI bumps on `0.0.x` fixes. Starting at `0.1.0` ensures `0.1.0 -> 0.1.1` stays compatible with `^0.1.0` while `0.1.x -> 0.2.0` accurately triggers dependent `patch` releases (`TEST_PENDING` — validated in `Section 3`).

---

## 2. Authoritative `10`-Scenario Release Matrix *(Identical Across `EVRA-ADR-011` `v1.5.0`, `EVRA-DOC-091` `v1.1.0`, & `EVRA-DOC-102`)*

All internal dependencies in git use `"workspace:^"`. Scenario statuses remain `DESIGN_PROPOSED` / `TEST_PENDING` until verified by the isolated `changeset version` fixture runner in Phase 05–07:

| # | Scenario | Trigger Package & Changeset Type | Starting Versions (`tokens/theme/core` \| `hw/react` \| `native` \| `icons`) | Resulting Versions & Sync Rules (`fixed` / `linked` / Independent) | Internal `^` Dependency Range Updates & Release Scope |
|---|---|---|---|---|---|
| **1** | **Foundation `patch` release** | `@evra-ui/tokens` (`patch`) | `0.1.0/0.1.0/0.1.0` \| `0.1.0/0.1.0` \| `0.1.0` \| `0.1.0` | **`fixed`:** `tokens`, `theme`, `core` -> `0.1.1`. UI & `icons` untouched (remain at `0.1.0`). | `0` dep cascades (`^0.1.0` satisfies `0.1.1` & `"minor"` suppresses `patch`); only Foundation publishes (`3` tarballs). |
| **2** | **Foundation `minor` / breaking release (pre-`1.0`)** | `@evra-ui/theme` (`minor`) | `0.1.1/0.1.1/0.1.1` \| `0.1.0/0.1.0` \| `0.1.0` \| `0.1.0` | **`fixed`:** `tokens`, `theme`, `core` -> `0.2.0`. Pre-`1.0` `0.2.0` fails `^0.1.0`, adding `headless-web`, `react` -> `0.1.1` (`patch`, synced inside `linked` at `0.1.1`) & `native` -> `0.1.1` (`patch`). `icons` stays `0.1.0`. | Rewrites `headless-web`, `react`, `native` internal bounds to `^0.2.0`; `6` packages publish (`icons` unpublished — `0` Foundation runtime deps). |
| **3** | **Web `linked`-group `patch` release** | `@evra-ui/react` (`patch`) | `0.2.0`×3 \| `0.1.1/0.1.1` \| `0.1.1` \| `0.1.0` | **`linked`:** ONLY `react` bumps `0.1.1 -> 0.1.2` (unchanged `headless-web` does NOT publish; if `react` started behind `headless-web`, `react` aligns cleanly along the highest `linked` group track). | `0` Foundation, `headless-web`, `native`, or `icons` range/version changes; ONLY `@evra-ui/react` (`1` tarball) publishes. |
| **4** | **Web `linked`-group `major` release** | `@evra-ui/headless-web` (`major`) | `1.0.0`×3 \| `1.0.0/1.0.0` \| `1.0.0` \| `1.0.0` | **`linked` + Broken Dep:** `headless-web` -> `2.0.0`. `react` (`^1.0.0` fails `2.0.0`) enters the SAME release plan via `determineDependents`; because both release together in `linked`, **`react` unifies with `headless-web` -> `2.0.0`**! `native` stays `1.0.0`. | Rewrites `react`'s `@evra-ui/headless-web` range to `^2.0.0`; `2` Web packages publish; Foundation, `native` (`1.0.0`), and `icons` stay unpublished. |
| **5** | **Native independent `patch` release** | `@evra-ui/native` (`patch`) | `1.0.0`×3 \| `2.0.0/2.0.0` \| `1.0.0` \| `1.0.0` | **Independent:** `@evra-ui/native` -> `1.0.1` ONLY (never pulled to Web's `2.0.0`). | Zero internal ranges altered; ONLY `@evra-ui/native` (`1` tarball) publishes. |
| **6** | **Native independent breaking (`major`) release** | `@evra-ui/native` (`major`) | `1.0.0`×3 \| `2.0.0/2.0.0` \| `1.0.1` \| `1.0.0` | **Independent:** `@evra-ui/native` -> `2.0.0` ONLY; Web `2.0.0` & Foundation untouched. | Zero cross-platform bumps; ONLY `@evra-ui/native` (`1` tarball) publishes. |
| **7** | **Icons independent release** | `@evra-ui/icons` (`minor`) | `1.0.0`×3 \| `2.0.0/2.0.0` \| `2.0.0` \| `1.0.0` | **Independent:** `@evra-ui/icons` -> `1.1.0` ONLY (`0` Foundation runtime deps, optional peer on components triggers `0` UI bumps). | Optional `peerDependencies` ranges unaffected; ONLY `@evra-ui/icons` (`1` tarball) publishes. |
| **8** | **Simultaneous Foundation + Web releases (`fixed` + `linked` unification)** | `@evra-ui/tokens` (`minor`) + `@evra-ui/react` (`minor`) | `0.2.0`×3 \| `0.1.2/0.1.2` \| `0.1.1` \| `0.1.0` | **`fixed`:** Core -> `0.3.0`. Broken `^0.2.0` pulls **unmodified `headless-web`** into the SAME release plan alongside **`react` (`0.1.2 -> 0.2.0` `minor`)**; `linked` unifies BOTH releasing Web packages to **`0.2.0`**! `native` bumps `patch` -> `0.1.2` independently. `icons` untouched (`0.1.0`). | Foundation (`0.3.0` -> `^0.3.0` in `hw`, `react`, `native`), Web (`hw@0.2.0` + `react@0.2.0`, `^0.2.0`), `native@0.1.2` publish (`6` tarballs); `icons` unpublished. |
| **9** | **Foundation post-`1.0` `minor` or `major` release** | `@evra-ui/core` (`minor`, OR `major`) | `1.0.0`×3 \| `2.0.0/2.0.0` \| `2.0.0` \| `1.1.0` | **`fixed`:** Core -> `1.1.0` (if `minor`) / `2.0.0` (if `major`). Under `updateInternalDependencies: "minor"`, BOTH `minor` (`1.1.0`) and `major` (`2.0.0`) trigger `determineDependents` `patch` bumps across direct dependents: `hw` (`2.0.1`), `react` (`2.0.1`), `native` (`2.0.1` -> independent line preserved!). `icons` stays `1.1.0`. | Rewrites `hw`, `react`, `native` internal Core bounds (`^1.1.0` or `^2.0.0`); `6` packages publish (`icons` stays unpublished). |
| **10** | **Mixed release involving Native, Icons, and Web** | `native` (`patch`) + `icons` (`minor`) + `react` (`patch`) | `1.1.0`×3 \| `2.0.1/2.0.1` \| `2.0.1` \| `1.1.0` | **Mixed:** `native` -> `2.0.2`, `icons` -> `1.2.0`, `react` -> `2.0.2`. Untouched `headless-web` (`2.0.1`) and Foundation (`1.1.0`) do **not** publish! | Each changed leaf updates its own `CHANGELOG.md` in one release PR without touching `headless-web` or Foundation (`3` tarballs). |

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
* **Approval Authority:** Maintainer (`Ezhil` — pending `MANUAL` acceptance of `EVRA-ADR-011` `v1.5.0`).

## Review History

| Revision | Date | Author | Reviewer | Notes |
|---|---|---|---|---|
| `1.0.0` | `2026-12-16` | Architect (`Phase 02.5.4`) | `Ezhil` (`Pending`) | Locked `"updateInternalDependencies": "minor"`, `0.1.0+` floor, `10` release scenarios, and isolated `changeset version` fixture protocol. |
| `1.1.0` | `2026-12-17` | Architect (`Phase 02.5.6`) | `Ezhil` (`Pending`) | Reconciled (`P255-FND-001`, `010`) onto the single unified `10`-scenario matrix matching `ADR-011` `v1.5.0` & `EVRA-DOC-102` verbatim. |
