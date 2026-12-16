# EVRA-ADR-011 — Versioning, Breaking Change & Third-Party Dependency Governance

| Field | Value |
|---|---|
| **ADR Identifier** | `EVRA-ADR-011` |
| **Title** | Scoped `Changesets` Grouping, Transitive License/`NOTICE` Governance & Separated Vulnerability/Integrity/Provenance Gates |
| **Status** | `PROPOSED` *(Revision Requested in Phase 02.3 — Updated v1.2.0 awaiting re-review)* |
| **Date** | `2026-12-16` |
| **Version** | `1.2.0` *(Phase 02.4 Revision)* |

---

## 1. Context
EVRA UI ships under the `MIT` License (`LICENSE`, `ASM-003`), restricts runtime third-party dependencies (`NFR-014`, `Q-009`), and enforces strict SemVer governance (`RCR-001`–`010`). During Phase 02.3 review (`Ezhil`, `2026-12-16`), the Maintainer issued **`REVISE`** on `EVRA-ADR-011`: *"Retain Changesets and supply-chain controls. Revise fixed versus independent package versioning, transitive license evaluation, NOTICE obligations, ambiguous metadata handling, and separate vulnerability/integrity/provenance gates."*

## 2. Problem Statement
Across EVRA UI's accepted 7-package topology (`EVRA-ADR-001`), which packages genuinely require synchronized versioning vs. independent releases, how are transitive dependency licenses, `NOTICE` attributions, and malformed/ambiguous license fields enforced, and how are vulnerability scanning, package integrity, and release provenance separated into independent release-blocking gates?

## 3. Decision Drivers
* Retain `Changesets` (`RCR-001`–`006`), `MIT` root licensing (`ASM-003`), and minimal runtime dependency discipline (`NFR-014`, `Q-009`).
* Eliminate spurious version bumps on unaffected independent packages (`@evra-ui/icons`) while synchronizing tightly coupled theme/core/UI foundation packages where contract skew hurts consumers.
* Inspect the **entire transitive dependency graph** (never direct `dependencies` alone) for SPDX allowlist compliance, `NOTICE`/attribution propagation, and missing/ambiguous metadata rejection.
* Separate **Vulnerability Scanning**, **Package Integrity Verification**, and **Provenance Attestation** cleanly into non-overlapping CI release gates (`RCR-009`, `DTR-014`).

## 4. Considered Options
* **Option A — All-7 `fixed` Lockstep Versioning + Direct-Only License Checks + Combined Release Gate:** Forces unnecessary `@evra-ui/icons` bumps when a CSS bug fixes `@evra-ui/react`, misses transitive GPL/missing license fields, and blurs vulnerability vs. artifact integrity vs. provenance checks.
* **Option B — Fully Independent Versioning Everywhere:** Allows `@evra-ui/theme` and `@evra-ui/core` contract breaks to skew out of sync with `@evra-ui/react`/`native` during rapid `0.x` evolution.
* **Option C — Scoped Hybrid `Changesets` Strategy + Transitive SPDX/`NOTICE` Policy + Three Separated Pre-Publish Gates (`PROPOSED` Revision):**
  1. **Versioning Strategy (`Changesets` Retained — Scoped Hybrid):**
     * *Fixed Shared Foundation Group (`fixed` pre-`1.0.0`, evaluated for `linked` post-`1.0.0`):* `@evra-ui/tokens`, `@evra-ui/theme`, `@evra-ui/core` (must align cleanly on token/theme/state schema versions).
     * *Linked Platform UI & Headless Packages (`linked` / dependency-driven `workspace:^`):* `@evra-ui/headless-web`, `@evra-ui/react`, `@evra-ui/native` bump independently for platform-local fixes (`@evra-ui/native` bugfix does **not** bump `@evra-ui/react`!), while automatically receiving synchronized major/minor dependency updates via `Changesets` whenever the shared foundation (`tokens`/`theme`/`core`) introduces breaking/minor contract changes.
     * *Independent Package:* `@evra-ui/icons` releases completely independently (new SVG icons never force phantom bumps on core/tokens/UI libraries).
     * *Affected vs. Unaffected Package Behavior:* Only packages modified directly, inside an explicitly changed `fixed` foundation group, or crossing an upstream `peer`/`dependency` range bump are released with a generated `CHANGELOG`; genuinely unaffected platform/icon packages stay untouched (`0` empty version churn).
  2. **Transitive Dependency, SPDX Allowlist, `NOTICE` & Ambiguous Metadata Policy (`Q-009`, `NFR-014`):**
     * *Runtime Budget:* `@evra-ui/tokens`, `@evra-ui/theme`, and `@evra-ui/core` maintain **`0` third-party runtime `dependencies`** (peer `react` only in `core`); higher packages require ADR/review justification for any runtime dependency.
     * *Transitive Closure Check:* Automated license tool inspects the **full resolved transitive tree** (`runtime` closure separately audited strictly; `devDependencies` audited against workspace hygiene rules to prevent unintended runtime bundling).
     * *Permissive SPDX Allowlist:* `{MIT, ISC, BSD-2-Clause, BSD-3-Clause, Apache-2.0, 0BSD}`.
     * **`NOTICE` & Attribution Obligations:** If any approved `Apache-2.0` or attribution-requiring `BSD` package (including transitive runtime deps) ships inside npm tarballs or bundled output, all required copyright notices and Apache `NOTICE` files MUST be collected into `THIRD_PARTY_NOTICES` / bundled `NOTICE` and validated before `pnpm pack` passes.
     * **Missing, Malformed, or Ambiguous License Metadata:** Treated as **`UNAPPROVED / FAIL` (Hard Release Blocker)** — any package missing `license`, declaring non-SPDX `"SEE LICENSE IN ..."` without verified license file text, specifying copyleft (`GPL`, `AGPL`, `LGPL`, `SSPL`, `MPL`), or using disjunctive expressions (`(GPL-3.0 OR MIT)`) without explicit Maintainer documented selection blocks the pipeline until manually inspected and explicitly resolved.
  3. **Three Separated Verification & Release-Blocking Gates (`RCR-009`, `DTR-014`):**
     * **Gate 1 — Vulnerability Scanning Gate:** Runs `pnpm audit` / advisory checks over exact `pnpm-lock.yaml` transitive closures. *Blocking condition:* Any unresolved `Critical` or `High` vulnerability in runtime dependency paths (or unmitigated advisory bypassing approved exception expiry) blocks release; `Moderate` requires logged triage note.
     * **Gate 2 — Package Integrity & Tarball Verification Gate:** Verifies `--frozen-lockfile` hash integrity, `pnpm pack` tarball contents (`dist/` JS/CJS/ESM + `.d.ts` + CSS + `LICENSE` + required `NOTICE`), zero leaked `src/`/`__tests__/` (`RCR-007`), `attw` exports check (`DVG-002`), and SHA-512 tarball digest verification. *Blocking condition:* Missing `LICENSE`/`NOTICE`, leaked source files, broken exports, or lockfile tampering blocks release.
     * **Gate 3 — Provenance & Signing Attestation Gate:** Trusted `GitHub Actions` OIDC release workflow executes `npm publish --provenance` bound to clean tagged commit SHA. *Blocking condition:* Dirty working tree, missing signed release tag / Maintainer release approval, or non-OIDC manual developer-machine publish blocks registry upload.

## 5. Proposed Decision *(Revised Proposal — Awaiting Maintainer Re-Review)*
**Proposed Recommendation: Option C — Retain `Changesets` with scoped Foundation-Fixed (`tokens`/`theme`/`core`) + Platform-Linked (`headless-web`/`react`/`native`) + Independent (`@evra-ui/icons`) versioning, full transitive SPDX/`NOTICE`/ambiguous-metadata blocking rules, and three separately enforced Vulnerability, Integrity, and Provenance gates.**

## 6. Rationale
Synchronizing `tokens`/`theme`/`core` prevents internal schema skew while freeing `@evra-ui/react`, `@evra-ui/native`, and `@evra-ui/icons` from phantom version bumps; auditing transitive closures + `NOTICE` files + treating ambiguous/missing metadata as hard failures closes real supply-chain loopholes (`Q-009`, `ASM-003`); and separating Vulnerability, Integrity, and Provenance gates ensures CI checks cannot hide artifact leaks or unverified manual publishes behind a clean CVE report.

## 7. Advantages
* Eliminates phantom bumps on `@evra-ui/icons` and cross-platform churn while protecting core contract alignment.
* Full transitive license closure safety with `NOTICE` attribution preservation and zero silent pass on malformed metadata.
* Objective, non-overlapping release-blocking definitions for Security Vulnerabilities, Tarball Integrity, and OIDC Provenance.
* Preserves `MIT` clarity (`LICENSE`), `RCR-004` (`@deprecated` window `PROPOSED`), and `RCR-010` (`PROPOSED`).

## 8. Disadvantages
* Contributors must author Changesets across PRs touching public packages, and foundation schema breaks still cascade cleanly into dependent packages.
* Transitive license + `NOTICE` automation requires maintaining custom CI verification scripts in `tooling/scripts` (Phase 05–06).
* OIDC provenance blocks quick ad-hoc manual `npm publish` workflows from local machines (intentional security trade-off).

## 9. Consequences
* Phase 05–07 `.changeset/config.json` configures `fixed` (`tokens`, `theme`, `core`), `linked` / dependency-driven platform UI, and independent `@evra-ui/icons`.
* Phase 06–07 CI enforces Gate 1 (Vulnerabilities), Gate 2 (Integrity + `NOTICE` + `attw`), and Gate 3 (OIDC Provenance) independently.

## 10. Alternatives Rejected
* **Option A (All-7 forced `fixed` + combined gates):** Causes unneeded icon/cross-platform version churn and hides gate failures.
* **Option B (All-independent without core synchronization):** Risks core token/theme/state version drift during `0.x`.

## 11. Related Requirements
* **Directly Addressed:** `NFR-014`, `NFR-029`, `NFR-030`, `RCR-001`–`003`, `RCR-005`–`009`, `DTR-014`.
* **Supporting:** `FR-047`, `DXR-013`, `DTR-007`, `NFR-013`.
* **Related (`PROPOSED` Extensions):** `RCR-004`, `RCR-010`.

## 12. Related Open Questions
* `Q-009` (Third-party dependency & MIT/SPDX governance — remains `OPEN` awaiting Maintainer acceptance of this revised ADR and Phase 05–07 CI gate implementation).

## 13. Related Architecture Documents
* [21-VERSIONING-AND-COMPATIBILITY-ARCHITECTURE.md](../21-VERSIONING-AND-COMPATIBILITY-ARCHITECTURE.md) (`EVRA-DOC-057`)
* [22-ARCHITECTURE-SECURITY-AND-RISK-REVIEW.md](../22-ARCHITECTURE-SECURITY-AND-RISK-REVIEW.md) (`EVRA-DOC-058`)
* [18-BUILD-AND-DISTRIBUTION-ARCHITECTURE.md](../18-BUILD-AND-DISTRIBUTION-ARCHITECTURE.md) (`EVRA-DOC-054`)

## 14. Validation Criteria
* Changesets config test confirms `@evra-ui/icons` bump leaves core untouched, while `@evra-ui/theme` breaking bump cascades to dependent UI packages cleanly.
* CI negative fixture tests confirm Gate 1 blocks High/Critical CVE, Gate 2 blocks missing `LICENSE`/`NOTICE` or malformed SPDX metadata (`"UNKNOWN"` / disjunctive `OR`), and Gate 3 enforces OIDC `--provenance`.

## 15. Review History
* `2026-12-16` — `1.0.0` (`PROPOSED`): Initial Phase 02 supply-chain & release ADR.
* `2026-12-16` — `1.1.0` (`PROPOSED`): Standardized 20-element template (`FND-007`).
* `2026-12-16` — `1.2.0` (`PROPOSED`): **Phase 02.4 Revision (`REVISE` by Maintainer `Ezhil`):** Replaced blanket all-package lockstep with Scoped Hybrid (`fixed` foundation vs. independent `@evra-ui/icons` & unaffected packages), mandated transitive license closure + `NOTICE` + missing/ambiguous metadata `BLOCK` rule, and separated Vulnerability, Integrity, and Provenance gates cleanly.

## 16. Supersession Information
* Internally revises `v1.1.0` versioning and supply-chain gate wording. Remains `PROPOSED` awaiting Maintainer re-review.
