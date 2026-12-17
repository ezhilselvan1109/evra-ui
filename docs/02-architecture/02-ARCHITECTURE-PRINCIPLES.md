# Architecture Principles

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-038` |
| **Title** | Architecture Principles |
| **Version** | `1.0.1` |
| **Status** | `APPROVED` |
| **Owner** | Principal Software Architect |
| **Reviewer** | Maintainer (`Ezhil` — Approved `2026-12-17`) |
| **Created Date** | `2026-12-16` |
| **Updated Date** | `2026-12-17` |
| **Purpose** | Define the twelve foundational architectural principles governing every package, module, API contract, styling mechanism, and tooling choice in EVRA UI. |
| **Scope** | Cross-cutting design invariants for Phases 02–07 across Shared, Web, and Native subsystems. |
| **Related Documents** | [04-ARCHITECTURE-BASELINE.md](../00-overview/04-ARCHITECTURE-BASELINE.md), [08-PROJECT-BOUNDARIES.md](../00-overview/08-PROJECT-BOUNDARIES.md), [01-PHASE-02-OVERVIEW.md](./01-PHASE-02-OVERVIEW.md), [07-PACKAGE-DEPENDENCY-AND-BOUNDARY-RULES.md](./07-PACKAGE-DEPENDENCY-AND-BOUNDARY-RULES.md), [11-SELECTIVE-HYBRID-COMPONENT-ARCHITECTURE.md](./11-SELECTIVE-HYBRID-COMPONENT-ARCHITECTURE.md) |
| **Related Requirements** | `FR-001`–`FR-048`, `CBR-001`–`CBR-016`, `TSR-001`–`TSR-016`, `NFR-001`–`NFR-030`, `PLR-001`–`PLR-018`, `A11Y-001`–`A11Y-020`, `DXR-001`–`DXR-014`, `RCR-001`–`RCR-010` |

---

## 1. Governing Architectural Principles (`PRN-001`–`PRN-012`)

| ID | Principle | Core Engineering Rule | Architectural Influence | Traced Requirements |
|---|---|---|---|---|
| `PRN-001` | **Strict Platform Separation** | Share contracts, tokens, theme schemas, and pure state models; isolate DOM/ARIA/CSS on Web and `Pressable`/RN A11y/`StyleSheet` on Native. | Separates `@evra-ui/core` (zero `dom`/`react-native`) from Web and Native runtime packages and prohibits cross-runtime imports (`PLR-017`). | `FR-009`, `FR-039`, `PLR-004`, `PLR-014`, `PLR-017` |
| `PRN-002` | **Explicit Package Boundaries & Acyclic Dependencies** | Every package owns a non-overlapping concern and exports only documented public entry points along a strictly acyclic dependency DAG. | Enforces `pnpm` workspace strictness, forbids deep `src/`/`dist/` imports, and guarantees single-concern packages like `@evra-ui/icons`. | `FR-005`, `NFR-005`, `NFR-030`, `DXR-002` |
| `PRN-003` | **Reusability Without Unnecessary Abstraction** | Apply selective 3-tier classification (`STYLED_ONLY`, `STYLED_WITH_BASIC_BEHAVIOR`, `HEADLESS_AND_STYLED`); never force headless hooks onto static presentation components. | Eliminates wrapper bloat on dividers/text while empowering `Dialog`/`Select`/`Tabs` to reuse headless state and keyboard/focus adapters. | `FR-001`, `FR-003`, `FR-040`, `DTR-008` |
| `PRN-004` | **Accessibility by Design** | Treat WAI-ARIA + `WCAG 2.2 Level AA` (`DEC-P1-001`) on Web and VoiceOver/TalkBack semantics on Native as baseline architecture, not post-hoc patches. | Drives contrast-paired tokens (`A11Y-009`), mandatory accessible names (`FR-036`), DOM `FocusScope`, and native `hitSlop` spacing in component adapters. | `FR-034`–`036`, `NFR-019`–`020`, `A11Y-001`–`020` |
| `PRN-005` | **Strict Type Safety & Dual JS/TS Support** | Author strict TypeScript source (`skipLibCheck: false` public `.d.ts` hygiene) and ship pre-transpiled JS + `.d.ts` without requiring TS compilation in consumer apps. | Drives zero implicit `any`, clean generic inference (`CBR-016`), and compiled dual JS + declaration artifacts (`RCR-007`). | `FR-046`, `NFR-012`, `NFR-025`, `DXR-003`, `DXR-004` |
| `PRN-006` | **Progressive Consumer Experience (DX)** | Provide zero-config default styling, incremental token overrides, escape hatches (`className`/`style`), and custom headless composition without rewrites. | Shapes zero-provider theme fallback (`TSR-016`), contextual dev error diagnostics (`DXR-008`), and platform-split setup recipes (`DXR-014`). | `CBR-012`, `DXR-001`, `DXR-008`, `DXR-009` |
| `PRN-007` | **Cross-Platform Semantic API Consistency** | Align core names, variants (`variant`, `color`, `size`), states (`disabled`, `loading`), and `value`/`onChange` models across platforms while honoring `onClick`/`onPress` idioms (`Q-019`). | Standardizes shared contract unions in `@evra-ui/core` and forces explicit Web vs. Native difference tables in Phase 04 component specs. | `FR-004`, `FR-006`, `CBR-002`, `CBR-003`, `CBR-015`, `PLR-016` |
| `PRN-008` | **Tree-Shaking & Zero-Runtime Styling Efficiency** | Web uses precompiled CSS Modules + CSS Variables (zero runtime CSS-in-JS); Native uses memoized `StyleSheet`; exports support dead-code elimination. | Rejects runtime CSS-in-JS and optional `sx` runtime engines (`TSR-010`, `Q-019`) and preserves side-effect-clean JS subpath exports. | `FR-048`, `NFR-001`, `NFR-002`, `NFR-015`–`018` |
| `PRN-009` | **Long-Term Maintainability & Domain Agnosticism** | Centralize token resolution and state reducers rather than duplicating logic inside components; keep all business/domain entities (`ProductCard`, auth, routing) outside core packages. | Requires `@evra-ui/theme` & shared hooks as infrastructure, and keeps EVRA UI decoupled from Next.js/Expo/REST routers and domain schemas. | `FR-016`, `FR-019`, `CBR-007`, `NFR-006` |
| `PRN-010` | **Proportional Multi-Layer Testability** | Shared state/token logic runs in pure headless Node/TS tests; Web and Native adapters run DOM, RN, a11y, SSR, Metro, and pack-artifact tests proportioned to component tier. | Isolates pure state hooks from DOM mocks (`NFR-027`) and prevents forcing keyboard suites onto `STYLED_ONLY` dividers (`DTR-008`). | `NFR-027`, `NFR-028`, `DTR-008`–`014` |
| `PRN-011` | **Incremental Catalogue Extensibility** | Accommodate the 8-domain, 50-category ecosystem (`M1` Phase 03) cleanly without modifying core token schemas or Monorepo root topology for each added component. | Establishes modular domain-aligned folders (`NFR-010`), stable `EVRA-COMP-xxx` contracts (`FR-043`), and independent icon/token entry points. | `FR-043`, `FR-045`, `NFR-007`, `NFR-009`, `NFR-010` |
| `PRN-012` | **Predictable SemVer & Backward Compatibility** | Public entry exports, `--evra-*` CSS variable tokens, and theme schemas evolve under SemVer with deprecation warnings (`@deprecated`) and migration guides (`DTR-007`). | Separates internal private folders (`internal/`) from public index/subpath exports so internal refactors never break consumers (`NFR-030`). | `NFR-029`, `NFR-030`, `RCR-001`–`006` |

---

## 2. Principle Conflict Resolution Hierarchy

When two design trade-offs compete during Phase 02–06 engineering, architects apply this precedence order:
1. **Accessibility & Safety (`PRN-004`, `NFR-013`–`014`):** Accessible semantics and XSS/supply-chain safety override visual polish shortcuts.
2. **Platform Isolation (`PRN-001`, `PRN-002`):** Zero cross-runtime imports override naive single-file code sharing.
3. **API Simplicity & Selective Hybrid Proportionality (`PRN-003`, `PRN-007`):** Avoid speculative headless abstractions on static/simple components (`STYLED_ONLY` / `STYLED_WITH_BASIC_BEHAVIOR`).
4. **Performance & Bundle Efficiency (`PRN-008`):** Zero runtime CSS-in-JS on Web and cached `StyleSheet` on Native override convenience dynamic style props.
