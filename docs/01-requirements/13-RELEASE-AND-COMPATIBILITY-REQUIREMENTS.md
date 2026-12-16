# Release and Compatibility Requirements

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-026` |
| **Title** | Release and Compatibility Requirements |
| **Version** | `1.2.0` |
| **Status** | `APPROVED` |
| **Approved Date** | `2026-12-16` |
| **Approved By** | `Ezhil` |
| **Owner** | Release Engineering Lead & Maintainer |
| **Created Date** | `2026-12-16` |
| **Updated Date** | `2026-12-16` |
| **Purpose** | Define requirements (`RCR-001`–`RCR-010`) for semantic versioning, backward compatibility, breaking changes, deprecation, migration, release notes, distribution outputs, platform compatibility, release validation, and support policy. |
| **Scope** | Release governance and consumer compatibility commitments; excludes Phase 02/05 CI publishing scripts and concrete bundler configuration. |
| **Related Documents** | [08-NON-FUNCTIONAL-REQUIREMENTS.md](./08-NON-FUNCTIONAL-REQUIREMENTS.md), [09-PLATFORM-AND-COMPATIBILITY-REQUIREMENTS.md](./09-PLATFORM-AND-COMPATIBILITY-REQUIREMENTS.md), [12-DOCUMENTATION-AND-TESTING-REQUIREMENTS.md](./12-DOCUMENTATION-AND-TESTING-REQUIREMENTS.md), [14-REQUIREMENTS-TRACEABILITY-MATRIX.md](./14-REQUIREMENTS-TRACEABILITY-MATRIX.md) |

---

## 1. Release Scope Guardrail

No packages are published or configured in Phase 01. These requirements establish the quality and compatibility contract that Phase 02 ADRs and Phase 06/07 release pipelines must satisfy.

---

## 2. Release & Compatibility Requirements (`RCR-001`–`RCR-010`)

| ID | Area | Requirement Statement | Origin | Priority | Platform | Dependencies | Acceptance Criteria | Verification | Status |
|---|---|---|---|---|---|---|---|---|---|
| `RCR-001` | **Semantic Versioning (`SemVer`)** | All published EVRA UI packages MUST follow Semantic Versioning (`MAJOR.MINOR.PATCH`), separating pre-`1.0.0` experimental releases clearly from `>= 1.0.0` stable API guarantees. | `APPROVED_PROJECT_BASELINE` (`EVRA-DOC-002` Sec. 8) | `P0` | `SHARED` | `NFR-029` | Release notes and package versions adhere strictly to SemVer rules on every release. | `INSPECTION` | `APPROVED` |
| `RCR-002` | **Backward Compatibility Within Major Versions** | Minor (`0.X.0` post-1.0) and patch (`0.0.X`) releases MUST preserve backward compatibility across shared public TypeScript types/props/behavior and platform styling contracts (web `--evra-*` CSS variable names and native theme schema keys). | `ENGINEERING_RECOMMENDATION` | `P0` | `PLATFORM_ADAPTED` | `RCR-001`, `FR-005` | Public API & platform theme-contract diff check detects `0` unintended breaking changes in minor/patch releases (`NFR-030`). | `ANALYSIS` | `APPROVED` |
| `RCR-003` | **Explicit Breaking Change Policy** | Breaking changes (removing props, altering required defaults, dropping a supported React/RN/Node floor) MUST occur only in `MAJOR` releases (or documented pre-1.0 minor increments) with explicit maintainer approval. | `ENGINEERING_RECOMMENDATION` | `P0` | `SHARED` | `RCR-001`, `EVRA-DOC-008` | Breaking changes are tagged, documented in release notes, and approved before release. | `INSPECTION` | `APPROVED` |
| `RCR-004` | **Formal Deprecation Window** | Public APIs slated for removal SHOULD first be marked `@deprecated` in TypeScript JSDoc and emit optional development-mode console warnings for at least one minor release cycle prior to major-version removal; urgent security/safety removals MAY bypass a multi-minor window with maintainer approval. | `ENGINEERING_RECOMMENDATION` | `P1` | `SHARED` | `RCR-003`, `DXR-013` | Deprecated APIs carry `@deprecated` annotations pointing to replacement APIs prior to removal. | `INSPECTION` | `PROPOSED` |
| `RCR-005` | **Migration Documentation** | Every breaking change MUST include step-by-step migration instructions showing deprecated/removed usage alongside updated replacement patterns (`DTR-007`). | `APPROVED_PROJECT_BASELINE` (`EVRA-DOC-002` Sec. 8) | `P1` | `SHARED` | `DTR-007`, `RCR-003` | Release checklist blocks major release publication until migration guide is reviewed. | `INSPECTION` | `APPROVED` |
| `RCR-006` | **Structured Release Notes (`CHANGELOG`)** | Every published release MUST publish clear, categorized release notes (`Added`, `Changed`, `Deprecated`, `Fixed`, `Breaking Changes`) linked to affected packages/components. | `ENGINEERING_RECOMMENDATION` | `P1` | `SHARED` | `DTR-014` | Release artifacts include updated `CHANGELOG` entries verified against merged PRs/tasks. | `INSPECTION` | `APPROVED` |
| `RCR-007` | **Verified Package Distribution Artifacts** | Published tarballs MUST include compiled JS, `.d.ts` declarations, required CSS outputs (web), accurate public entry metadata (`Q-010`, `Q-013`), `peerDependencies`, and MIT `LICENSE` without leaking internal test/doc clutter. | `SOURCE_MATERIAL` (`SRC-002` Sec. 8; `EVRA-DOC-005`) | `P0` | `PLATFORM_ADAPTED` | `FR-046`, `Q-009`, `Q-010`, `Q-013`, `Q-014` | Packed tarball inspection (`npm/pnpm pack` dry-run in Phase 05+) confirms exact expected distributable files. | `INSPECTION` | `APPROVED` |
| `RCR-008` | **Synchronized Platform Compatibility Matrix** | Each release MUST publish an up-to-date compatibility matrix listing verified versions of React, Next.js, React Native, Expo, and Node.js (`NFR-011`). | `APPROVED_PROJECT_BASELINE` (`EVRA-DOC-005`) | `P1` | `PLATFORM_ADAPTED` | `NFR-011`, `PLR-018`, `Q-001`, `Q-011`, `Q-012` | Release docs state exact tested framework compatibility ranges matching CI smoke runs. | `INSPECTION` | `APPROVED` |
| `RCR-009` | **Pre-Release Validation Gate** | Releases MUST pass full monorepo build, typecheck, lint, unit/interaction/a11y tests, license audit, and packed consumer smoke checks before registry publication (`DTR-014`). | `APPROVED_PROJECT_BASELINE` (`EVRA-DOC-008`) | `P0` | `SHARED` | `DTR-013`, `DTR-014`, `NFR-014` | Release gate logs show `100%` pass status across all required CI verification jobs. | `TEST` | `APPROVED` |
| `RCR-010` | **Published Version Support Policy** | EVRA UI SHOULD document a clear support policy defining bug-fix/security maintenance expectations for the latest major release line and any supported LTS/previous major lines; pre-1.0 releases MAY follow latest-only maintenance. | `ENGINEERING_RECOMMENDATION` | `P2` | `SHARED` | `RCR-001`, `NFR-014` | Support policy document published alongside repository governance prior to `1.0.0` GA. | `INSPECTION` | `PROPOSED` |
