# Shared Foundation Architecture

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-044` |
| **Title** | Shared Foundation Architecture |
| **Version** | `1.1.1` |
| **Status** | `APPROVED` |
| **Owner** | Shared Platform Architect |
| **Reviewer** | Maintainer (`Ezhil` — Approved `2026-12-17`) |
| **Created Date** | `2026-12-16` |
| **Updated Date** | `2026-12-17` |
| **Purpose** | Define the exact responsibilities, internal modules, purity constraints, contracts, state models, algorithms, and pure utilities permitted inside EVRA UI's platform-independent shared foundation (`@evra-ui/tokens`, `@evra-ui/theme`, `@evra-ui/core`). |
| **Scope** | All platform-agnostic runtime and compile-time modules executing with zero `react-dom`, browser DOM, CSS, or `react-native` dependencies (`Q-003`, `REC-011`, `REC-013`). |
| **Related Documents** | [04-ARCHITECTURE-BASELINE.md](../00-overview/04-ARCHITECTURE-BASELINE.md), [06-PACKAGE-ARCHITECTURE.md](./06-PACKAGE-ARCHITECTURE.md), [07-PACKAGE-DEPENDENCY-AND-BOUNDARY-RULES.md](./07-PACKAGE-DEPENDENCY-AND-BOUNDARY-RULES.md), [17-INTERACTION-AND-STATE-ARCHITECTURE.md](./17-INTERACTION-AND-STATE-ARCHITECTURE.md), [ADR-003](./adr/ADR-003-selective-hybrid-component-architecture.md) |
| **Related Requirements** | `FR-004`, `FR-007`–`FR-009`, `FR-028`–`FR-029`, `FR-045`–`FR-046`, `CBR-001`–`CBR-007`, `NFR-003`, `NFR-005`–`NFR-006`, `NFR-027`, `PLR-014` |

---

## 1. Inclusion vs. Exclusion Filter

Before any utility, type, or hook enters the shared foundation, it MUST pass all four gates:
1. **Zero Platform APIs:** Contains zero references to `window`, `document`, `HTMLElement`, `CSSProperties`, `className`, CSS imports, `View`, `Text`, `Pressable`, `StyleSheet`, `AccessibilityInfo`, or `expo-*` (`CON-005`, `CON-006`, `PLR-014`).
2. **Name Similarity Is Insufficient:** Sharing a component name (e.g., `Dialog`, `Button`, `Select`) does **not** place keyboard listeners, focus traps, portal DOM nodes, or `Pressable` wrappers into shared modules (`REC-013`).
3. **Pure TypeScript + Platform-Agnostic React Hooks Only:** `@evra-ui/core` may use pure React state/ref/context primitives (`useState`, `useCallback`, `useRef`, `createContext`) strictly for platform-agnostic state models, running cleanly under React StrictMode and Node-only unit runners (`NFR-003`, `NFR-027`).
4. **Domain Agnosticism:** Zero HTTP, storage, router, or business-entity types (`CBR-007`).

---

## 2. Shared Foundation Layers

```mermaid
flowchart TB
    subgraph SH["Shared Foundation (Compile-Time TSConfig lib: ES2022 Only)"]
        M_TYPES["1. Shared Prop and Variant Contracts (@evra-ui/core/contracts)"]
        M_TOK["2. Canonical Design Token Schemas and Values (@evra-ui/tokens)"]
        M_THM["3. Theme Schema, Merging and Validation (@evra-ui/theme)"]
        M_STATE["4. Controlled / Uncontrolled / Collection State Models (@evra-ui/core/state)"]
        M_ALGO["5. Pure Math, Range and Indexing Algorithms (@evra-ui/core/algorithms)"]
        M_UTIL["6. Safe Diagnostics, Composition and Metadata Utilities (@evra-ui/core/diagnostics)"]
    end

    M_TOK --> M_THM
    M_TYPES --> M_STATE
    M_ALGO --> M_STATE
```

---

## 3. Shared Foundation Module Breakdown

### 3.1 Shared TypeScript Contracts (`@evra-ui/core`)
* **Visual & State Vocabulary (`FR-004`, `CBR-002`):** Standardized union contracts (`ComponentSize`, `SemanticColor`, `ComponentVariant`, `InteractionState`, `ComponentClassification`).
* **Controlled/Uncontrolled Contracts (`FR-007`–`008`):** Generic interfaces (`ControlledValueProps<T>`, `DisclosureStateProps`).
* **Illustrative TypeScript Example (Non-Implementation):**

```ts
// Illustrative contract in @evra-ui/core — NOT production code
export type ComponentClassification =
  | "STYLED_ONLY"
  | "STYLED_WITH_BASIC_BEHAVIOR"
  | "HEADLESS_AND_STYLED";

export type ComponentSize = "small" | "medium" | "large";
export type SemanticColor = "primary" | "secondary" | "success" | "warning" | "error" | "inherit";

export interface DisclosureStateProps {
  open?: boolean;
  defaultOpen?: boolean;
  onOpenChange?: (nextOpen: boolean) => void;
}
```

### 3.2 Platform-Independent State Models (`FR-009`, `CBR-003`, `CBR-006`)
* **`useControllableState`:** Unifies controlled external state vs. optional uncontrolled initial state, guarantees single-source ownership without internal state drift (`CBR-006`), suppresses no-op updates, and emits actionable dev-mode warnings on controlled/uncontrolled mode switches (`CBR-003`, `NFR-026`).
* **Pure Collection & Range Models (`EVRA-DOC-005` Sec. 3.1):** Selection sets (`single` / `multiple`), active index wrapping, typeahead string prefix matching on abstract item arrays, slider/numeric clamping & step snapping, and pagination range computation — completely free of DOM nodes or touch events.

### 3.3 Design Tokens & Theme Engine (`@evra-ui/tokens`, `@evra-ui/theme`)
* `@evra-ui/tokens` owns Layer 1 primitive scales and Layer 2 semantic token mappings (`tokens.css` & TypeScript definitions).
* **`@evra-ui/theme` is the single canonical owner** of theme schema validation (`createTheme()`), deep merging, CSS/Native serialization helpers, and **WCAG relative-luminance / contrast-ratio calculation (`calculateContrastRatio`, `A11Y-009`)** in pure TypeScript — invoked both at runtime (when dev theme overrides are checked) and at build/CI time over `@evra-ui/tokens` default sets (`COR-009` / `FND-009`). *(Zero duplicate contrast implementations live in `@evra-ui/tokens` or component packages.)*

### 3.4 Pure Behavioral Hook & Utility Export Contract (`FR-042` `PROPOSED`, `COR-006`)
* **`@evra-ui/core/state` & `@evra-ui/core/algorithms`:** Consumers needing standalone state machines (`useControllableState`, `useDisclosure`, `useSelectionState`, `clamp`, `stepValue`) MUST be able to import them directly from `@evra-ui/core` with **zero `@evra-ui/tokens`, zero `@evra-ui/theme`, zero CSS, zero DOM, and zero React Native weight** (`COR-004` / `FR-042` `PROPOSED`).

### 3.5 Pure Utilities & Dev Diagnostics (`DXR-008`, `NFR-026`)
* Development-only warning formatter checking missing compound parent context (`CBR-012`), invalid controlled switches (`CBR-003`), or missing accessible labels on non-text triggers (`FR-036`).
* Platform-agnostic ID counter fallback helpers alongside React's `useId()` hydration-safe ID hook when available in target React floor (`ADR-002`).

### 3.6 Component Classification Metadata Governance (`Q-020`)
* Shared metadata aligns to `EVRA-DOC-005` (`STYLED_ONLY`, `STYLED_WITH_BASIC_BEHAVIOR`, `HEADLESS_AND_STYLED`), superseding `SRC-003` Sec. 4A's ambiguous `ComponentLayer` slug `"styled" | "headless" | "both"` in future Phase 03/05 registry definitions without finalizing Phase 03 categories in Phase 02.
