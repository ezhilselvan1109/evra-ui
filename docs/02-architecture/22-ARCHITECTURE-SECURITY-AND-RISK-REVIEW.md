# Architecture Security and Risk Review

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-058` |
| **Title** | Architecture Security and Risk Review |
| **Version** | `1.5.0` |
| **Status** | `APPROVED` |
| **Owner** | Security & Principal Software Architect |
| **Reviewer** | Maintainer (`Ezhil` — Approved `2026-12-17`) |
| **Created Date** | `2026-12-16` |
| **Updated Date** | `2026-12-17` |
| **Purpose** | Evaluate EVRA UI architectural security controls (XSS, CSS/theme injection, supply-chain & MIT license compliance, package publishing, platform boundary isolation) alongside cross-phase architectural risks and downstream runtime exposures. |
| **Scope** | Threat surfaces and architectural risks across Phase 02 system design (`RSK-001`–`010` inheritance + Phase 02 architectural risks `ARSK-001`–`008`), reconciled across **`11` `ACCEPTED` ADRs** (`ADR-002` `v1.4.1`; `ADR-005`/`009`/`011` `v1.5.0` accepted `2026-12-17`). |
| **Related Documents** | [05-ASSUMPTIONS-AND-CONSTRAINTS.md](../00-overview/05-ASSUMPTIONS-AND-CONSTRAINTS.md), [08-NON-FUNCTIONAL-REQUIREMENTS.md](../01-requirements/08-NON-FUNCTIONAL-REQUIREMENTS.md), [01-PHASE-01-OVERVIEW.md](../01-requirements/01-PHASE-01-OVERVIEW.md), [07-PACKAGE-DEPENDENCY-AND-BOUNDARY-RULES.md](./07-PACKAGE-DEPENDENCY-AND-BOUNDARY-RULES.md), [ADR-011](./adr/ADR-011-versioning-compatibility-and-supply-chain-governance.md) |
| **Related Requirements** | `FR-005`, `FR-039`, `NFR-005`, `NFR-013`–`NFR-014`, `PLR-004`–`006`, `RCR-007`, `RCR-009` |

---

## 1. Security Architecture Controls (`NFR-013`, `NFR-014`, `EVRA-DOC-006` Sec. 4.1)

| Threat Vector | Architectural Control | Scope Boundary | Verification Gate |
|---|---|---|---|
| **XSS / Raw HTML Execution (`NFR-013`)** | Prohibit `dangerouslySetInnerHTML`, `innerHTML`, `eval`, and `new Function` across all `@evra-ui/*` packages; escape text strictly via React JSX/DOM text nodes. | Consumers remain responsible for sanitizing untrusted HTML/Markdown strings or validating `href` protocols passed into links (`EVRA-DOC-021` Sec. 4). | ESLint `no-danger` / `no-eval` static analysis (`0` violations) |
| **Theme & CSS Variable Injection** | Web `ThemeProvider` emits only schema-validated `--evra-*` custom property keys into React `style` objects (`React` escapes CSS strings safely without raw `<style>` string concatenation); forbids dynamic `sx` CSS generation (`TSR-010`). | Prevents CSS-rule breakout via untrusted dynamic theme strings. | `ThemeSchema` validation + static CSS audit |
| **Supply Chain, Transitive License & `NOTICE` Risk (`NFR-014`, `Q-009`)** | Keep zero runtime dependencies in `tokens`/`theme`/`core` (and `@evra-ui/icons` `0` Foundation runtime deps); audit resolved transitive runtime closures against `{MIT, ISC, BSD-2/3-Clause, Apache-2.0, 0BSD}`; pack bundled `THIRD_PARTY_NOTICES` (separate from external `Apache-2.0` runtime deps and optional consumer peer `react-native-svg >=15.0.0`); **BLOCK** missing/disjunctive metadata without logged Maintainer selection (`ADR-011` `v1.5.0` engineering policy). | Covers bundled tarballs, runtime `dependencies`, optional consumer peers, and `devDependencies` (never bundled). | Gate 1 (`pnpm audit` + expiry-bound waivers) + Gate 2 (`THIRD_PARTY_NOTICES` + SPDX) |
| **Package Integrity, Deep-Path & Provenance Exposure (`FR-005`, `RCR-007`, `RCR-009`)** | Strict `"exports"` (format-native `.d.mts`/`.d.cts` + `_shared/*.types.d.cts`; Web-first `@evra-ui/icons`) + Metro `react-native`/`browser`/`main` fallbacks; **Integrity Gate** checks `--frozen-lockfile`, `pnpm pack` allowlist (`dist/`, `README.md`, `LICENSE`, `THIRD_PARTY_NOTICES`), SHA-512 digest, and `attw`; **Provenance Gate** enforces GitHub Actions OIDC (`id-token: write` release-job isolated) across `latest` & `--tag next` (`ADR-011` `v1.5.0`). | Blocks local unsigned publishes, PR workflow privilege leak, and leaked `src/`/`__tests__/` (`NFR-013`). | Gate 2 (`pnpm pack` + `attw` + SHA-512) + Gate 3 (isolated OIDC `--provenance`) |
| **Unsafe Platform Boundary Leaks (`FR-039`, `PLR-004`)** | Shared `tsconfig` excludes DOM/RN types; ESLint blocks cross-platform imports; module-scope `window`/`document` reads forbidden (`PLR-004`). | Guarantees Node SSR never executes DOM globals and Metro never resolves `.css`/HTML modules. | `lint:boundaries` + Next.js/Expo smoke builds |

---

## 2. Architecture Risk Register (`ARSK-001`–`ARSK-008`)

*(Extends Phase 01 risk tracking `RSK-001`–`RSK-010` in [01-PHASE-01-OVERVIEW.md](../01-requirements/01-PHASE-01-OVERVIEW.md).)*

| Risk ID | Architectural Risk | Linked `RSK` / `Q-*` | Likelihood / Impact | Architectural Mitigation | Residual Unresolved Status |
|---|---|---|---|---|---|
| `ARSK-001` | **Unverified Runtime Floors & Per-Cell Promotion (`Q-001`, `Q-011`, `Q-012`)** gate `peerDependencies` & compatibility claims | `RSK-001` / `Q-001`, `Q-011`, `Q-012` | Medium / High | Verified = `NONE`, unified `@evra-ui/icons` single manifest (`react: "^18.2.0 \|\| ^19.0.0"`, optional `react-native-svg >=15.0.0`, `"browser"` before `"react-native"`), bounded Native `>=0.74 <0.78`, split `Next 14`/`15`, `Chromium`/`Firefox`/`WebKit`, bare RN vs. Expo `51`/`52`, per-cell 4-gate promotion in `ADR-002` `v1.4.1` (`ACCEPTED` `2026-12-17`). | **Design `ACCEPTED` (`ADR-002` `v1.4.1`); Per-Cell CI Smoke Pending (`DVG-003`, `004`)** |
| `ARSK-002` | **Dynamic External `_internal/context.cjs`, Format-Native Declarations, Metro & `Strict-ESM Edge` (`Q-010`, `Q-013`, `Q-016`)** risk bundler or RSC failures | `RSK-003` / `Q-010`, `Q-013`, `Q-016` | Medium / High | Retained Rollup+PostCSS+`tsc`, format-native `.d.mts`/`.d.cts` + `_shared/*.types.d.cts` (`TS1479`-free), Metro `react-native`/`browser`/`main` CJS fallbacks, dynamic chunk-relative `_internal/context.cjs` (`preserveModules: true`) + Vite subpath pre-bundling, **`Strict-ESM Edge: UNVERIFIED`**, `./server` vs. `'use client'`, `SMK-01`–`12` (`ADR-009` `v1.5.0` `ACCEPTED`). | **Design `ACCEPTED` (`ADR-009` `v1.5.0`); `SMK-01`–`12` CI Pending (`DVG-002`–`006`)** |
| `ARSK-003` | **Closed-Allowlist `display: contents` Guard, `getRootThemeProps()` SSR & CSP (`Q-014`, `Q-015`)** risk AX/FOUC/hydration defects | `RSK-006` / `Q-014`, `Q-015` | Medium / High | `ADR-004` & `ADR-005` `v1.5.0` **`ACCEPTED`**: `getRootThemeProps(mode, theme?)` static SSR + `target="document"` / `getThemeProps()` + strict closed allowlist `{ children, theme, mode, target, defaultMode }` stripping & dev warn + `<script dangerouslySetInnerHTML>` / no-JS fallback & post-mount `useSyncExternalStore` sync. | **Design `ACCEPTED` (`ADR-004`, `005` `v1.5.0`); `DVG-004`/`005`/`008` Pending** |
| `ARSK-004` | **Native `StyleSheet` Re-Allocation & 6-Case Array Serialization (`NFR-002`)** degrades scroll latency or causes key/ID churn | `RSK-006` / `Q-015` | Medium / Medium | 14-case bijective canonical `serializeThemeKey()` (`TypeError` on sparse holes & dense `undefined` array elements) + `JSON.stringify` tuple keys, pinned defaults, bounded LRU, RN style-ID growth check (`ADR-005` `v1.5.0` `ACCEPTED`). | **Design `ACCEPTED` (`ADR-005` `v1.5.0`); Phase 06 Profiling Pending (`DEC-P1-002`)** |
| `ARSK-005` | **Event/Composition Prop Split Drift (`Q-007`, `Q-019`)** if future specs reintroduce `sx` or mix `onPress` onto web controls | `RSK-004` / `Q-007`, `Q-019` | Low / High | `ADR-007` **`ACCEPTED`** (`Ezhil`, `2026-12-16`): excludes `sx`, enforces Web `onClick` / Native `onPress`, shared state callbacks, bounded slots, and component `CBR-015` docs. | **Design `ACCEPTED` (`ADR-007`); Enforced in Phase 04 Specs** |
| `ARSK-006` | **Unbounded `HEADLESS_AND_STYLED` Leakage (`REC-013`)** pushes DOM focus/keyboard code into `@evra-ui/core` | `RSK-005` / `Q-003` | Low / High | 7-pkg topology (`@evra-ui/native/headless`, `0`-EVRA-dep `@evra-ui/core`) & 3-tier split **`ACCEPTED`** via `ADR-001` & `ADR-003`. | **Architecture `ACCEPTED` (`ADR-001`, `003`); CI Lint in Phase 05** |
| `ARSK-007` | **WCAG 2.2 AA Automated Tooling Gap (`DEC-P1-001`, `Q-017`)** misses `2.4.11` or `2.5.8` if relying solely on default `axe` rules | `RSK-008` / `Q-017` | Medium / Medium | 3-stage a11y verification, `Playwright`, `RNTL`, `apps/docs` without Storybook, manual a11y checks **`ACCEPTED`** (`ADR-008`, `ADR-010`); `A11Y-011`/`017`/`019` remain `PROPOSED`. | **Stack `ACCEPTED` (`ADR-008`, `010`); Runtime Checks Phase 04–06 (`DVG-008`)** |
| `ARSK-008` | **Transitive License, `NOTICE`, `updateInternalDependencies` & Publication Integrity Exposure (`Q-009`)** | `RSK-010` / `Q-009` | Low / High | Decision A Changesets (`fixed` core, `linked` Web, independent `native` & `icons`), `4`-tier `THIRD_PARTY_NOTICES`/optional-peer rules, expiry waivers & isolated OIDC Gates 1–3 (`ADR-011` `v1.5.0` `ACCEPTED`). | **Design `ACCEPTED` (`ADR-011` `v1.5.0`); Phase 05–07 CI Gates & Fixtures Pending** |
