# Requirements Traceability Matrix

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-027` |
| **Title** | Requirements Traceability Matrix |
| **Version** | `1.0.0` |
| **Status** | `IN_REVIEW` |
| **Owner** | Requirements Engineering Lead & QA Lead |
| **Created Date** | `2026-12-16` |
| **Updated Date** | `2026-12-16` |
| **Purpose** | Provide end-to-end bidirectional traceability for every unique Phase 01 requirement (`186` IDs across `FR`, `CBR`, `TSR`, `NFR`, `PLR`, `A11Y`, `DXR`, `DTR`, `RCR`) linking stakeholders, use cases, capabilities, Phase 00 baselines/decisions, platforms, verification methods, and future implementation phases. |
| **Scope** | Complete traceability coverage across `EVRA-DOC-018` through `EVRA-DOC-026`; identifies orphan count (`0`), missing-source count (`0`), missing-verification count (`0`), and unresolved Phase 00 decision dependencies. |
| **Related Documents** | [02-STAKEHOLDER-AND-USER-ANALYSIS.md](./02-STAKEHOLDER-AND-USER-ANALYSIS.md), [03-USER-PERSONAS-AND-USE-CASES.md](./03-USER-PERSONAS-AND-USE-CASES.md), [04-PRODUCT-REQUIREMENTS-OVERVIEW.md](./04-PRODUCT-REQUIREMENTS-OVERVIEW.md), [05-FUNCTIONAL-REQUIREMENTS.md](./05-FUNCTIONAL-REQUIREMENTS.md), [06-COMPONENT-BEHAVIOR-AND-API-REQUIREMENTS.md](./06-COMPONENT-BEHAVIOR-AND-API-REQUIREMENTS.md), [07-THEMING-AND-STYLING-REQUIREMENTS.md](./07-THEMING-AND-STYLING-REQUIREMENTS.md), [08-NON-FUNCTIONAL-REQUIREMENTS.md](./08-NON-FUNCTIONAL-REQUIREMENTS.md), [09-PLATFORM-AND-COMPATIBILITY-REQUIREMENTS.md](./09-PLATFORM-AND-COMPATIBILITY-REQUIREMENTS.md), [10-ACCESSIBILITY-REQUIREMENTS.md](./10-ACCESSIBILITY-REQUIREMENTS.md), [11-DEVELOPER-EXPERIENCE-REQUIREMENTS.md](./11-DEVELOPER-EXPERIENCE-REQUIREMENTS.md), [12-DOCUMENTATION-AND-TESTING-REQUIREMENTS.md](./12-DOCUMENTATION-AND-TESTING-REQUIREMENTS.md), [13-RELEASE-AND-COMPATIBILITY-REQUIREMENTS.md](./13-RELEASE-AND-COMPATIBILITY-REQUIREMENTS.md), [15-REQUIREMENTS-ACCEPTANCE-CRITERIA.md](./15-REQUIREMENTS-ACCEPTANCE-CRITERIA.md) |

---

## 1. Traceability Coverage Summary

* **Total Unique Requirement IDs:** `186` (`FR`: `48`, `CBR`: `16`, `TSR`: `16`, `NFR`: `30`, `PLR`: `18`, `A11Y`: `20`, `DXR`: `14`, `DTR`: `14`, `RCR`: `10`).
* **Requirements with Traceable Source / Origin:** `186` / `186` (`0` unsourced).
* **Requirements with Acceptance Criteria & Verification Method:** `186` / `186` (`0` unverifiable).
* **Orphaned Requirements:** `0`.
* **Requirements Dependent on Unresolved Phase 00 Decisions:** Tracked explicitly in the `Phase 00 Decision / Open Q` column (`Q-001`–`Q-004`, `Q-006`–`Q-021`, plus `APPROVED` `Q-005` Phase 03 `M1` deferral).

---

## 2. Functional Requirements Matrix (`FR-001`–`FR-048`)

| Req ID | Stakeholder(s) | Use Case(s) | Capability | Architecture Baseline | Platform | Phase 00 Decision / Open Q | Verification | Target Phase(s) |
|---|---|---|---|---|---|---|---|---|
| `FR-001` | `STK-001`, `STK-002` | `UC-003`, `UC-010` | `CAP-001`, `CAP-003` | `EVRA-DOC-005` Sec. 4 | `SHARED` | `Q-020` | `INSPECTION` | Phase 03–04 |
| `FR-002` | `STK-002`, `STK-003` | `UC-003`, `UC-006` | `CAP-003` | `EVRA-DOC-005` Sec. 4, 7 | `PLATFORM_ADAPTED` | `Q-007` | `TEST` | Phase 04–06 |
| `FR-003` | `STK-001`, `STK-002` | `UC-003`, `UC-010` | `CAP-003` | `EVRA-DOC-005` Sec. 2.5 | `PLATFORM_ADAPTED` | `Q-003` | `ANALYSIS` | Phase 02, 04–06 |
| `FR-004` | `STK-002`, `STK-003` | `UC-001`, `UC-002` | `CAP-004` | `EVRA-DOC-005` Sec. 3.1 | `SHARED` | `EVRA-DOC-005` | `INSPECTION` | Phase 04–05 |
| `FR-005` | `STK-001`, `STK-003` | `UC-001`, `UC-011` | `CAP-004`, `CAP-007` | `EVRA-DOC-009` Sec. 4 | `SHARED` | `Q-002`, `Q-010` | `INSPECTION` | Phase 02, 05 |
| `FR-006` | `STK-004`, `STK-005` | `UC-001`, `UC-002` | `CAP-001`, `CAP-004` | `EVRA-DOC-005` Sec. 3 | `PLATFORM_ADAPTED` | `Q-019` | `TEST` | Phase 04–06 |
| `FR-007` | `STK-003`–`STK-005` | `UC-006` | `CAP-004` | `EVRA-DOC-005` Sec. 3.1 | `SHARED` | `EVRA-DOC-005` | `TEST` | Phase 04–06 |
| `FR-008` | `STK-003`–`STK-005` | `UC-006` | `CAP-004` | `EVRA-DOC-005` Sec. 3.1 | `SHARED` | `EVRA-DOC-005` | `TEST` | Phase 04–06 |
| `FR-009` | `STK-001`, `STK-002` | `UC-003`, `UC-010` | `CAP-003` | `EVRA-DOC-005` Sec. 2.4 | `SHARED` | `Q-003` | `ANALYSIS` | Phase 02, 05 |
| `FR-010` | `STK-003`–`STK-005` | `UC-006` | `CAP-004` | `EVRA-DOC-005` Sec. 3.1 | `PLATFORM_ADAPTED` | `EVRA-DOC-005` | `TEST` | Phase 04–06 |
| `FR-011` | `STK-004`, `STK-007` | `UC-001`, `UC-005` | `CAP-006` | `EVRA-DOC-005` Sec. 3.3 | `WEB_ONLY` | `EVRA-DOC-005` | `TEST` | Phase 04–06 |
| `FR-012` | `STK-005`, `STK-007` | `UC-002`, `UC-005` | `CAP-006` | `EVRA-DOC-005` Sec. 3.4 | `NATIVE_ONLY` | `Q-019` | `TEST` | Phase 04–06 |
| `FR-013` | `STK-004`, `STK-005`, `STK-007` | `UC-006` | `CAP-001`, `CAP-006` | `EVRA-DOC-005` Sec. 3 | `PLATFORM_ADAPTED` | `EVRA-DOC-005` | `TEST` | Phase 04–06 |
| `FR-014` | `STK-003`, `STK-007` | `UC-006` | `CAP-001`, `CAP-006` | `EVRA-DOC-009` Sec. 3 | `PLATFORM_ADAPTED` | `EVRA-DOC-009` | `TEST` | Phase 04–06 |
| `FR-015` | `STK-004`, `STK-005` | `UC-006` | `CAP-001`, `CAP-004` | `EVRA-DOC-005` Sec. 3 | `PLATFORM_ADAPTED` | `Q-005` | `INSPECTION` | Phase 03–06 |
| `FR-016` | `STK-004`, `STK-005` | `UC-008` | `CAP-001` | `EVRA-DOC-009` Sec. 3 | `PLATFORM_ADAPTED` | `Q-005` | `DEMONSTRATION` | Phase 03–06 |
| `FR-017` | `STK-004`, `STK-005`, `STK-007` | `UC-008` | `CAP-001`, `CAP-006` | `EVRA-DOC-005` Sec. 3 | `PLATFORM_ADAPTED` | `EVRA-DOC-005` | `TEST` | Phase 04–06 |
| `FR-018` | `STK-004`, `STK-007` | `UC-005`, `UC-008` | `CAP-006` | `EVRA-DOC-005` Sec. 3.3 | `WEB_ONLY` | `EVRA-DOC-005` | `TEST` | Phase 04–06 |
| `FR-019` | `STK-001`, `STK-003` | `UC-007` | `CAP-001` | `EVRA-DOC-009` Sec. 3 | `PLATFORM_ADAPTED` | `Q-005`, `Q-021` | `INSPECTION` | Phase 03–06 |
| `FR-020` | `STK-003`–`STK-005` | `UC-007` | `CAP-001` | `EVRA-DOC-005` | `PLATFORM_ADAPTED` | `EVRA-DOC-003` | `TEST` | Phase 04–06 |
| `FR-021` | `STK-001`, `STK-003` | `UC-007` | `CAP-001` | `EVRA-DOC-003` Sec. 3 | `PLATFORM_ADAPTED` | `Q-005`, `Q-021` | `INSPECTION` | Phase 03+ (`DEFERRED`) |
| `FR-022` | `STK-004`, `STK-005` | `UC-003`, `UC-005` | `CAP-001`, `CAP-003` | `EVRA-DOC-005` Sec. 3 | `PLATFORM_ADAPTED` | `EVRA-DOC-005` | `TEST` | Phase 04–06 |
| `FR-023` | `STK-004`, `STK-005` | `UC-001`, `UC-002` | `CAP-001` | `EVRA-DOC-005` Sec. 3 | `PLATFORM_ADAPTED` | `EVRA-DOC-005` | `TEST` | Phase 04–06 |
| `FR-024` | `STK-007` | `UC-005` | `CAP-006` | `EVRA-DOC-005` Sec. 3 | `PLATFORM_ADAPTED` | `Q-005` | `TEST` | Phase 03–06 |
| `FR-025` | `STK-004`–`STK-006` | `UC-007`, `UC-009` | `CAP-002` | `EVRA-DOC-005` Sec. 5.3 | `PLATFORM_ADAPTED` | `EVRA-DOC-002` | `TEST` | Phase 04–06 |
| `FR-026` | `STK-004`–`STK-006` | `UC-007` | `CAP-001`, `CAP-002` | `EVRA-DOC-005` | `PLATFORM_ADAPTED` | `EVRA-DOC-005` | `TEST` | Phase 04–06 |
| `FR-027` | `STK-005` | `UC-002`, `UC-007` | `CAP-001` | `EVRA-DOC-005` Sec. 3.4 | `PLATFORM_ADAPTED` | `EVRA-DOC-005` | `INSPECTION` | Phase 04–06 |
| `FR-028` | `STK-006` | `UC-004` | `CAP-002` | `EVRA-DOC-005` Sec. 5.3 | `SHARED` | `Q-015` | `TEST` | Phase 02, 05 |
| `FR-029` | `STK-006` | `UC-004` | `CAP-002`, `CAP-005` | `EVRA-DOC-005` Sec. 5.3 | `SHARED` | `Q-015` | `TEST` | Phase 02, 05 |
| `FR-030` | `STK-004`–`STK-006` | `UC-004` | `CAP-002`, `CAP-005` | `EVRA-DOC-005` Sec. 5.3 | `PLATFORM_ADAPTED` | `Q-015` | `TEST` | Phase 02, 05 |
| `FR-031` | `STK-004`, `STK-006` | `UC-001`, `UC-009` | `CAP-002` | `EVRA-DOC-005` Sec. 4.2 | `WEB_ONLY` | `Q-014` | `INSPECTION` | Phase 02, 05–06 |
| `FR-032` | `STK-005`, `STK-006` | `UC-002`, `UC-009` | `CAP-002` | `EVRA-DOC-005` Sec. 4.2 | `NATIVE_ONLY` | `Q-015` | `INSPECTION` | Phase 02, 05–06 |
| `FR-033` | `STK-004`–`STK-006` | `UC-009` | `CAP-005` | `EVRA-DOC-005` | `PLATFORM_ADAPTED` | `Q-019` | `TEST` | Phase 04–06 |
| `FR-034` | `STK-007` | `UC-005` | `CAP-006` | `EVRA-DOC-002` Sec. 5 | `PLATFORM_ADAPTED` | `EVRA-DOC-005` | `TEST` | Phase 04–06 |
| `FR-035` | `STK-004`, `STK-007` | `UC-005` | `CAP-006` | `EVRA-DOC-005` Sec. 3.3 | `WEB_ONLY` | `EVRA-DOC-005` | `TEST` | Phase 04–06 |
| `FR-036` | `STK-007` | `UC-005` | `CAP-006` | `EVRA-DOC-005` | `PLATFORM_ADAPTED` | `EVRA-DOC-005` | `TEST` | Phase 04–06 |
| `FR-037` | `STK-004` | `UC-001` | `CAP-001` | `EVRA-DOC-005` Sec. 3.3 | `WEB_ONLY` | `Q-012` | `DEMONSTRATION` | Phase 02, 06–07 |
| `FR-038` | `STK-005` | `UC-002` | `CAP-001` | `EVRA-DOC-005` Sec. 3.4 | `NATIVE_ONLY` | `CON-008`, `Q-012` | `DEMONSTRATION` | Phase 02, 06–07 |
| `FR-039` | `STK-001`, `STK-004`, `STK-005` | `UC-001`, `UC-002` | `CAP-001` | `EVRA-DOC-005` Sec. 2.5 | `PLATFORM_ADAPTED` | `Q-003`, `Q-010` | `ANALYSIS` | Phase 02, 05–06 |
| `FR-040` | `STK-003`, `STK-006` | `UC-003`, `UC-009` | `CAP-003`, `CAP-005` | `EVRA-DOC-005` Sec. 4 | `PLATFORM_ADAPTED` | `Q-003` | `TEST` | Phase 04–06 |
| `FR-041` | `STK-003`, `STK-006` | `UC-004`, `UC-009` | `CAP-005`, `CAP-007` | `EVRA-DOC-005` Sec. 5.1 | `SHARED` | `Q-015` | `TEST` | Phase 05–06 |
| `FR-042` | `STK-002`, `STK-003` | `UC-003`, `UC-009` | `CAP-003`, `CAP-005` | `EVRA-DOC-005` Sec. 2.4 | `SHARED` | `Q-003` | `ANALYSIS` | Phase 05–06 |
| `FR-043` | `STK-001`, `STK-002`, `STK-008` | `UC-010` | `CAP-008` | `EVRA-DOC-008` | `SHARED` | `Q-005` | `INSPECTION` | Phase 04, 06 |
| `FR-044` | `STK-003`, `STK-008` | `UC-001`, `UC-002` | `CAP-008` | `EVRA-DOC-008` | `PLATFORM_ADAPTED` | `EVRA-DOC-008` | `INSPECTION` | Phase 04, 06 |
| `FR-045` | `STK-001`, `STK-008` | `UC-010`, `UC-011` | `CAP-008` | `EVRA-DOC-003`, `SRC-003` | `SHARED` | `Q-005`, `Q-020` | `INSPECTION` | Phase 03–05 |
| `FR-046` | `STK-003`–`STK-005` | `UC-001`, `UC-002` | `CAP-007` | `EVRA-DOC-005` Sec. 5.1 | `SHARED` | `Q-013` | `TEST` | Phase 02, 05–07 |
| `FR-047` | `STK-001`, `STK-002` | `UC-010`, `UC-011` | `CAP-007`, `CAP-008` | `EVRA-DOC-005` Sec. 5.2 | `SHARED` | `Q-006`, `Q-016` | `DEMONSTRATION` | Phase 02, 05–07 |
| `FR-048` | `STK-003`–`STK-005` | `UC-001`, `UC-002` | `CAP-007` | `EVRA-DOC-002` Sec. 8 | `SHARED` | `Q-010`, `Q-013`, `Q-016` | `TEST` | Phase 02, 05–07 |

---

## 3. Component Behavior & API Requirements Matrix (`CBR-001`–`CBR-016`)

| Req ID | Stakeholder(s) | Use Case(s) | Capability | Architecture Baseline | Platform | Phase 00 Decision / Open Q | Verification | Target Phase(s) |
|---|---|---|---|---|---|---|---|---|
| `CBR-001` | `STK-002`, `STK-003` | `UC-003`, `UC-010` | `CAP-004` | `EVRA-DOC-005` | `SHARED` | `Q-007`, `Q-020` | `INSPECTION` | Phase 02, 04 |
| `CBR-002` | `STK-002`, `STK-003` | `UC-001`, `UC-002` | `CAP-004` | `EVRA-DOC-005` Sec. 3.1 | `SHARED` | `SRC-002` | `INSPECTION` | Phase 04 |
| `CBR-003` | `STK-003`–`STK-005` | `UC-006` | `CAP-004` | `EVRA-DOC-005` Sec. 3.1 | `SHARED` | `SRC-002` | `TEST` | Phase 04–06 |
| `CBR-004` | `STK-003`, `STK-008` | `UC-001`, `UC-002` | `CAP-004`, `CAP-007` | `EVRA-DOC-005` Sec. 5.1 | `SHARED` | `EVRA-DOC-005` | `INSPECTION` | Phase 04–06 |
| `CBR-005` | `STK-004`, `STK-005` | `UC-001`, `UC-002` | `CAP-004` | `EVRA-DOC-005` | `PLATFORM_ADAPTED` | `Q-019` | `ANALYSIS` | Phase 02, 04 |
| `CBR-006` | `STK-002`, `STK-003` | `UC-006` | `CAP-004` | `EVRA-DOC-005` Sec. 3.1 | `SHARED` | `EVRA-DOC-005` | `TEST` | Phase 04–06 |
| `CBR-007` | `STK-001`, `STK-003` | `UC-007`, `UC-010` | `CAP-001`, `CAP-003` | `EVRA-DOC-009` Sec. 3 | `SHARED` | `Q-021` | `INSPECTION` | Phase 03–06 |
| `CBR-008` | `STK-002`, `STK-003` | `UC-003` | `CAP-003` | `EVRA-DOC-005` Sec. 4 | `PLATFORM_ADAPTED` | `Q-007` | `INSPECTION` | Phase 02, 04 |
| `CBR-009` | `STK-004` | `UC-001`, `UC-008` | `CAP-001`, `CAP-007` | `EVRA-DOC-005` Sec. 3.3 | `WEB_ONLY` | `Q-001` | `TEST` | Phase 04–06 |
| `CBR-010` | `STK-005` | `UC-002`, `UC-008` | `CAP-001`, `CAP-007` | `EVRA-DOC-005` Sec. 3.4 | `NATIVE_ONLY` | `Q-001` | `TEST` | Phase 04–06 |
| `CBR-011` | `STK-004` | `UC-003`, `UC-008` | `CAP-003`, `CAP-005` | `EVRA-DOC-005` Sec. 7 | `WEB_ONLY` | `Q-007` | `TEST` | Phase 02, 04 |
| `CBR-012` | `STK-003`, `STK-008` | `UC-003` | `CAP-007` | `EVRA-DOC-002` Sec. 6 | `SHARED` | `EVRA-DOC-002` | `TEST` | Phase 05–06 |
| `CBR-013` | `STK-003` | `UC-001`, `UC-002` | `CAP-004`, `CAP-007` | `EVRA-DOC-005` Sec. 5.1 | `SHARED` | `EVRA-DOC-005` | `TEST` | Phase 06 |
| `CBR-014` | `STK-001`, `STK-002` | `UC-010` | `CAP-008` | `EVRA-DOC-008` | `SHARED` | `SRC-003` | `INSPECTION` | Phase 04–07 |
| `CBR-015` | `STK-004`, `STK-005`, `STK-008` | `UC-001`, `UC-002` | `CAP-004`, `CAP-008` | `EVRA-DOC-005` Sec. 3 | `PLATFORM_ADAPTED` | `EVRA-DOC-005` | `INSPECTION` | Phase 04, 06 |
| `CBR-016` | `STK-003` | `UC-007` | `CAP-007` | `EVRA-DOC-005` Sec. 5.1 | `SHARED` | `EVRA-DOC-005` | `TEST` | Phase 04–06 |

---

## 4. Theming & Styling Requirements Matrix (`TSR-001`–`TSR-016`)

| Req ID | Stakeholder(s) | Use Case(s) | Capability | Architecture Baseline | Platform | Phase 00 Decision / Open Q | Verification | Target Phase(s) |
|---|---|---|---|---|---|---|---|---|
| `TSR-001` | `STK-006` | `UC-004` | `CAP-002` | `EVRA-DOC-005` Sec. 5.3 | `SHARED` | `EVRA-DOC-005` | `INSPECTION` | Phase 02, 05 |
| `TSR-002` | `STK-006` | `UC-004` | `CAP-002` | `EVRA-DOC-005` Sec. 5.3 | `SHARED` | `EVRA-DOC-005` | `INSPECTION` | Phase 02, 05 |
| `TSR-003` | `STK-002`, `STK-006` | `UC-004` | `CAP-002` | `EVRA-DOC-005` Sec. 5.3 | `SHARED` | `Q-015` | `TEST` | Phase 02, 05 |
| `TSR-004` | `STK-004`–`STK-007` | `UC-004` | `CAP-002` | `EVRA-DOC-005` Sec. 5.3 | `PLATFORM_ADAPTED` | `Q-015` | `TEST` | Phase 05–06 |
| `TSR-005` | `STK-006` | `UC-004`, `UC-009` | `CAP-002`, `CAP-005` | `EVRA-DOC-005` Sec. 5.3 | `SHARED` | `Q-015` | `TEST` | Phase 02, 05 |
| `TSR-006` | `STK-004`–`STK-006` | `UC-004` | `CAP-002`, `CAP-005` | `EVRA-DOC-005` Sec. 5.3 | `PLATFORM_ADAPTED` | `Q-015` | `TEST` | Phase 05–06 |
| `TSR-007` | `STK-004`, `STK-006` | `UC-001`, `UC-004`, `UC-009` | `CAP-002` | `EVRA-DOC-005` Sec. 3.5 | `WEB_ONLY` | `Q-014`, `Q-015`, `CONF-003` | `INSPECTION` | Phase 02, 05 |
| `TSR-008` | `STK-004` | `UC-001`, `UC-009` | `CAP-002` | `EVRA-DOC-005` Sec. 4.2 | `WEB_ONLY` | `Q-014` | `TEST` | Phase 02, 05–06 |
| `TSR-009` | `STK-005`, `STK-006` | `UC-002`, `UC-004` | `CAP-002` | `EVRA-DOC-005` Sec. 3.5 | `NATIVE_ONLY` | `Q-015` | `TEST` | Phase 02, 05–06 |
| `TSR-010` | `STK-001`, `STK-006` | `UC-009` | `CAP-002`, `CAP-005` | `EVRA-DOC-005` Sec. 8 | `PLATFORM_ADAPTED` | `Q-019` | `INSPECTION` | Phase 02, 06 |
| `TSR-011` | `STK-004`–`STK-006` | `UC-009` | `CAP-005` | `EVRA-DOC-005` | `PLATFORM_ADAPTED` | `EVRA-DOC-005` | `TEST` | Phase 05–06 |
| `TSR-012` | `STK-004`–`STK-006` | `UC-007` | `CAP-002` | `EVRA-DOC-005` | `PLATFORM_ADAPTED` | `SRC-002` | `INSPECTION` | Phase 02, 05 |
| `TSR-013` | `STK-002`, `STK-006` | `UC-006`, `UC-007` | `CAP-004` | `EVRA-DOC-005` | `SHARED` | `SRC-003` | `DEMONSTRATION` | Phase 04–06 |
| `TSR-014` | `STK-004`–`STK-006` | `UC-007` | `CAP-002` | `EVRA-DOC-005` | `PLATFORM_ADAPTED` | `SRC-002` | `TEST` | Phase 04–06 |
| `TSR-015` | `STK-006`, `STK-007` | `UC-004`, `UC-005` | `CAP-002`, `CAP-006` | `EVRA-DOC-005` | `SHARED` | `SRC-002`, `SRC-003` | `INSPECTION` | Phase 05–06 |
| `TSR-016` | `STK-003` | `UC-001`, `UC-002` | `CAP-002`, `CAP-007` | `EVRA-DOC-002` | `PLATFORM_ADAPTED` | `EVRA-DOC-002` | `TEST` | Phase 05–06 |

---

## 5. Non-Functional Requirements Matrix (`NFR-001`–`NFR-030`)

| Req ID | Stakeholder(s) | Use Case(s) | Capability | Architecture Baseline | Platform | Phase 00 Decision / Open Q | Verification | Target Phase(s) |
|---|---|---|---|---|---|---|---|---|
| `NFR-001` | `STK-004` | `UC-001` | `CAP-002` | `EVRA-DOC-005` Sec. 4.2 | `WEB_ONLY` | `Q-014` | `ANALYSIS` | Phase 02, 05–06 |
| `NFR-002` | `STK-005` | `UC-002` | `CAP-002` | `EVRA-DOC-005` Sec. 3.5 | `NATIVE_ONLY` | `Q-015` | `TEST` | Phase 02, 05–06 |
| `NFR-003` | `STK-003`–`STK-005` | `UC-001`, `UC-002`, `UC-006` | `CAP-004` | `EVRA-DOC-005` | `SHARED` | `ASM-005` | `TEST` | Phase 05–06 |
| `NFR-004` | `STK-003` | `UC-001`, `UC-002` | `CAP-007` | `EVRA-DOC-002` | `SHARED` | `EVRA-DOC-002` | `TEST` | Phase 06 |
| `NFR-005` | `STK-001`, `STK-002` | `UC-010`, `UC-011` | `CAP-003` | `EVRA-DOC-005` Sec. 2.5 | `SHARED` | `Q-003` | `ANALYSIS` | Phase 02, 05–06 |
| `NFR-006` | `STK-001`, `STK-002` | `UC-010` | `CAP-002`, `CAP-003` | `EVRA-DOC-005` Sec. 2.4 | `SHARED` | `SRC-002` | `INSPECTION` | Phase 05–06 |
| `NFR-007` | `STK-001`, `STK-002` | `UC-010` | `CAP-001`, `CAP-005` | `EVRA-DOC-005` Sec. 4 | `SHARED` | `Q-005` | `INSPECTION` | Phase 03–06 |
| `NFR-008` | `STK-002`, `STK-003` | `UC-003`, `UC-009` | `CAP-003`, `CAP-005` | `EVRA-DOC-005` Sec. 4 | `PLATFORM_ADAPTED` | `Q-003` | `TEST` | Phase 05–06 |
| `NFR-009` | `STK-001`, `STK-002` | `UC-010`, `UC-011` | `CAP-008` | `EVRA-DOC-005` Sec. 5.2 | `SHARED` | `Q-016` | `DEMONSTRATION` | Phase 05–07 |
| `NFR-010` | `STK-001`, `STK-008` | `UC-010`, `UC-011` | `CAP-008` | `EVRA-DOC-003` | `SHARED` | `Q-005` | `INSPECTION` | Phase 03, 05 |
| `NFR-011` | `STK-003`–`STK-005` | `UC-001`, `UC-002` | `CAP-001`, `CAP-007` | `EVRA-DOC-005` | `PLATFORM_ADAPTED` | `Q-001`, `Q-011`, `Q-012` | `DEMONSTRATION` | Phase 02, 06–07 |
| `NFR-012` | `STK-003`–`STK-005` | `UC-001`, `UC-002` | `CAP-007` | `EVRA-DOC-005` Sec. 5.1 | `SHARED` | `Q-013` | `TEST` | Phase 05–07 |
| `NFR-013` | `STK-001`, `STK-003` | `UC-001`, `UC-002` | `CAP-001` | `EVRA-DOC-006` Sec. 4.1 | `SHARED` | `EVRA-DOC-006` | `ANALYSIS` | Phase 06–07 |
| `NFR-014` | `STK-001` | `UC-011` | `CAP-008` | `EVRA-DOC-006` Sec. 4.1 | `SHARED` | `Q-009` | `ANALYSIS` | Phase 02, 06–07 |
| `NFR-015` | `STK-003`–`STK-005` | `UC-001`, `UC-002` | `CAP-007` | `EVRA-DOC-005` | `PLATFORM_ADAPTED` | `Q-010`, `Q-016` | `ANALYSIS` | Phase 05–07 |
| `NFR-016` | `STK-004` | `UC-001` | `CAP-002`, `CAP-007` | `EVRA-DOC-005` | `WEB_ONLY` | `Q-014` | `ANALYSIS` | Phase 05–07 |
| `NFR-017` | `STK-003`–`STK-005` | `UC-001`, `UC-002` | `CAP-007` | `EVRA-DOC-002` Sec. 8 | `SHARED` | `Q-010`, `Q-013`, `Q-016` | `TEST` | Phase 05–07 |
| `NFR-018` | `STK-003`–`STK-006` | `UC-001`, `UC-002`, `UC-004` | `CAP-003`, `CAP-007` | `EVRA-DOC-005` | `SHARED` | `Q-003`, `Q-010` | `TEST` | Phase 05–07 |
| `NFR-019` | `STK-004`, `STK-007` | `UC-005` | `CAP-006` | `EVRA-DOC-006` Sec. 4.2 | `WEB_ONLY` | `EVRA-DOC-006` | `TEST` | Phase 04, 06 |
| `NFR-020` | `STK-005`, `STK-007` | `UC-005` | `CAP-006` | `EVRA-DOC-006` Sec. 4.2 | `NATIVE_ONLY` | `EVRA-DOC-006` | `TEST` | Phase 04, 06 |
| `NFR-021` | `STK-003`, `STK-007` | `UC-005`, `UC-006` | `CAP-006` | `EVRA-DOC-002` | `PLATFORM_ADAPTED` | `EVRA-DOC-002` | `INSPECTION` | Phase 04–06 |
| `NFR-022` | `STK-006`, `STK-007` | `UC-004`, `UC-005` | `CAP-002`, `CAP-006` | `EVRA-DOC-005` | `PLATFORM_ADAPTED` | `SRC-003` | `DEMONSTRATION` | Phase 05–06 |
| `NFR-023` | `STK-001`, `STK-008` | `UC-010`, `UC-011` | `CAP-008` | `EVRA-DOC-008` | `SHARED` | `Q-006` | `ANALYSIS` | Phase 01–08 |
| `NFR-024` | `STK-003`, `STK-008` | `UC-001`, `UC-002` | `CAP-008` | `EVRA-DOC-008` | `SHARED` | `EVRA-DOC-008` | `INSPECTION` | Phase 06–07 |
| `NFR-025` | `STK-003` | `UC-001`, `UC-002` | `CAP-007` | `EVRA-DOC-002` Sec. 6 | `SHARED` | `EVRA-DOC-005` | `TEST` | Phase 05–07 |
| `NFR-026` | `STK-003`, `STK-008` | `UC-003`, `UC-006` | `CAP-007` | `EVRA-DOC-002` Sec. 6 | `SHARED` | `EVRA-DOC-002` | `TEST` | Phase 06 |
| `NFR-027` | `STK-002`, `STK-007` | `UC-010` | `CAP-008` | `EVRA-DOC-005` Sec. 3.1 | `SHARED` | `Q-017` | `TEST` | Phase 05–06 |
| `NFR-028` | `STK-001`, `STK-002`, `STK-007` | `UC-010`, `UC-011` | `CAP-008` | `EVRA-DOC-008` Sec. 9.2 | `PLATFORM_ADAPTED` | `Q-006`, `Q-017` | `TEST` | Phase 06–07 |
| `NFR-029` | `STK-001`, `STK-003` | `UC-011` | `CAP-008` | `EVRA-DOC-002` Sec. 8 | `SHARED` | `EVRA-DOC-002` | `INSPECTION` | Phase 07 |
| `NFR-030` | `STK-001`, `STK-003` | `UC-011` | `CAP-004`, `CAP-007` | `EVRA-DOC-009` | `SHARED` | `Q-010` | `ANALYSIS` | Phase 06–07 |

---

## 6. Platform & Compatibility Requirements Matrix (`PLR-001`–`PLR-018`)

| Req ID | Stakeholder(s) | Use Case(s) | Capability | Architecture Baseline | Platform | Phase 00 Decision / Open Q | Verification | Target Phase(s) |
|---|---|---|---|---|---|---|---|---|
| `PLR-001` | `STK-004` | `UC-001` | `CAP-001` | `EVRA-DOC-005` Sec. 3.3 | `WEB_ONLY` | `Q-001` | `DEMONSTRATION` | Phase 02, 06–07 |
| `PLR-002` | `STK-004` | `UC-001` | `CAP-001` | `EVRA-DOC-005` Sec. 3.3 | `WEB_ONLY` | `Q-012` | `DEMONSTRATION` | Phase 02, 06–07 |
| `PLR-003` | `STK-004` | `UC-001` | `CAP-001` | `EVRA-DOC-005` | `WEB_ONLY` | `EVRA-DOC-005` | `TEST` | Phase 06–07 |
| `PLR-004` | `STK-004` | `UC-001` | `CAP-001` | `EVRA-DOC-005`, `006` | `WEB_ONLY` | `EVRA-DOC-006` | `TEST` | Phase 05–06 |
| `PLR-005` | `STK-004` | `UC-001` | `CAP-001` | `EVRA-DOC-006` `ASM-006` | `WEB_ONLY` | `Q-012` | `TEST` | Phase 02, 06–07 |
| `PLR-006` | `STK-004` | `UC-001` | `CAP-001` | `EVRA-DOC-005` | `WEB_ONLY` | `Q-015` | `TEST` | Phase 05–07 |
| `PLR-007` | `STK-004`, `STK-007` | `UC-001`, `UC-005` | `CAP-006` | `EVRA-DOC-005` Sec. 3.3 | `WEB_ONLY` | `EVRA-DOC-005` | `TEST` | Phase 06 |
| `PLR-008` | `STK-005` | `UC-002` | `CAP-001` | `EVRA-DOC-005` Sec. 3.4 | `NATIVE_ONLY` | `Q-001` | `DEMONSTRATION` | Phase 02, 06–07 |
| `PLR-009` | `STK-005` | `UC-002` | `CAP-001` | `EVRA-DOC-006` `CON-008` | `NATIVE_ONLY` | `CON-008`, `Q-012` | `DEMONSTRATION` | Phase 02, 06–07 |
| `PLR-010` | `STK-005` | `UC-002` | `CAP-001` | `EVRA-DOC-005` Sec. 3.4 | `NATIVE_ONLY` | `EVRA-DOC-005` | `TEST` | Phase 06 |
| `PLR-011` | `STK-005`, `STK-007` | `UC-002`, `UC-005` | `CAP-006` | `EVRA-DOC-006` Sec. 4.2 | `NATIVE_ONLY` | `EVRA-DOC-006` | `TEST` | Phase 06 |
| `PLR-012` | `STK-005` | `UC-002` | `CAP-001` | `EVRA-DOC-005`, `SRC-003` | `NATIVE_ONLY` | `Q-010`, `Q-013`, `Q-016` | `DEMONSTRATION` | Phase 02, 06–07 |
| `PLR-013` | `STK-005` | `UC-002`, `UC-007` | `CAP-001` | `EVRA-DOC-005` | `NATIVE_ONLY` | `EVRA-DOC-005` | `TEST` | Phase 06 |
| `PLR-014` | `STK-001`, `STK-002` | `UC-010` | `CAP-003` | `EVRA-DOC-005` Sec. 2.5 | `SHARED` | `Q-003` | `ANALYSIS` | Phase 02, 05–06 |
| `PLR-015` | `STK-003`–`STK-005` | `UC-001`, `UC-002` | `CAP-007` | `EVRA-DOC-005` Sec. 5.1 | `SHARED` | `Q-013` | `TEST` | Phase 05–07 |
| `PLR-016` | `STK-003`–`STK-005` | `UC-001`, `UC-002` | `CAP-004` | `EVRA-DOC-005` | `PLATFORM_ADAPTED` | `EVRA-DOC-005` | `INSPECTION` | Phase 04 |
| `PLR-017` | `STK-001`, `STK-004`, `STK-005` | `UC-001`, `UC-002` | `CAP-001`, `CAP-007` | `EVRA-DOC-005` Sec. 2.3 | `PLATFORM_ADAPTED` | `Q-002`, `Q-003`, `Q-010` | `ANALYSIS` | Phase 02, 05–06 |
| `PLR-018` | `STK-001`, `STK-002` | `UC-010`, `UC-011` | `CAP-008` | `EVRA-DOC-005` Sec. 5.2 | `SHARED` | `Q-011` | `INSPECTION` | Phase 02, 05 |

---

## 7. Accessibility Requirements Matrix (`A11Y-001`–`A11Y-020`)

| Req ID | Stakeholder(s) | Use Case(s) | Capability | Architecture Baseline | Platform | Phase 00 Decision / Open Q | Verification | Target Phase(s) |
|---|---|---|---|---|---|---|---|---|
| `A11Y-001` | `STK-004`, `STK-007` | `UC-001`, `UC-005` | `CAP-006` | `EVRA-DOC-005` Sec. 3.3 | `WEB_ONLY` | `EVRA-DOC-005` | `TEST` | Phase 04–06 |
| `A11Y-002` | `STK-004`, `STK-007` | `UC-005`, `UC-006` | `CAP-006` | `EVRA-DOC-005` Sec. 3.3 | `WEB_ONLY` | `EVRA-DOC-005` | `TEST` | Phase 04–06 |
| `A11Y-003` | `STK-004`, `STK-007` | `UC-005`, `UC-008` | `CAP-006` | `EVRA-DOC-005` Sec. 3.3 | `WEB_ONLY` | `EVRA-DOC-005` | `TEST` | Phase 04–06 |
| `A11Y-004` | `STK-004`, `STK-007` | `UC-005` | `CAP-006` | `EVRA-DOC-005` Sec. 3.3 | `WEB_ONLY` | `EVRA-DOC-005` | `TEST` | Phase 04–06 |
| `A11Y-005` | `STK-004`, `STK-006`, `STK-007` | `UC-005` | `CAP-002`, `CAP-006` | `EVRA-DOC-005` | `WEB_ONLY` | `EVRA-DOC-006` | `DEMONSTRATION` | Phase 04–06 |
| `A11Y-006` | `STK-004`, `STK-007` | `UC-005` | `CAP-006` | `EVRA-DOC-005` Sec. 3.3 | `WEB_ONLY` | `EVRA-DOC-005` | `TEST` | Phase 04–06 |
| `A11Y-007` | `STK-004`, `STK-007` | `UC-005`, `UC-006` | `CAP-006` | `EVRA-DOC-006` Sec. 4.2 | `WEB_ONLY` | `EVRA-DOC-006` | `TEST` | Phase 04–06 |
| `A11Y-008` | `STK-004`, `STK-007` | `UC-005`, `UC-006` | `CAP-006` | `EVRA-DOC-009` | `WEB_ONLY` | `EVRA-DOC-006` | `TEST` | Phase 04–06 |
| `A11Y-009` | `STK-006`, `STK-007` | `UC-004`, `UC-005` | `CAP-002`, `CAP-006` | `EVRA-DOC-006` Sec. 4.2 | `SHARED` | `EVRA-DOC-006` | `ANALYSIS` | Phase 05–06 |
| `A11Y-010` | `STK-004`, `STK-007` | `UC-005` | `CAP-006` | `EVRA-DOC-005` | `WEB_ONLY` | `EVRA-DOC-006` | `TEST` | Phase 05–06 |
| `A11Y-011` | `STK-004`, `STK-007` | `UC-005` | `CAP-006` | `EVRA-DOC-005` | `WEB_ONLY` | `EVRA-DOC-006` | `INSPECTION` | Phase 06 |
| `A11Y-012` | `STK-005`, `STK-007` | `UC-002`, `UC-005` | `CAP-006` | `EVRA-DOC-005` Sec. 3.4 | `NATIVE_ONLY` | `EVRA-DOC-006` | `TEST` | Phase 04–06 |
| `A11Y-013` | `STK-005`, `STK-007` | `UC-002`, `UC-005` | `CAP-006` | `EVRA-DOC-005` Sec. 3.4 | `NATIVE_ONLY` | `EVRA-DOC-006` | `TEST` | Phase 04–06 |
| `A11Y-014` | `STK-005`, `STK-007` | `UC-002`, `UC-005` | `CAP-006` | `EVRA-DOC-006` Sec. 4.2 | `NATIVE_ONLY` | `EVRA-DOC-006` | `TEST` | Phase 04–06 |
| `A11Y-015` | `STK-005`, `STK-007` | `UC-002`, `UC-005` | `CAP-006` | `EVRA-DOC-006` Sec. 4.2 | `NATIVE_ONLY` | `EVRA-DOC-006` | `TEST` | Phase 04–06 |
| `A11Y-016` | `STK-005`, `STK-007` | `UC-002`, `UC-005` | `CAP-006` | `EVRA-DOC-006` Sec. 4.2 | `NATIVE_ONLY` | `EVRA-DOC-006` | `INSPECTION` | Phase 04–06 |
| `A11Y-017` | `STK-005`, `STK-007` | `UC-005` | `CAP-006` | `EVRA-DOC-005` Sec. 3.4 | `NATIVE_ONLY` | `EVRA-DOC-005` | `TEST` | Phase 05–06 |
| `A11Y-018` | `STK-005`, `STK-007` | `UC-002`, `UC-005`, `UC-007` | `CAP-002`, `CAP-006` | `EVRA-DOC-006` Sec. 4.2 | `NATIVE_ONLY` | `EVRA-DOC-006` | `INSPECTION` | Phase 04–06 |
| `A11Y-019` | `STK-005`, `STK-007` | `UC-005` | `CAP-006` | `EVRA-DOC-005` Sec. 3.4 | `NATIVE_ONLY` | `EVRA-DOC-006` | `TEST` | Phase 05–06 |
| `A11Y-020` | `STK-005`, `STK-007` | `UC-005` | `CAP-006` | `EVRA-DOC-005` Sec. 3.4 | `NATIVE_ONLY` | `EVRA-DOC-006` | `TEST` | Phase 04–06 |

---

## 8. DX, Docs/Testing & Release Requirements Matrix (`DXR-001`–`014`, `DTR-001`–`014`, `RCR-001`–`010`)

| Req ID | Stakeholder(s) | Use Case(s) | Capability | Architecture Baseline | Platform | Phase 00 Decision / Open Q | Verification | Target Phase(s) |
|---|---|---|---|---|---|---|---|---|
| `DXR-001` | `STK-003`–`STK-005` | `UC-001`, `UC-002` | `CAP-007` | `EVRA-DOC-005` | `PLATFORM_ADAPTED` | `Q-001`, `Q-002` | `DEMONSTRATION` | Phase 05–07 |
| `DXR-002` | `STK-003`–`STK-005` | `UC-001`, `UC-002` | `CAP-007` | `EVRA-DOC-009` | `SHARED` | `Q-002`, `Q-010` | `INSPECTION` | Phase 02, 05–07 |
| `DXR-003` | `STK-003` | `UC-001`, `UC-002` | `CAP-007` | `EVRA-DOC-005` Sec. 5.1 | `SHARED` | `EVRA-DOC-005` | `TEST` | Phase 05–07 |
| `DXR-004` | `STK-003` | `UC-001`, `UC-002` | `CAP-007` | `EVRA-DOC-005` Sec. 5.1 | `SHARED` | `Q-013` | `TEST` | Phase 05–07 |
| `DXR-005` | `STK-003` | `UC-001`, `UC-002` | `CAP-007` | `EVRA-DOC-002` Sec. 6 | `SHARED` | `EVRA-DOC-002` | `INSPECTION` | Phase 06 |
| `DXR-006` | `STK-003`, `STK-008` | `UC-001`, `UC-002` | `CAP-008` | `EVRA-DOC-002` Sec. 6 | `SHARED` | `EVRA-DOC-002` | `INSPECTION` | Phase 06–07 |
| `DXR-007` | `STK-003`, `STK-008` | `UC-001`, `UC-002` | `CAP-008` | `EVRA-DOC-008` | `PLATFORM_ADAPTED` | `EVRA-DOC-008` | `TEST` | Phase 06–07 |
| `DXR-008` | `STK-003`, `STK-008` | `UC-003`, `UC-006` | `CAP-007` | `EVRA-DOC-002` | `SHARED` | `EVRA-DOC-002` | `TEST` | Phase 05–06 |
| `DXR-009` | `STK-003`, `STK-006` | `UC-004`, `UC-009` | `CAP-005`, `CAP-007` | `EVRA-DOC-002` Sec. 5 | `PLATFORM_ADAPTED` | `EVRA-DOC-002` | `DEMONSTRATION` | Phase 06–07 |
| `DXR-010` | `STK-004`, `STK-005` | `UC-001`, `UC-002` | `CAP-007` | `EVRA-DOC-005` | `PLATFORM_ADAPTED` | `Q-012` | `DEMONSTRATION` | Phase 06–07 |
| `DXR-011` | `STK-002`, `STK-008` | `UC-010` | `CAP-008` | `EVRA-DOC-008` | `SHARED` | `EVRA-DOC-008` | `DEMONSTRATION` | Phase 05–06 |
| `DXR-012` | `STK-001`, `STK-002` | `UC-010` | `CAP-007`, `CAP-008` | `EVRA-DOC-005` Sec. 5.2 | `SHARED` | `Q-016` | `DEMONSTRATION` | Phase 05–06 |
| `DXR-013` | `STK-001`, `STK-003` | `UC-011` | `CAP-007`, `CAP-008` | `EVRA-DOC-002` Sec. 8 | `SHARED` | `EVRA-DOC-002` | `INSPECTION` | Phase 07 |
| `DXR-014` | `STK-004`, `STK-005`, `STK-008` | `UC-001`, `UC-002` | `CAP-008` | `EVRA-DOC-005`, `009` | `PLATFORM_ADAPTED` | `Q-012`, `Q-014` | `INSPECTION` | Phase 06–07 |
| `DTR-001` | `STK-003`, `STK-008` | `UC-001`, `UC-010` | `CAP-008` | `EVRA-DOC-008` | `SHARED` | `EVRA-DOC-008` | `INSPECTION` | Phase 04, 06 |
| `DTR-002` | `STK-003`, `STK-008` | `UC-001`, `UC-002` | `CAP-008` | `EVRA-DOC-008` | `SHARED` | `SRC-002`, `SRC-003` | `INSPECTION` | Phase 06 |
| `DTR-003` | `STK-003`, `STK-008` | `UC-001`, `UC-002` | `CAP-008` | `EVRA-DOC-008` | `PLATFORM_ADAPTED` | `SRC-002`, `SRC-003` | `TEST` | Phase 06 |
| `DTR-004` | `STK-007`, `STK-008` | `UC-005` | `CAP-006`, `CAP-008` | `EVRA-DOC-006` | `PLATFORM_ADAPTED` | `EVRA-DOC-006` | `INSPECTION` | Phase 04, 06 |
| `DTR-005` | `STK-004`, `STK-005`, `STK-008` | `UC-001`, `UC-002` | `CAP-008` | `EVRA-DOC-005` | `PLATFORM_ADAPTED` | `EVRA-DOC-005` | `INSPECTION` | Phase 04, 06 |
| `DTR-006` | `STK-006`, `STK-008` | `UC-004` | `CAP-002`, `CAP-008` | `EVRA-DOC-005` Sec. 5.3 | `PLATFORM_ADAPTED` | `Q-015` | `INSPECTION` | Phase 05–06 |
| `DTR-007` | `STK-003`, `STK-008` | `UC-011` | `CAP-008` | `EVRA-DOC-002` Sec. 8 | `SHARED` | `EVRA-DOC-002` | `INSPECTION` | Phase 07 |
| `DTR-008` | `STK-001`, `STK-002`, `STK-007` | `UC-010` | `CAP-008` | `EVRA-DOC-005` Sec. 4 | `SHARED` | `Q-017` | `INSPECTION` | Phase 02, 06 |
| `DTR-009` | `STK-002`, `STK-007` | `UC-010` | `CAP-008` | `EVRA-DOC-005` Sec. 3.1 | `SHARED` | `Q-017` | `TEST` | Phase 05–06 |
| `DTR-010` | `STK-002`, `STK-007` | `UC-010` | `CAP-008` | `EVRA-DOC-005` | `PLATFORM_ADAPTED` | `Q-017` | `TEST` | Phase 06 |
| `DTR-011` | `STK-007` | `UC-005`, `UC-010` | `CAP-006`, `CAP-008` | `EVRA-DOC-006` Sec. 4.2 | `PLATFORM_ADAPTED` | `Q-017` | `TEST` | Phase 06 |
| `DTR-012` | `STK-006`, `STK-007` | `UC-004`, `UC-010` | `CAP-008` | `SRC-003` L236 | `PLATFORM_ADAPTED` | `Q-017` | `DEMONSTRATION` | Phase 06 |
| `DTR-013` | `STK-001`, `STK-004`, `STK-005` | `UC-001`, `UC-002` | `CAP-001`, `CAP-008` | `EVRA-DOC-005` Sec. 2.5 | `PLATFORM_ADAPTED` | `Q-012`, `Q-016` | `TEST` | Phase 06–07 |
| `DTR-014` | `STK-001` | `UC-011` | `CAP-008` | `EVRA-DOC-008` Sec. 9.2 | `SHARED` | `EVRA-DOC-008` | `INSPECTION` | Phase 06–08 |
| `RCR-001` | `STK-001`, `STK-003` | `UC-011` | `CAP-008` | `EVRA-DOC-002` Sec. 8 | `SHARED` | `EVRA-DOC-002` | `INSPECTION` | Phase 07 |
| `RCR-002` | `STK-001`, `STK-003` | `UC-011` | `CAP-004`, `CAP-007` | `EVRA-DOC-002` | `SHARED` | `EVRA-DOC-002` | `ANALYSIS` | Phase 07 |
| `RCR-003` | `STK-001`, `STK-003` | `UC-011` | `CAP-008` | `EVRA-DOC-008` | `SHARED` | `EVRA-DOC-008` | `INSPECTION` | Phase 07 |
| `RCR-004` | `STK-001`, `STK-003` | `UC-011` | `CAP-007`, `CAP-008` | `EVRA-DOC-002` | `SHARED` | `EVRA-DOC-002` | `INSPECTION` | Phase 07 |
| `RCR-005` | `STK-001`, `STK-003`, `STK-008` | `UC-011` | `CAP-008` | `EVRA-DOC-002` Sec. 8 | `SHARED` | `EVRA-DOC-002` | `INSPECTION` | Phase 07 |
| `RCR-006` | `STK-001`, `STK-008` | `UC-011` | `CAP-008` | `EVRA-DOC-008` | `SHARED` | `EVRA-DOC-008` | `INSPECTION` | Phase 07 |
| `RCR-007` | `STK-001`, `STK-003` | `UC-001`, `UC-002`, `UC-011` | `CAP-007` | `EVRA-DOC-005`, `006` | `PLATFORM_ADAPTED` | `Q-009`, `Q-010`, `Q-013`, `Q-014` | `INSPECTION` | Phase 05–07 |
| `RCR-008` | `STK-001`, `STK-003`–`STK-005` | `UC-001`, `UC-002`, `UC-011` | `CAP-001` | `EVRA-DOC-005` | `PLATFORM_ADAPTED` | `Q-001`, `Q-011`, `Q-012` | `INSPECTION` | Phase 06–07 |
| `RCR-009` | `STK-001` | `UC-011` | `CAP-008` | `EVRA-DOC-008` Sec. 9.2 | `SHARED` | `EVRA-DOC-008` | `TEST` | Phase 07–08 |
| `RCR-010` | `STK-001`, `STK-003` | `UC-011` | `CAP-008` | `EVRA-DOC-002` | `SHARED` | `EVRA-DOC-002` | `INSPECTION` | Phase 07 |
