# Testing Architecture

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-055` |
| **Title** | Testing Architecture |
| **Version** | `1.1.1` |
| **Status** | `APPROVED` |
| **Owner** | QA & Verification Architect |
| **Reviewer** | Maintainer (`Ezhil` — Approved `2026-12-17`) |
| **Created Date** | `2026-12-16` |
| **Updated Date** | `2026-12-17` |
| **Purpose** | Define EVRA UI's proportional multi-layer testing architecture spanning shared Node unit suites, Web DOM/Playwright/a11y testing, Native RNTL/Expo checks, TypeScript type tests, package export/pack checks, and `TARGET_PENDING` benchmark calibration governance (`DEC-P1-002`). |
| **Scope** | Verification layers across all workspace packages and CI gates (`Q-006`, `Q-017`, `DEC-P1-002`, `ADR-010` `ACCEPTED`); test tooling stack ratified in `EVRA-ADR-010`, while downstream Phase 05–06 harnesses & `DEC-P1-002` thresholds remain pending execution. |
| **Related Documents** | [08-NON-FUNCTIONAL-REQUIREMENTS.md](../01-requirements/08-NON-FUNCTIONAL-REQUIREMENTS.md), [12-DOCUMENTATION-AND-TESTING-REQUIREMENTS.md](../01-requirements/12-DOCUMENTATION-AND-TESTING-REQUIREMENTS.md), [11-SELECTIVE-HYBRID-COMPONENT-ARCHITECTURE.md](./11-SELECTIVE-HYBRID-COMPONENT-ARCHITECTURE.md), [16-ACCESSIBILITY-ARCHITECTURE.md](./16-ACCESSIBILITY-ARCHITECTURE.md), [ADR-010](./adr/ADR-010-testing-documentation-and-ci-verification-architecture.md) |
| **Related Requirements** | `NFR-001`–`NFR-003`, `NFR-005`, `NFR-012`, `NFR-025`–`NFR-028`, `PLR-001`–`PLR-015`, `DXR-003`–`004`, `DTR-008`–`DTR-014`, `RCR-007`–`009` |

---

## 1. Multi-Layer Testing Pyramid

```mermaid
flowchart BT
    L1["Layer 1: Static Type, Lint & Graph Checks (tsc --noEmit, skipLibCheck: false, ESLint Boundaries, Contrast Math)"]
    L2["Layer 2: Pure Node Unit Tests (@evra-ui/tokens, @evra-ui/theme, @evra-ui/core — Zero DOM / Zero RN)"]
    L3["Layer 3: Component Render & Interaction Tests (Web RTL + user-event / Native RNTL — Tier-Proportional)"]
    L4["Layer 4: Accessibility Assertions & Audits (axe-core Web + WCAG 2.2 AA Checks + RN A11y Props + Manual Screen Readers)"]
    L5["Layer 5: Cross-Platform Consumer & Bundler Smoke Tests (Playwright Next.js SSR/App Router, Expo Metro, Plain JS/TS Tarballs)"]

    L5 --> L4
    L4 --> L3
    L3 --> L2
    L2 --> L1
```

---

## 2. Testing Layer Matrix (`DTR-008`–`DTR-014`, `Q-017` — `EVRA-ADR-010` `ACCEPTED`)

| Test Type | Target Scope | Selected Tooling (`ADR-010` `ACCEPTED`) | Key Invariants Verified |
|---|---|---|---|
| **1. Pure Shared Unit (`DTR-009`, `NFR-027`)** | `tokens`, `theme`, `core` state/math | `Vitest` (Node environment, zero `jsdom`) | StrictMode double-render determinism (`NFR-003`), controlled/uncontrolled mode diagnostics (`CBR-003`), `createTheme` merge, contrast math (`A11Y-009`) |
| **2. Type-Level (`NFR-025`, `CBR-016`)** | Public `.d.ts` exports & props | `tsc --noEmit` (`strict: true`, `skipLibCheck: false`) + Vitest `expectTypeOf` | Web types reject RN props & vice versa (`FR-006`), generic inference (`CBR-016` `PROPOSED`), JSDoc hover preservation (`DXR-005`) |
| **3. Web Component & Interaction (`DTR-010`)** | `@evra-ui/headless-web`, `@evra-ui/react` | `Vitest` (`jsdom`) + `@testing-library/react` + `@testing-library/user-event` | Click/keyboard activation, `FocusScope` trap/restore (`FR-035`), `Escape`/outside dismissal (`FR-022`), `ref` forwarding (`CBR-009`), SSR render (`PLR-004`) |
| **4. Native Component (`DTR-010`, `PLR-010`)** | `@evra-ui/native/headless`, `@evra-ui/native` | `Jest` (`jest-expo` / RN preset) + `@testing-library/react-native` | `Pressable` disabled/loading suppression (`FR-010`), `StyleSheet` caching (`TSR-009`), `allowFontScaling` (`A11Y-018`), `AccessibilityInfo` cleanup (`A11Y-019`) |
| **5. Accessibility (`DTR-011`, `DEC-P1-001`)** | Interactive Web & Native UI | `vitest-axe` (`axe-core`) + Playwright target-size/focus checks + Manual NVDA/VoiceOver/TalkBack checklists | Zero critical/serious `axe` violations, `WCAG 2.2 AA` checks (`2.4.11`/`2.5.8`), RN `accessibilityRole`/`State`/`Label`/`hitSlop` |
| **6. Visual Regression (`DTR-012` `PROPOSED`)** | Styled variant matrices | `Playwright` component/story screenshots (optional Phase 06 activation) | Distinct light/dark & state diffs (`hover`, `focused`, `pressed`, `disabled`, `loading` — `NFR-022`) |
| **7. Package Export & Integration (`DTR-013`, `RCR-007`)** | Packed tarballs & apps | `pnpm pack` dry-run + `attw` (`@arethetypeswrong/cli`) + Next.js & Expo CI demo apps | Dual ESM/CJS exports (`Q-013`), Next.js RSC `'use client'` hydration (`PLR-005`–`006`), Expo Metro resolution (`PLR-012`), plain `.js` consumer (`PLR-015`) |
| **8. Build & Security (`NFR-005`, `NFR-013`–`014`)** | Monorepo workspace | ESLint boundary rules + `pnpm audit` + SPDX license checker (`Q-009`) | Zero circular deps, zero unsafe HTML/`eval`, zero unapproved licenses |

---

## 3. Proportionality by Hybrid Classification (`DTR-008`)

* **`STYLED_ONLY`:** Runs type checks, token contrast, render/variant props, `allowFontScaling` (Native), and optional visual regression — **does not** require complex keyboard navigation harnesses.
* **`STYLED_WITH_BASIC_BEHAVIOR`:** Adds press/click activation, `disabled`/`loading` suppression, `ref` forwarding, accessible names (`FR-036`), and `:focus-visible`/touch-target assertions.
* **`HEADLESS_AND_STYLED`:** Runs full stack including pure Node state-hook unit suites, roving keyboard/ARIA/focus-restore tests, overlay dismissal tests, automated `axe-core` + RNTL checks, and manual screen-reader verification.

---

## 4. Benchmark & Coverage `TARGET_PENDING` Enforcement (`DEC-P1-002` `APPROVED`)

Per maintainer decision **`DEC-P1-002`**, Phase 02 establishes **zero** invented numeric coverage percentages or render-time/bundle thresholds. Any of the 8 `TARGET_PENDING` metrics (`NFR-001`, `002`, `009`, `015`–`017`, `027`, `DTR-009`) becomes a blocking CI gate only after a Phase 05/06 **baseline benchmark PR** records actual measurements under documented conditions and receives Maintainer/Lead approval.
