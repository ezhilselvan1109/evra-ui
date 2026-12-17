# Package Architecture

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-042` |
| **Title** | Package Architecture |
| **Version** | `1.4.0` |
| **Status** | `IN_REVIEW` |
| **Owner** | Monorepo & API Architect |
| **Reviewer** | Maintainer (Pending Review) |
| **Created Date** | `2026-12-16` |
| **Updated Date** | `2026-12-17` |
| **Purpose** | Specify the logical package topology, naming evaluation (`@evra-ui/*`), responsibilities, public APIs, internal module organization, dependencies, platform scope, export boundaries, and testing ownership. |
| **Scope** | All proposed public packages (`packages/*`) and workspace-private packages (`internal/*`, `tooling/*`, `apps/*`) evaluated for `Q-002`, `Q-003`, and `Q-004`. |
| **Related Documents** | [03-SOURCE-INPUT-REGISTER.md](../00-overview/03-SOURCE-INPUT-REGISTER.md), [05-MONOREPO-AND-TOOLING-ARCHITECTURE.md](./05-MONOREPO-AND-TOOLING-ARCHITECTURE.md), [07-PACKAGE-DEPENDENCY-AND-BOUNDARY-RULES.md](./07-PACKAGE-DEPENDENCY-AND-BOUNDARY-RULES.md), [18-BUILD-AND-DISTRIBUTION-ARCHITECTURE.md](./18-BUILD-AND-DISTRIBUTION-ARCHITECTURE.md), [ADR-001](./adr/ADR-001-monorepo-package-naming-and-topology.md) |
| **Related Requirements** | `FR-005`, `FR-009`, `FR-039`, `FR-046`, `FR-048`, `NFR-005`, `NFR-015`–`NFR-018`, `PLR-014`, `PLR-017`, `DXR-002`, `RCR-007` |

---

## 1. Topology Evaluation (`ACCEPTED` — `EVRA-ADR-001`)

Reconciling `SRC-002` (4 web-only `@ez-ui/*` packages), `SRC-003` Sec. 11 (13 candidate packages), and `CONF-003`/`CON-009`:
* **`SRC-002` 4-Package Model (Rejected):** Lacks React Native targets and mixes theme/styling infrastructure into web assumptions.
* **`SRC-003` 13-Package Model (Consolidated):** Splits `core`, `types`, `theme-web`, `theme-native`, `react-primitives`, `native-primitives`, and `component-registry` into too many micro-packages, multiplying build overhead and circular-type risk (`SRC-003` L830 warns: *"Avoid creating packages merely to increase the package count"*).
* **Accepted 7-Package Public Architecture (`@evra-ui/*`, `EVRA-ADR-001` `ACCEPTED` by `Ezhil`, `2026-12-16`):** Consolidates zero-style React Native headless primitives under the `@evra-ui/native/headless` subpath (`tokens`, `theme`, `core`, `headless-web`, `react`, `native`, `icons`) while setting `@evra-ui/core` EVRA dependencies to `0`. Separates shared zero-platform foundations (`tokens`, `theme`, `core`), platform-isolated headless adapters (`headless-web`, `@evra-ui/native/headless`), platform styled libraries (`react`, `native`), and standalone icons (`icons`).

*(Package topology and `@evra-ui/*` names are **`ACCEPTED`** via [EVRA-ADR-001](./adr/ADR-001-monorepo-package-naming-and-topology.md); compatibility floors (`ADR-002` `v1.4.1`), per-package ESM/CJS exports (`ADR-009` `v1.5.0`), and Changesets release grouping (`ADR-011` `v1.5.0`) remain `PROPOSED` pending Maintainer re-review.)*

---

## 2. Public Package Specifications

| Package (`PROPOSED`) | Platform Scope | Direct EVRA Dependencies | Peer / External Runtime Deps |
|---|---|---|---|
| `@evra-ui/tokens` | `SHARED` (Zero DOM / Zero RN) | None | None (zero runtime dependencies) |
| `@evra-ui/theme` | `SHARED` (Zero DOM / Zero RN) | `@evra-ui/tokens` | None (pure TypeScript) |
| `@evra-ui/core` | `SHARED` (Zero DOM / Zero RN) | **None** (`0` EVRA deps; pure contracts & state models) | `react` (hooks/state types only; zero `react-dom`/`react-native`) |
| `@evra-ui/headless-web` | `WEB_ONLY` | `@evra-ui/core` | `react`, `react-dom` |
| `@evra-ui/native/headless` *(Recommended 7-pkg subpath; or `@evra-ui/headless-native` in 8-pkg alt)* | `NATIVE_ONLY` | `@evra-ui/core` (zero `tokens`/`theme` style imports) | `react`, `react-native` |
| `@evra-ui/react` | `WEB_ONLY` | `@evra-ui/tokens`, `@evra-ui/theme`, `@evra-ui/core`, `@evra-ui/headless-web` | `react`, `react-dom` |
| `@evra-ui/native` | `NATIVE_ONLY` | `@evra-ui/tokens`, `@evra-ui/theme`, `@evra-ui/core` *(+ `@evra-ui/headless-native` if 8-pkg alt)* | `react`, `react-native` (`expo` managed compatible) |
| `@evra-ui/icons` | `PLATFORM_ADAPTED` (isolated entry points) | **None** (`@evra-ui/tokens` optional sizing types only at dev/type level) | `react: "^18.2.0 \|\| ^19.0.0"` + optional `react-native-svg >=15.0.0` (`peerDependenciesMeta` optional) |

---

## 3. Detailed Package Responsibilities & Boundaries

### 3.1 `@evra-ui/tokens` (`SHARED`)
* **Responsibility:** Canonical source of **Layer 1 (Primitive)** and **Layer 2 (Semantic)** token contracts (`TSR-001`–`002`), plus build-time CSS Custom Property emitter (`--evra-*`) for web packaging (`tokens.css` static export). *(Layer 3 component tokens `--evra-<comp>-*` are defined locally inside `@evra-ui/react` and `@evra-ui/native` defaulting to Layer 2 semantic tokens; see [14-DESIGN-TOKEN-ARCHITECTURE.md](./14-DESIGN-TOKEN-ARCHITECTURE.md).)*
* **Public API:** Typed Layer 1/Layer 2 token dictionaries, token key unions (`SpacingToken`, `ColorRole`, `RadiusToken`), and CSS artifact subpaths (`./tokens.css` via `ADR-004`).
* **Internal Modules:** `raw/`, `semantic/`, `css-emitter/` (excluded from JS runtime imports).
* **Testing Responsibility:** Pure Node schema validation, duplicate key checks, snapshot stability of emitted CSS variables, and build-time contrast-ratio validation invoking `@evra-ui/theme`'s canonical contrast utility (`A11Y-009`).

### 3.2 `@evra-ui/theme` (`SHARED`)
* **Responsibility:** Shared theme schema contracts (`ThemeSchema`, `PartialThemeInput`), built-in `light` and `dark` theme objects, `createTheme()` deep-merge & runtime invariant helpers, canonical **WCAG relative-luminance / contrast-ratio validator (`calculateContrastRatio`, single authoritative owner per `A11Y-009`)**, CSS variable dictionary serializer, and canonical native theme cache-key helpers (`FR-028`–`029`, `TSR-003`–`005`).
* **Public API:** `createTheme`, `defaultLightTheme`, `defaultDarkTheme`, `mergeTheme`, `calculateContrastRatio`, `ThemeSchema`, `ThemeMode`.
* **Internal Modules:** `merge/`, `validation/`, `contrast/`, `modes/`, `resolvers/`.
* **Testing Responsibility:** Pure Node unit tests for deep-merge immutability, partial overrides, schema errors, contrast math edge cases, and `light`/`dark` token completeness.

### 3.3 `@evra-ui/core` (`SHARED`)
* **Responsibility:** Platform-independent TypeScript contracts (`ComponentSize`, `SemanticColor`, `ComponentVariant`, `InteractionState`, `ComponentClassification`), controlled/uncontrolled hooks (`useControllableState`), pure collection/selection/disclosure state models (`FR-004`, `FR-007`–`009`, `FR-042` `PROPOSED` zero-theme behavioral hook export), and pure math/string utilities (`clamp`, step rounding). Contains **zero** dependency on `@evra-ui/tokens` or `@evra-ui/theme` (`COR-004` / `FND-004`).
* **Public API:** Canonical contracts (`types/*`), pure behavioral state hooks (`state/*`, honoring `FR-042` without pulling theme/CSS overhead), and development diagnostics helpers (`DXR-008`).
* **Internal Modules:** `contracts/`, `state/`, `algorithms/`, `diagnostics/` (zero DOM, CSS, theme, or RN imports verified by `tsconfig` omitting `lib.dom`).
* **Testing Responsibility:** Pure Node/React StrictMode unit tests (`NFR-003`, `NFR-027`).

### 3.4 `@evra-ui/headless-web` (`WEB_ONLY`)
* **Responsibility:** Browser interaction primitives, `FocusScope` (trap/restore), roving `tabindex` manager, keyboard shortcuts (`Escape`, arrow traversal), pointer/outside-dismissal listeners, `Portal` stacking primitive, and WAI-ARIA prop builders for `HEADLESS_AND_STYLED` components (`FR-011`, `FR-018`, `FR-022`–`023`, `FR-035`, `A11Y-001`–`008`).
* **Public API:** Web headless hooks (`useDialogWeb`, `useMenuWeb`, `useTabsWeb`, `useFocusScope`) and unstyled DOM primitive components.
* **Internal Modules:** `focus/`, `keyboard/`, `dismissal/`, `portal/`, `aria/`.
* **Testing Responsibility:** JSDOM/Browser interaction tests, `axe-core` assertions, keyboard navigation, and focus restoration verification (`DTR-010`, `DTR-011`).

### 3.5 `@evra-ui/native/headless` *(Recommended 7-Pkg Subpath; or `@evra-ui/headless-native` Standalone Alternative)* (`NATIVE_ONLY`)
* **Responsibility:** Zero-style touch/press interaction hooks, native disclosure/backdrop/Android `onRequestClose` dismissal adapters, native `AccessibilityInfo` reduced-motion/announcement helpers, `hitSlop` target calculation helpers, and `accessibilityRole`/`accessibilityState` prop builders (`FR-012`, `FR-022`, `FR-034`, `A11Y-012`–`016`, `A11Y-018`–`020`; note `A11Y-017` remains `PROPOSED`). Under the recommended 7-package topology (`EVRA-ADR-001` Option C), this module compiles cleanly via an isolated `@evra-ui/native/headless` subpath entrypoint depending only on `@evra-ui/core`, `react`, and `react-native` without pulling `@evra-ui/tokens` or `@evra-ui/theme` styles.
* **Public API:** Native headless hooks (`usePressableControl`, `useDialogNative`, `useReduceMotionNative`) and unstyled RN primitive wrappers.
* **Internal Modules:** `headless/press/`, `headless/a11y/`, `headless/modal/`, `headless/touch-target/`.
* **Testing Responsibility:** React Native Testing Library suites mocking `AccessibilityInfo` listeners, press suppression, and iOS/Android props, plus bundle checks proving `@evra-ui/native/headless` omits styled theme sheets.

### 3.6 `@evra-ui/react` (`WEB_ONLY`)
* **Responsibility:** Consumer-facing styled Web UI components across all 3 hybrid tiers (`STYLED_ONLY`, `STYLED_WITH_BASIC_BEHAVIOR`, `HEADLESS_AND_STYLED`), CSS Modules styling (`*.module.css`), Web `ThemeProvider` (`--evra-*` inline var scoping + `TSR-016` default safety), and precompiled `styles.css` export (`FR-030`–`031`, `FR-037`, `TSR-007`–`008`).
* **Public API:** Root barrel + hookless `./server` RSC entry (`@evra-ui/react/server`, including static `getRootThemeProps(mode, theme?)`), subpath interactive component exports (`@evra-ui/react/button`), static stylesheets (`@evra-ui/react/styles.css`, `./<comp>.css`, `./reset.css` per `ADR-004` `ACCEPTED`), `ThemeProvider`, and Dual ESM/CJS outputs with dynamic per-chunk Rollup-externalized `_internal/context.cjs` (`makeAbsoluteExternalsRelative: true` under `preserveModules: true`) (`ADR-009` `PROPOSED` `v1.5.0`).
* **Internal Modules:** Domain-grouped `components/<domain>/<component>/` (matching `NFR-010`), `provider/`, `styles/shared-reset.css`.
* **Testing Responsibility:** RTL rendering, `axe-core` + Playwright visual/WCAG 2.2 AA tests, Next.js RSC/SSR hydration tests, and tree-shaking/CSS bundle checks.

### 3.7 `@evra-ui/native` (`NATIVE_ONLY`)
* **Responsibility:** Consumer-facing styled React Native components across all 3 hybrid tiers, isolated `./headless` subpath (`ADR-001` `ACCEPTED`), Native `ThemeProvider`, 14-case canonical `themeCacheKey` (`6`-case strict array rules rejecting sparse holes `!(i in arr)` and dense `undefined` with `TypeError`) + `JSON.stringify` tuple `StyleSheet` resolver (`TSR-009`, `ADR-005` `PROPOSED` `v1.5.0`), and Expo-safe host primitive bindings (`FR-030`, `FR-032`, `FR-038`, `PLR-008`–`013`).
* **Public API:** `@evra-ui/native` root + `./headless` + subpath exports (CJS-first JS + conditioned `.mjs` with `"main"`/`"module"`/`"types"`/`"react-native"` Metro fallback fields per `ADR-009` `PROPOSED` `v1.5.0`), `ThemeProvider`, and native theme hooks (`NFR-002`).
* **Internal Modules:** Domain-grouped `components/<domain>/<component>/`, `provider/`, `stylesheet-cache/`.
* **Testing Responsibility:** RNTL component/a11y tests, Dynamic Type `allowFontScaling` checks, and Metro/Expo managed bundling verification.

### 3.8 `@evra-ui/icons` (`PLATFORM_ADAPTED`)
* **Responsibility:** Tree-shakeable vector icon set installable independently (`NFR-018`) without pulling component packages (`0` runtime dependencies on `@evra-ui/tokens` per `P255-FND-010`), published as **one unified npm package manifest** (`react: "^18.2.0 || ^19.0.0"` + optional `react-native-svg >=15.0.0` via `peerDependenciesMeta`, zero hard `react-native` peer per `ADR-002` `PROPOSED` `v1.4.1`) and versioned independently (`ADR-011` `PROPOSED` `v1.5.0`).
* **Public API:** Web-first ordered exports `"browser"` -> `"react-native"` -> `"import"` -> `"require"` -> `"default"` (legacy Metro Web `packageExports: false` apps configure Web `resolverMainFields` / `*.web.*` / `packageExports: true`), explicit `./native` entry, and format-native `.d.mts`/`.d.cts` + `_shared/*.types.d.cts` types separating Web SVG vs. Native `react-native-svg` props (`ADR-009` `PROPOSED` `v1.5.0`).
* **Testing Responsibility:** Bundle-isolation check (confirming icon import excludes component trees), peer-free Web install check (`npm install @evra-ui/icons` without `react-native-svg`), and accessible icon title/hidden (`aria-hidden` vs. `accessibilityLabel`) props.

---

## 4. Workspace-Private Support Packages

* **`@evra-ui/testing` (`internal/testing`):** Shared fixture themes, custom accessibility/ref assertions, React StrictMode wrappers, and Node/RN mocks; explicitly excluded from npm publish (`private: true`).
* **`Component Registry Metadata` (`Phase 03–05`, `Q-020`):** Lives as workspace verification/docs metadata (or optional subpath metadata in `@evra-ui/core` if exported) rather than creating a heavy runtime `@evra-ui/component-registry` consumer dependency (`SRC-003` Sec. 4 vs. `NFR-015`).
