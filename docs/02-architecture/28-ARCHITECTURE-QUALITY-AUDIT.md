# Architecture Quality Audit (Phase 02.1)

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-064` |
| **Title** | Architecture Quality Audit (Phase 02.1) |
| **Version** | `1.0.0` |
| **Status** | `IN_REVIEW` |
| **Owner** | Principal Technical Architecture Auditor |
| **Reviewer** | Maintainer (Pending Review) |
| **Created Date** | `2026-12-16` |
| **Updated Date** | `2026-12-16` |
| **Purpose** | Record independent, evidence-based technical audit findings (`FND-001`–`FND-013`) across Phase 02 system boundaries, package DAG, runtime compatibility, Web/Native designs, tokens/theming, component APIs, accessibility, build/distribution, testing, traceability, and security. |
| **Scope** | Full audit of `EVRA-DOC-037`–`062` and `EVRA-ADR-001`–`011` (`4b34440`) against Phase 00/01 baselines and external toolchain behavior (`2026-12-16`). |
| **Related Documents** | [27-PHASE-02-1-OVERVIEW.md](./27-PHASE-02-1-OVERVIEW.md), [29-ADR-REVIEW-AND-DECISION-MATRIX.md](./29-ADR-REVIEW-AND-DECISION-MATRIX.md), [30-ARCHITECTURE-RISK-AND-ISSUE-REGISTER.md](./30-ARCHITECTURE-RISK-AND-ISSUE-REGISTER.md), [31-PHASE-02-1-CORRECTION-PLAN.md](./31-PHASE-02-1-CORRECTION-PLAN.md), [32-PHASE-02-1-COMPLETION-AND-REVIEW-REPORT.md](./32-PHASE-02-1-COMPLETION-AND-REVIEW-REPORT.md) |
| **Related Requirements** | `FR-001`–`048`, `CBR-001`–`016`, `TSR-001`–`016`, `NFR-001`–`030`, `PLR-001`–`018`, `A11Y-001`–`020`, `DXR-001`–`014`, `DTR-001`–`014`, `RCR-001`–`010` |

---

## 1. Executive Summary & Baseline Compliance Assessment

* **Total Findings Identified:** `13` (`CRITICAL`: `0` | `HIGH`: `3` | `MEDIUM`: `7` | `LOW`: `2` | `INFO`: `1`).
* **Baseline Compliance Verdict:** Phase 02 preserves **100% of approved Phase 00 and Phase 01 baselines** (TypeScript, `pnpm` + `Turborepo`, React + Next.js, RN + Expo, CSS Modules + CSS Vars, RN `StyleSheet`, selective 3-tier Hybrid, `WCAG 2.2 Level AA` `DEC-P1-001`, `TARGET_PENDING` benchmark gate `DEC-P1-002`, `Q-005` Phase 03 M1 deferral, `0` unapproved code/manifest files).
* **Technical Readiness Verdict:** While conceptually sound, **`3` High** and **`7` Medium** design weaknesses across bundler/CSS/RSC execution, Metro `exports` fallback vs. React 18/19 peers, Web `ThemeProvider` DOM wrapper/layout impact, `@evra-ui/core -> theme` overcoupling, Native style caching fragility, ADR structural symmetry, and `23-` traceability descriptions MUST be remediated in **Phase 02.2** before Maintainer ADR approval.

---

## 2. Detailed Findings Register (`FND-001`–`FND-013`)

### `FND-001` — Build Tooling (`tsup`/esbuild), CSS Extraction & Next.js App Router Root Barrel Contradiction
* **Severity:** **`HIGH`**
* **Affected Documents & Exact Sections:** `EVRA-DOC-045` (Sec. 2), `EVRA-DOC-054` (Sec. 2.2–2.4), `EVRA-ADR-004` (Sec. 4 Opt B), `EVRA-ADR-009` (Sec. 4 Opt 2B & 3B)
* **Description & Evidence:**
  1. `EVRA-DOC-054` Sec. 2.3 recommends `"tsup (esbuild) or Rollup/Vite Library Mode"` with unbundled `preserveModules` chunks to preserve `"use client"` banners while `EVRA-ADR-004` / `EVRA-DOC-049` simultaneously require emitting deduplicated `dist/styles.css` plus per-component `@evra-ui/react/button.css` exports. Standard `tsup` (esbuild) splits modules differently from Rollup `preserveModules`, strips or hoists directives across bundled chunks unless configured strictly with multi-entry/Rollup plugins, and does not natively produce both unified deduplicated `styles.css` and per-component extracted CSS alongside hashed CSS Module class maps without Rollup/PostCSS integration.
  2. Furthermore, `EVRA-DOC-045` Sec. 2 states static `STYLED_ONLY` components remain Server Component safe while `EVRA-DOC-054` promotes a single `"."` root barrel re-exporting all components. Under Next.js App Router, bundling a root index that re-exports `'use client'` modules creates RSC boundary leakage or forces full client bundles unless entry modules are genuinely split (e.g., per-component subpaths / server-safe entry vs. client components with `preserveModules: true` + `rollup-plugin-preserve-directives`).
* **Impact:** High implementation failure risk when Phase 05 initializes Next.js App Router and CSS distribution pipelines (`PLR-002`, `PLR-005`, `TSR-008`).
* **Related Requirements:** `FR-037`, `FR-048`, `TSR-008`, `NFR-016` (`PROPOSED`), `PLR-002`, `PLR-005`, `DXR-002`, `RCR-007`
* **Recommended Correction:** Standardize `EVRA-ADR-009` on **Rollup / Vite Library Mode + `tsc --emitDeclarationOnly` + `postcss`** (or explicit split build: Rollup `preserveModules` with directive preservation for JS + PostCSS CSS-Module extractor for `styles.css` / component CSS) rather than ambiguous `tsup`, and formalize separate server-safe vs. client-component entry guarantees in `EVRA-DOC-045` & `054`.
* **Approval Implications:** Blocks final acceptance of `EVRA-ADR-004` and `EVRA-ADR-009` until clarified in Phase 02.2.
* **Validation Method:** Inspection of Phase 02.2 updated build/RSC boundary specs + downstream Phase 05 `apps/nextjs-demo` `next build` smoke check.

### `FND-002` — Expo SDK 51/52 Metro Default `exports` Limitation & React `18`/`19` Cross-Platform Peer Coupling
* **Severity:** **`HIGH`**
* **Affected Documents & Exact Sections:** `EVRA-ADR-002` (Sec. 4–5), `EVRA-ADR-009` (Sec. 4 Opt 3B), `EVRA-DOC-043` (Sec. 4), `EVRA-DOC-046` (Sec. 2), `EVRA-DOC-057` (Sec. 3)
* **Description & Evidence:**
  1. Official Expo / React Native ecosystem verification (`2026-12-16`) shows **Expo SDK 51 (`RN 0.74`)** and **Expo SDK 52 (`RN 0.76`, New Architecture default)** ship with Metro `resolver.unstable_enablePackageExports = false` **by default** (`opt-in`; package exports became default only later in SDK 53+). Relying strictly on `package.json` `"exports"` (`EVRA-DOC-043` Sec. 4) without defining legacy top-level `"main"`, `"module"`, and `"react-native"` fallback fields breaks default Expo SDK 51/52 apps and causes `@evra-ui/icons` to resolve Web `<svg>` entries instead of Native!
  2. `EVRA-ADR-002` proposes `React ^18.2.0 || ^19.0.0` alongside `RN >= 0.74.0` and `Expo >= 51` as one shared floor without noting package-scoped peer matrices: **Expo 51 (`RN 0.74`) runs React `18.2`/`18.3`**, **Next.js `14` runs React `18`**, while **Next.js `15` targets React `19` + Node `>= 20.9.0`**. Declaring `^19.0.0` indiscriminately inside `@evra-ui/native` peerDependencies misstates RN `0.74`/`0.76` React compatibility.
* **Impact:** Metro bundling errors on default Expo configurations (`PLR-009`, `PLR-012`) and misleading `peerDependencies` warnings.
* **Related Requirements:** `FR-038`–`039`, `NFR-011`, `PLR-001`–`002`, `PLR-008`–`009`, `PLR-012`, `PLR-017`–`018`, `DXR-001`, `RCR-007`–`008`
* **Recommended Correction:** Update `EVRA-ADR-009` & `EVRA-DOC-054` to mandate legacy fallback fields (`"main"`, `"module"`, `"types"`, and `"react-native"` on `@evra-ui/icons` / `@evra-ui/native`) alongside `"exports"`; update `EVRA-ADR-002` & `EVRA-DOC-057` with **platform-scoped peer ranges** (Web `@evra-ui/react`: `React ^18.2 || ^19.0`; Native `@evra-ui/native`: align React floor accurately to validated RN/Expo matrix tracks with `2026-12-16` external verification citations).
* **Approval Implications:** Requires Phase 02.2 update to `EVRA-ADR-002` and `EVRA-ADR-009` before Maintainer ratification.
* **Validation Method:** Inspection of `EVRA-ADR-002`/`009` fallback fields + downstream `apps/expo-demo` Metro bundle tests (both `unstable_enablePackageExports: false` and `true`).

### `FND-003` — Web `ThemeProvider` DOM `<div>` Wrapper Layout Interference, Unapproved `asChild` Reference & SSR Dark-Mode Hydration
* **Severity:** **`HIGH`**
* **Affected Documents & Exact Sections:** `EVRA-DOC-051` (Sec. 2.1), `EVRA-DOC-045` (Sec. 2–3), `EVRA-ADR-005` (Sec. 4 Opt C)
* **Description & Evidence:**
  1. `EVRA-DOC-051` Sec. 2.1 specifies Web `ThemeProvider` renders `<div data-evra-theme={resolved.mode} style={cssVarOverrides}>` around children *"or optional `asChild` container"*. A bare `<div>` inserted inside Flex/Grid parent-child trees breaks layout geometry (`flex: 1`, grid track placement), while silently referencing `asChild` leans on `CBR-011` which is still `PROPOSED` in Phase 01!
  2. Furthermore, `EVRA-DOC-051` Sec. 2.1 omits concrete guidance on how top-level SSR theme hydration aligns with consumer OS `prefers-color-scheme` or `<html>` `data-evra-theme` selectors without FOUC (`PLR-006`) or React hydration attribute mismatch warnings!
* **Impact:** Subtle CSS Flex/Grid regressions in consumer Web apps and potential SSR dark-mode flash/hydration warnings (`PLR-006`).
* **Related Requirements:** `FR-030`, `CBR-011` (`PROPOSED`), `TSR-004`, `TSR-006`–`007`, `PLR-005`–`006`
* **Recommended Correction:** Specify `display: contents` behavior (or root `<html>` / `targetElement` variable attachment for root theme providers vs. `style={{ display: "contents" }}` or scoped wrapper options with zero `asChild` dependency) cleanly inside `EVRA-DOC-051` & `EVRA-ADR-005`, and document safe pre-hydration SSR root attribute alignment (`PLR-006`).
* **Approval Implications:** High Web architectural issue requiring resolution in Phase 02.2.
* **Validation Method:** Architectural inspection in Phase 02.2 + Next.js SSR dark-mode hydration Playwright test in Phase 06.

### `FND-004` — Unnecessary `@evra-ui/core -> @evra-ui/theme` Coupling & Premature `@evra-ui/headless-native` Standalone Package Split
* **Severity:** **`MEDIUM`**
* **Affected Documents & Exact Sections:** `EVRA-DOC-042` (Sec. 2–3.5), `EVRA-DOC-043` (Sec. 1–2), `EVRA-ADR-001` (Sec. 4 Opt C)
* **Description & Evidence:**
  1. `EVRA-DOC-043` defines `tokens -> theme -> core -> headless-{web,native}`. Having `@evra-ui/core` (pure state models like `useControllableState`, clamping math, prop contracts) depend directly on `@evra-ui/theme` (`createTheme`, `defaultDarkTheme`) forces headless-only consumers (`@evra-ui/headless-web`!) to install theme-merging code they do not use, violating `NFR-018` minimalism!
  2. Splitting `@evra-ui/headless-native` into an 8th separate published npm package prematurely adds release/build/manifest cost when React Native already supplies native `Pressable`/`Modal` primitives and very few RN components justify standalone consumer-consumed headless packages compared to Web DOM (`PRN-003`).
* **Impact:** Unnecessary transitive weight on headless-web installs (`NFR-018`) and avoidable package complexity (`Section 7` overengineering check).
* **Related Requirements:** `FR-009`, `FR-040`, `NFR-005`, `NFR-018`
* **Recommended Correction:** Invert/prune `@evra-ui/core`'s dependency on `@evra-ui/theme` and `@evra-ui/tokens` (`core` has **zero** internal EVRA dependencies — `theme` may depend on `tokens` and optionally `core`, NOT `core -> theme`!); evaluate folding `headless-native` into a `./headless` subpath of `@evra-ui/native` (7-pkg topology) vs. keeping `8` packages explicitly in `EVRA-ADR-001` trade-offs.
* **Approval Implications:** Requires Maintainer choice during `ADR-001` review after Phase 02.2 updates `ADR-001` & `EVRA-DOC-042`/`043`.
* **Validation Method:** Acyclic dependency graph verification (`NFR-005`) + headless-web import tree-shaking check (`NFR-018`).

### `FND-005` — Fragile Native `WeakMap<ResolvedTheme, StyleSheet>` Identity Caching Premise
* **Severity:** **`MEDIUM`**
* **Affected Documents & Exact Sections:** `EVRA-DOC-046` (Sec. 4), `EVRA-DOC-051` (Sec. 2.2), `EVRA-ADR-005` (Sec. 4 Opt C)
* **Description & Evidence:** Native styling relies on `WeakMap<ResolvedTheme, StyleRecord>` keyed strictly on active `ThemeObject` reference equality. However, `ThemeProvider` accepts consumer `theme` props where passing inline `createTheme(...)` creates new object identities across renders, invalidating `WeakMap` hits cleanly and triggering eager `StyleSheet` recomputation of unused variants (`NFR-002`), while array merging `[resolved, variant, state, props.style]` still allocates tuple arrays per render.
* **Impact:** Weakens Native render optimization claim under real consumer usage.
* **Related Requirements:** `FR-032`, `TSR-009`, `NFR-002` (`TARGET_PENDING`)
* **Recommended Correction:** Replace overclaimed zero-allocation framing with **structural theme-key memoization (`useMemo` inside `ThemeProvider` + cached `StyleSheet.create` static styles + lightweight structural/LRU style cache per component state key)**, keeping numeric profiling explicitly `TARGET_PENDING` (`DEC-P1-002`).
* **Approval Implications:** Requires correction in `EVRA-DOC-046`, `051`, and `ADR-005` before Maintainer review.
* **Validation Method:** Architecture review + Phase 06 RN render profiling PR under `DEC-P1-002`.

### `FND-006` — `23-ARCHITECTURE-REQUIREMENTS-TRACEABILITY.md` Semantic Description Mismatches & Missing `FR-041` Module Augmentation Design
* **Severity:** **`MEDIUM`**
* **Affected Documents & Exact Sections:** `EVRA-DOC-059` (`FR-041`, `FR-042`, grouped `NFR`/`A11Y` rows), `EVRA-DOC-051` (missing `FR-041` TS augmentation)
* **Description & Evidence:** Independent row audit of `EVRA-DOC-059` uncovered that `FR-041` (`TypeScript Theme & Variant Augmentation`, `PROPOSED`) and `FR-042` (`Pure Behavioral Hook & Utility Export`, `PROPOSED`) were mapped to `"EVRA-DOC-047, 042, 050"` / `"Decoupled headless hooks (FR-040), icon package & motion/density tokens"` — completely misstating `FR-041`'s TypeScript module-augmentation concern (`SRC-002` L355) and omitting icons from dedicated icon docs/req rows; additionally, `EVRA-DOC-051` does not explain how module augmentation (`declare module "@evra-ui/theme"`) would integrate cleanly without breaking strict base theme types (`NFR-025`) if `FR-041` is later approved. Grouped rows across `NFR-007`–`010` and `A11Y-012`–`020` also hide per-requirement ownership nuance (`A11Y-017` `PROPOSED` vs. `A11Y-016` touch geometry).
* **Impact:** Breaks strict 1-to-1 architectural traceability truthfulness (`Section 18`) and leaves `FR-041` undesigned structurally.
* **Related Requirements:** `FR-041` (`PROPOSED`), `FR-042` (`PROPOSED`), `A11Y-016`, `A11Y-017` (`PROPOSED`), `NFR-007`–`010`
* **Recommended Correction:** Update `EVRA-DOC-059` rows for per-requirement precision (`FR-040`, `FR-041`, `FR-042`, `A11Y-012`–`020`, `NFR-001`–`030`) and add an explicit **`PROPOSED` `FR-041` TypeScript Augmentation hook design note** to `EVRA-DOC-051`.
* **Approval Implications:** Must be corrected in Phase 02.2 before Phase 02 approval (`AVA-007`).
* **Validation Method:** Row-by-row semantic check across all `186` entries of `EVRA-DOC-059`.

### `FND-007` — ADR Structural Deviation from Section 8 Template & Overclaimed `AVA-006` Validation Pass
* **Severity:** **`MEDIUM`**
* **Affected Documents & Exact Sections:** `EVRA-ADR-001`–`011` (all 11 files Sec. 7), `EVRA-DOC-060` (`AVA-006`)
* **Description & Evidence:** Phase 02 Sec. 8 specifies 18 explicit ADR elements including distinct **Advantages**, **Disadvantages**, **Alternatives Rejected**, and traceability links. All `11` authored ADRs merged `Advantages` and `Disadvantages` into one combined `## 7. Advantages & Disadvantages` heading without explicit numbered traceability sections (`15–17`), yet `EVRA-DOC-060` `AVA-006` marked `PASS` claiming complete structural and ADR verification prior to independent scrutiny.
* **Impact:** Weakens ADR reviewability and overstates validation rigor (`Section 26`).
* **Related Requirements:** `NFR-023`, `EVRA-DOC-008` Sec. 7.3
* **Recommended Correction:** Split `## 7. Advantages` and `## 8. Disadvantages` (renumbering Consequences / Alternatives Rejected / Traceability cleanly across `EVRA-ADR-001`–`011`) in Phase 02.2, and revise `EVRA-DOC-060` validation claims strictly to match verified facts.
* **Approval Implications:** Required in Phase 02.2 prior to final Maintainer review.
* **Validation Method:** Automated section check verifying all 18 required ADR elements across `EVRA-ADR-001`–`011`.

### `FND-008` — Unaddressed Dual-Package Hazard for React Contexts Under Dual ESM + CJS Output
* **Severity:** **`MEDIUM`**
* **Affected Documents & Exact Sections:** `EVRA-DOC-054` (Sec. 2.1), `EVRA-ADR-009` (Sec. 4 Opt 1B & Sec. 7)
* **Description & Evidence:** `EVRA-ADR-009` proposes Dual ESM (`.mjs`) and CommonJS (`.cjs`) across all `@evra-ui/*` packages, including `@evra-ui/react` and `@evra-ui/native` which export stateful React Contexts (`ThemeContext`, `DialogContext`). Standard dual emission risks Node/bundler dual-package hazards where one module loads `.mjs` and another loads `.cjs`, creating two incompatible `React.createContext` instances and causing `ThemeProvider` or compound sub-components (`CBR-012`) to fail silently!
* **Impact:** Subtle runtime Context mismatch bugs in hybrid monorepo/SSR/test stacks.
* **Related Requirements:** `TSR-006`, `CBR-012`, `PLR-012`, `PLR-015`, `RCR-007`
* **Recommended Correction:** Document dual-package hazard protection inside `EVRA-ADR-009` and `EVRA-DOC-054` (e.g., thin CJS wrapper re-exporting ESM state/context singletons or `exports` dual-hazard guardrails verified by `attw` / Node integration fixtures).
* **Approval Implications:** Must be added to `EVRA-ADR-009` in Phase 02.2.
* **Validation Method:** `EVRA-ADR-009` inspection + Phase 06 mixed ESM/CJS React Context integration fixture.

### `FND-009` — Duplicated Contrast-Utility Ownership & Layer-3 Component Token Diagram Contradiction
* **Severity:** **`MEDIUM`**
* **Affected Documents & Exact Sections:** `EVRA-DOC-042` (Sec. 3.1), `EVRA-DOC-044` (Sec. 3.3), `EVRA-DOC-050` (Sec. 1 Fig. 1), `EVRA-ADR-006` (Sec. 4 Opt C)
* **Description & Evidence:**
  1. `EVRA-DOC-042` Sec. 3.1 places `contrast-ratio assertions (A11Y-009)` in `@evra-ui/tokens` while `EVRA-DOC-044` Sec. 3.3 places contrast-ratio math across `@evra-ui/tokens` and `@evra-ui/theme` without naming one single authoritative implementation module.
  2. `EVRA-DOC-050` Sec. 1 Fig. 1 draws Layer-3 Component Tokens inside `@evra-ui/tokens` (`L3 --> Compiled to --evra-*`), contradicting `EVRA-ADR-006` Option C which places Layer-3 component vars locally inside `@evra-ui/react` / `@evra-ui/native` so core tokens remain stable across 50 categories (`NFR-007`).
* **Impact:** Ambiguous module ownership and contradictory token layering across docs.
* **Related Requirements:** `TSR-001`–`002`, `NFR-006`–`007`, `A11Y-009`
* **Recommended Correction:** Assign single runtime/shared contrast-math ownership (`@evra-ui/theme` OR build-only `tooling/` validator on `@evra-ui/tokens`), and fix `EVRA-DOC-050` Fig. 1 to explicitly locate Layer-3 component vars inside `@evra-ui/react` & `@evra-ui/native`.
* **Approval Implications:** Planned for Phase 02.2 documentation reconciliation.
* **Validation Method:** Cross-document inspection (`EVRA-DOC-042`, `044`, `050`, `ADR-006`).

### `FND-010` — Missing Package Edge Justifications (`devDependencies`, Optional `@evra-ui/icons` Fallback & `@types/react`)
* **Severity:** **`MEDIUM`**
* **Affected Documents & Exact Sections:** `EVRA-DOC-042` (Sec. 2 & 3.8), `EVRA-DOC-043` (Sec. 2), `EVRA-DOC-058` (Sec. 1)
* **Description & Evidence:** `EVRA-DOC-043` omits explicit edge-by-edge rationale separating `dependencies`, `peerDependencies`, `optional peerDependencies`, and `devDependencies` (`@types/react`, `@types/react-dom` type-only leakage prevention on pure TS consumers using `tsc`). Additionally, `@evra-ui/icons` declares an optional `react-native-svg` peer dependency without specifying graceful error behavior or Expo fallback rules if missing (`CBR-013`, `PLR-009`).
* **Impact:** Potential missing type declaration errors in TypeScript consumers (`NFR-025`) or uncaught native SVG dependency crashes.
* **Related Requirements:** `CBR-013`, `NFR-014`, `NFR-025`, `PLR-009`, `PLR-014`, `RCR-007`
* **Recommended Correction:** Add an explicit **Edge Justification & Dependency Classification Table** (`dependencies`, `peerDependencies`, `optionalDependencies`, `devDependencies`) to `EVRA-DOC-043` and define `@evra-ui/icons` `react-native-svg` requirement/diagnostic rules in `EVRA-DOC-042` Sec. 3.8.
* **Approval Implications:** Included in Phase 02.2 plan.
* **Validation Method:** Inspection of `EVRA-DOC-042`/`043` + Phase 05 `package.json` audit.

### `FND-011` — Accessibility Spec Gaps: WCAG 2.2 `2.5.8` Offset Exception, Focus-Obscured Owner & `A11Y-017` Test Split
* **Severity:** **`LOW`**
* **Affected Documents & Exact Sections:** `EVRA-DOC-052` (Sec. 3–5), `EVRA-ADR-008` (Sec. 4 Opt B)
* **Description & Evidence:** `EVRA-DOC-052` enforces `24x24 CSS px` target sizing (`WCAG 2.2 SC 2.5.8`) cleanly but omits documenting `2.5.8`'s 24 px spacing exception rule for compact inline/dense controls, omits specifying how EVRA-authored overlays/sticky toolbars avoid obscuring `:focus-visible` outlines (`SC 2.4.11`), and treats `A11Y-017` (`PROPOSED` Native hardware keyboard/switch support) alongside approved RN rules without marking its `PROPOSED` verification gate separately.
* **Impact:** Minor Phase 04 spec ambiguity when authoring interactive component tests.
* **Related Requirements:** `DEC-P1-001`, `A11Y-005`, `A11Y-016`, `A11Y-017` (`PROPOSED`), `DTR-011`
* **Recommended Correction:** Clarify `SC 2.5.8` spacing exception, sticky/overlay `2.4.11` guardrails, and `A11Y-017` `PROPOSED` status distinction in `EVRA-DOC-052` & `EVRA-ADR-008`.
* **Approval Implications:** Non-blocking minor update in Phase 02.2.
* **Validation Method:** Inspection of `EVRA-DOC-052` & `EVRA-ADR-008`.

### `FND-012` — Storybook vs. `apps/docs` MDX Portal Ambiguity & `@evra-ui/testing` Test-Ownership Sync
* **Severity:** **`LOW`**
* **Affected Documents & Exact Sections:** `EVRA-DOC-056` (Sec. 2 #4), `EVRA-DOC-041` (Sec. 2), `EVRA-ADR-010` (Sec. 4 Opt B)
* **Description & Evidence:** `EVRA-DOC-056` notes *"optional Storybook dev sandbox if added later without replacing `apps/docs`"* while `EVRA-DOC-041` omits `storybook-*` from `apps/` cleanly. Also, `DTR-012` (`Visual Regression`, `PROPOSED`) spans Playwright component screenshots vs. optional Storybook stories without single clean routing.
* **Impact:** Minor ambiguity for Phase 06 engineering process design.
* **Related Requirements:** `DTR-001`–`003`, `DTR-012` (`PROPOSED`), `DXR-006`–`007`
* **Recommended Correction:** State definitively in `EVRA-DOC-056` & `EVRA-ADR-010` that `apps/docs` + `apps/nextjs-demo` + `apps/expo-demo` comprise the core docs/verification apps, keeping Storybook strictly optional/excluded from required M1–M10 infrastructure unless separately justified.
* **Approval Implications:** Minor cleanup in Phase 02.2.
* **Validation Method:** Inspection of `EVRA-DOC-056` & `EVRA-ADR-010`.

### `FND-013` — Commit Provenance Alignment (`99a53ab` Baseline vs. `4b34440` Phase 02 Commit)
* **Severity:** **`INFO`**
* **Affected Documents & Exact Sections:** `EVRA-DOC-061` Sec. 1, `EVRA-DOC-037` Sec. 1
* **Description & Evidence:** `EVRA-DOC-037`–`062` accurately state their starting baseline `99a53abd5766088ead7dd8dfe65246c38af103be` (approved Phase 01), and the repository subsequently committed Phase 02 deliverables at `4b34440a6e95401fa6f23ae37602f355f5e768b3` (`docs: add phase 02 architecture documentation and ADRs`). Phase 02.1 records `4b34440` as the audited baseline without altering historical Phase 01 baseline citations.
* **Impact:** Informational provenance tracking only; `0` defect impact.
* **Related Requirements:** `EVRA-DOC-008` Sec. 9.2
* **Recommended Correction:** Reference `4b34440` consistently in `EVRA-DOC-063`–`068` and Phase 02.2 completion reports.
* **Approval Implications:** None.
* **Validation Method:** `git log -2 --oneline` & `git rev-parse HEAD` match.
