# Architecture Security and Risk Review

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-058` |
| **Title** | Architecture Security and Risk Review |
| **Version** | `1.1.0` |
| **Status** | `IN_REVIEW` |
| **Owner** | Security & Principal Software Architect |
| **Reviewer** | Maintainer (Pending Review) |
| **Created Date** | `2026-12-16` |
| **Updated Date** | `2026-12-16` |
| **Purpose** | Evaluate EVRA UI architectural security controls (XSS, CSS/theme injection, supply-chain & MIT license compliance, package publishing, platform boundary isolation) alongside cross-phase architectural risks and unresolved exposures. |
| **Scope** | Threat surfaces and architectural risks across Phase 02 system design (`RSK-001`–`010` inheritance + Phase 02 architectural risks `ARSK-001`–`008`), reconciled for `7` `ACCEPTED` and `4` `REVISE` (`PROPOSED` v1.2.0) ADRs. |
| **Related Documents** | [05-ASSUMPTIONS-AND-CONSTRAINTS.md](../00-overview/05-ASSUMPTIONS-AND-CONSTRAINTS.md), [08-NON-FUNCTIONAL-REQUIREMENTS.md](../01-requirements/08-NON-FUNCTIONAL-REQUIREMENTS.md), [01-PHASE-01-OVERVIEW.md](../01-requirements/01-PHASE-01-OVERVIEW.md), [07-PACKAGE-DEPENDENCY-AND-BOUNDARY-RULES.md](./07-PACKAGE-DEPENDENCY-AND-BOUNDARY-RULES.md), [ADR-011](./adr/ADR-011-versioning-compatibility-and-supply-chain-governance.md) |
| **Related Requirements** | `FR-005`, `FR-039`, `NFR-005`, `NFR-013`–`NFR-014`, `PLR-004`–`006`, `RCR-007`, `RCR-009` |

---

## 1. Security Architecture Controls (`NFR-013`, `NFR-014`, `EVRA-DOC-006` Sec. 4.1)

| Threat Vector | Architectural Control | Scope Boundary | Verification Gate |
|---|---|---|---|
| **XSS / Raw HTML Execution (`NFR-013`)** | Prohibit `dangerouslySetInnerHTML`, `innerHTML`, `eval`, and `new Function` across all `@evra-ui/*` packages; escape text strictly via React JSX/DOM text nodes. | Consumers remain responsible for sanitizing untrusted HTML/Markdown strings or validating `href` protocols passed into links (`EVRA-DOC-021` Sec. 4). | ESLint `no-danger` / `no-eval` static analysis (`0` violations) |
| **Theme & CSS Variable Injection** | Web `ThemeProvider` emits only schema-validated `--evra-*` custom property keys into React `style` objects (`React` escapes CSS strings safely without raw `<style>` string concatenation); forbids dynamic `sx` CSS generation (`TSR-010`). | Prevents CSS-rule breakout via untrusted dynamic theme strings. | `ThemeSchema` validation + static CSS audit |
| **Supply Chain, Transitive License & `NOTICE` Risk (`NFR-014`, `Q-009`)** | Keep zero runtime third-party `dependencies` in `tokens`/`theme`/`core`; audit the **full resolved transitive tree** against `{MIT, ISC, BSD-2/3-Clause, Apache-2.0, 0BSD}`; propagate Apache-2.0 `NOTICE` / copyright attributions; **BLOCK** missing, malformed, or ambiguous SPDX metadata (`ADR-011` `PROPOSED` v1.2.0). | Covers transitive runtime closures & bundled outputs; tooling deps audited separately against bundling leakage. | Gate 1 (`pnpm audit` CVE block) + Gate 2 (tarball integrity + `LICENSE`/`NOTICE` + SPDX check) |
| **Package Integrity, Deep-Path & Provenance Exposure (`FR-005`, `RCR-007`, `RCR-009`)** | Strict `"exports"` + legacy fallback encapsulation blocks internal paths; **separated Integrity Gate** inspects `--frozen-lockfile`, `pnpm pack` artifacts (zero `src/`/`__tests__/`), and SHA-512 digests, while **separated Provenance Gate** enforces GitHub Actions OIDC `npm publish --provenance` from tagged commits (`ADR-011` `PROPOSED` v1.2.0). | Blocks unauthenticated/local publishes and accidental credential/test tarball leakage (`NFR-013`). | Gate 2 (`pnpm pack` + `attw` + digest) + Gate 3 (OIDC `--provenance` gate) |
| **Unsafe Platform Boundary Leaks (`FR-039`, `PLR-004`)** | Shared `tsconfig` excludes DOM/RN types; ESLint blocks cross-platform imports; module-scope `window`/`document` reads forbidden (`PLR-004`). | Guarantees Node SSR never executes DOM globals and Metro never resolves `.css`/HTML modules. | `lint:boundaries` + Next.js/Expo smoke builds |

---

## 2. Architecture Risk Register (`ARSK-001`–`ARSK-008`)

*(Extends Phase 01 risk tracking `RSK-001`–`RSK-010` in [01-PHASE-01-OVERVIEW.md](../01-requirements/01-PHASE-01-OVERVIEW.md).)*

| Risk ID | Architectural Risk | Linked `RSK` / `Q-*` | Likelihood / Impact | Architectural Mitigation | Residual Unresolved Status |
|---|---|---|---|---|---|
| `ARSK-001` | **Unratified Runtime Floors & Smoke-Gated Support (`Q-001`, `Q-011`, `Q-012`)** delay final `peerDependencies` & compatibility claims | `RSK-001` / `Q-001`, `Q-011`, `Q-012` | Medium / High | Three-tier model (`Verified: NONE` vs. `Targeted` vs. `Unverified`) & 4-gate smoke promotion policy documented in `ADR-002` `v1.2.0` (`PROPOSED`). | **Awaiting Maintainer Re-Review (`ADR-002` v1.2.0) & CI Smoke (`DVG-003`, `004`)** |
| `ARSK-002` | **Metro Fallbacks, Context Singleton Splitting & RSC Separation (`Q-010`, `Q-013`, `Q-016`)** break bundler or RSC execution | `RSK-003` / `Q-010`, `Q-013`, `Q-016` | Medium / High | Retained Rollup+PostCSS+`tsc`, per-package ESM/CJS policy, CJS-singleton Context wrapper (not `Symbol.for()`), AST-verified `@evra-ui/react/server` vs. `'use client'`, Metro legacy fallbacks (`ADR-009` `v1.2.0`). | **Awaiting Maintainer Re-Review (`ADR-009` v1.2.0) & Smoke Tests (`DVG-002`–`006`)** |
| `ARSK-003` | **Web CSS Deduplication, Subtree Wrappers & Pre-Hydration FOUC (`Q-014`, `Q-015`)** cause cascade conflicts, layout bugs, or hydration mismatch | `RSK-006` / `Q-014`, `Q-015` | Medium / High | Precompiled CSS Modules + `@layer evra` + `styles.css` (`ADR-004` **`ACCEPTED`**, verified per `DVG-005`); `getThemeProps()` / `<html>` host + `getThemeInitScript()` pre-hydration sync (`ADR-005` `v1.2.0` `PROPOSED`). | **`ADR-004` `ACCEPTED` (`DVG-005` CI pending); Awaiting Re-Review of `ADR-005` v1.2.0** |
| `ARSK-004` | **Native `StyleSheet` Re-Allocation & Structural Cache Correctness (`NFR-002`)** degrades scroll latency or causes inline-theme cache misses | `RSK-006` / `Q-015` | Medium / Medium | Sorted-key canonical `themeCacheKey`, pinned base defaults (`light`/`dark`), bounded custom LRU, dev `Object.freeze` (`ADR-005` `v1.2.0` `PROPOSED`). | **Awaiting `ADR-005` v1.2.0 & Phase 06 Benchmark (`DEC-P1-002`)** |
| `ARSK-005` | **Event/Composition Prop Split Drift (`Q-007`, `Q-019`)** if future specs reintroduce `sx` or mix `onPress` onto web controls | `RSK-004` / `Q-007`, `Q-019` | Low / High | `ADR-007` **`ACCEPTED`** (`Ezhil`, `2026-12-16`): excludes `sx`, enforces Web `onClick` / Native `onPress`, shared state callbacks, bounded slots, and component `CBR-015` docs. | **Design `ACCEPTED` (`ADR-007`); Enforced in Phase 04 Specs** |
| `ARSK-006` | **Unbounded `HEADLESS_AND_STYLED` Leakage (`REC-013`)** pushes DOM focus/keyboard code into `@evra-ui/core` | `RSK-005` / `Q-003` | Low / High | 7-pkg topology (`@evra-ui/native/headless`, `0`-EVRA-dep `@evra-ui/core`) & 3-tier split **`ACCEPTED`** via `ADR-001` & `ADR-003`. | **Architecture `ACCEPTED` (`ADR-001`, `003`); CI Lint in Phase 05** |
| `ARSK-007` | **WCAG 2.2 AA Automated Tooling Gap (`DEC-P1-001`, `Q-017`)** misses `2.4.11` or `2.5.8` if relying solely on default `axe` rules | `RSK-008` / `Q-017` | Medium / Medium | 3-stage a11y verification, `Playwright`, `RNTL`, `apps/docs` without Storybook, manual a11y checks **`ACCEPTED`** (`ADR-008`, `ADR-010`); `A11Y-011`/`017`/`019` remain `PROPOSED`. | **Stack `ACCEPTED` (`ADR-008`, `010`); Runtime Checks Phase 04–06 (`DVG-008`)** |
| `ARSK-008` | **Transitive License, `NOTICE` & Publication Integrity Exposure (`Q-009`)** introduces copyleft, unvetted metadata, or unverified tarballs | `RSK-010` / `Q-009` | Low / High | Scoped Changesets + transitive SPDX/`NOTICE`/block-ambiguous rules + separated Vulnerability, Integrity, Provenance gates (`ADR-011` `v1.2.0` `PROPOSED`). | **Awaiting Maintainer Re-Review (`ADR-011` v1.2.0) & Phase 05–07 CI Gates** |
