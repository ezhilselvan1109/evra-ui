# Theme Architecture

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-051` |
| **Title** | Theme Architecture |
| **Version** | `1.6.0` |
| **Status** | `APPROVED` |
| **Owner** | Design System Architect |
| **Reviewer** | Maintainer (`Ezhil` — Approved `2026-12-17`) |
| **Created Date** | `2026-12-16` |
| **Updated Date** | `2026-12-17` |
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

### 2.1 Web Theme Delivery, Inert Fallback, 7-Layer SSR/Pre-Hydration & Portals (`ADR-005` `ACCEPTED` `v1.5.0`, `PLR-006`)
* **Zero Unnecessary DOM Wrappers & Strict Closed Prop Allowlist (`TSR-006`, `P255-FND-003`, `P255-FND-007`):** Web `ThemeProvider` avoids Flex/Grid-breaking block `<div>` wrappers and zero-dependency `CBR-011` `asChild`:
  * *Static Root SSR Helper (`getRootThemeProps(mode, theme?)` — `@evra-ui/react/server`):* Accepts ONLY `"light" | "dark"` (rejects `"system"` with synchronous `Error`) and optional `theme?: ThemeSchema`, returning `{ "data-evra-theme": mode, style: deltaCssVars }` for server-owned spread onto `<html {...getRootThemeProps("dark", customTheme)}>`.
  * *Priority 1 — Document Root (`target="document"`):* Applies client/hydration `data-evra-theme` and delta `--evra-*` custom properties onto `<html>` (`0` wrapper nodes); during `mode="system"` SSR, JSX omits `data-evra-theme` on `<html suppressHydrationWarning>` so pre-hydration script state is never clobbered.
  * *Priority 2 — Consumer-Host Prop Binding (`getThemeProps()` — Preferred for Subtrees):* Exposes `{ "data-evra-theme": resolved.mode, style: deltaCssVars }` for consumer spread onto real semantic client boxes (`<section {...getThemeProps()}>`), achieving `0` extra DOM nodes.
  * *Constrained Fallback (`display: contents` without `getThemeProps()` — Strict Closed Allowlist):* Emits `<div data-evra-theme={resolved.mode} style={{ ...deltaCssVars, display: "contents" }}>`. Both `ThemeProviderProps` TypeScript types and runtime rendering enforce the **strict closed allowlist `{ children, theme, mode, target, defaultMode }`**! Every other prop (`role`, `aria-*`, `tabIndex`, `id`, `style`, `className`, `ref`, `hidden`, `inert`, `data-*`, DOM event handlers, unknown attributes) is **excluded from the rendered `<div>`** in both dev and production (`NODE_ENV !== "production"` warns naming disallowed props; `PLR-015`). Native exposes zero `display: contents` wrapper (`DVG-008` Playwright AX checks `TEST_PENDING`).
* **7-Layer SSR, Consumer Init Script Injection & No-JS Fallback (`mode="system" | "light" | "dark"`, `P255-FND-003`):**
  * *Stage 1–2 (Server Root + Pre-Hydration Init):* Static `light`/`dark` serializes via `<html {...getRootThemeProps(mode, theme?)}>`. For `mode="system"`, pure server-safe `getThemeInitScript({ storageKey?, defaultMode?, attribute? })` validates allowlisted `defaultMode`, `JSON.stringify`-escapes strings, wraps `localStorage.getItem` in `try/catch`, checks `matchMedia`, and returns raw JS string only (`0` EVRA `dangerouslySetInnerHTML`, `NFR-013`). Consumers embed it via `<script nonce={nonce} dangerouslySetInnerHTML={{ __html: getThemeInitScript(...) }} />` or Next.js `<Script id="evra-theme-init" strategy="beforeInteractive" nonce={nonce} dangerouslySetInnerHTML={...} />` *(plain JSX `{str}` HTML-escapes quotes and fails)*.
  * *Stage 3–5 (Hydration Sync + Deterministic No-JS / Init-Failure Fallback):* During SSR and hydration, `ThemeProvider` sets `resolvedMode` deterministically to `defaultMode` (`0` render-time `window`/`document`/`matchMedia` reads, `PLR-004`) and syncs post-mount via `useSyncExternalStore`. With JS disabled or init/storage failure: static `getRootThemeProps` keeps full styling with `0` JS, while `mode="system"` falls back deterministically to outer `:root` `defaultLightTheme` variables in `tokens.css` (plus optional `@media (prefers-color-scheme: dark)` CSS layer). *(Zero FOUC & zero hydration warnings stay `TEST_PENDING` under `SMK-07`/`SMK-08`.)*
* **Portal Theme Inheritance & Zero-Provider Safety (`TSR-016` `PROPOSED`):** Overlay `Portal` mounts mirror nearest `ThemeContext` `data-evra-theme` + delta `--evra-*` onto `document.body` containers; default styles resolve provider-free whenever `tokens.css` is loaded.

### 2.2 Native Theme Delivery & 14-Case Bijective Canonical `StyleSheet` Cache (`ADR-005` `ACCEPTED` `v1.5.0`, `P255-FND-002`)
* **Bijective Canonical `themeCacheKey` & `6`-Case Array Rule:** `createTheme()` computes `serializeThemeKey()`: UTF-16 lexicographic key sort, omitted `undefined` object properties ONLY (`{ a: 1, b: undefined } === { a: 1 }`), preserved dense ordinal array indexing, `-0` -> `0`, `JSON.stringify` string framing, and **synchronous `TypeError` on BOTH sparse array holes (`!(i in arr)`) AND dense `undefined` array elements (`[1, undefined, 2]`)** alongside functions/`Symbol`/`bigint`/`NaN`/`Infinity`/cycles. Native `ThemeProvider` memoizes by `[parentThemeCacheKey, overridesCacheKey]`.
* **Two-Level Cache & Tuple Key Correctness:** Static layout rules compile once via `StyleSheet.create(...)`. Theme sheets combine (a) a **pinned non-evicting base map** retaining `defaultLightTheme` and `defaultDarkTheme`, plus (b) a **bounded per-component LRU `Map<string, StyleSheetStyles>`** (default max `16`) keyed unambiguously by **`JSON.stringify([themeCacheKey, variant, size, !!disabled, !!pressed])`** (`0` pipe-delimiter or stale-hit bugs; any future hash index preserves semantic retained equality + dev `Object.freeze`). `NFR-002` frame & RN native style-ID profiling remains `TARGET_PENDING` (`DEC-P1-002`, `DVG-007`).
* **Zero-Provider Safety (`TSR-016` `PROPOSED`):** Native `ThemeContext` defaults directly to `defaultLightTheme` + its pinned cache key so standalone rendering (`<Button />`) works without wrappers (`NFR-004`).

---

## 3. Runtime Theme Switching & Persistence Boundary (`EVRA-DOC-009`)

* Switching `mode="light" | "dark"` or passing updated `theme` objects updates Web `--evra-*` variables / Native Context deterministically across nested subtrees (`FR-030`).
* Persisting user preferences to `localStorage`, cookies, or `AsyncStorage` remains **application responsibility** (`EVRA-DOC-009` Sec. 2 #6).
