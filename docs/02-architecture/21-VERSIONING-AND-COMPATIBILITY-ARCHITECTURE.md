# Versioning and Compatibility Architecture

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-057` |
| **Title** | Versioning and Compatibility Architecture |
| **Version** | `1.2.0` |
| **Status** | `IN_REVIEW` |
| **Owner** | Release & Compatibility Architect |
| **Reviewer** | Maintainer (Pending Review) |
| **Created Date** | `2026-12-16` |
| **Updated Date** | `2026-12-16` |
| **Purpose** | Define Scoped `Changesets` versioning, transitive SPDX/`NOTICE` rules, separated Vulnerability/Integrity/Provenance gates (`ADR-011` `PROPOSED` v1.2.0), and three-tier compatibility governance (`Verified` vs. `Targeted` vs. `Unverified`, `ADR-002` `PROPOSED` v1.2.0). |
| **Scope** | Release governance and platform compatibility baselines across the accepted 7 `@evra-ui/*` packages (`ADR-001` `ACCEPTED`; `ADR-002` & `ADR-011` `PROPOSED` v1.2.0). |
| **Related Documents** | [13-RELEASE-AND-COMPATIBILITY-REQUIREMENTS.md](../01-requirements/13-RELEASE-AND-COMPATIBILITY-REQUIREMENTS.md), [09-PLATFORM-AND-COMPATIBILITY-REQUIREMENTS.md](../01-requirements/09-PLATFORM-AND-COMPATIBILITY-REQUIREMENTS.md), [18-BUILD-AND-DISTRIBUTION-ARCHITECTURE.md](./18-BUILD-AND-DISTRIBUTION-ARCHITECTURE.md), [22-ARCHITECTURE-SECURITY-AND-RISK-REVIEW.md](./22-ARCHITECTURE-SECURITY-AND-RISK-REVIEW.md), [ADR-002](./adr/ADR-002-runtime-compatibility-floors-and-peer-dependencies.md), [ADR-011](./adr/ADR-011-versioning-compatibility-and-supply-chain-governance.md) |
| **Related Requirements** | `FR-005`, `FR-046`–`047`, `NFR-011`–`014`, `NFR-029`–`030`, `PLR-001`–`002`, `PLR-008`–`009`, `PLR-012`, `PLR-015`, `PLR-018`, `DXR-013`, `DTR-007`, `DTR-014`, `RCR-001`–`RCR-010` |

---

## 1. Semantic Versioning & Scoped `Changesets` Strategy (`ADR-011` `PROPOSED` v1.2.0)

* **Strict `SemVer` (`RCR-001`, `NFR-029`):** Pre-`1.0.0` releases mark experimental evolution explicitly; post-`1.0.0` releases protect public exports within `MAJOR` lines (`RCR-002`).
* **Scoped Hybrid `Changesets` Grouping (Replacing All-Package Lockstep):**
  1. **Fixed Shared Foundation (`fixed` pre-`1.0.0`):** `@evra-ui/tokens`, `@evra-ui/theme`, `@evra-ui/core` stay version-aligned to eliminate internal token/schema/contract skew.
  2. **Dependency-Linked Platform UI (`linked` / `workspace:^`):** `@evra-ui/headless-web`, `@evra-ui/react`, and `@evra-ui/native` release independently for platform-specific changes (e.g., an `@evra-ui/native` fix does **not** bump `@evra-ui/react`), cascading only when shared foundation contracts change.
  3. **Independent Package (`@evra-ui/icons`):** Releases independently so vector additions never trigger spurious bumps on UI or core libraries.
* **Affected vs. Unaffected Package Rule:** Only directly changed packages, their coupled `fixed` foundation siblings, or dependents crossing `peer`/`dependency` range thresholds publish new tarballs and `CHANGELOG` notes (`0` phantom releases on untouched packages).

---

## 2. Deprecation & Separated Release-Blocking Supply-Chain Gates (`ADR-011` `PROPOSED` v1.2.0)

1. **Breaking Changes & Deprecations (`RCR-003`–`006`):** Breaking updates require major bump governance, migration notes (`RCR-005`), and structured `CHANGELOG` entries (`RCR-006`). Legacy `@deprecated` transition windows (`RCR-004`) and post-`1.0` support policies (`RCR-010`) remain **`PROPOSED`**.
2. **Transitive License, `NOTICE` & Ambiguous Metadata Enforcement (`Q-009`, `NFR-014`):**
   * Audits the **entire resolved transitive dependency graph** (runtime dependencies and workspace tooling separately) against the permissive SPDX allowlist `{MIT, ISC, BSD-2-Clause, BSD-3-Clause, Apache-2.0, 0BSD}`.
   * Enforces **Apache-2.0 `NOTICE` and BSD copyright attribution preservation** inside published tarballs (`THIRD_PARTY_NOTICES` / `NOTICE`).
   * **Missing, Malformed, or Ambiguous License Metadata** (`UNLICENSED`, `UNKNOWN`, unresolved disjunctive `(GPL-3.0 OR MIT)`, `"SEE LICENSE IN ..."`) **BLOCKS release** until manually audited and explicitly resolved.
3. **Three Separated Pre-Publish CI Gates (`RCR-009`, `DTR-014`):**
   * **Vulnerability Scanning Gate:** `pnpm audit` over lockfile closures; blocks release on any unresolved `Critical`/`High` runtime CVE.
   * **Package Integrity Gate:** Verifies `--frozen-lockfile`, `pnpm pack` contents (`dist/`, `LICENSE`, required `NOTICE`, zero `src/`/`__tests__/`), `attw` exports (`DVG-002`), and SHA-512 artifact digest.
   * **Provenance & Signing Gate:** Trusted `GitHub Actions` OIDC `npm publish --provenance` tied to clean release tag & Maintainer sign-off (blocks manual/unsigned local publishes).

---

## 3. Three-Tier Compatibility Governance (`ADR-002` `PROPOSED` v1.2.0, `Q-001`, `Q-011`, `Q-012`)

EVRA UI strictly separates **Verified Support** from **Targeted Engineering Design** and **Unverified Versions**:

| Tier | Current Entries (`Phase 02.4`) | Governance Meaning |
|---|---|---|
| **1. Officially Supported (`Verified` in CI)** | **`NONE` (`0` versions)** | Earned **only** after passing all 4 promotion gates (`pnpm pack` + consumer smoke suite + a11y/hydration check + `RCR-008` CHANGELOG/matrix record). |
| **2. Targeted Candidate Matrix (`Unverified` Until Smoke Passes)** | **Tooling:** `Node >=20.11.0` LTS, `TS 5.x` (`skipLibCheck: false`)<br>**Core (`@evra-ui/core`):** `react: "^18.2.0 \|\| ^19.0.0"`<br>**Web (`headless-web`, `react`, Web `icons`):** `react`/`react-dom: "^18.2.0 \|\| ^19.0.0"`; Targeted Next.js `14.x`/`15.x` (`nextjs.org/docs`, inspected `2026-12-16`)<br>**Native (`native`, Native `icons`):** `react: "^18.2.0"`, `react-native: ">=0.74.0"` (+ optional `react-native-svg`); Targeted Expo SDK `51` (`RN 0.74`) & `52` (`RN 0.76`, Metro `unstable_enablePackageExports: false` default, `docs.expo.dev` & `reactnative.dev` inspected `2026-12-16`) | Architectural targets designed into peer contracts and Phase 05–06 smoke fixtures; **not yet runtime-verified** (`ADR-002` & `ADR-009` remain `PROPOSED`). |
| **3. Unverified Future / Explicitly Excluded** | *Unverified Future:* Expo `53+`/`RN 0.79+` (`packageExports: true`), Native React `19`, Next.js `16+`, Vite `6`+, Yarn PnP.<br>*Excluded Legacy:* `React <=17.x`, `RN <=0.73`, EOL `Node <=18.x`. | Future targets remain unverified until CI fixtures run; legacy floors excluded due to missing `useId()` and EOL runtimes. |
