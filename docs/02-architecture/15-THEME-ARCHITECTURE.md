# Theme Architecture

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-051` |
| **Title** | Theme Architecture |
| **Version** | `1.1.0` |
| **Status** | `IN_REVIEW` |
| **Owner** | Design System Architect |
| **Reviewer** | Maintainer (Pending Review) |
| **Created Date** | `2026-12-16` |
| **Updated Date** | `2026-12-16` |
| **Purpose** | Define the shared theme schema contract, `createTheme()` merging and extension engine, light/dark modes, nested `ThemeProvider` isolation, Web CSS-variable vs. Native `StyleSheet` delivery, runtime switching, and standalone default fallback safety. |
| **Scope** | `@evra-ui/theme`, Web `ThemeProvider` (`@evra-ui/react`), and Native `ThemeProvider` (`@evra-ui/native`) (`Q-015`, `ADR-005`). |
| **Related Documents** | [07-THEMING-AND-STYLING-REQUIREMENTS.md](../01-requirements/07-THEMING-AND-STYLING-REQUIREMENTS.md), [13-STYLING-ARCHITECTURE.md](./13-STYLING-ARCHITECTURE.md), [14-DESIGN-TOKEN-ARCHITECTURE.md](./14-DESIGN-TOKEN-ARCHITECTURE.md), [ADR-005](./adr/ADR-005-native-styling-and-theme-resolution-engine.md) |
| **Related Requirements** | `FR-028`–`FR-032`, `FR-041` (`PROPOSED`), `TSR-003`–`TSR-009`, `TSR-016` (`PROPOSED`), `NFR-002`, `NFR-004`, `NFR-006`, `PLR-005`–`PLR-006`, `DXR-009` |

---

## 1. Shared Theme Contract & `createTheme()` (`@evra-ui/theme`)

* **Canonical `ThemeSchema` (`FR-028`, `TSR-003`):** TypeScript interface requiring `mode` (`"light" | "dark"`), `tokens` (semantic color, typography, spacing, radius, border, elevation, motion, zIndex, breakpoints), and immutable metadata keys (`schemaVersion`). Invalid partial keys fail static `tsc` checks (`NFR-025`).
* **Deep Merge & Extension (`FR-029`, `TSR-005`):** `createTheme(overrides, baseTheme?)` performs structural deep merging of partial `DeepPartial<ThemeTokens>` inputs without mutating `baseTheme` or forcing consumers to redeclare unspecified tokens.
* **Built-In `light` & `dark` Themes (`TSR-004`):** `@evra-ui/theme` exports `defaultLightTheme` and `defaultDarkTheme`, both statically validated against `ThemeSchema` and `A11Y-009` contrast invariants.
* **TypeScript Theme & Variant Augmentation (`FR-041` `PROPOSED`, `COR-006`):** `@evra-ui/theme` exposes empty augmentation interfaces (e.g., `declare module "@evra-ui/theme" { interface CustomThemeOverrides {} }`) merged into `ThemeSchema` and variant prop types so consumers can add custom semantic tokens or palette roles cleanly while keeping out-of-the-box types strict when unaugmented (`NFR-025`).

---

## 2. Separated Platform Theme Delivery (`Q-015` — `ADR-005`)

```mermaid
flowchart TB
    SH_FN["createTheme() + defaultLightTheme / defaultDarkTheme + themeCacheKey (@evra-ui/theme)"]
    SH_FN --> W_PROV["Web ThemeProvider (@evra-ui/react, 'use client')"]
    SH_FN --> N_PROV["Native ThemeProvider (@evra-ui/native)"]

    W_PROV -->|"1. Merges parent Context + theme/system mode"| W_VARS["2. Scopes delta --evra-* CSS Vars via html root, display:contents, or getRootProps()"]
    W_VARS -->|"3. CSS cascade & Portal inheritance resolve tokens cleanly"| W_LEAF["Web Styled Components (CSS Modules)"]

    N_PROV -->|"1. Shallow/structural memoization + deterministic themeCacheKey"| N_CTX["2. Exposes stable ResolvedTheme + themeCacheKey via Context"]
    N_CTX -->|"3. Styled hooks look up bounded LRU Map by themeCacheKey"| N_LEAF["Native Styled Components (StyleSheet)"]
```

### 2.1 Web Theme Delivery, Zero-Layout Disruption, `system` Mode & Portals (`COR-003` / `FND-003`, `PLR-006`)
* **Wrapper-Free Root & Subtree Modes (`TSR-006`):** EVRA UI **avoids** injecting layout-altering block `<div>` wrappers or depending on unapproved `asChild` polymorphism:
  * *Root / Document Mode:* `ThemeProvider` exposes an opt-in root binding (`applyToDocumentRoot` or `getThemeRootProps()`) that writes `data-evra-theme` and delta `--evra-*` variables directly onto `document.documentElement` (`<html>`) with zero extra DOM elements.
  * *Subtree / Nested Provider Mode:* Renders `<div data-evra-theme={resolved.mode} style={{ display: "contents", ...cssVarOverrides }}>` (transparent to Flexbox/CSS Grid layouts) or lets consumers apply `getRootProps()` onto their own semantic container.
* **OS Color Scheme (`mode="system" | "light" | "dark"`):** Supports explicit `"light"` / `"dark"` modes plus `"system"` (`prefers-color-scheme`) matching static pre-hydration SSR CSS/class scripts cleanly (`PLR-006`) and subscribing to `window.matchMedia("(prefers-color-scheme: dark)")` inside `useEffect` (`PLR-004`).
* **Portal Theme Inheritance:** Overlay components using `Portal` (`Dialog`, `Popover`, `Tooltip`, `Toast`) read the nearest Web `ThemeContext` and automatically apply active `data-evra-theme` + delta `--evra-*` custom properties onto the Portal mount wrapper so nested theme overrides are preserved outside the source DOM subtree.
* **Delta Variable Emission:** When `theme` equals the default light/dark theme, `ThemeProvider` emits only the `data-evra-theme` attribute matching precompiled `tokens.css` rules (keeping inline SSR style attributes near zero bytes); custom brand overrides emit only overridden `--evra-*` custom properties inline in initial SSR HTML so zero flash occurs on hydration (`PLR-006`).
* **Zero-Provider Safety (`TSR-016` `PROPOSED`):** Styled components consuming `var(--evra-...)` work automatically without a wrapping `ThemeProvider` whenever `styles.css` / `tokens.css` is imported (falling back to `:root` defaults); Web components needing JS mode inspection default safely to `defaultLightTheme` context.

### 2.2 Native Theme Delivery & Structural LRU `StyleSheet` Caching (`COR-005` / `FND-005`, `TSR-009`, `NFR-002`)
* **Deterministic Cache Keys & Context Stability:** `createTheme()` computes a deterministic structural `themeCacheKey` (mode + canonical hash of resolved token values), and Native `ThemeProvider` compares incoming inline/merged theme props structurally (`mergeTheme(parentTheme, props.theme)`) so re-rendering a parent with an inline object literal preserves cache identity instead of thrashing object-identity `WeakMap` lookups (`TSR-006`).
* **Bounded Per-Component LRU `StyleSheet` Cache:** Every styled native component resolves `StyleSheet.create(...)` bundles from a **bounded per-component LRU `Map<string, StyleSheetStyles>`** keyed on `${themeCacheKey}:${variant}:${size}:${state}` (evicting least-recently-used custom theme entries cleanly at a documented cap, e.g., 16 entries, while retaining default `light`/`dark` sheets) — guaranteeing bounded memory retention alongside zero per-render style cloning on scrolling lists (`NFR-002`).
* **Zero-Provider Safety (`TSR-016` `PROPOSED`):** Native `ThemeContext` defaults directly to `defaultLightTheme` (and its static `themeCacheKey`) so standalone rendering (`<Button />` with no provider) succeeds without runtime errors (`NFR-004`).

---

## 3. Runtime Theme Switching & Persistence Boundary (`EVRA-DOC-009`)

* Switching `mode="light" | "dark"` or passing updated `theme` objects updates Web `--evra-*` variables / Native Context deterministically across nested subtrees (`FR-030`).
* Persisting user preferences to `localStorage`, cookies, or `AsyncStorage` remains **application responsibility** (`EVRA-DOC-009` Sec. 2 #6).
