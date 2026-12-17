# EVRA-ADR-002 — Runtime Compatibility Floors and Peer Dependencies

| Field | Value |
|---|---|
| **ADR Identifier** | `EVRA-ADR-002` |
| **Title** | Platform-Split Runtime Compatibility Tiers (`Verified` vs. `Targeted` vs. `Unverified`), Unified `@evra-ui/icons` Peer Contract & Per-Cell CI Promotion |
| **Status** | `ACCEPTED` *(Formal Maintainer Acceptance — `Ezhil`, `2026-12-17`, Phase 02.8; Downstream CI Verification Gates Retained)* |
| **Date** | `2026-12-17` |
| **Version** | `1.4.1` *(Phase 02.5.6 Coordinated Clarification — Synchronizes `@evra-ui/icons` `"browser"` -> `"react-native"` Export Precedence with `EVRA-ADR-009` `v1.5.0`)* |

---

## 1. Context
`EVRA-DOC-006` (`ASM-005`, `Q-001`, `Q-011`, `Q-012`) and `EVRA-DOC-022` deferred minimum runtime floors to Phase 02. During Phase 02.3 (`Ezhil`, `2026-12-16`), the Maintainer issued **`REVISE`** on `EVRA-ADR-002`. Phase 02.4 (`v1.2.0`) and Phase 02.5.2 (`v1.3.0`) separated Verified (`NONE`) vs. Targeted vs. Unverified tiers and bounded Native `react-native >=0.74.0 <0.78.0`. Phase 02.5.3 independent audit uncovered **`P253-FND-001` (`HIGH`)**: `@evra-ui/icons` is **one single published npm package (`packages/icons/package.json`)** (`EVRA-ADR-001` `ACCEPTED`), yet `v1.3.0` declared two conflicting `peerDependencies.react` values (`^18.2.0 || ^19.0.0` for Web vs. `^18.2.0` for Native) in the same manifest. Phase 02.5.4 resolves `@evra-ui/icons` into a single valid manifest contract distinguishing package metadata, peer installation behavior, conditional/subpath entry points, and runtime imports while keeping `Officially Supported (Verified)` = `NONE`.

## 2. Problem Statement
How should EVRA UI model compatibility tiers across Web, Native, and the shared cross-platform `@evra-ui/icons` package so one npm manifest never declares incompatible Web/Native `peerDependencies`, Web and Native runtime cells stay distinct, and per-cell CI smoke tests gate every support claim?

## 3. Decision Drivers
* Never claim `VERIFIED` runtime support based on upstream doc inspection or candidate peer ranges (`RCR-008`, `Verified = NONE`).
* Preserve the accepted **7-package topology** (`@evra-ui/tokens`, `theme`, `core`, `headless-web`, `react`, `native` [with `./headless`], `icons` — `EVRA-ADR-001` `ACCEPTED`).
* Define one coherent `package.json` peer contract for `@evra-ui/icons` without breaking Web React `18`/`19` installs OR Native `RN 0.74–0.77` (`React 18`) isolation.
* Keep Web (`react` + `react-dom` + Next.js `14`/`15` + `Chromium`/`Firefox`/`WebKit`) and Native (`react` + bounded `react-native >=0.74.0 <0.78.0` + bare RN vs. Expo `51`/`52` + Metro) compatibility cells cleanly separated.
* Enforce React `>=18.0` built-in `useId()` (`PLR-006`), Node.js LTS tooling (`PLR-018`), and strict TypeScript (`NFR-025`).

## 4. Considered Options
* **Option A — Granular Bounded Compatibility Tiers + Unified `@evra-ui/icons` Single-Manifest Contract (`PROPOSED` v1.4.1 Revision):**
  1. **`Officially Supported (VERIFIED in CI)`:** **`NONE` (`0` compatibility cells at Phase 02.5.6).** All candidate pairs below remain **`TARGETED` (`UNVERIFIED` / `TEST_PENDING`)** until packed `.tgz` per-cell CI smoke passes.
  2. **`Targeted Candidate Cells (DESIGN_PROPOSED / TEST_PENDING Until Per-Cell CI Passes)`:**
     * **Build / CLI Tooling (`engines.node` & `TypeScript`):** Node.js `>=20.11.0` LTS (`Node 20 LTS` / `22 LTS`); TypeScript `5.x` (`skipLibCheck: false` across `moduleResolution: "nodenext"` and `"bundler"`, `NFR-025`).
     * **Shared Core (`@evra-ui/core`):** `peerDependencies: { "react": "^18.2.0 || ^19.0.0" }` (hooks/state types only; zero `react-dom` / `react-native`). Mixed Web (`React 19`) + Native (`React 18`) `pnpm` monorepos use `shamefully-hoist=false` per-workspace isolation so peers resolve cleanly per app without root React collision.
     * **Web (`@evra-ui/headless-web`, `@evra-ui/react`):**
       - `peerDependencies: { "react": "^18.2.0 || ^19.0.0", "react-dom": "^18.2.0 || ^19.0.0" }`.
       - *Next.js Candidate Cells (`nextjs.org/docs`, doc-inspected `2026-12-16`):* **Next.js `14.x` (`React 18.2+`, Pages & App Router)** AND **Next.js `15.x` (`React 18` or `19` Pages Router; `React 19` App Router)** under `Node >=20.11.0`.
       - *Web Browser Cells (`PLR-003`):* Evergreen **Chromium**, **Firefox**, and **WebKit (Safari)** verified independently via Playwright in Gate 3.
     * **Native (`@evra-ui/native` + `@evra-ui/native/headless`):**
       - `peerDependencies: { "react": "^18.2.0", "react-native": ">=0.74.0 <0.78.0" }` (`reactnative.dev`, doc-inspected `2026-12-16`: `RN 0.78` introduced `React 19`, so `<0.78.0` bounds Native targets cleanly to `React 18.2`/`18.3`).
       - *Split Native Candidate Cells (`docs.expo.dev` & `reactnative.dev`, `2026-12-16`):* **Expo SDK `51` (`RN 0.74`, `React 18.2/18.3`)**, **Expo SDK `52` (`RN 0.76`, `React 18.3`, New Architecture default on new projects)**, and **Bare / Raw React Native CLI (`RN 0.74.x–0.77.x`, `React ^18.2.0`)**, targeting Metro `unstable_enablePackageExports: false` (`resolverMainFields: ['react-native', 'browser', 'main']`) and `true` (`EVRA-ADR-009`).
     * **Single-Manifest Cross-Platform Icons Contract (`@evra-ui/icons` — Fixes `P253-FND-001`):**
       - *Unified Manifest Metadata:* `@evra-ui/icons` declares ONE `peerDependencies` map: `"react": "^18.2.0 || ^19.0.0"` and `"react-native-svg": ">=15.0.0"`, paired with **`"peerDependenciesMeta": { "react-native-svg": { "optional": true } }`** and **zero** mandatory `react-dom` or `react-native` peer requirements in root metadata (preventing false Web/Native peer blockers on a single package manifest).
       - *Dual Subpath + Conditional Entry Strategy (`EVRA-ADR-009` `v1.5.0`):* Root `"."` uses Web-first ordered conditions (**`"browser"` -> `"react-native"` -> `"import"` -> `"require"` -> `"default"`**) plus explicit subpath **`@evra-ui/icons/native`** (and top-level `"react-native"` fallback -> compiled RN SVG JS; `"browser"`, `"module"`, `"main"` -> Web DOM `<svg>` JS) with per-format `.d.mts`/`.d.cts` declarations referencing neutral shared type contracts (`aria-hidden` DOM SVG props on Web vs. `accessibilityLabel`/`react-native-svg` props on Native). Ordering `"browser"` ahead of `"react-native"` guarantees Web Metro / Expo Web bundles asserting `'browser'` alongside global `'react-native'` never accidentally load `react-native-svg`, while iOS/Android native Metro bundles (which omit `'browser'`) still resolve `"react-native"` cleanly. Under `unstable_enablePackageExports: false`, legacy Web Metro builds require platform-aware `resolverMainFields` (`['browser', 'module', 'main']`), gated by `SMK-10`/`SMK-11` (`TEST_PENDING`).
       - *Runtime & Package-Manager Nuance (Zero Overclaiming):* Setting `react-native-svg` `optional: true` instructs `pnpm`/`npm` not to require it in Web-only installs; **however**, package metadata never automatically hides an optional peer if a consumer's workspace catalog/monorepo already hoists or installs `react-native-svg` elsewhere. Runtime isolation instead relies on zero static `react-native`/`react-native-svg` imports inside Web DOM `<svg>` entry chunks (tree-shakeable ESM) and zero DOM/`.css` imports inside `@evra-ui/icons/native` (verified by `SMK-01`–`11`). Web supports targeted `React ^18.2.0 || ^19.0.0` (`react-dom` optional by host app), whereas the `@evra-ui/icons/native` cell specifically targets **`React ^18.2.0` + `RN >=0.74.0 <0.78.0`** (monorepo workspaces keep Web R19 and Native R18 separated via `pnpm` `shamefully-hoist=false`).
  3. **`UNVERIFIED vs. EXPLICITLY_EXCLUDED:`**
     * *`UNVERIFIED` (Outside Compatibility Support Matrix):* **`Strict-ESM Edge Runtimes` (`Decision B`, `SMK-12`)**, **Expo SDK `53+` / `RN 0.78+`–`0.79+` (`React 19` & `unstable_enablePackageExports: true` default)**, **Next.js `16+`**, **React Router v7 / Remix / Vite `6+`**, and **Yarn PnP**.
     * *`EXPLICITLY_EXCLUDED` (1.x Out-of-Scope):* `React <=17.x` (no native `useId()`), `React Native <=0.73`, EOL `Node.js <=18.x`.
* **Option B — Declare Targeted Versions Supported Immediately Based on Upstream Docs:** Rejected (`RCR-008` violation & Maintainer `REVISE` ruling).
* **Option C — Conflicting Web vs. Native `react` Peer Strings on Single `@evra-ui/icons` Manifest (`v1.3.0`):** Rejected (`P253-FND-001`) — invalid single-`package.json` metadata.

## 5. Accepted Decision *(Maintainer Approved — `Ezhil`, `2026-12-17`)*
**Accepted Decision: Option A — Keep `Officially Supported (VERIFIED)` = `NONE`, adopt bounded platform-split Targeted Candidate cells (`Web: React ^18.2.0 || ^19.0.0, Next.js 14/15, Chromium/Firefox/WebKit`; `Native: react ^18.2.0 + react-native >=0.74.0 <0.78.0 across bare RN 0.74–0.77 and Expo 51/52`; unified `@evra-ui/icons` manifest with `"react": "^18.2.0 || ^19.0.0"` + optional `"react-native-svg >=15.0.0"`, Web-first `"browser"` -> `"react-native"` root `"."` exports + explicit `./native`; `Node >=20.11.0`, `TS 5.x`), keep Strict-ESM Edge & `RN 0.78+` `UNVERIFIED`, and enforce strict Per-Cell 4-Gate CI Promotion (`P257-FND-001` workspace check retained).**

### Per-Cell 4-Gate Promotion Rule (`TEST_PENDING` — Zero Extrapolation)
A compatibility cell (`Package Version + Framework + React Version + Bundler/Runtime + Browser Engine`) promotes from `TARGETED` / `UNVERIFIED` to **`VERIFIED`** **only when all 4 gates pass for that exact cell**:
1. **Tarball Packaging Gate (`SMK-01`–`SMK-05`):** Packed `.tgz` consumer install, `attw` clean (`node16`, `esmOnly`, `bundler`), plain JS `.mjs`/`.cjs`, strict `tsc` (`skipLibCheck: false`).
2. **Cell Runtime & Framework Smoke Suite (`SMK-06`–`SMK-11`; `SMK-12` Edge `UNVERIFIED`):** Exact fixture execution per cell (`Next 14 [R18]`, `Next 15 App [R19]`, `Next 15 Pages [R18/R19]`, Vite CSR, `SMK-06` Context interop, `Expo 51`/`52` + bare `RN 0.74–0.77` under `packageExports: false` & `true`, `@evra-ui/icons` Web without `react-native-svg` installed & Native without `react-dom`).
3. **Cross-Engine Behavioral & Accessibility Parity Gate:** Playwright across **Chromium, Firefox, and WebKit** (`PLR-003`, `WCAG 2.2 AA`) or Jest/`RNTL` Native accessibility/render parity checks.
4. **Cell-Specific Provenance Record:** Exact tuple (`framework`, `react`, `engine/bundler`, `CI run URL/ID`, `commit SHA`) logged in repository `RCR-008` matrix & release `CHANGELOG`.

## 6. Rationale
Unifying `@evra-ui/icons` on a single `peerDependencies` contract (`react: "^18.2.0 || ^19.0.0"`, `react-native-svg >=15.0.0` optional) eliminates manifest contradiction while Web-first `"browser"` -> `"react-native"` condition precedence and explicit `./native` preserve Web vs. Native separation cleanly; bounding `@evra-ui/native` `<0.78.0` and gating every cell via `SMK-01`–`11` prevents unverified compatibility claims.

## 7. Advantages
* Eliminates `P253-FND-001` manifest contradiction in `@evra-ui/icons` while honoring single-package 7-package topology (`EVRA-ADR-001` `ACCEPTED`).
* Distinguishes package metadata, package-manager hoisting realities, and entry-level runtime imports honestly.
* Maintains `Verified = NONE` until reproducible per-cell CI smoke tests pass (`SMK-01`–`11`, `RCR-008`).

## 8. Disadvantages
* Mixed Web (`React 19`) + Native (`React 18`) monorepo workspaces using `@evra-ui/icons` require `pnpm` non-hoisted isolation and dedicated CI verification (`GAP-002`).
* Expanding separate Web/Native/browser test cells increases Phase 05–06 CI runtime cost.

## 9. Consequences
* All Phase 02 architecture docs (`06-`, `09-`, `10-`, `21-`, `25-`, `37-`) synchronize `@evra-ui/icons` single-manifest rules alongside **`Officially Supported = NONE` (`TEST_PENDING`)**.
* Phase 05–06 smoke fixtures must explicitly verify Web `@evra-ui/icons` installs with zero `react-native`/`react-native-svg` installed AND Native installs with zero `react-dom`/CSS.

## 10. Alternatives Rejected
* **Option B (Unverified compatibility claims from docs):** Rejected (`RCR-008`, Maintainer ruling).
* **Option C (Dual conflicting `react` peer specs on `@evra-ui/icons` `v1.3.0`):** Rejected (`P253-FND-001`).

## 11. Related Requirements
* **Directly Addressed:** `PLR-001`, `PLR-002`, `PLR-008`, `PLR-009`, `PLR-018`, `DXR-001`, `RCR-008`.
* **Supporting:** `FR-037`, `FR-038`, `FR-047`, `NFR-011`, `NFR-018`, `PLR-003`, `PLR-006`, `CBR-009`, `CBR-010`, `CBR-013`.
* **Related:** `PLR-012`, `PLR-015`, `NFR-025`, `RCR-003`.

## 12. Related Open Questions
* `Q-001`, `Q-011`, `Q-012` *(Design `ACCEPTED` in `ADR-002` `v1.4.1` on `2026-12-17`; per-cell CI smoke verification for `RCR-008` remains pending Phases 05–07.)*

## 13. Related Architecture Documents
* [06-PACKAGE-ARCHITECTURE.md](../06-PACKAGE-ARCHITECTURE.md) (`EVRA-DOC-042`)
* [07-PACKAGE-DEPENDENCY-AND-BOUNDARY-RULES.md](../07-PACKAGE-DEPENDENCY-AND-BOUNDARY-RULES.md) (`EVRA-DOC-043`)
* [09-WEB-PLATFORM-ARCHITECTURE.md](../09-WEB-PLATFORM-ARCHITECTURE.md) (`EVRA-DOC-045`)
* [10-NATIVE-PLATFORM-ARCHITECTURE.md](../10-NATIVE-PLATFORM-ARCHITECTURE.md) (`EVRA-DOC-046`)
* [21-VERSIONING-AND-COMPATIBILITY-ARCHITECTURE.md](../21-VERSIONING-AND-COMPATIBILITY-ARCHITECTURE.md) (`EVRA-DOC-057`)

## 14. Validation Criteria
* Audit confirms `@evra-ui/icons` single-manifest peer agreement across `06-`, `07-`, `09-`, `10-`, `21-`, and `Verified = NONE`.
* Phase 05–07 CI executes `SMK-01`–`11` per cell (including clean Web `@evra-ui/icons` without `react-native-svg` & Native `@evra-ui/icons/native` without `react-dom`) before publishing `RCR-008` support rows.

## 15. Review History
* `2026-12-16` — `1.0.0` (`PROPOSED`): Initial Phase 02 compatibility proposal.
* `2026-12-16` — `1.1.0` (`PROPOSED`): Split Web vs. Native `peerDependencies` (`FND-002`).
* `2026-12-16` — `1.2.0` (`PROPOSED`): Phase 02.4 revision (`REVISE` by `Ezhil`): Verified (`NONE`) vs. Targeted vs. Unverified, 4-gate promotion.
* `2026-12-16` — `1.3.0` (`PROPOSED`): Phase 02.5.2 revision (`P251-COR-001`, `002`): bounded RN `<0.78.0`, split Next 14/15, multi-engine Playwright, per-cell promotion.
* `2026-12-16` — `1.4.0` (`PROPOSED`): Phase 02.5.4 Revision (`P253-FND-001`): Unified `@evra-ui/icons` single-manifest `peerDependencies.react: "^18.2.0 || ^19.0.0"` + optional `react-native-svg`, distinguished metadata vs. hoisting vs. entry-level runtime imports (`"."` vs. `"./native"` / `"react-native"`), and tagged unexecuted checks explicitly `TEST_PENDING`/`UNVERIFIED`.
* `2026-12-17` — `1.4.1` (`PROPOSED`): Phase 02.5.6 Coordinated Clarification (`P255-FND-006`): Reordered `@evra-ui/icons` root `"."` exports to `"browser"` -> `"react-native"` -> `"import"` -> `"require"` -> `"default"` matching `EVRA-ADR-009` `v1.5.0`.
* `2026-12-17` — `1.4.1` (`ACCEPTED`): Explicitly **`ACCEPTED`** by Maintainer (`Ezhil`, Phase 02.8 ruling following Phase 02.5.7 review [EVRA-DOC-106](../phase-02-5-7/70-PHASE-02-5-7-ADR-002-MAINTAINER-REVIEW.md)); `0` blocking findings, `P257-FND-001` (`LOW`) + `Officially Supported (VERIFIED) = NONE` & Per-Cell 4-Gate CI Smoke gates retained.

## 16. Supersession Information
* Internally updates `v1.4.0` via coordinated condition-order clarification (`v1.4.1`). Status: **`ACCEPTED`** (`2026-12-17` — `Ezhil`).
