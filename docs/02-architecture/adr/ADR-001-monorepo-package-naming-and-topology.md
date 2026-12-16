# EVRA-ADR-001 — Monorepo Package Naming and Topology

| Field | Value |
|---|---|
| **ADR Identifier** | `EVRA-ADR-001` |
| **Title** | Monorepo Package Naming (`@evra-ui/*`) and 8-Package Topology |
| **Status** | `PROPOSED` |
| **Date** | `2026-12-16` |
| **Related Requirements** | `FR-003`, `FR-005`, `FR-009`, `FR-039`, `FR-046`–`048`, `NFR-005`, `NFR-015`, `NFR-017`–`018`, `PLR-014`, `PLR-017`, `DXR-001`–`002` |
| **Related Open Questions** | `Q-002`, `Q-003`, `Q-004` |
| **Related Architecture Documents** | [05-MONOREPO-AND-TOOLING-ARCHITECTURE.md](../05-MONOREPO-AND-TOOLING-ARCHITECTURE.md), [06-PACKAGE-ARCHITECTURE.md](../06-PACKAGE-ARCHITECTURE.md), [07-PACKAGE-DEPENDENCY-AND-BOUNDARY-RULES.md](../07-PACKAGE-DEPENDENCY-AND-BOUNDARY-RULES.md) |

---

## 1. Context
Phase 00 (`EVRA-DOC-005`, `EVRA-DOC-006`) established a `pnpm` + `Turborepo` TypeScript monorepo supporting React/Next.js and React Native/Expo while rejecting auto-adoption of `SRC-002`'s historical `@ez-ui/*` naming (`CONF-003`) and deferring final package boundaries from `SRC-002` (4 web-only packages) vs. `SRC-003` Sec. 11 (13 candidate packages) (`Q-002`, `Q-003`, `Q-004`).

## 2. Problem Statement
What official npm scope, package granularity, and workspace folder boundaries should EVRA UI adopt so shared foundations stay isolated from DOM/RN runtimes without creating unnecessary micro-package fragmentation?

## 3. Decision Drivers
* Enforce `pnpm` and TypeScript compile-time isolation between Shared, Web, and Native targets (`PLR-014`, `PLR-017`).
* Allow consumers to install icons, tokens, or headless primitives independently without pulling styled component suites (`NFR-018`).
* Avoid excessive package proliferation (`SRC-003` L830) and circular dependencies (`NFR-005`).
* Replace unaligned `@ez-ui/*` names (`Q-002`).

## 4. Considered Options
* **Option A — 4 Web-Only Packages (`SRC-002`: `@ez-ui/react`, `theme`, `styles`, `icons`):** Omits React Native, mixes DOM CSS into theme/styles, retains unapproved `@ez-ui` scope.
* **Option B — 13-Package Blueprint (`SRC-003` Sec. 11):** Separates `types`, `core`, `tokens`, `theme`, `theme-web`, `theme-native`, `component-registry`, `react`, `native`, `react-primitives`, `native-primitives`, `icons`, `testing` into 13 published/internal crates, adding high release and type-churn overhead.
* **Option C — Pragmatic 8-Package Public Architecture (`@evra-ui/*`) + Workspace-Private `internal/` & `tooling/`:** Publishes `@evra-ui/tokens`, `@evra-ui/theme`, `@evra-ui/core`, `@evra-ui/headless-web`, `@evra-ui/headless-native`, `@evra-ui/react`, `@evra-ui/native`, and `@evra-ui/icons`, while keeping `testing`, shared `tsconfig`/lint tooling, and demo/docs apps private.

## 5. Decision *(Proposed — Awaiting Maintainer Ruling)*
**Proposed Recommendation: Option C — Adopt `@evra-ui/*` naming scope and the 8-package public topology.**

## 6. Rationale
Option C directly encodes EVRA UI's approved architecture boundary (`Shared Foundation -> Headless Platform Adapters -> Platform Styled UI`) in `pnpm`'s dependency graph: folding `types` into `core`, folding web/native theme delivery into `react`/`native`, and keeping `component-registry` as workspace docs/metadata avoids 5 redundant micro-packages while eliminating `@ez-ui/*` naming debt (`CONF-003`).

## 7. Advantages & Disadvantages
* **Advantages:** Enforces DOM/RN separation at package manager & TS `lib` boundaries; enables standalone `@evra-ui/tokens`, `@evra-ui/icons`, or headless installs (`NFR-018`); fewer manifests to build and publish than Option B.
* **Disadvantages:** Slightly more inter-package release coordination than a single monolithic package (mitigated via Changesets in `ADR-011`).

## 8. Consequences
* All architectural designs reference `@evra-ui/*` provisionally pending Maintainer acceptance of this ADR.
* `docs/05-foundation/` / Phase 05 scaffolding will create `packages/{tokens,theme,core,headless-web,headless-native,react,native,icons}` only after this ADR is approved.

## 9. Alternatives Rejected
* **Option A (`@ez-ui/*` 4-package layout):** Incompatible with React Native/Expo target and EVRA UI branding (`Q-002`, `Q-004`).
* **Option B (13-package split):** Unjustified package explosion (`SRC-003` L830).

## 10. Review / Supersession History
* `2026-12-16` — `1.0.0` (`PROPOSED`): Authored in Phase 02 for Maintainer review; supersedes `CONF-003` provisional naming upon approval.
