# Phase 02.5.4 Risk Register Update

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-094` |
| **Title** | Phase 02.5.4 Risk Register Update |
| **Version** | `1.0.0` |
| **Status** | `IN_REVIEW` |
| **Owner** | Security & Architecture Risk Lead |
| **Reviewer** | Maintainer (`Ezhil` — Pending Re-Review) |
| **Created Date** | `2026-12-16` |
| **Updated Date** | `2026-12-16` |
| **Purpose** | Track architectural risk reductions achieved at the documentation/specification layer across `P253-FND-001`–`011` alongside all open downstream runtime verification gates (`SMK-01`–`12`, `DVG-001`–`008`, isolated `changeset version` check, and `ARSK-001`–`008`). |
| **Scope** | Updates risk visibility without closing runtime/CI gates prior to code and test execution; complements [22-ARCHITECTURE-SECURITY-AND-RISK-REVIEW.md](../22-ARCHITECTURE-SECURITY-AND-RISK-REVIEW.md) and [30-ARCHITECTURE-RISK-AND-ISSUE-REGISTER.md](../30-ARCHITECTURE-RISK-AND-ISSUE-REGISTER.md). |
| **Related Documents** | [22-ARCHITECTURE-SECURITY-AND-RISK-REVIEW.md](../22-ARCHITECTURE-SECURITY-AND-RISK-REVIEW.md), [30-ARCHITECTURE-RISK-AND-ISSUE-REGISTER.md](../30-ARCHITECTURE-RISK-AND-ISSUE-REGISTER.md), [37-ADR-MAINTAINER-DECISION-REGISTER.md](../37-ADR-MAINTAINER-DECISION-REGISTER.md), [54-PHASE-02-5-4-FINDING-CORRECTION-REPORT.md](./54-PHASE-02-5-4-FINDING-CORRECTION-REPORT.md) |
| **Related Requirements** | `FR-005`, `FR-037`–`039`, `NFR-001`–`002`, `NFR-013`–`018`, `PLR-001`–`018`, `A11Y-001`–`020`, `RCR-007`–`009` |

---

## 1. Risk Reductions Completed at Documentation Layer vs. Remaining Open Gates

| Risk / Finding | Documentation Hazard Reduced (`Phase 02.5.4`) | Remaining Open Risk & Mandatory Downstream Execution Gate | Current Gate State |
|---|---|---|---|
| **`ARSK-001` / `P253-FND-001`** | Eliminates conflicting `@evra-ui/icons` single-manifest peer requirements and separates Web vs. Native cell compatibility cleanly (`ADR-002` `v1.4.0`). | Maintainer `ADR-002` `v1.4.0` acceptance + `DVG-003`/`004` CI smoke passes across `Next 14`/`15`, bare RN, and Expo `51`/`52` (`Verified = NONE` until CI executes). | `OPEN` (`TEST_PENDING`) |
| **`ARSK-002` / `P253-FND-003`, `009`** | Eliminates Rollup Context-inlining risk via `external` `_internal/context.cjs`, fixes nominal `.d.mts`/`.d.cts` type drift via canonical `.d.ts`, and preserves `Strict-ESM Edge: UNVERIFIED` (`Decision B`). | Maintainer `ADR-009` `v1.4.0` acceptance + `SMK-01`–`11` tarball smoke (`attw`, Vite `optimizeDeps`, Next App Router, Metro). Edge workers stay excluded (`SMK-12` `UNVERIFIED`). | `OPEN` (`TEST_PENDING` / Edge `UNVERIFIED`) |
| **`ARSK-003` / `P253-FND-002`, `007`** | Eliminates `<html> data-evra-theme` SSR prop conflict on `mode="system"`, enforces `localStorage` `try-catch` & CSP `nonce` clarity, and closes plain-JS `display: contents` AX bypass via runtime prop stripping. | Maintainer `ADR-005` `v1.4.0` acceptance + Next.js App/Pages SSR hydration & Playwright Chromium/Firefox/WebKit AX-tree tests (`DVG-004`, `DVG-008`). | `OPEN` (`TEST_PENDING`) |
| **`ARSK-004` / `P253-FND-008`** | Eliminates serializer ambiguity across `14` JS value/failure cases and pipe-delimiter tuple collisions via `JSON.stringify` tuple keys. | `NFR-002` frame & RN `StyleSheet` ID profiling remains `TARGET_PENDING` (`DEC-P1-002`, `DVG-007`, Phase 06). | `OPEN` (`TARGET_PENDING`) |
| **`ARSK-008` / `P253-FND-004`, `011`** | Prevents silent cascading patch churn across UI packages via binding `"updateInternalDependencies": "minor"` + `0.1.0+` floor and separates external `Apache-2.0` runtime deps from bundled `THIRD_PARTY_NOTICES`. | Maintainer `ADR-011` `v1.4.0` acceptance + isolated `changeset version` fixture verification (`55-` Sec. 3) + Phase 05–07 CI audit/integrity/OIDC gates (`DVG-002`). | `OPEN` (`TEST_PENDING`) |
| **`P253-FND-005`, `006`, `010`** | Closed broken 8-column row (`37-` `L36`), stale `"PROPOSED"` labels (`01-`, `12-`, `13-`), and `v1.2`/`v1.3` drift across all active docs. | Re-verified automatically by full-repo QA validator (`59-`); zero open doc-sync defects remain. | `CLOSED (Docs Phase 02.5.4)` |

---

## Clear Decision Authority

* **Risk Register Authoring:** Security & Architecture Risk Lead (Phase 02.5.4).
* **Approval Authority:** Maintainer (`Ezhil` — explicit acceptance required for `EVRA-ADR-002`, `005`, `009`, `011` `v1.4.0`).

## Review History

| Revision | Date | Author | Reviewer | Notes |
|---|---|---|---|---|
| `1.0.0` | `2026-12-16` | Architect (`Phase 02.5.4`) | `Ezhil` (`Pending`) | Updated risk posture differentiating closed documentation specification defects from open `TEST_PENDING` / `UNVERIFIED` downstream gates. |
