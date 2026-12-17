# EVRA-ADR-005 — Native Styling and Cross-Platform Theme Resolution Engine

| Field | Value |
|---|---|
| **ADR Identifier** | `EVRA-ADR-005` |
| **Title** | Explicit 7-Layer Web Initialization Ownership, JS-Guarded Inert Subtree Fallback & Verifiable Native `themeCacheKey` Serialization |
| **Status** | `PROPOSED` *(Revision Requested in Phase 02.3 — Updated v1.4.0 in Phase 02.5.4 awaiting re-review)* |
| **Date** | `2026-12-16` |
| **Version** | `1.4.0` *(Phase 02.5.4 Revision — Resolves `P253-FND-002`, `P253-FND-007`, `P253-FND-008`)* |

---

## 1. Context
During Phase 02.3 (`Ezhil`, `2026-12-16`), the Maintainer issued **`REVISE`** on `EVRA-ADR-005` covering subtree rendering, SSR/pre-hydration theme initialization, and Native structural cache correctness. Phase 02.5.3 independent review surfaced three remaining gaps: **`P253-FND-002` (`HIGH`)** — emitting SSR `data-evra-theme={defaultMode}` in React JSX props on `<html>` risks client hydration overwriting `getThemeInitScript()` pre-paint mutations before `useEffect` recovers, and layer ownership across SSR HTML, init script, hydration, `useSyncExternalStore`, nested `ThemeProvider` vs. explicit `mode="system"`, storage failure, and Portals needed an explicit table; **`P253-FND-007` (`MEDIUM`)** — TypeScript-only prop bans on `display: contents` fallback divs leave plain JS consumers unprotected; and **`P253-FND-008` (`MEDIUM`)** — component cache keys used `|` delimiter concatenation instead of canonical tuple serialization and needed explicit hash/equality rules if hashing is ever used.

## 2. Problem Statement
How should Web (`@evra-ui/react`) assign exact DOM vs. React Context attribute ownership across SSR, pre-hydration script execution, hydration, post-mount sync, nested providers, and Portals without DOM attribute overwriting, `dangerouslySetInnerHTML` inside library components, or JS-consumer wrapper leaks — and how should Native (`@evra-ui/theme`/`@evra-ui/native`) enforce deterministic structural `themeCacheKey` and tuple cache keys?

## 3. Decision Drivers
* Enforce zero `dangerouslySetInnerHTML` inside `@evra-ui/*` components (`NFR-013`).
* Eliminate React hydration attribute clobbering on `<html>` during `mode="system"` initialization (`P253-FND-002`, `PLR-006`) without falsely claiming `VERIFIED` zero-FOUC / zero-mismatch before browser smoke runs (`SMK-07`/`08`).
* Protect both TypeScript and plain JavaScript consumers (`PLR-015`) against `display: contents` semantic/layout box bugs (`P253-FND-007`).
* Guarantee mathematically exact bijective structural serialization (`14` required edge cases) and collision-free component cache tuples (`P253-FND-008`, `NFR-002` `TARGET_PENDING`).

## 4. Considered Options
* **Option A / Option B:** JS style object Context on Web (`NFR-001` violation) or CSS parser on Native (`CON-006` violation) — rejected.
* **Option C — Explicit 7-Layer Web Initialization Ownership + Runtime-Guarded Fallback + Bijective Native Cache (`PROPOSED` v1.4.0 Revision):**
  1. **Web Subtree & Root Rendering Precedence + Plain-JS Fallback Safety (`P253-FND-007`):**
     * *Priority 1 — Document Root (`target="document"`):* Applies theme attributes/delta `--evra-*` vars onto `document.documentElement` (`<html>`) imperatively in effects (paired with `<head>` init script for SSR `mode="system"` — **never** renders JSX `data-evra-theme` props onto `<html>` during `"system"` hydration, `0` wrapper nodes).
     * *Priority 2 — Subtree Host Props (`getThemeProps()`):* Preferred subtree mechanism returning `{ "data-evra-theme": resolved.mode, style: deltaCssVars }` for consumer spread onto real layout containers (`<section {...getThemeProps()}>`), preserving CSS box generation and landmark semantics with `0` extra wrappers and zero `asChild` reliance (`CBR-011` `PROPOSED`). *(Note: `getThemeProps()` MUST NOT be spread onto SSR `<html>` alongside `mode="system"`, because SSR static `defaultMode` props would conflict with pre-hydrated OS attributes during React commit!)*
     * *Constrained Fallback — Strictly Inert `display: contents` Wrapper:* When nested subtrees omit `getThemeProps()`, renders `<div data-evra-theme={resolved.mode} style={{ ...deltaCssVars, display: "contents" }}>`. Both TypeScript (`ThemeProviderProps`) AND **runtime code (`P253-FND-007`)** enforce inertness: the fallback `<div>` explicitly **forbids** forwarding consumer `...rest` props (`role`, `aria-*`, `tabIndex`, `id`, `onClick`, `className`) onto the DOM element and logs a `NODE_ENV !== "production"` warning if passed. Playwright cross-browser (`Chromium`/`Firefox`/`WebKit`) accessibility-tree parity testing is mandated (`DVG-008`, `TEST_PENDING`).
  2. **7-Layer SSR & Pre-Hydration Theme Initialization Ownership Contract (`P253-FND-002`):**

| Layer / Lifecycle Stage | Exact Owner & Permitted Mutation | Exact Invariant (`mode="system"` vs. Explicit / Nested) |
|---|---|---|
| **1. Server-Rendered HTML** | Next.js App Router (`app/layout.tsx`) or Pages Router (`pages/_document.tsx`) renders static default CSS (`tokens.css`) + `<html lang="..." suppressHydrationWarning>`. | For explicit `mode="light" \| "dark"`, SSR HTML renders `data-evra-theme` + delta `--evra-*` deterministically. For `mode="system"`, SSR HTML **does NOT hardcode conflicting `data-evra-theme` JSX attributes on `<html>`** unless matching app-known cookie state. |
| **2. Pre-Hydration Init Script** | Consumer `<head>` renders **one consumer-owned** `<script nonce={nonce}>` containing `getThemeInitScript({ storageKey?, defaultMode?, attribute? })` (`beforeInteractive`). EVRA components NEVER call `dangerouslySetInnerHTML`. | Validates `defaultMode` against allowlist `("light" \| "dark")`; validates & embeds `storageKey` strictly via `JSON.stringify` (`0` raw interpolation); reads `try { window.localStorage.getItem(key) } catch {}` + `window.matchMedia?.("(prefers-color-scheme: dark)")`; falls back safely to `defaultMode` if storage/APIs throw or are unavailable (private browsing/SSR); sets **DOM attribute (`data-evra-theme`) ONLY** (never mutates/writes persistence storage). |
| **3. Initial React Hydration** | Client `hydrateRoot` renders `ThemeProvider`. | `ThemeProvider` reads `0` browser globals during render (`PLR-004`), initializing React Context `resolvedMode` deterministically to `defaultMode` matching SSR HTML — AND does **not** render `data-evra-theme` JSX prop onto `<html>`, ensuring React commit **never overwrites** Stage 2's pre-painted `data-evra-theme` on `<html>`! |
| **4. Post-Hydration Sync** | Client `useSyncExternalStore` / `useEffect` inside Web `ThemeProvider`. | Immediately post-mount, subscribes to `matchMedia` change events and reconciles `resolvedMode` Context state with the actual DOM/OS value (`document.documentElement.dataset.evraTheme` + media query), dispatching updates if JS components observe `useTheme()`. *(Intended zero FOUC for CSS-var/selector-driven styles and zero `#418`/`#425` hydration errors remain **`TEST_PENDING`** until Playwright `SMK-07`/`08` execute.)* |
| **5. Post-Hydration Switches** | Application UI calling `setMode()` / `theme` prop update. | Updates React Context, mutates DOM `data-evra-theme`/delta `--evra-*` vars; storage persistence (`localStorage`/cookie) remains strictly **application-owned** (`EVRA-DOC-009`). |
| **6. Nested `ThemeProvider`** | Scoped subtree `<ThemeProvider>` inside `<body>`. | **Omitting `mode`** inherits nearest parent `ThemeContext` cleanly. **Explicit child `mode="system"`** tracks OS `prefers-color-scheme` independently of an explicit dark/light parent (`getThemeInitScript` governs `<html>` root only; therefore nested `mode="system"` subtrees below `<html>` initialize to `defaultMode` on SSR and reconcile post-mount — explicitly documented as intended behavior, `TEST_PENDING`). |
| **7. Overlay `Portal` Mounts** | `Portal` primitive in `@evra-ui/headless-web` / `@evra-ui/react`. | Reads nearest ancestor `ThemeContext` and mirrors `data-evra-theme` + active delta `--evra-*` inline custom properties directly onto its body-mounted Portal root. |

  3. **Native Bijective Canonical Serialization & Two-Level `StyleSheet` Cache (`P253-FND-008`):**
     * **Exact `14`-Case Canonical Structural Serialization Grammar (`serializeThemeKey()` in `@evra-ui/theme` -> `themeCacheKey`):**
       - *Object Key Ordering:* Own enumerable string keys sorted lexicographically by UTF-16 code-unit comparison (`sort()`, never `localeCompare`). Nested objects serialized recursively.
       - *`undefined` Property Values:* Object entries with value `undefined` omitted deterministically (`{ a: 1, b: undefined }` == `{ a: 1 }`).
       - *Arrays & Array Ordering:* Serialized as ordered JSON arrays `[el0,el1,...]` preserving sequence (`[a,b]` != `[b,a]`); sparse arrays / holes throw `TypeError`.
       - *Number Encoding & `-0` vs `0`:* Finite JS numbers converted via standard `Number.prototype.toString()`, normalizing **`Object.is(n, -0) ? "0" : ...`** (`-0` and `0` produce `"0"`).
       - *`NaN` & `Infinity` / `-Infinity`:* Not finite JSON scalars — throw synchronous `TypeError` inside `createTheme()`.
       - *Strings, Booleans, `null`:* Strings encoded via **`JSON.stringify(str)`** (preserving exact quoting & escaping); booleans encoded as `"true"` / `"false"`; `null` encoded strictly as `"null"` (distinct from `"\"null\""`).
       - *Unsupported Values (`Function`, `Symbol`, `BigInt`, Class Instances / `Map` / `Set`, Circular References):* Audited via visited-object `Set` during traversal; **MUST throw synchronous `TypeError`** cleanly on cycle or non-plain object/function/symbol/bigint input (`0` silent cache corruption).
     * **Hash-Free Equality / Optional Index Guarantee:** `themeCacheKey` uses the canonical serialized string directly inside JS `Map` (`O(1)` engine string interning/comparison); **if** a fixed-width hash optimization is ever layered ahead of lookup later, lookup MUST retain and verify equality against the stored canonical serialized string (`0` bare fixed-width hash collision assumptions).
     * **Two-Level Cache & Tuple Framing (`P253-FND-008`):** Static rules compile once at module load (`StyleSheet.create`). Theme sheets use (a) a **pinned non-evicting base `Map`** (`defaultLightTheme` and `defaultDarkTheme`), plus (b) a **bounded per-component LRU `Map<string, StyleSheetStyles>`** (default cap `16`) keyed unambiguously via **`JSON.stringify([themeCacheKey, variant, size, Boolean(disabled), Boolean(pressed)])`** (eliminating `|` delimiter assumptions when `FR-041` custom variant names are used; dev `Object.freeze`). Phase 06 profiling (`DVG-007`) monitors both LRU hit rate and cumulative React Native `StyleSheetRegistry` style-ID allocation (`NFR-002` `TARGET_PENDING` per `DEC-P1-002`).

## 5. Proposed Decision *(Revised Proposal v1.4.0 — Awaiting Maintainer Re-Review)*
**Proposed Recommendation: Option C — Adopt the 7-Layer Web Theme Ownership Contract (no SSR `<html>` `data-evra-theme` JSX overwrite, CSP `nonce`, `JSON.stringify` storage-key safety, app-owned persistence, post-mount `useSyncExternalStore`, `display: contents` runtime/JS guard), and Native Canonical JSON Serialization + Tuple Cache Key (`JSON.stringify([...])`) + Pinned Defaults + Bounded Custom LRU (`NFR-002` `TARGET_PENDING`).**

## 6. Rationale
Separating Stage 2 `<head>` pre-paint attribute ownership from Stage 3 React virtual-DOM props eliminates post-hydration attribute flicker while preventing unverified FOUC claims; stripping non-spread props at runtime closes plain-JS `display: contents` gaps; and canonical JSON structural + tuple encoding eliminates every delimiter, `-0`, array, symbol, or hash-collision edge case.

## 7. Advantages
* Eliminates `P253-FND-002` hydration attribute clobbering cleanly with zero EVRA `dangerouslySetInnerHTML` (`NFR-013`).
* Protects both TypeScript and plain JavaScript consumers (`P253-FND-007`) cleanly from box-less `display: contents` footguns.
* Exhaustive 14-case canonical serialization + `JSON.stringify([...])` tuple keys eliminate delimiter/hash collisions (`P253-FND-008`).

## 8. Disadvantages
* Nested `mode="system"` subtrees inside `<body>` (when not using server cookies) sync post-mount — accepted behavioral trade-off documented explicitly.
* All browser FOUC/hydration/AX-tree claims and Native `NFR-002` style-ID budgets remain **`TEST_PENDING` / `TARGET_PENDING`** until Phases 05–06 execute.

## 9. Consequences
* `@evra-ui/theme` owns exact 14-case canonical `serializeThemeKey()` -> `themeCacheKey` and validation throws.
* `@evra-ui/react` implements Stage 1–7 contracts (`target="document"` imperative root sync, `getThemeProps()` subtree spread, inert JS+TS guarded fallback, safe `getThemeInitScript()`, `useSyncExternalStore`, Portal mirroring).
* `@evra-ui/native` implements pinned defaults + bounded custom LRU keyed via canonical JSON tuples (`DVG-007`).

## 10. Alternatives Rejected
* **Option A/B:** Runtime CSS-in-JS / Native CSS parser — rejected.
* **Prior `v1.3.0`:** Spreading `data-evra-theme` JSX prop onto `<html>` in `"system"` mode (`P253-FND-002`), TS-only fallback guard (`P253-FND-007`), `|` key concat (`P253-FND-008`) — rejected.

## 11. Related Requirements
* **Directly Addressed:** `FR-028`, `FR-029`, `FR-030`, `TSR-003`–`TSR-006`, `TSR-009`.
* **Supporting:** `FR-031`, `FR-032`, `NFR-002` (`TARGET_PENDING`), `NFR-004`, `NFR-006`, `NFR-013`, `PLR-004`, `PLR-006`, `PLR-008`, `PLR-015`, `A11Y-001`, `DXR-014`.
* **Related:** `FR-041` (`PROPOSED`), `TSR-016` (`PROPOSED`).

## 12. Related Open Questions
* `Q-015` *(Remains `OPEN` pending Maintainer acceptance of `ADR-005` `v1.4.0` and Phase 05–06 verification.)*

## 13. Related Architecture Documents
* [09-WEB-PLATFORM-ARCHITECTURE.md](../09-WEB-PLATFORM-ARCHITECTURE.md) (`EVRA-DOC-045`)
* [10-NATIVE-PLATFORM-ARCHITECTURE.md](../10-NATIVE-PLATFORM-ARCHITECTURE.md) (`EVRA-DOC-046`)
* [13-STYLING-ARCHITECTURE.md](../13-STYLING-ARCHITECTURE.md) (`EVRA-DOC-049`)
* [15-THEME-ARCHITECTURE.md](../15-THEME-ARCHITECTURE.md) (`EVRA-DOC-051`)
* [22-ARCHITECTURE-SECURITY-AND-RISK-REVIEW.md](../22-ARCHITECTURE-SECURITY-AND-RISK-REVIEW.md) (`EVRA-DOC-058`)

## 14. Validation Criteria
* Pure Node tests (`TEST_PENDING`) verify all 14 canonical serialization cases (`-0`->`0`, key sort, array order, `undefined` omit, cycle/`NaN`/`Infinity`/func/`Symbol`/`BigInt`/sparse-array `TypeError`, tuple key, LRU eviction preserving pinned defaults).
* Playwright (`Chromium`/`Firefox`/`WebKit`) SSR checks (`SMK-07`, `SMK-08`, `DVG-008`, `TEST_PENDING`) verify `getThemeInitScript` safety, CSP `nonce`, non-overwrite of pre-hydrated `<html data-evra-theme>`, runtime stripping/warning on plain-JS banned fallback props, AX-tree parity, and Portal inheritance.
* Native RN profiling (`DVG-007`, `TARGET_PENDING`) measures LRU performance & `StyleSheetRegistry` style-ID allocation.

## 15. Review History
* `2026-12-16` — `1.0.0` (`PROPOSED`): Initial Phase 02 theme resolution ADR.
* `2026-12-16` — `1.1.0` (`PROPOSED`): Refined for `FND-003` & `FND-005`.
* `2026-12-16` — `1.2.0` (`PROPOSED`): Phase 02.4 revision (`REVISE` by `Ezhil`).
* `2026-12-16` — `1.3.0` (`PROPOSED`): Phase 02.5.2 revision (`P251-COR-003`–`005`).
* `2026-12-16` — `1.4.0` (`PROPOSED`): **Phase 02.5.4 Revision (`P253-FND-002`, `007`, `008`):** Formalized 7-layer Web theme initialization ownership table (no SSR `<html>` `data-evra-theme` JSX overwrite, storage `try-catch`, CSP `nonce`), added plain-JS runtime fallback prop stripping/warning, expanded canonical `themeCacheKey` spec to all 14 cases + tuple `JSON.stringify([...])` key + retained-equality rule if hashed, and separated contracts vs. `TEST_PENDING` assertions.

## 16. Supersession Information
* Internally revises `v1.3.0` SSR ownership, JS runtime fallback, and composite cache framing. Remains `PROPOSED` awaiting Maintainer re-review.
