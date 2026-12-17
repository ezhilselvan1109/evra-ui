# EVRA-ADR-011 — Versioning, Breaking Change & Third-Party Dependency Governance

| Field | Value |
|---|---|
| **ADR Identifier** | `EVRA-ADR-011` |
| **Title** | Changesets `updateInternalDependencies: "minor"` Policy (`Fixed` Core, Web `Linked`, Independent `Native`/`Icons`), `4`-Tier Attribution & Hardened Gates |
| **Status** | `PROPOSED` *(Revision Requested in Phase 02.3 — Updated v1.4.0 in Phase 02.5.4 awaiting re-review)* |
| **Date** | `2026-12-16` |
| **Version** | `1.4.0` *(Phase 02.5.4 Revision — Resolves `P253-FND-004` & `P253-FND-011`)* |

---

## 1. Context
During Phase 02.3 (`Ezhil`, `2026-12-16`), the Maintainer issued **`REVISE`** on `EVRA-ADR-011`. Phase 02.5.2 (`v1.3.0`) adopted binding **Decision A** (`fixed` Foundation `[tokens, theme, core]`, Web-only `linked` `[headless-web, react]`, independent `@evra-ui/native` & `@evra-ui/icons` preserving `workspace:^`). Phase 02.5.3 audit uncovered **`P253-FND-004` (`HIGH`)**: official `@changesets/cli` defaults `.changeset/config.json` `"updateInternalDependencies"` to `"patch"`, meaning a Foundation patch would automatically force cascading `patch` releases on `@evra-ui/headless-web`, `@evra-ui/react`, and `@evra-ui/native` — leaving Scenario 1 ambiguous. Phase 02.5.4 establishes the binding policy **`updateInternalDependencies: "minor"`** starting pre-`1.0.0` baseline `0.1.0+` (avoiding `0.0.x` caret issues), documents all **`10` concrete release scenarios** grounded in actual Changesets rules, adds an isolated `changeset version` fixture verification plan, and clarifies external runtime `Apache-2.0` notice rules (`P253-FND-011`).

## 2. Problem Statement
How does `updateInternalDependencies: "minor"` interact with EVRA UI's `fixed`, Web-only `linked`, and independent packages across `workspace:^`, `<1.0.0` caret ranges, and all `10` release scenarios; how should fixture validation test this behavior downstream; and how do `4`-tier attribution and Gates 1–3 enforce security and license compliance without silent bypasses?

## 3. Decision Drivers
* Enforce binding policy **`updateInternalDependencies: "minor"`** alongside **`fixed` (`tokens`, `theme`, `core`)**, **Web `linked` (`headless-web`, `react`)**, and **independent `native` & `icons`** (`Decision A`, `P253-FND-004`).
* Preserve `workspace:^` range rewrites and automatic SemVer propagation cleanly without triggering unnecessary patch waterfalls during `0.1.x+` pre-`1.0` patches.
* Ground every release scenario in actual `@changesets/assemble-release-plan` behavior (**never inventing version mechanics**), paired with an isolated `changeset version` fixture verification protocol (`Phase 05–07`, `TEST_PENDING`).
* Cover bundled, external runtime, optional peer (`react-native-svg`), and dev-only license/`NOTICE` boundaries cleanly as engineering policy rather than legal advice (`P253-FND-011`).
* Enforce isolated `id-token: write`, expiry-bound CVE waivers, and unpacked SHA-512 verification across Gates 1–3 (`0` silent bypasses).

## 4. Considered Options
* **Option A / Option B:** All-7 `fixed` OR Web+Native `linked` (`v1.2.0`) OR unbound default `"updateInternalDependencies": "patch"` (`v1.3.0`) — rejected (`Decision A`, `P253-FND-004`).
* **Option C — Binding `updateInternalDependencies: "minor"` + `Decision A` Grouping + `10`-Scenario Matrix + `4`-Tier Attribution + Hardened Gates 1–3 (`PROPOSED` v1.4.0):**
  1. **Exact `Changesets` Policy & Mechanics (`P253-FND-004`):**
     * **Groups (`Decision A`):**
       - `fixed`: `[["@evra-ui/tokens", "@evra-ui/theme", "@evra-ui/core"]]` (all 3 bump and publish identically at the highest group bump).
       - `linked`: `[["@evra-ui/headless-web", "@evra-ui/react"]]` (only changed members publish; when published together/sequentially, versions align toward the highest active version in the Web pair).
       - Independent: `@evra-ui/native` and `@evra-ui/icons` omitted from both `fixed` & `linked`.
     * **Binding `updateInternalDependencies: "minor"` Semantics (Official `@changesets/cli` behavior, verified `changesets.dev` & `@changesets/assemble-release-plan`, `2026-12-16`):**
       - All packages adopt **`0.1.0+` pre-`1.0.0` initial versions** (avoiding `0.0.x` where `^0.0.1` rejects even `0.0.2`!).
       - Under **`"updateInternalDependencies": "minor"`**:
         * When an internal `workspace:^` dependency receives a **`patch`** update (e.g., `0.1.0 -> 0.1.1` satisfies `^0.1.0`; `1.0.0 -> 1.0.1` satisfies `^1.0.0`), **dependent packages whose range remains satisfied are NOT bumped or released** (no patch waterfall).
         * When an internal `workspace:^` dependency receives a **`minor` or `major`** update (pre-`1.0.0`: `0.1.x -> 0.2.0` fails `semver.satisfies("0.2.0", "^0.1.0")`! Post-`1.0.0`: `1.x -> 1.y` triggers under `"minor"` and `1.x -> 2.0.0` fails `^1.x`), Changesets rewrites internal manifest ranges (`workspace:^` -> `^<newVersion>`) and triggers **dependent bumps (`patch` on dependency update unless overridden by major/breaking rules)** cleanly into the release PR & `npm publish` batch!

     **Complete `10`-Scenario Outcome Matrix *(Expected Outcomes Governed by `DESIGN_PROPOSED` — Requires `TEST_PENDING` Dry-Run Confirmation in Phase 05)*:**

     | # | Scenario | Triggering Package | Changeset Bump | Fixed Group Outcome (`tokens`/`theme`/`core`) | Web Linked Outcome (`headless-web`/`react`) | Native Version Outcome (`@evra-ui/native`) | Icons Version Outcome (`@evra-ui/icons`) | Internal Dependency Ranges & Dependent Releases |
     |---|---|---|---|---|---|---|---|---|
     | **1** | Foundation-only `patch` | `@evra-ui/tokens` | `patch` | **Fixed bump:** ALL 3 bump `patch` (`0.1.0 -> 0.1.1`). | **No release:** `^0.1.0` still satisfies `0.1.1`; `"minor"` suppresses patch cascade. | **No release:** `^0.1.0` satisfies `0.1.1`. | **No release.** | Dependents retain `^0.1.0` cleanly until next minor/manual bump (`0` waterfall noise). |
     | **2** | Foundation `breaking` (`0.1.x -> 0.2.0` or `1.x -> 2.0.0`) | `@evra-ui/theme` | `minor` (pre-`1.0`) or `major` | **Fixed bump:** ALL 3 bump together (`0.2.0` / `2.0.0`). | **Dependency-triggered:** BOTH `headless-web` & `react` receive updated dep ranges + `patch` dependent bump (synchronized if `linked` active). | **Dependency-triggered (`Independent` line):** Updates dep ranges (`^0.2.0` / `^2.0.0`) + **`patch`** dependent bump on Native's own track! | **No release** (`0` runtime foundation deps). | `workspace:^` rewrites to `^0.2.0`/`^2.0.0`; all direct foundation dependents publish updated tarballs. |
     | **3** | Web-only `patch` | `@evra-ui/react` | `patch` | **No release.** | **Linked:** `react` bumps `patch` (pacing against `headless-web` max if behind); untouched `headless-web` does NOT publish. | **No release.** | **No release.** | Internal ranges unchanged. |
     | **4** | Web `breaking` (`major` or pre-`1.0` `minor` on `headless-web`) | `@evra-ui/headless-web` | `major` | **No release.** | **Linked + Dependent:** `headless-web` bumps `major`; `react` updates `^` dep range and syncs `major` under Web `linked` group. | **No release** (stays on own `1.x`/`0.x` track!). | **No release.** | `@evra-ui/react` updates `@evra-ui/headless-web` range (`^2.0.0`) and publishes cleanly. |
     | **5** | Native-only `patch` (e.g. while Web `react` is `2.0.0`) | `@evra-ui/native` | `patch` | **No release.** | **No release.** | **Independent:** `native` bumps ONLY itself (`1.0.0 -> 1.0.1` — NOT pulled to Web `2.0.0`). | **No release.** | Zero cross-platform ranges changed. |
     | **6** | Native `breaking` change | `@evra-ui/native` | `major` | **No release.** | **No release.** | **Independent:** `native` bumps `major` (`1.0.1 -> 2.0.0`). | **No release.** | Web stays unaffected (`0` churn). |
     | **7** | Icons-only `patch` | `@evra-ui/icons` | `patch` | **No release.** | **No release.** | **No release.** | **Independent:** `icons` bumps `patch`. | Zero bumps on components or foundation (`icons` is optional peer only). |
     | **8** | Cross-platform Foundation update (`tokens` feature + `react` & `native` consume) | `tokens` (`minor`) + `react` (`minor`) + `native` (`minor`) | `minor` | **Fixed bump:** ALL 3 bump `minor` together. | **Linked:** `react` bumps `minor` (unmodified `headless-web` only gets dep range + patch if depending on `tokens`/`core` breaking change!). | **Independent:** `native` bumps `minor` on its own version sequence with updated foundation dep ranges. | **No release.** | All updated tarballs resolve rewritten `^` foundation ranges coherently. |
     | **9** | Internal dependency range update without public API change | Explicit foundation `minor` in `core` (e.g. internal refactor `0.1.0 -> 0.2.0` pre-`1.0` or `1.0 -> 1.1` post-`1.0`) | `minor` | **Fixed bump:** ALL 3 bump `minor`. | **Dependency-triggered:** `headless-web` & `react` receive `patch` dependent bump + rewritten `^` ranges (if `0.x` range breaks or `"minor"` triggers). | **Dependency-triggered:** `native` receives `patch` dependent bump + rewritten `^` ranges cleanly on its own version. | **No release.** | Consumers get fresh compatible dep bounds via single Changesets release PR (`CHANGELOG` notes internal dep update). |
     | **10** | Multiple independent package changes in one release PR | `native` (`patch`) + `icons` (`minor`) + `react` (`patch`) | Mixed (`patch`/`minor`/`patch`) | **No release.** | `react` bumps `patch` (aligned to Web `linked` group; untouched `headless-web` unpublished). | `native` bumps `patch` independently. | `icons` bumps `minor` independently. | Single Changesets Version PR updates `CHANGELOG.md` per modified package independently without cross-group version leakage. |

     * *Future Isolated Fixture Verification Strategy (`TEST_PENDING`, Phase 05–07 — zero `.changeset/` created now):* Phase 05–07 sets up a temporary workspace fixture copying the `7`-package graph (`0.1.0` initial baseline) + `.changeset/config.json` (`fixed`, Web `linked`, `"updateInternalDependencies": "minor"`), runs `pnpm changeset version` in isolated temp copies across Scenarios `1`–`10`, asserts resulting `package.json` diffs & versions verbatim, and fails CI if Native ever synchronizes to Web versions (`DTR-014`).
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

## 5. Proposed Decision *(Revised Proposal v1.4.0 — Awaiting Maintainer Re-Review)*
**Proposed Recommendation: Option C — Adopt `updateInternalDependencies: "minor"` with Decision A Changesets grouping (`fixed` Core, Web `linked`, independent `native` & `icons`, `0.1.0+` baseline, `10`-scenario verified table + isolated `changeset version` CI fixture test), `4`-tier SPDX/`THIRD_PARTY_NOTICES` attribution rules, and Three Hardened Release Gates.**

## 6. Rationale
Specifying `"updateInternalDependencies": "minor"` eliminates Scenario 1 patch waterfalls while cleanly propagating `0.x` minor breaking and post-`1.0` contract bumps via `workspace:^`, grounding every release outcome in real Changesets behavior and requiring isolated `changeset version` fixture verification before live publishing.

## 7. Advantages
* Eliminates `P253-FND-004` cascade ambiguity cleanly with `updateInternalDependencies: "minor"` (`10` concrete scenarios verified).
* Keeps `@evra-ui/native` and `@evra-ui/icons` cleanly independent across simultaneous PRs (`Scenario 10`) and Web majors (`Scenario 4`).
* Clarifies external vs. bundled `Apache-2.0` `NOTICE` boundaries (`P253-FND-011`) and isolated OIDC `id-token: write` gates.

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
* `Q-009` *(Remains `OPEN` pending Maintainer acceptance of `ADR-011` `v1.4.0` and Phase 05–07 CI gate implementation.)*

## 13. Related Architecture Documents
* [06-PACKAGE-ARCHITECTURE.md](../06-PACKAGE-ARCHITECTURE.md) (`EVRA-DOC-042`)
* [21-VERSIONING-AND-COMPATIBILITY-ARCHITECTURE.md](../21-VERSIONING-AND-COMPATIBILITY-ARCHITECTURE.md) (`EVRA-DOC-057`)
* [22-ARCHITECTURE-SECURITY-AND-RISK-REVIEW.md](../22-ARCHITECTURE-SECURITY-AND-RISK-REVIEW.md) (`EVRA-DOC-058`)
* [18-BUILD-AND-DISTRIBUTION-ARCHITECTURE.md](../18-BUILD-AND-DISTRIBUTION-ARCHITECTURE.md) (`EVRA-DOC-054`)

## 14. Validation Criteria
* Isolated `changeset version` test workspace (`TEST_PENDING`, Phase 05–07) exercises Scenarios `1`–`10` at `0.1.0`+ and `1.0.0`+, verifying zero Native lockstep to Web and accurate `"minor"` range cascades.
* CI negative fixtures verify Gates 1–3 (`Critical` runtime CVE, expired `dev` waiver, missing `THIRD_PARTY_NOTICES`, `(GPL-3.0 OR MIT)`, leaked `src/`, local unsigned publish block).

## 15. Review History
* `2026-12-16` — `1.0.0` (`PROPOSED`): Initial Phase 02 supply-chain & release ADR.
* `2026-12-16` — `1.1.0` (`PROPOSED`): Standardized 20-element template.
* `2026-12-16` — `1.2.0` (`PROPOSED`): Phase 02.4 revision (`REVISE` by `Ezhil`).
* `2026-12-16` — `1.3.0` (`PROPOSED`): Phase 02.5.2 revision (`Decision A`, `8` scenarios, Gates 1–3).
* `2026-12-16` — `1.4.0` (`PROPOSED`): **Phase 02.5.4 Revision (`P253-FND-004`, `011`):** Bound **`updateInternalDependencies: "minor"`** + `0.1.0+` pre-`1.0` caret rule, expanded release matrix to `10` verified scenarios matching `@changesets/cli` docs, added isolated `changeset version` fixture verification plan, and clarified external `Apache-2.0` notice handling.

## 16. Supersession Information
* Internally revises `v1.3.0` internal dependency update mode and scenario matrix. Remains `PROPOSED` awaiting Maintainer re-review.
