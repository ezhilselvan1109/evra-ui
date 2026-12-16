# Package Architecture

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-042` |
| **Title** | Package Architecture |
| **Version** | `1.0.0` |
| **Status** | `IN_REVIEW` |
| **Owner** | Monorepo & API Architect |
| **Reviewer** | Maintainer (Pending Review) |
| **Created Date** | `2026-12-16` |
| **Updated Date** | `2026-12-16` |
| **Purpose** | Specify the logical package topology, naming evaluation (`@evra-ui/*`), responsibilities, public APIs, internal module organization, dependencies, platform scope, export boundaries, and testing ownership. |
| **Scope** | All proposed public packages (`packages/*`) and workspace-private packages (`internal/*`, `tooling/*`, `apps/*`) evaluated for `Q-002`, `Q-003`, and `Q-004`. |
| **Related Documents** | [03-SOURCE-INPUT-REGISTER.md](../00-overview/03-SOURCE-INPUT-REGISTER.md), [05-MONOREPO-AND-TOOLING-ARCHITECTURE.md](./05-MONOREPO-AND-TOOLING-ARCHITECTURE.md), [07-PACKAGE-DEPENDENCY-AND-BOUNDARY-RULES.md](./07-PACKAGE-DEPENDENCY-AND-BOUNDARY-RULES.md), [18-BUILD-AND-DISTRIBUTION-ARCHITECTURE.md](./18-BUILD-AND-DISTRIBUTION-ARCHITECTURE.md), [ADR-001](./adr/ADR-001-monorepo-package-naming-and-topology.md) |
| **Related Requirements** | `FR-005`, `FR-009`, `FR-039`, `FR-046`, `FR-048`, `NFR-005`, `NFR-015`–`NFR-018`, `PLR-014`, `PLR-017`, `DXR-002`, `RCR-007` |

---

## 1. Topology Evaluation (`PROPOSED` — `EVRA-ADR-001`)

Reconciling `SRC-002` (4 web-only `@ez-ui/*` packages), `SRC-003` Sec. 11 (13 candidate packages), and `CONF-003`/`CON-009`:
* **`SRC-002` 4-Package Model (Rejected):** Lacks React Native targets and mixes theme/styling infrastructure into web assumptions.
* **`SRC-003` 13-Package Model (Consolidated):** Splits `core`, `types`, `theme-web`, `theme-native`, `react-primitives`, `native-primitives`, and `component-registry` into too many micro-packages, multiplying build overhead and circular-type risk (`SRC-003` L830 warns: *"Avoid creating packages merely to increase the package count"*).
* **Proposed 8-Package Public Architecture (`@evra-ui/*`):** Provides the exact minimum clean boundaries separating shared zero-platform foundations (`tokens`, `theme`, `core`), platform-isolated headless adapters (`headless-web`, `headless-native`), platform styled libraries (`react`, `native`), and standalone icons (`icons`).

*(Package names `@evra-ui/*` remain **`PROPOSED`** pending maintainer approval of [ADR-001](./adr/ADR-001-monorepo-package-naming-and-topology.md).)*

---

## 2. Public Package Specifications

| Package (`PROPOSED`) | Platform Scope | Direct EVRA Dependencies | Peer / External Runtime Deps |
|---|---|---|---|
| `@evra-ui/tokens` | `SHARED` (Zero DOM / Zero RN) | None | None (zero runtime dependencies) |
| `@evra-ui/theme` | `SHARED` (Zero DOM / Zero RN) | `@evra-ui/tokens` | None (pure TypeScript) |
| `@evra-ui/core` | `SHARED` (Zero DOM / Zero RN) | `@evra-ui/tokens`, `@evra-ui/theme` | `react` (hooks/state types only; zero `react-dom`/`react-native`) |
| `@evra-ui/headless-web` | `WEB_ONLY` | `@evra-ui/core` | `react`, `react-dom` |
| `@evra-ui/headless-native` | `NATIVE_ONLY` | `@evra-ui/core` | `react`, `react-native` |
| `@evra-ui/react` | `WEB_ONLY` | `@evra-ui/tokens`, `@evra-ui/theme`, `@evra-ui/core`, `@evra-ui/headless-web` | `react`, `react-dom` |
| `@evra-ui/native` | `NATIVE_ONLY` | `@evra-ui/tokens`, `@evra-ui/theme`, `@evra-ui/core`, `@evra-ui/headless-native` | `react`, `react-native` (`expo` managed compatible) |
| `@evra-ui/icons` | `PLATFORM_ADAPTED` (isolated entry points) | `@evra-ui/tokens` (optional sizing types) | `react` (+ `react-native-svg` optional peer for native entry) |

---

## 3. Detailed Package Responsibilities & Boundaries

### 3.1 `@evra-ui/tokens` (`SHARED`)
* **Responsibility:** Canonical source of raw, semantic, and component token contracts (`TSR-001`–`002`), plus build-time CSS Custom Property emitter (`--evra-*`) for web packaging (`tokens.css` static export).
* **Public API:** Typed token dictionaries, token key unions (`SpacingToken`, `ColorRole`, `RadiusToken`), and CSS artifact subpaths (`./tokens.css` via `ADR-004`).
* **Internal Modules:** `raw/`, `semantic/`, `component/`, `css-emitter/` (excluded from JS runtime imports).
* **Testing Responsibility:** Pure Node schema validation, duplicate key checks, contrast-ratio assertions (`A11Y-009`), and snapshot stability of emitted CSS variables.

### 3.2 `@evra-ui/theme` (`SHARED`)
* **Responsibility:** Shared theme schema contracts (`ThemeSchema`, `PartialThemeInput`), built-in `light` and `dark` theme objects, `createTheme()` deep-merge & runtime invariant helpers, CSS variable dictionary serializer, and native theme lookup key builders (`FR-028`–`029`, `TSR-003`–`005`).
* **Public API:** `createTheme`, `defaultLightTheme`, `defaultDarkTheme`, `mergeTheme`, `ThemeSchema`, `ThemeMode`.
* **Internal Modules:** `merge/`, `validation/`, `modes/`, `resolvers/`.
* **Testing Responsibility:** Pure Node unit tests for deep-merge immutability, partial overrides, schema errors, and `light`/`dark` token completeness.

### 3.3 `@evra-ui/core` (`SHARED`)
* **Responsibility:** Platform-independent TypeScript contracts (`ComponentSize`, `SemanticColor`, `ComponentVariant`, `InteractionState`, `ComponentClassification`), controlled/uncontrolled hooks (`useControllableState`), pure collection/selection/disclosure state models (`FR-004`, `FR-007`–`009`), and pure math/string utilities (`clamp`, step rounding).
* **Public API:** Canonical contracts (`types/*`), state hooks (`state/*`), and development diagnostics helpers (`DXR-008`).
* **Internal Modules:** `contracts/`, `state/`, `algorithms/`, `diagnostics/` (zero DOM or RN imports verified by `tsconfig` omitting `lib.dom`).
* **Testing Responsibility:** Pure Node/React StrictMode unit tests (`NFR-003`, `NFR-027`).

### 3.4 `@evra-ui/headless-web` (`WEB_ONLY`)
* **Responsibility:** Browser interaction primitives, `FocusScope` (trap/restore), roving `tabindex` manager, keyboard shortcuts (`Escape`, arrow traversal), pointer/outside-dismissal listeners, `Portal` stacking primitive, and WAI-ARIA prop builders for `HEADLESS_AND_STYLED` components (`FR-011`, `FR-018`, `FR-022`–`023`, `FR-035`, `A11Y-001`–`008`).
* **Public API:** Web headless hooks (`useDialogWeb`, `useMenuWeb`, `useTabsWeb`, `useFocusScope`) and unstyled DOM primitive components.
* **Internal Modules:** `focus/`, `keyboard/`, `dismissal/`, `portal/`, `aria/`.
* **Testing Responsibility:** JSDOM/Browser interaction tests, `axe-core` assertions, keyboard navigation, and focus restoration verification (`DTR-010`, `DTR-011`).

### 3.5 `@evra-ui/headless-native` (`NATIVE_ONLY`)
* **Responsibility:** Touch/press interaction hooks, native disclosure/backdrop/Android `onRequestClose` dismissal adapters, native `AccessibilityInfo` reduced-motion/announcement helpers, `hitSlop` target calculation helpers, and `accessibilityRole`/`accessibilityState` prop builders (`FR-012`, `FR-022`, `FR-034`, `A11Y-012`–`020`).
* **Public API:** Native headless hooks (`usePressableControl`, `useDialogNative`, `useReduceMotionNative`) and unstyled RN primitive wrappers.
* **Internal Modules:** `press/`, `a11y/`, `modal/`, `touch-target/`.
* **Testing Responsibility:** React Native Testing Library suites mocking `AccessibilityInfo` listeners, press suppression, and iOS/Android props.

### 3.6 `@evra-ui/react` (`WEB_ONLY`)
* **Responsibility:** Consumer-facing styled Web UI components across all 3 hybrid tiers (`STYLED_ONLY`, `STYLED_WITH_BASIC_BEHAVIOR`, `HEADLESS_AND_STYLED`), CSS Modules styling (`*.module.css`), Web `ThemeProvider` (`--evra-*` inline var scoping + `TSR-016` default safety), and precompiled `styles.css` export (`FR-030`–`031`, `FR-037`, `TSR-007`–`008`).
* **Public API:** Root barrel + subpath component exports (`@evra-ui/react/button`, `@evra-ui/react/styles.css`), `ThemeProvider`, and re-exported web theme utilities (`ADR-009`).
* **Internal Modules:** Domain-grouped `components/<domain>/<component>/` (matching `NFR-010`), `provider/`, `styles/shared-reset.css`.
* **Testing Responsibility:** RTL rendering, `axe-core` + Playwright visual/WCAG 2.2 AA tests, Next.js RSC/SSR hydration tests, and tree-shaking/CSS bundle checks.

### 3.7 `@evra-ui/native` (`NATIVE_ONLY`)
* **Responsibility:** Consumer-facing styled React Native components across all 3 hybrid tiers, Native `ThemeProvider`, memoized `StyleSheet` factory resolver (`TSR-009`), and Expo-safe host primitive bindings (`FR-030`, `FR-032`, `FR-038`, `PLR-008`–`013`).
* **Public API:** `@evra-ui/native` root + subpath exports, `ThemeProvider`, and native theme hooks (`NFR-002`).
* **Internal Modules:** Domain-grouped `components/<domain>/<component>/`, `provider/`, `stylesheet-cache/`.
* **Testing Responsibility:** RNTL component/a11y tests, Dynamic Type `allowFontScaling` checks, and Metro/Expo managed bundling verification.

### 3.8 `@evra-ui/icons` (`PLATFORM_ADAPTED`)
* **Responsibility:** Tree-shakeable vector icon set installable independently (`NFR-018`) without pulling component packages.
* **Public API:** Explicit platform conditions (`"react-native"` / `"default"` browser `<svg>`) or separated web/native entry subpaths (`ADR-009`).
* **Testing Responsibility:** Bundle-isolation check (confirming icon import excludes component trees) and accessible icon title/hidden (`aria-hidden` vs. `accessibilityLabel`) props.

---

## 4. Workspace-Private Support Packages

* **`@evra-ui/testing` (`internal/testing`):** Shared fixture themes, custom accessibility/ref assertions, React StrictMode wrappers, and Node/RN mocks; explicitly excluded from npm publish (`private: true`).
* **`Component Registry Metadata` (`Phase 03–05`, `Q-020`):** Lives as workspace verification/docs metadata (or optional subpath metadata in `@evra-ui/core` if exported) rather than creating a heavy runtime `@evra-ui/component-registry` consumer dependency (`SRC-003` Sec. 4 vs. `NFR-015`).
