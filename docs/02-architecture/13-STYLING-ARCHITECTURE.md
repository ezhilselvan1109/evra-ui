# Styling Architecture

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-049` |
| **Title** | Styling Architecture |
| **Version** | `1.0.0` |
| **Status** | `IN_REVIEW` |
| **Owner** | Design System & Cross-Platform Styling Architect |
| **Reviewer** | Maintainer (Pending Review) |
| **Created Date** | `2026-12-16` |
| **Updated Date** | `2026-12-16` |
| **Purpose** | Define how EVRA UI translates shared design intent into Web CSS Modules + `--evra-*` CSS Variables and Native React Native `StyleSheet` rules with zero runtime CSS-in-JS and clean consumer override precedence. |
| **Scope** | Styling compilation, class scoping, CSS distribution (`Q-014`), Native `StyleSheet` caching (`Q-015`), resets, escape hatches (`TSR-011`), and `sx` boundary enforcement (`Q-019`). |
| **Related Documents** | [04-ARCHITECTURE-BASELINE.md](../00-overview/04-ARCHITECTURE-BASELINE.md), [14-DESIGN-TOKEN-ARCHITECTURE.md](./14-DESIGN-TOKEN-ARCHITECTURE.md), [15-THEME-ARCHITECTURE.md](./15-THEME-ARCHITECTURE.md), [ADR-004](./adr/ADR-004-web-styling-and-css-distribution.md), [ADR-005](./adr/ADR-005-native-styling-and-theme-resolution-engine.md) |
| **Related Requirements** | `FR-025`–`FR-027`, `FR-031`–`FR-033`, `TSR-007`–`TSR-012`, `NFR-001`–`NFR-002`, `NFR-016`, `PLR-003`, `PLR-013`, `A11Y-005`, `A11Y-011` |

---

## 1. Cross-Platform Styling Split

EVRA UI rejects a single cross-platform CSS runtime (`CON-003`, `NFR-001`). Instead, shared semantic intent maps cleanly at build and theme-resolution time into idiomatic styling engines:

```mermaid
flowchart LR
    TOKENS["@evra-ui/tokens (Raw and Semantic Design Intent)"]
    THEME["@evra-ui/theme (Theme Schema and createTheme)"]

    TOKENS --> W_VARS["Build-Time CSS Var Map (--evra-*)"]
    THEME --> W_PROV["Web ThemeProvider (Scoped --evra-* Inline Vars)"]
    W_CSS["Web Component *.module.css (Static Compiled CSS)"]
    W_VARS --> W_CSS
    W_PROV --> W_CSS

    TOKENS --> N_MAP["Native Theme Dictionary"]
    THEME --> N_PROV["Native ThemeProvider (Context + WeakMap Cache)"]
    N_SS["Native StyleSheet.create / Memoized Resolver"]
    N_MAP --> N_SS
    N_PROV --> N_SS
```

---

## 2. Web Styling Architecture (`CSS Modules + CSS Variables`) — `ADR-004` (`PROPOSED`)

1. **Zero Runtime CSS-in-JS (`NFR-001`, `TSR-010`):** Component styles reside in static `*.module.css` files compiled ahead of time; zero `<style>` tags are dynamically synthesized during React renders.
2. **Prefix & Collision Prevention (`TSR-007`):** All custom properties follow the canonical `--evra-<category>-<role>` convention (replacing `SRC-002`'s `--ez-*`), wrapped cleanly inside optional `@layer evra` CSS cascade ordering (`PROPOSED` in [ADR-004](./adr/ADR-004-web-styling-and-css-distribution.md)) so consumer styles and Tailwind/utility classes override defaults reliably without `!important` (`TSR-011`).
3. **Variant & State Mapping (`TSR-015`, `NFR-022`):** Component variants (`variant`, `color`, `size`) and interaction flags map cleanly to precompiled CSS Module class compositions (`data-variant`, `data-disabled`, `:hover`, `:focus-visible`, `aria-invalid="true"`) rather than inline runtime CSS rules.
4. **Global Styles & Reset Policy (`NFR-016`):** No hidden global `* { margin: 0 }` reset is injected unconditionally. Component CSS relies on explicit component-root `box-sizing: border-box` and font inheritance (`inherit`), with an optional opt-in `@evra-ui/react/reset.css` entry if consumers request baseline normalization.
5. **CSS Distribution Strategy (`Q-014` — `ADR-004`):** Package builds emit a unified deduplicated `dist/styles.css` (comprising `@evra-ui/tokens/tokens.css` + all component CSS Module outputs in deterministic cascade order) plus per-component CSS exports (`@evra-ui/react/button.css`) for Next.js and SPA bundlers (`TSR-008`, `NFR-016` `PROPOSED`).

---

## 3. Native Styling Architecture (`React Native StyleSheet`) — `ADR-005` (`PROPOSED`)

1. **Zero CSS Parsing on Native (`TSR-009`, `CON-006`):** Native components never import `.css` files or parse CSS variable strings.
2. **Two-Tier `StyleSheet` Optimization (`NFR-002`):**
   * *Static structural styles* (flex alignment, overflow, base rules) compile once at module load via `StyleSheet.create`.
   * *Theme-dependent token styles* resolve once per active `ThemeObject` instance via a `WeakMap<ThemeSchema, ComponentThemeStyles>` cache, eliminating repeated object allocation across scrolling lists (`NFR-002`).
3. **Consumer Precedence (`TSR-011`):** Native components pass styles via array composition `[resolvedStyles.root, variantStyle, stateStyle, props.style]`, allowing `StyleProp` callbacks/arrays from consumers to win cleanly without override hacks.
4. **Platform Visual Parity Rules (`FR-027`, `PLR-013`):** Shadow/elevation tokens map to `shadowColor`/`shadowOffset`/`shadowOpacity`/`shadowRadius` on iOS and `elevation` on Android (`Platform.select`), while Flexbox layouts avoid CSS Grid assumptions unavailable in Yoga.

---

## 4. `sx` Prop Boundary (`TSR-010`, `Q-019`)

Per [ADR-007](./adr/ADR-007-component-api-composition-events-and-polymorphism.md), `SRC-002`'s optional `sx` runtime style-object prop (`L422`) is **excluded** (`PROPOSED` resolution of `Q-019`): supporting `sx` would force runtime CSS generation / dynamic style hashing on Web, violating `CON-003` and `NFR-001`.
