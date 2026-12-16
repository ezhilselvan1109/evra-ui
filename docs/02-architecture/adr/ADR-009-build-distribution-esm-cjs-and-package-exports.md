# EVRA-ADR-009 — Build Pipeline, ESM/CJS Policy, Exports & Smoke Verification

| Field | Value |
|---|---|
| **ADR Identifier** | `EVRA-ADR-009` |
| **Title** | Retained `Rollup + PostCSS + tsc` Pipeline, Matched Condition Declarations, Metro `resolverMainFields`, Singleton Scope, `Strict-ESM Edge: UNVERIFIED` & 12-Scenario Smoke Contract |
| **Status** | `PROPOSED` *(Revision Requested in Phase 02.3 — Updated v1.3.0 in Phase 02.5.2 awaiting re-review)* |
| **Date** | `2026-12-16` |
| **Version** | `1.3.0` *(Phase 02.5.2 Revision — Decision B & `P251-COR-006`, `P251-COR-007`, `P251-COR-008`)* |

---

## 1. Context
During Phase 02.3 (`Ezhil`, `2026-12-16`), the Maintainer issued **`REVISE`** on `EVRA-ADR-009`: *"Retain Rollup + PostCSS + tsc. Revise dual ESM/CJS justification, React Context singleton protection, RSC boundaries and compatibility claims. Require package and consumer smoke tests before claiming support."* Phase 02.4 (`v1.2.0`) rejected solo `Symbol.for()` claims and justified per-package ESM/CJS builds. Phase 02.5.1 audit (`P251-FND-006`, `007`, `008`) exposed critical bundler/type risks, and the Maintainer issued **binding Decision B** in Phase 02.5.2: **classify Strict-ESM Edge compatibility explicitly as `UNVERIFIED`**, do not claim the CJS singleton wrapper works in strict-ESM Edge runtimes without proof, require per-condition TypeScript declarations (never relying on one top-level `"types"` alone), fix Metro legacy fallback assumptions (`resolverMainFields` ignores `"module"` by default), and enforce consumer smoke verification (`SMK-01`–`SMK-12`).

## 2. Problem Statement
How should EVRA UI structure `Rollup + PostCSS + tsc`, per-package ESM/CJS formats, conditional `"types"` (`.d.ts`/`.d.mts`/`.d.cts`), Metro fallback fields vs. `"exports"` ordering, honest React Context singleton runtime boundaries (explicitly marking Strict-ESM Edge `UNVERIFIED`), `@evra-ui/react` root `"."` vs. `./server` RSC separation, and all `12` consumer smoke scenarios?

## 3. Decision Drivers
* Retain **Hybrid `Rollup + PostCSS (postcss-modules + lightningcss) + tsc --emitDeclarationOnly`** (`EVRA-ADR-004` `ACCEPTED`).
* Enforce matched per-condition `"types"` declarations in `"exports"` verified under TS `moduleResolution: nodenext` (`skipLibCheck: false`) and `@arethetypeswrong/cli` (`attw`).
* Honor Metro default `resolverMainFields: ['react-native', 'browser', 'main']` (`metrobundler.dev`, inspected `2026-12-16` — does **not** use `"module"` by default) vs. `unstable_enablePackageExports: true` condition precedence.
* Bound React Context singleton guarantees honestly across Node CJS, Node ESM, Vite `optimizeDeps`, Next.js App Router/RSC, Metro, duplicate `node_modules` copies, isolated VM realms, and **`Strict-ESM Edge: UNVERIFIED`**.
* Enforce hookless/contextless `@evra-ui/react/server` vs. Rollup-preserved `'use client'` modules and `"sideEffects": ["./dist/**/*.css"]`.
* Prohibit all runtime support claims until real `pnpm pack` consumer smoke suites (`SMK-01`–`SMK-12`) execute and pass (`RCR-007`–`008`).

## 4. Considered Options
1. **Build Pipeline (Retained):** **Option 2C — Hybrid `Rollup + PostCSS + tsc --emitDeclarationOnly`**.
2. **Per-Package Module Formats, Condition Exports, Matched Declarations & Legacy Fallbacks (`P251-COR-007`):**

| Package (`ADR-001` `ACCEPTED`) | JS Outputs & Artifact Split | Legacy Root Fallbacks (`"exports"` Fallback Only) | Exact `"exports"` Conditions Order & Matched `"types"` Contract |
|---|---|---|---|
| `@evra-ui/tokens` | Dual **ESM (`.mjs`)** + **CJS (`.cjs`)** + static `./tokens.css` | `main` (`.cjs`), `module` (`.mjs`), `types` | `.`: `{ "import": { "types": ..., "default": ".mjs" }, "require": { "types": ..., "default": ".cjs" } }`; `./tokens.css`: CSS artifact (`ADR-004`). Justification: pure Node ESM tools, Vite/Next, RN Jest (`require`), CSS consumers. |
| `@evra-ui/theme` | Dual **ESM (`.mjs`)** + **CJS (`.cjs`)** | `main` (`.cjs`), `module` (`.mjs`), `types` | `.`: matched `"import"` + `"require"` conditional `"types"` resolving cleanly to canonical shared type definitions without nominal brand drift across TS `nodenext`. |
| `@evra-ui/core` | Dual **ESM (`.mjs`)** + **CJS (`.cjs`)** | `main` (`.cjs`), `module` (`.mjs`), `types` | `.`: matched `"import"` + `"require"` conditional `"types"` verified via `attw` (`node16`, `esmOnly`, `bundler`). Justification: RN Jest CJS `require()` + Web ESM tree-shaking. |
| `@evra-ui/headless-web` | Dual **ESM (`.mjs`)** + **CJS (`.cjs`)** (all client `'use client'`) | `main` (`.cjs`), `module` (`.mjs`), `types` | `.`: matched `"import"` + `"require"` `"types"`; Rollup `preserveModules: true` preserves `'use client'` per chunk. |
| `@evra-ui/react` | Dual **ESM (`.mjs`)** + **CJS (`.cjs`)** + static `.css` (`@layer evra`) | `main` (`.cjs`), `module` (`.mjs`), `types` | `.`, `./server`, `./<comp>`, `./styles.css`, `./<comp>.css`, `./reset.css` — every JS subpath declares matched per-condition `"types"` under `"import"` and `"require"` (`"sideEffects": ["./dist/**/*.css"]`). |
| `@evra-ui/native` | **CJS-first JS (`.cjs`/`.js`)** + **Conditioned ESM (`.mjs`)** | `react-native` & `main` (**both → compiled RN CJS**), `types` *(does NOT rely on `"module"` because Metro legacy uses `['react-native', 'browser', 'main']`)* | `.`, `./headless`, `./<comp>`: condition priority **`"react-native"` → `"require"` → `"import"` → `"default"`**, each with matched `"types"` so Metro `packageExports: true` always hits RN output before `"import"`. |
| `@evra-ui/icons` | **Platform-Split:** Web Dual (`.mjs`/`.cjs`), Native RN-SVG CJS JS (`./native`) | `react-native` (→ Native JS), `main`, `module`, `types` | `.`: `"react-native"` (RN SVG + matched `types`) → `"import"` → `"require"`; explicit `./native` subpath; Web omits `react-native-svg`. |

3. **React Context Singleton Protection & Environment-Specific Guarantees (Replacing Blanket CJS Wrapper Claims, `Decision B` & `P251-COR-006`):**
   * *Explicit Runtime Boundary Matrix (`EVRA-DOC-080` Sec. 3):*
     - **Node.js CJS (`require`) / Node.js ESM (`import`) within ONE resolved package version:** Shared compiled CJS state wrapper (`dist/cjs/_internal/context.cjs` carrying explicit `"use client"` annotation where consumed by Web) shares a single `React.createContext()` object across mixed `import`/`require` within one Node module graph — **verified only once `SMK-06` passes**.
     - **Vite Dev (`optimizeDeps`):** Pre-bundling `.mjs` importing private CJS internal chunks risks esbuild/SSR wrapper divergence; relies on `resolve.dedupe` and explicit `SMK-06` Vite smoke pass.
     - **Next.js App Router & RSC:** Internal Context module MUST remain inside `"use client"` boundary modules and strictly excluded from `./server`; verified in `SMK-07`.
     - **React Native Metro:** Resolves CJS natively (`main`/`react-native`), avoiding dual-format Context split locally when monorepo symlinks are deduplicated (`SMK-10`/`SMK-11`).
     - **Strict-ESM Edge Runtimes (Cloudflare Workers, Next.js Edge without Node CJS compat, Deno/strict-ESM isolates):** **CLASSIFIED STRICTLY AS `UNVERIFIED`.** Importing `dist/cjs/_internal/context.cjs` from `.mjs` is **incompatible** with CJS-free Edge runtimes (`require` unavailable); zero Edge singleton or bundle support is claimed unless an alternative pure-ESM build + dedicated Edge smoke suite (`SMK-12`) passes.
     - **Multiple Installed `node_modules` Copies / Isolated VM Realms:** Neither CJS wrappers nor `Symbol.for()` bridge distinct installed package versions or separate VM realms safely. Cross-copy protection relies strictly on peer deduplication (`pnpm` / `resolve.dedupe`) plus a dev-only `globalThis` active-provider counter warning (diagnostics **ONLY**, never sharing mutable Context references via `Symbol.for()`).
4. **RSC-Safe vs. Client-Only Entry Contract & `"sideEffects"` (`@evra-ui/react`, `P251-COR-008`):**
   * **`@evra-ui/react/server`:** Hookless, effectless, contextless `STYLED_ONLY` exports + token/theme helpers; zero `"use client"`; static AST gate bans `useState`/`useEffect`/`useContext`/`createContext`/browser globals (`PLR-004`, `FR-037`).
   * **`@evra-ui/react` Root `"."` & Interactive Subpaths (`./button`, `./dialog`, `ThemeProvider`, `@evra-ui/headless-web`):** Server Components importing zero-JS static primitives MUST import `@evra-ui/react/server` (recommended explicit RSC contract), whereas root `"."` and interactive entries retain module-level `"use client"` directives preserved by Rollup `preserveModules: true`.
   * **CSS Preservation (`ADR-004` `ACCEPTED`):** `"sideEffects": ["./dist/**/*.css"]` preserves package stylesheet imports while keeping component JS modules cleanly tree-shakeable.
5. **12-Scenario Consumer Smoke-Test Gate (`SMK-01`–`SMK-12`, Mandatory Before Support Claims):**
   `SMK-01` Tarball layout & zero-source leak (`pnpm pack`), `SMK-02` `attw` (`node16`, `esmOnly`, `bundler`), `SMK-03` strict `tsc` (`skipLibCheck: false`, `nodenext` & `bundler`), `SMK-04` plain JS `.mjs`, `SMK-05` plain JS `.cjs`, `SMK-06` mixed ESM+CJS Context singleton (Node + Vite), `SMK-07` Next.js App Router (`./server` + `'use client'`), `SMK-08` Next.js Pages SSR + `getThemeInitScript()`, `SMK-09` Web CSS `@layer evra` + deduplication (`DVG-005`), `SMK-10` Expo Metro (`unstable_enablePackageExports: false` legacy `react-native`/`main` fallback), `SMK-11` Expo Metro (`unstable_enablePackageExports: true` `"react-native"` precedence), and **`SMK-12` Strict-ESM Edge Worker Smoke (`UNVERIFIED` gate keeping Edge outside supported matrix until a dedicated Edge fixture passes)**.

## 5. Proposed Decision *(Revised Proposal v1.3.0 — Awaiting Maintainer Re-Review)*
**Proposed Recommendation: Retain `Rollup + PostCSS + tsc`, enforce per-condition matched `"types"` declarations (`attw`-validated), enforce Metro `resolverMainFields` (`react-native`/`main` CJS fallbacks + `"react-native"`-first `"exports"`), document honest Context singleton boundaries (`Strict-ESM Edge: UNVERIFIED` per Decision B), lock `@evra-ui/react/server` vs. `"use client"` + `"sideEffects": ["./dist/**/*.css"]`, and gate ALL compatibility claims on `SMK-01`–`SMK-12`.**

## 6. Rationale
Matched per-condition `"types"` eliminates TS `nodenext` / `attw` masquerading failures; aligning Native fallbacks to `resolverMainFields: ['react-native', 'browser', 'main']` prevents broken Metro assumptions around `"module"`; marking Strict-ESM Edge `UNVERIFIED` respects real CJS-wrapper limitations honestly; and expanding consumer smoke verification to `SMK-01`–`SMK-12` enforces `ADR-002` `v1.3.0` parity (`P251-COR-006`–`008`).

## 7. Advantages
* Retains proven `Rollup + PostCSS + tsc` architecture matching `ACCEPTED` `EVRA-ADR-004`.
* Scientifically honest runtime boundaries across Node, Vite, Next.js App/Pages, Metro, and `UNVERIFIED` Strict-ESM Edge (`Decision B`).
* Eliminates TS dual-declaration brand mismatch and `attw` `node16`/`esmOnly`/`bundler` errors (`C2`).
* Guarantees Metro compatibility across both default (`packageExports: false`) and opt-in (`true`) configurations (`C3`).

## 8. Disadvantages
* Matched `.d.ts` / `.d.cts` emission + `attw` verification and multi-fixture Vite/Next/Metro/Edge smoke harnesses add Phase 05–06 `tooling/` setup complexity.
* Consumers on CJS-free Strict-ESM Edge workers remain unsupported (`UNVERIFIED`) until `SMK-12` is engineered and verified cleanly.

## 9. Consequences
* Phases 05–06 implement Rollup/PostCSS/`tsc` configs generating per-condition `"types"` and `dist/` layouts passing `SMK-01`–`SMK-11` (with `SMK-12` tracking `UNVERIFIED` Edge readiness).
* Zero build manifests or package configs are created during Phase 02.5.2.

## 10. Alternatives Rejected
* **`tsc`-only / `tsup`-only:** Fails unified + per-component CSS & multi-entry `'use client'` splitting (`FND-001`).
* **Top-level `"types"` alone / claiming universal CJS singleton works in Strict-ESM Edge / relying on Metro `"module"` fallback:** Rejected (`Decision B`, `P251-COR-006`, `007`).

## 11. Related Requirements
* **Directly Addressed:** `FR-005`, `FR-037`, `FR-039`, `FR-048`, `TSR-008`, `PLR-005`, `PLR-012`, `PLR-015`, `DXR-002`.
* **Supporting:** `FR-038`, `FR-046`–`047`, `NFR-012`, `NFR-018`, `NFR-025`, `PLR-017`, `DXR-003`–`004`, `RCR-007`, `RCR-008`.
* **Related (`TARGET_PENDING` per `DEC-P1-002`):** `NFR-015` (`PROPOSED`), `NFR-016` (`PROPOSED`), `NFR-017`.

## 12. Related Open Questions
* `Q-004`, `Q-010`, `Q-013`, `Q-014` (`ADR-004` `ACCEPTED`), `Q-016`. *(Questions `Q-010`, `Q-013`, `Q-016` remain `OPEN` pending Maintainer re-review of `ADR-009` v1.3.0 and Phase 05–06 verification.)*

## 13. Related Architecture Documents
* [06-PACKAGE-ARCHITECTURE.md](../06-PACKAGE-ARCHITECTURE.md) (`EVRA-DOC-042`)
* [07-PACKAGE-DEPENDENCY-AND-BOUNDARY-RULES.md](../07-PACKAGE-DEPENDENCY-AND-BOUNDARY-RULES.md) (`EVRA-DOC-043`)
* [09-WEB-PLATFORM-ARCHITECTURE.md](../09-WEB-PLATFORM-ARCHITECTURE.md) (`EVRA-DOC-045`)
* [10-NATIVE-PLATFORM-ARCHITECTURE.md](../10-NATIVE-PLATFORM-ARCHITECTURE.md) (`EVRA-DOC-046`)
* [18-BUILD-AND-DISTRIBUTION-ARCHITECTURE.md](../18-BUILD-AND-DISTRIBUTION-ARCHITECTURE.md) (`EVRA-DOC-054`)
* [44-PHASE-02-5-1-TECHNICAL-VALIDATION-MATRICES.md](../phase-02-5-1/44-PHASE-02-5-1-TECHNICAL-VALIDATION-MATRICES.md) (`EVRA-DOC-080`)

## 14. Validation Criteria
* CI must execute packed-tarball (`pnpm pack` + `@arethetypeswrong/cli` across `node16`, `esmOnly`, `bundler`) and all applicable consumer smoke scenarios **`SMK-01`–`SMK-11`**, keeping **`SMK-12` (Strict-ESM Edge) `UNVERIFIED`** outside compatibility claims until an Edge worker smoke run passes cleanly (`DVG-002`–`006`).

## 15. Review History
* `2026-12-16` — `1.0.0` (`PROPOSED`): Initial Phase 02 build/distribution ADR.
* `2026-12-16` — `1.1.0` (`PROPOSED`): Standardized `Rollup + PostCSS + tsc`, Metro fallbacks, Context guard.
* `2026-12-16` — `1.2.0` (`PROPOSED`): Phase 02.4 revision (`REVISE` by `Ezhil`): per-pkg ESM/CJS justification, CJS singleton wrapper, AST `./server` vs `'use client'`.
* `2026-12-16` — `1.3.0` (`PROPOSED`): **Phase 02.5.2 Revision (`Decision B` & `P251-COR-006`–`008`):** Classified Strict-ESM Edge strictly as `UNVERIFIED` (`SMK-12`), replaced top-level `"types"` alone with matched per-condition `"types"` (`attw`), aligned Metro `resolverMainFields: ['react-native', 'browser', 'main']` (`"module"` non-authoritative) & `"react-native"`-first `"exports"`, tightened `@evra-ui/react` root `"."` vs. `"./server"` RSC contract, scoped `"sideEffects": ["./dist/**/*.css"]`, and standardized `SMK-01`–`SMK-12`.

## 16. Supersession Information
* Internally revises `v1.2.0` Edge classification, declarations, Metro fallback, and smoke coverage; supersedes `SRC-002` `L517` upon Maintainer acceptance. Remains `PROPOSED`.
