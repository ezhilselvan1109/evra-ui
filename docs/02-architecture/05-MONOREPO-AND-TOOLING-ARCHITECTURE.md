# Monorepo and Tooling Architecture

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-041` |
| **Title** | Monorepo and Tooling Architecture |
| **Version** | `1.4.0` |
| **Status** | `APPROVED` |
| **Owner** | Monorepo & Build Architect |
| **Reviewer** | Maintainer (`Ezhil` — Approved `2026-12-17`) |
| **Created Date** | `2026-12-16` |
| **Updated Date** | `2026-12-17` |
| **Purpose** | Define the EVRA UI monorepo directory layout, `pnpm` workspace configuration, `Turborepo` task orchestration graph, dependency governance, local contributor workflows, and CI execution boundaries. |
| **Scope** | Repository topology, workspace tooling, and incremental build/test orchestration (`Q-002`, `Q-003`, `Q-006`, `Q-011`, `Q-016`); excludes creating actual `package.json`, `pnpm-workspace.yaml`, or `turbo.json` files during Phase 02. |
| **Related Documents** | [04-ARCHITECTURE-BASELINE.md](../00-overview/04-ARCHITECTURE-BASELINE.md), [04-HIGH-LEVEL-SYSTEM-ARCHITECTURE.md](./04-HIGH-LEVEL-SYSTEM-ARCHITECTURE.md), [06-PACKAGE-ARCHITECTURE.md](./06-PACKAGE-ARCHITECTURE.md), [07-PACKAGE-DEPENDENCY-AND-BOUNDARY-RULES.md](./07-PACKAGE-DEPENDENCY-AND-BOUNDARY-RULES.md), [ADR-001](./adr/ADR-001-monorepo-package-naming-and-topology.md) |
| **Related Requirements** | `FR-047`, `NFR-005`, `NFR-009`, `NFR-014`, `PLR-018`, `DXR-011`, `DXR-012`, `DTR-014`, `RCR-009` |

---

## 1. Approved Foundation vs. Proposed Monorepo Design

* **Approved Baseline (`EVRA-DOC-005`, `CON-002`):** Repository uses **monorepo architecture**, **`pnpm` workspaces**, and **`Turborepo`** orchestration authored in strict **TypeScript**.
* **Adopted Architecture Portfolio (`EVRA-ADR-001`, `002` `v1.4.1`, `010` — `ACCEPTED`):** Exact `@evra-ui/*` workspace scoping (`Q-002`), consolidated 7-package + `@evra-ui/native/headless` subpath + private tooling layout (`Q-003`), Node.js LTS candidate floor (`Q-011`; smoke-gated), and CI verification runner stack (`Q-006`, `Q-017`).

---

## 2. Logical Repository Topology (`ACCEPTED` 7-Package Model — `EVRA-ADR-001`)

```text
evra-ui/
├── docs/                                # Documentation phases (00-overview .. 08-audit, resource)
├── packages/                            # Published library packages (@evra-ui/*)
│   ├── tokens/                          # @evra-ui/tokens      — Raw & semantic tokens + CSS var emitter
│   ├── theme/                           # @evra-ui/theme       — Shared theme schema, createTheme, merging & contrast math
│   ├── core/                            # @evra-ui/core        — Platform-agnostic TS contracts, state models (0 EVRA deps)
│   ├── headless-web/                    # @evra-ui/headless-web    — Web interaction, focus, keyboard & ARIA hooks/primitives
│   ├── react/                           # @evra-ui/react       — Web styled components + CSS Modules + Web ThemeProvider
│   ├── native/                          # @evra-ui/native      — Native styled components + StyleSheet + ThemeProvider + ./headless subpath
│   └── icons/                           # @evra-ui/icons       — Independent cross-platform vector icon entries
├── internal/                            # Private workspace-only packages (never published to npm)
│   └── testing/                         # @evra-ui/testing     — Shared test harnesses, a11y matchers & SSR/RN mocks
├── tooling/                             # Private shared configurations & CI scripts
│   ├── typescript/                      # Base, shared (no DOM/RN), web-dom, and react-native tsconfig presets
│   ├── lint/                            # ESLint / cross-platform boundary & dependency rules
│   └── scripts/                         # Doc validation, API parity, pack-check & registry sync scripts
├── apps/                                # Private verification & documentation applications
│   ├── docs/                            # Component API portal, token reference & playground
│   ├── nextjs-demo/                     # Next.js App Router + Pages Router SSR/CSR verification app
│   └── expo-demo/                       # Expo Managed / Metro Native verification app
├── package.json                         # Root workspace scripts & engines.node (Phase 05+)
├── pnpm-workspace.yaml                  # Workspace globs: packages/*, internal/*, tooling/*, apps/* (Phase 05+)
└── turbo.json                           # Topological task DAG & artifact cache rules (Phase 05+)
```

*(Note: Structural layout above is illustrative architectural specification for Phase 05 scaffolding; zero manifest or build files exist in Phase 02.)*

---

## 3. Why `pnpm` + `Turborepo` Supports Cross-Platform Goals

1. **Zero Phantom Dependencies (`pnpm`):** Because `pnpm` mounts only declared `dependencies`/`peerDependencies` in each package's isolated `.pnpm` store symlink tree, `@evra-ui/core` physically cannot import `react-dom` or `react-native` accidentally (`CON-009`, `PLR-014`).
2. **Catalog & Peer Synchronization (`pnpm`):** Workspace protocol (`workspace:*`) links local development across all packages while central version catalogs ensure `react`, `typescript`, and linter presets stay synchronized without version drift.
3. **Topological Caching (`Turborepo`):** A 50-category component ecosystem scales across build, typecheck, lint, test, and pack verification by hashing inputs per package and skipping unaffected subtrees (`NFR-009`, `DXR-012`).

---

## 4. Turborepo Task Orchestration Graph

```mermaid
flowchart LR
    T_GEN["tokens:build (^build)"] --> T_THM["theme:build"]
    T_GEN --> T_WEB["react:build"]
    T_THM --> T_WEB
    T_GEN --> T_NAT["native:build"]
    T_THM --> T_NAT
    T_COR["core:build (0 EVRA deps)"] --> T_HW["headless-web:build"]
    T_COR --> T_NAT
    T_HW --> T_WEB
    T_WEB --> T_TYPE["typecheck / lint:boundaries"]
    T_NAT --> T_TYPE
    T_TYPE --> T_UNIT["test:unit (Pure Node)"]
    T_TYPE --> T_UI["test:web & test:native & test:a11y"]
    T_WEB --> T_PACK["pack:verify (tarballs & consumer smoke apps)"]
    T_NAT --> T_PACK
```

| Task Name | Topological Dependency | Cacheable | Purpose |
|---|---|---|---|
| `build` | `^build` | Yes (`dist/**`) | Compiles JS (ESM/CJS), `.d.ts`, and static CSS outputs bottom-up |
| `typecheck` | `^build` | Yes | Verifies strict TypeScript (`strict: true`, DOM-excluded shared tsconfig on shared packages) |
| `lint:boundaries` | `^build` | Yes | Enforces zero circular deps (`NFR-005`), zero DOM in shared/native, zero RN in shared/web |
| `test:unit` | `^build` | Yes | Runs DOM-less shared state/theme/token tests (`NFR-027`, `DTR-009`) |
| `test:component` | `build` | Yes | Runs Web RTL + `axe-core` and Native RNTL suites (`DTR-010`, `DTR-011`) |
| `docs:validate` | None (docs-only) | Yes | Checks metadata, links, Mermaid syntax, and synced TS API tables (`NFR-023`, `NFR-024`) |
| `smoke:consumers` | `build` | Yes | Runs `nextjs-demo`, `expo-demo`, and plain-JS consumer builds against `pnpm pack` outputs (`DTR-013`, `RCR-009`) |

---

## 5. Contributor & CI Workflow Boundaries

* **Targeted Local Loop (`DXR-012`):** Contributors filter work via `pnpm --filter @evra-ui/react... test` or `turbo run typecheck --filter=...[HEAD^]`, keeping iteration sub-second once upstream packages are cached.
* **CI Gate Separation (`Q-006`):** Documentation-only PRs trigger fast `docs:validate`; code PRs run affected `build -> typecheck -> lint:boundaries -> test -> smoke:consumers`; release pipelines additionally run license/vulnerability audits (`NFR-014`) and pack checks (`RCR-007`, `RCR-009`).
* **External Repo Safety (`CON-011`):** All scripts and configs live strictly inside `d:/learning/evra-ui` without modifying `D:\learning\flowpilot`.
