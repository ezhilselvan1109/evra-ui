# Requirements Acceptance Criteria

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-028` |
| **Title** | Requirements Acceptance Criteria |
| **Version** | `1.0.0` |
| **Status** | `IN_REVIEW` |
| **Owner** | QA Lead & Requirements Engineering Lead |
| **Created Date** | `2026-12-16` |
| **Updated Date** | `2026-12-16` |
| **Purpose** | Define objective acceptance criteria governing Phase 01 requirements completeness, testability, consistency, traceability, platform/accessibility/priority coverage, dependency handling, and maintainer approval. |
| **Scope** | Acceptance gates for `EVRA-DOC-014` through `EVRA-DOC-030` prior to Phase 02 transition. |
| **Related Documents** | [01-PHASE-01-OVERVIEW.md](./01-PHASE-01-OVERVIEW.md), [14-REQUIREMENTS-TRACEABILITY-MATRIX.md](./14-REQUIREMENTS-TRACEABILITY-MATRIX.md), [16-PHASE-01-VALIDATION-REPORT.md](./16-PHASE-01-VALIDATION-REPORT.md), [17-PHASE-01-COMPLETION-AND-REVIEW-REPORT.md](./17-PHASE-01-COMPLETION-AND-REVIEW-REPORT.md) |

---

## 1. Phase 01 Baseline Acceptance Matrix

| Criterion ID | Acceptance Dimension | Measurable Pass Condition | Verification Method |
|---|---|---|---|
| `AC-001` | **Requirement Completeness** | All 17 planned deliverables (`EVRA-DOC-014`–`030`) exist under `docs/01-requirements/` covering Foundation, Functional (`FR`), API (`CBR`), Theme (`TSR`), Non-Functional (`NFR`), Platform (`PLR`), Accessibility (`A11Y`), DX (`DXR`), Docs/Testing (`DTR`), Release (`RCR`), and Traceability/Review. | Automated file & section inventory |
| `AC-002` | **Atomicity & Unique Identification** | 100% of requirements have globally unique, non-duplicated IDs across all families (`186` unique IDs total) without merging unrelated concerns into one ID. | Automated ID uniqueness check |
| `AC-003` | **Testability & Non-Vagueness** | 100% of requirements use unambiguous normative language (`MUST`/`SHOULD`/`MAY`), define concrete acceptance criteria, specify a valid verification method (`INSPECTION`/`ANALYSIS`/`TEST`/`DEMONSTRATION`), and mark unknown numeric targets `TARGET_PENDING` instead of inventing benchmarks. | Automated field completeness + manual quality review |
| `AC-004` | **Cross-Document Consistency** | Zero contradictions with Phase 00 approved baseline (`EVRA-DOC-005`, `008`, `009`) and `Q-005` (`APPROVED` Phase 03 `M1` deferral); taxonomy remains explicitly `BLOCKED` / not validated. | Cross-review against Phase 00 baselines |
| `AC-005` | **Complete Bidirectional Traceability** | 100% of `186` requirements appear in [14-REQUIREMENTS-TRACEABILITY-MATRIX.md](./14-REQUIREMENTS-TRACEABILITY-MATRIX.md) with valid Origin, Stakeholder, Use Case, Capability, Platform, Verification Method, and Target Phase (`0` orphaned requirements). | Automated 1-to-1 matrix reconciliation script |
| `AC-006` | **Platform Coverage** | Every requirement specifies one valid parity tag (`SHARED`, `WEB_ONLY`, `NATIVE_ONLY`, `PLATFORM_ADAPTED`, or `NOT_APPLICABLE`), explicitly preserving web vs. native runtime isolation. | Automated platform-tag validation |
| `AC-007` | **Accessibility Coverage** | Separate Web (`A11Y-001`–`011`) and Native (`A11Y-012`–`020`) requirements cover semantic HTML, WAI-ARIA, keyboard, focus, contrast, reduced motion, VoiceOver, TalkBack, touch targets, and dynamic scaling without claiming certification. | Inspection of `EVRA-DOC-023` & traceability matrix |
| `AC-008` | **Priority & Status Hygiene** | Every requirement uses valid priority (`P0`–`P3`) and valid non-self-approved status (`PROPOSED`, `UNDER_REVIEW`, or `DEFERRED`); all `17` Phase 01 documents retain `Status: IN_REVIEW`. | Automated metadata & status scan |
| `AC-009` | **Unresolved Decision Handling** | Open Phase 00 questions (`Q-001`–`Q-004`, `Q-006`–`Q-021`) are explicitly linked as dependencies rather than silently resolved; no package names, bundlers, or test tools are prematurely finalized. | Dependency audit across `EVRA-DOC-018`–`027` |
| `AC-010` | **Phase Isolation & Git Safety** | Zero implementation files (`package.json`, `pnpm-workspace.yaml`, `turbo.json`, `tsconfig.json`, `.ts`, `.tsx`, `.css`), zero edits to Phase 00 docs/`docs/resource/`/`README.md`/`LICENSE`, and zero unauthorized commits/pushes. | `git status` & recursive workspace scan |
| `AC-011` | **Maintainer Approval Criteria** | Maintainer reviews `17-PHASE-01-COMPLETION-AND-REVIEW-REPORT.md` (`EVRA-DOC-030`), rules on Phase 01 open decisions/risks, and provides explicit `MANUAL` approval before transitioning `EVRA-DOC-014`–`030` to `APPROVED` and starting Phase 02. | Explicit maintainer sign-off |
