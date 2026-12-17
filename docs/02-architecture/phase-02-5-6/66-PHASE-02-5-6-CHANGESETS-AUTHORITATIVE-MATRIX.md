# Phase 02.5.6 Authoritative Changesets 10-Scenario Release Matrix

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-102` |
| **Title** | Phase 02.5.6 Authoritative Changesets 10-Scenario Release Matrix |
| **Version** | `1.0.0` |
| **Status** | `IN_REVIEW` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Release Engineering & Versioning Architect |
| **Reviewer** | Maintainer (`Ezhil` — Pending Review) |
| **Purpose** | Establish the single canonical `10`-scenario Changesets behavior matrix matching `EVRA-ADR-011` (`v1.5.0`) and `EVRA-DOC-091` (`55-`) verbatim, resolving `P255-FND-001` (`HIGH`) and preserving `P255-FND-010`. |
| **Scope** | Binding Changesets policy (`updateInternalDependencies: "minor"`, `0.1.0+` floor, Decision A `fixed`/`linked`/independent grouping, `workspace:^`, and isolated fixture verification protocol `DTR-014`). Zero `.changeset/` files created now. |
| **Source References** | [ADR-011](../adr/ADR-011-versioning-compatibility-and-supply-chain-governance.md) (`v1.5.0`), [55-PHASE-02-5-4-CHANGESETS-AND-RELEASE-MATRIX.md](../phase-02-5-4/55-PHASE-02-5-4-CHANGESETS-AND-RELEASE-MATRIX.md) (`EVRA-DOC-091`), [21-VERSIONING-AND-COMPATIBILITY-ARCHITECTURE.md](../21-VERSIONING-AND-COMPATIBILITY-ARCHITECTURE.md). |
| **Related ADRs** | `EVRA-ADR-011` (`v1.5.0`, `PROPOSED`). |
| **Related Documents** | [62-PHASE-02-5-6-FINDINGS-CORRECTION-REPORT.md](./62-PHASE-02-5-6-FINDINGS-CORRECTION-REPORT.md), [67-PHASE-02-5-6-CROSS-DOCUMENT-CONSISTENCY-REPORT.md](./67-PHASE-02-5-6-CROSS-DOCUMENT-CONSISTENCY-REPORT.md). |
| **Related Requirements** | `NFR-014`, `NFR-029`, `NFR-030`, `RCR-001`–`009`, `DTR-014`. |
| **Decisions and Unresolved Assumptions** | All `10` scenario predictions remain `DESIGN_PROPOSED` / `TEST_PENDING` until validated by executing real `pnpm changeset version` inside the Phase 05–07 isolated fixture suite. |
| **Traceability** | `P255-FND-001`, `P255-FND-010` -> `ADR-011` `v1.5.0` == `55-` == `66-` (verbatim identity). |
| **Review Requirements** | Verify character-for-character agreement across `ADR-011` `v1.5.0`, `EVRA-DOC-091` (`55-`), and this document (`EVRA-DOC-102`). |

---

## 1. Exact Configuration Rules (`Decision A` + Binding `"minor"` Policy)
1. **Packages (`7`-Pkg Primary Topology):** Foundation `fixed` (`@evra-ui/tokens`, `@evra-ui/theme`, `@evra-ui/core`), Web `linked` (`@evra-ui/headless-web`, `@evra-ui/react`), Independent Native (`@evra-ui/native`), Independent Icons (`@evra-ui/icons`).
2. **Pre-`1.0` Floor (`>=0.1.0`) & `"updateInternalDependencies": "minor"`:**
   * All workspace packages launch at `0.1.0+` (`0.0.z` forbidden because `^0.0.z` breaks every patch).
   * With `"updateInternalDependencies": "minor"`, internal `workspace:^` -> `"^x.y.z"` dependency ranges trigger dependent `patch` bumps via `@changesets/assemble-release-plan` (`determineDependents`) ONLY on `minor`/`major` dependency bumps (or whenever `semver.satisfies(nextVersion, range)` returns `false`, including pre-1.0 `0.1.x -> 0.2.0` vs `^0.1.0`), avoiding `patch` release churn (`Scenario 1`).
3. **`linked` + `determineDependents` Alignment Rule (`P255-FND-001` Fix):**
   * An untouched `linked` member (`headless-web` or `react`) is NOT bumped merely because its sibling releases independently (`Scenario 3`).
   * **HOWEVER**, whenever BOTH `linked` members enter the SAME release plan (e.g., `Scenario 4` where `headless-web` breaks `^1.0.0` so `determineDependents` adds `react`, or `Scenario 8` where broken Foundation `^0.2.0` pulls untouched `headless-web` alongside a releasing `react` `minor`), Changesets `linked` group resolution synchronizes BOTH releasing packages to the highest group version!
4. **Icons Boundary (`P255-FND-010`):** `@evra-ui/icons` has **`0` runtime Foundation dependencies** (`tokens`/`theme`/`core`), so Foundation releases NEVER trigger `icons` cascade bumps (`Scenarios 1, 2, 8, 9`).

---

## 2. Authoritative `10`-Scenario Release Matrix *(Identical to `EVRA-ADR-011` `v1.5.0` & `EVRA-DOC-091` `v1.1.0`)*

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

## 3. Isolated `changeset version` Verification Fixture Protocol (`TEST_PENDING`, Phase 05–07)
* Implemented ONLY after Phase 05–07 initializes real workspace manifests (`0` `.changeset/` files created in Phase 02.5.6).
* Fixture runner creates an isolated temp directory (`mktemp -d`), copies the `7`-package dependency topology + `.changeset/config.json` (`fixed`, Web `linked`, `"updateInternalDependencies": "minor"`), resets `package.json` versions to each scenario's starting vector (`0.1.0+` / `1.0.0+`), drops synthetic `.changeset/*.md` fixtures matching Scenarios `1`–`10`, invokes real `pnpm changeset version`, and asserts output `version` fields and `"^"` dependency ranges deterministically (`DTR-014`).
