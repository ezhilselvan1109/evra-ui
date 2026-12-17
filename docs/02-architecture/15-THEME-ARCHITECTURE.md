# Theme Architecture

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-051` |
| **Title** | Theme Architecture |
| **Version** | `1.4.0` |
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

### 2.1 Web Theme Delivery, Inert Fallback, 7-Layer SSR/Pre-Hydration & Portals (`ADR-005` `PROPOSED` `v1.4.0`, `PLR-006`)
* **Zero Unnecessary DOM Wrappers & Runtime Plain-JS Fallback Guard (`TSR-006`, `P251-COR-003`):** Web `ThemeProvider` avoids Flex/Grid-breaking block `<div>` wrappers and zero-dependency `CBR-011` `asChild`:
  * *Priority 1 — Document Root (`target="document"`):* Applies client/hydration `data-evra-theme` and delta `--evra-*` custom properties onto `<html>` (`0` wrapper nodes); during `mode="system"` SSR, JSX avoids rendering a hardcoded conflicting `data-evra-theme` attribute on `<html>` so pre-hydration script state is never clobbered.
  * *Priority 2 — Consumer-Host Prop Binding (`getThemeProps()` — Preferred for Subtrees):* Exposes `{ "data-evra-theme": resolved.mode, style: deltaCssVars }` for consumer spread onto real semantic boxes (`<section {...getThemeProps()}>`), achieving `0` extra DOM nodes and preserving full CSS box/landmark semantics.
  * *Constrained Fallback (`display: contents` without `getThemeProps()`):* Emits a **strictly inert** `<div data-evra-theme={resolved.mode} style={{ ...deltaCssVars, display: "contents" }}>`. `ThemeProviderProps` TypeScript declarations, `satisfies`/whitelist filtering, and runtime plain-JS rest-prop stripping block `role`, `aria-*`, `tabIndex`, `id`, and layout/background `className` with a dev warning so neither TypeScript nor JavaScript consumers (`PLR-015`) re-introduce `display: contents` AX/layout-box bugs (verified across engines in `DVG-008`).
* **7-Layer SSR & Pre-Hydration Ownership (`mode="system" | "light" | "dark"`, `P253-FND-002`, `P251-COR-004`):**
  * *Phase 1 (Pre-Hydration DOM Init):* Static `mode="light" | "dark"` serializes exact `data-evra-theme` + delta CSS vars directly in SSR HTML. For `mode="system"`, optional `<head>` helper **`getThemeInitScript({ storageKey?, defaultMode? })`** (`app/layout.tsx` / `_document.tsx`) writes `data-evra-theme` onto `<html suppressHydrationWarning>` cleanly before paint using allowlisted `defaultMode`, `JSON.stringify`-escaped `storageKey`, defensive `try { localStorage.getItem(...) } catch {}` handling (`NFR-013`), and consumer `<script nonce={...}>` CSP ownership (`localStorage` stays app-owned, `EVRA-DOC-009`; zero EVRA `dangerouslySetInnerHTML`).
  * *Phase 2 (Deterministic React Context Sync):* During SSR and first client hydration pass, `ThemeProvider` initializes `useTheme().resolvedMode` deterministically to `defaultMode` (`0` render-time `window`/`document`/`matchMedia` reads per `PLR-004`) and syncs immediately post-mount via `useSyncExternalStore` / `useEffect`. *(Zero FOUC & zero hydration mismatch remain smoke-verified targets under `SMK-07`/`SMK-08`, never pre-claimed.)* Nested explicit `mode="system"` inherits OS `prefers-color-scheme`; omitting `mode` inherits ancestor themes.
* **Portal Theme Inheritance & Zero-Provider Safety (`TSR-016` `PROPOSED`):** Overlay `Portal` mounts mirror nearest `ThemeContext` `data-evra-theme` + delta `--evra-*` onto `document.body` containers; default styles resolve provider-free whenever `tokens.css` is loaded.

### 2.2 Native Theme Delivery & 14-Case Bijective Canonical `StyleSheet` Cache (`ADR-005` `PROPOSED` `v1.4.0`, `P253-FND-008`)
* **Bijective Canonical `themeCacheKey` & Context Stability:** `createTheme()` computes an exact `14`-case bijective sorted-key canonical serialization string `themeCacheKey` (`serializeThemeKey()`: UTF-16 lexicographic key sort, preserved array order, `-0` -> `0`, object omitted `undefined`, unambiguous length/tag framing on strings/arrays/records/scalars, synchronous `TypeError` on functions/`Symbol`/`bigint`/`NaN`/`Infinity`/cycles — guaranteeing collision-free equality). Native `ThemeProvider` memoizes by `[parentThemeCacheKey, overridesCacheKey]`.
* **Two-Level Cache & Tuple Key Correctness:** Static layout rules compile once via `StyleSheet.create(...)`. Theme sheets combine (a) a **pinned non-evicting base map** retaining `defaultLightTheme` and `defaultDarkTheme`, plus (b) a **bounded per-component LRU `Map<string, StyleSheetStyles>`** (default max `16`) keyed unambiguously by **`JSON.stringify([themeCacheKey, variant, size, !!disabled, !!pressed])`** (`0` pipe-delimiter or stale-hit bugs; any future hash index preserves semantic retained equality + dev `Object.freeze`). `NFR-002` frame & RN native style-ID profiling remains `TARGET_PENDING` (`DEC-P1-002`, `DVG-007`).
* **Zero-Provider Safety (`TSR-016` `PROPOSED`):** Native `ThemeContext` defaults directly to `defaultLightTheme` + its pinned cache key so standalone rendering (`<Button />`) works without wrappers (`NFR-004`).

---

## 3. Runtime Theme Switching & Persistence Boundary (`EVRA-DOC-009`)

* Switching `mode="light" | "dark"` or passing updated `theme` objects updates Web `--evra-*` variables / Native Context deterministically across nested subtrees (`FR-030`).
* Persisting user preferences to `localStorage`, cookies, or `AsyncStorage` remains **application responsibility** (`EVRA-DOC-009` Sec. 2 #6).
