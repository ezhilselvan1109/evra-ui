# EVRA-ADR-011 — Versioning, Breaking Change & Third-Party Dependency Governance

| Field | Value |
|---|---|
| **ADR Identifier** | `EVRA-ADR-011` |
| **Title** | Synchronized `Changesets` SemVer Releases, Deprecation Policy & Permissive Supply-Chain Allowlist |
| **Status** | `PROPOSED` |
| **Date** | `2026-12-16` |
| **Version** | `1.1.0` *(Phase 02.2 Refinement)* |

---

## 1. Context
EVRA UI ships under the `MIT` License (`LICENSE`, `ASM-003`), prohibits unverified third-party runtime dependencies (`NFR-014`, `Q-009`), and governs multi-package releases under strict SemVer (`RCR-001`–`010`). Phase 02.2 (`COR-007`) standardizes all ADRs on a uniform 20-element decision schema while keeping lifecycle policies `PROPOSED` until Maintainer ratification.

## 2. Problem Statement
How should EVRA UI govern third-party dependency additions, SPDX license compatibility (`Q-009`), multi-package SemVer release coordination (`RCR-001`–`006`), and pre-publish provenance/release gates (`RCR-009`)?

## 3. Decision Drivers
* Prevent copyleft license contamination (e.g., GPL/AGPL) in consumer MIT bundles (`ASM-003`, `Q-009`).
* Prevent internal version skew between `@evra-ui/core`, `@evra-ui/theme`, `@evra-ui/react`, and `@evra-ui/native`.
* Enforce structured `CHANGELOG` notes, `@deprecated` notices (`RCR-004` `PROPOSED`), and migration guides (`RCR-005`).
* Protect package integrity with verifiable publish provenance (`RCR-009`, `DTR-014`).

## 4. Considered Options
* **Option A — Ad-Hoc Manual Package Versions & Unchecked Dependencies:** Risks internal contract mismatches and accidental license or security exposure (`NFR-014`).
* **Option B — Synchronized `Changesets` Versioning + Strict Permissive License Allowlist + Provenance CI Gate (`PROPOSED` Recommendation):**
  * Maintain zero third-party runtime `dependencies` inside `@evra-ui/tokens` and `@evra-ui/theme`; allow runtime dependencies in higher packages **only** with explicit ADR justification and SPDX allowlist verification (`{MIT, ISC, BSD-2-Clause, BSD-3-Clause, Apache-2.0, 0BSD}`).
  * Coordinate SemVer bumps, categorized `CHANGELOG` notes, and migration checklists across core `@evra-ui/*` packages via `Changesets` (`fixed`/synchronized group) + `npm publish --provenance` gated behind `DTR-014` / `RCR-009`.

## 5. Proposed Decision *(Awaiting Maintainer Ruling)*
**Proposed Recommendation: Option B — Adopt permissive license allowlist (`MIT`/`ISC`/`BSD`/`Apache-2.0`/`0BSD`), minimal runtime dependency budget, synchronized `Changesets` releases, and CI provenance gating.**

## 6. Rationale
Synchronized `Changesets` eliminates subtle internal version mismatches between shared contracts/themes and styled platform packages, while an automated SPDX license + `pnpm audit` CI gate enforces `Q-009` and `NFR-014` objectively prior to any npm release (`RCR-009`).

## 7. Advantages
* Eliminates manual changelog drift and version skew across packages.
* Full MIT supply-chain safety and tamper-evident npm provenance.
* Structured pre-removal deprecation path (`RCR-004` `PROPOSED`, `DXR-013`).

## 8. Disadvantages
* Every code PR altering public packages must include a concise Changeset entry.

## 9. Consequences
* Pre-`1.0.0` releases may evolve experimental APIs under documented `0.x.y` notes (`RCR-001`, `RCR-003`).
* `RCR-004` (`@deprecated` cycle) and `RCR-010` (post-`1.0` support policy) remain tracked accurately as `PROPOSED` policies tied to this governance framework.

## 10. Alternatives Rejected
* **Option A (Manual versioning & unreviewed dependencies):** Unacceptable supply-chain and compatibility risk (`NFR-014`).

## 11. Related Requirements
* **Directly Addressed:** `NFR-014` (`APPROVED`), `NFR-029`–`030` (`APPROVED`), `RCR-001`–`003` (`APPROVED`), `RCR-005`–`009` (`APPROVED`), `DTR-014` (`APPROVED`).
* **Supporting:** `FR-047` (`APPROVED`), `DXR-013` (`APPROVED`), `DTR-007` (`APPROVED`).
* **Related (`PROPOSED` Extensions):** `RCR-004` (`PROPOSED`), `RCR-010` (`PROPOSED`).

## 12. Related Open Questions
* `Q-009` (Permissive third-party dependency & license governance).

## 13. Related Architecture Documents
* [21-VERSIONING-AND-COMPATIBILITY-ARCHITECTURE.md](../21-VERSIONING-AND-COMPATIBILITY-ARCHITECTURE.md) (`EVRA-DOC-057`)
* [22-ARCHITECTURE-SECURITY-AND-RISK-REVIEW.md](../22-ARCHITECTURE-SECURITY-AND-RISK-REVIEW.md) (`EVRA-DOC-058`)

## 14. Validation Criteria
* CI license-check fails on any non-allowlisted dependency SPDX identifier or high/critical advisory (`NFR-014`).
* `Changesets` validation verifies synchronized lockstep versions across core public `@evra-ui/*` manifests before release (`RCR-009`).

## 15. Review History
* `2026-12-16` — `1.0.0` (`PROPOSED`): Initial Phase 02 supply-chain & release ADR.
* `2026-12-16` — `1.1.0` (`PROPOSED`): Standardized to complete 20-element ADR template (`COR-007`), separated `RCR-004`/`RCR-010` `PROPOSED` statuses accurately.

## 16. Supersession Information
* No prior ADR superseded. Remains `PROPOSED`.
