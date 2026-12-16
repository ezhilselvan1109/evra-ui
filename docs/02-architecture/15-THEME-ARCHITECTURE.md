# Theme Architecture

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-051` |
| **Title** | Theme Architecture |
| **Version** | `1.2.0` |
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

    W_PROV -->|"1. Merges parent Context + theme/system mode"| W_VARS["2. Scopes delta --evra-* CSS Vars via html root, getThemeProps(), or fallback box"]
    W_VARS -->|"3. CSS cascade & Portal inheritance resolve tokens cleanly"| W_LEAF["Web Styled Components (CSS Modules)"]

    N_PROV -->|"1. Sorted-key themeCacheKey + Context memoization"| N_CTX["2. Exposes stable ResolvedTheme + themeCacheKey via Context"]
    N_CTX -->|"3. Pinned defaults + bounded custom LRU Map lookup"| N_LEAF["Native Styled Components (StyleSheet)"]
```

### 2.1 Web Theme Delivery, Subtree Hosting, Pre-Hydration & Portals (`ADR-005` `PROPOSED` v1.2.0, `PLR-006`)
* **Zero Unnecessary DOM Wrappers (`TSR-006`, zero `asChild` dependency):** Web `ThemeProvider` avoids Flex/Grid-breaking block `<div>` wrappers and avoids relying on `PROPOSED` `CBR-011` `asChild`:
  * *Document Root Mode (`target="document"` / `applyToDocumentRoot`):* Writes `data-evra-theme` and delta `--evra-*` custom properties onto `<html>` (`0` wrapper nodes).
  * *Consumer-Host Prop Binding (`getThemeProps()` — Preferred for Subtree Scopes):* Exposes `{ "data-evra-theme": resolved.mode, style: deltaCssVars }` props so consumers spread theme scoping directly onto their own semantic container (`<section {...getThemeProps()}>`), achieving `0` extra DOM nodes and preserving CSS box properties (background/padding/border) cleanly.
  * *Transparent Fallback Wrapper (When `getThemeProps()` is not bound):* Emits `<div data-evra-theme={resolved.mode} style={{ ...deltaCssVars, display: "contents" }}>`. *(Architecture note: `display: contents` renders no CSS box; container backgrounds/borders belong on inner child surfaces or via `getThemeProps()`, and older webview/focus nuances are noted.)*
* **SSR & Pre-Hydration Initialization (`mode="system" | "light" | "dark"`, Zero Hydration Mismatch):**
  * Static explicit `mode="light" | "dark"` serializes exact `data-evra-theme` + delta CSS vars directly in initial SSR HTML (`0` FOUC, `0` hydration delta).
  * OS-adaptive root `mode="system"` pairs an optional deterministic inline helper **`getThemeInitScript({ storageKey?, defaultMode? })`** placed in Next.js `<head>` (setting `<html>` `data-evra-theme` synchronously before first paint) with `suppressHydrationWarning` on `<html>` and post-mount `useSyncExternalStore` / `useEffect` `matchMedia("(prefers-color-scheme: dark)")` subscription (`PLR-004`), guaranteeing zero pre-hydration flash and zero React hydration tree mismatch while keeping `localStorage` persistence consumer-owned (`EVRA-DOC-009`).
* **Portal Theme Inheritance:** Overlay `Portal` mounts (`Dialog`, `Popover`, `Tooltip`, `Toast`) read nearest `ThemeContext` and mirror `data-evra-theme` + active delta `--evra-*` onto the Portal container so nested overrides persist on `document.body`.
* **Delta Variable Emission & Zero-Provider Safety (`TSR-016` `PROPOSED`):** Default `light`/`dark` providers emit `data-evra-theme` only (relying on precompiled `tokens.css`); custom themes emit overridden delta vars only; styled components consuming `var(--evra-...)` work without a `ThemeProvider` whenever CSS tokens are loaded.

### 2.2 Native Theme Delivery & Two-Level Structural LRU `StyleSheet` Cache (`ADR-005` `PROPOSED` v1.2.0, `TSR-009`, `NFR-002`)
* **Sorted-Key Canonical `themeCacheKey` & Context Stability:** `createTheme()` computes a deterministic structural `themeCacheKey` by walking normalized `ThemeSchema` keys in canonical sorted order (independent of object reference or JS key insertion order). Native `ThemeProvider` memoizes by `[parentThemeCacheKey, overridesCacheKey]` so parent re-renders with equivalent inline `theme={{ ... }}` props retain identical Context identity and cache hits (`TSR-006`).
* **Two-Level Cache & Invalidation Correctness:** Static layout rules compile once via `StyleSheet.create(...)`. Theme-derived styles use: (a) a **pinned non-evicting base map** retaining `defaultLightTheme` and `defaultDarkTheme` sheets across rapid light/dark toggles, plus (b) a **bounded per-component LRU `Map<string, StyleSheetStyles>`** (e.g., max `16` custom slots) keyed strictly on `${themeCacheKey}:${variant}:${size}:${disabled}:${pressed}` (any single token edit changes `themeCacheKey`, preventing stale hits; dev-mode `Object.freeze` guards cache entries). `NFR-002` runtime profiling remains `TARGET_PENDING` (`DEC-P1-002`).
* **Zero-Provider Safety (`TSR-016` `PROPOSED`):** Native `ThemeContext` defaults directly to `defaultLightTheme` + its pinned cache key so standalone rendering (`<Button />`) works without wrappers (`NFR-004`).

---

## 3. Runtime Theme Switching & Persistence Boundary (`EVRA-DOC-009`)

* Switching `mode="light" | "dark"` or passing updated `theme` objects updates Web `--evra-*` variables / Native Context deterministically across nested subtrees (`FR-030`).
* Persisting user preferences to `localStorage`, cookies, or `AsyncStorage` remains **application responsibility** (`EVRA-DOC-009` Sec. 2 #6).
