# Versioning and Compatibility Architecture

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-057` |
| **Title** | Versioning and Compatibility Architecture |
| **Version** | `1.6.0` |
| **Status** | `APPROVED` |
| **Owner** | Release & Compatibility Architect |
| **Reviewer** | Maintainer (`Ezhil` — Approved `2026-12-17`) |
| **Created Date** | `2026-12-16` |
| **Updated Date** | `2026-12-17` |
| **Purpose** | Define Decision A `Changesets` grouping (`Fixed` Foundation, `Linked` Web, `Independent` Native & Icons), **`"updateInternalDependencies": "minor"`** (`0.1.0+`), transitive SPDX/`THIRD_PARTY_NOTICES` rules, hardened Gates 1–3 (`ADR-011` `ACCEPTED` `v1.5.0`), and granular per-cell compatibility governance including unified `@evra-ui/icons` (`Verified: NONE` vs. `Targeted` vs. `Unverified`, `ADR-002` `ACCEPTED` `v1.4.1`). |
| **Scope** | Release governance and platform compatibility baselines across the accepted 7 `@evra-ui/*` packages (`ADR-001`, `ADR-002` `v1.4.1`, & `ADR-011` `v1.5.0` `ACCEPTED`; CI gates pending execution). |
| **Related Documents** | [13-RELEASE-AND-COMPATIBILITY-REQUIREMENTS.md](../01-requirements/13-RELEASE-AND-COMPATIBILITY-REQUIREMENTS.md), [09-PLATFORM-AND-COMPATIBILITY-REQUIREMENTS.md](../01-requirements/09-PLATFORM-AND-COMPATIBILITY-REQUIREMENTS.md), [18-BUILD-AND-DISTRIBUTION-ARCHITECTURE.md](./18-BUILD-AND-DISTRIBUTION-ARCHITECTURE.md), [22-ARCHITECTURE-SECURITY-AND-RISK-REVIEW.md](./22-ARCHITECTURE-SECURITY-AND-RISK-REVIEW.md), [ADR-002](./adr/ADR-002-runtime-compatibility-floors-and-peer-dependencies.md), [ADR-011](./adr/ADR-011-versioning-compatibility-and-supply-chain-governance.md) |
| **Related Requirements** | `FR-005`, `FR-046`–`047`, `NFR-011`–`014`, `NFR-029`–`030`, `PLR-001`–`002`, `PLR-008`–`009`, `PLR-012`, `PLR-015`, `PLR-018`, `DXR-013`, `DTR-007`, `DTR-014`, `RCR-001`–`RCR-010` |

---

## 1. Semantic Versioning & Scoped `Changesets` Strategy (`ADR-011` `ACCEPTED` `v1.5.0`)

* **Strict `SemVer` (`RCR-001`, `NFR-029`):** Pre-`1.0.0` releases mark experimental evolution explicitly; post-`1.0.0` releases protect public exports within `MAJOR` lines (`RCR-002`).
* **Scoped `Changesets` Grouping (`Decision A`, Replacing `v1.2.0` Web+Native `linked` Error):**
  1. **Foundation Fixed Group (`fixed`: `[["@evra-ui/tokens", "@evra-ui/theme", "@evra-ui/core"]]`):** All three always publish together at the exact same highest calculated version (`0` internal token/theme/contract skew).
  2. **Web-Linked Group (`linked`: `[["@evra-ui/headless-web", "@evra-ui/react"]]`):** Untouched member does not publish solely because its sibling changed; **however, whenever both members enter the same release plan (including via a broken internal dependency range evaluated by `determineDependents`), `linked` unifies their releasing versions cleanly at the highest group version** (`@evra-ui/native` is explicitly **excluded**).
  3. **Independent Native & Icons (`@evra-ui/native`, `@evra-ui/icons` — omitted from `fixed` & `linked`):** Both release on completely independent SemVer tracks (`@evra-ui/react` reaching `2.0.0` never pulls `@evra-ui/native` from `1.0.x` to `2.0.0`; `@evra-ui/icons` holds `0` Foundation runtime dependencies per `P255-FND-010`). Dependency propagation uses binding **`"updateInternalDependencies": "minor"`** with `workspace:^` and an initial **`0.1.0+`** release floor so routine Foundation `patch` updates (`0.1.0 -> 0.1.1`) do NOT unnecessarily republish UI packages, while range-breaking Foundation `0.y.z` `minor` or `major` updates bump dependent consumers automatically (authoritative unified `10`-scenario matrix & `changeset version` fixture protocol in [EVRA-ADR-011](./adr/ADR-011-versioning-compatibility-and-supply-chain-governance.md), [EVRA-DOC-091](./phase-02-5-4/55-PHASE-02-5-4-CHANGESETS-AND-RELEASE-MATRIX.md), and [EVRA-DOC-102](./phase-02-5-6/66-PHASE-02-5-6-CHANGESETS-AUTHORITATIVE-MATRIX.md)).
* **Affected vs. Unaffected Package Rule:** Only directly changed packages, their coupled `fixed` foundation siblings, or dependents crossing `workspace:^` range thresholds publish new tarballs and `CHANGELOG` notes (`0` empty version churn on unaffected packages).

---

## 2. Deprecation & Hardened Supply-Chain / Security Gates (`ADR-011` `ACCEPTED` `v1.5.0`)

1. **Breaking Changes & Deprecations (`RCR-003`–`006`):** Breaking updates require major bump governance, migration notes (`RCR-005`), and structured `CHANGELOG` entries (`RCR-006`). Legacy `@deprecated` transition windows (`RCR-004`) and post-`1.0` support policies (`RCR-010`) remain **`PROPOSED`**.
2. **Transitive License, `4`-Tier Attribution & Ambiguous Metadata Enforcement (`Q-009`, `NFR-014`, `P251-COR-010`):**
   * Audits the **entire resolved transitive dependency graph** against `{MIT, ISC, BSD-2-Clause, BSD-3-Clause, Apache-2.0, 0BSD}`.
   * Distinguishes: (i) **bundled/inlined third-party code** (requiring `THIRD_PARTY_NOTICES` packed inside EVRA npm tarballs), (ii) externalized runtime `dependencies` (notice in `dependencies` where compatible with `MIT`; no bundled `Apache-2.0` code inside EVRA files without `Apache-2.0` `NOTICE` compliance), (iii) **optional/external consumer `peerDependencies`** (`react-native-svg >=15.0.0` in `@evra-ui/icons`, installed by consumers rather than packed in EVRA tarballs), and (iv) **`devDependencies`** (never bundled into `dist/`).
   * **Missing, Malformed, or Disjunctive Metadata** (`UNLICENSED`, `UNKNOWN`, `(GPL-3.0 OR MIT)`, `"SEE LICENSE IN ..."`) **BLOCKS release** unless a logged, time-stamped Maintainer selection record resolves an allowlisted branch. *(Checks enforce engineering policy rather than legal counsel.)*
3. **Three Separated Hardened Pre-Publish CI Gates (`RCR-009`, `DTR-014`, `P251-COR-011`):**
   * **Gate 1 — Vulnerability Scanning Gate:** `pnpm audit` over `--frozen-lockfile`; blocks unresolved `Critical`/`High` runtime CVEs; build-only `devDependencies` advisories require triage, and temporary waivers require CVE ID + Maintainer (`Ezhil`) sign-off + mandatory **expiry date** (zero silent bypasses).
   * **Gate 2 — Package Integrity & Tarball Verification Gate:** Checks `--frozen-lockfile`, `.tgz` contents (`dist/`, `package.json`, `README.md`, `MIT LICENSE`, conditional `THIRD_PARTY_NOTICES`), zero `src/`/`__tests__/`, `attw` (`SMK-02`), and **SHA-512 artifact digest** prior to publish.
   * **Gate 3 — OIDC Provenance & Signing Gate:** Trusted GitHub Actions release job (`id-token: write` **strictly isolated from PR CI workflows**) running `npm publish --provenance` bound to Maintainer-approved release tag & SHA across both `latest` and canary `--tag next` tags (blocks local unsigned publishes).

---

## 3. Granular Three-Tier Compatibility Governance (`ADR-002` `ACCEPTED` `v1.4.1`, `Q-001`, `Q-011`, `Q-012`)

EVRA UI strictly separates **Verified Support (`NONE`)** from **Bounded Targeted Engineering Cells** and **Unverified Runtimes** — promotion occurs **per matrix cell only** (zero package-wide extrapolation):

| Tier | Current Entries (`Phase 02.8`) | Governance Meaning |
|---|---|---|
| **1. Officially Supported (`Verified` in CI)** | **`NONE` (`0` compatibility cells)** | Earned **strictly per cell** (`framework` + `react` + `engine/bundler` + `SHA`) after passing all `4` promotion gates (`SMK-01`–`11` + Gate 3 `Chromium`/`Firefox`/`WebKit` Web or RN checks + `RCR-008` CHANGELOG record). |
| **2. Targeted Candidate Cells (`TEST_PENDING` Until Per-Cell Smoke Passes)** | **Tooling:** `Node >=20.11.0` LTS (`20`/`22`), `TS 5.x` (`skipLibCheck: false`)<br>**Core (`@evra-ui/core`):** `react: "^18.2.0 \|\| ^19.0.0"` (`pnpm` isolated monorepo peers)<br>**Web (`headless-web`, `react`):** `react`/`react-dom: "^18.2.0 \|\| ^19.0.0"`; split cells for **`Next.js 14` (`React 18`)**, **`Next.js 15` (`React 18` Pages / `19` App)**, plus **`Chromium`/`Firefox`/`WebKit`** (`nextjs.org/docs`, `2026-12-16`)<br>**Icons (`@evra-ui/icons` — single manifest):** `react: "^18.2.0 \|\| ^19.0.0"` + **optional** `react-native-svg >=15.0.0` (zero hard `react-native` peer); Web entry follows Web cells (`18`/`19`) while `./native` targets RN cells (`^18.2.0` + `RN 0.74–0.77`)<br>**Native (`native`):** **`react: "^18.2.0"` + bounded `react-native: ">=0.74.0 <0.78.0"`**; split cells for **bare RN `0.74–0.77` CLI** vs. **Expo SDK `51` (`RN 0.74`)** & **Expo SDK `52` (`RN 0.76`, Metro `packageExports: false` default, `docs.expo.dev` & `reactnative.dev`, `2026-12-16`)** | Architectural targets designed into peer bounds and Phase 05–06 smoke harnesses (`ADR-002` & `ADR-009` design **`ACCEPTED`**, runtime verification **`TEST_PENDING`**). |
| **3. Unverified / Explicitly Excluded** | *`UNVERIFIED`:* **`Strict-ESM Edge Runtimes` (`Decision B`, `SMK-12`)**, Expo `53+` / `RN 0.78+`–`0.79+` (`React 19` & `packageExports: true`), Next.js `16+`, Vite `6+`, Yarn PnP.<br>*Excluded Legacy:* `React <=17.x`, `RN <=0.73`, EOL `Node <=18.x`. | Excluded from support claims until dedicated CI cell suites pass (legacy exclusions permanent for `1.x`). |
