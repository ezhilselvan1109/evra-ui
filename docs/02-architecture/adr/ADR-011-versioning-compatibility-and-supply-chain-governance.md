# EVRA-ADR-011 — Versioning, Breaking Change & Third-Party Dependency Governance

| Field | Value |
|---|---|
| **ADR Identifier** | `EVRA-ADR-011` |
| **Title** | Synchronized `Changesets` SemVer Releases, Deprecation Policy & Permissive Supply-Chain Allowlist |
| **Status** | `PROPOSED` |
| **Date** | `2026-12-16` |
| **Related Requirements** | `FR-047`, `NFR-014`, `NFR-029`–`030`, `DXR-013`, `DTR-007`, `DTR-014`, `RCR-001`–`010` |
| **Related Open Questions** | `Q-009` |
| **Related Architecture Documents** | [21-VERSIONING-AND-COMPATIBILITY-ARCHITECTURE.md](../21-VERSIONING-AND-COMPATIBILITY-ARCHITECTURE.md), [22-ARCHITECTURE-SECURITY-AND-RISK-REVIEW.md](../22-ARCHITECTURE-SECURITY-AND-RISK-REVIEW.md) |

---

## 1. Context
EVRA UI ships under the `MIT` License (`LICENSE`, `ASM-003`), prohibits unverified runtime dependencies (`NFR-014`, `Q-009`), and governs multi-package releases under strict SemVer (`RCR-001`–`010`).

## 2. Problem Statement
How should EVRA UI govern third-party dependency additions, SPDX license compatibility (`Q-009`), multi-package SemVer release coordination (`RCR-001`–`006`), and pre-publish release gates (`RCR-009`)?

## 3. Decision Drivers
* Ensure zero copyleft license contamination (e.g., GPL/AGPL) in consumer MIT bundles (`ASM-003`, `Q-009`).
* Prevent package version skew between `@evra-ui/core`, `@evra-ui/theme`, `@evra-ui/react`, and `@evra-ui/native`.
* Enforce structured `CHANGELOG` notes, `@deprecated` notices (`RCR-004` `PROPOSED`), and migration guides (`RCR-005`).

## 4. Considered Options
* **Option A — Ad-Hoc Manual Package Versions & Unchecked Dependencies:** Risks internal contract mismatches and accidental GPL/vulnerability introduction (`NFR-014`).
* **Option B — Synchronized `Changesets` Versioning + Strict Permissive License Allowlist + Provenance CI Gate:**
  * Enforce zero third-party runtime `dependencies` inside `@evra-ui/tokens` and `@evra-ui/theme`; allow runtime dependencies in higher packages **only** with explicit ADR/review justification and SPDX verification against `{MIT, ISC, BSD-2-Clause, BSD-3-Clause, Apache-2.0, 0BSD}`.
  * Coordinate SemVer bumps, `CHANGELOG` generation, and migration checklists across `@evra-ui/*` using `Changesets` (`fixed`/synchronized group for core packages) + `npm publish --provenance` gated behind `DTR-014` (`RCR-009`).

## 5. Decision *(Proposed — Awaiting Maintainer Ruling)*
**Proposed Recommendation: Option B — Adopt permissive license allowlist (`MIT`/`ISC`/`BSD`/`Apache-2.0`), minimal runtime dependency budget, synchronized `Changesets` releases, and CI provenance gating.**

## 6. Rationale
Synchronized `Changesets` prevents subtle runtime version mismatches across core contracts and UI packages, while an automated SPDX license + `pnpm audit` gate enforces `Q-009` before any tarball ships (`RCR-009`).

## 7. Advantages & Disadvantages
* **Advantages:** Zero manual changelog drift; full MIT supply-chain safety; tamper-evident npm provenance; clean major deprecation workflow (`DXR-013`).
* **Disadvantages:** Requires every code PR modifying public packages to attach a concise Changeset entry.

## 8. Consequences
* Pre-`1.0.0` releases may evolve experimental APIs transparently under `0.x.y` rules while maintaining clear breaking-change notes (`RCR-001`, `RCR-003`).
* `RCR-004` (`@deprecated` window) and `RCR-010` (post-`1.0` support policy) remain tracked cleanly as `PROPOSED` policies tied to this governance framework.

## 9. Alternatives Rejected
* **Option A (Manual versioning & unreviewed deps):** Unacceptable compatibility and security exposure (`NFR-014`).

## 10. Review / Supersession History
* `2026-12-16` — `1.0.0` (`PROPOSED`): Phase 02 supply-chain & release ADR addressing `Q-009`.
