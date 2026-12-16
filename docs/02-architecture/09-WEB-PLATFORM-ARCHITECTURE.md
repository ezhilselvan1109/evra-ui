# Web Platform Architecture

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-045` |
| **Title** | Web Platform Architecture |
| **Version** | `1.0.0` |
| **Status** | `IN_REVIEW` |
| **Owner** | Web Platform Architect |
| **Reviewer** | Maintainer (Pending Review) |
| **Created Date** | `2026-12-16` |
| **Updated Date** | `2026-12-16` |
| **Purpose** | Define EVRA UI's Web runtime architecture across React DOM, Next.js (SSR, App Router Server vs. Client boundaries), DOM interaction adapters, keyboard/focus management, WAI-ARIA wiring, CSS Modules + CSS Variables styling, and browser hydration safety. |
| **Scope** | `@evra-ui/headless-web`, `@evra-ui/react`, and web entry points of `@evra-ui/icons` (`Q-012`, `Q-014`, `DEC-P1-001`). |
| **Related Documents** | [04-ARCHITECTURE-BASELINE.md](../00-overview/04-ARCHITECTURE-BASELINE.md), [06-PACKAGE-ARCHITECTURE.md](./06-PACKAGE-ARCHITECTURE.md), [10-NATIVE-PLATFORM-ARCHITECTURE.md](./10-NATIVE-PLATFORM-ARCHITECTURE.md), [13-STYLING-ARCHITECTURE.md](./13-STYLING-ARCHITECTURE.md), [16-ACCESSIBILITY-ARCHITECTURE.md](./16-ACCESSIBILITY-ARCHITECTURE.md), [ADR-002](./adr/ADR-002-runtime-compatibility-floors-and-peer-dependencies.md), [ADR-004](./adr/ADR-004-web-styling-and-css-distribution.md) |
| **Related Requirements** | `FR-006`, `FR-011`, `FR-018`, `FR-022`–`FR-023`, `FR-031`, `FR-034`–`FR-037`, `CBR-009`, `CBR-011`, `TSR-007`–`TSR-008`, `NFR-001`, `NFR-016`, `NFR-019`, `PLR-001`–`PLR-007`, `A11Y-001`–`A11Y-011` |

---

## 1. Web Layer Separation & Responsibilities

```mermaid
flowchart TB
    APP["React / Next.js Web Consumer"] --> PUB["Public Subpath / Barrel Entry (@evra-ui/react)"]
    PUB -->|"Static / Server-Safe Tokens & Pure Components"| RSC["Server-Renderable Modules (Zero Hooks/Effects)"]
    PUB -->|"Interactive Components ('use client')"| CLI["Client Modules (Hooks, State, Refs, Listeners)"]
    CLI --> HW["@evra-ui/headless-web (DOM Focus, Keyboard, Pointer, Dismissal, Portal, ARIA)"]
    CLI --> CSS["CSS Modules (*.module.css) + CSS Vars (--evra-*)"]
    RSC --> CSS
    HW --> CORE["@evra-ui/core (Shared Contracts & State Models)"]
```

---

## 2. Next.js Compatibility & RSC Client Boundaries (`PLR-002`, `PLR-005`, `FR-037`)

EVRA UI does **not** mark every single module blindly as `'use client'` where pure static presentation or token exports can remain Server Component compatible:
1. **Server-Safe Tier (`@evra-ui/tokens`, `@evra-ui/theme`, non-hook static `STYLED_ONLY` components):** Pure token dictionaries, theme utilities (`createTheme`), and stateless presentation components without `useState`/`useContext`/`useEffect`/event handlers can import and render inside Next.js React Server Components (`RSC`) cleanly when they avoid context hooks (falling back to CSS custom properties `--evra-*`).
2. **Client-Boundary Tier (`'use client'` directives on interactive exports):** Web `ThemeProvider` (`React.createContext`), `@evra-ui/headless-web` hooks/primitives, and interactive (`STYLED_WITH_BASIC_BEHAVIOR` & `HEADLESS_AND_STYLED`) components include explicit `"use client"` directives in their compiled module prologues (`ADR-009`), allowing Next.js App Router consumers to import them directly from Server Components without wrapper boilerplate (`CON-007`, `ASM-006`).
3. **Pages Router & Vite/SPA React (`PLR-001`):** `"use client"` is ignored cleanly as a harmless string literal in Vite, Webpack SPA, and Next.js Pages Router SSR.

---

## 3. DOM Guarding & SSR Hydration Consistency (`PLR-004`, `PLR-006`)

* **Zero Module-Scope DOM Access (`PLR-004`):** Neither `@evra-ui/react` nor `@evra-ui/headless-web` may evaluate `window`, `document`, `matchMedia`, or `getComputedStyle` during module import or initial render function bodies. DOM queries occur exclusively inside `useEffect` / `useLayoutEffect` (guarded via `typeof document !== "undefined"` SSR checks) or browser event handlers.
* **Deterministic SSR IDs (`PLR-006`):** Form associations (`aria-labelledby`, `aria-describedby`, `aria-controls`, `for`) use React's built-in `useId()` (guaranteed under our React floor in [ADR-002](./adr/ADR-002-runtime-compatibility-floors-and-peer-dependencies.md)), eliminating client/server mismatch warnings.
* **No SSR Theme Flash:** Static default theme tokens map cleanly to CSS custom properties (`:root` or wrapper inline `--evra-*` custom properties serialized directly in initial SSR HTML) rather than delaying color resolution until `useEffect`.

---

## 4. DOM Interaction, Focus, Portal & WAI-ARIA Adapters (`@evra-ui/headless-web`)

* **Semantic HTML First (`A11Y-001`):** Render native `<button>`, `<input>`, `<label>`, `<nav>`, `<dialog>` semantics before applying synthetic `role` fallbacks.
* **Keyboard & Pointer Isolation (`FR-011`, `FR-018`, `A11Y-003`):** Web adapters map WAI-ARIA APG keyboard sequences (`Tab`, `Shift+Tab`, `Enter`, `Space`, `Escape`, arrow navigation, `Home`/`End`), CSS `:focus-visible` vs. mouse pointer focus rings, and non-blocking `:hover` visual states cleanly without leaking browser events into `@evra-ui/core`.
* **Focus Scope & Overlay Dismissal (`FR-022`–`023`, `FR-035`, `A11Y-004`):** `FocusScope` handles initial autofocus, modal `Tab` trapping, and trigger focus restoration on close; `DismissableLayer` binds `Escape` keydown and pointer-down-outside listeners; `Portal` teleports overlay nodes into document body stacking contexts using `zIndex` tokens.
* **Web Refs & Attributes (`FR-006`, `CBR-009`, `CBR-011`):** Primary DOM hosts forward `ref` cleanly and extend standard HTML attributes (`className`, `aria-*`, `data-*`) while reserving element polymorphism (`as`/`asChild`/`render` evaluated in [ADR-007](./adr/ADR-007-component-api-composition-events-and-polymorphism.md)) for components that semantically require tag substitution.

---

## 5. Browser Support & Styling Integration (`PLR-003`, `FR-031`)

* **Evergreen Browsers:** Targets modern evergreen desktop and mobile engines (Chromium, Firefox, WebKit/Safari) supporting ES2022, CSS Custom Properties, CSS `:focus-visible`, and `prefers-reduced-motion` without legacy IE/proprietary CSS hacks (`PLR-003`, `A11Y-010`).
* **Styling (`ADR-004`):** Precompiled CSS Modules + `--evra-*` CSS custom properties with zero runtime CSS-in-JS injection (`NFR-001`).
