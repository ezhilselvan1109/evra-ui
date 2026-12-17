# Selective Hybrid Component Architecture

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-047` |
| **Title** | Selective Hybrid Component Architecture |
| **Version** | `1.1.1` |
| **Status** | `APPROVED` |
| **Owner** | UI Library Architect |
| **Reviewer** | Maintainer (`Ezhil` — Approved `2026-12-17`) |
| **Created Date** | `2026-12-16` |
| **Updated Date** | `2026-12-17` |
| **Purpose** | Define the selection rules, architectural responsibilities, API contracts, accessibility obligations, Web/Native implementation splits, testing strategies, and maintenance trade-offs across EVRA UI's three component tiers (`STYLED_ONLY`, `STYLED_WITH_BASIC_BEHAVIOR`, `HEADLESS_AND_STYLED`). |
| **Scope** | Component architecture classification framework applied during Phase 04 `EVRA-COMP-xxx` specifications without enumerating the 50 component categories (`Q-005`). |
| **Related Documents** | [04-ARCHITECTURE-BASELINE.md](../00-overview/04-ARCHITECTURE-BASELINE.md), [08-SHARED-FOUNDATION-ARCHITECTURE.md](./08-SHARED-FOUNDATION-ARCHITECTURE.md), [09-WEB-PLATFORM-ARCHITECTURE.md](./09-WEB-PLATFORM-ARCHITECTURE.md), [10-NATIVE-PLATFORM-ARCHITECTURE.md](./10-NATIVE-PLATFORM-ARCHITECTURE.md), [ADR-003](./adr/ADR-003-selective-hybrid-component-architecture.md) |
| **Related Requirements** | `FR-001`–`FR-003`, `FR-009`, `FR-040`, `CBR-001`–`CBR-015`, `NFR-007`–`NFR-008`, `DTR-001`, `DTR-008`, `DTR-010` |

---

## 1. Decision Tree Across the Three Approved Models

EVRA UI rejects forcing headless hooks onto every UI primitive (`EVRA-DOC-005` Sec. 4). During Phase 04 specification authoring (`EVRA-COMP-xxx`), every component receives **one** explicit classification based on behavioral complexity:

```mermaid
flowchart TD
    START["New Component Spec (Phase 04 EVRA-COMP-xxx)"] --> Q1{"Does the component manage non-trivial state, keyboard/focus traps, dismissal layers, or multi-part ARIA/accessibility coordination?"}
    Q1 -->|"Yes"| TIER3["Tier 3: HEADLESS_AND_STYLED"]
    Q1 -->|"No"| Q2{"Does it handle user input, simple trigger events, disabled/loading suppression, or basic local state?"}
    Q2 -->|"Yes"| TIER2["Tier 2: STYLED_WITH_BASIC_BEHAVIOR"]
    Q2 -->|"No"| TIER1["Tier 1: STYLED_ONLY"]
```

---

## 2. Detailed Comparison of the Three Tiers

| Dimension | `STYLED_ONLY` | `STYLED_WITH_BASIC_BEHAVIOR` | `HEADLESS_AND_STYLED` |
|---|---|---|---|
| **Behavioral Scope** | Visual layout, typography, surfaces, spacing driven purely by tokens/variants | Simple trigger/press activation, `disabled`/`loading` suppression, basic hover/pressed/focused feedback | Complex controlled/uncontrolled state, multi-part context, roving keyboard/focus traps, overlay portals & dismissal |
| **Public Headless Export?** | **No** (not justified) | **No** (behavior stays encapsulated in styled component + shared primitive helpers) | **Yes** (`@evra-ui/headless-web` & `@evra-ui/native/headless` subpath [or standalone `headless-native` per `ADR-001`] + styled shells in `react`/`native`) |
| **Shared State Model (`@evra-ui/core`)** | None required | Optional lightweight contracts (`InteractionState`, `ComponentSize`, `SemanticColor`) | Full platform-independent state reducer / `useControllableState` / collection indexing |
| **Web Implementation (`@evra-ui/react`)** | Semantic HTML + CSS Module; zero hooks where static (exported via Next.js RSC-safe `@evra-ui/react/server`!) | Client trigger component (`'use client'`) wrapping native `<button>`/`<a>`/`<input>` + `:focus-visible` CSS Module | `'use client'` compound/styled shell wrapping `@evra-ui/headless-web` (`FocusScope`, keyboard, ARIA) |
| **Native Implementation (`@evra-ui/native`)** | `<View>` / `<Text>` + LRU-cached `StyleSheet` (`allowFontScaling` preserved) | `<Pressable>` + `hitSlop` + `accessibilityRole`/`accessibilityState` + `StyleSheet` | Styled RN compound/overlay shell wrapping `@evra-ui/native/headless` (`Modal`, `onRequestClose`, `AccessibilityInfo`) |
| **Accessibility Obligations** | Contrast (`A11Y-009`), semantic headings/landmarks (`A11Y-001`), font scaling (`A11Y-018`) | Keyboard activation (`Enter`/`Space`), accessible names (`FR-036`), touch targets (`A11Y-016`), contrast | Full WAI-ARIA APG roles/states, focus trapping/restoration (`FR-035`), arrow navigation (`FR-018`), VoiceOver/TalkBack live state |
| **Testing Strategy (`DTR-008`)** | Render, variant/token props, contrast & snapshot/layout checks (no redundant keyboard harness) | Render + click/press + `disabled`/`loading` suppression + basic a11y + `ref` forwarding | Pure Node unit tests for shared state + DOM/RN interaction + keyboard/focus + `axe-core` + manual screen-reader checks |
| **Trade-offs** | Lowest bundle weight, simplest API, RSC compatible; not meant for consumer-driven state logic | Balanced DX & low maintenance; custom visual overhauls use tokens/`className`/`style` rather than headless swap | Maximum customization (`FR-040`) & strict accessibility reuse; highest design/test surface area |
| **Illustrative Examples** *(Not Final Catalogue)* | Structural `Box`/`Stack` layout wrappers, `Typography`, visual `Divider`, static `Badge`/`Surface` | Simple `Button`, `IconButton`, basic interactive `Card`/trigger links, `Spinner` | `Dialog`, `AlertDialog`, `Select`, `Combobox`, `Menu`, `Tabs`, `Accordion`, `Popover`, `Switch`/`Checkbox` group |

---

## 3. Architectural Correction to `SRC-003` (`REC-013` & `Q-020`)

1. **`REC-013` Layering Fix (`HEADLESS_AND_STYLED`):** `SRC-003` Sec. 8 (`L666–670`) grouped `Focus management` and `Keyboard handling` inside a generic `Headless Primitive`. EVRA UI's architecture enforces a cleaner split:
   * `@evra-ui/core`: pure state (`open`/`value`/`activeIndex`) only.
   * `@evra-ui/headless-web`: DOM `FocusScope`, `keydown`/`Escape`, outside-pointer, WAI-ARIA props.
   * `@evra-ui/native/headless` *(Recommended 7-pkg subpath; or `@evra-ui/headless-native` in 8-pkg alt)*: `Pressable`, backdrop tap, Android `onRequestClose`, `accessibilityViewIsModal` (`A11Y-017` `PROPOSED`).
   * `@evra-ui/react` / `@evra-ui/native`: default styled presentation bound to the platform headless adapter.
2. **`Q-020` Classification Normalization:** Future Phase 03/05 registry definitions MUST adopt the three canonical strings `STYLED_ONLY`, `STYLED_WITH_BASIC_BEHAVIOR`, and `HEADLESS_AND_STYLED` instead of `SRC-003` Sec. 4A's ambiguous `ComponentLayer` slug.
