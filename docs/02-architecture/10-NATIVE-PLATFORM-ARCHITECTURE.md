# Native Platform Architecture

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-046` |
| **Title** | Native Platform Architecture |
| **Version** | `1.1.0` |
| **Status** | `IN_REVIEW` |
| **Owner** | Native Platform Architect |
| **Reviewer** | Maintainer (Pending Review) |
| **Created Date** | `2026-12-16` |
| **Updated Date** | `2026-12-16` |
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

## 2. React Native & Expo Compatibility (`COR-002`, `PLR-008`, `PLR-009`, `PLR-012`, `CON-008`)

1. **Standard Host Primitives Only:** Native components compose standard React Native primitives (`View`, `Text`, `Pressable`, `TextInput`, `ScrollView`, `Modal`, `AccessibilityInfo`) rather than web DOM wrappers (`<div>`, `<button>`) or proprietary native bridges (`PLR-008`).
2. **Expo Managed Workflow Safe (`CON-008`, `FR-038`):** Zero custom Swift, Kotlin, Objective-C, or C++ native modules are required for core EVRA UI components (`PLR-009`). Optional vector rendering in `@evra-ui/icons` isolates `react-native-svg` (bundled by Expo managed SDKs and declared as an optional peer via `peerDependenciesMeta`) behind the `@evra-ui/icons/native` entry point.
3. **Metro Module Resolution & Legacy Fallback Safety (`PLR-012`, `FND-002`):** Because Expo SDK 51 / React Native 0.74 and Expo SDK 52 / React Native 0.76 keep Metro `unstable_enablePackageExports` disabled by default (`EVRA-ADR-009`), published packages declare **both** `"exports"` (including `"react-native"` / `"default"` conditions) **and** top-level legacy fields (`"main"`, `"module"`, `"types"`, `"react-native"` pointing to compiled `dist/` outputs) so Metro resolves native code cleanly with zero `.css` or DOM module leaks (`FR-039`, `PLR-017`).

---

## 3. Native Interaction, Accessibility & Rendering Adaptations (`@evra-ui/native/headless` & `@evra-ui/native`)

* **Touch & Press Lifecycle (`FR-012`, `PLR-010`):** Built directly atop `Pressable`, tracking `pressed` visual states via resolved `StyleSheet` rules, suppressing `onPress` when `disabled` or `loading` (`FR-010`), and exposing native touch feedback without attempting browser `:hover` simulation (`EVRA-DOC-005` Sec. 3.4).
* **Touch Target Geometry (`A11Y-016`):** Separates compact visual element styling from interactive hit area using React Native `hitSlop` expansion to reach `>= 44x44 pt` (iOS HIG) and `>= 48x48 dp` (Android Material) where surrounding layout spacing permits.
* **Native Overlay & Dismissal (`FR-022`–`023`):** Uses React Native `Modal` (plus backdrop `Pressable` and Android hardware back `onRequestClose`), exposing `accessibilityViewIsModal` on iOS (`A11Y-017` remains `PROPOSED` in Phase 01 pending external keyboard/switch matrix approval) rather than web focus-trapping loops.
* **VoiceOver & TalkBack Wiring (`A11Y-012`–`015`, `A11Y-020`):** Maps shared semantic state cleanly onto `accessible`, `accessibilityRole`, `accessibilityLabel`, `accessibilityHint`, `accessibilityState`, and `AccessibilityInfo.announceForAccessibility()` / Android `accessibilityLiveRegion`.
* **Yoga Flexbox & Text Rules (`FR-027`, `PLR-013`, `A11Y-018`):** All text strings render strictly inside `<Text>` primitives with `allowFontScaling` preserved (never hardcoded `false`), elastic flex containers that do not clip scaled text, and documented iOS `shadow*` vs. Android `elevation` mappings (`TSR-014`).

---

## 4. `StyleSheet` & Theme Caching Strategy (`COR-005`, `NFR-002`, `TSR-009`, `ADR-005`)

* Static non-themed structural rules compile once via `StyleSheet.create(...)` at module scope.
* Theme-derived styles resolve inside `@evra-ui/native` via a **bounded per-component LRU `Map<string, StyleSheetStyles>`** keyed by `themeCacheKey + variant/size/state` (generated structurally by `createTheme()` in `@evra-ui/theme`), avoiding per-render `StyleSheet` cloning on scrolling lists (`NFR-002`) AND eliminating WeakMap misses on inline theme objects while bounding custom theme cache growth (`TSR-006`, `TSR-016` `PROPOSED`).

---

## 5. Native Testing Requirements (`NFR-028`, `DTR-010`–`013`)

Every interactive native component runs:
* React Native Testing Library (`RNTL`) unit/interaction assertions covering `onPress`, `disabled`/`loading` suppression, `ref` forwarding to host primitives (`CBR-010`), and `AccessibilityInfo` cleanup (`A11Y-019`).
* Expo Metro bundling smoke verification (`apps/expo-demo`) proving zero DOM/CSS module leaks (`DTR-013`).
