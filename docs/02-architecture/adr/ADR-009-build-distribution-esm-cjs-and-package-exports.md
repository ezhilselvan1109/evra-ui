# EVRA-ADR-009 — Build Pipeline, Dual ESM/CJS Distribution & Public Package Exports

| Field | Value |
|---|---|
| **ADR Identifier** | `EVRA-ADR-009` |
| **Title** | Retained `Rollup + PostCSS + tsc` Pipeline, Per-Package ESM/CJS Policy, Singleton Context Protection, RSC Contract & Smoke-Gated Compatibility |
| **Status** | `PROPOSED` *(Revision Requested in Phase 02.3 — Updated v1.2.0 awaiting re-review)* |
| **Date** | `2026-12-16` |
| **Version** | `1.2.0` *(Phase 02.4 Revision)* |

---

## 1. Context
During Phase 02.3 review (`Ezhil`, `2026-12-16`), the Maintainer issued **`REVISE`** on `EVRA-ADR-009`: *"Retain Rollup + PostCSS + tsc. Revise dual ESM/CJS justification, React Context singleton protection, RSC boundaries and compatibility claims. Require package and consumer smoke tests before claiming support."* Specifically:
1. Build tooling (`Rollup + PostCSS + tsc --emitDeclarationOnly`) is retained cleanly.
2. Module format (`ESM` vs. `CJS`) must be justified **independently per package** rather than assumed dual everywhere.
3. React Context singleton protection must **NOT** claim `Symbol.for()` alone solves independently bundled copies.
4. Server-safe vs. client-only RSC contracts and compatibility claims vs. smoke-tested support require strict precision.

## 2. Problem Statement
For each of the 7 public packages (`@evra-ui/*`), which module format(s), export conditions, legacy Metro fallback fields, RSC boundary rules, and dual-package React Context singleton protections should EVRA UI standardize on atop Rollup + PostCSS + `tsc`, and what consumer smoke tests gate compatibility claims?

## 3. Decision Drivers
* Retain **Rollup + PostCSS (`postcss-modules` + `lightningcss`) + `tsc --emitDeclarationOnly`** for deterministic multi-entry JS chunks, CSS extraction (`ADR-004` `ACCEPTED`), and strict `.d.ts` fidelity (`NFR-025`).
* Justify ESM and CJS independently per package without blanket duplication.
* Guarantee mixed ESM/CJS Context identity within a single resolved package version without misrepresenting `Symbol.for()` across separate isolated bundles.
* Enforce hook-free Next.js RSC server entries (`@evra-ui/react/server`) vs. preserved `'use client'` client chunks (`PLR-005`).
* Separate **intended** compatibility targets (`ADR-002`) from **verified** support requiring packed tarball + consumer smoke tests (`RCR-007`, `DTR-013`).

## 4. Considered Options
1. **Build Pipeline (Retained):** **Option 2C — Hybrid `Rollup + PostCSS + tsc --emitDeclarationOnly`**.
2. **Per-Package Module Format Justification (Replacing Blanket Dual ESM+CJS Assumption):**

| Package (`ADR-001` `ACCEPTED`) | Intended Format(s) | Independent Technical Justification |
|---|---|---|
| `@evra-ui/tokens`, `@evra-ui/theme`, `@evra-ui/core` | **Dual ESM (`.mjs`) + CJS (`.cjs`)** | Executed across pure Node ESM tools, Vite/Next ESM apps, CommonJS Node scripts (`tokens` CSS build), and CJS Jest test presets (`RN` Jest resolves `core`/`theme` via `require`). |
| `@evra-ui/headless-web`, `@evra-ui/react` | **Dual ESM (`.mjs`) + CJS (`.cjs`)** (+ static `.css`) | ESM needed for Next.js App Router, Vite, and tree-shaking; CJS retained for Next.js Pages SSR CJS edges, legacy Jest/Node SSR tools, and mixed Node CJS consumers (`PLR-015`). |
| `@evra-ui/native` | **CJS-first JS (`.cjs`/`.js`) + Conditioned ESM (`.mjs`)** (with `"react-native"` pointing to Metro-ready compiled JS) | React Native Metro (`0.74`/`0.76`) & `jest-expo` resolve CJS cleanly by default (`unstable_enablePackageExports: false`), whereas `.mjs`-only breaks default Metro; dual `.cjs` + `.mjs` avoids friction if Expo web or ESM Metro (`SDK 53+`) enables exports. |
| `@evra-ui/icons` | **Platform-Split Entries:** Web (`./` `"default"` Dual `.mjs`/`.cjs`), Native (`./native` / `"react-native"` CJS-compatible RN SVG entry) | Web tree-shakes ES modules cleanly per icon; Native resolves `react-native-svg` safely via both `"react-native"` export condition and top-level `"react-native"` fallback without pulling Web DOM `<svg>`. |

3. **React Context Singleton Protection (Precise Dual-Package Hazard Architecture):**
   * **What `Symbol.for()` CANNOT Do:** Explicitly note that attaching contexts via `Symbol.for()` on `globalThis` does **NOT** reliably bridge multiple incompatible/isolated bundled versions (different npm package copies with mismatched state schemas, isolated VM contexts/edge workers, or Realm sandboxes).
   * **Two-Part Concrete Protection:**
     1. **Same-Package ESM/CJS Isolation (Official CJS State Wrapper Pattern):** Stateful Context definitions (`ThemeContext`, `Portal` stacking context, compound component contexts) are compiled **once** inside an internal CJS context module (`dist/cjs/_internal/theme-context.cjs`), and both `dist/cjs/*` and `dist/esm/*` re-export/bind directly from that single underlying CJS module — guaranteeing Node/bundlers never instantiate two `React.createContext()` instances for ESM vs. CJS within the installed package!
     2. **Cross-Copy Deduplication Discipline:** Document bundler/package-manager invariants (`pnpm` single peer resolution, Vite `resolve.dedupe`, Next.js server/client sharing) alongside a dev-mode singleton mismatch diagnostic warning if duplicate active providers are nested accidentally, verified via packed ESM+CJS mixed interop smoke tests.
4. **RSC-Safe vs. Client-Only Entry Contract (`@evra-ui/react`):**
   * **`@evra-ui/react/server` (Server-Safe Entry):** Built from dedicated hookless/effectless/contextless `STYLED_ONLY` components + token/theme helpers; zero `"use client"` directive; static AST lint gate guarantees zero `useState`/`useEffect`/`useContext`/`createContext` or browser globals (`PLR-004`, `FR-037`).
   * **Client Entries (`@evra-ui/react` root `"."`, `./button`, `./dialog`, `ThemeProvider`, `@evra-ui/headless-web`):** Compiled via Rollup (`preserveModules: true` + directive-preserving plugin) so **every compiled interactive module retains its verbatim `"use client"` prologue**, allowing Server Components to import interactive components directly without bundler stripping (`PLR-005`).
5. **Package `"exports"` + Platform Legacy Fallback Fields:**
   * Explicit `"exports"` map (`"."`, `"./server"`, `"./<comp>"`, `"./headless"`, `"./styles.css"`, `"./<comp>.css"`, `"./tokens.css"`, `"./reset.css"`), omitting `"./src/*"` (`FR-005`), `"sideEffects": ["*.css"]`.
   * Condition order: `"types"` → `"react-native"` (on native/icons) → `"import"` → `"require"` → `"default"`.
   * Top-level legacy fallback fields (`"main"`, `"module"`, `"types"`, and `"react-native"` on `@evra-ui/native` & `@evra-ui/icons`) pointing strictly to compiled `dist/` outputs so Metro (`unstable_enablePackageExports: false`) resolves cleanly without importing `src/`.

## 5. Proposed Decision *(Revised Proposal — Awaiting Maintainer Re-Review)*
**Proposed Recommendation: Retain `Rollup + PostCSS + tsc`, adopt package-justified ESM/CJS builds, enforce the CJS-shared-context wrapper + dedupe singleton protection (without overclaiming `Symbol.for()`), enforce strict `./server` vs. `'use client'` RSC boundaries, ship `"exports"` + Metro fallback fields, and gate ALL compatibility claims on packed-package + consumer smoke tests (`DVG-002`–`006`).**

## 6. Rationale
Tailoring ESM/CJS formats per package eliminates cargo-cult build duplication, routing shared `React.createContext()` instances through a single compiled CJS module stops mixed ESM/CJS split-brain bugs honestly (without relying on fragile `Symbol.for()` assumptions), strict `./server` vs. preserved `'use client'` chunks protect Next.js App Router, and gating support claims on packed-tarball smoke runs honors `ADR-002` (`REVISE`) & `RCR-007`–`008`.

## 7. Advantages
* Retains proven Rollup + PostCSS + `tsc` architecture matching accepted `EVRA-ADR-004`.
* Scientifically sound React Context singleton protection across ESM & CJS wrappers without `Symbol.for()` misconceptions.
* Clear per-package format rationale + default Metro (`unstable_enablePackageExports: false`) fallback resolution.
* Honest separation of intended targets from CI-tested consumer compatibility.

## 8. Disadvantages
* Mixed CJS state wrapper + Rollup `preserveModules` custom `tooling/` presets carry moderate maintenance complexity.
* `@evra-ui/tokens`/`theme`/`core`/`headless-web`/`react` tarballs still carry both `.mjs` and `.cjs` assets (consumer runtime bundles tree-shake ESM).
* No compatibility badge or version claim may be published before Phases 05–06 smoke fixtures pass.

## 9. Consequences
* Phases 05–06 MUST implement packed tarball smoke tests (`pnpm pack` + `attw`, Next.js App/Pages Router, Expo/Metro `packageExports: false` & `true`, plain JS ESM/CJS, strict TS `skipLibCheck: false`) before claiming compatibility (`DVG-002`–`006`).
* Zero build config files are created in Phase 02.4 (`Sec. 9`).

## 10. Alternatives Rejected
* **`tsc`-only / `tsup`-only:** Fails unified + per-component CSS & multi-entry `'use client'` splitting (`FND-001`).
* **`Symbol.for()` Context registry alone:** Insufficient across isolated bundler graphs / duplicate copies.
* **`"exports"` without Metro fallback fields:** Breaks RN `0.74`/`0.76` Metro defaults (`FND-002`).
* **Unverified compatibility claims from design docs:** Rejected by Maintainer (`2026-12-16`).

## 11. Related Requirements
* **Directly Addressed:** `FR-005`, `FR-037`, `FR-039`, `FR-048`, `TSR-008`, `PLR-005`, `PLR-012`, `PLR-015`, `DXR-002`.
* **Supporting:** `FR-038`, `FR-046`–`047`, `NFR-012`, `NFR-018`, `NFR-025`, `PLR-017`, `DXR-003`–`004`, `RCR-007`, `RCR-008`.
* **Related (`TARGET_PENDING` per `DEC-P1-002`):** `NFR-015` (`PROPOSED`), `NFR-016` (`PROPOSED`), `NFR-017`.

## 12. Related Open Questions
* `Q-004`, `Q-010`, `Q-013`, `Q-014` (`ADR-004` `ACCEPTED`), `Q-016`. *(Questions `Q-010`, `Q-013`, `Q-016` remain `OPEN` pending Maintainer re-review of this revised ADR and Phase 05–06 verification.)*

## 13. Related Architecture Documents
* [06-PACKAGE-ARCHITECTURE.md](../06-PACKAGE-ARCHITECTURE.md) (`EVRA-DOC-042`)
* [07-PACKAGE-DEPENDENCY-AND-BOUNDARY-RULES.md](../07-PACKAGE-DEPENDENCY-AND-BOUNDARY-RULES.md) (`EVRA-DOC-043`)
* [09-WEB-PLATFORM-ARCHITECTURE.md](../09-WEB-PLATFORM-ARCHITECTURE.md) (`EVRA-DOC-045`)
* [10-NATIVE-PLATFORM-ARCHITECTURE.md](../10-NATIVE-PLATFORM-ARCHITECTURE.md) (`EVRA-DOC-046`)
* [13-STYLING-ARCHITECTURE.md](../13-STYLING-ARCHITECTURE.md) (`EVRA-DOC-049`)
* [18-BUILD-AND-DISTRIBUTION-ARCHITECTURE.md](../18-BUILD-AND-DISTRIBUTION-ARCHITECTURE.md) (`EVRA-DOC-054`)

## 14. Validation Criteria
* CI must execute packed-tarball (`pnpm pack` + `@arethetypeswrong/cli`) + **actual consumer smoke tests**: Next.js App & Pages Router (`./server` vs. `'use client'`), Expo/Metro (`packageExports: false` & `true`), plain JS (`.mjs` + `.cjs`), strict TypeScript (`skipLibCheck: false`), CSS deduplication (`ADR-004`), and mixed ESM+CJS Context interop (`DVG-002`–`006`).

## 15. Review History
* `2026-12-16` — `1.0.0` (`PROPOSED`): Initial Phase 02 build/distribution ADR.
* `2026-12-16` — `1.1.0` (`PROPOSED`): Standardized Rollup + PostCSS + `tsc`, Metro fallbacks, Context guard (`FND-001`, `002`, `008`).
* `2026-12-16` — `1.2.0` (`PROPOSED`): **Phase 02.4 Revision (`REVISE` by Maintainer `Ezhil`):** Retained Rollup+PostCSS+`tsc`, added per-package ESM/CJS justification table, replaced `Symbol.for()` reliance with CJS state singleton wrapper + dedupe discipline, hardened `./server` AST/hookless contract vs. `'use client'`, and mandated consumer smoke tests before any compatibility claims.

## 16. Supersession Information
* Internally revises `v1.1.0` format, Context, and RSC details; supersedes `SRC-002` `L517` upon Maintainer approval. Remains `PROPOSED`.
