# EVRA-ADR-005 — Native Styling and Cross-Platform Theme Resolution Engine

| Field | Value |
|---|---|
| **ADR Identifier** | `EVRA-ADR-005` |
| **Title** | Separated Web CSS-Variable Provider vs. Native Memoized `StyleSheet` Theme Resolution |
| **Status** | `PROPOSED` |
| **Date** | `2026-12-16` |
| **Related Requirements** | `FR-028`–`032`, `TSR-003`–`009`, `TSR-016` (`PROPOSED`), `NFR-002`, `NFR-004`, `NFR-006`, `PLR-006`, `PLR-008` |
| **Related Open Questions** | `Q-015` |
| **Related Architecture Documents** | [10-NATIVE-PLATFORM-ARCHITECTURE.md](../10-NATIVE-PLATFORM-ARCHITECTURE.md), [13-STYLING-ARCHITECTURE.md](../13-STYLING-ARCHITECTURE.md), [15-THEME-ARCHITECTURE.md](../15-THEME-ARCHITECTURE.md) |

---

## 1. Context
`EVRA-DOC-005` established shared theme contracts/schemas with CSS Modules + CSS Variables on Web and `React Native StyleSheet` on Native, leaving the concrete separated theme delivery mechanics deferred to `Q-015`.

## 2. Problem Statement
How should `ThemeProvider` resolve and deliver active `light`, `dark`, and nested brand themes cleanly across SSR Web trees and React Native scrolling lists without cross-platform runtime leaks or per-render allocation bottlenecks?

## 3. Decision Drivers
* Guarantee nested `ThemeProvider` subtree isolation on both Web and Native (`TSR-006`).
* Eliminate Next.js SSR theme flash regressions (`PLR-006`).
* Minimize React Native per-render `StyleSheet` object allocations (`NFR-002`).
* Support zero-provider fallback rendering (`TSR-016` `PROPOSED`, `NFR-004`).

## 4. Considered Options
* **Option A — Single JS Style Object Context on Both Web & Native:** Forces runtime inline CSS styles on Web (`NFR-001` violation) and breaks SSR CSS Module decoupling.
* **Option B — CSS Polyfill Engine on Native:** Parses CSS strings or emulates cascade in JS on React Native (`CON-006` violation, adds runtime parser weight).
* **Option C — Shared Schema & `createTheme()` in `@evra-ui/theme`, Paired with Separated Platform Providers:**
  * **Web (`@evra-ui/react`):** `ThemeProvider` injects only overridden/mode delta `--evra-*` custom properties as inline CSS vars onto its scoped wrapper container (`data-evra-theme`) + Context fallback (`defaultLightTheme`), matching precompiled `:root` token defaults cleanly in SSR HTML.
  * **Native (`@evra-ui/native`):** `ThemeProvider` memoizes `ResolvedTheme` via `useMemo` and styled components resolve cached `StyleSheet` objects via a `WeakMap<ResolvedTheme, Styles>` lookup table, defaulting Context directly to `defaultLightTheme`.

## 5. Decision *(Proposed — Awaiting Maintainer Ruling)*
**Proposed Recommendation: Option C — Adopt separated Web delta CSS-var `ThemeProvider` and Native `WeakMap`-cached `StyleSheet` resolution backed by shared `@evra-ui/theme`.**

## 6. Rationale
Option C gives Web consumers true zero-runtime CSS Module resolution + instant SSR hydration + nested CSS cascade scoping while giving Native consumers pure `StyleSheet` performance with near-zero re-render allocation overhead (`NFR-002`) and full zero-provider safety (`NFR-004`).

## 7. Advantages & Disadvantages
* **Advantages:** Zero CSS runtime parsing on Native; zero runtime style injection on Web; clean nested overrides (`TSR-006`); automatic GC via `WeakMap` when ephemeral custom themes unmount.
* **Disadvantages:** Platform providers must be maintained in `@evra-ui/react` and `@evra-ui/native` respectively; render-frame benchmarks (`NFR-002`) remain `TARGET_PENDING` until Phase 06 verification (`DEC-P1-002`).

## 8. Consequences
* `@evra-ui/theme` exposes zero React UI components (`ThemeProvider` belongs strictly in `@evra-ui/react` and `@evra-ui/native`).
* Shared unit tests validate `createTheme()` and `mergeTheme()` in pure Node (`NFR-027`).

## 9. Alternatives Rejected
* **Option A:** Violates Web zero-runtime CSS Modules architecture (`CON-003`, `NFR-001`).
* **Option B:** Violates Native `StyleSheet` constraint (`CON-006`).

## 10. Review / Supersession History
* `2026-12-16` — `1.0.0` (`PROPOSED`): Phase 02 theme resolution ADR addressing `Q-015`.
