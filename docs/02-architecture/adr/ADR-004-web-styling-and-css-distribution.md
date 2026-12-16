# EVRA-ADR-004 — Web Styling and CSS Distribution Strategy

| Field | Value |
|---|---|
| **ADR Identifier** | `EVRA-ADR-004` |
| **Title** | Web CSS Modules Compilation, `--evra-*` Scoping, Cascade Layering & CSS Distribution |
| **Status** | `PROPOSED` |
| **Date** | `2026-12-16` |
| **Related Requirements** | `FR-031`, `FR-033`, `TSR-007`–`008`, `TSR-010`–`011`, `NFR-001`, `NFR-016` (`PROPOSED`), `PLR-002`–`003`, `A11Y-005`, `A11Y-010`–`011` |
| **Related Open Questions** | `Q-014` |
| **Related Architecture Documents** | [09-WEB-PLATFORM-ARCHITECTURE.md](../09-WEB-PLATFORM-ARCHITECTURE.md), [13-STYLING-ARCHITECTURE.md](../13-STYLING-ARCHITECTURE.md), [18-BUILD-AND-DISTRIBUTION-ARCHITECTURE.md](../18-BUILD-AND-DISTRIBUTION-ARCHITECTURE.md) |

---

## 1. Context
`EVRA-DOC-005` (`CON-003`) establishes CSS Modules + CSS Variables for Web with zero runtime CSS-in-JS. `EVRA-DOC-006` (`Q-014`) deferred how CSS Modules and `--evra-*` custom-property stylesheets should be compiled and consumed across React SPAs, Next.js App/Pages Routers, and Tailwind/custom consumer stylesheets.

## 2. Problem Statement
How should `@evra-ui/tokens` and `@evra-ui/react` compile, scope, deduplicate, and distribute CSS styles so consumers experience deterministic styling order, SSR hydration parity, zero duplicate base CSS (`NFR-016`), and clean consumer overrides (`TSR-011`)?

## 3. Decision Drivers
* Guarantee zero runtime style injection (`NFR-001`).
* Ensure SSR Next.js compatibility without needing special consumer Webpack CSS-Module plugin tweaks inside `node_modules` (`PLR-002`, `TSR-008`).
* Avoid specificity wars (`!important`) when consumer `className` rules override component defaults (`TSR-011`).
* Replace `SRC-002`'s `--ez-*` custom-property names cleanly (`TSR-007`).

## 4. Considered Options
* **Option A — Require Consumer Bundlers to Compile Raw `.module.css` Inside `node_modules`:** Breaks Vite/Next/Rollup defaults where `node_modules` skips CSS Module loaders or produces inconsistent hashed class names across builds.
* **Option B — Precompile CSS Modules During Package Build + Emit Unified Deduplicated `dist/styles.css` (+ Per-Token `tokens.css` and Optional `reset.css`) Wrapped in `@layer evra`:** Package build compiles `.module.css` into deterministic scoped class hashes inside JS while bundling a single deduplicated stylesheet (`@evra-ui/react/styles.css`) + `@evra-ui/tokens/tokens.css`, preserving CSS cascade priority via `@layer evra`.

## 5. Decision *(Proposed — Awaiting Maintainer Ruling)*
**Proposed Recommendation: Option B — Precompile CSS Modules into scoped hashed classes + unified deduplicated `styles.css` (`@layer evra`) and explicit token CSS imports.**

## 6. Rationale
Precompiling CSS Modules removes fragile consumer bundler coupling (`TSR-008`), ships deduplicated CSS (`NFR-016`), ensures unlayered consumer CSS / Tailwind utilities cleanly win over component defaults (`TSR-011`), and works out-of-the-box with a single CSS import in Next.js App Router RootLayout (`PLR-002`, `PLR-006`).

## 7. Advantages & Disadvantages
* **Advantages:** Universal bundler compatibility (Next.js App/Pages Router, Vite, Webpack, Remix); deterministic cascade via `@layer evra`; zero duplicate reset bloat (`NFR-016`); clean opt-in reset (`reset.css`).
* **Disadvantages:** Consumers must import `@evra-ui/react/styles.css` once at app entry (clearly documented per `DXR-014`); compiled CSS payload KB budget requires baseline PR calibration under `DEC-P1-002`.

## 8. Consequences
* Package exports in `@evra-ui/react` MUST expose `"./styles.css"`, `"./tokens.css"`, and `"./reset.css"` alongside component JS exports.
* Custom properties strictly follow `--evra-*` naming (`TSR-007`).

## 9. Alternatives Rejected
* **Option A (Uncompiled CSS Modules in `node_modules`):** Fails reliably across heterogeneous consumer bundler configs (`Next.js` / `Parcel` / plain setups).

## 10. Review / Supersession History
* `2026-12-16` — `1.0.0` (`PROPOSED`): Initial Phase 02 Web CSS distribution ADR addressing `Q-014`.
