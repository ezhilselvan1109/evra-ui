# EVRA-ADR-005 — Native Styling and Cross-Platform Theme Resolution Engine

| Field | Value |
|---|---|
| **ADR Identifier** | `EVRA-ADR-005` |
| **Title** | Static Root SSR Helper, Consumer Pre-Hydration Script, Closed-Allowlist Subtree Fallback & Strict Array Native `themeCacheKey` Engine |
| **Status** | `ACCEPTED` *(Formal Maintainer Acceptance — `Ezhil`, `2026-12-17`, Phase 02.8; Downstream SSR, Serializer, AX & Performance Gates Retained)* |
| **Date** | `2026-12-17` |
| **Version** | `1.5.0` *(Phase 02.5.6 Revision — Resolves `P255-FND-002`, `P255-FND-003`, `P255-FND-007`)* |

---

## 1. Context
During Phase 02.3 (`Ezhil`, `2026-12-16`), the Maintainer issued **`REVISE`** on `EVRA-ADR-005` covering subtree rendering, SSR/pre-hydration theme initialization, and Native structural cache correctness. Phase 02.5.5 independent maintainer review (`REQUIRES_CORRECTIONS`) identified three defects in `v1.4.0`: **`P255-FND-002` (`HIGH`)** — direct contradiction between `ADR-005` `L48` (sparse array holes throw `TypeError`) and `EVRA-DOC-092` `L73` (sparse slots emit `"undefined"`), plus ambiguity on dense `[1, undefined, 2]` arrays; **`P255-FND-003` (`HIGH`)** — Stage 1 claimed static `mode="light" | "dark"` emitted SSR `data-evra-theme` and delta CSS vars onto `<html>` while Priority 1 ran only inside `'use client'` `<body>` effects, and Stage 2 lacked explicit React `<script dangerouslySetInnerHTML>` / Next.js `<Script>` syntax and no-JS CSS fallback rules; and **`P255-FND-007` (`MEDIUM`)** — closed allowlist vs. partial blacklist ambiguity across `ADR-005`, `15-`, and `56-` for the inert `display: contents` fallback.

## 2. Problem Statement
How should Web (`@evra-ui/react`) provide deterministic server-rendered `<html>` attributes for static `"light"`/`"dark"` modes, safe consumer-owned `<head>` pre-hydration initialization and deterministic no-JS fallback for `"system"` mode, and a strict closed-allowlist `display: contents` fallback without DOM/accessibility leaks — and how should Native (`@evra-ui/theme`/`@evra-ui/native`) enforce a single unambiguous 14-case bijective serializer?

## 3. Decision Drivers
* Enforce zero `dangerouslySetInnerHTML` inside `@evra-ui/*` components (`NFR-013`).
* Eliminate React hydration attribute clobbering on `<html>` during `mode="system"` initialization (`P253-FND-002`, `PLR-006`) without falsely claiming `VERIFIED` zero-FOUC / zero-mismatch before browser smoke runs (`SMK-07`/`08`).
* Protect both TypeScript and plain JavaScript consumers (`PLR-015`) against `display: contents` semantic/layout box bugs (`P253-FND-007`).
* Guarantee mathematically exact bijective structural serialization (`14` required edge cases) and collision-free component cache tuples (`P253-FND-008`, `NFR-002` `TARGET_PENDING`).

## 4. Considered Options
* **Option A / Option B:** JS style object Context on Web (`NFR-001` violation) or CSS parser on Native (`CON-006` violation) — rejected.
* **Option C — Server Root Props Helper + Consumer-Owned Init Script + Closed-Allowlist Subtree Fallback + Strict 6-Case Array Native Serializer (`PROPOSED` `v1.5.0` Revision):**
  1. **Web Subtree, Root Precedence & Closed Prop Allowlist (`P255-FND-003`, `P255-FND-007`):**
     * *Static Root SSR Helper (`getRootThemeProps(mode, theme?)` — Server-Safe Entry):* Exported from `@evra-ui/react/server` (zero client hooks, zero React Context, SSR/RSC safe). Accepts `mode: "light" | "dark"` (static mode known at server render time; rejects `"system"` or unknown mode with synchronous `Error` to prevent SSR attribute conflicts!) and optional `theme?: ThemeSchema`. Returns `{ "data-evra-theme": mode, style: deltaCssVars }` for consumer spread onto server-owned `<html {...getRootThemeProps("dark", customTheme)}>` inside `app/layout.tsx` (App Router) or `pages/_document.tsx` `<Html>` (Pages Router). Paired with `<ThemeProvider target="document" mode="dark">` inside `<body>`, client hydration matches SSR `<html>` without ancestor DOM mutation hacks.
     * *Priority 1 — Document Root (`target="document"`):* Applies client-side updates (`mode` toggles, `"system"` `useSyncExternalStore` sync) imperatively onto `document.documentElement` (`0` wrapper nodes). In `"system"` mode, SSR omits `data-evra-theme` from `<html>` JSX props (preserving `<html suppressHydrationWarning>`) so Stage 2 pre-paint scripts are never overwritten during hydration.
     * *Priority 2 — Subtree Host Props (`getThemeProps()`):* Returns `{ "data-evra-theme": resolved.mode, style: deltaCssVars }` for consumer spread onto semantic container elements (`<section {...getThemeProps()}>`, `'use client'` subtree scope — NOT for static SSR `<html mode="system">`!).
     * *Constrained Fallback — Closed-Allowlist Inert `display: contents` Wrapper (`P255-FND-007`):* When nested subtrees omit `getThemeProps()`, renders `<div data-evra-theme={resolved.mode} style={{ ...deltaCssVars, display: "contents" }}>`. Both `ThemeProviderProps` TypeScript types **AND runtime rendering** enforce a **strict closed prop allowlist** permitting ONLY `{ children, theme, mode, target, defaultMode }`! **Every other prop** — including `role`, `aria-*`, `tabIndex`, `id`, `style`, `className`, `ref`, `hidden`, `inert`, `data-*`, all DOM event handlers (`onClick`, `onFocus`, `onKeyDown`), and any unknown DOM attributes — is **excluded from the rendered `<div>`** in both dev and production (production strips silently; `NODE_ENV !== "production"` emits an explicit warning listing disallowed prop names). Native (`@evra-ui/native`) does NOT use or expose this Web DOM fallback. PlayWright multi-engine AX-tree parity checks remain `TEST_PENDING` (`DVG-008`).
  2. **7-Layer SSR, Pre-Hydration Script Integration & No-JS Fallback (`P255-FND-003`):**

| Layer / Lifecycle Stage | Exact Owner & Permitted Mutation | Exact Invariant (`mode="system"` vs. Static / Nested / No-JS) |
|---|---|---|
| **1. Server-Rendered HTML** | App/Pages Router renders `<link>`/`import "@evra-ui/react/styles.css"` + `<html lang="...">`. Static modes spread `<html {...getRootThemeProps(mode, theme?)}>`; system mode uses `<html suppressHydrationWarning>` with **no** `data-evra-theme` prop. | Static `"light"`/`"dark"` emits deterministic `data-evra-theme` + delta `--evra-*` at SSR time (`0` effect dependency). `"system"` leaves `data-evra-theme` unassigned in SSR HTML so Stage 2 pre-paint state is never clobbered. |
| **2. Pre-Hydration Init Script** | `@evra-ui/react` (or `@evra-ui/react/server`) exports pure `getThemeInitScript({ storageKey?, defaultMode?, attribute? })` returning **raw JS code as a string only** — EVRA components NEVER call `dangerouslySetInnerHTML`. Consumer `<head>` (or Next.js App Router `<Script id="evra-theme-init" strategy="beforeInteractive" nonce={nonce} ...>`) injects the returned string cleanly with consumer `nonce` via `<script nonce={nonce} dangerouslySetInnerHTML={{ __html: getThemeInitScript(...) }} />` *(plain JSX `{str}` text HTML-escapes quotes `"`/`'` -> `&quot;` and fails CSP/execution)*. | Validates `defaultMode` against allowlist `("light" \| "dark")`; serializes `storageKey`/`attribute` strictly via `JSON.stringify` (`0` template interpolation); wraps `window.localStorage.getItem(key)` inside `try/catch`; probes `window.matchMedia?.("(prefers-color-scheme: dark)")`; sets DOM `data-evra-theme` ONLY (`0` storage mutations). On storage `SecurityError` or runtime failure, inner `try/catch` leaves fallback safely at CSS/HTML default without crashing rendering. |
| **3. Initial React Hydration** | Client `hydrateRoot` evaluates `'use client'` `<ThemeProvider>`. | `0` render-time `window`/`document`/`matchMedia` reads (`PLR-004`). Initializes Context `resolvedMode` to `defaultMode` matching SSR expectation without mutating `<html>` attributes in JSX, leaving Stage 2 DOM attribute intact. |
| **4. Post-Hydration Sync** | Client `useSyncExternalStore` / `useEffect` in Web `ThemeProvider`. | Post-mount sync reconciles `resolvedMode` Context with `document.documentElement.dataset.evraTheme` + live `matchMedia` listener. *(Zero FOUC for CSS-driven elements and zero `#418`/`#425` hydration warnings remain strictly **`TEST_PENDING`** until `SMK-07`/`08` pass.)* |
| **5. No-JS & Script Failure Fallback** | Static CSS layer (`tokens.css` + optional `system-preference.css` media rule). | **Static mode:** Stage 1 server `getRootThemeProps("light" \| "dark")` keeps full visual tokens with `0` JS! **`mode="system"` + JS disabled / init failure / blocked storage:** renders deterministic `defaultLightTheme` baseline via static `:root` variables in `tokens.css` (plus opt-in `@media (prefers-color-scheme: dark)` CSS layer if imported), rather than blank or broken UI. |
| **6. Post-Hydration Runtime & Nested Providers** | Interactive `setMode()` + nested `<ThemeProvider>`. | `setMode()` mutates DOM/Context (app owns `localStorage`/cookie writes per `EVRA-DOC-009`). Child omitting `mode` inherits ancestor Context; explicit child `mode="system"` tracks OS independently post-mount; closed allowlist fallback guards subtrees lacking `getThemeProps()`. |
| **7. Overlay `Portal` Mounts** | `Portal` primitive in `@evra-ui/headless-web` / `@evra-ui/react`. | Mirrors nearest ancestor `ThemeContext` `data-evra-theme` + delta `--evra-*` inline custom properties directly onto `document.body` Portal containers. |

  3. **Native Bijective Canonical Serialization (`14`-Case Spec + `6`-Case Array Rule — `P255-FND-002`):**
     * **Exact Canonical `serializeThemeKey()` Grammar (`@evra-ui/theme` -> `themeCacheKey`):**
       - *1. Object Key Ordering & Nested Records:* Own enumerable string keys sorted lexicographically by UTF-16 code units (`sort()`, never `localeCompare`); serialized recursively (`"o:{k:v,...}"`).
       - *2. Object Properties with `undefined`:* Omitted deterministically (`{ a: 1, b: undefined }` == `{ a: 1 }`), keeping array and object rules distinct.
       - *3–8. Complete `6`-Case Array Contract (`P255-FND-002` — Resolves ADR-005 vs. DOC-092):*
         1. *Dense ordinary supported values:* Serialized strictly in element order (`"[el0,el1,...]"`, `[a,b] != [b,a]`).
         2. *Dense array containing explicit `undefined` (`[1, undefined, 2]`):* Throws synchronous **`TypeError`** identifying index path (strict JSON-domain bijectivity — avoids ambiguous coercion vs. object omission).
         3. *Sparse array containing holes (`[1, , 2]` via `!(i in arr)` index-presence check):* Throws synchronous **`TypeError`** immediately! *(Aligns `ADR-005` & `EVRA-DOC-092`; prior `v1.4.0` `"explicit undefined inside sparse arrays"` text in `DOC-092` retracted cleanly.)*
         4. *Array with unsupported values (`function`/`symbol`/`bigint`/`NaN`/`Infinity`/class instance):* Throws synchronous **`TypeError`**.
         5. *Nested arrays:* Checked and serialized recursively preserving nesting boundaries (`[[1],2] != [1,[2]]`).
         6. *Cyclic arrays/objects:* Detected via active traversal ancestor `Set`; throws synchronous **`TypeError`** cleanly (`0` stack overflow).
       - *9. Finite Numbers & `-0` vs `0`:* `Object.is(n, -0) ? "0" : n.toString()` (`-0` and `0` map to `"0"`).
       - *10. `NaN`, `Infinity`, `-Infinity`:* Throw synchronous **`TypeError`**.
       - *11–13. Strings, Booleans, `null`:* Strings framed via **`JSON.stringify(str)`**; booleans `"true"`/`"false"`; `null` `"null"` (distinct from `"\"null\""`).
       - *14. Functions, `Symbol`, `BigInt`, Non-Plain Prototypes (`Date`/`Map`/`Set`/`RegExp`/class):* Throw synchronous **`TypeError`**.
     * **Hash-Free Equality & Tuple Cache Key (`NFR-002` `TARGET_PENDING`):** Primary lookup keys directly off canonical `themeCacheKey` (`Map` string comparison); **any** future fixed-width hash shortcut MUST verify retained canonical string equality. Component LRU caches (cap `16`, pinned non-evicting `defaultLightTheme`/`defaultDarkTheme`) key on **`JSON.stringify([themeCacheKey, variant, size, Boolean(disabled), Boolean(pressed)])`** (extended with additional active variant/state tokens like `selected`/`color` whenever a sheet branches on them; dev `Object.freeze`). Note: serializer implementation has **not** yet been written or executed (`TEST_PENDING`).

## 5. Accepted Decision *(Maintainer Approved — `Ezhil`, `2026-12-17`)*
**Accepted Decision: Option C — Adopt `getRootThemeProps()` server-safe helper for static SSR `<html>` emission (`P257-FND-002` ergonomics aligned across `./server` & root in Phases 04–05), consumer-owned `<head>` `getThemeInitScript` (`JSON.stringify`, storage `try-catch`, CSP `nonce`, explicit `dangerouslySetInnerHTML`/`<Script>` guidance) + deterministic no-JS CSS fallback, strict closed-allowlist `{ children, theme, mode, target, defaultMode }` on inert `display: contents` fallback (`NODE_ENV` warn + unconditional runtime strip), and Native 14-case canonical serializer rejecting both sparse holes (`!(i in arr)`) and dense `undefined` elements with `TypeError` + JSON tuple LRU cache (`NFR-002` `TARGET_PENDING`).**

## 6. Rationale
Exposing `getRootThemeProps()` from `@evra-ui/react/server` gives explicit `"light"`/`"dark"` modes deterministic SSR `<html>` styling without impossible client-to-ancestor mutation; explaining `<script dangerouslySetInnerHTML>` + no-JS CSS fallbacks prevents broken consumer integrations; enforcing a closed prop allowlist closes `style`/`inert`/`ref`/event leaks in plain JS; and treating both sparse holes and dense array `undefined` consistently with `TypeError` eliminates `v1.4.0` ambiguity.

## 7. Advantages
* Eliminates `P255-FND-003` explicit static `mode="dark"` SSR mismatch cleanly while keeping EVRA free of internal `dangerouslySetInnerHTML` (`NFR-013`).
* Enforces `P255-FND-007` closed prop allowlist across dev and production for both TS and plain JS (`PLR-015`).
* Eliminates `P255-FND-002` array ambiguity across all 6 array cases without hash-collision assumptions.

## 8. Disadvantages
* Nested `mode="system"` subtrees inside `<body>` (when not using server cookies) sync post-mount — accepted behavioral trade-off documented explicitly.
* All browser FOUC/hydration/AX-tree claims and Native `NFR-002` style-ID budgets remain **`TEST_PENDING` / `TARGET_PENDING`** until Phases 05–06 execute.

## 9. Consequences
* `@evra-ui/theme` owns exact 14-case canonical `serializeThemeKey()` -> `themeCacheKey` and validation throws.
* `@evra-ui/react` implements Stage 1–7 contracts (`target="document"` imperative root sync, `getThemeProps()` subtree spread, inert JS+TS guarded fallback, safe `getThemeInitScript()`, `useSyncExternalStore`, Portal mirroring).
* `@evra-ui/native` implements pinned defaults + bounded custom LRU keyed via canonical JSON tuples (`DVG-007`).

## 10. Alternatives Rejected
* **Option A/B:** Runtime CSS-in-JS / Native CSS parser — rejected.
* **Prior `v1.3.0` / `v1.4.0`:** Client-only ancestor `<html>` SSR assumption for static modes (`P255-FND-003`), partial prop blacklist omitting `style`/`inert`/`ref` (`P255-FND-007`), and conflicting/ambiguous sparse vs. dense array `undefined` handling (`P255-FND-002`) — rejected.

## 11. Related Requirements
* **Directly Addressed:** `FR-028`, `FR-029`, `FR-030`, `TSR-003`–`TSR-006`, `TSR-009`.
* **Supporting:** `FR-031`, `FR-032`, `NFR-002` (`TARGET_PENDING`), `NFR-004`, `NFR-006`, `NFR-013`, `PLR-004`, `PLR-006`, `PLR-008`, `PLR-015`, `A11Y-001`, `DXR-014`.
* **Related:** `FR-041` (`PROPOSED`), `TSR-016` (`PROPOSED`).

## 12. Related Open Questions
* `Q-015` *(Design `ACCEPTED` in `ADR-005` `v1.5.0` on `2026-12-17`; Phase 05–06 SSR, AX, serializer & Native `NFR-002` profiling gates remain pending.)*

## 13. Related Architecture Documents
* [09-WEB-PLATFORM-ARCHITECTURE.md](../09-WEB-PLATFORM-ARCHITECTURE.md) (`EVRA-DOC-045`)
* [10-NATIVE-PLATFORM-ARCHITECTURE.md](../10-NATIVE-PLATFORM-ARCHITECTURE.md) (`EVRA-DOC-046`)
* [13-STYLING-ARCHITECTURE.md](../13-STYLING-ARCHITECTURE.md) (`EVRA-DOC-049`)
* [15-THEME-ARCHITECTURE.md](../15-THEME-ARCHITECTURE.md) (`EVRA-DOC-051`)
* [22-ARCHITECTURE-SECURITY-AND-RISK-REVIEW.md](../22-ARCHITECTURE-SECURITY-AND-RISK-REVIEW.md) (`EVRA-DOC-058`)

## 14. Validation Criteria
* Pure Node tests (`TEST_PENDING`) verify all 14 canonical serialization cases (`-0`->`0`, key sort, object `undefined` omission, array order, dense array `undefined` -> `TypeError`, sparse array hole `!(i in arr)` -> `TypeError`, cycle/`NaN`/`Infinity`/func/`Symbol`/`BigInt`/class-instance `TypeError`, tuple key, LRU eviction preserving pinned defaults).
* Playwright (`Chromium`/`Firefox`/`WebKit`) SSR checks (`SMK-07`, `SMK-08`, `DVG-008`, `TEST_PENDING`) verify `getRootThemeProps()` static SSR `<html>`, `getThemeInitScript` consumer `<script nonce>` integration, non-overwrite of pre-hydrated `<html data-evra-theme>`, no-JS fallback parity, closed-allowlist runtime stripping on fallback `<div>`, AX-tree parity, and Portal inheritance.
* Native RN profiling (`DVG-007`, `TARGET_PENDING`) measures LRU performance & `StyleSheetRegistry` style-ID allocation.

## 15. Review History
* `2026-12-16` — `1.0.0` (`PROPOSED`): Initial Phase 02 theme resolution ADR.
* `2026-12-16` — `1.1.0` (`PROPOSED`): Refined for `FND-003` & `FND-005`.
* `2026-12-16` — `1.2.0` (`PROPOSED`): Phase 02.4 revision (`REVISE` by `Ezhil`).
* `2026-12-16` — `1.3.0` (`PROPOSED`): Phase 02.5.2 revision (`P251-COR-003`–`005`).
* `2026-12-16` — `1.4.0` (`PROPOSED`): Phase 02.5.4 Revision (`P253-FND-002`, `007`, `008`): Formalized 7-layer Web theme initialization ownership table, JS fallback guard, and canonical `themeCacheKey` + tuple key.
* `2026-12-17` — `1.5.0` (`PROPOSED`): Phase 02.5.6 Revision (`P255-FND-002`, `003`, `007`): Added server-safe `getRootThemeProps()`, consumer `<script dangerouslySetInnerHTML>` / Next `<Script>` insertion + no-JS CSS fallback, closed allowlist `{ children, theme, mode, target, defaultMode }`, and unified sparse/dense array `TypeError`.
* `2026-12-17` — `1.5.0` (`ACCEPTED`): Explicitly **`ACCEPTED`** by Maintainer (`Ezhil`, Phase 02.8 ruling following Phase 02.5.7 review [EVRA-DOC-107](../phase-02-5-7/71-PHASE-02-5-7-ADR-005-MAINTAINER-REVIEW.md)); `0` blocking findings, `P257-FND-002` (`LOW`) + serializer, SSR/hydration, AX & `NFR-002` `TARGET_PENDING` gates retained.

## 16. Supersession Information
* Internally revises `v1.4.0` SSR root ownership, fallback prop allowlist, and sparse/dense array serialization rules. Status: **`ACCEPTED`** (`2026-12-17` — `Ezhil`).
