# Native Platform Architecture

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-046` |
| **Title** | Native Platform Architecture |
| **Version** | `1.6.0` |
| **Status** | `APPROVED` |
| **Owner** | Native Platform Architect |
| **Reviewer** | Maintainer (`Ezhil` — Approved `2026-12-17`) |
| **Created Date** | `2026-12-16` |
| **Updated Date** | `2026-12-17` |
| **Purpose** | Define EVRA UI's React Native and Expo runtime architecture, host primitives, touch/press interaction adapters, native accessibility integration, `StyleSheet` theme resolution, iOS/Android platform adaptations, and Metro compatibility rules. |
| **Scope** | `@evra-ui/native/headless` *(Recommended 7-pkg subpath; or `@evra-ui/headless-native`)*, `@evra-ui/native`, and native entry points of `@evra-ui/icons` (`Q-001`, `Q-012`, `Q-015`, `CON-008`). |
| **Related Documents** | [04-ARCHITECTURE-BASELINE.md](../00-overview/04-ARCHITECTURE-BASELINE.md), [06-PACKAGE-ARCHITECTURE.md](./06-PACKAGE-ARCHITECTURE.md), [09-WEB-PLATFORM-ARCHITECTURE.md](./09-WEB-PLATFORM-ARCHITECTURE.md), [13-STYLING-ARCHITECTURE.md](./13-STYLING-ARCHITECTURE.md), [16-ACCESSIBILITY-ARCHITECTURE.md](./16-ACCESSIBILITY-ARCHITECTURE.md), [ADR-002](./adr/ADR-002-runtime-compatibility-floors-and-peer-dependencies.md), [ADR-005](./adr/ADR-005-native-styling-and-theme-resolution-engine.md) |
| **Related Requirements** | `FR-006`, `FR-012`, `FR-022`–`FR-024`, `FR-027`, `FR-032`, `FR-034`, `FR-036`, `CBR-010`, `TSR-009`, `TSR-016` (`PROPOSED`), `NFR-002`, `PLR-008`–`PLR-013`, `A11Y-012`–`A11Y-016`, `A11Y-017` (`PROPOSED`), `A11Y-018`–`A11Y-020` |

---

## 1. Native Layer Architecture Diagram

```mermaid
flowchart TB
    APP["React Native / Expo Consumer App (iOS and Android via Metro)"] --> PUB["@evra-ui/native (Zero DOM / Zero CSS)"]
    PUB --> COMP["Native Styled Components (Tier 1 / Tier 2 / Tier 3)"]
    PUB --> PROV["Native ThemeProvider + LRU StyleSheet Resolver"]
    COMP --> HN["@evra-ui/native/headless subpath (or standalone headless-native)"]
    COMP --> PROV
    HN --> CORE["@evra-ui/core (Shared Contracts and State Models)"]
    PROV --> THM["@evra-ui/theme + @evra-ui/tokens"]
```

---

## 2. Targeted React Native & Expo Design Boundaries (`COR-002`, `ADR-002` `v1.4.1` & `ADR-009` `v1.5.0` `ACCEPTED`)

*(Note: Native `@evra-ui/native` targets `react: ^18.2.0` + bounded `react-native: >=0.74.0 <0.78.0`, distinguishing **bare/raw React Native CLI (`0.74`–`0.77`)** from **Expo SDK `51` (`RN 0.74`) & `52` (`RN 0.76`)**, while unified `@evra-ui/icons` declares `react: "^18.2.0 || ^19.0.0"` + optional `react-native-svg >=15.0.0` via `peerDependenciesMeta` [`0` hard `react-native` peer]. `RN 0.78+`/`Expo 53+` [`React 19`] remain `Unverified`, and **`0` combinations are Officially Supported (`Verified = NONE`)** until per-cell `apps/expo-demo` & bare-RN Metro smoke builds pass per `EVRA-ADR-002` `v1.4.1`. Mixed Web `React 19` + Native `React 18` monorepos use `pnpm` `shamefully-hoist=false` isolation.)*

1. **Standard Host Primitives Only:** Native components compose standard React Native primitives (`View`, `Text`, `Pressable`, `TextInput`, `ScrollView`, `Modal`, `AccessibilityInfo`) rather than web DOM wrappers (`<div>`, `<button>`) or proprietary native bridges (`PLR-008`).
2. **Targeted Expo Managed Workflow Alignment (`CON-008`, `FR-038`):** Zero custom Swift, Kotlin, Objective-C, or C++ native modules are planned for core EVRA UI components (`PLR-009`). Optional vector rendering in `@evra-ui/icons` isolates `react-native-svg` (declared optional peer via `peerDependenciesMeta`, consumer-supplied rather than bundled) behind `@evra-ui/icons/native`.
3. **Metro Resolution & Legacy Fallback Design (`PLR-012`, `FND-002`, `P255-FND-006`):** Standard Metro with `unstable_enablePackageExports: false` evaluates `resolverMainFields: ['react-native', 'browser', 'main']` and ignores top-level `"module"`. Therefore `@evra-ui/native` points **both** root `"react-native"` and `"main"` to compiled RN CJS builds and orders `"exports"` conditions **`"react-native"` -> `"require"` -> `"import"` -> `"default"`**, whereas dual-target `@evra-ui/icons` `"."` orders Web-first **`"browser"` -> `"react-native"` -> `"import"` -> `"require"` -> `"default"`** (legacy Metro `packageExports: false` Web apps override `resolverMainFields` or use `*.web.*`; each entry supplies format-native `"types"` per `ADR-009` `v1.5.0`; `SMK-10`/`11` `TEST_PENDING`).

---

## 3. Native Interaction, Accessibility & Rendering Adaptations (`@evra-ui/native/headless` & `@evra-ui/native`)

* **Touch & Press Lifecycle (`FR-012`, `PLR-010`):** Built directly atop `Pressable`, tracking `pressed` visual states via resolved `StyleSheet` rules, suppressing `onPress` when `disabled` or `loading` (`FR-010`), and exposing native touch feedback without attempting browser `:hover` simulation (`EVRA-DOC-005` Sec. 3.4).
* **Touch Target Geometry (`A11Y-016`):** Separates compact visual element styling from interactive hit area using React Native `hitSlop` expansion to reach `>= 44x44 pt` (iOS HIG) and `>= 48x48 dp` (Android Material) where surrounding layout spacing permits.
* **Native Overlay & Dismissal (`FR-022`–`023`):** Uses React Native `Modal` (plus backdrop `Pressable` and Android hardware back `onRequestClose`), exposing `accessibilityViewIsModal` on iOS (`A11Y-017` remains `PROPOSED` in Phase 01 pending external keyboard/switch matrix approval) rather than web focus-trapping loops.
* **VoiceOver & TalkBack Wiring (`A11Y-012`–`015`, `A11Y-020`):** Maps shared semantic state cleanly onto `accessible`, `accessibilityRole`, `accessibilityLabel`, `accessibilityHint`, `accessibilityState`, and `AccessibilityInfo.announceForAccessibility()` / Android `accessibilityLiveRegion`.
* **Yoga Flexbox & Text Rules (`FR-027`, `PLR-013`, `A11Y-018`):** All text strings render strictly inside `<Text>` primitives with `allowFontScaling` preserved (never hardcoded `false`), elastic flex containers that do not clip scaled text, and documented iOS `shadow*` vs. Android `elevation` mappings (`TSR-014`).

---

## 4. 14-Case Bijective Canonical Structural `StyleSheet` & Cache Strategy (`COR-005`, `NFR-002`, `TSR-009`, `ADR-005` `ACCEPTED` `v1.5.0`)

* Static non-themed structural rules compile once via `StyleSheet.create(...)` at module scope.
* Theme-derived styles resolve inside `@evra-ui/native` using **14-case bijective canonical sorted-key serialization** (`serializeThemeKey()` computed in `@evra-ui/theme` — preserving array order, normalizing `-0`/`0`, omitting `undefined` object properties ONLY, throwing synchronous **`TypeError`** on BOTH sparse array holes `!(i in arr)` and dense `undefined` elements `[1, undefined, 2]`, plus functions/`Symbol`/`bigint`/`NaN`/`Infinity`/cycles per `6`-case array spec) across a two-level cache: (a) a **pinned non-evicting base map** for default `light`/`dark` themes, and (b) a **bounded per-component LRU `Map<string, StyleSheetStyles>`** (default cap `16`) keyed unambiguously by `JSON.stringify([themeCacheKey, variant, size, !!disabled, !!pressed])` (with retained semantic equality if any hashed index is added) plus dev `Object.freeze` checks. Native `@evra-ui/native` exposes zero Web `display: contents` fallback; `NFR-002` frame & RN style-ID profiling remains `TARGET_PENDING` (`DEC-P1-002`, `DVG-007`).

---

## 5. Native Testing Requirements (`NFR-028`, `DTR-010`–`013`)

Every interactive native component runs:
* React Native Testing Library (`RNTL`) unit/interaction assertions covering `onPress`, `disabled`/`loading` suppression, `ref` forwarding to host primitives (`CBR-010`), and `AccessibilityInfo` cleanup (`A11Y-019`).
* Expo Metro bundling smoke verification (`apps/expo-demo`) proving zero DOM/CSS module leaks (`DTR-013`).
