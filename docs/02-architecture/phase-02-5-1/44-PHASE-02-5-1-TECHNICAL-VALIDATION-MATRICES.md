# Phase 02.5.1 Technical Validation Matrices

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-080` |
| **Title** | Phase 02.5.1 Technical Validation Matrices |
| **Version** | `1.0.0` |
| **Status** | `IN_REVIEW` |
| **Owner** | Principal Software Architect & Verification Engineer |
| **Reviewer** | Maintainer (`Ezhil` — Pending Phase 02.5.1 Review) |
| **Created Date** | `2026-12-16` |
| **Updated Date** | `2026-12-16` |
| **Purpose** | Provide engineering verification tables backing Workstreams A–D across runtime compatibility evidence, per-package module formats & type declarations, React Context singleton behavior across bundlers/runtimes, the mandatory `11`-scenario consumer smoke-test specification, Changesets release scenarios, and supply-chain release-gate blocking rules. |
| **Scope** | All `7` accepted public packages (`@evra-ui/tokens`, `theme`, `core`, `headless-web`, `react`, `native` [with `./headless`], `icons`) and associated verification gates `DVG-001`–`008` (`EVRA-DOC-073`). |
| **Related Documents** | [42-PHASE-02-5-1-OVERVIEW.md](./42-PHASE-02-5-1-OVERVIEW.md), [43-PHASE-02-5-1-INDEPENDENT-REVIEW-FINDINGS.md](./43-PHASE-02-5-1-INDEPENDENT-REVIEW-FINDINGS.md), [45-PHASE-02-5-1-CORRECTION-PLAN.md](./45-PHASE-02-5-1-CORRECTION-PLAN.md), [18-BUILD-AND-DISTRIBUTION-ARCHITECTURE.md](../18-BUILD-AND-DISTRIBUTION-ARCHITECTURE.md), [21-VERSIONING-AND-COMPATIBILITY-ARCHITECTURE.md](../21-VERSIONING-AND-COMPATIBILITY-ARCHITECTURE.md) |
| **Related Requirements** | `FR-005`, `FR-037`–`039`, `FR-046`–`048`, `NFR-011`–`018`, `NFR-025`, `NFR-029`–`030`, `PLR-001`–`018`, `DXR-001`–`004`, `DTR-013`–`014`, `RCR-001`–`010` |

---

## 1. Compatibility Evidence & Promotion Status Matrix (`EVRA-ADR-002` Review)

*Verified Runtime Support at Phase 02.5.1: **`NONE` (`0` combinations)**. Promotion requires passing all `4` CI gates (`pnpm pack` + consumer build/runtime smoke + behavioral/a11y parity + recorded matrix/changelog entry) **per matrix cell**.*

| Stack / Dependency Dimension | Current Classification (`Phase 02.5.1`) | Targeted Spec / Upstream Alignment (`Doc-Inspected 2026-12-16`) | Unverified / Audit Gaps (`P251-FND-001`–`002`) | Exact Promotion Evidence Required (`Phase 05–07`) |
|---|---|---|---|---|
| **Node.js Tooling (`engines.node`)** | **Targeted Candidate** (`>=20.11.0` LTS) | CI/build scripts require actively maintained LTS (`Node 20 LTS` / `22 LTS`; `PLR-018`) | Upstream Next.js min (`>=18.17`/`18.18`) is lower than EVRA contributor/CLI target (`>=20.11.0`); ESLint/Rollup execution untested. | Passing CI matrix across `Node 20 LTS` & `22 LTS` running `pnpm pack`, build, and `attw`. |
| **TypeScript (`dev` & consumer types)** | **Targeted Candidate** (`TS 5.x`) | Public `.d.ts`/`.d.cts` declarations compiled cleanly under strict compiler settings (`NFR-025`) | Potential nominal brand mismatch if `.d.mts` & `.d.cts` emit duplicate declarations (`P251-FND-007`). | `tsc --noEmit --strict` (`skipLibCheck: false`) across NodeNext, Bundler, and RN TS consumer apps. |
| **Web Core (`react` + `react-dom`)** | **Targeted Candidate** (`^18.2.0 \|\| ^19.0.0`) | Uses React `>=18` `useId()` (`PLR-006`) + `forwardRef` compatibility (`CBR-009`) | React `19` ref-as-prop deprecation vs. `18` `forwardRef` behavior untested in runtime suites. | Passing Vitest + Playwright smoke fixtures pinned separately on `React 18.2+` and `React 19.x`. |
| **Next.js (`14.x` / `15.x`)** | **Targeted Candidate** (`14.x` React 18; `15.x` Pages `18`/`19`, App `19`) | Documented App Router (`./server` + `'use client'`) & Pages Router SSR paths (`EVRA-DOC-045`) | Cell matrix needs separate `Next 14 (React 18)` vs. `Next 15 (React 19 App / 18 Pages)` promotion gates (`P251-FND-002`). | Packed-tarball `apps/nextjs-demo` build + SSR/CSR hydration + RSC boundary verification on each version pair. |
| **Evergreen Web Browsers (`PLR-003`)** | **Targeted Candidate** | Chromium, Firefox, WebKit/Safari supporting CSS Vars, `:focus-visible`, `prefers-reduced-motion` | Gate 2/3 lacked explicit Firefox/WebKit engine requirement & `display: contents` Safari accessibility check (`P251-FND-002`, `003`). | Cross-engine Playwright (`Chromium`, `Firefox`, `WebKit`) CSS var, Portal, focus-trap, & `WCAG 2.2 AA` checks. |
| **React Native (`>=0.74.0`) + Expo (`51` / `52`)** | **Targeted Candidate** (`react: ^18.2.0`) | `Expo 51` (`RN 0.74`) & `Expo 52` (`RN 0.76`, `unstable_enablePackageExports: false` default) | Open `>=0.74.0` upper bound conflicts with `react: ^18.2.0` when `RN 0.78+` uses `React 19` (`P251-FND-001`). | `apps/expo-demo` Metro bundle build passing under **both** `unstable_enablePackageExports: false` & `true` + Jest/`RNTL`. |
| **Metro `0.79+` / Expo `53+` / Native `React 19` / Vite `6+` / Next `16+` / PnP** | **Unverified** | Deferred until dedicated downstream test fixtures exist (`ADR-002` Sec. 4.3) | Zero architectural compatibility claim permitted. | Explicit maintainer-approved CI fixture suite + Gate 1–4 pass per cell. |
| **`React <=17.x`, `RN <=0.73`, `Node <=18.x`** | **Explicitly Excluded** | Missing `useId()`, legacy RN architecture, EOL Node (`ADR-002` Sec. 4.3) | N/A (unsupported legacy baseline). | Excluded permanently for `1.x` baseline (`BREAKING MAJOR` only if ever reconsidered). |

---

## 2. Per-Package Module Format, Exports & Type Declarations Matrix (`EVRA-ADR-009` Review)

*Validates independent ESM vs. CJS justification, Metro `resolverMainFields: ['react-native', 'browser', 'main']` vs. `packageExports: true` behavior (`metrobundler.dev`, verified `2026-12-16`), and `@arethetypeswrong/cli` type declaration alignment (`P251-FND-007`).*

| Package | Target Runtimes | Intended JS Outputs | Exports Conditions (Order) | Legacy Root Fields | Type Declarations Contract (`attw` Guarded) | Additional Format / Artifact Rules |
|---|---|---|---|---|---|---|
| `@evra-ui/tokens` | Node ESM/CJS scripts, Vite, Next, RN Jest (`require`), CSS consumers | Dual **ESM (`.mjs`)** + **CJS (`.cjs`)** + **static `.css`** | `.` (`import`, `require`), `./tokens.css` (`style`/`default`) | `main`, `module`, `types` | Matched `import.types` (`.d.mts` or shared wrapper) & `require.types` (`.d.cts`) + root `types` | Zero React deps; CSS emitter artifact `./tokens.css` exported statically (`ADR-004`). |
| `@evra-ui/theme` | Pure Node ESM/CJS tests, Next RSC & Client, Jest/RN Metro | Dual **ESM (`.mjs`)** + **CJS (`.cjs`)** | `.` (`import`, `require`) | `main`, `module`, `types` | Single canonical `.d.ts` structure or shared-type `.d.mts`/`.d.cts` avoiding TS nominal drift | Pure TS; zero `dom`/`react-native`; owns `themeCacheKey` & `calculateContrastRatio`. |
| `@evra-ui/core` | Shared React Web & RN (`Jest` CJS, Vite ESM, Next ESM/CJS) | Dual **ESM (`.mjs`)** + **CJS (`.cjs`)** | `.` (`import`, `require`) *(future optional subpaths)* | `main`, `module`, `types` | Matched `node16`/`nodenext` type conditions passing `attw` (`0` false CJS/ESM errors) | Zero EVRA deps; `react` peer only; React Context contracts avoid cross-module state drift. |
| `@evra-ui/headless-web` | React Web DOM, Next Client Components, Vite, JSDOM/Vitest | Dual **ESM (`.mjs`)** + **CJS (`.cjs`)** | `.` (`import`, `require`) *(all interactive modules `'use client'`)* | `main`, `module`, `types` | Matched `import.types` + `require.types` | Rollup `preserveModules: true` preserves verbatim `'use client'` banner on every client module. |
| `@evra-ui/react` | Next.js RSC (`./server`), Client Apps (`"."` / `./<comp>`), Pages SSR, Vite | Dual **ESM (`.mjs`)** + **CJS (`.cjs`)** + **CSS Modules bundles** | `.`, `./server`, `./<comp>`, `./styles.css`, `./<comp>.css`, `./reset.css` | `main`, `module`, `types` | Matched per-subpath `import.types` / `require.types` verified under `skipLibCheck: false` | `./server` strictly AST-verified hookless/contextless; `"sideEffects": ["./dist/**/*.css"]`. |
| `@evra-ui/native` | RN Metro (`0.74`/`0.76` legacy + `packageExports: true`), `jest-expo`, Expo Web | **CJS-first JS (`.cjs`/`.js`)** + **Conditioned ESM (`.mjs`)** | `.`, `./headless`, `./<comp>` (`react-native` → `require` → `import` → `default`) | `react-native` & `main` (**both → CJS `.js`/`.cjs`**), `types` | `react-native.types` + `require.types` + `import.types` | Top-level `"module"` omitted or secondary because Metro legacy uses `['react-native', 'browser', 'main']` (**not** `"module"`). `"react-native"` export condition precedes `"import"`. |
| `@evra-ui/icons` | Web `<svg>` treeshaking & RN `react-native-svg` (`optional` peer) | **Web:** Dual `.mjs`/`.cjs`<br>**Native:** CJS-ready JS (`./native`) | `.` (`react-native` → `import` → `require`), `./native` | `react-native` (→ Native JS), `main`, `module`, `types` | Separate clean Web & Native prop types (`aria-hidden` vs. `accessibilityLabel`) | Native build never pulls browser DOM `<svg>`; Web build never requires `react-native-svg`. |

---

## 3. React Context Singleton Verification Matrix (`EVRA-ADR-009` Workstream C2)

*Evaluates the Phase 02.4 CJS singleton wrapper (`dist/cjs/_internal/context.cjs`) honestly across real JS runtimes (`P251-FND-006`) and defines what can vs. cannot be guaranteed.*

| Environment / Failure Scenario | Single Copy (`ESM` + `CJS` Mixed) Behavior | Two Physical `node_modules` Copies Behavior | Specific Phase 02.5.1 Audit Risk Identified | Required Architecture Safeguard & CI Smoke Proof |
|---|---|---|---|---|
| **Desktop Node.js SSR (`import` + `require` same version)** | Works via CJS state wrapper if ESM re-exports CJS `module.exports` cleanly. | **FAILS silently without warning** unless deduplicated (`2` React Context objects created). | `Symbol.for()` cannot safely bridge mismatched schema copies across versions/realms. | Enforce `pnpm` single-peer hoist + dev-mode duplicate active-provider detector warning (`globalThis` counter for diagnostics ONLY, never state sharing). |
| **Next.js App Router (`'use client'` + Turbopack/Webpack)** | Hazardous if `_internal/context.cjs` lacks `"use client"` boundary preservation. | Breaks SSR/Client tree Context alignment across chunks. | Static `"use client"` compiler boundary may misclassify shared `.cjs` chunk (`P251-FND-006`). | Annotate shared client Context wrapper cleanly with `"use client"` (excluded from `./server`) and assert in `nextjs-demo` App Router build. |
| **Vite Dev (`optimizeDeps` + Browser ESM)** | Risky if `.mjs` imports private `../cjs/_internal/context.cjs` outside `"exports"`. | Breaks Context identity without `resolve.dedupe`. | Vite CJS->ESM pre-bundler vs. raw `.mjs` SSR transform can still fork Context graphs (`P251-FND-006`). | Run dedicated Vite ESM dev + build smoke fixture importing both ESM & CJS entry forms (`DVG-006`). |
| **Strict ESM Edge Runtimes (No Node `require()`)** | **BREAKS** if `.mjs` directly imports `.cjs` expecting Node CJS globals. | Unsupported across isolated isolates/VM realms. | Hard CJS dependency inside `.mjs` breaks CJS-free Edge workers (`P251-FND-006`). | Evaluate pure-ESM client bundle alignment or verify Edge compatibility in Next.js/Edge smoke checks during Phase 02.5.2 & Phase 05–06. |
| **React Native Metro (`0.74`/`0.76` CJS vs. Expo Web)** | Single CJS path in Native Metro avoids mixed ESM/CJS locally. | Metro Watchman/haste duplicate symlink breaks Context if monorepo misconfigured. | Mixed RN Jest (`require`) + Expo Web (`import`) must not resolve two `@evra-ui/theme` copies. | Lock `resolve.dedupe`/monorepo Metro peer hoisting and assert `expo-demo` + `jest-expo` smoke pass (`DVG-003`). |

---

## 4. Mandatory `11`-Scenario Consumer Smoke-Test Specification (`DVG-002`–`006`)

*No package or compatibility version may transition to `Officially Supported (Verified)` until **all relevant consumer smoke scenarios pass from real `pnpm pack` `.tgz` tarballs** (never workspace `src/` symlinks).*

| Smoke ID | Target Scenario (`ADR-002`/`009`) | Exact Pre-Condition / Harness | Observable Pass Assertion |
|---|---|---|---|
| `SMK-01` | **Tarball Layout & No-Source Leak (`RCR-007`)** | `pnpm pack` all `7` public packages into clean temp consumer directory | Tarballs contain compiled `dist/` + `package.json` + `README.md` + `LICENSE` (+ `THIRD_PARTY_NOTICES` if applicable); `0` `src/`, `__tests__/`, or internal scripts present. |
| `SMK-02` | **Package Exports & Types Audit (`attw`)** | Run `@arethetypeswrong/cli` (`node16`, `esmOnly`, `bundler`) across all `7` `.tgz` packs | `0` resolution errors, `0` false-ESM/CJS masquerading warnings, clean `./server`, `./headless`, and `.css` resolution. |
| `SMK-03` | **Strict Consumer TypeScript (`NFR-025`)** | Isolated TS `5.x` app (`strict: true`, `skipLibCheck: false`, `moduleResolution: nodenext` & `bundler`) | Zero TS compile errors across ESM & CJS imports, `ThemeSchema` augmentation, `onClick`/`onPress` separation, and zero accidental `any`. |
| `SMK-04` | **Plain JavaScript ESM (`.mjs`) Consumer** | Node.js LTS `.mjs` script + Vite plain `.js` consumer without TypeScript | Clean named ESM imports resolve all exported runtime helpers without TS transpile errors or CJS import crashes. |
| `SMK-05` | **Plain JavaScript CJS (`.cjs`) Consumer** | Node.js LTS `.cjs` `require()` smoke script | Clean `require("@evra-ui/...")` resolution of foundation & Web/SSR components without `ERR_REQUIRE_ESM`. |
| `SMK-06` | **Mixed ESM + CJS React Context Singleton** | Dual-entry test fixture importing `ThemeProvider` via `.mjs` and child hook via `.cjs` (same installed version) | Child `useTheme()` receives exact active `ThemeProvider` Context value (not default fallback), verified across Node SSR + Vite (`DVG-006`). |
| `SMK-07` | **Next.js App Router (`14.x` / `15.x`) RSC** | Packed tarball inside `apps/nextjs-demo` Server Component + Client Component pages | `@evra-ui/react/server` renders in pure RSC with `0` client JS hooks; interactive components retain `'use client'`; `0` runtime errors. |
| `SMK-08` | **Next.js Pages Router + Pre-Hydration SSR** | Next.js Pages SSR + `getThemeInitScript()` + `ThemeProvider mode="system"` | `0` hydration mismatch console warnings (`#418`/`#425`), `0` pre-paint dark/light FOUC, `display: contents` fallback & `getThemeProps()` verified cleanly. |
| `SMK-09` | **Web CSS Layer & Deduplication (`DVG-005`)** | Consumer importing `tokens.css`, `@evra-ui/react/styles.css`, and `@evra-ui/react/button.css` with custom override | Zero duplicate rule bloat when both full & per-component CSS loaded, clean `@layer evra` consumer override precedence without `!important`. |
| `SMK-10` | **Expo Metro (`packageExports: false` Default)** | `apps/expo-demo` (Expo `51`/`52` Metro default `unstable_enablePackageExports: false`) | Clean bundle via `"react-native"` / `"main"` fallback fields; `0` `.css`/DOM leakage; `@evra-ui/icons/native` works with & checks optional `react-native-svg`. |
| `SMK-11` | **Expo Metro (`packageExports: true` Opt-In)** | `apps/expo-demo` with `unstable_enablePackageExports: true` + `unstable_conditionNames: ['react-native', 'require', 'import']` | `"react-native"` condition resolves compiled RN entry before `"import"`; `@evra-ui/native/headless` excludes styled sheets cleanly. |

---

## 5. Changesets Release Scenario Matrix (`EVRA-ADR-011` Review — `P251-FND-009`)

*Compares the Phase 02.4 (`ADR-011` `v1.2.0`) draft wording against actual official `Changesets` behavior (`github.com/changesets/changesets`, verified `2026-12-16`) across real release triggers.*

| Release Trigger Scenario | Phase 02.4 Draft Outcome (`fixed` Core + `linked` Web+Native) | Actual Official `Changesets` Engine Behavior (`linked` on Web+Native Trap) | Corrected Phase 02.5.1 Recommended Policy (`tokens`/`theme`/`core` Fixed; `native` & `icons` Independent) |
|---|---|---|---|
| **1. `patch` in `@evra-ui/icons` only** | `@evra-ui/icons` bumps; all other `6` packages untouched (`0` churn). | Matches (because `icons` is outside `fixed`/`linked`). | `@evra-ui/icons` bumps (`+0.0.1`); zero bumps on remaining `6` packages. |
| **2. `patch` in `@evra-ui/native` only (`react` untouched)** | Intended: `@evra-ui/native` bumps; `@evra-ui/react` untouched. | Untouched `@evra-ui/react` does not publish immediately **UNTIL** `@evra-ui/react` is `2.0.0` — then ANY `patch` in `native` jumps `native` from `1.0.x` straight to **`2.0.0`**! | Removing `@evra-ui/native` from `linked` makes it **genuinely independent** (`1.0.1` never jumps to Web's `2.0.0`). |
| **3. Simultaneous `major` in `@evra-ui/react` + `patch` in `@evra-ui/native`** | Draft assumed independent platform progress. | **BREAKING DEFECT (`linked`):** `Changesets` bumps `@evra-ui/native` to **`MAJOR`** (`highest` bump across the `linked` array) in the exact same release! | Unlinking `@evra-ui/native` from `@evra-ui/react` keeps `@evra-ui/react` at `2.0.0` and `@evra-ui/native` cleanly at `1.0.1`. |
| **4. `minor`/`major` in `@evra-ui/tokens` (Shared Foundation `fixed`)** | `@evra-ui/tokens`, `theme`, `core` bump identically; dependents (`headless-web`, `react`, `native`) update `workspace:^` dependency ranges if bumped/crossed. | Foundation `fixed` group publishes identical highest version (`tokens`=`theme`=`core`); `Changesets` propagates `workspace:^` updates (`patch` or declared break) to dependent UI packages cleanly! | Foundation stays synchronized without cross-platform UI version entanglement; optional Web-only `linked` `[headless-web, react]` evaluates cleanly. |
| **5. Zero Changesets Present (`CI release check`)** | Zero packages released; zero empty commits/tags. | Zero releases triggered. | Zero packages published; Changesets status check passes on docs-only PRs. |

---

## 6. Supply-Chain, License/`NOTICE` & Three-Gate Release Matrix (`EVRA-ADR-011` Review)

*Defines exact enforcement rules and blocking triggers across Gates 1–3 (`P251-FND-010`, `P251-FND-011`). Note: EVRA UI checks represent engineering supply-chain governance, not formal legal counsel.*

| Gate / Control | Audited Artifact Surface | Pass Criteria | Hard Release-Blocking Failure Triggers | Exception / Failure Handling |
|---|---|---|---|---|
| **Gate 1 — Vulnerability Scanning (`pnpm audit` / Advisory Check)** | Full `pnpm-lock.yaml` transitive dependency tree (runtime vs. `devDependencies` scoped) | `0` unresolved `Critical`/`High` runtime CVEs; triaged `Moderate` advisories logged; any temporary `dev` waiver documented with expiry date. | Any unresolved `Critical` or `High` vulnerability in runtime dependency closure, or expired/undocumented advisory exception. | Fails CI job before Gate 2/3 publish step; requires dependency upgrade or time-bounded Maintainer waiver. |
| **Gate 2a — Transitive SPDX & `NOTICE` Check** | Direct + full transitive runtime closure (`dependencies` + bundled assets vs. optional `peerDependencies` & `devDependencies` audit) | All transitive runtime packages belong strictly to `{MIT, ISC, BSD-2-Clause, BSD-3-Clause, Apache-2.0, 0BSD}`; bundled `Apache-2.0`/`BSD` attributions packed into `THIRD_PARTY_NOTICES` / `NOTICE`. | Any copyleft license (`GPL`, `AGPL`, `LGPL`, `SSPL`, `MPL`), missing `license`, `"UNKNOWN"`, unverified `"SEE LICENSE IN ..."`, unapproved disjunctive `OR`, or missing required `NOTICE` in bundled tarball. | Hard failure (`UNAPPROVED / BLOCKED`). Disjunctive licenses (`(GPL-3.0 OR MIT)`) require explicit logged Maintainer exception entry. |
| **Gate 2b — Package Integrity & Tarball Hygiene** | `--frozen-lockfile`, `pnpm pack` `.tgz` contents, `attw`, SHA-512 artifact digest | `0` lockfile drift; tarball holds solely compiled `dist/` + `package.json` + `README.md` + `LICENSE` (+ `NOTICE`); `0` `src/`/`__tests__/`; `attw` clean; SHA-512 matches manifest. | Lockfile mismatch, missing `LICENSE`/`NOTICE`, leaked source/test/secret files, broken `exports`, or checksum mismatch. | Aborts before registry publish; zero partial package release (`Changesets` pre-flight check before `publish`). |
| **Gate 3 — OIDC Provenance & Signing Attestation** | Trusted GitHub Actions release workflow (`id-token: write` isolated from PR CI), clean tagged commit SHA, `npm publish --provenance` | Signed OIDC provenance (`Sigstore` attestation) bound strictly to clean tagged release commit on protected branch after Maintainer approval. | Unclean working tree, manual developer machine publish without OIDC, missing Maintainer approval tag, or elevated token permissions on untrusted PR runs. | Registry publish disabled entirely outside trusted release workflow; canary (`--tag next`) follows identical OIDC provenance gate. |
