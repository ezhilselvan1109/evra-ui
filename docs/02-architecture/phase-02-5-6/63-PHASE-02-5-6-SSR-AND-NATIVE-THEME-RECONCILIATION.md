# Phase 02.5.6 SSR, Closed Prop Allowlist & Native Theme Serializer Reconciliation

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-099` |
| **Title** | Phase 02.5.6 SSR, Closed Prop Allowlist & Native Theme Serializer Reconciliation |
| **Version** | `1.0.0` |
| **Status** | `IN_REVIEW` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Cross-Platform Theme & Web SSR Architect |
| **Reviewer** | Maintainer (`Ezhil` — Pending Review) |
| **Purpose** | Specify the reconciled Web SSR `getRootThemeProps()` contract, Stage 2 consumer init script integration, deterministic no-JS fallback, strict closed prop allowlist, and unified Native 6-case array `serializeThemeKey()` specification resolving `P255-FND-002`, `P255-FND-003`, and `P255-FND-007`. |
| **Scope** | `EVRA-ADR-005` (`v1.5.0`), `@evra-ui/react/server` + `@evra-ui/react` (`ThemeProvider`, `getThemeProps`, `getThemeInitScript`), and `@evra-ui/theme` (`serializeThemeKey` / `themeCacheKey`). |
| **Source References** | [ADR-005](../adr/ADR-005-native-styling-and-theme-resolution-engine.md) (`v1.5.0`), [09-WEB-PLATFORM-ARCHITECTURE.md](../09-WEB-PLATFORM-ARCHITECTURE.md), [10-NATIVE-PLATFORM-ARCHITECTURE.md](../10-NATIVE-PLATFORM-ARCHITECTURE.md), [15-THEME-ARCHITECTURE.md](../15-THEME-ARCHITECTURE.md), [56-PHASE-02-5-4-PACKAGE-AND-COMPATIBILITY-RECONCILIATION.md](../phase-02-5-4/56-PHASE-02-5-4-PACKAGE-AND-COMPATIBILITY-RECONCILIATION.md). |
| **Related ADRs** | `EVRA-ADR-005` (`v1.5.0`, `PROPOSED`), `EVRA-ADR-009` (`v1.5.0`, `PROPOSED`). |
| **Related Documents** | [62-PHASE-02-5-6-FINDINGS-CORRECTION-REPORT.md](./62-PHASE-02-5-6-FINDINGS-CORRECTION-REPORT.md), [67-PHASE-02-5-6-CROSS-DOCUMENT-CONSISTENCY-REPORT.md](./67-PHASE-02-5-6-CROSS-DOCUMENT-CONSISTENCY-REPORT.md). |
| **Related Requirements** | `FR-028`–`032`, `NFR-002` (`TARGET_PENDING`), `NFR-013`, `PLR-004`, `PLR-006`, `PLR-015`, `TSR-003`–`009`, `A11Y-001`. |
| **Decisions and Unresolved Assumptions** | Serializer implementation, Playwright AX-tree parity (`DVG-008`), and Next App/Pages zero-FOUC hydration (`SMK-07`/`08`) remain strictly `TEST_PENDING` (`NFR-002` metrics remain `TARGET_PENDING`). |
| **Traceability** | `P255-FND-002`, `P255-FND-003`, `P255-FND-007` -> `ADR-005` `v1.5.0` -> `09-`, `10-`, `15-`, `56-`. |
| **Review Requirements** | Verify `ADR-005`, `15-`, and `56-` match verbatim on sparse/dense arrays, static SSR `<html>` props, and closed allowlist enforcement. |

---

## 1. Static Root SSR Ownership (`getRootThemeProps`) — `P255-FND-003`
Previously (`v1.4.0`), Stage 1 claimed static `mode="light" | "dark"` emitted `data-evra-theme` and delta CSS custom properties directly onto `<html>` during SSR even though `ThemeProvider` (`'use client'`) mounted inside `<body>` and could not mutate `<html>` at SSR time without effects.

### Authoritative `v1.5.0` Contract
* **Server-Safe Export:** `@evra-ui/react/server` (and re-exported compatibly from client entries if needed without hooks) exports **`getRootThemeProps(mode, theme?)`**.
* **Accepted Inputs:** `mode` MUST be statically `"light"` or `"dark"`. Passing `"system"` or an unrecognized mode throws a synchronous **`Error`** so consumers never accidentally write SSR attributes onto `<html>` that conflict with pre-hydration OS/storage detection.
* **Return Value:** `{ "data-evra-theme": mode, style: deltaCssVars }` typed for direct JSX spread onto server-rendered `<html {...getRootThemeProps("dark", customTheme)}>` in Next.js App Router (`app/layout.tsx`) or Pages Router (`pages/_document.tsx` `<Html>`).
* **System Mode Contrast:** When using `mode="system"`, SSR HTML renders `<html suppressHydrationWarning>` with **no** `data-evra-theme` JSX prop; Stage 2 pre-paint script applies `data-evra-theme` before first paint, and client `<ThemeProvider target="document" mode="system">` syncs post-mount via `useSyncExternalStore`.

## 2. Stage 2 Pre-Hydration Script Injection & No-JS Fallback — `P255-FND-003`
* **Safe String Producer (`NFR-013`):** `@evra-ui/react/server` / `@evra-ui/react` exports pure `getThemeInitScript({ storageKey?, defaultMode?, attribute? })`, which validates `defaultMode` (`"light" | "dark"`), serializes string arguments strictly with `JSON.stringify`, wraps `localStorage.getItem` in `try/catch`, reads `matchMedia("(prefers-color-scheme: dark)")`, mutates ONLY DOM attribute state (`0` storage writes), and returns a raw JS string (`0` internal `dangerouslySetInnerHTML` inside EVRA components).
* **Why Raw JSX `{getThemeInitScript(...)}` Fails:** Embedding the returned string as plain React JSX text HTML-escapes quotes (`"`/`'` -> `&quot;`/`&#x27;`), creating syntax errors in `<script>` execution.
* **Correct Consumer Integration:**
  1. React / Pages `_document.tsx` `<Head>`: `<script nonce={nonce} dangerouslySetInnerHTML={{ __html: getThemeInitScript({ defaultMode: "light" }) }} />`
  2. Next.js App Router (`app/layout.tsx`): `<Script id="evra-theme-init" strategy="beforeInteractive" nonce={nonce} dangerouslySetInnerHTML={{ __html: getThemeInitScript({ defaultMode: "light" }) }} />`
* **Deterministic No-JS & Init-Failure Fallback:**
  * *Static Modes:* `getRootThemeProps("light" | "dark")` renders full token styling at SSR HTML generation with zero JS required.
  * *`mode="system"` + JS Disabled / Storage `SecurityError` / Script Failure:* Outer `:root` rules in `@evra-ui/tokens/tokens.css` (included in `@evra-ui/react/styles.css`) define deterministic `defaultLightTheme` CSS variables; optional `@media (prefers-color-scheme: dark)` CSS layer (`system-preference.css`) can track OS preference without JS when opted in; and inner `try/catch` ensures failed `localStorage` access leaves default styling cleanly intact.

## 3. Closed Prop Allowlist on `display: contents` Fallback — `P255-FND-007`
When nested client subtrees omit consumer `getThemeProps()` spread, `ThemeProvider` falls back to rendering `<div data-evra-theme={resolved.mode} style={{ ...deltaCssVars, display: "contents" }}>`.
* **Exact Closed Allowlist (`5` Props Only):** `{ children, theme, mode, target, defaultMode }`!
* **Disallowed Props Unconditionally Excluded:** Every prop outside those five — explicitly including `role`, `aria-*`, `tabIndex`, `id`, `style`, `className`, `ref`, `hidden`, `inert`, `data-*`, all DOM event handlers (`onClick`, `onFocus`, `onKeyDown`, etc.), and any unknown DOM attributes — is **excluded from the fallback `<div>`** in BOTH development and production (`PLR-015` protects plain JS consumers bypassing TypeScript).
* **Diagnostics & Platform Boundary:** `NODE_ENV !== "production"` emits an explicit console warning naming disallowed props; production strips silently; Native (`@evra-ui/native`) neither uses nor exposes any DOM `display: contents` wrapper. `DVG-008` Playwright cross-browser accessibility verification remains `TEST_PENDING`.

## 4. Unified `6`-Case Array Rules Inside `serializeThemeKey()` — `P255-FND-002`
Replaces the prior contradiction between `ADR-005` `L48` (throws `TypeError`) and `EVRA-DOC-092` `L73` (emitted `"undefined"` on sparse holes):

| Case # | Input Category | Exact Rule in `@evra-ui/theme` `serializeThemeKey()` | Example / Distinction |
|---|---|---|---|
| **Case 1** | Dense array, ordinary supported values | Iterated strictly by index (`0..length-1`) preserving order | `[1, "a"] !== ["a", 1]` |
| **Case 2** | Dense array containing explicit `undefined` | Throws synchronous **`TypeError`** identifying element index path *(prevents silent elision or `"undefined"` coercion ambiguity vs. object properties)* | `[1, undefined, 2]` -> throws `TypeError` |
| **Case 3** | Sparse array containing actual hole (`!(i in arr)`) | Checked with `!(i in arr)` before element read -> throws synchronous **`TypeError`** immediately | `const a = [1, , 2]` -> throws `TypeError` |
| **Case 4** | Array with unsupported value (`function`, `symbol`, `bigint`, `NaN`, `±Infinity`, non-plain instance) | Throws synchronous **`TypeError`** | `[() => {}]`, `[NaN]` -> throws `TypeError` |
| **Case 5** | Nested arrays | Checked & serialized recursively preserving nested bracket boundaries | `[[1], 2] !== [1, [2]]` |
| **Case 6** | Cyclic array or object graph | Active ancestor `Set` detects cycle before recursion depth overflow -> throws synchronous **`TypeError`** | `a.push(a)` -> throws `TypeError` |
| *(Distinct)* | Object property whose value is `undefined` | **Omitted deterministically** during object serialization (`"o:{...}"`) | `{ a: 1, b: undefined } === { a: 1 }` |

Primary lookup uses canonical string comparison; Native component LRU cache (`cap = 16`, pinned non-evicting `defaultLightTheme`/`defaultDarkTheme`) uses `JSON.stringify([themeCacheKey, variant, size, Boolean(disabled), Boolean(pressed)])` plus additional active variant/state tokens (`selected`, `color`, etc.) where applicable (`NFR-002` `TARGET_PENDING`, implementation `TEST_PENDING`).
