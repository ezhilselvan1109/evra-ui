# Interaction and State Architecture

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-053` |
| **Title** | Interaction and State Architecture |
| **Version** | `1.2.1` |
| **Status** | `APPROVED` |
| **Owner** | UI Interaction & State Architect |
| **Reviewer** | Maintainer (`Ezhil` — Approved `2026-12-17`) |
| **Created Date** | `2026-12-16` |
| **Updated Date** | `2026-12-17` |
| **Purpose** | Define EVRA UI's interaction and state architecture across shared pure state models, Web keyboard/pointer/focus/portal/dismissal mechanics, Native touch/press/modal mechanics, controlled/uncontrolled ownership, and async interaction suppression. |
| **Scope** | State models in `@evra-ui/core` and platform interaction adapters in `@evra-ui/headless-web` and `@evra-ui/native/headless` *(Recommended 7-pkg subpath; or `@evra-ui/headless-native` in 8-pkg alt)* without heavy external state libraries. |
| **Related Documents** | [08-SHARED-FOUNDATION-ARCHITECTURE.md](./08-SHARED-FOUNDATION-ARCHITECTURE.md), [09-WEB-PLATFORM-ARCHITECTURE.md](./09-WEB-PLATFORM-ARCHITECTURE.md), [10-NATIVE-PLATFORM-ARCHITECTURE.md](./10-NATIVE-PLATFORM-ARCHITECTURE.md), [11-SELECTIVE-HYBRID-COMPONENT-ARCHITECTURE.md](./11-SELECTIVE-HYBRID-COMPONENT-ARCHITECTURE.md), [16-ACCESSIBILITY-ARCHITECTURE.md](./16-ACCESSIBILITY-ARCHITECTURE.md) |
| **Related Requirements** | `FR-007`–`FR-012`, `FR-018`, `FR-022`–`FR-024`, `FR-035`, `CBR-003`, `CBR-005`–`CBR-006`, `NFR-003`, `A11Y-003`–`A11Y-004` |

---

## 1. Five-Layer State & Interaction Flow

```mermaid
flowchart TB
    USER["User Input (Keyboard/Pointer on Web OR Touch/Accessibility Action on Native)"]
    ADAPT["Platform Adapter (@evra-ui/headless-web OR @evra-ui/headless-native): Guards disabled/loading, translates platform event"]
    STATE["Shared State Model (@evra-ui/core): useControllableState / pure reducer validates transition"]
    CB["Consumer Callback (onChange / onOpenChange / onClick or onPress)"]
    UI["Platform UI Update (DOM + ARIA + FocusScope OR RN View/Modal + AccessibilityInfo)"]

    USER --> ADAPT
    ADAPT --> STATE
    STATE -->|"Notifies parent"| CB
    STATE -->|"Uncontrolled or updated controlled prop"| UI
    CB -. "Controlled state update" .-> STATE
```

---

## 2. State Ownership & Zero-Dependency Policy (`FR-007`–`009`, `NFR-003`)

* **No External State Libraries:** EVRA UI uses built-in React primitives (`useState`, `useReducer`, `useRef`, `createContext`) paired with pure TypeScript state reducers in `@evra-ui/core` — zero Redux/Zustand/XState runtime dependencies (`NFR-014`).
* **StrictMode Determinism (`NFR-003`):** State reducers remain pure, effects carry symmetric teardown functions (`removeEventListener`, timer cleanup, `FocusScope` cleanup), and ref updates never produce stale closure bugs under React 18+ StrictMode double-invocations.
* **Single Source of Truth (`CBR-006`):** When a consumer supplies `value` or `open`, internal local state is bypassed completely so external store/form updates reflect immediately with zero state drift.

---

## 3. Platform-Separated Event, Focus & Overlay Mechanics

| Mechanism | Shared Core (`@evra-ui/core`) | Web Adapter (`@evra-ui/headless-web`) | Native Adapter (`@evra-ui/native/headless` / `headless-native`) |
|---|---|---|---|
| **Disabled / Loading Guard (`FR-010`)** | `isInteractive = !disabled && !loading` flag | Sets HTML `disabled` / `aria-disabled="true"` / `aria-busy="true"` & suppresses `onClick`/keyboard activation | Passes `disabled` / `accessibilityState={{ disabled, busy }}` to `Pressable` & suppresses `onPress` |
| **Activation Events (`FR-011`–`012`, `Q-019`)** | Shared boolean/value transition helper | Native `<button>` `Enter`/`Space` + pointer `:hover`/`:active` (`onClick` `ACCEPTED` in `ADR-007`) | `Pressable` `onPressIn`/`onPressOut`/`onPress` + `hitSlop` target expansion |
| **Navigation Traversal (`FR-018`)** | Pure active-index wrap/step/typeahead calculator (`computeNextIndex`) | `keydown` (`ArrowUp`/`Down`/`Left`/`Right`, `Home`/`End`) updating roving `tabIndex` | Native accessibility focus traversal / pressable item selection |
| **Overlay Dismissal (`FR-022`)** | Controlled/uncontrolled `open` / `defaultOpen` / `onOpenChange` hook | `Escape` key listener on topmost layer + outside `pointerdown` dismissal manager (`DismissableLayer`) | Backdrop `Pressable` tap + Android `Modal` `onRequestClose` hardware back handler |
| **Focus & Layering (`FR-023`, `FR-035`)** | None (DOM focus is strictly Web) | `Portal` (`zIndex` tokens + inherits active theme mode/vars) + `FocusScope` (initial focus, modal `Tab` trap, restore to trigger ref on unmount) | RN `Modal` layering + `accessibilityViewIsModal` (`A11Y-017` remains `PROPOSED` — see `16-ACCESSIBILITY-ARCHITECTURE.md`) |
| **Async Loading & Feedback (`FR-010`, `FR-024`)** | Pure status enum / pending flags | `aria-busy`, `aria-live="polite" \| "assertive"`, non-blocking status role timers | `AccessibilityInfo.announceForAccessibility()` & Android `accessibilityLiveRegion` |
