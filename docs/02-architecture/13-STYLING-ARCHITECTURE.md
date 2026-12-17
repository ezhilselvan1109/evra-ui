# Styling Architecture

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-049` |
| **Title** | Styling Architecture |
| **Version** | `1.5.0` |
| **Status** | `APPROVED` |
| **Owner** | Design System & Cross-Platform Styling Architect |
| **Reviewer** | Maintainer (`Ezhil` — Approved `2026-12-17`) |
| **Created Date** | `2026-12-16` |
| **Updated Date** | `2026-12-17` |
| **Purpose** | Define how EVRA UI translates shared design intent into Web CSS Modules + `--evra-*` CSS Variables and Native React Native `StyleSheet` rules with zero runtime CSS-in-JS and clean consumer override precedence. |
| **Scope** | Styling compilation, class scoping, CSS distribution (`Q-014`), Native `StyleSheet` caching (`Q-015`), resets, escape hatches (`TSR-011`), and `sx` boundary enforcement (`Q-019`). |
| **Related Documents** | [04-ARCHITECTURE-BASELINE.md](../00-overview/04-ARCHITECTURE-BASELINE.md), [14-DESIGN-TOKEN-ARCHITECTURE.md](./14-DESIGN-TOKEN-ARCHITECTURE.md), [15-THEME-ARCHITECTURE.md](./15-THEME-ARCHITECTURE.md), [ADR-004](./adr/ADR-004-web-styling-and-css-distribution.md), [ADR-005](./adr/ADR-005-native-styling-and-theme-resolution-engine.md) |
| **Related Requirements** | `FR-025`–`FR-027`, `FR-031`–`FR-033`, `TSR-007`–`TSR-012`, `TSR-016` (`PROPOSED`), `NFR-001`–`NFR-002`, `NFR-016` (`TARGET_PENDING`), `PLR-003`, `PLR-013`, `A11Y-005`, `A11Y-011` |

---

## 1. Cross-Platform Styling Split

EVRA UI rejects a single cross-platform CSS runtime (`CON-003`, `NFR-001`). Instead, shared semantic intent maps cleanly at build and theme-resolution time into idiomatic styling engines:

```mermaid
flowchart LR
    TOKENS["@evra-ui/tokens (Layer 1 & Layer 2 Design Intent)"]
    THEME["@evra-ui/theme (Theme Schema, createTheme & themeCacheKey)"]

    TOKENS --> W_VARS["Build-Time CSS Var Map (--evra-* Layer 1/2)"]
    THEME --> W_PROV["Web ThemeProvider (html / getThemeProps() / fallback)"]
    W_CSS["Web Component *.module.css + Local Layer 3 Vars (--evra-<comp>-*)"]
    W_VARS --> W_CSS
    W_PROV --> W_CSS

    TOKENS --> N_MAP["Native Theme Dictionary"]
    THEME --> N_PROV["Native ThemeProvider (Context + Structural Cache)"]
    N_SS["Native StyleSheet.create + Pinned Defaults & Bounded LRU"]
    N_MAP --> N_SS
    N_PROV --> N_SS
```

---

## 2. Web Styling Architecture (`CSS Modules + CSS Variables`) — `ADR-004` (`ACCEPTED`)

1. **Zero Runtime CSS-in-JS (`NFR-001`, `TSR-010`):** Component styles reside in static `*.module.css` files compiled ahead of time; zero `<style>` tags are dynamically synthesized during React renders.
2. **Prefix, Layer Ownership & Collision Prevention (`TSR-007`, `COR-009`):** Layer 1 and Layer 2 custom properties (`--evra-<category>-<role>`) originate in `@evra-ui/tokens` (`tokens.css`); **Layer 3 component-scoped overrides (`--evra-<comp>-*`)** are authored locally inside `@evra-ui/react` component stylesheets and default to Layer 2 semantic variables. All outputs wrap cleanly inside optional `@layer evra` CSS cascade ordering (`ACCEPTED` in [ADR-004](./adr/ADR-004-web-styling-and-css-distribution.md)) so consumer styles and Tailwind/utility classes override defaults reliably without `!important` (`TSR-011`).
3. **Variant & State Mapping (`TSR-015`, `NFR-022`):** Component variants (`variant`, `color`, `size`) and interaction flags map cleanly to precompiled CSS Module class compositions (`data-variant`, `data-disabled`, `:hover`, `:focus-visible`, `aria-invalid="true"`) rather than inline runtime CSS rules.
4. **Global Styles & Reset Policy (`NFR-016` `TARGET_PENDING`):** No hidden global `* { margin: 0 }` reset is injected unconditionally. Component CSS relies on explicit component-root `box-sizing: border-box` and font inheritance (`inherit`), with an optional opt-in `@evra-ui/react/reset.css` entry if consumers request baseline normalization.
5. **CSS Distribution & Hybrid Rollup/PostCSS Pipeline (`COR-001`, `Q-014` — `ADR-004` & `ADR-009` `v1.5.0` `ACCEPTED`):** Compiled via **Rollup + `postcss`** (`postcss-modules` + `lightningcss`), `@evra-ui/react` emits a single deduplicated `dist/styles.css` (comprising `@evra-ui/tokens/tokens.css` + all component CSS Module outputs in deterministic `@layer evra` cascade order) alongside component-level CSS exports (`@evra-ui/react/button.css`) cleanly with zero injected CSS `<style>` loaders (`TSR-008`, `NFR-016` `PROPOSED`/`TARGET_PENDING`). CSS deduplication and import behavior MUST be verified in Phase 05–06 smoke builds (`DVG-005`).

---

## 3. Native Styling Architecture (`React Native StyleSheet`) — `ADR-005` (`ACCEPTED` `v1.5.0`)

1. **Zero CSS Parsing on Native (`TSR-009`, `CON-006`):** Native components never import `.css` files or parse CSS variable strings.
2. **Two-Level Structural `StyleSheet` Cache (`COR-005`, `NFR-002` `TARGET_PENDING`):**
   * *Static structural rules* compile once at module load via `StyleSheet.create`.
   * *Theme-dependent token styles* use `createTheme()`'s `14`-case bijective canonical `serializeThemeKey()` string (`themeCacheKey`) plus unambiguous `JSON.stringify([themeCacheKey, variant, size, !!disabled, !!pressed])` cache tuple keys across a **pinned non-evicting base map** (`defaultLightTheme`/`defaultDarkTheme`) plus a **bounded per-component LRU `Map<string, ComponentThemeStyles>`**, preventing delimiter ambiguity, inline-object misses, and stale hits (any future hash index must still verify retained equality; `NFR-002` profiling remains `TARGET_PENDING`).
3. **Consumer Precedence (`TSR-011`):** Native components pass styles via array composition `[resolvedStyles.root, variantStyle, stateStyle, props.style]`, allowing `StyleProp` callbacks/arrays from consumers to win cleanly without override hacks.
4. **Platform Visual Parity Rules (`FR-027`, `PLR-013`):** Shadow/elevation tokens map to `shadowColor`/`shadowOffset`/`shadowOpacity`/`shadowRadius` on iOS and `elevation` on Android (`Platform.select`), while Flexbox layouts avoid CSS Grid assumptions unavailable in Yoga.

---

## 4. `sx` Prop Boundary (`TSR-010`, `Q-019`)

Per [ADR-007](./adr/ADR-007-component-api-composition-events-and-polymorphism.md) (`ACCEPTED`), `SRC-002`'s optional `sx` runtime style-object prop (`L422`) is **excluded** (`Q-019` `DESIGN_ACCEPTED_PENDING_EXECUTION`, pending Phase 04 `CBR-015` docs): supporting `sx` would force runtime CSS generation / dynamic style hashing on Web, violating `CON-003` and `NFR-001`.
