# EVRA-ADR-005 — Native Styling and Cross-Platform Theme Resolution Engine

| Field | Value |
|---|---|
| **ADR Identifier** | `EVRA-ADR-005` |
| **Title** | Subtree & Pre-Hydration Web `ThemeProvider` vs. Two-Level Structural Native `StyleSheet` Cache |
| **Status** | `PROPOSED` *(Revision Requested in Phase 02.3 — Updated v1.2.0 awaiting re-review)* |
| **Date** | `2026-12-16` |
| **Version** | `1.2.0` *(Phase 02.4 Revision)* |

---

## 1. Context
`EVRA-DOC-005` established CSS Modules + CSS Variables on Web and `React Native StyleSheet` on Native, with theme delivery mechanics deferred to `Q-015`. During Phase 02.3 review (`Ezhil`, `2026-12-16`), the Maintainer issued **`REVISE`** on `EVRA-ADR-005`: *"Revise subtree rendering, SSR/pre-hydration theme initialization, and Native structural cache correctness before acceptance."* Specifically, defaulting blindly to `display: contents` creates accessibility/layout caveats, `mode="system"` pre-hydration FOUC vs. React hydration mismatch behavior needed rigorous specification, and Native structural theme caching needed exact key canonicalization, cache invalidation, and default-theme eviction protection.

## 2. Problem Statement
How should EVRA UI's separated Web (`@evra-ui/react`) and Native (`@evra-ui/native`) `ThemeProvider` architectures deliver light, dark, OS-adaptive `system`, and nested brand themes without unnecessary DOM wrappers, SSR flash/hydration mismatches, or Native `StyleSheet` cache thrashing / stale hits?

## 3. Decision Drivers
* Preserve strict Web (`--evra-*` CSS Vars) and Native (`StyleSheet`) platform separation (`CON-003`, `CON-006`).
* Render nested Web subtree themes without injecting unwanted Flex/Grid block wrappers **and** without depending on `display: contents` side effects or unapproved `asChild` (`CBR-011` `PROPOSED`).
* Resolve SSR/pre-hydration initial `light`/`dark`/`system` theme state cleanly prior to paint **without** React hydration mismatches (`PLR-006`).
* Guarantee Native theme caching works reliably even when consumers construct inline `createTheme(...)` objects on re-render, with exact invalidation and bounded memory (`NFR-002` `TARGET_PENDING`).
* Support zero-provider fallback rendering (`TSR-016` `PROPOSED`, `NFR-004`) and `FR-041` (`PROPOSED`) TypeScript augmentation compatibility.

## 4. Considered Options
* **Option A — JS Style Object Context on Both Web & Native:** Violates Web zero-runtime CSS (`NFR-001`).
* **Option B — CSS Parser Polyfill on Native:** Violates Native `StyleSheet` constraint (`CON-006`).
* **Option C — Refined Separated Platform Delivery Backed by Canonical `@evra-ui/theme` (`PROPOSED` Revision):**
  1. **Web Subtree & Root Rendering (`@evra-ui/react`, zero DOM wrapper bloat & zero `asChild` dependency):**
     * *Root Document Mode (`target="document"` or `applyToDocumentRoot`):* Writes `data-evra-theme` and delta `--evra-*` vars onto `document.documentElement` (`<html>`) directly (`0` DOM wrapper elements added).
     * *Consumer-Host Binding (`renderContainer` / `getThemeProps()` — Preferred for Subtree Scopes):* Exposes `{ "data-evra-theme": resolved.mode, style: deltaCssVars }` props so consumers spread theme scope directly onto their existing semantic `<section>`, `<main>`, or layout container (`0` extra DOM nodes, zero `display: contents` side effects, zero `asChild` merge hacks).
     * *Transparent Subtree Wrapper Fallback (Default when no `getThemeProps()` consumer host is used):* Renders `<div data-evra-theme={resolved.mode} style={{ ...deltaCssVars, display: "contents" }}>` only for pure React Context + descendant CSS var inheritance — explicitly documenting `display: contents` limits (cannot carry container background/padding/border itself; consumer sets background via child surface component or uses `getThemeProps()` on a real box).
     * *Portal Propagation:* Portal hosts (`Dialog`, `Popover`, `Tooltip`, `Toast`) read nearest `ThemeContext` and mirror `data-evra-theme` + active delta `--evra-*` onto the body-mounted Portal container.
  2. **Web SSR & Pre-Hydration Initialization (`PLR-006`, Zero Hydration Mismatch):**
     * *Static Known Mode (`mode="light" | "dark"`):* Server emits exact `data-evra-theme` + delta `--evra-*` inline vars directly in SSR HTML (`0` flash, `0` mismatch).
     * *OS-Adaptive Root Mode (`mode="system"`):* `@evra-ui/react` provides an optional deterministic inline script string **`getThemeInitScript({ storageKey?, defaultMode? })`** placed in Next.js `<head>` (`beforeInteractive`) that synchronously resolves OS `window.matchMedia("(prefers-color-scheme: dark)")` (and optional app-owned preference key) onto `<html>` `data-evra-theme` **before first paint**. Because `<html>` carries consumer `suppressHydrationWarning` while `ThemeProvider` reads initial mounted state via `useSyncExternalStore` / post-mount `useEffect` (returning consistent server/first-client JS state until post-hydration sync while CSS `--evra-*` vars have already styled the DOM accurately via `data-evra-theme`!), **neither SSR FOUC nor React tree hydration errors occur**. *(Nested `mode="system"` subtrees inherit resolved root mode cleanly via CSS + effect without rendering mismatched markup.)*
  3. **Native Canonical Structural Theme Cache (`@evra-ui/theme` + `@evra-ui/native`):**
     * *Deterministic Key (`themeCacheKey`):* `createTheme()` computes a canonical structural hash (`themeCacheKey`) by traversing normalized `ThemeSchema` paths in **sorted key order** (formatting numeric/string/rgba scalars deterministically — independent of JavaScript property insertion order or object reference!).
     * *Context Stability:* Native `ThemeProvider` memoizes the resolved theme by `[parentThemeCacheKey, overridesCacheKey]` so parent re-renders passing equivalent inline `theme={{ ... }}` objects keep the exact same Context reference and cache key.
     * *Two-Level Cache & Eviction Safety:* Static layout rules compile once at module load (`StyleSheet.create`). Component theme sheets resolve from a **pinned non-evicting base map** (holding built-in `defaultLightTheme` and `defaultDarkTheme` so light/dark flips are always `O(1)` warm hits) PLUS a **bounded per-component LRU `Map<string, StyleSheetStyles>`** (e.g., max `16` custom theme entries per component) keyed strictly by `${themeCacheKey}:${variant}:${size}:${disabled}:${pressed}` (**exact invalidation**: any single token change produces a new `themeCacheKey`, guaranteeing `0` stale hits; dev-mode `Object.freeze` guards against accidental cache mutation).

## 5. Proposed Decision *(Revised Proposal — Awaiting Maintainer Re-Review)*
**Proposed Recommendation: Option C — Adopt Root `<html>` + Preferred `getThemeProps()` / Safe `display: contents` Fallback Web delivery, Pre-Hydration `getThemeInitScript()` + Hydration-Safe Sync (`mode="system"`), Portal var mirroring, and Native two-level canonical `themeCacheKey` + pinned-defaults bounded LRU `StyleSheet` caching.**

## 6. Rationale
Preferring `<html>` root attachment and `getThemeProps()` container spreading avoids both `<div>` Flex/Grid breakage AND `display: contents` box-less edge cases, separating pre-paint DOM CSS variables (`getThemeInitScript()` + `data-evra-theme`) from React JS render state eliminates `mode="system"` FOUC and hydration mismatches cleanly, and sorted-key canonical `themeCacheKey` + pinned defaults + bounded LRU fixes every inline-object miss and eviction hazard on React Native.

## 7. Advantages
* Eliminates Flex/Grid wrapper distortion without requiring unapproved `CBR-011` (`asChild`) or breaking box styling when `getThemeProps()` is used.
* Zero pre-hydration FOUC and zero React hydration mismatch for `mode="system"`, while keeping persistence (`localStorage`/`AsyncStorage`) application-owned (`EVRA-DOC-009`).
* Canonical sorted-key `themeCacheKey` prevents inline object thrashing and stale cache hits on Native (`NFR-002`).
* Pinned default `light`/`dark` slots + bounded custom LRU guarantee predictable memory and fast mode toggling.

## 8. Disadvantages
* Pre-hydration root `mode="system"` requires Next.js/SSR apps to render `<head>` initialization script + `suppressHydrationWarning` on `<html>` (documented cleanly in setup guides per `DXR-014`).
* Components with custom `display: contents` fallback wrapper require explicit surface children to render background colors if `getThemeProps()` is omitted.
* Numeric RN frame/memory thresholds remain `TARGET_PENDING` (`DEC-P1-002`) until Phase 06 profiling (`DVG-007`).

## 9. Consequences
* `@evra-ui/theme` owns sorted-key canonical `themeCacheKey` hashing (pure TS, zero UI/DOM/RN).
* Web `ThemeProvider` exposes `target="document"` / `getThemeProps()` / fallback wrapper + `getThemeInitScript()` helper; Portals mirror active theme attributes/delta vars.
* Native components separate pinned base sheets from bounded custom LRU sheets (`StyleSheet.create`).

## 10. Alternatives Rejected
* **Option A (JS style object Context on Web):** Violates `CON-003` & `NFR-001`.
* **Option B (CSS variable parser on Native):** Violates `CON-006`.
* **Prior v1.0.0/v1.1.0 drafts (Mandatory block `<div>`, `WeakMap` object identity, unguarded `display: contents` only):** Rejected under `FND-003`, `FND-005`, and Phase 02.3 Maintainer `REVISE` ruling.

## 11. Related Requirements
* **Directly Addressed:** `FR-028`, `FR-029`, `FR-030`, `TSR-003`–`TSR-006`, `TSR-009`.
* **Supporting:** `FR-031`, `FR-032`, `NFR-002` (`TARGET_PENDING`), `NFR-004`, `NFR-006`, `PLR-004`, `PLR-006`, `PLR-008`, `DXR-014`.
* **Related:** `FR-041` (`PROPOSED`), `TSR-016` (`PROPOSED`).

## 12. Related Open Questions
* `Q-015` (Separated Web & Native theme resolution and caching engine). *(Remains `OPEN` pending Maintainer acceptance of this revised ADR and Phase 06 verification.)*

## 13. Related Architecture Documents
* [09-WEB-PLATFORM-ARCHITECTURE.md](../09-WEB-PLATFORM-ARCHITECTURE.md) (`EVRA-DOC-045`)
* [10-NATIVE-PLATFORM-ARCHITECTURE.md](../10-NATIVE-PLATFORM-ARCHITECTURE.md) (`EVRA-DOC-046`)
* [13-STYLING-ARCHITECTURE.md](../13-STYLING-ARCHITECTURE.md) (`EVRA-DOC-049`)
* [15-THEME-ARCHITECTURE.md](../15-THEME-ARCHITECTURE.md) (`EVRA-DOC-051`)

## 14. Validation Criteria
* Pure Node tests assert canonical `themeCacheKey` equality across reordered/equivalent inline overrides, `0` key collisions on token changes, and strict LRU cap eviction without evicting pinned `light`/`dark` defaults.
* Playwright SSR smoke tests verify `getThemeInitScript()` renders zero dark/light FOUC, zero React hydration console warnings, intact Flex/Grid bounds via `getThemeProps()` / `<html>`, and nested Portal inheritance.

## 15. Review History
* `2026-12-16` — `1.0.0` (`PROPOSED`): Initial Phase 02 theme resolution ADR.
* `2026-12-16` — `1.1.0` (`PROPOSED`): Refined for `FND-003` & `FND-005`.
* `2026-12-16` — `1.2.0` (`PROPOSED`): **Phase 02.4 Revision (`REVISE` by Maintainer `Ezhil`):** Added `getThemeProps()` preferred host over `display: contents` caveats, exact `getThemeInitScript()` pre-hydration + hydration-safe `mode="system"` contract, sorted-key canonical `themeCacheKey`, pinned defaults + bounded custom LRU + cache invalidation invariants.

## 16. Supersession Information
* Internally revises `v1.1.0` theme delivery details. Remains `PROPOSED` awaiting Maintainer re-review.
