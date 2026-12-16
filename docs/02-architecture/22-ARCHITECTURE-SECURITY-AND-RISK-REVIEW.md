# Architecture Security and Risk Review

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-058` |
| **Title** | Architecture Security and Risk Review |
| **Version** | `1.0.0` |
| **Status** | `IN_REVIEW` |
| **Owner** | Security & Principal Software Architect |
| **Reviewer** | Maintainer (Pending Review) |
| **Created Date** | `2026-12-16` |
| **Updated Date** | `2026-12-16` |
| **Purpose** | Evaluate EVRA UI architectural security controls (XSS, CSS/theme injection, supply-chain & MIT license compliance, package publishing, platform boundary isolation) alongside cross-phase architectural risks and unresolved exposures. |
| **Scope** | Threat surfaces and architectural risks across Phase 02 system design (`RSK-001`–`010` inheritance + Phase 02 architectural risks `ARSK-001`–`008`). |
| **Related Documents** | [05-ASSUMPTIONS-AND-CONSTRAINTS.md](../00-overview/05-ASSUMPTIONS-AND-CONSTRAINTS.md), [08-NON-FUNCTIONAL-REQUIREMENTS.md](../01-requirements/08-NON-FUNCTIONAL-REQUIREMENTS.md), [01-PHASE-01-OVERVIEW.md](../01-requirements/01-PHASE-01-OVERVIEW.md), [07-PACKAGE-DEPENDENCY-AND-BOUNDARY-RULES.md](./07-PACKAGE-DEPENDENCY-AND-BOUNDARY-RULES.md), [ADR-011](./adr/ADR-011-versioning-compatibility-and-supply-chain-governance.md) |
| **Related Requirements** | `FR-005`, `FR-039`, `NFR-005`, `NFR-013`–`NFR-014`, `PLR-004`–`006`, `RCR-007`, `RCR-009` |

---

## 1. Security Architecture Controls (`NFR-013`, `NFR-014`, `EVRA-DOC-006` Sec. 4.1)

| Threat Vector | Architectural Control | Scope Boundary | Verification Gate |
|---|---|---|---|
| **XSS / Raw HTML Execution (`NFR-013`)** | Prohibit `dangerouslySetInnerHTML`, `innerHTML`, `eval`, and `new Function` across all `@evra-ui/*` packages; escape text strictly via React JSX/DOM text nodes. | Consumers remain responsible for sanitizing untrusted HTML/Markdown strings or validating `href` protocols passed into links (`EVRA-DOC-021` Sec. 4). | ESLint `no-danger` / `no-eval` static analysis (`0` violations) |
| **Theme & CSS Variable Injection** | Web `ThemeProvider` emits only schema-validated `--evra-*` custom property keys into React `style` objects (`React` escapes CSS strings safely without raw `<style>` string concatenation); forbids dynamic `sx` CSS generation (`TSR-010`). | Prevents CSS-rule breakout via untrusted dynamic theme strings. | `ThemeSchema` validation + static CSS audit |
| **Supply Chain & License Risk (`NFR-014`, `Q-009`)** | Maintain near-zero runtime dependencies (`tokens`/`theme` have `0`), lock exact versions via `pnpm-lock.yaml`, enforce MIT-compatible SPDX allowlist (`MIT`, `ISC`, `BSD-2/3-Clause`, `Apache-2.0`), and forbid GPL/AGPL runtime deps (`ADR-011`). | Covers all published package `dependencies`; dev tools isolated from runtime tarballs. | CI `pnpm audit` + automated license gate |
| **Package Publishing & Deep-Path Exposure (`FR-005`, `RCR-007`)** | Strict `"exports"` map hides internal helpers; npm publish runs only from verified CI with `npm provenance` (`--provenance`, `ADR-011` `PROPOSED`) and inspects `pnpm pack` contents before registry upload. | Prevents accidental leakage of tests, tokens/scripts, or unreviewed credentials (`NFR-013`). | Packed tarball manifest inspection + provenance |
| **Unsafe Platform Boundary Leaks (`FR-039`, `PLR-004`)** | Shared `tsconfig` excludes DOM/RN types; ESLint blocks cross-platform imports; module-scope `window`/`document` reads forbidden (`PLR-004`). | Guarantees Node SSR never executes DOM globals and Metro never resolves `.css`/HTML modules. | `lint:boundaries` + Next.js/Expo smoke builds |

---

## 2. Architecture Risk Register (`ARSK-001`–`ARSK-008`)

*(Extends Phase 01 risk tracking `RSK-001`–`RSK-010` in [01-PHASE-01-OVERVIEW.md](../01-requirements/01-PHASE-01-OVERVIEW.md).)*

| Risk ID | Architectural Risk | Linked `RSK` / `Q-*` | Likelihood / Impact | Architectural Mitigation | Residual Unresolved Status |
|---|---|---|---|---|---|
| `ARSK-001` | **Unratified Runtime Floors (`Q-001`, `Q-011`, `Q-012`)** delay exact `peerDependencies` & Next.js/Expo ref strategies (`forwardRef` vs. React 19 `ref`) | `RSK-001` / `Q-001`, `Q-011`, `Q-012` | Medium / High | Compatibility policy and candidate LTS/version ranges documented in `ADR-002` (`PROPOSED`) using React 18-compatible `forwardRef` until React 19-only floor is explicitly selected. | **Awaiting Maintainer Decision (`ADR-002`)** |
| `ARSK-002` | **Metro vs. Next.js Resolution Divergence (`Q-010`, `Q-013`, `Q-016`)** breaks ESM/CJS dual-package exports or `"use client"` banners | `RSK-003` / `Q-010`, `Q-013`, `Q-016` | Medium / High | Mandates dual ESM+CJS outputs, explicit conditional exports (`"react-native"`, `"import"`, `"require"`), preserved `"use client"` chunks, and mandatory `apps/nextjs-demo` + `apps/expo-demo` smoke CI (`ADR-009`). | **Awaiting Maintainer Decision (`ADR-009`)** |
| `ARSK-003` | **Web CSS Module Ordering & SSR Flash (`Q-014`, `Q-015`)** causes cascade conflicts or hydration theme flicker | `RSK-006` / `Q-014`, `Q-015` | Medium / High | Scopes tokens via `--evra-*` custom properties inside `@layer evra`, embeds SSR delta inline style vars cleanly on `ThemeProvider`, and exports deduplicated `styles.css` (`ADR-004`, `ADR-005`). | **Awaiting Maintainer Decision (`ADR-004`, `005`)** |
| `ARSK-004` | **Native `StyleSheet` Re-Allocation Overhead (`NFR-002`)** degrades FlatList/scroll frame performance under frequent re-renders | `RSK-006` / `Q-015` | Medium / Medium | Keyed `WeakMap<ResolvedTheme, StyleSheet>` caching inside `@evra-ui/native` + static `StyleSheet.create` baseline (`ADR-005`). | **Pending Benchmark Calibration (`DEC-P1-002`)** |
| `ARSK-005` | **Event/Composition Prop Split Drift (`Q-007`, `Q-019`)** if future specs reintroduce `sx` or mix `onPress` onto web controls inconsistently | `RSK-004` / `Q-007`, `Q-019` | Low / High | `ADR-007` explicitly proposes rejecting `sx` and keeping `onClick` (Web) / `onPress` (Native) cleanly separated with mandatory Phase 04 `CBR-015` diff tables. | **Awaiting Maintainer Decision (`ADR-007`)** |
| `ARSK-006` | **Unbounded `HEADLESS_AND_STYLED` Leakage (`REC-013`)** pushes DOM focus/keyboard code into `@evra-ui/core` | `RSK-005` / `Q-003` | Low / High | Strict package split (`core` vs. `headless-web` vs. `headless-native`) enforced via TSConfig `lib` exclusion & ESLint (`EVRA-DOC-043`, `ADR-003`). | **Mitigated in Architecture Design** |
| `ARSK-007` | **WCAG 2.2 AA Automated Tooling Gap (`DEC-P1-001`, `Q-017`)** misses `2.4.11` unobscured focus or `2.5.8` target sizing if relying solely on default `axe` rules | `RSK-008` / `Q-017` | Medium / Medium | Supplements `vitest-axe` with Playwright computed bounding-box/focus assertions and manual NVDA/VoiceOver/TalkBack review checklists (`EVRA-DOC-052`, `ADR-010`). | **Awaiting Maintainer Decision (`ADR-010`)** |
| `ARSK-008` | **Unbounded Third-Party Runtime Dependency Creep (`Q-009`)** bloats consumer bundles or introduces security advisories | `RSK-010` / `Q-009` | Low / High | Requires zero runtime deps in `tokens`/`theme`, MIT-compatible allowlist, and CI audit gates (`ADR-011`). | **Awaiting Maintainer Decision (`ADR-011`)** |
