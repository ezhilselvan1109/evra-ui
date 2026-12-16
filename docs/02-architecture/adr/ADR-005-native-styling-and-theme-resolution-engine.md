# EVRA-ADR-005 — Native Styling and Cross-Platform Theme Resolution Engine

| Field | Value |
|---|---|
| **ADR Identifier** | `EVRA-ADR-005` |
| **Title** | Wrapper-Free Web `ThemeProvider` (Root/`display:contents`/Portals) & Structural LRU Native `StyleSheet` Engine |
| **Status** | `PROPOSED` |
| **Date** | `2026-12-16` |
| **Version** | `1.1.0` *(Phase 02.2 Refinement)* |

---

## 1. Context
`EVRA-DOC-005` established shared theme contracts/schemas with CSS Modules + CSS Variables on Web and `React Native StyleSheet` on Native, leaving concrete theme delivery deferred to `Q-015`. Phase 02.1 audit identified two critical flaws in the initial v1.0.0 draft:
1. `FND-003` (`COR-003`): Injecting `<div data-evra-theme>` wrappers disrupts Flex/Grid layouts and relying on unapproved `asChild` couples theming to a `PROPOSED` pattern (`CBR-011`), while `mode="system"` SSR and `Portal` inheritance were unspecified.
2. `FND-005` (`COR-005`): `WeakMap<ResolvedTheme, Styles>` thrashes on inline theme objects (`<ThemeProvider theme={{ ... }}>`) or leaks unbounded keys if keyed naively.

## 2. Problem Statement
How should `ThemeProvider` resolve and deliver active `light`, `dark`, `system`, and nested brand themes cleanly across Web CSS layouts, Portals, SSR HTML, and React Native scrolling lists without layout disruption or cache thrashing?

## 3. Decision Drivers
* Avoid layout-breaking DOM wrappers on Web Flexbox/Grid trees (`COR-003` / `FND-003`) without requiring `asChild`.
* Support OS `mode="system"` cleanly with SSR hydration parity (`PLR-006`) and propagate active theme vars into `Portal` overlays.
* Prevent `StyleSheet` cache thrashing on inline custom theme objects while bounding Native memory retention (`COR-005` / `FND-005`, `NFR-002`).
* Support zero-provider fallback rendering (`TSR-016` `PROPOSED`, `NFR-004`) and `FR-041` (`PROPOSED`) TypeScript theme augmentation.

## 4. Considered Options
* **Option A — Single JS Style Object Context on Web & Native:** Forces runtime inline CSS styles on Web (`NFR-001` violation) and breaks SSR decoupling.
* **Option B — CSS Polyfill Engine on Native:** Parses CSS variables in JS on React Native (`CON-006` violation).
* **Option C — Shared `createTheme()` + `themeCacheKey` in `@evra-ui/theme`, Paired with Refined Separated Platform Providers (`PROPOSED` Recommendation):**
  * **Web (`@evra-ui/react`):** Offers **Root Mode** (`applyToDocumentRoot` / `getThemeRootProps()` writing `data-evra-theme` + delta `--evra-*` directly onto `<html>`), **Subtree Mode** (defaulting to `<div style={{ display: "contents", ...deltaVars }}>` transparent to Flex/Grid layouts, or consumer-supplied target via `getRootProps()`), **`mode="system" | "light" | "dark"`** (`prefers-color-scheme` matchMedia in `useEffect` + SSR pre-hydration alignment), and **automatic `Portal` theme inheritance** forwarding nearest `ThemeContext` `data-evra-theme` + delta vars to Portal mount wrappers.
  * **Native (`@evra-ui/native`):** `createTheme()` computes a deterministic structural `themeCacheKey`, Native `ThemeProvider` compares theme overrides structurally/shallowly to preserve stable Context values, and styled components use a **bounded per-component LRU `Map<string, StyleSheetStyles>`** (e.g., max 16 custom entries retaining defaults) keyed by `${themeCacheKey}:${variant}:${size}:${state}`.

## 5. Proposed Decision *(Awaiting Maintainer Ruling)*
**Proposed Recommendation: Option C — Adopt wrapper-free / `display:contents` Web `ThemeProvider` (with `mode="system"` + Portal inheritance) and Native structural `themeCacheKey` + bounded LRU `StyleSheet` caching.**

## 6. Rationale
Eliminating block wrapper `<div>` disruption preserves consumer Flexbox/CSS Grid geometry without forcing `asChild`, Portal propagation prevents broken dark/brand modal themes when overlays mount on `document.body`, and switching Native from object-identity `WeakMap` to structural `themeCacheKey` + bounded LRU eliminates render-loop cache misses and caps memory cleanly.

## 7. Advantages
* Zero Flex/Grid DOM distortion on Web without needing experimental `asChild` primitives.
* Consistent nested themes inside Portaled `Dialog` / `Popover` / `Toast` overlays.
* Inline custom theme objects (`theme={{ color: ... }}`) hit the Native `StyleSheet` LRU cache deterministically on repeated renders (`NFR-002`).
* Clean TypeScript extension path for `FR-041` (`PROPOSED`) `declare module "@evra-ui/theme"`.

## 8. Disadvantages
* Platform provider implementations remain separated across `@evra-ui/react` and `@evra-ui/native`.
* Consumers targeting legacy browsers without `display: contents` ergonomics use Root `<html>` mode or `getRootProps()`.
* Native frame/memory targets (`NFR-002`) remain `TARGET_PENDING` / unbenchmarked until Phase 06 verification.

## 9. Consequences
* `@evra-ui/theme` computes canonical `themeCacheKey` alongside `createTheme()` and `mergeTheme()`, shipping zero UI components.
* Web `Portal` implementations must consume `ThemeContext` metadata and mirror `data-evra-theme` + delta `--evra-*` onto Portal containers.
* Native components replace `WeakMap` with bounded per-component LRU caches (`StyleSheet.create`).

## 10. Alternatives Rejected
* **Option A (JS style object on Web):** Violates `CON-003` & `NFR-001`.
* **Option B (Native CSS polyfill):** Violates `CON-006` (`React Native StyleSheet`).
* **Initial v1.0.0 Wrapper `<div>` + `WeakMap`:** Rejected under `COR-003` (`FND-003`) & `COR-005` (`FND-005`).

## 11. Related Requirements
* **Directly Addressed:** `FR-028` (`APPROVED`), `FR-029` (`APPROVED`), `FR-030` (`APPROVED`), `TSR-003`–`TSR-006` (`APPROVED`), `TSR-009` (`APPROVED`).
* **Supporting:** `FR-031` (`APPROVED`), `FR-032` (`APPROVED`), `NFR-002` (`APPROVED`), `NFR-004` (`APPROVED`), `NFR-006` (`APPROVED`), `PLR-004` (`APPROVED`), `PLR-006` (`APPROVED`), `PLR-008` (`APPROVED`).
* **Related:** `FR-041` (`PROPOSED`), `TSR-016` (`PROPOSED`).

## 12. Related Open Questions
* `Q-015` (Theme delivery & caching across Web & Native).

## 13. Related Architecture Documents
* [09-WEB-PLATFORM-ARCHITECTURE.md](../09-WEB-PLATFORM-ARCHITECTURE.md) (`EVRA-DOC-045`)
* [10-NATIVE-PLATFORM-ARCHITECTURE.md](../10-NATIVE-PLATFORM-ARCHITECTURE.md) (`EVRA-DOC-046`)
* [13-STYLING-ARCHITECTURE.md](../13-STYLING-ARCHITECTURE.md) (`EVRA-DOC-049`)
* [15-THEME-ARCHITECTURE.md](../15-THEME-ARCHITECTURE.md) (`EVRA-DOC-051`)

## 14. Validation Criteria
* Web unit/Playwright tests assert zero `ThemeProvider` block `<div>` layout box height disruption, working `mode="system"`, and dark/brand Portal CSS var inheritance.
* Pure Node/RNTL tests assert `createTheme()` structural `themeCacheKey` parity across identical inline objects and bounded LRU eviction at cap.

## 15. Review History
* `2026-12-16` — `1.0.0` (`PROPOSED`): Initial Phase 02 theme resolution ADR.
* `2026-12-16` — `1.1.0` (`PROPOSED`): Applied `COR-003` (`FND-003` wrapper-free/Portal/`system`), `COR-005` (`FND-005` structural `themeCacheKey` + LRU), `FR-041` note, and 20-element ADR template (`COR-007`).

## 16. Supersession Information
* Internal `v1.1.0` supersedes `v1.0.0` proposal of block wrapper `<div>` and object-identity `WeakMap`. Remains `PROPOSED`.
