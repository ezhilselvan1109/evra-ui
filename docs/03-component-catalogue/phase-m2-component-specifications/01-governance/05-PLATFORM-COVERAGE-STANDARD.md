# EVRA UI — Platform Coverage & Separation Standard (`Web` vs. `Native` vs. `Shared`)

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-151` |
| **Title** | EVRA UI — Platform Coverage & Separation Standard (`Web` vs. `Native` vs. `Shared`) |
| **Version** | `1.0.0` |
| **Status** | `APPROVED` |
| **Approved Date** | `2026-12-17` |
| **Approved By** | `Ezhil` *(Maintainer — `DEC-P3-M2-005` `APPROVED`)* |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Software Architect & Cross-Platform Lead |
| **Reviewer** | Maintainer (`Ezhil` — Approved `2026-12-17`) |
| **Purpose** | Define EVRA UI's four authoritative platform coverage classifications (`SHARED_CONTRACT_WEB_NATIVE`, `WEB_PRIMARY_NATIVE_ADAPTED`, `WEB_ONLY`, `NATIVE_ONLY`), enforce strict Web/Native/Shared boundary matrices, and preserve styling, accessibility, compatibility, and release-wave invariants. |
| **Scope** | Applies across all canonical components in `M2.2`–`M2.12`, governed by `EVRA-ADR-001`–`011` and `DEC-P3-M1-003`. |
| **Related Documents** | [09-WEB-PLATFORM-ARCHITECTURE.md](../../../02-architecture/09-WEB-PLATFORM-ARCHITECTURE.md), [10-NATIVE-PLATFORM-ARCHITECTURE.md](../../../02-architecture/10-NATIVE-PLATFORM-ARCHITECTURE.md), [04-ARCHITECTURE-CLASSIFICATION-STANDARD.md](./04-ARCHITECTURE-CLASSIFICATION-STANDARD.md), [04-M1-2-Q021-RESOLUTION.md](../../phase-m1-2-ratification/04-M1-2-Q021-RESOLUTION.md) |
| **Source References** | M2 Section 4.3–4.5 & Section 7; `EVRA-ADR-002`–`009`; `EVRA-DOC-045`–`046`, `048`–`052`. |

---

## 1. Platform Coverage Classifications (Orthogonal to `ADR-003` Tiers)

Every `EVRA-COMP-NNN` specification receives **exactly one** platform coverage label describing runtime surface scope—distinct from its `ADR-003` architectural complexity tier:

1. **`SHARED_CONTRACT_WEB_NATIVE`:** Shared platform-independent concepts, visual tokens, and state models in `@evra-ui/core`/`tokens`/`theme`, backed by separate idiomatic Web (`@evra-ui/react` + `@evra-ui/headless-web`) and Native (`@evra-ui/native` + `@evra-ui/native/headless`) implementations (e.g., `Button`, `Typography`, `Box`, `Input`, `Checkbox`, `Dialog`, `ThemeProvider`).
2. **`WEB_PRIMARY_NATIVE_ADAPTED`:** Capabilities whose primary ergonomics originate in Web browsers (hover cards, HTML `<table>`, desktop draggable panes, `Cmd/Ctrl+K`, drag-drop zones) paired with explicitly adapted Expo/RN patterns (agenda/card fallbacks, bottom sheets, press/button pickers or info triggers — never fake `:hover` simulation or prohibited C++/Swift modules per `CON-008`) (e.g., `DataTable`, `Dropzone`, `SplitPane`, `CommandPalette`, `Tooltip`, `EventCalendar`).
3. **`WEB_ONLY`:** Genuinely DOM/browser-exclusive primitives lacking React Native equivalents (e.g., Web-only keyboard `SkipLink`, SSR root theme init helpers `getRootThemeProps`/`ThemeInitScript`, `ClientOnly`).
4. **`NATIVE_ONLY`:** Genuinely React Native / mobile OS-exclusive primitives where no meaningful Web counterpart exists (to be evaluated explicitly in `M2.2`).

*(**Non-Confusion Rule:** Platform coverage [`SHARED_CONTRACT_WEB_NATIVE`, `WEB_PRIMARY_NATIVE_ADAPTED`, `WEB_ONLY`, `NATIVE_ONLY`] MUST NOT be substituted for `ADR-003` architecture classification [`STYLED_ONLY`, `STYLED_WITH_BASIC_BEHAVIOR`, `HEADLESS_AND_STYLED`].)*

---

## 2. Mandatory Six-Concern Platform Matrix (Required in Every Spec)

**A shared contract NEVER implies a shared runtime implementation.** Every component spec documents explicit differences across all six rows:

| Concern | Shared Foundation | Web Platform | Native Platform |
|---|---|---|---|
| **Public contract** | Platform-agnostic TypeScript unions, `Variant`/`Size`/`Color`, state interfaces (`@evra-ui/core`) | HTML element attributes, `className`, `onClick` activation (`ADR-007`), bounded trigger polymorphism (`render`/`asChild`) | React Native `ViewProps`/`PressableProps`/`TextInputProps`, `style`, `onPress` activation (`ADR-007`) |
| **State model** | Pure reducers & `useControllableState` (`value`/`open`/`default*`), `0` DOM/RN imports (`ADR-001`) | DOM binding + Next.js RSC `./server` vs `'use client'` split (`ADR-009`) | Native state binding compatible with React `^18.2.0` & Metro (`ADR-002`) |
| **Interaction** | Abstract state transitions, `disabled`/`loading` gating (`FR-010`), clamping algorithms | Pointer, `:hover`, keyboard keys, `FocusScope` trap/restore, `Portal`, outside click (`ADR-008`) | Touch `Pressable`, `hitSlop`, RN `Modal`, Android `onRequestClose`, gesture + button alts (`CON-008`) |
| **Accessibility** | Semantic role intent, accessible label obligations (`FR-036`), contrast defaults (`ADR-006`) | `WCAG 2.2 AA` (`SC 2.4.11` scroll offsets, `2.5.7` click/key alts, `2.5.8` `24px` bounds), WAI-ARIA, `:focus-visible` (`ADR-008`) | `accessible`, `accessibilityRole`/`State`/`Label`/`Hint`, `hitSlop >= 44pt/48dp`, `allowFontScaling`, `AccessibilityInfo` (`A11Y-018`, `020`) |
| **Styling** | Layer 1–2 design tokens (`@evra-ui/tokens`), light/dark schema & contrast check (`@evra-ui/theme`, `ADR-006`) | Compiled CSS Modules + `--evra-<comp>-*` Layer 3 CSS Variables inside `@layer evra` (`ADR-004`, zero CSS-in-JS/`sx`) | Static `StyleSheet.create` + 14-case canonical `themeCacheKey` JSON tuple LRU (`ADR-005`, iOS `shadow*`/Android `elevation`) |
| **Testing** | Pure Node / React StrictMode logic & unit checks (`Vitest`, `NFR-003`) | `Vitest` + `RTL` + `vitest-axe` + `Playwright` (`SC 2.4.11`, `2.5.8`, `nextjs-demo` SSR) (`ADR-010`) | `Jest` (`jest-expo`) + `RNTL` + `expo-demo` Metro smoke (`ADR-010`) |

---

## 3. Preserved Technical, Compatibility & Priority Invariants

* **Technology Baseline:** TypeScript source with JS+TS consumer builds (`pnpm`, Turborepo, React, Next.js, React Native, Expo). **Tailwind, CSS-in-JS, and runtime `sx` props are banned.**
* **Compatibility Claims (`ADR-002` `v1.4.1`, `ADR-009` `v1.5.0`):** Specifications must **never** claim any runtime cell as `VERIFIED` (`Officially Supported = NONE`; `Strict-ESM Edge = UNVERIFIED` pending downstream `SMK-01`–`12` CI runs).
* **Heavy-Widget Priority Boundary (`DEC-P3-M1-003` / `Q-021`):** Specifying a specialized or heavy component (e.g., `DataTable`, `ChartTooltip`, `EventCalendar`, `FileUpload`, `RichTextEditor`) in M2 establishes its engineering contract **without implying Wave-1 implementation or release commitment**.
