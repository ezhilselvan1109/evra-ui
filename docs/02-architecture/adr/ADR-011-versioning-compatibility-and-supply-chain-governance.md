# EVRA-ADR-011 — Versioning, Breaking Change & Third-Party Dependency Governance

| Field | Value |
|---|---|
| **ADR Identifier** | `EVRA-ADR-011` |
| **Title** | Changesets `updateInternalDependencies: "minor"` Policy (`Fixed` Core, Web `Linked`, Independent `Native`/`Icons`), `4`-Tier Attribution & Hardened Gates |
| **Status** | `ACCEPTED` *(Formal Maintainer Acceptance — `Ezhil`, `2026-12-17`, Phase 02.8; Downstream Changesets Fixture & CI Security Gates Retained)* |
| **Date** | `2026-12-17` |
| **Version** | `1.5.0` *(Phase 02.5.6 Revision — Resolves `P255-FND-001` Authoritative Scenario Alignment & `P255-FND-010`)* |

---

## 1. Context
During Phase 02.3 (`Ezhil`, `2026-12-16`), the Maintainer issued **`REVISE`** on `EVRA-ADR-011`. Phase 02.5.5 independent maintainer review (`REQUIRES_CORRECTIONS`) identified **`P255-FND-001` (`HIGH`)**: while binding policy **`updateInternalDependencies: "minor"`** + `0.1.0+` pre-`1.0` floor, `Decision A`, and 4-tier license/NOTICE rules are technically sound, the 10-scenario table in `ADR-011` (`v1.4.0`) diverged completely across Scenarios `2`–`10` from `EVRA-DOC-091` (`55-`), and both tables misstated Changesets `linked` group synchronization when an untouched `linked` package enters the same release plan as a broken-range dependent alongside its releasing `linked` sibling! Phase 02.5.6 unifies `EVRA-ADR-011` (`v1.5.0`), `EVRA-DOC-091` (`55-`), and `EVRA-DOC-102` (`66-`) on **one canonical, identical `10`-scenario matrix** aligned with actual `@changesets/assemble-release-plan` (`determineDependents` + `linked`) semantics, plus explicit `@evra-ui/icons` dependency-boundary clarification (`P255-FND-010`).

## 2. Problem Statement
How do `updateInternalDependencies: "minor"`, `fixed`, `linked`, `determineDependents`, and `workspace:^` interact across all `10` canonical release scenarios without conflicting matrices, what temporary isolated `changeset version` CI fixture suite validates them downstream, and how do `4`-tier attribution, zero runtime Foundation deps in `@evra-ui/icons`, and Gates 1–3 enforce security cleanly?

## 3. Decision Drivers
* Enforce binding policy **`updateInternalDependencies: "minor"`** alongside **`fixed` (`tokens`, `theme`, `core`)**, **Web `linked` (`headless-web`, `react`)**, and **independent `native` & `icons`** (`Decision A`, `P253-FND-004`).
* Preserve `workspace:^` range rewrites and automatic SemVer propagation cleanly without triggering unnecessary patch waterfalls during `0.1.x+` pre-`1.0` patches.
* Ground every release scenario in actual `@changesets/assemble-release-plan` behavior (**never inventing version mechanics**), paired with an isolated `changeset version` fixture verification protocol (`Phase 05–07`, `TEST_PENDING`).
* Cover bundled, external runtime, optional peer (`react-native-svg`), and dev-only license/`NOTICE` boundaries cleanly as engineering policy rather than legal advice (`P253-FND-011`).
* Enforce isolated `id-token: write`, expiry-bound CVE waivers, and unpacked SHA-512 verification across Gates 1–3 (`0` silent bypasses).

## 4. Considered Options
* **Option A / Option B:** All-7 `fixed` OR Web+Native `linked` (`v1.2.0`) OR unbound default `"updateInternalDependencies": "patch"` (`v1.3.0`) — rejected (`Decision A`, `P253-FND-004`).
* **Option C — Binding `updateInternalDependencies: "minor"` + `Decision A` Grouping + Authoritative Unified `10`-Scenario Matrix + `4`-Tier Attribution + Hardened Gates 1–3 (`PROPOSED` `v1.5.0`):**
  1. **Exact `Changesets` Policy & Semantics (`P255-FND-001`):**
     * **Groups (`Decision A`):**
       - `fixed`: `[["@evra-ui/tokens", "@evra-ui/theme", "@evra-ui/core"]]` (any bump to one bumps and publishes all three identically at the highest group bump).
       - `linked`: `[["@evra-ui/headless-web", "@evra-ui/react"]]` (untouched sibling does NOT publish solely because the other changed; **however, whenever both members enter the same release plan — including via a broken internal dependency range evaluated by `determineDependents` — `linked` unifies their releasing versions to the highest group version rather than leaving the dependent at an independent `patch`!** `@evra-ui/native` and `@evra-ui/icons` are excluded).
     * **Binding `updateInternalDependencies: "minor"` + `0.1.0+` Floor (Verified `changesets.dev` / `@changesets/assemble-release-plan`, `2026-12-17`):**
       - Starting versions `>=0.1.0` prevent `^0.0.z` strict SemVer rules from breaking every `patch` (`^0.0.1` rejects `0.0.2`).
       - `"minor"` specifies that internal dependency updates trigger automatically on `minor`/`major` dependency bumps (or whenever `semver.satisfies(nextVersion, range)` returns `false`, such as pre-1.0 `0.1.x -> 0.2.0` vs `^0.1.0`!), while suppressing unnecessary `determineDependents` `patch` cascades (`0.1.0 -> 0.1.1` vs `^0.1.0`, or `1.0.0 -> 1.0.1` vs `^1.0.0`). During publish, `pnpm` converts `workspace:^` into concrete `"^x.y.z"` bounds (`bundle: 0` untouched `@evra-ui/icons` runtime deps on Foundation per `P255-FND-010`).

     **Authoritative `10`-Scenario Release Matrix *(Identical Across `EVRA-ADR-011` `v1.5.0`, `EVRA-DOC-091` `v1.1.0`, & `EVRA-DOC-102` — All Outcomes Strictly `DESIGN_PROPOSED` / `TEST_PENDING` Until Fixture Runs Execute)*:**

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

     * *Future Isolated Fixture Verification Protocol (`TEST_PENDING`, Phase 05–07 — zero `.changeset/` created now):* Set up an isolated temporary package fixture copying the `7`-package graph (`0.1.0+` & `1.0.0+` test runs) + `.changeset/config.json` (`fixed`, Web `linked`, `"updateInternalDependencies": "minor"`, `"access": "public"`) into a clean temp dir (`mktemp -d`), seed synthetic `.changeset/*.md` fixtures matching **every single one of Scenarios `1`–`10`**, execute real `pnpm changeset version`, and assert output JSON versions & dependency ranges automatically (`DTR-014`; CI fails on any `linked`/Native drift). All scenarios remain **`TEST_PENDING`** until executed against real tooling.
  2. **Transitive License, `4`-Tier Attribution & Disjunctive Metadata (`P253-FND-011`):**
     * **SPDX Allowlist:** `{MIT, ISC, BSD-2-Clause, BSD-3-Clause, Apache-2.0, 0BSD}` (`tokens`/`theme`/`core` have `0` third-party runtime `dependencies`).
     * **`4`-Tier Attribution Boundaries:**
       1. *Bundled / Inlined Third-Party Code:* Must pack upstream copyright notices & Apache-2.0 `NOTICE` inside **`THIRD_PARTY_NOTICES`** within the npm `.tgz` (`Gate 2` release blocker if missing).
       2. *Externalized Transitive Runtime `dependencies`:* Full resolved transitive closure audited strictly against SPDX allowlist; if any higher package (`react`, `native`, `headless-web`, `icons`) later introduces an external `Apache-2.0` runtime dep, repository release checks record/verify upstream `NOTICE` metadata retention rather than silently omitting license notices (`P253-FND-011`).
       3. *Optional Consumer Peers (`react-native-svg`, `react`, `react-dom`, `react-native`):* Supplied in consumer app lockfiles rather than bundled in EVRA tarballs — documented as consumer obligations, excluded from bundled `THIRD_PARTY_NOTICES`.
       4. *Dev-Only Dependencies (`devDependencies`):* Verified not bundled into `dist/`; excluded from consumer tarballs.
     * **Missing / Disjunctive Metadata:** `UNLICENSED`, `UNKNOWN`, `"SEE LICENSE IN ..."`, copyleft (`GPL`/`AGPL`/`LGPL`/`SSPL`/`MPL`), or unapproved `OR` expressions **BLOCK** release unless logged Maintainer selection specifies an allowlisted branch. *(Checks implement engineering policy rather than legal counsel.)*
  3. **Three Hardened Release-Blocking Gates (`0` Silent Bypass):**
     * **Gate 1 — Vulnerability Scanning:** `pnpm audit` on `--frozen-lockfile` blocks unresolved `Critical`/`High` runtime CVEs; build-only `dev` waivers MUST record CVE ID, justification, Maintainer sign-off (`Ezhil`), and **mandatory expiry date**.
     * **Gate 2 — Package Integrity:** `--frozen-lockfile`, `.tgz` allowlist (`dist/`, `package.json`, `README.md`, `MIT LICENSE`, conditional `THIRD_PARTY_NOTICES`), `0` `src/`/`__tests__/`, `attw` clean (`SMK-02`), and verified **SHA-512 digest**.
     * **Gate 3 — OIDC Provenance & Signing:** Trusted GitHub Actions release job (`id-token: write` strictly isolated from PR CI workflows) running `npm publish --provenance` tied cleanly to protected release tag & commit SHA across production (`latest`) and prerelease (`--tag next`) publishes (`0` local unsigned publishes).

## 5. Accepted Decision *(Maintainer Approved — `Ezhil`, `2026-12-17`)*
**Accepted Decision: Option C — Adopt `updateInternalDependencies: "minor"` + `0.1.0+` floor + Decision A Changesets grouping (`fixed` Core, Web `linked`, independent `native` & `icons`), enforce one authoritative unified `10`-scenario matrix matching `linked` + `determineDependents` (`EVRA-DOC-091` & `EVRA-DOC-102`) + real `changeset version` fixture tests (`TEST_PENDING`, including `Scenario 3` trailing-sibling check `P257-FND-004`), preserve `0` runtime Foundation deps in `@evra-ui/icons` (`P255-FND-010`), `4`-tier SPDX/`THIRD_PARTY_NOTICES` attribution rules, and Three Hardened Release Gates.**

## 6. Rationale
Synchronizing `EVRA-ADR-011` and `EVRA-DOC-091` onto one exact `10`-scenario matrix and accurately accounting for `linked` group alignment when an untouched Web sibling enters a broken-dependency release eliminates `P255-FND-001`, while preserving `updateInternalDependencies: "minor"` and `4`-tier supply-chain boundaries.

## 7. Advantages
* Eliminates `P255-FND-001` scenario divergence between `ADR-011` and `EVRA-DOC-091` cleanly (`10` consistent scenarios).
* Accounts accurately for `linked` + `determineDependents` unification in Scenarios `4` and `8` alongside `Scenario 1` zero-churn patch behavior.
* Clarifies external vs. bundled `Apache-2.0` `NOTICE` boundaries, zero `@evra-ui/icons` runtime Foundation coupling (`P255-FND-010`), and isolated OIDC `id-token: write` gates.

## 8. Disadvantages
* Contributors must author Changesets carefully on pre-`1.0` `minor` foundation changes (`0.1.x -> 0.2.0`) knowing they cascade range rewrites across UI dependents.
* Custom `changeset version` dry-run fixture + Gate 1–3 scripts require Phase 05–06 `tooling/` implementation (`TEST_PENDING`).

## 9. Consequences
* Phase 05–07 `.changeset/config.json` adopts `fixed`, Web `linked`, and `"updateInternalDependencies": "minor"` starting `>=0.1.0` (`0` manifests created in Phase 02.5.4).
* Isolated `changeset version` fixture assertions join `DTR-014` CI verification prerequisites.

## 10. Alternatives Rejected
* **Option A / Option B / Unbound `"patch"` default (`v1.3.0`):** Causes spurious cross-platform or patch-cascade releases (`P253-FND-004`).

## 11. Related Requirements
* **Directly Addressed:** `NFR-014`, `NFR-029`, `NFR-030`, `RCR-001`–`003`, `RCR-005`–`009`, `DTR-014`.
* **Supporting:** `FR-047`, `DXR-013`, `DTR-007`, `NFR-013`.
* **Related (`PROPOSED`):** `RCR-004`, `RCR-010`.

## 12. Related Open Questions
* `Q-009` *(Design `ACCEPTED` in `ADR-011` `v1.5.0` on `2026-12-17`; Phase 05–07 Changesets fixture suite & Gate 1–3 CI enforcement remain pending.)*

## 13. Related Architecture Documents
* [06-PACKAGE-ARCHITECTURE.md](../06-PACKAGE-ARCHITECTURE.md) (`EVRA-DOC-042`)
* [21-VERSIONING-AND-COMPATIBILITY-ARCHITECTURE.md](../21-VERSIONING-AND-COMPATIBILITY-ARCHITECTURE.md) (`EVRA-DOC-057`)
* [22-ARCHITECTURE-SECURITY-AND-RISK-REVIEW.md](../22-ARCHITECTURE-SECURITY-AND-RISK-REVIEW.md) (`EVRA-DOC-058`)
* [18-BUILD-AND-DISTRIBUTION-ARCHITECTURE.md](../18-BUILD-AND-DISTRIBUTION-ARCHITECTURE.md) (`EVRA-DOC-054`)

## 14. Validation Criteria
* Isolated `changeset version` test workspace (`TEST_PENDING`, Phase 05–07) exercises all `10` unified scenarios (`1`–`10`) across both `0.1.0`+ and `1.0.0`+ baselines, verifying accurate `"minor"` cascades, `linked` group unification (`#4`, `#8`), untouched-sibling exclusion (`#3`, `#10`), and zero Native lockstep to Web.
* CI negative fixtures verify Gates 1–3 (`Critical` runtime CVE, expired `dev` waiver, missing `THIRD_PARTY_NOTICES`, `(GPL-3.0 OR MIT)`, leaked `src/`, local unsigned publish block).

## 15. Review History
* `2026-12-16` — `1.0.0` (`PROPOSED`): Initial Phase 02 supply-chain & release ADR.
* `2026-12-16` — `1.1.0` (`PROPOSED`): Standardized 20-element template.
* `2026-12-16` — `1.2.0` (`PROPOSED`): Phase 02.4 revision (`REVISE` by `Ezhil`).
* `2026-12-16` — `1.3.0` (`PROPOSED`): Phase 02.5.2 revision (`Decision A`, `8` scenarios, Gates 1–3).
* `2026-12-16` — `1.4.0` (`PROPOSED`): Phase 02.5.4 Revision (`P253-FND-004`, `011`): Bound `updateInternalDependencies: "minor"`, expanded to 10 scenarios, added fixture verification plan and external `Apache-2.0` rule.
* `2026-12-17` — `1.5.0` (`PROPOSED`): Phase 02.5.6 Revision (`P255-FND-001`, `010`): Unified `ADR-011` Sec. 4 & `EVRA-DOC-091` on one exact `10`-scenario matrix matching `linked` + `determineDependents`, documented `@evra-ui/icons` `0`-runtime Foundation dependency boundary, and kept fixture tests `TEST_PENDING`.
* `2026-12-17` — `1.5.0` (`ACCEPTED`): Explicitly **`ACCEPTED`** by Maintainer (`Ezhil`, Phase 02.8 ruling following Phase 02.5.7 review [EVRA-DOC-109](../phase-02-5-7/73-PHASE-02-5-7-ADR-011-MAINTAINER-REVIEW.md)); `0` blocking findings, `P257-FND-004` (`LOW`) + isolated `changeset version` fixture suite & Gate 1–3 negative CI tests retained.

## 16. Supersession Information
* Internally revises `v1.4.0` release scenario table consistency and `linked` unification details. Status: **`ACCEPTED`** (`2026-12-17` — `Ezhil`).
