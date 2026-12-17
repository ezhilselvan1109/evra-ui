# Phase 02.5.7 ADR-002 Maintainer Review (`v1.4.1`)

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-106` |
| **Title** | Phase 02.5.7 ADR-002 Maintainer Review (`v1.4.1`) |
| **Version** | `1.0.0` |
| **Status** | `IN_REVIEW` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Software Architect & Maintainer Review Auditor |
| **Reviewer** | Maintainer (`Ezhil` — Awaiting Formal Decision) |
| **Purpose** | Independently audit [ADR-002](../adr/ADR-002-runtime-compatibility-floors-and-peer-dependencies.md) (`v1.4.1`, `PROPOSED`) across Web/Native peer separation, `@evra-ui/icons` Web-first conditional exports, `./native` isolation, Metro Web guidance, and per-cell 4-gate promotion. |
| **Scope** | `EVRA-ADR-002` `v1.4.1`, Brief `02` in [37-ADR-MAINTAINER-DECISION-REGISTER.md](../37-ADR-MAINTAINER-DECISION-REGISTER.md), and [06-](../06-PACKAGE-ARCHITECTURE.md), [07-](../07-PACKAGE-DEPENDENCY-AND-BOUNDARY-RULES.md), [09-](../09-WEB-PLATFORM-ARCHITECTURE.md), [10-](../10-NATIVE-PLATFORM-ARCHITECTURE.md), [21-](../21-VERSIONING-AND-COMPATIBILITY-ARCHITECTURE.md), [64-](../phase-02-5-6/64-PHASE-02-5-6-TS-DECLARATION-AND-RESOLUTION-REPORT.md). |
| **Source References** | Live repo commit `01d47952f1a512754420d008b651ec6e486ec2c5`; official Metro `resolverMainFields` & `unstable_enablePackageExports` references (`metrobundler.dev`). |
| **Related ADRs** | `EVRA-ADR-002` (`v1.4.1`, `PROPOSED`), `EVRA-ADR-001` (`ACCEPTED`), `EVRA-ADR-009` (`v1.5.0`, `PROPOSED`), `EVRA-ADR-011` (`v1.5.0`, `PROPOSED`). |
| **Related Documents** | [69-PHASE-02-5-7-OVERVIEW.md](./69-PHASE-02-5-7-OVERVIEW.md), [74-PHASE-02-5-7-CROSS-ADR-CONSISTENCY-REPORT.md](./74-PHASE-02-5-7-CROSS-ADR-CONSISTENCY-REPORT.md), [75-PHASE-02-5-7-FINDINGS-AND-DECISION-RECOMMENDATIONS.md](./75-PHASE-02-5-7-FINDINGS-AND-DECISION-RECOMMENDATIONS.md). |
| **Related Requirements** | `PLR-001`–`003`, `PLR-006`, `PLR-008`–`009`, `PLR-012`, `PLR-015`, `PLR-018`, `FR-037`–`038`, `DXR-001`, `RCR-008`, `NFR-011`, `NFR-018`, `NFR-025`. |
| **Decisions and Unresolved Assumptions** | `Officially Supported (VERIFIED)` remains `NONE`; all targeted Web/Native/browser pairs await Phase 05–07 packed `.tgz` CI smoke validation (`TEST_PENDING`). |
| **Traceability** | `Q-001`, `Q-011`, `Q-012` -> `EVRA-ADR-002` `v1.4.1` -> `P257-FND-001` -> **`ACCEPT`** recommendation with mandatory CI gates. |
| **Review Requirements** | Record explicit Maintainer (`Ezhil`) decision (`ACCEPT` / `REVISE` / `REJECT`) in [37-ADR-MAINTAINER-DECISION-REGISTER.md](../37-ADR-MAINTAINER-DECISION-REGISTER.md). |

---

## 1. Critical Technical Assessment (`EVRA-ADR-002` `v1.4.1`)

| Review Dimension | Assessment Result | Verification Notes |
|---|---|---|
| **Web vs. Core Peers (`React 18/19`)** | `COHERENT` | `react` & `react-dom: ^18.2.0 \|\| ^19.0.0` guarantees `useId()` (`>=18.0`); `@evra-ui/core` cleanly stays DOM/RN-free. |
| **Native vs. Expo Cell Separation** | `COHERENT` | `@evra-ui/native` restricts peers to `react: ^18.2.0` + bounded `react-native: >=0.74.0 <0.78.0`, explicitly splitting Bare RN CLI (`0.74–0.77`) from `Expo 51` (`RN 0.74`) and `Expo 52` (`RN 0.76`), while treating `RN 0.78+`/`Expo 53+` (`React 19`) strictly as `UNVERIFIED`. |
| **Next.js `14` vs. `15` & Engines** | `COHERENT` | Separates `Next 14 (R18)` from `Next 15 (R18 Pages / R19 App)` and independently gates `Chromium`, `Firefox`, and `WebKit` via Playwright Gate 3 (`PLR-003`, `WCAG 2.2 AA`). |
| **`@evra-ui/icons` Single Manifest** | `COHERENT` | Resolves `P253-FND-001`: declares `"react": "^18.2.0 \|\| ^19.0.0"` + `"react-native-svg": ">=15.0.0"` (`optional: true` via `peerDependenciesMeta`), with zero mandatory `react-dom` or `react-native` root peers. |
| **Web-First `"."` Exports & `./native`** | `COHERENT` | Synchronized identically with `ADR-009` `v1.5.0`: **`"browser"` -> `"react-native"` -> `"import"` -> `"require"` -> `"default"`**, explicit `"./native"`, legacy fallback fields, and explicit caveat for legacy Metro Web (`packageExports: false`) requiring platform-specific `resolverMainFields` (`['browser', 'module', 'main']`) or `*.web.*`. |
| **Support Honesty & Promotion** | `STRICTLY_BOUNDED` | **`Officially Supported (VERIFIED) = NONE`**; Strict-ESM Edge = `UNVERIFIED`; per-cell promotion strictly gated by all `4` CI promotion gates (`SMK-01`–`11` + Gate 3 browser/RN + `RCR-008` log). |

## 2. Findings Recorded

### Finding `P257-FND-001`
* **Finding ID:** `P257-FND-001`
* **Affected ADR & Section:** `EVRA-ADR-002` `v1.4.1`, Sec. 4.2 (`Single-Manifest Cross-Platform Icons Contract`) & Sec. 8 (`Disadvantages` — `GAP-002`)
* **Severity:** **`LOW`** *(Non-blocking operational dependency on Phase 05–06 monorepo CI)*
* **Exact Evidence:** Sec. 4.2 (`L42`) states that `peerDependenciesMeta` `optional: true` omits `react-native-svg` on standalone Web installs, while noting in Sec. 8 (`L68`) that `"Mixed Web (React 19) + Native (React 18) monorepo workspaces using @evra-ui/icons require pnpm non-hoisted isolation and dedicated CI verification (GAP-002)."`
* **Technical Explanation:** In pnpm/Yarn monorepos sharing one lockfile between a Next.js (`React 19`) app and an Expo (`React 18`) app importing `@evra-ui/icons`, permissive `"react": "^18.2.0 || ^19.0.0"` could cause package managers with relaxed hoisting settings to link a single `@evra-ui/icons` copy to the wrong workspace `react` instance unless `shamefully-hoist=false` / strict per-app peer isolation isolates resolved `.pnpm` virtual store entries cleanly.
* **Impact on EVRA UI:** Zero architectural defect inside `ADR-002`; affects monorepo consumer CI coverage completeness in Phases 05–06.
* **Required Correction:** None blocking for Phase 02 acceptance. Downstream Phase 05–06 `SMK-10`/`11` & workspace verification fixtures should include a dual-React (`React 19` Web + `React 18` Native) `@evra-ui/icons` consumer workspace check alongside isolated Web-only and Native-only installs.
* **Implementation Testing Necessary:** **Yes (`TEST_PENDING`)** — `SMK-01`–`11` tarball installs, Web zero-RN check, Native zero-DOM check, plus mixed-React monorepo check.
* **Recommended Maintainer Decision:** **`ACCEPT` `EVRA-ADR-002` (`v1.4.1`)**.

## 3. Formal Maintainer Recommendation
* **Recommendation:** **`ACCEPT`** (`EVRA-ADR-002` `v1.4.1`), subject to preserving `Officially Supported (VERIFIED) = NONE` and binding Per-Cell 4-Gate CI Smoke verification (`SMK-01`–`11`, `RCR-008`) as mandatory downstream gates before any version claims are published.
