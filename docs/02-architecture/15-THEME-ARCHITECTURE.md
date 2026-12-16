# Theme Architecture

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-051` |
| **Title** | Theme Architecture |
| **Version** | `1.0.0` |
| **Status** | `IN_REVIEW` |
| **Owner** | Design System Architect |
| **Reviewer** | Maintainer (Pending Review) |
| **Created Date** | `2026-12-16` |
| **Updated Date** | `2026-12-16` |
| **Purpose** | Define the shared theme schema contract, `createTheme()` merging and extension engine, light/dark modes, nested `ThemeProvider` isolation, Web CSS-variable vs. Native `StyleSheet` delivery, runtime switching, and standalone default fallback safety. |
| **Scope** | `@evra-ui/theme`, Web `ThemeProvider` (`@evra-ui/react`), and Native `ThemeProvider` (`@evra-ui/native`) (`Q-015`, `ADR-005`). |
| **Related Documents** | [07-THEMING-AND-STYLING-REQUIREMENTS.md](../01-requirements/07-THEMING-AND-STYLING-REQUIREMENTS.md), [13-STYLING-ARCHITECTURE.md](./13-STYLING-ARCHITECTURE.md), [14-DESIGN-TOKEN-ARCHITECTURE.md](./14-DESIGN-TOKEN-ARCHITECTURE.md), [ADR-005](./adr/ADR-005-native-styling-and-theme-resolution-engine.md) |
| **Related Requirements** | `FR-028`–`FR-032`, `TSR-003`–`TSR-009`, `TSR-016`, `NFR-002`, `NFR-004`, `NFR-006`, `PLR-005`–`PLR-006`, `DXR-009` |

---

## 1. Shared Theme Contract & `createTheme()` (`@evra-ui/theme`)

* **Canonical `ThemeSchema` (`FR-028`, `TSR-003`):** TypeScript interface requiring `mode` (`"light" | "dark"`), `tokens` (semantic color, typography, spacing, radius, border, elevation, motion, zIndex, breakpoints), and immutable metadata keys (`schemaVersion`). Invalid partial keys fail static `tsc` checks (`NFR-025`).
* **Deep Merge & Extension (`FR-029`, `TSR-005`):** `createTheme(overrides, baseTheme?)` performs structural deep merging of partial `DeepPartial<ThemeTokens>` inputs without mutating `baseTheme` or forcing consumers to redeclare unspecified tokens.
* **Built-In `light` & `dark` Themes (`TSR-004`):** `@evra-ui/theme` exports `defaultLightTheme` and `defaultDarkTheme`, both statically validated against `ThemeSchema` and `A11Y-009` contrast invariants.

---

## 2. Separated Platform Theme Delivery (`Q-015` — `ADR-005`)

```mermaid
flowchart TB
    SH_FN["createTheme() + defaultLightTheme / defaultDarkTheme (@evra-ui/theme)"]
    SH_FN --> W_PROV["Web ThemeProvider (@evra-ui/react, 'use client')"]
    SH_FN --> N_PROV["Native ThemeProvider (@evra-ui/native)"]

    W_PROV -->|"1. Merges parent Context + theme prop"| W_VARS["2. Maps ONLY overridden/mode delta keys to --evra-* inline CSS Vars on wrapper div"]
    W_VARS -->|"3. CSS cascade resolves tokens automatically in DOM subtree"| W_LEAF["Web Styled Components (CSS Modules)"]

    N_PROV -->|"1. Merges parent Context + theme prop"| N_CTX["2. Memoizes complete ResolvedTheme object via useMemo"]
    N_CTX -->|"3. Styled hooks look up WeakMap<ResolvedTheme, StyleSheet>"| N_LEAF["Native Styled Components (StyleSheet)"]
```

### 2.1 Web Theme Delivery & SSR Anti-Flash (`PLR-006`, `TSR-006`–`007`)
* **Scoped CSS Custom Properties (`TSR-006`):** `ThemeProvider` renders a lightweight wrapper (`<div data-evra-theme={resolved.mode} style={cssVarOverrides}>`) — or optional `asChild` container — inheriting outer CSS custom properties cleanly via native CSS cascade while isolating nested overrides strictly to its DOM subtree.
* **Delta Variable Emission:** When `theme` equals the default light/dark theme, `ThemeProvider` emits only the `data-evra-theme` attribute matching precompiled `tokens.css` rules (keeping inline SSR style attributes near zero bytes!); custom brand overrides emit only overridden `--evra-*` custom properties inline in initial SSR HTML so zero flash occurs on hydration (`PLR-006`).
* **Zero-Provider Safety (`TSR-016` `PROPOSED`):** Styled components consuming `var(--evra-...)` work automatically without a wrapping `ThemeProvider` whenever `styles.css` / `tokens.css` is imported (falling back to `:root` defaults); Web components needing JS mode inspection default safely to `defaultLightTheme` context.

### 2.2 Native Theme Delivery & `StyleSheet` Caching (`TSR-009`, `NFR-002`)
* **Context + Memoized Factory:** Native `ThemeProvider` resolves nested theme inheritance once in `useMemo` (`mergeTheme(parentTheme, props.theme)`) and passes a referentially stable `ResolvedTheme` object via React Context (`TSR-006`).
* **Zero-Allocation Component Resolution:** Every styled native component retrieves precompiled `StyleSheet` rules from a `WeakMap<ResolvedTheme, StyleRecord>` keyed on that stable theme object reference, avoiding runtime style object cloning per render (`NFR-002`).
* **Zero-Provider Safety (`TSR-016` `PROPOSED`):** Native `ThemeContext` defaults directly to `defaultLightTheme` so standalone rendering (`<Button />` with no provider) succeeds without runtime errors (`NFR-004`).

---

## 3. Runtime Theme Switching & Persistence Boundary (`EVRA-DOC-009`)

* Switching `mode="light" | "dark"` or passing updated `theme` objects updates Web `--evra-*` variables / Native Context deterministically across nested subtrees (`FR-030`).
* Persisting user preferences to `localStorage`, cookies, or `AsyncStorage` remains **application responsibility** (`EVRA-DOC-009` Sec. 2 #6).
