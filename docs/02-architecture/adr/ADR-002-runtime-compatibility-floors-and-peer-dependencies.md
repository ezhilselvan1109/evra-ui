# EVRA-ADR-002 — Runtime Compatibility Floors and Peer Dependencies

| Field | Value |
|---|---|
| **ADR Identifier** | `EVRA-ADR-002` |
| **Title** | Granular Platform-Split Runtime Compatibility Tiers (`Verified` vs. `Targeted` vs. `Unverified`), Bounded Native Peers & Per-Cell CI Promotion |
| **Status** | `PROPOSED` *(Revision Requested in Phase 02.3 — Updated v1.3.0 in Phase 02.5.2 awaiting re-review)* |
| **Date** | `2026-12-16` |
| **Version** | `1.3.0` *(Phase 02.5.2 Revision — Implements `P251-COR-001` & `P251-COR-002`)* |

---

## 1. Context
`EVRA-DOC-006` (`ASM-005`, `Q-001`, `Q-011`, `Q-012`) and `EVRA-DOC-022` deferred minimum supported runtime floors to Phase 02. During Phase 02.3 review (`Ezhil`, `2026-12-16`), the Maintainer issued **`REVISE`** on `EVRA-ADR-002`: *"Revise compatibility floors. Distinguish supported, targeted and unverified versions. Require CI smoke tests before claiming support."* Phase 02.4 (`v1.2.0`) introduced the Verified (`NONE`) vs. Targeted vs. Unverified split, and independent Phase 02.5.1 review (`P251-FND-001`, `P251-FND-002`) identified remaining precision gaps: (1) an unbounded `react-native >=0.74.0` peer range paired with `react ^18.2.0` conflicts when unverified `RN 0.78+` uses `React 19`, (2) Expo SDK compatibility vs. raw React Native combinations needed distinct separation, and (3) `Next.js 14` vs. `Next.js 15` and multi-engine `Chromium`/`Firefox`/`WebKit` promotion cells needed strict per-cell gating. Because EVRA UI remains pre-implementation, **zero** combinations have passed executable CI smoke suites yet.

## 2. Problem Statement
How should EVRA UI separate **Officially Supported (Verified)**, **Targeted (Candidate Engineering Design)**, and **Unverified / Excluded** runtime cells across React Web, React DOM, Next.js `14`/`15`, Browsers (`Chromium`/`Firefox`/`WebKit`), raw React Native, Expo SDK `51`/`52`, Metro, TypeScript, and Node.js, avoid peer conflicts between `@evra-ui/native` and `@evra-ui/core`, and define exact per-cell CI smoke promotion criteria?

## 3. Decision Drivers
* Never claim runtime support based solely on upstream documentation inspection or candidate peer ranges (`RCR-008`).
* Maintain `Officially Supported (Verified) = NONE` (`0` runtime claims) until real packed-package CI smoke suites execute and pass (`Phase 02.5.2`).
* Keep Web (`react` + `react-dom` + Next.js `14`/`15` + browsers) and Native (`react` + bounded `react-native` vs. Expo SDK `51`/`52` + Metro) compatibility dimensions explicitly separated (`FND-002`).
* Prevent silent `ERR_PNPM_PEER_DEP_ISSUES` conflicts between bounded Native `react: "^18.2.0"` and unverified `RN 0.78+` (`React 19`) installs, and clarify `pnpm` monorepo peer isolation when Web (`React 19`) and Native (`React 18`) apps coexist.
* Require React `>= 18.0` built-in `useId()` (`PLR-006`), Node.js LTS tooling (`PLR-018`), and strict TypeScript (`NFR-025`).

## 4. Considered Options
* **Option A — Granular Bounded Compatibility Governance + Strict Per-Cell Promotion (`PROPOSED` v1.3.0 Revision):**
  1. **`Officially Supported (Verified in CI)`:** **`NONE` (`0` matrix cells at Phase 02.5.2).** Zero executable package builds or consumer smoke runs exist yet; public support claims remain strictly empty until CI passes.
  2. **`Targeted Candidate Matrix (Engineering Design Targets — Unverified Until Per-Cell CI Smoke Passes)`:**
     * **Build / CLI Tooling (`engines.node` & `TypeScript`):** Node.js `>=20.11.0` LTS (`Node 20 LTS` / `22 LTS` verified separately in CI); TypeScript `5.x` strict declaration checks (`skipLibCheck: false` across `moduleResolution: nodenext` & `bundler`, `NFR-025`).
     * **Shared Core (`@evra-ui/core`):** `peerDependencies: { "react": "^18.2.0 || ^19.0.0" }` (hooks/state types only; zero `react-dom` / `react-native`). Mixed Web (`React 19`) + Native (`React 18`) workspace monorepos MUST keep `pnpm` `shamefully-hoist=false` per-package isolation so `@evra-ui/core` resolves cleanly against each app's installed React copy without hoisting mismatches.
     * **Web (`@evra-ui/headless-web`, `@evra-ui/react`, Web `@evra-ui/icons`):**
       * `peerDependencies: { "react": "^18.2.0 || ^19.0.0", "react-dom": "^18.2.0 || ^19.0.0" }`.
       * *Split Next.js Candidate Cells (`nextjs.org/docs`, doc-inspected `2026-12-16`):* **Next.js `14.x` (`React 18.2+`, Pages & App Router)** AND **Next.js `15.x` (`React 18` or `19` Pages Router; `React 19` App Router)** evaluated as separate test cells under Node `>=20.11.0`.
       * *Split Browser Engine Cells (`PLR-003`):* Desktop & mobile evergreen **Chromium**, **Firefox**, and **WebKit (Safari)** tested via multi-engine Playwright suites.
     * **Native (`@evra-ui/native`, Native `@evra-ui/icons`):**
       * *Bounded Candidate Peer Range (`P251-COR-001`):* `peerDependencies: { "react": "^18.2.0", "react-native": ">=0.74.0 <0.78.0" }` (`react-native-svg` optional peer via `peerDependenciesMeta`). Bounding `<0.78.0` alongside `react: "^18.2.0"` matches React `18.x` Native generations explicitly and prevents misleading consumers on `RN 0.78+`/`React 19` into assuming forward support before smoke testing.
       * *Separated Native Cells (`docs.expo.dev` & `reactnative.dev`, doc-inspected `2026-12-16`):*
         1. **Expo Managed SDK `51`:** Paired `RN 0.74` + `React 18.2/18.3` + Metro `unstable_enablePackageExports: false` default (`EVRA-ADR-009`).
         2. **Expo Managed SDK `52`:** Paired `RN 0.76` + `React 18.3` (New Architecture default on new projects) + Metro `unstable_enablePackageExports: false` default & opt-in `true` smoke check.
         3. **Bare / Raw React Native CLI:** `RN 0.74.x`–`0.77.x` paired with `React 18.2/18.3` (verified independently of Expo managed plugins).
  3. **`Unverified vs. Explicitly Excluded:`**
     * *Unverified (Outside Support Claims Unless Dedicated CI Matrix Cell Passes):* **`Strict-ESM Edge Runtimes` (`UNVERIFIED` per `EVRA-ADR-009` Decision B)**, **Expo SDK `53+` / `RN 0.78+` / `0.79+` (`React 19` + `unstable_enablePackageExports: true` default)**, **Next.js `16+`**, **React Router v7 / Remix / Vite `6+`**, and **Yarn PnP**.
     * *Explicitly Excluded / Legacy Out-of-Scope:* `React <=17.x` (no native `useId()`), `React Native <=0.73`, EOL `Node.js <=18.x`.
* **Option B — Declare Targeted Versions Supported Immediately Based on Upstream Docs:** Rejected (`RCR-008` violation & Maintainer `REVISE` ruling).
* **Option C — Unbounded `react-native >=0.74.0` + Single Package-Wide Promotion Stamp:** Rejected (`P251-FND-001`, `P251-FND-002`) — permits React 18/19 peer mismatches on `0.78+` and extrapolates green Next.js 15 Chromium tests onto untested Next.js 14 / Safari cells.

## 5. Proposed Decision *(Revised Proposal v1.3.0 — Awaiting Maintainer Re-Review)*
**Proposed Recommendation: Option A — Preserve `Officially Supported (Verified)` = `NONE` (`0` versions), adopt bounded platform-split Targeted Candidate cells (`Web: React ^18.2.0 || ^19.0.0, Next.js 14 [R18] & 15 [R18/R19], Chromium/Firefox/WebKit`; `Native: react ^18.2.0 + react-native >=0.74.0 <0.78.0 across bare RN 0.74–0.77 and Expo SDK 51/52`; `Node >=20.11.0`, `TS 5.x`), keep Strict-ESM Edge & `RN 0.78+`/`Expo 53+` `UNVERIFIED`, and enforce strict Per-Cell 4-Gate CI Promotion.**

### Per-Cell 4-Gate Promotion Rule (No Package-Wide Extrapolation)
A compatibility cell (exact **Package Version + Framework + React Version + Bundler/Runtime + Browser Engine**) transitions from **Targeted** or **Unverified** to **Officially Supported (`Verified`)** **only when all 4 gates pass for that exact cell** (passing Next.js `15` App Router on Chromium NEVER promotes Next.js `14`, WebKit, or Native `Expo 52`):
1. **Tarball Packaging Gate (`SMK-01`–`SMK-05`):** Real `pnpm pack` `.tgz` installation into an isolated consumer workspace (never `src/` workspace symlinks), `attw` clean, plain JS `.mjs`/`.cjs`, strict `tsc --noEmit` (`skipLibCheck: false`).
2. **Cell Runtime & Framework Smoke Suite (`SMK-06`–`SMK-12`):**
   * *Web Cells:* Dedicated fixture builds for `Next.js 14 (React 18)`, `Next.js 15 App Router (React 19, ./server + 'use client')`, `Next.js 15 Pages Router (React 18/19)`, Vite CSR, and mixed ESM+CJS Context singleton (`SMK-06`–`SMK-09`). (`SMK-12` Strict-ESM Edge remains `UNVERIFIED` until its dedicated Edge fixture passes.)
   * *Native Cells:* Dedicated builds for `Expo SDK 51 (RN 0.74)`, `Expo SDK 52 (RN 0.76)`, and bare `RN 0.74–0.77` CLI tested under **both** `unstable_enablePackageExports: false` and `true` (`SMK-10`–`SMK-11`) + Jest/`RNTL`.
3. **Cross-Engine Behavioral & Accessibility Parity Gate:** Zero hydration mismatch warnings, CSS/StyleSheet rendering parity, and passing automated accessibility checks across **Chromium, Firefox, and WebKit** Playwright runs on Web cells (`PLR-003`, `WCAG 2.2 AA`) or VoiceOver/TalkBack fixture checks on Native cells.
4. **Cell-Specific Provenance Record:** Exact tested tuple (`framework`, `react`, `engine/bundler`, `CI run URL/ID`, `commit SHA`) recorded in repository `RCR-008` compatibility table & release `CHANGELOG`.

## 6. Rationale
Bounding `@evra-ui/native`'s candidate peer range (`react-native >=0.74.0 <0.78.0`, `react ^18.2.0`) eliminates false peer collisions on `RN 0.78+` while keeping upgrade headroom clean, splitting Expo vs. raw React Native and Next.js `14` vs. `15` prevents cross-framework extrapolation, and requiring Chromium/Firefox/WebKit verification per Web cell closes real browser parity gaps (`PLR-003`, `P251-FND-002`).

## 7. Advantages
* Eliminates unverified support claims (`Verified = NONE`) and blocks extrapolating a single Chromium/Next 15 run onto WebKit or Next 14.
* Cleanly aligns Native peer bounds (`<0.78.0`) with `react ^18.2.0` while protecting mixed Web (`React 19`) + Native (`React 18`) `pnpm` monorepos.
* Distinguishes raw React Native CLI runs from Expo SDK `51`/`52` managed environments cleanly.
* Integrates `SMK-01`–`SMK-12` (`EVRA-ADR-009`) directly into cell-level release promotion gates (`RCR-008`).

## 8. Disadvantages
* Expanding separate CI smoke cells for `Next 14`, `Next 15 (R18/R19)`, `Chromium/Firefox/WebKit`, `Expo 51/52`, and bare `RN 0.74–0.77` increases Phase 05–06 CI matrix runtime cost.
* Bounded `<0.78.0` requires an explicit future `MINOR`/`MAJOR` compatibility cell verification + ADR update before `@evra-ui/native` opens `>=0.78.0` / `React 19` peers.
* Zero versions may carry an "officially supported" badge prior to Phase 05–07 smoke passes.

## 9. Consequences
* All Phase 02 architecture docs (`09-`, `10-`, `21-`, `25-`, `37-`) label runtime tables **`Targeted Candidate (Unverified Pending Per-Cell CI Smoke Tests)`** with `Verified = NONE`.
* Phase 05–06 CI builds implement cell-granular matrices tracking `RCR-008` tuples explicitly.

## 10. Alternatives Rejected
* **Option B (Promote upstream docs directly to supported claims):** Rejected by Maintainer ruling (`2026-12-16`).
* **Option C (Unbounded `RN >=0.74.0` + `React 18` peer + package-wide promotion stamp):** Rejected (`P251-COR-001`, `P251-COR-002`).

## 11. Related Requirements
* **Directly Addressed:** `PLR-001`, `PLR-002`, `PLR-008`, `PLR-009`, `PLR-018`, `DXR-001`, `RCR-008`.
* **Supporting:** `FR-037`, `FR-038`, `FR-047`, `NFR-011`, `PLR-003`, `PLR-006`, `CBR-009`, `CBR-010`, `CBR-013`.
* **Related:** `PLR-012`, `PLR-015`, `NFR-025`, `RCR-003`.

## 12. Related Open Questions
* `Q-001` (React & React Native floors), `Q-011` (Node.js LTS floor), `Q-012` (Next.js & Expo compatibility matrix). *(Remain `OPEN` pending Maintainer acceptance of this revised ADR and Phase 05–07 per-cell CI smoke proof for `RCR-008`.)*

## 13. Related Architecture Documents
* [09-WEB-PLATFORM-ARCHITECTURE.md](../09-WEB-PLATFORM-ARCHITECTURE.md) (`EVRA-DOC-045`)
* [10-NATIVE-PLATFORM-ARCHITECTURE.md](../10-NATIVE-PLATFORM-ARCHITECTURE.md) (`EVRA-DOC-046`)
* [18-BUILD-AND-DISTRIBUTION-ARCHITECTURE.md](../18-BUILD-AND-DISTRIBUTION-ARCHITECTURE.md) (`EVRA-DOC-054`)
* [21-VERSIONING-AND-COMPATIBILITY-ARCHITECTURE.md](../21-VERSIONING-AND-COMPATIBILITY-ARCHITECTURE.md) (`EVRA-DOC-057`)
* [44-PHASE-02-5-1-TECHNICAL-VALIDATION-MATRICES.md](../phase-02-5-1/44-PHASE-02-5-1-TECHNICAL-VALIDATION-MATRICES.md) (`EVRA-DOC-080`)

## 14. Validation Criteria
* Audit confirms `Officially Supported (Verified)` = `NONE` across all Phase 02 docs and `EVRA-DOC-080` matrices align cleanly.
* Phase 05–07 CI enforces per-cell promotion across `Next 14 (R18)`, `Next 15 (R18 Pages / R19 App)`, `Chromium/Firefox/WebKit` (`PLR-003`), `Expo 51/52`, and bare `RN 0.74–0.77` before publishing `RCR-008` support rows.

## 15. Review History
* `2026-12-16` — `1.0.0` (`PROPOSED`): Initial Phase 02 compatibility proposal.
* `2026-12-16` — `1.1.0` (`PROPOSED`): Split Web vs. Native `peerDependencies` and cited `2026-12-16` Expo/RN/Next.js docs (`FND-002`).
* `2026-12-16` — `1.2.0` (`PROPOSED`): Phase 02.4 revision (`REVISE` by `Ezhil`): separated Verified (`NONE`) vs. Targeted vs. Unverified, defined 4-gate promotion rule.
* `2026-12-16` — `1.3.0` (`PROPOSED`): **Phase 02.5.2 Revision (`P251-COR-001`, `P251-COR-002`):** Bounded Native peer candidate `react-native: ">=0.74.0 <0.78.0"` alongside `react: "^18.2.0"`, added dual-React `pnpm` isolation guidance, split Expo vs. bare RN and Next.js `14` vs. `15`, added Chromium/Firefox/WebKit under Gate 3, kept Strict-ESM Edge `UNVERIFIED`, and enforced strict per-cell promotion granularity.

## 16. Supersession Information
* Internally revises `v1.2.0` peer bounds and per-cell promotion rules. Remains `PROPOSED` awaiting Maintainer re-review.
