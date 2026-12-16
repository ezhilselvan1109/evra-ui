# Web Platform Architecture

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-045` |
| **Title** | Web Platform Architecture |
| **Version** | `1.2.0` |
| **Status** | `IN_REVIEW` |
| **Owner** | Web Platform Architect |
| **Reviewer** | Maintainer (Pending Review) |
| **Created Date** | `2026-12-16` |
| **Updated Date** | `2026-12-16` |
| **Purpose** | Define EVRA UI's Web runtime architecture across React DOM, Next.js (SSR, App Router Server vs. Client boundaries), DOM interaction adapters, keyboard/focus management, WAI-ARIA wiring, CSS Modules + CSS Variables styling, and browser hydration safety. |
| **Scope** | `@evra-ui/headless-web`, `@evra-ui/react`, RSC server/client entry split, and web entry points of `@evra-ui/icons` (`Q-012`, `Q-014`, `DEC-P1-001`). |
| **Related Documents** | [04-ARCHITECTURE-BASELINE.md](../00-overview/04-ARCHITECTURE-BASELINE.md), [06-PACKAGE-ARCHITECTURE.md](./06-PACKAGE-ARCHITECTURE.md), [10-NATIVE-PLATFORM-ARCHITECTURE.md](./10-NATIVE-PLATFORM-ARCHITECTURE.md), [13-STYLING-ARCHITECTURE.md](./13-STYLING-ARCHITECTURE.md), [16-ACCESSIBILITY-ARCHITECTURE.md](./16-ACCESSIBILITY-ARCHITECTURE.md), [ADR-002](./adr/ADR-002-runtime-compatibility-floors-and-peer-dependencies.md), [ADR-004](./adr/ADR-004-web-styling-and-css-distribution.md), [ADR-009](./adr/ADR-009-build-distribution-esm-cjs-and-package-exports.md) |
| **Related Requirements** | `FR-006`, `FR-011`, `FR-018`, `FR-022`–`FR-023`, `FR-031`, `FR-034`–`FR-037`, `CBR-009`, `CBR-011` (`PROPOSED`), `TSR-007`–`TSR-008`, `NFR-001`, `NFR-016` (`TARGET_PENDING`), `NFR-019`, `PLR-001`–`PLR-007`, `A11Y-001`–`A11Y-011` |

---

## 1. Web Layer Separation & Responsibilities

```mermaid
flowchart TB
    APP["React / Next.js Web Consumer"] --> ENT["Server Entry (@evra-ui/react/server) OR Client/Subpath Entries (@evra-ui/react/<comp>)"]
    ENT -->|"Zero Hooks / Zero Context (RSC Safe)"| RSC["Server-Renderable Modules (@evra-ui/react/server + STYLED_ONLY static components)"]
    ENT -->|"Interactive Client Entry ('use client')"| CLI["Client Modules (Hooks, Context, Refs, Event Listeners)"]
    CLI --> HW["@evra-ui/headless-web (DOM Focus, Keyboard, Pointer, Dismissal, Portal, ARIA)"]
    CLI --> CSS["CSS Modules (*.module.css) + CSS Vars (--evra-*)"]
    RSC --> CSS
    HW --> CORE["@evra-ui/core (Shared Contracts & State Models)"]
```

---

## 2. Next.js Compatibility & RSC Client Boundaries (`COR-008`, `PLR-002`, `PLR-005`, `FR-037`)

EVRA UI splits Server Component-safe exports cleanly from interactive client modules (`EVRA-ADR-009` `PROPOSED`, `v1.2.0`) so Server Components never evaluate client hooks or `createContext` *(note: Next.js `14.x`/`15.x` App & Pages Router compatibility remains a **Targeted Candidate**, unverified until Phase 05–06 `apps/nextjs-demo` smoke tests pass per `EVRA-ADR-002`)*:
1. **Explicit Server-Safe Entry (`@evra-ui/tokens`, `@evra-ui/theme`, `@evra-ui/react/server`):** Pure token dictionaries, theme utilities (`createTheme`), and stateless `STYLED_ONLY` components (zero `"use client"`, verified via static AST lint prohibiting `useState`/`useContext`/`useEffect`/browser globals) execute cleanly inside Server Component modules.
2. **Client-Boundary Tier (`"use client"` preserved on compiled interactive bundles):** Web `ThemeProvider` (`React.createContext`), `@evra-ui/headless-web` hooks/primitives, and interactive `STYLED_WITH_BASIC_BEHAVIOR` / `HEADLESS_AND_STYLED` components preserve verbatim `"use client"` banners per entry via Rollup `preserveModules` + directive-preserving build rules (`EVRA-ADR-009` `PROPOSED`). The root barrel `@evra-ui/react` preserves client boundaries on interactive exports while `@evra-ui/react/server` provides explicit Server Component entry isolation.
3. **Pages Router & Vite/SPA React (`PLR-001`):** `"use client"` is ignored cleanly as a harmless string literal in Vite, Webpack SPA, and Next.js Pages Router SSR.

---

## 3. DOM Guarding & SSR Hydration Consistency (`PLR-004`, `PLR-006`)

* **Zero Module-Scope DOM Access (`PLR-004`):** Neither `@evra-ui/react` nor `@evra-ui/headless-web` may evaluate `window`, `document`, `matchMedia`, or `getComputedStyle` during module import or initial render function bodies. DOM queries occur exclusively inside `useEffect` / `useLayoutEffect` (guarded via `typeof document !== "undefined"` SSR checks) or browser event handlers.
* **Deterministic SSR IDs (`PLR-006`):** Form associations (`aria-labelledby`, `aria-describedby`, `aria-controls`, `for`) use React's built-in `useId()` (guaranteed under our React floor in [ADR-002](./adr/ADR-002-runtime-compatibility-floors-and-peer-dependencies.md)), eliminating client/server mismatch warnings.
* **No SSR Theme Flash & Pre-Hydration Init (`ADR-005` `PROPOSED`, `PLR-006`):** Static `light`/`dark` modes map directly to `:root` / `data-evra-theme` inline `--evra-*` custom properties in initial SSR HTML; OS-adaptive `mode="system"` pairs optional `<head>` pre-hydration `getThemeInitScript()` (`suppressHydrationWarning` on `<html>`) with post-mount React sync so neither visual flash nor hydration mismatch occurs ([15-THEME-ARCHITECTURE.md](./15-THEME-ARCHITECTURE.md)).

---

## 4. DOM Interaction, Focus, Portal & WAI-ARIA Adapters (`@evra-ui/headless-web`)

* **Semantic HTML First (`A11Y-001`):** Render native `<button>`, `<input>`, `<label>`, `<nav>`, `<dialog>` semantics before applying synthetic `role` fallbacks.
* **Keyboard & Pointer Isolation (`FR-011`, `FR-018`, `A11Y-003`):** Web adapters map WAI-ARIA APG keyboard sequences (`Tab`, `Shift+Tab`, `Enter`, `Space`, `Escape`, arrow navigation, `Home`/`End`), CSS `:focus-visible` vs. mouse pointer focus rings, and non-blocking `:hover` visual states cleanly without leaking browser events into `@evra-ui/core`.
* **Focus Scope & Overlay Dismissal (`FR-022`–`023`, `FR-035`, `A11Y-004`):** `FocusScope` handles initial autofocus, modal `Tab` trapping, and trigger focus restoration on close; `DismissableLayer` binds `Escape` keydown and pointer-down-outside listeners; `Portal` teleports overlay nodes into document body stacking contexts using `zIndex` tokens while propagating active `ThemeContext` `data-evra-theme` and delta `--evra-*` custom properties ([15-THEME-ARCHITECTURE.md](./15-THEME-ARCHITECTURE.md)).
* **Web Refs & Attributes (`FR-006`, `CBR-009`, `CBR-011`):** Primary DOM hosts forward `ref` cleanly and extend standard HTML attributes (`className`, `aria-*`, `data-*`) while reserving element polymorphism (`as`/`asChild`/`render` evaluated in [ADR-007](./adr/ADR-007-component-api-composition-events-and-polymorphism.md)) for components that semantically require tag substitution.

---

## 5. Browser Support & Styling Integration (`PLR-003`, `FR-031`)

* **Evergreen Browsers:** Targets modern evergreen desktop and mobile engines (Chromium, Firefox, WebKit/Safari) supporting ES2022, CSS Custom Properties, CSS `:focus-visible`, and `prefers-reduced-motion` without legacy IE/proprietary CSS hacks (`PLR-003`, `A11Y-010`).
* **Styling (`ADR-004` `ACCEPTED`):** Precompiled CSS Modules + `--evra-*` CSS custom properties inside `@layer evra` with zero runtime CSS-in-JS injection (`NFR-001`; CSS deduplication & imports verified downstream per `DVG-005`).
