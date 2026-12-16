# Build and Distribution Architecture

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-054` |
| **Title** | Build and Distribution Architecture |
| **Version** | `1.2.0` |
| **Status** | `IN_REVIEW` |
| **Owner** | Build & Release Architect |
| **Reviewer** | Maintainer (Pending Review) |
| **Created Date** | `2026-12-16` |
| **Updated Date** | `2026-12-16` |
| **Purpose** | Define the retained `Rollup + PostCSS + tsc` compilation pipeline, per-package ESM/CJS module format justification, Context singleton protection, RSC server vs. client boundary contracts, `"exports"` + legacy Metro fallback fields, tree-shaking, and smoke-gated compatibility verification. |
| **Scope** | Compilation, module format (`Q-013`), public entry points (`Q-010`), RSC contracts, CSS distribution (`ADR-004` `ACCEPTED`), Context singleton protection, and build tools (`Q-016`) across the accepted 7 `@evra-ui/*` packages (`ADR-001` `ACCEPTED`, `ADR-009` `PROPOSED` v1.2.0). |
| **Related Documents** | [05-MONOREPO-AND-TOOLING-ARCHITECTURE.md](./05-MONOREPO-AND-TOOLING-ARCHITECTURE.md), [06-PACKAGE-ARCHITECTURE.md](./06-PACKAGE-ARCHITECTURE.md), [07-PACKAGE-DEPENDENCY-AND-BOUNDARY-RULES.md](./07-PACKAGE-DEPENDENCY-AND-BOUNDARY-RULES.md), [13-STYLING-ARCHITECTURE.md](./13-STYLING-ARCHITECTURE.md), [21-VERSIONING-AND-COMPATIBILITY-ARCHITECTURE.md](./21-VERSIONING-AND-COMPATIBILITY-ARCHITECTURE.md), [ADR-009](./adr/ADR-009-build-distribution-esm-cjs-and-package-exports.md) |
| **Related Requirements** | `FR-005`, `FR-037`–`FR-039`, `FR-046`–`FR-048`, `TSR-008`, `NFR-012`, `NFR-015` (`TARGET_PENDING`), `NFR-016` (`TARGET_PENDING`), `NFR-017` (`TARGET_PENDING`), `NFR-018`, `NFR-025`, `PLR-005`, `PLR-012`, `PLR-015`, `PLR-017`, `DXR-002`–`004`, `RCR-007`–`008` |

---

## 1. Retained Build Pipeline: Hybrid Rollup + PostCSS + `tsc` (`ADR-004` `ACCEPTED` / `ADR-009` `PROPOSED` v1.2.0)

```mermaid
flowchart LR
    SRC["Strict TS Source + *.module.css (src/)"] --> TOK_EMIT["1. Token CSS Var & TS Schema Build (@evra-ui/tokens)"]
    TOK_EMIT --> JS_BLD["2. Rollup Compilation (Per-Package ESM/CJS + preserveModules + 'use client' banners)"]
    SRC --> DTS_BLD["3. TypeScript Emitter (tsc --emitDeclarationOnly -> dist/types/*.d.ts + .d.cts)"]
    SRC --> CSS_BLD["4. PostCSS + LightningCSS Web Pipeline -> dist/styles.css + component .css (@layer evra)"]
    JS_BLD --> MAN["5. package.json 'exports' + legacy fallback fields + 'sideEffects' + MIT LICENSE/NOTICE"]
    DTS_BLD --> MAN
    CSS_BLD --> MAN
    MAN --> PACK["6. Tarball + Consumer Smoke Gate (pnpm pack, attw, Next.js, Expo/Metro, JS, strict TS)"]
```

---

## 2. Architecture Decisions (`ADR-009` `PROPOSED` v1.2.0)

### 2.1 Per-Package Module Format Justification (`Q-013`, Replacing Blanket Dual-Format Assumption)
EVRA UI does **not** force identical dual-format output blindly across every package; each package justifies ESM vs. CJS independently:

| Package (`ADR-001` `ACCEPTED`) | Planned Output Format(s) | Package-Specific Technical Rationale |
|---|---|---|
| `@evra-ui/tokens`, `@evra-ui/theme`, `@evra-ui/core` | **Dual ESM (`.mjs`) + CJS (`.cjs`)** | Shared foundation packages run inside ESM Node scripts, Vite/Next App Router ESM, CJS Node build steps, and CJS React Native `Jest` presets (`require()` resolution). |
| `@evra-ui/headless-web`, `@evra-ui/react` | **Dual ESM (`.mjs`) + CJS (`.cjs`)** + static `.css` | ESM enables Rollup/Vite tree-shaking & App Router RSC separation; CJS preserves Next.js Pages SSR CJS edges, legacy Jest CJS runners, and plain CJS Node SSR consumers (`PLR-015`). |
| `@evra-ui/native` | **CJS-first JS (`.cjs`/`.js`) + Conditioned ESM (`.mjs`)** | React Native Metro (`0.74`/`0.76`) and `jest-expo` expect CJS / Babel-compatible JS by default (`unstable_enablePackageExports: false`), while conditioned `.mjs` supports Metro `packageExports: true` and Expo Web targets. |
| `@evra-ui/icons` | **Platform-Split:** Web (Dual `.mjs`/`.cjs`), Native (`./native` CJS-compatible RN SVG entry) | Web icons tree-shake cleanly via ES modules; Native isolates `react-native-svg` safely behind both `"react-native"` export condition and top-level `"react-native"` legacy fallback. |

### 2.2 React Context Dual-Package Singleton Protection (`FND-008`, Revised `ADR-009` v1.2.0)
* **Limit of `Symbol.for()`:** `Symbol.for()` on `globalThis` does **NOT** guarantee shared React Context identity across independently bundled package copies, mismatched package versions, or isolated execution realms and is **rejected** as a standalone safeguard.
* **Two-Part Concrete Safeguard:**
  1. **Official CJS State Wrapper Pattern (Same-Copy ESM/CJS Isolation):** Stateful Context objects (`ThemeContext`, Portal stack context, compound contexts) are compiled once into an internal CJS context module (`dist/cjs/_internal/context.cjs`), and both CJS (`dist/cjs/*`) and ESM (`dist/esm/*`) wrappers import that identical CJS singleton — guaranteeing mixed `import` + `require` resolutions within a resolved copy always read the exact same `React.createContext()` identity.
  2. **Peer Deduplication & Mismatch Diagnostics:** Document `pnpm` single-version peer hoisting, Vite `resolve.dedupe`, and Next.js bundling invariants alongside a dev-mode mismatch diagnostic if duplicate providers ever render simultaneously, verified via packed ESM+CJS consumer smoke tests (`DVG-006`).

### 2.3 Server-Safe vs. Client-Only RSC Entry Contract & Package Exports (`Q-010`, `FR-005`)
* **Hookless `@evra-ui/react/server` Entry:** Contains strictly verified hookless, effectless, contextless `STYLED_ONLY` components + token/theme helpers (zero `"use client"`, enforced by static AST checks barring `useState`, `useEffect`, `useContext`, `createContext`, or browser globals, `FR-037`, `PLR-004`).
* **Per-Entry `"use client"` Client Bundles (`PLR-005`):** Interactive modules (`ThemeProvider`, `@evra-ui/headless-web`, `@evra-ui/react` root & interactive subpaths) compile via Rollup `preserveModules: true` + directive-preserving plugins so every compiled interactive chunk retains its verbatim `"use client"` prologue without bundler stripping.
* **Strict `"exports"` & Legacy Metro Fallback Fields (`FND-002`):** Exposes `"."`, `"./server"`, `"./<comp>"`, `"./headless"` (native subpath), `"./styles.css"`, `"./<comp>.css"`, `"./tokens.css"`, `"./reset.css"` (omitting `./src/*`), ordered `"types"` → `"react-native"` (native/icons) → `"import"` → `"require"` → `"default"`, paired with top-level legacy fields (`"main"`, `"module"`, `"types"`, `"react-native"`) for Metro defaults (`"sideEffects": ["*.css"]`).

### 2.4 Retained Build Pipeline (`ADR-004` `ACCEPTED`, `Q-016`) & Verification Gate
* **Rollup + PostCSS (`postcss-modules` + `lightningcss`) + `tsc --emitDeclarationOnly`:** Retained for deterministic CSS deduplication (`styles.css` + per-component `.css` in `@layer evra`, verified downstream per `DVG-005`) and exact `skipLibCheck: false` declarations (`NFR-025`).
* **Smoke-Gated Compatibility Policy (`ADR-002`/`009` v1.2.0):** Intended targets remain **unverified** until CI passes packed-package (`pnpm pack` + `attw`) and real consumer smoke runs across Next.js App & Pages Router, Expo/Metro (`unstable_enablePackageExports` `false` & `true`), plain JS (`.mjs`/`.cjs`), and strict TS (`DVG-002`–`006`).

---

## 3. Published Tarball Hygiene (`RCR-007`, `RCR-009`, `ADR-011` `PROPOSED` v1.2.0)

Every published tarball MUST include strictly compiled `dist/` outputs, `"exports"` + legacy fallbacks, `README.md`, root `MIT LICENSE`, and collected third-party `NOTICE` attributions where required — with zero `src/`, `__tests__/`, or workspace scripts (`Gate 2 Integrity`). Quantitative budgets (`NFR-015`–`017`) remain `TARGET_PENDING` (`DEC-P1-002`).
