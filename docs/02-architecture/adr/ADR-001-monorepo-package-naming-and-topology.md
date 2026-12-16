# EVRA-ADR-001 — Monorepo Package Naming and Topology

| Field | Value |
|---|---|
| **ADR Identifier** | `EVRA-ADR-001` |
| **Title** | Monorepo Package Naming (`@evra-ui/*`) and Consolidated 7-Package Topology (with 8-Package Alternative) |
| **Status** | `ACCEPTED` |
| **Date** | `2026-12-16` |
| **Version** | `1.1.0` *(Phase 02.2 Refinement)* |

---

## 1. Context
Phase 00 (`EVRA-DOC-005`, `EVRA-DOC-006`) established a `pnpm` + `Turborepo` TypeScript monorepo supporting React/Next.js and React Native/Expo while rejecting auto-adoption of `SRC-002`'s historical `@ez-ui/*` naming (`CONF-003`) and deferring final package boundaries from `SRC-002` (4 web-only packages) vs. `SRC-003` Sec. 11 (13 candidate packages) (`Q-002`, `Q-003`, `Q-004`). Phase 02.1 audit (`FND-004`, `COR-004`) identified unnecessary coupling between `@evra-ui/core` and `tokens`/`theme`, plus justification gaps around publishing a thin standalone `@evra-ui/headless-native` vs. consolidating zero-style React Native primitives under `@evra-ui/native/headless`.

## 2. Problem Statement
What official npm scope, package granularity, and internal dependency boundaries should EVRA UI adopt so shared state/contracts carry zero theme or platform overhead (`FR-042` `PROPOSED`), Web and Native runtimes stay strictly isolated, and micro-package proliferation is avoided?

## 3. Decision Drivers
* Enforce `pnpm` and TypeScript compile-time isolation between Shared, Web, and Native targets (`PLR-014`, `PLR-017`).
* Guarantee `@evra-ui/core` carries zero `@evra-ui/tokens` or `@evra-ui/theme` dependencies so pure behavioral hooks carry minimal bundle weight (`FR-042` `PROPOSED`).
* Allow consumers to install tokens, icons, or unstyled headless primitives without pulling styled UI bundles (`NFR-018`).
* Avoid excessive package proliferation (`SRC-003` L830) and prevent circular dependencies (`NFR-005`).
* Replace unaligned `@ez-ui/*` names (`Q-002`).

## 4. Considered Options
* **Option A — 4 Web-Only Packages (`SRC-002`: `@ez-ui/react`, `theme`, `styles`, `icons`):** Omits React Native, mixes DOM CSS into theme/styles, retains unapproved `@ez-ui` scope.
* **Option B — 13-Package Blueprint (`SRC-003` Sec. 11):** Splits `types`, `core`, `tokens`, `theme`, `theme-web`, `theme-native`, `component-registry`, `react`, `native`, `react-primitives`, `native-primitives`, `icons`, `testing` into 13 crates, multiplying release churn.
* **Option C — Consolidated 7-Package Public Architecture (`@evra-ui/*`, Recommended Baseline):** Publishes `@evra-ui/tokens`, `@evra-ui/theme`, `@evra-ui/core` (**zero EVRA deps**), `@evra-ui/headless-web`, `@evra-ui/react`, `@evra-ui/native` (exposing an isolated, zero-style `@evra-ui/native/headless` subpath depending solely on `@evra-ui/core` + `react-native`), and `@evra-ui/icons` (`react-native-svg` declared optional via `peerDependenciesMeta`), plus workspace-private `internal/` and `tooling/` packages.
* **Option D — 8-Package Split (`@evra-ui/headless-native` Standalone Package):** Keeps every package above plus a dedicated `@evra-ui/headless-native` npm package (also with zero `tokens`/`theme` dependencies in `@evra-ui/core`).

## 5. Accepted Decision *(Maintainer Approved — `Ezhil`, `2026-12-16`)*
**Accepted Decision: Option C — Adopt `@evra-ui/*` naming scope, enforce zero EVRA dependencies inside `@evra-ui/core`, and adopt the 7-package topology consolidating native headless isolation at `@evra-ui/native/headless` (with Option D tracked transparently if standalone RN headless installs warrant a separate npm manifest).**

## 6. Rationale
Decoupling `@evra-ui/core` from `@evra-ui/tokens` and `@evra-ui/theme` makes `core` a pure Layer-0 foundation (`contracts/`, `state/`, `algorithms/`). Unlike DOM/ARIA focus management (`@evra-ui/headless-web`, widely reused independently on Web without EVRA styling), React Native headless behavior (`Pressable`, `hitSlop`, `Modal` `onRequestClose`, `AccessibilityInfo`) is tight enough to host cleanly under `@evra-ui/native/headless` (`Option C`) with identical code-splitting guarantees (`package.json` `"exports"` subpath isolation and zero `tokens`/`theme` imports).

## 7. Advantages
* Enforces Shared vs. Web vs. Native boundaries at `pnpm` and `tsconfig` compiler levels (`PLR-014`, `PLR-017`).
* Zero `tokens`/`theme` bloat in `@evra-ui/core`, enabling lightweight `FR-042` state hook consumption.
* Eliminates a near-empty 8th npm publish pipeline step (`@evra-ui/headless-native`) while keeping `@evra-ui/native/headless` tree-shakeable.
* Optional `react-native-svg` peer (`peerDependenciesMeta`) keeps Web icon consumers free of native dependencies (`CBR-013`).

## 8. Disadvantages
* React Native consumers wanting only EVRA native headless hooks still resolve `@evra-ui/native/headless` through `@evra-ui/native`'s package install (mitigated via `"exports"` subpath isolation and `"sideEffects": false` tree-shaking; easily promoted to Option D before `1.0.0` if community demand justifies it).
* Multi-package coordination across 7 manifests requires `Changesets` automation (`EVRA-ADR-011`).

## 9. Consequences
* All Phase 02 architecture documents (`EVRA-DOC-042`, `EVRA-DOC-043`, `EVRA-DOC-044`, `EVRA-DOC-046`, `EVRA-DOC-047`) reflect decoupled `@evra-ui/core` (`0` EVRA deps) and the Option C 7-package model (noting Option D alternative).
* `docs/05-foundation/` scaffolding will instantiate `packages/{tokens,theme,core,headless-web,react,native,icons}` after Maintainer approval of this ADR.

## 10. Alternatives Rejected
* **Option A (`@ez-ui/*` 4-package layout):** Incompatible with React Native/Expo target and EVRA UI branding (`Q-002`, `Q-004`).
* **Option B (13-package split):** Unjustified micro-package proliferation (`SRC-003` L830).
* *(Option D remains a viable fallback alternative if the Maintainer prefers standalone npm publication of `@evra-ui/headless-native`.)*

## 11. Related Requirements
* **Directly Addressed:** `FR-005` (`APPROVED`), `FR-046` (`APPROVED`), `FR-048` (`APPROVED`), `NFR-005` (`APPROVED`), `PLR-014` (`APPROVED`), `PLR-017` (`APPROVED`), `DXR-002` (`APPROVED`).
* **Supporting:** `FR-003` (`APPROVED`), `FR-009` (`APPROVED`), `FR-039` (`APPROVED`), `NFR-015` (`TARGET_PENDING`), `NFR-017` (`TARGET_PENDING`), `NFR-018` (`APPROVED`), `DXR-001` (`APPROVED`).
* **Related:** `FR-042` (`PROPOSED`), `CBR-013` (`APPROVED`), `RCR-007` (`APPROVED`).

## 12. Related Open Questions
* `Q-002` (Official package scope `@evra-ui/*`), `Q-003` (Shared vs. Web vs. Native package boundaries), `Q-004` (Monorepo library topology).

## 13. Related Architecture Documents
* [05-MONOREPO-AND-TOOLING-ARCHITECTURE.md](../05-MONOREPO-AND-TOOLING-ARCHITECTURE.md) (`EVRA-DOC-041`)
* [06-PACKAGE-ARCHITECTURE.md](../06-PACKAGE-ARCHITECTURE.md) (`EVRA-DOC-042`)
* [07-PACKAGE-DEPENDENCY-AND-BOUNDARY-RULES.md](../07-PACKAGE-DEPENDENCY-AND-BOUNDARY-RULES.md) (`EVRA-DOC-043`)
* [08-SHARED-FOUNDATION-ARCHITECTURE.md](../08-SHARED-FOUNDATION-ARCHITECTURE.md) (`EVRA-DOC-044`)

## 14. Validation Criteria
* Acyclic package dependency graph check verifies `0` cycles and `0` imports from `@evra-ui/core` into `@evra-ui/tokens` or `@evra-ui/theme`.
* `@evra-ui/native/headless` build graph verification confirms zero `@evra-ui/tokens` / `@evra-ui/theme` / `StyleSheet` style bundle inclusion.
* `pnpm pack` verifies `@evra-ui/icons` declares `react-native-svg` strictly in `peerDependenciesMeta` (`optional: true`).

## 15. Review History
* `2026-12-16` — `1.0.0` (`PROPOSED`): Authored in Phase 02 proposing 8-package `@evra-ui/*` topology.
* `2026-12-16` — `1.1.0` (`PROPOSED`): Refined in Phase 02.2 (`COR-004` / `FND-004`, `COR-007` / `FND-007`) to decouple `@evra-ui/core` (`0` EVRA deps), evaluate Option C (7-package `@evra-ui/native/headless` subpath) over Option D, and standardize 20-element ADR format.
* `2026-12-16` — `1.1.0` (`ACCEPTED`): Explicitly **`ACCEPTED`** by Maintainer (`Ezhil`, Phase 02.3 ruling) locking the 7-package architecture and Native headless isolation through `@evra-ui/native/headless`.

## 16. Supersession Information
* Supersedes `SRC-002`'s provisional `@ez-ui/*` naming (`CONF-003`). Status: `ACCEPTED` (`2026-12-16` — `Ezhil`).
