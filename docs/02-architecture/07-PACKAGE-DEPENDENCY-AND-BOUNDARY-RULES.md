# Package Dependency and Boundary Rules

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-043` |
| **Title** | Package Dependency and Boundary Rules |
| **Version** | `1.6.0` |
| **Status** | `APPROVED` |
| **Owner** | Principal Software Architect |
| **Reviewer** | Maintainer (`Ezhil` — Approved `2026-12-17`) |
| **Created Date** | `2026-12-16` |
| **Updated Date** | `2026-12-17` |
| **Purpose** | Define the exact allowed and forbidden dependency graph across EVRA UI packages and internal layers, platform isolation guarantees, public vs. internal import boundaries, and automated enforcement mechanisms. |
| **Scope** | Static dependency topology across all proposed packages (`@evra-ui/*`), internal component layering, and consumer import contracts. |
| **Related Documents** | [04-ARCHITECTURE-BASELINE.md](../00-overview/04-ARCHITECTURE-BASELINE.md), [08-PROJECT-BOUNDARIES.md](../00-overview/08-PROJECT-BOUNDARIES.md), [05-MONOREPO-AND-TOOLING-ARCHITECTURE.md](./05-MONOREPO-AND-TOOLING-ARCHITECTURE.md), [06-PACKAGE-ARCHITECTURE.md](./06-PACKAGE-ARCHITECTURE.md), [24-ARCHITECTURE-VALIDATION-AND-ACCEPTANCE.md](./24-ARCHITECTURE-VALIDATION-AND-ACCEPTANCE.md) |
| **Related Requirements** | `FR-003`, `FR-005`, `FR-009`, `FR-039`, `NFR-005`, `NFR-017`–`NFR-018`, `NFR-030`, `PLR-004`, `PLR-014`, `PLR-017`, `DXR-002`, `DTR-013` |

---

## 1. Package Dependency Graph Diagram

```mermaid
flowchart BT
    TOK["Layer 0a: @evra-ui/tokens (Zero Deps)"]
    COR["Layer 0b: @evra-ui/core (Zero EVRA Deps — Pure TS + Hooks/State)"]
    THM["Layer 1: @evra-ui/theme (Schema + Contrast Math)"]
    ICN["Layer 1b: @evra-ui/icons (Single Manifest / Entry-Split)"]

    HW["Layer 2W: @evra-ui/headless-web (DOM + ARIA + Keyboard/Focus)"]
    HN["Layer 2N: @evra-ui/native/headless (Zero-Style RN Headless Subpath / 8-pkg alt)"]

    WEB["Layer 3W: @evra-ui/react (Web Styled + CSS Modules + ThemeProvider)"]
    NAT["Layer 3N: @evra-ui/native (Native Styled + StyleSheet + ThemeProvider)"]

    APP_W["Web Consumer App (React / Next.js)"]
    APP_N["Native Consumer App (RN / Expo)"]

    THM --> TOK
    HW --> COR
    HN --> COR

    WEB --> HW
    WEB --> COR
    WEB --> THM
    WEB --> TOK

    NAT --> HN
    NAT --> COR
    NAT --> THM
    NAT --> TOK

    APP_W --> WEB
    APP_W -. "Headless or icon opt-in" .-> HW
    APP_W -. "Icon opt-in" .-> ICN

    APP_N --> NAT
    APP_N -. "Headless subpath opt-in" .-> HN
    APP_N -. "Icon opt-in" .-> ICN
```

---

## 2. Explicit Dependency Matrix & Edge-by-Edge Register (`COR-004` / `FND-004`)

### 2.1 Package-to-Package Allowed & Forbidden Matrix

*(Note: 7-package Option C with `@evra-ui/native/headless` isolated subpath is **`ACCEPTED`** per [EVRA-ADR-001](./adr/ADR-001-monorepo-package-naming-and-topology.md), `2026-12-16` — `Ezhil`.)*

| From Package \ May Depend On | `tokens` | `theme` | `core` | `headless-web` | `native/headless` | `react` | `native` | `icons` | `react-dom` | `react-native` |
|---|---|---|---|---|---|---|---|---|---|---|
| `@evra-ui/tokens` | — | **FORBIDDEN** | **FORBIDDEN** | **FORBIDDEN** | **FORBIDDEN** | **FORBIDDEN** | **FORBIDDEN** | **FORBIDDEN** | **FORBIDDEN** | **FORBIDDEN** |
| `@evra-ui/theme` | **ALLOWED** | — | **FORBIDDEN** | **FORBIDDEN** | **FORBIDDEN** | **FORBIDDEN** | **FORBIDDEN** | **FORBIDDEN** | **FORBIDDEN** | **FORBIDDEN** |
| `@evra-ui/core` | **FORBIDDEN** | **FORBIDDEN** | — | **FORBIDDEN** | **FORBIDDEN** | **FORBIDDEN** | **FORBIDDEN** | **FORBIDDEN** | **FORBIDDEN** | **FORBIDDEN** |
| `@evra-ui/headless-web` | **FORBIDDEN** | **FORBIDDEN** | **ALLOWED** | — | **FORBIDDEN** | **FORBIDDEN** | **FORBIDDEN** | **FORBIDDEN** | **PEER** | **FORBIDDEN** |
| `@evra-ui/native/headless` | **FORBIDDEN** | **FORBIDDEN** | **ALLOWED** | **FORBIDDEN** | — | **FORBIDDEN** | **FORBIDDEN** | **FORBIDDEN** | **FORBIDDEN** | **PEER** |
| `@evra-ui/react` | **ALLOWED** | **ALLOWED** | **ALLOWED** | **ALLOWED** | **FORBIDDEN** | — | **FORBIDDEN** | Optional Peer | **PEER** | **FORBIDDEN** |
| `@evra-ui/native` | **ALLOWED** | **ALLOWED** | **ALLOWED** | **FORBIDDEN** | Subpath | **FORBIDDEN** | — | Optional Peer | **FORBIDDEN** | **PEER** |
| `@evra-ui/icons` | **FORBIDDEN** (runtime) | **FORBIDDEN** | **FORBIDDEN** | **FORBIDDEN** | **FORBIDDEN** | **FORBIDDEN** | **FORBIDDEN** | — | Web Entry (`optional`) | Native Entry (`react-native-svg >=15.0.0` optional peer; zero hard `react-native` peer) |

### 2.2 Complete Package Edge-by-Edge Dependency Register

| Package | Dependency | Dependency Type | Reason | Platform | Public / Internal |
|---|---|---|---|---|---|
| `@evra-ui/tokens` | *(none)* | — | Zero-dependency design token primitives & `--evra-*` CSS artifacts | `SHARED` | Public |
| `@evra-ui/theme` | `@evra-ui/tokens` | `dependencies` | Resolves `light`/`dark` default token sets, `ThemeSchema`, and contrast validation (`calculateContrastRatio`) | `SHARED` | Public |
| `@evra-ui/core` | `react` | `peerDependencies` | Provides platform-independent `useControllableState` & React state/ref types | `SHARED` | Public |
| `@evra-ui/core` | `@types/react` | `devDependencies` | Compile-time TypeScript signatures without shipping runtime bundle | `SHARED` | Internal |
| `@evra-ui/headless-web` | `@evra-ui/core` | `dependencies` | Reuses shared `useControllableState`, contracts, and collection algorithms (`FR-007`) | `WEB_ONLY` | Public |
| `@evra-ui/headless-web` | `react`, `react-dom` | `peerDependencies` | DOM focus management, portals, and WAI-ARIA event bindings | `WEB_ONLY` | Public |
| `@evra-ui/headless-web` | `@types/react`, `@types/react-dom` | `devDependencies` | Web DOM type checking in TypeScript | `WEB_ONLY` | Internal |
| `@evra-ui/react` | `@evra-ui/tokens`, `@evra-ui/theme`, `@evra-ui/core`, `@evra-ui/headless-web` | `dependencies` | Token vars, `ThemeProvider`, contracts, and accessible web behaviors | `WEB_ONLY` | Public |
| `@evra-ui/react` | `react`, `react-dom` | `peerDependencies` | Avoids duplicate React runtime/Context instances (`COR-008`) | `WEB_ONLY` | Public |
| `@evra-ui/react` | `@evra-ui/icons` | `peerDependencies` (`optional` via `peerDependenciesMeta`) | Allows composite icons inside `IconButton` without forcing icon pack installation (`NFR-018`) | `WEB_ONLY` | Public |
| `@evra-ui/native` | `@evra-ui/tokens`, `@evra-ui/theme`, `@evra-ui/core` | `dependencies` | Native token lookups, `ThemeProvider`, contracts, and `@evra-ui/native/headless` state bindings | `NATIVE_ONLY` | Public |
| `@evra-ui/native` | `react`, `react-native` | `peerDependencies` | Avoids duplicate RN/React runtime copies across Metro/Expo apps | `NATIVE_ONLY` | Public |
| `@evra-ui/native` | `@evra-ui/icons` | `peerDependencies` (`optional`) | Optional icon composition on Native without bundling full icon set eagerly | `NATIVE_ONLY` | Public |
| `@evra-ui/icons` | `react` (`^18.2.0 \|\| ^19.0.0`) | `peerDependencies` | SVG JSX rendering on Web and Native across one unified package manifest | `PLATFORM_ADAPTED` | Public |
| `@evra-ui/icons` | `react-native-svg` (`>=15.0.0`) | `peerDependencies` (`optional` via `peerDependenciesMeta`) | Optional native vector renderer isolated to `@evra-ui/icons/native` and `"react-native"` export condition (`CBR-013`, `ADR-002` `v1.4.1`) | `NATIVE_ONLY` | Public |
| All public packages | `@evra-ui/testing`, `typescript`, Rollup/PostCSS tooling | `devDependencies` | Workspace-private build, lint, contrast checks, and test harnesses | `SHARED` | Internal |

---

## 3. Intra-Package Component Layering Rules (`SRC-003` Sec. 6 & `FR-003`)

Within `@evra-ui/react` and `@evra-ui/native`, component-to-component imports must remain strictly downward and acyclic:
1. **Primitives / Foundation (`01–06`)** may depend only on `@evra-ui/core`, `@evra-ui/theme`, `@evra-ui/tokens`, and their own platform headless package — **never** on composite Form, Feedback, or Specialized components (`SRC-003` L584–585).
2. **Composite Components (`FR-003`)** (e.g., `IconButton` composing `Button` + `Icon`, `TextField` composing label/input/helper primitives, `AlertDialog` composing `Dialog` + `Button`) import siblings strictly via internal domain-index barrel contracts without bidirectional cycles (`Button` never imports `IconButton` or `AlertDialog`).
3. **Domain-Coupled Exclusion:** Domain compositions such as `ProductCard` (`Q-021`) are prohibited inside any `@evra-ui/*` package (`EVRA-DOC-009` Sec. 4).

---

## 4. Public vs. Internal Import Encapsulation (`FR-005`, `DXR-002`, `NFR-030`)

* **Package `exports`, Format-Native Declarations & Metro Legacy Fallback Enforcement (`COR-002`, `ADR-009` `ACCEPTED` `v1.5.0`):** Every package declares an explicit `"exports"` field mapping only public entry points (`"."`, `"./server"` on `@evra-ui/react`, `"./<comp>"`, `"./headless"` on `@evra-ui/native`, `"./native"` on `@evra-ui/icons`, `"./styles.css"`, `"./<comp>.css"`, `"./tokens.css"`, `"./reset.css"`, omitting `"./src/*"` and `"./internal/*"`), supplying **format-native `.d.mts` / `.d.cts` `"types"` referencing non-exported shared `./dist/types/_shared/<pkg>.types.d.cts` contracts** (`0` cross-format `.js` re-exports triggering `TS1479`) inside `"browser"` (icons), `"react-native"` (native/icons), `"import"`, `"require"`, and `"default"` (verified via `@arethetypeswrong/cli` and `skipLibCheck: false` — `TEST_PENDING`), **plus** top-level legacy fields targeting compiled `dist/` outputs (`"react-native"`, `"browser"`, `"main"`, and `"module"` pointing cleanly per package; `@evra-ui/icons` orders `"browser"` -> `"react-native"` -> `"import"` -> `"require"` -> `"default"`, with legacy Metro `packageExports: false` Web apps requiring Web `resolverMainFields` or `*.web.*`, and `0` runtime Foundation dependency). `"sideEffects": ["./dist/**/*.css"]` preserves stylesheet tree-shaking (`FR-005`, `DXR-002`). Strict-ESM Edge compatibility remains explicitly **`UNVERIFIED`**, and runtime compatibility awaits `SMK-01`–`SMK-12` smoke verification (`ADR-002` `v1.4.1` `ACCEPTED`; `Officially Supported = NONE`).
* **Cross-Package Internal Access Prohibited:** `@evra-ui/react` may import only public entry points of `@evra-ui/core` and `@evra-ui/headless-web` — never relative `../../core/src/...` paths (`NFR-030`).

---

## 5. Automated Boundary Enforcement Strategy (`NFR-005`, `DTR-013`)

Every CI build and lint check validates these boundaries automatically via four layers:
1. **TypeScript `tsconfig` Isolation:** `@evra-ui/tokens`, `@evra-ui/theme`, and `@evra-ui/core` compile with `"lib": ["ES2022"]` (explicitly excluding `"DOM"` and `@types/react-native`), turning any accidental `window`, `document`, `HTMLElement`, or `ViewStyle` reference into a hard compile error (`PLR-014`).
2. **`pnpm` Strict Dependency Graph:** Disables hoisted phantom deps (`shamefully-hoist=false`) so cross-layer imports outside declared package manifests fail resolution immediately.
3. **ESLint / AST Import Restrictions:** `no-restricted-imports` + `eslint-plugin-import` rules enforce zero cycles (`import/no-cycle`) and reject `react-dom`/CSS imports in `native` (including `@evra-ui/native/headless`), `react-native` imports in `react`/`headless-web`, and intra-component upward imports.
4. **Consumer Bundler Smoke Verification (`DTR-013`):** Automated builds of `apps/nextjs-demo` and `apps/expo-demo` assert packed tarballs resolve cleanly without DOM references in Node SSR or CSS/HTML references in Metro.
