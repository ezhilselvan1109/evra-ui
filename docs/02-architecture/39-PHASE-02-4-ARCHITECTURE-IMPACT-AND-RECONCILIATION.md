# Phase 02.4 Architecture Impact & Reconciliation Report

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-075` |
| **Title** | Phase 02.4 Architecture Impact & Reconciliation Report |
| **Version** | `1.0.0` |
| **Status** | `IN_REVIEW` |
| **Owner** | Principal Software Architect & Technical Documentation Engineer |
| **Reviewer** | Maintainer (`Ezhil` — Pending Re-Review) |
| **Created Date** | `2026-12-16` |
| **Updated Date** | `2026-12-16` |
| **Purpose** | Record the ADR cross-reference impact matrix for `ADR-002`, `005`, `009`, and `011`, detail every technical revision executed in the four `REVISE` ADRs, confirm immutability of the seven `ACCEPTED` ADRs, and summarize exact architecture document reconciliations. |
| **Scope** | Complete impact ledger and document-level reconciliation across `docs/02-architecture/` and `docs/02-architecture/adr/`. |
| **Related Documents** | [37-ADR-MAINTAINER-DECISION-REGISTER.md](./37-ADR-MAINTAINER-DECISION-REGISTER.md), [38-PHASE-02-4-OVERVIEW.md](./38-PHASE-02-4-OVERVIEW.md), [40-PHASE-02-4-QUALITY-ASSURANCE-REPORT.md](./40-PHASE-02-4-QUALITY-ASSURANCE-REPORT.md), [41-PHASE-02-4-COMPLETION-AND-REVIEW-REPORT.md](./41-PHASE-02-4-COMPLETION-AND-REVIEW-REPORT.md) |
| **Related Requirements** | `FR-005`, `FR-028`–`032`, `FR-037`–`039`, `FR-046`–`048`, `TSR-003`–`009`, `TSR-016` (`PROPOSED`), `NFR-002`, `NFR-011`–`017`, `NFR-025`, `NFR-029`–`030`, `PLR-001`–`018`, `A11Y-009`, `RCR-001`–`010` |

---

## 1. Pre-Edit ADR Reference Impact Matrix (`Step 1` Audit)

Cross-reference scan prior to editing identified references across `docs/02-architecture/**/*.md`:
* **`EVRA-ADR-002` (`22` files):** `01-`, `03-`, `05-`, `08-`, `09-`, `10-`, `12-`, `21-`, `22-`, `23-`, `25-`, `26-`, `27-`, `28-`, `29-`, `30-`, `31-`, `32-`, `34-`, `36-`, `37-`, `adr/ADR-002`.
* **`EVRA-ADR-005` (`18` files):** `01-`, `10-`, `13-`, `15-`, `22-`, `23-`, `25-`, `26-`, `28-`, `29-`, `30-`, `31-`, `32-`, `34-`, `36-`, `37-`, `adr/ADR-005`, `adr/ADR-007`.
* **`EVRA-ADR-009` (`23` files):** `01-`, `03-`, `06-`, `09-`, `10-`, `13-`, `18-`, `22-`, `23-`, `25-`, `26-`, `28-`, `29-`, `30-`, `31-`, `32-`, `33-`, `34-`, `36-`, `37-`, `adr/ADR-002`, `adr/ADR-004`, `adr/ADR-009`.
* **`EVRA-ADR-011` (`15` files):** `01-`, `03-`, `21-`, `22-`, `23-`, `24-`, `25-`, `26-`, `29-`, `31-`, `35-`, `36-`, `37-`, `adr/ADR-001`, `adr/ADR-011`.

*(Historical phase logs `27-`–`28-`, `31-`–`36-` and untouched foundational context docs without conflicting assertions were intentionally preserved without gratuitous rewriting; only materially affected architecture, ADR, index, and risk files were updated.)*

---

## 2. Targeted Revisions Applied to the Four `REVISE` ADRs (`v1.2.0`, `Status: PROPOSED`)

| ADR | Maintainer Directive Addressed | Exact Revisions Applied (`v1.2.0` — `PROPOSED`) |
|---|---|---|
| **`EVRA-ADR-002`** | Separate supported vs. targeted vs. unverified versions; separate Web vs. Native; require CI smoke tests before support claims | Marked **`Officially Supported (Verified)` = `NONE` (`0` versions)**; moved Web (`React ^18.2.0 \|\| ^19.0.0`, `Next.js 14/15`), Native (`React ^18.2.0`, `RN >=0.74`, `Expo 51/52`), `Node >=20.11.0`, and `TS 5.x` explicitly into **`Targeted Candidate`**; classified Expo `53+`/RN `0.79+`, Native React 19, Next `16+` as **`Unverified`** (`React <=17`, `RN <=0.73`, `Node <=18` excluded); defined a mandatory 4-gate CI smoke promotion policy (`RCR-008`). |
| **`EVRA-ADR-005`** | Correct Web subtree hosting, SSR/pre-hydration init, hydration consistency, and Native structural cache correctness | Prioritized Document Root `<html>` & `getThemeProps()` consumer container binding over `display: contents` fallback (with explicit `display: contents` caveats & Portal inheritance); added deterministic `getThemeInitScript()` + `suppressHydrationWarning` + post-mount `useSyncExternalStore` sync for zero-FOUC / zero-hydration-mismatch `mode="system"`; specified sorted-key canonical `themeCacheKey` + two-level Native cache (pinned non-evicting `light`/`dark` base map + bounded custom LRU + dev `Object.freeze` & exact invalidation). |
| **`EVRA-ADR-009`** | Retain Rollup+PostCSS+`tsc`; justify ESM/CJS per package; fix Context singleton protection; harden RSC contracts; smoke-gate compatibility | Retained `Rollup + PostCSS + tsc`; replaced blanket dual-format rule with a 7-package module-format rationale table (`CJS-first + conditioned .mjs` on `@evra-ui/native`); explicitly rejected `Symbol.for()` alone across isolated copies in favor of the official **CJS State Singleton Wrapper (`dist/cjs/_internal/context.cjs`) + bundler `dedupe`/diagnostics**; defined AST-enforced hookless/contextless `@evra-ui/react/server` vs. `preserveModules` `'use client'` entries; required packed-package & real consumer smoke suites (Next.js, Expo/Metro `false`/`true`, JS, strict TS) before support claims. |
| **`EVRA-ADR-011`** | Retain Changesets; revise fixed vs. independent versioning; transitive licenses, `NOTICE`, ambiguous metadata & separated Security/Integrity/Provenance gates | Replaced all-7 lockstep with **Scoped Hybrid Changesets**: `fixed` Foundation (`tokens`/`theme`/`core`), `linked` Platform UI (`headless-web`/`react`/`native` releasing independently for platform fixes), and fully independent `@evra-ui/icons`; mandated full transitive SPDX checks (`{MIT, ISC, BSD-2/3-Clause, Apache-2.0, 0BSD}`), `NOTICE` propagation, hard **`BLOCK`** on missing/malformed/disjunctive metadata, and three separated release-blocking gates (**Vulnerability Scanning**, **Tarball/Lockfile Integrity + `attw`**, **OIDC `--provenance`**). |

---

## 3. Accepted ADRs Recorded (`Status: ACCEPTED`, Zero Weakening) & Reconciled Architecture Files

* **`7` ADRs Updated to `Status: ACCEPTED` (`2026-12-16` — `Ezhil`):** `EVRA-ADR-001`, `003`, `004`, `006`, `007`, `008`, `010` — all decisions and conditions preserved verbatim (`ADR-006`'s distinction of contrast calculation, validation policy, CI checks, and runtime custom-theme validation integrated into `14-DESIGN-TOKEN-ARCHITECTURE.md` `v1.2.0`).
* **Materially Reconciled Files:**
  * `v1.2.0` (`IN_REVIEW`): `06-` (`EVRA-DOC-042`), `07-` (`EVRA-DOC-043`), `09-` (`EVRA-DOC-045`), `10-` (`EVRA-DOC-046`), `13-` (`EVRA-DOC-049`), `14-` (`EVRA-DOC-050`), `15-` (`EVRA-DOC-051`), `18-` (`EVRA-DOC-054`), `21-` (`EVRA-DOC-057`), `24-` (`EVRA-DOC-060`), `25-` (`EVRA-DOC-061`), `26-` (`EVRA-DOC-062`), `29-` (`EVRA-DOC-065`), `30-` (`EVRA-DOC-066`).
  * `v1.1.0` (`IN_REVIEW`): `22-` (`EVRA-DOC-058`), `37-` (`EVRA-DOC-073` — Maintainer Decision Register).
