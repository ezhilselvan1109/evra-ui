# EVRA-ADR-002 — Runtime Compatibility Floors and Peer Dependencies

| Field | Value |
|---|---|
| **ADR Identifier** | `EVRA-ADR-002` |
| **Title** | Platform-Split Runtime Compatibility Tiers (`Verified` vs. `Targeted` vs. `Unverified`) & Smoke-Gated Support Policy |
| **Status** | `PROPOSED` *(Revision Requested in Phase 02.3 — Updated v1.2.0 awaiting re-review)* |
| **Date** | `2026-12-16` |
| **Version** | `1.2.0` *(Phase 02.4 Revision)* |

---

## 1. Context
`EVRA-DOC-006` (`ASM-005`, `Q-001`, `Q-011`, `Q-012`) and `EVRA-DOC-022` deferred minimum supported runtime floors to Phase 02. During Phase 02.3 review (`Ezhil`, `2026-12-16`), the Maintainer issued **`REVISE`** on `EVRA-ADR-002`: *"Revise compatibility floors. Distinguish supported, targeted and unverified versions. Require CI smoke tests before claiming support."* Because EVRA UI is still in pre-implementation documentation (`Phase 02.4`), reading official upstream docs informs **targeted** baselines only — **zero** versions have passed executable CI smoke suites yet.

## 2. Problem Statement
How should EVRA UI separate **Officially Supported (Verified)**, **Targeted (Candidate Engineering Design)**, and **Unverified / Excluded** runtime versions across React Web, React DOM, Next.js, React Native, Expo SDK, Metro, TypeScript, and Node.js, and what objective CI gate must pass before any targeted version may be promoted to officially supported?

## 3. Decision Drivers
* Never claim runtime support based solely on upstream documentation inspection or candidate peer ranges (`RCR-008`, Phase 02.4 mandate).
* Keep Web (`react` + `react-dom` + Next.js) and Native (`react` + `react-native` + Expo/Metro) compatibility dimensions cleanly separated (`FND-002`).
* Require React `>= 18.0` built-in `useId()` on React targets for deterministic hydration (`PLR-006`) without polyfills.
* Account explicitly for Metro `unstable_enablePackageExports` defaults across RN `0.74`/`0.76` vs. `0.79+` (`EVRA-ADR-009`).
* Enforce actively maintained Node.js LTS tooling (`PLR-018`) and strict TypeScript (`NFR-025`).

## 4. Considered Options
* **Option A — Three-Tier Compatibility Governance + Platform-Split Targets (`PROPOSED` Revision):**
  1. **`Officially Supported (Verified in CI)`:** **`NONE` (`0` versions at Phase 02.4).** Zero executable package builds or consumer smoke runs exist yet; public support claims remain strictly empty until CI passes.
  2. **`Targeted Candidate Matrix (Engineering Design Targets — Unverified Until CI Passes)`:**
     * **Build / CLI Tooling (`engines.node` & `TypeScript`):** Node.js `>=20.11.0` LTS (`20 LTS` / `22 LTS`); TypeScript strict declaration compatibility (`5.x`, verified under `skipLibCheck: false` per `NFR-025`).
     * **Shared Core (`@evra-ui/core`):** `peerDependencies: { "react": "^18.2.0 || ^19.0.0" }` (hooks/state types only; zero `react-dom` / `react-native`).
     * **Web (`@evra-ui/headless-web`, `@evra-ui/react`, Web `@evra-ui/icons`):** `peerDependencies: { "react": "^18.2.0 || ^19.0.0", "react-dom": "^18.2.0 || ^19.0.0" }`; targeted frameworks: React `18.2+` & `19.x`, Next.js `14.x` (`React 18`, upstream `Node >=18.17.0` min) & `15.x` (`Node >=18.18.0` min, Pages Router React `18`/`19`, App Router React `19` per `https://nextjs.org/docs`, doc-inspected `2026-12-16`), evergreen Chromium/Firefox/Safari (`PLR-003`).
     * **Native (`@evra-ui/native`, Native `@evra-ui/icons`):** `peerDependencies: { "react": "^18.2.0", "react-native": ">=0.74.0" }` (`react-native-svg` optional peer via `peerDependenciesMeta`); targeted managed stacks: Expo SDK `51` (`RN 0.74`, `React 18.2/18.3`) and Expo SDK `52` (`RN 0.76`, New Architecture default on new projects) per `https://docs.expo.dev` & `https://reactnative.dev` (doc-inspected `2026-12-16`), paired with Metro legacy fallback fields (`EVRA-ADR-009`) because `unstable_enablePackageExports` defaults to `false` in RN `0.74`/`0.76`.
  3. **`Unverified vs. Explicitly Excluded:`**
     * *Unverified / Deferred Evaluation:* Expo SDK `53+` / `RN 0.79+` (`unstable_enablePackageExports: true` default), Native `React 19` upgrades (`RN >=0.78+`), Next.js `16+`, React Router v7 / Remix / Vite 6+ bundler variants until dedicated CI fixtures are constructed and executed.
     * *Explicitly Excluded / Legacy Out-of-Scope:* `React <=17.x` (no native `useId()`), `React Native <=0.73`, EOL `Node.js <=18.x`.
* **Option B — Declare Targeted Versions Supported Immediately Based on Upstream Docs:** Rejected (`RCR-008` violation & Maintainer `REVISE` ruling).
* **Option C — React 19 / Next.js 15 / RN 0.76+ Exclusively:** Unnecessarily excludes active React `18.2` / Next.js `14` / Expo `51` codebases.

## 5. Proposed Decision *(Revised Proposal — Awaiting Maintainer Re-Review)*
**Proposed Recommendation: Option A — Maintain `Officially Supported (Verified)` = `NONE` during pre-implementation phases, adopt the platform-split Targeted Candidate baseline (`Web: React ^18.2.0 || ^19.0.0, Next.js 14/15`; `Native: React ^18.2.0, RN >=0.74, Expo 51/52`; `Node >=20.11.0`, `TS 5.x`), classify untested/newer combos as `Unverified`, and mandate passing CI smoke suites before any version enters the Officially Supported matrix.**

### How a Targeted Version Transitions to Officially Supported (`4`-Gate Promotion Rule)
A version combination moves from **Targeted** or **Unverified** to **Officially Supported (`Verified`)** **only when all 4 gates pass in CI and are recorded**:
1. **Tarball Packaging Gate:** Real `pnpm pack` artifact installation into an isolated consumer workspace (not workspace symlinked `src/`).
2. **Consumer Build & Runtime Smoke Suite:** Green execution of:
   * *Web:* `apps/nextjs-demo` (Next.js `14.x`/`15.x` App Router RSC `./server` + `'use client'` & Pages Router SSR) + React `18`/`19` Vite/browser smoke + plain JavaScript `.mjs`/`.cjs` consumer + strict `tsc` (`skipLibCheck: false`).
   * *Native:* `apps/expo-demo` Metro bundle build tested under **both** `unstable_enablePackageExports: false` and `true` + Jest/`RNTL` suite (`ADR-010`).
3. **Behavioral & Accessibility Parity Check:** Zero hydration mismatch warnings, CSS/StyleSheet rendering parity, and passing automated accessibility checks on the target fixture.
4. **Synchronized Matrix Update:** Exact tested versions, CI run reference, and commit SHA recorded in repository `RCR-008` compatibility table & release `CHANGELOG`.

## 6. Rationale
Separating `Verified (Supported)` vs. `Targeted` vs. `Unverified` eliminates false compatibility promises before implementation exists, separates Web React `18`/`19` + Next.js `14`/`15` cleanly from Native React `18.2`/`18.3` + RN `0.74`/`0.76` + Metro defaults, and anchors support claims strictly to reproducible CI smoke runs (`RCR-008`).

## 7. Advantages
* Eliminates all unverified support claims while preserving a clear, platform-accurate engineering target for Phase 05–06 scaffolding.
* Clearly separates Web (`react-dom`, Next.js) and Native (`react-native`, Expo, Metro) runtime dimensions and legacy fallback obligations.
* Prevents duplicate React runtime bugs via strict `peerDependencies` (`DXR-001`) and `useId()` hydration polyfill baggage (`PLR-006`).
* Objective 4-gate promotion rule integrates directly with `EVRA-ADR-009` and `EVRA-ADR-010` CI pipelines.

## 8. Disadvantages
* Supporting `^18.2.0 || ^19.0.0` targets on Web requires maintaining `React.forwardRef` compatibility (`CBR-009`) until a future `MAJOR` drops React 18.
* Expanding CI smoke fixtures across Next.js 14/15, Expo 51/52, Metro `packageExports: false`/`true`, and TypeScript/JS consumes additional CI runner time.
* Consumers cannot read an "officially supported" table until Phase 05–07 CI artifacts run.

## 9. Consequences
* All Phase 02 architecture docs (`09-`, `10-`, `21-`, `25-`, `37-`) MUST label runtime version tables **`Targeted Candidate (Unverified Pending CI Smoke Tests)`** rather than claiming confirmed runtime compatibility.
* Zero versions may be listed as "supported" in documentation until Phase 05–07 smoke passes (`RCR-008`).

## 10. Alternatives Rejected
* **Option B (Promote upstream docs directly to supported claims):** Rejected by Maintainer ruling (`2026-12-16`) — doc inspection is not runtime proof.
* **Option C (`React 19`/`RN 0.76+` only):** Drops too many active production LTS environments prematurely.

## 11. Related Requirements
* **Directly Addressed:** `PLR-001`, `PLR-002`, `PLR-008`, `PLR-009`, `PLR-018`, `DXR-001`, `RCR-008`.
* **Supporting:** `FR-037`, `FR-038`, `FR-047`, `NFR-011`, `PLR-003`, `PLR-006`, `CBR-009`, `CBR-010`, `CBR-013`.
* **Related:** `PLR-012`, `PLR-015`, `NFR-025`, `RCR-003`.

## 12. Related Open Questions
* `Q-001` (React & React Native floors), `Q-011` (Node.js LTS floor), `Q-012` (Next.js & Expo compatibility matrix). *(Remain `OPEN` pending Maintainer acceptance of this revised ADR and Phase 05–07 CI proof for `RCR-008`.)*

## 13. Related Architecture Documents
* [09-WEB-PLATFORM-ARCHITECTURE.md](../09-WEB-PLATFORM-ARCHITECTURE.md) (`EVRA-DOC-045`)
* [10-NATIVE-PLATFORM-ARCHITECTURE.md](../10-NATIVE-PLATFORM-ARCHITECTURE.md) (`EVRA-DOC-046`)
* [18-BUILD-AND-DISTRIBUTION-ARCHITECTURE.md](../18-BUILD-AND-DISTRIBUTION-ARCHITECTURE.md) (`EVRA-DOC-054`)
* [21-VERSIONING-AND-COMPATIBILITY-ARCHITECTURE.md](../21-VERSIONING-AND-COMPATIBILITY-ARCHITECTURE.md) (`EVRA-DOC-057`)

## 14. Validation Criteria
* Audit across Phase 02 docs confirms zero unverified versions are presented as runtime-proven support.
* Phase 05–07 CI runs verify `pnpm pack` installation + Next.js `14`/`15`, Expo `51`/`52` (`packageExports: false` & `true`), plain JS, and strict `tsc` (`skipLibCheck: false`) fixtures cleanly before publishing `RCR-008` support rows.

## 15. Review History
* `2026-12-16` — `1.0.0` (`PROPOSED`): Initial Phase 02 compatibility proposal.
* `2026-12-16` — `1.1.0` (`PROPOSED`): Split Web vs. Native `peerDependencies` and cited `2026-12-16` Expo/RN/Next.js docs (`FND-002`).
* `2026-12-16` — `1.2.0` (`PROPOSED`): **Phase 02.4 Revision (`REVISE` by Maintainer `Ezhil`):** Separated `Officially Supported (NONE yet)`, `Targeted Candidate`, and `Unverified / Excluded` tiers, expanded Next.js/Metro/TS dimensions, and established the 4-gate CI smoke-test promotion rule (`RCR-008`).

## 16. Supersession Information
* Internally revises `v1.1.0` peer/tier framing. Remains `PROPOSED` awaiting Maintainer re-review.
