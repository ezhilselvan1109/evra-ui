# EVRA-ADR-011 — Versioning, Breaking Change & Third-Party Dependency Governance

| Field | Value |
|---|---|
| **ADR Identifier** | `EVRA-ADR-011` |
| **Title** | Changesets Grouping (`Fixed` Foundation, `Linked` Web, `Independent` Native & Icons), Transitive License/`NOTICE` Attribution & Three Hardened Security Gates |
| **Status** | `PROPOSED` *(Revision Requested in Phase 02.3 — Updated v1.3.0 in Phase 02.5.2 awaiting re-review)* |
| **Date** | `2026-12-16` |
| **Version** | `1.3.0` *(Phase 02.5.2 Revision — Decision A & `P251-COR-009`, `P251-COR-010`, `P251-COR-011`)* |

---

## 1. Context
EVRA UI ships under the `MIT` License (`LICENSE`, `ASM-003`), restricts runtime third-party dependencies (`NFR-014`, `Q-009`), and enforces strict SemVer governance (`RCR-001`–`010`). During Phase 02.3 (`Ezhil`, `2026-12-16`), the Maintainer issued **`REVISE`** on `EVRA-ADR-011`. Phase 02.4 (`v1.2.0`) attempted to use `Changesets` `linked` across `@evra-ui/headless-web`, `@evra-ui/react`, and `@evra-ui/native` while expecting Native to release independently from Web. Independent Phase 02.5.1 verification (`P251-FND-009`, `github.com/changesets/changesets` docs) proved that `linked` ties Web and Native version tracks together whenever both publish or after Web advances major versions. Consequently, the Maintainer issued **binding Decision A** for Phase 02.5.2: **keep `@evra-ui/native` and `@evra-ui/icons` strictly independent** (outside both `fixed` and `linked`), place `[@evra-ui/tokens, @evra-ui/theme, @evra-ui/core]` in the **`fixed` Foundation group**, and place `[@evra-ui/headless-web, @evra-ui/react]` in a **Web-only `linked` group** (with `workspace:^` + `Changesets` `updateInternalDependencies` handling dependency cascades cleanly), alongside hardened `NOTICE`/peer scope (`D2`) and Gate 1–3 permissions/waivers (`D3`).

## 2. Problem Statement
How should EVRA UI's `Changesets` configuration align exact `fixed`, Web-only `linked`, and truly independent versioning with `workspace:^` dependency propagation across all `8` concrete release scenarios; how do bundled vs. external vs. optional-peer dependencies govern `THIRD_PARTY_NOTICES` and SPDX checks; and how do Gates 1–3 enforce CVE triage, tarball integrity, and least-privilege OIDC `--provenance` without bypasses?

## 3. Decision Drivers
* Implement Maintainer **Decision A** faithfully (`Fixed` foundation, `Web-linked` `[headless-web, react]`, `Independent` `native`, `Independent` `icons`) without confusing `linked` pacing semantics with full independence (`P251-COR-009`).
* Preserve automatic `workspace:^` dependency range propagation (`Changesets` `updateInternalDependencies` + `< 1.0.0` caret SemVer handling) even for independently versioned `@evra-ui/native`.
* Distinguish bundled third-party assets (`THIRD_PARTY_NOTICES` inside EVRA tarballs), external consumer runtime `dependencies`, optional consumer peers (`react-native-svg`), and `devDependencies` (`P251-COR-010`).
* Enforce strict audit trails, waiver expiry, tarball checksums, and isolated GitHub Actions `id-token: write` provenance permissions across Gates 1–3 with zero silent bypasses (`P251-COR-011`).

## 4. Considered Options
* **Option A — All-7 `fixed` Lockstep:** Causes cross-platform & icon phantom version bumps; rejected.
* **Option B — `linked` Group Including `@evra-ui/headless-web`, `@evra-ui/react`, and `@evra-ui/native` (Phase 02.4 Draft):** Defect under official Changesets semantics (`P251-FND-009`) — a Web `2.0.0` release forces `@evra-ui/native` straight to `2.0.0` on its next tiny Native fix!
* **Option C — Maintainer Decision A `Changesets` Groups + `4`-Tier Attribution Rules + Three Hardened Release Gates (`PROPOSED` v1.3.0 Revision):**
  1. **Exact `Changesets` Versioning Groups & `workspace:^` Interaction (`Decision A`, `P251-COR-009`):**
     * **Foundation Fixed Group (`fixed`: `[["@evra-ui/tokens", "@evra-ui/theme", "@evra-ui/core"]]`):** All three always publish together at the exact same highest calculated version (`0` internal schema/token/state skew).
     * **Web-Linked Group (`linked`: `[["@evra-ui/headless-web", "@evra-ui/react"]]`):** Untouched Web member stays unbumped when only one changes, **AND** per official Changesets `linked` rules, both synchronize version tracks toward the highest active Web version whenever published (aligning Web headless primitives cleanly with styled Web React components without touching Native).
     * **Native Independent (`@evra-ui/native` — omitted from `fixed` & `linked`):** Releases completely independently on its own SemVer sequence (`1.x` stays `1.x` even if `@evra-ui/react` reaches `2.0.0`). Independence of **version track** does **NOT** stop dependency updates: `Changesets` replaces `workspace:^` with explicit semver ranges at publish time and via `updateInternalDependencies` bumps dependent manifests/versions cleanly whenever `@evra-ui/tokens`, `theme`, or `core` publish a breaking or out-of-range foundation release (`0.y.z` minor counts as caret-breaking pre-`1.0.0`).
     * **Icons Independent (`@evra-ui/icons` — omitted from `fixed` & `linked`):** Releases on its own independent SemVer sequence with zero cross-library version noise.

     **All 8 Concrete Changesets Scenario Outcomes:**

     | # | Trigger Scenario | Resulting Bumps & Dependency Updates |
     |---|---|---|
     | **1** | Foundation-only `patch` (`tokens`) | `tokens`, `theme`, `core` ALL bump `patch` (`fixed`). `react`, `headless-web`, `native`, `icons` keep existing versions unless internal range policy triggers patch update; zero code/changelog noise on `icons`. |
     | **2** | Foundation `breaking` change (`theme` `minor` pre-`1.0` or `major` post-`1.0`) | `tokens`, `theme`, `core` bump identically to breaking version (`fixed`). `workspace:^` range breaks -> `Changesets` updates dependency bounds on `headless-web`, `react`, and `native` and issues automatic dependent updates/releases (`icons` unaffected unless icon size tokens broke). |
     | **3** | Web-only `patch` (`react` only) | `@evra-ui/react` bumps `patch` (aligning against `headless-web` max if behind under `linked`); `headless-web` (if untouched) is NOT published; `tokens`/`theme`/`core`/`native`/`icons` stay untouched. |
     | **4** | Web `breaking` change (`headless-web` `major` + `react` `minor` or solo) | `headless-web` bumps `major`, `react` bumps `major` (as dependent + Web `linked`); **`@evra-ui/native` remains untouched on its own version line**. |
     | **5** | Native-only `patch` (`native` only, even if `react` is at `2.0.0`) | ONLY `@evra-ui/native` bumps `patch` (`e.g., 1.0.0 -> 1.0.1`); `@evra-ui/react`, `headless-web`, `tokens`/`theme`/`core`, `icons` stay completely untouched! |
     | **6** | Native `breaking` change (`native` `major`) | ONLY `@evra-ui/native` bumps `major`; Web (`react`, `headless-web`), Foundation, and `icons` stay completely untouched! |
     | **7** | Icons-only `patch` (`icons` only) | ONLY `@evra-ui/icons` bumps `patch`; all `6` remaining packages stay untouched. |
     | **8** | Cross-platform dependency update (`tokens` adds semantic color + `react` & `native` consume it) | `tokens`, `theme`, `core` bump `minor` together (`fixed`); `react` updates its own minor (`linked` pacing with `headless-web` if both touched); `native` updates its own independent version + rewritten `@evra-ui/tokens`/`theme` semver ranges; `@evra-ui/icons` untouched. |

  2. **Transitive License, `4`-Tier Attribution (`THIRD_PARTY_NOTICES`) & Disjunctive Metadata Policy (`P251-COR-010`):**
     * **Permissive SPDX Allowlist:** `{MIT, ISC, BSD-2-Clause, BSD-3-Clause, Apache-2.0, 0BSD}`. `@evra-ui/tokens`, `theme`, `core` hold `0` third-party runtime `dependencies`.
     * **Dependency-Type Attribution Matrix:**
       - *Bundled / Inlined Third-Party Code in `dist/`:* MUST aggregate upstream copyright notices and Apache-2.0 `NOTICE` files into `THIRD_PARTY_NOTICES` inside the published package tarball (`Gate 2` blocker if absent).
       - *Externalized Transitive Runtime `dependencies`:* Full resolved transitive runtime closure MUST satisfy SPDX allowlist; `Apache-2.0`/`BSD` notice obligations documented/preserved per package distribution.
       - *Optional Peer Dependencies (`react-native-svg` in `@evra-ui/icons`, `react`, `react-dom`, `react-native`):* Consumer-installed in the host app lockfile rather than bundled in `@evra-ui/*` tarballs — documented as consumer graph dependencies and NOT packed inside `THIRD_PARTY_NOTICES` unless code is copied/inlined.
       - *Dev-Only Dependencies (`devDependencies`):* Excluded from published tarballs; audited to verify zero accidental bundling into `dist/` and clean workspace hygiene.
     * **Missing, Malformed, or Disjunctive License Metadata:** `UNLICENSED`, `UNKNOWN`, `"SEE LICENSE IN ..."` without verified text, copyleft (`GPL`, `AGPL`, `LGPL`, `SSPL`, `MPL`), or disjunctive `OR` containing any non-allowlisted option **BLOCKS release** unless a logged, time-stamped Maintainer exception record explicitly documents the selected allowlisted branch. *(Governance disclaimer: automated SPDX/`NOTICE` checks enforce engineering policy rather than substituting for formal legal counsel.)*
  3. **Three Hardened Release-Blocking Security Gates (`RCR-009`, `DTR-014`, `P251-COR-011`):**
     * **Gate 1 — Vulnerability Scanning Gate:** `pnpm audit` over `--frozen-lockfile` transitive graph. *Blocking:* Any unresolved `Critical`/`High` runtime CVE blocks release. *Dev-Tooling & Waivers:* Build-only `devDependencies` advisories that do not enter `dist/` or compromise CI trust require documented triage; ANY temporary waiver MUST record affected CVE ID, rationale, Maintainer explicit sign-off (`Ezhil`), and **mandatory expiry date** (expired waivers re-block CI automatically; zero silent bypass).
     * **Gate 2 — Package Integrity & Tarball Verification Gate:** Inspects `--frozen-lockfile`, `pnpm pack` `.tgz` allowlist (`dist/`, `package.json`, `README.md`, `MIT LICENSE`, conditional `THIRD_PARTY_NOTICES`), `0` leaked `src/`/`__tests__/` (`RCR-007`), `attw` clean (`SMK-02`), and recorded **SHA-512 tarball digest** before registry publish.
     * **Gate 3 — OIDC Provenance & Signing Gate:** Trusted GitHub Actions release workflow only; **`id-token: write` permission MUST be isolated strictly to the final protected release job** (never enabled on PR build/test jobs). Executes `npm publish --provenance` (`Sigstore` transparency log attestation) bound cleanly to Maintainer-approved release tag & exact commit SHA across both `latest` and prerelease `--tag next` publishes; manual developer-machine publishes without OIDC are blocked (`branch/npm trusted publisher protection`).

## 5. Proposed Decision *(Revised Proposal v1.3.0 — Awaiting Maintainer Re-Review)*
**Proposed Recommendation: Option C — Adopt Decision A `Changesets` grouping (`fixed` Foundation `[tokens, theme, core]`, `linked` Web `[headless-web, react]`, independent `native` & `icons` with `workspace:^` cascade), `4`-tier `THIRD_PARTY_NOTICES`/optional-peer/`dev` attribution policy, and Three Hardened Release Gates with waiver audit trails and isolated OIDC `id-token: write` provenance.**

## 6. Rationale
Decoupling `@evra-ui/native` and `@evra-ui/icons` from `fixed`/`linked` stops Web majors from dragging Native versions forward while keeping foundation schema compatibility synchronized via `workspace:^` and `updateInternalDependencies`; distinguishing bundled tarballs vs. optional consumer peers (`react-native-svg`) makes `THIRD_PARTY_NOTICES` accurate; and explicitly bounding waivers and OIDC permissions prevents silent CI bypasses.

## 7. Advantages
* Eliminates `linked` cross-platform Web/Native version coupling while preserving Web `headless-web`/`react` alignment (`Decision A`).
* Explicit `8`-scenario matrix leaves zero ambiguity in `.changeset/config.json` design (`D1`).
* Accurate attribution boundaries across bundled code, external transitive deps, `react-native-svg` optional peers, and `devDependencies` (`D2`).
* Enforces least-privilege OIDC `id-token: write`, expiry-bound CVE waivers, and SHA-512 unpacked tarball verification (`D3`).

## 8. Disadvantages
* Mixed `fixed` + Web `linked` + independent `native`/`icons` requires contributor clarity in `.changeset/` review (`DXR-013`).
* Phase 05–06 must implement custom tarball inspection (`THIRD_PARTY_NOTICES`, `attw`, SHA-512) and CVE waiver-expiry enforcement scripts in `tooling/`.

## 9. Consequences
* Phase 05–07 `.changeset/config.json` implements `fixed` (`tokens`, `theme`, `core`), `linked` (`headless-web`, `react`), and independent `native` & `icons` (zero config files authored in Phase 02.5.2).
* Phase 06–07 CI enforces Gates 1, 2, and 3 sequentially without skipping or silently waiving failures.

## 10. Alternatives Rejected
* **Option A (All-7 `fixed`):** Phantom bumps across Web, Native, and Icons.
* **Option B (`linked` Web+Native draft v1.2.0):** Breaks Native version independence under real Changesets rules (`P251-COR-009`).

## 11. Related Requirements
* **Directly Addressed:** `NFR-014`, `NFR-029`, `NFR-030`, `RCR-001`–`003`, `RCR-005`–`009`, `DTR-014`.
* **Supporting:** `FR-047`, `DXR-013`, `DTR-007`, `NFR-013`.
* **Related (`PROPOSED` Extensions):** `RCR-004`, `RCR-010`.

## 12. Related Open Questions
* `Q-009` (Third-party dependency & MIT/SPDX governance — remains `OPEN` pending Maintainer acceptance of `ADR-011` v1.3.0 and Phase 05–07 CI gate implementation).

## 13. Related Architecture Documents
* [21-VERSIONING-AND-COMPATIBILITY-ARCHITECTURE.md](../21-VERSIONING-AND-COMPATIBILITY-ARCHITECTURE.md) (`EVRA-DOC-057`)
* [22-ARCHITECTURE-SECURITY-AND-RISK-REVIEW.md](../22-ARCHITECTURE-SECURITY-AND-RISK-REVIEW.md) (`EVRA-DOC-058`)
* [18-BUILD-AND-DISTRIBUTION-ARCHITECTURE.md](../18-BUILD-AND-DISTRIBUTION-ARCHITECTURE.md) (`EVRA-DOC-054`)
* [44-PHASE-02-5-1-TECHNICAL-VALIDATION-MATRICES.md](../phase-02-5-1/44-PHASE-02-5-1-TECHNICAL-VALIDATION-MATRICES.md) (`EVRA-DOC-080`)

## 14. Validation Criteria
* Phase 05–07 Changesets dry-run fixtures (`changeset version`) verify all `8` scenarios (`D1`: specifically Scenario 4/5 proving Web `2.0.0` leaves `@evra-ui/native` at `1.0.x`).
* CI negative fixture tests confirm Gate 1 blocks runtime CVEs & expired waivers, Gate 2 blocks leaked `src/`, missing `LICENSE`/`THIRD_PARTY_NOTICES`, or unapproved disjunctive SPDX (`(GPL-3.0 OR MIT)`), and Gate 3 enforces OIDC `--provenance` strictly in protected release jobs.

## 15. Review History
* `2026-12-16` — `1.0.0` (`PROPOSED`): Initial Phase 02 supply-chain & release ADR.
* `2026-12-16` — `1.1.0` (`PROPOSED`): Standardized 20-element template.
* `2026-12-16` — `1.2.0` (`PROPOSED`): Phase 02.4 revision (`REVISE` by `Ezhil`): scoped versioning, transitive SPDX/NOTICE, separated 3 gates.
* `2026-12-16` — `1.3.0` (`PROPOSED`): **Phase 02.5.2 Revision (`Decision A` & `P251-COR-009`–`011`):** Separated `fixed` `[tokens, theme, core]`, `linked` `[headless-web, react]`, independent `@evra-ui/native`, independent `@evra-ui/icons` with `workspace:^` cascade + `8` explicit release scenarios; partitioned bundled `THIRD_PARTY_NOTICES` vs. external/optional peer (`react-native-svg`) vs. `devDeps`; added Gate 1 waiver expiry/authority rules, Gate 2 SHA-512/allowlist checks, and Gate 3 OIDC `id-token: write` isolation.

## 16. Supersession Information
* Internally revises `v1.2.0` Changesets grouping, `NOTICE` peer scope, and Gate 1–3 auditability rules. Remains `PROPOSED` awaiting Maintainer re-review.
