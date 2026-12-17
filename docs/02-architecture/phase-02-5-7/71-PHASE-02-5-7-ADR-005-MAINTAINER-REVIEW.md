# Phase 02.5.7 ADR-005 Maintainer Review (`v1.5.0`)

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-107` |
| **Title** | Phase 02.5.7 ADR-005 Maintainer Review (`v1.5.0`) |
| **Version** | `1.0.0` |
| **Status** | `IN_REVIEW` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Software Architect & Maintainer Review Auditor |
| **Reviewer** | Maintainer (`Ezhil` — Awaiting Formal Decision) |
| **Purpose** | Independently audit [ADR-005](../adr/ADR-005-native-styling-and-theme-resolution-engine.md) (`v1.5.0`, `PROPOSED`) covering `@evra-ui/react/server` `getRootThemeProps()`, Stage 2 script injection & CSP/storage guards, no-JS fallback, strict closed allowlist on `display: contents` fallback, and unified `14`-case / `6`-case array Native `serializeThemeKey()` engine. |
| **Scope** | `EVRA-ADR-005` `v1.5.0`, Brief `05` in [37-ADR-MAINTAINER-DECISION-REGISTER.md](../37-ADR-MAINTAINER-DECISION-REGISTER.md), and [09-](../09-WEB-PLATFORM-ARCHITECTURE.md), [10-](../10-NATIVE-PLATFORM-ARCHITECTURE.md), [13-](../13-STYLING-ARCHITECTURE.md), [15-](../15-THEME-ARCHITECTURE.md), [56-](../phase-02-5-4/56-PHASE-02-5-4-PACKAGE-AND-COMPATIBILITY-RECONCILIATION.md), [63-](../phase-02-5-6/63-PHASE-02-5-6-SSR-AND-NATIVE-THEME-RECONCILIATION.md). |
| **Source References** | Live repo commit `01d47952f1a512754420d008b651ec6e486ec2c5`; official Next.js App Router `<Script strategy="beforeInteractive">` specification (`nextjs.org`). |
| **Related ADRs** | `EVRA-ADR-005` (`v1.5.0`, `PROPOSED`), `EVRA-ADR-004` (`ACCEPTED`), `EVRA-ADR-006` (`ACCEPTED`), `EVRA-ADR-009` (`v1.5.0`, `PROPOSED`). |
| **Related Documents** | [69-PHASE-02-5-7-OVERVIEW.md](./69-PHASE-02-5-7-OVERVIEW.md), [74-PHASE-02-5-7-CROSS-ADR-CONSISTENCY-REPORT.md](./74-PHASE-02-5-7-CROSS-ADR-CONSISTENCY-REPORT.md), [75-PHASE-02-5-7-FINDINGS-AND-DECISION-RECOMMENDATIONS.md](./75-PHASE-02-5-7-FINDINGS-AND-DECISION-RECOMMENDATIONS.md). |
| **Related Requirements** | `FR-028`–`032`, `FR-041` (`PROPOSED`), `TSR-003`–`006`, `TSR-009`, `TSR-016` (`PROPOSED`), `NFR-002` (`TARGET_PENDING`), `NFR-004`, `NFR-006`, `NFR-013`, `PLR-004`, `PLR-006`, `PLR-008`, `PLR-015`, `A11Y-001`, `DXR-014`. |
| **Decisions and Unresolved Assumptions** | Zero FOUC, zero hydration warnings, Playwright AX-tree parity (`DVG-008`), 14-case pure Node tests, and Native style-ID / frame metrics (`NFR-002`, `DVG-007`) stay `TEST_PENDING` / `TARGET_PENDING`. |
| **Traceability** | `Q-015` -> `EVRA-ADR-005` `v1.5.0` -> `P257-FND-002` -> **`ACCEPT`** recommendation with downstream SSR/AX/LRU gates. |
| **Review Requirements** | Record explicit Maintainer (`Ezhil`) decision (`ACCEPT` / `REVISE` / `REJECT`) in [37-ADR-MAINTAINER-DECISION-REGISTER.md](../37-ADR-MAINTAINER-DECISION-REGISTER.md). |

---

## 1. Critical Technical Assessment (`EVRA-ADR-005` `v1.5.0`)

| Review Dimension | Assessment Result | Verification Notes |
|---|---|---|
| **Static Root SSR (`getRootThemeProps`)** | `COHERENT` | Server-safe `@evra-ui/react/server` helper returns `{ "data-evra-theme": mode, style: deltaCssVars }` for `"light" \| "dark"` and synchronously rejects `"system"` with `Error` so SSR never clobbers Stage 2 pre-paint state (`P255-FND-003` resolved). |
| **Init Script, CSP & No-JS Fallback** | `COHERENT` | `getThemeInitScript()` uses allowlisted `defaultMode`, `JSON.stringify` args, storage `try/catch`, and `matchMedia` (`0` EVRA `dangerouslySetInnerHTML`, `NFR-013`). Explicitly specifies consumer `<script nonce dangerouslySetInnerHTML>` / Next App Router `<Script id="evra-theme-init" strategy="beforeInteractive" nonce>` (noting JSX `{str}` HTML-escaping failure) + deterministic CSS fallback via `tokens.css` `:root` + optional dark media query. |
| **Hydration & Document Ownership** | `COHERENT` | Clean separation between SSR `<html>` state, Stage 2 `<head>` pre-paint attribute, render #1 deterministic `defaultMode` (`0` render DOM reads, `PLR-004`), post-mount `useSyncExternalStore`, Portal propagation, and explicit `TEST_PENDING` status on zero-FOUC / zero-mismatch claims (`SMK-07`/`08`). |
| **Closed Prop Allowlist on Fallback** | `COHERENT` | Exact 5-prop closed allowlist `{ children, theme, mode, target, defaultMode }` on TS types AND runtime strips `role`, `aria-*`, `tabIndex`, `id`, `style`, `className`, `ref`, `hidden`, `inert`, `data-*`, handlers, & unknown attributes (`NODE_ENV` dev warn; production silent strip; Native excluded; `P255-FND-007` resolved). Semantic/styled containers explicitly require `getThemeProps()`. |
| **Native `serializeThemeKey()` & LRU** | `COHERENT` | All `14` cases + `6`-case array rules align across `ADR-005`, `10-`, `15-`, `56-`, `63-`: BOTH sparse holes (`!(i in arr)`) and dense `undefined` throw `TypeError`; object `undefined` properties omit deterministically; `-0 -> 0`; non-plain/cycle/`NaN`/`Infinity`/func/`Symbol`/`BigInt` throw `TypeError`; JSON tuple LRU preserves pinned defaults and requires full string equality if hash indexing is added (`P255-FND-002` resolved). |

## 2. Findings Recorded

### Finding `P257-FND-002`
* **Finding ID:** `P257-FND-002`
* **Affected ADR & Section:** `EVRA-ADR-005` `v1.5.0`, Sec. 4.1 (`L29`: `getRootThemeProps`) & Sec. 4.2 (`L38`: `getThemeInitScript`), paired with [15-THEME-ARCHITECTURE.md](../15-THEME-ARCHITECTURE.md)
* **Severity:** **`LOW`** *(Non-blocking API export ergonomic clarification)*
* **Exact Evidence:** Sec. 4.1 (`L29`) assigns `getRootThemeProps(mode, theme?)` to `@evra-ui/react/server`, while Sec. 4.2 (`L38`) states `"@evra-ui/react (or @evra-ui/react/server) exports pure getThemeInitScript(...)"`. Meanwhile, `ADR-009` Sec. 4.4 (`L64`) specifies both helpers under `@evra-ui/react/server`.
* **Technical Explanation:** In Next.js App Router (`app/layout.tsx`, Server Component), consumers must import from `@evra-ui/react/server` because root `@evra-ui/react` carries `'use client'`. In Vite SSR or Next.js Pages Router (`pages/_document.tsx`, which ignores `'use client'`), consumers often import utilities from root `@evra-ui/react` (`L29` only names `./server` for `getRootThemeProps`, whereas `L38` allows either root or `./server` for `getThemeInitScript`).
* **Impact on EVRA UI:** Does not cause SSR/RSC failure when `./server` is used as primary owner, though normalizing Pages/Vite import ergonomics in Phase 04–05 specs avoids minor consumer confusion.
* **Required Correction:** None blocking for Phase 02 acceptance. In Phase 04–05 package export specs, re-export both `getRootThemeProps` and `getThemeInitScript` cleanly as hookless pure functions from `@evra-ui/react/server` (primary) and compatibly from `@evra-ui/react` (no `'use client'` conflict in Pages/Vite).
* **Implementation Testing Necessary:** **Yes (`TEST_PENDING`)** — `SMK-07`/`08` (App & Pages SSR + hydration + no-JS CSS fallback), `DVG-008` (Playwright AX-tree parity), pure Node 14-case serializer tests, and Native `DVG-007`/`NFR-002` LRU/style-ID profiling.
* **Recommended Maintainer Decision:** **`ACCEPT` `EVRA-ADR-005` (`v1.5.0`)**.

## 3. Formal Maintainer Recommendation
* **Recommendation:** **`ACCEPT`** (`EVRA-ADR-005` `v1.5.0`), subject to downstream execution of `14`-case serializer unit tests, Playwright SSR/hydration/no-JS/`display: contents` AX checks (`SMK-07`/`08`, `DVG-008`), and Native `NFR-002` profiling (`DEC-P1-002` `TARGET_PENDING`).
