# EVRA-ADR-005 — Native Styling and Cross-Platform Theme Resolution Engine

| Field | Value |
|---|---|
| **ADR Identifier** | `EVRA-ADR-005` |
| **Title** | Subtree Inertness, Two-Phase SSR Pre-Hydration Web `ThemeProvider` & Bijective Canonical Native `StyleSheet` Cache |
| **Status** | `PROPOSED` *(Revision Requested in Phase 02.3 — Updated v1.3.0 in Phase 02.5.2 awaiting re-review)* |
| **Date** | `2026-12-16` |
| **Version** | `1.3.0` *(Phase 02.5.2 Revision — Implements `P251-COR-003`, `P251-COR-004`, `P251-COR-005`)* |

---

## 1. Context
`EVRA-DOC-005` established CSS Modules + CSS Variables on Web and `React Native StyleSheet` on Native (`Q-015`). During Phase 02.3 (`Ezhil`, `2026-12-16`), the Maintainer issued **`REVISE`** on `EVRA-ADR-005`: *"Revise subtree rendering, SSR/pre-hydration theme initialization, and Native structural cache correctness before acceptance."* Phase 02.4 (`v1.2.0`) introduced `getThemeProps()`, `getThemeInitScript()`, and sorted `themeCacheKey` caching. Phase 02.5.1 review (`P251-FND-003`, `004`, `005`) identified three remaining precision defects: (1) fallback `display: contents` lacked explicit TypeScript/runtime prohibition against `role`/`aria-*`/`tabIndex`/box props per MDN accessibility-tree/box caveats, (2) SSR `mode="system"` needed an explicit **two-phase hydration contract** (`useSyncExternalStore` + deterministic SSR first-render parity, CSP `nonce`, `JSON.stringify` injection defense, router placement, nested `mode="system"` semantics, and honest non-assertion until browser evidence exists), and (3) `themeCacheKey` falsely claimed a fixed-width hash had *"zero collisions"* while omitting exact canonical grammar for arrays/numbers/strings/`null`/non-serializable rejection.

## 2. Problem Statement
How should EVRA UI's separated Web (`@evra-ui/react`) and Native (`@evra-ui/native`) `ThemeProvider` engines deliver root, subtree, `mode="system"`, and custom themes with zero unnecessary DOM wrappers, guarded fallback safety, explicit two-phase SSR/client state synchronization, and mathematically collision-safe Native `StyleSheet` caching?

## 3. Decision Drivers
* Preserve strict Web (`--evra-*` CSS Vars) and Native (`StyleSheet`) platform separation (`CON-003`, `CON-006`).
* Eliminate Flex/Grid layout wrapper distortion and MDN `display: contents` semantic/box hazards without relying on unapproved `asChild` (`CBR-011` `PROPOSED`).
* Contract deterministic SSR vs. client hydration alignment and strict `NFR-013` sanitization / CSP compatibility without claiming browser-proven FOUC/hydration results prematurely.
* Enforce bijective canonical structural cache serialization in `@evra-ui/theme` with exact invalidation and pinned defaults (`NFR-002` `TARGET_PENDING`).
* Support zero-provider fallback rendering (`TSR-016` `PROPOSED`, `NFR-004`) and `FR-041` (`PROPOSED`) TypeScript augmentation hooks.

## 4. Considered Options
* **Option A — JS Style Object Context on Both Web & Native:** Violates Web zero-runtime CSS (`NFR-001`).
* **Option B — CSS Parser Polyfill on Native:** Violates Native `StyleSheet` constraint (`CON-006`).
* **Option C — Precision Separated Platform Delivery Backed by Canonical `@evra-ui/theme` (`PROPOSED` v1.3.0 Revision):**
  1. **Web Subtree & Root Delivery (`@evra-ui/react` — Strict Precedence & Inert Fallback Invariant, `P251-COR-003`):**
     * *Priority 1 — Global Document Root (`target="document"`):* Writes `data-evra-theme` and active delta `--evra-*` vars onto `document.documentElement` (`<html>`) (`0` wrapper DOM nodes).
     * *Priority 2 — Subtree Host Prop Binding (`getThemeProps()`):* Preferred subtree API returning `{ "data-evra-theme": resolved.mode, style: deltaCssVars }` for consumer spread onto concrete `<section>`, `<main>`, or layout box containers (`0` extra DOM nodes, preserves full CSS layout box & ARIA semantics without `CBR-011` `asChild`).
     * *Constrained Fallback — Strictly Inert `display: contents` (`ThemeProvider` without `getThemeProps()`):* Emits `<div data-evra-theme={resolved.mode} style={{ ...deltaCssVars, display: "contents" }}>` **ONLY** as a CSS-inheritance/Context fallback. TypeScript public prop contracts (`ThemeProviderProps`) MUST forbid `role`, `aria-*`, `tabIndex`, `id`, `onClick`, or layout/background `className` props on this fallback wrapper (`display: contents` suppresses principal CSS box generation — backgrounds/borders/padding/scroll do not render — and MDN documents accessibility-tree stripping hazards across browser versions if semantics attach to box-less elements). Consumers needing container boxes, backgrounds, overflow, or landmark semantics MUST use `target="document"`, `getThemeProps()`, or an inner surface component. Validated in `DVG-008` multi-engine Playwright AX-tree checks.
     * *Portal Propagation:* Portal hosts (`Dialog`, `Popover`, `Tooltip`, `Toast`) read nearest `ThemeContext` and mirror `data-evra-theme` + active delta `--evra-*` onto their body-mounted portal container.
  2. **Web SSR & Pre-Hydration Two-Phase Synchronization Contract (`PLR-006`, `P251-COR-004`):**
     * *Phase 1 — Pre-Hydration DOM Attribute Initialization (`getThemeInitScript({ storageKey?, defaultMode? })`):* Optional synchronous script helper returning deterministic JavaScript intended strictly for consumer-rendered `<head>` placement (`app/layout.tsx` `<head>` or `pages/_document.tsx` `<Head>` before first paint), paired with consumer `<html suppressHydrationWarning>` and strict CSP `<script nonce={nonce}>`. EVRA components never invoke `dangerouslySetInnerHTML` (`NFR-013`). Inputs passed to `getThemeInitScript()` MUST enforce strict validation (`defaultMode` allowlisted `"light" | "dark"`, `storageKey` regex/string-embedded strictly via `JSON.stringify` — zero raw template interpolation). Storage persistence (`localStorage`/cookies) stays application-owned (`EVRA-DOC-009`).
     * *Phase 2 — Deterministic React Context Sync (`useSyncExternalStore` / Post-Mount Effect):* Static `mode="light" | "dark"` serializes identically in SSR and hydration. For `mode="system"`, `ThemeProvider` initializes React Context `resolvedMode` **deterministically to `defaultMode` during SSR and the initial client hydration pass** (zero module-scope or render-time reads of `window`, `document`, or `matchMedia` per `PLR-004`) and synchronizes cleanly to the pre-hydrated DOM state + `window.matchMedia("(prefers-color-scheme: dark)")` subscription immediately post-mount via `useSyncExternalStore` / `useEffect`. *(Note: Components toggling purely via CSS `--evra-*` / `[data-evra-theme="dark"]` selectors avoid visual shift pre-paint, whereas JS render branches reading `useTheme().resolvedMode` update on post-mount sync; zero pre-hydration FOUC and zero `#418`/`#425` hydration errors remain target behavior requiring Phase 05–06 Playwright `SMK-07`/`SMK-08` verification, never pre-claimed as proven.)*
     * *Nested `mode="system"` Disambiguation:* An explicit child `<ThemeProvider mode="system">` resolves its light/dark polarity from the **OS `prefers-color-scheme` media query** (independent of an ancestor `<ThemeProvider mode="dark">`), whereas omitting `mode` inherits the nearest ancestor theme cleanly.
  3. **Native Bijective Canonical Serialization & Two-Level `StyleSheet` Cache (`@evra-ui/theme` + `@evra-ui/native`, `P251-COR-005`):**
     * *Exact Canonical Structural Serialization (`themeCacheKey` — Zero Hash-Collision Fallacy):* Instead of relying on a fixed-width non-cryptographic hash while falsely claiming zero collisions, `createTheme()` computes a **bijective deterministic canonical structural string** `themeCacheKey` across normalized `ThemeSchema` data:
       - **Objects:** Keys sorted lexicographically (`localeCompare` forbidden — code-unit `<` / `sort()` only); entries with `undefined` values omitted deterministically.
       - **Arrays:** Order preserved verbatim (`[a, b]` != `[b, a]`, e.g., `fontFamily` fallback stacks or native shadow lists); sparse holes rejected.
       - **Numbers:** Normalized (`-0` coerced to `0`, canonical decimal representation); `NaN`, `Infinity`, and `-Infinity` rejected loudly (`TypeError`).
       - **Strings / Booleans / `null`:** Strings escaped and length/delimiter-framed (`JSON.stringify`), `true`/`false`/`null` encoded canonically without ambiguity (`"null"` != `null`).
       - **Unsupported Non-Serializable Inputs:** Functions, `Symbol`, `BigInt`, DOM/RN host refs, `Map`/`Set` instances, or circular object graphs **MUST throw synchronously (`TypeError`) inside `createTheme()`** in strict/dev validation so uncacheable themes fail fast rather than corrupting keys.
     * *Context Stability & Exact LRU Invalidation:* Native `ThemeProvider` memoizes by `[parentThemeCacheKey, overridesCacheKey]`, preserving React Context object identity across parent re-renders passing equivalent inline `theme={{ ... }}` literals. Component sheets combine a **pinned non-evicting base `Map`** (`defaultLightTheme` and `defaultDarkTheme`, never evicted across toggles) with a **bounded per-component LRU `Map<string, StyleSheetStyles>`** (default max `16` custom entries) keyed bijectively by `${themeCacheKey}|${variant}|${size}|${disabled}|${pressed}` (using unambiguous framing so collisions are mathematically impossible — zero stale cache hits; dev `Object.freeze` catches external mutation). Note: Phase 06 profiling (`DVG-007`) must monitor both JS LRU hit rate and cumulative React Native `StyleSheet.create` style-ID growth (`NFR-002` remains `TARGET_PENDING` per `DEC-P1-002`).

## 5. Proposed Decision *(Revised Proposal v1.3.0 — Awaiting Maintainer Re-Review)*
**Proposed Recommendation: Option C — Adopt Root `target="document"` + Subtree `getThemeProps()` + Inert Constrained `display: contents` Fallback (zero `asChild`), Two-Phase SSR/Client Pre-Hydration Contract (`getThemeInitScript` `JSON.stringify` + CSP `nonce` + deterministic post-mount `useSyncExternalStore` sync), and Native Bijective Canonical Serialization `themeCacheKey` + Pinned Defaults + Bounded Custom LRU `StyleSheet` Cache.**

## 6. Rationale
Restricting `display: contents` to an inert fallback wrapper prevents accessibility-tree and layout-box bugs while preserving `getThemeProps()` / `<html>` as zero-wrapper primaries; separating Phase 1 DOM initialization from Phase 2 SSR-matched client Context hydration avoids hydration mismatches cleanly without unverified claims; and replacing a "collision-free hash" claim with an exact bijective canonical serializer guarantees zero false cache hits.

## 7. Advantages
* Eliminates wrapper layout distortion AND browser `display: contents` ARIA/box traps without needing unapproved `CBR-011` (`asChild`).
* Explicit two-phase SSR/hydration contract protects strict CSP (`nonce`), blocks `storageKey` injection (`JSON.stringify` + `NFR-013`), and avoids `#418`/`#425` hydration errors while noting runtime proof stays smoke-gated.
* Exact canonical serialization eliminates hash collisions, handles arrays/scalars/nested extensions (`FR-041` `PROPOSED`), and rejects non-serializable theme inputs loudly.
* Pinned base themes guarantee `O(1)` non-evicting light/dark toggling on Native.

## 8. Disadvantages
* Canonical serialized string keys carry slightly larger memory per unique active custom theme key slot than compact 32-bit hashes (mitigated cleanly by bounding custom LRU `Map` slots per component).
* Consumer Next.js `mode="system"` apps must wire `<head>` `getThemeInitScript()` + `suppressHydrationWarning` + optional CSP `nonce` per docs (`DXR-014`).
* Numeric Native frame/memory budgets (`NFR-002`) remain `TARGET_PENDING` (`DEC-P1-002`) until Phase 06 profiling (`DVG-007`).

## 9. Consequences
* `@evra-ui/theme` exports `createTheme()`, canonical bijective `serializeThemeKey()` -> `themeCacheKey`, and `NaN`/function/cycle validation.
* `@evra-ui/react` implements `target="document"`, `getThemeProps()`, inert fallback `ThemeProviderProps` (omitting DOM/ARIA/box attrs), `getThemeInitScript()`, two-phase `useSyncExternalStore` sync, and Portal variable mirroring.
* `@evra-ui/native` separates pinned default `StyleSheet` maps from bounded custom LRU maps (`DVG-007`).

## 10. Alternatives Rejected
* **Option A (JS style object Context on Web):** Violates `CON-003` & `NFR-001`.
* **Option B (CSS cascade polyfill on Native):** Violates `CON-006`.
* **Prior v1.0.0–v1.2.0 Drafts (Unguarded `display: contents` allowing wrapper props, unspecified render-time hydration reads, fixed-width hash claiming `"0 collisions"`):** Rejected under `FND-003`/`005`, Maintainer `REVISE` ruling, and `P251-COR-003`–`005`.

## 11. Related Requirements
* **Directly Addressed:** `FR-028`, `FR-029`, `FR-030`, `TSR-003`–`TSR-006`, `TSR-009`.
* **Supporting:** `FR-031`, `FR-032`, `NFR-002` (`TARGET_PENDING`), `NFR-004`, `NFR-006`, `NFR-013`, `PLR-004`, `PLR-006`, `PLR-008`, `A11Y-001`, `DXR-014`.
* **Related:** `FR-041` (`PROPOSED`), `TSR-016` (`PROPOSED`).

## 12. Related Open Questions
* `Q-015` (Separated Web & Native theme resolution and caching engine). *(Remains `OPEN` pending Maintainer acceptance of this revised ADR and Phase 05–06 verification.)*

## 13. Related Architecture Documents
* [09-WEB-PLATFORM-ARCHITECTURE.md](../09-WEB-PLATFORM-ARCHITECTURE.md) (`EVRA-DOC-045`)
* [10-NATIVE-PLATFORM-ARCHITECTURE.md](../10-NATIVE-PLATFORM-ARCHITECTURE.md) (`EVRA-DOC-046`)
* [13-STYLING-ARCHITECTURE.md](../13-STYLING-ARCHITECTURE.md) (`EVRA-DOC-049`)
* [15-THEME-ARCHITECTURE.md](../15-THEME-ARCHITECTURE.md) (`EVRA-DOC-051`)
* [22-ARCHITECTURE-SECURITY-AND-RISK-REVIEW.md](../22-ARCHITECTURE-SECURITY-AND-RISK-REVIEW.md) (`EVRA-DOC-058`)

## 14. Validation Criteria
* Pure Node unit tests assert canonical bijective `themeCacheKey` identity across reordered keys, distinct array orderings, `-0`/`0` & `null`/string encoding, synchronous `TypeError` throws on functions/`Symbol`/`NaN`/cycles, and bounded LRU eviction preserving pinned `light`/`dark` defaults.
* Multi-engine Playwright (`Chromium`/`Firefox`/`WebKit`) SSR smoke tests (`SMK-07`, `SMK-08`, `DVG-008`) verify `getThemeInitScript()` `JSON.stringify` injection defense, `<script nonce>` CSP compatibility, zero hydration console warnings under `mode="system"`, inert `display: contents` AX-tree parity vs. `getThemeProps()`/`<html>`, and Portal inheritance.

## 15. Review History
* `2026-12-16` — `1.0.0` (`PROPOSED`): Initial Phase 02 theme resolution ADR.
* `2026-12-16` — `1.1.0` (`PROPOSED`): Refined for `FND-003` & `FND-005`.
* `2026-12-16` — `1.2.0` (`PROPOSED`): Phase 02.4 revision (`REVISE` by `Ezhil`): added `getThemeProps()`, `getThemeInitScript()`, sorted `themeCacheKey`, pinned defaults.
* `2026-12-16` — `1.3.0` (`PROPOSED`): **Phase 02.5.2 Revision (`P251-COR-003`, `004`, `005`):** Enforced inert `display: contents` prop bans, explicit two-phase SSR pre-hydration contract (`useSyncExternalStore`, CSP `nonce`, `JSON.stringify`, nested `mode="system"`, non-assertion until browser smoke), and replaced collision-free hash claim with bijective canonical structural serialization grammar + non-serializable value rejection.

## 16. Supersession Information
* Internally revises `v1.2.0` subtree, hydration, and Native serialization contracts. Remains `PROPOSED` awaiting Maintainer re-review.
