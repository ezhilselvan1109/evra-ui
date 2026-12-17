# Component Contract and Composition Architecture

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-048` |
| **Title** | Component Contract and Composition Architecture |
| **Version** | `1.1.1` |
| **Status** | `APPROVED` |
| **Owner** | UI Library API Architect |
| **Reviewer** | Maintainer (`Ezhil` — Approved `2026-12-17`) |
| **Created Date** | `2026-12-16` |
| **Updated Date** | `2026-12-17` |
| **Purpose** | Define public component API conventions, standardized props and variants, controlled/uncontrolled contracts, compound vs. slot composition, ref forwarding, event contracts (`Q-019`), polymorphism policy (`Q-007`), TypeScript generic inference, and platform prop parity. |
| **Scope** | Public TypeScript and runtime API conventions across `@evra-ui/core`, `@evra-ui/react`, and `@evra-ui/native`; does **not** define the 50 component categories (`Q-005` Phase 03 M1). |
| **Related Documents** | [06-COMPONENT-BEHAVIOR-AND-API-REQUIREMENTS.md](../01-requirements/06-COMPONENT-BEHAVIOR-AND-API-REQUIREMENTS.md), [08-SHARED-FOUNDATION-ARCHITECTURE.md](./08-SHARED-FOUNDATION-ARCHITECTURE.md), [11-SELECTIVE-HYBRID-COMPONENT-ARCHITECTURE.md](./11-SELECTIVE-HYBRID-COMPONENT-ARCHITECTURE.md), [ADR-007](./adr/ADR-007-component-api-composition-events-and-polymorphism.md) |
| **Related Requirements** | `FR-002`–`FR-008`, `FR-015`–`FR-016`, `FR-033`, `CBR-001`–`CBR-016`, `PLR-015`–`PLR-016`, `DXR-003`–`DXR-005`, `DXR-008` |

---

## 1. Public API & Naming Conventions (`CBR-001`, `CBR-002`, `FR-004`)

* **Component Identifiers (`CBR-001`):** Public exports use `PascalCase` (`Button`, `DialogRoot`, `DialogContent`); category directory/registry slugs use `kebab-case`.
* **Standardized Shared Props (`CBR-002`, `FR-004`):** Shared visual and behavioral props adopt consistent vocabulary (`variant`, `color`, `size`, `disabled`, `loading`, `value`, `defaultValue`, `onChange`, `open`, `defaultOpen`, `onOpenChange`, `children`) rather than component-prefixed duplicates (avoiding `buttonSize` or `isDialogOpen`).
* **Explicit Defaults (`CBR-004`, `DXR-005`):** Every optional prop defines its runtime default in TypeScript JSDoc (`@default`) and runtime parameter defaults so TypeScript and JavaScript consumers behave identically (`PLR-015`).

---

## 2. Controlled & Uncontrolled State Ownership (`FR-007`–`008`, `CBR-003`, `CBR-006`)

* Stateful components guarantee single-source state ownership via `@evra-ui/core`'s `useControllableState`:
  * **Controlled (`P0`):** Passing `value`/`open` delegates authority to the parent without mirroring stale copies inside the component (`CBR-006`).
  * **Uncontrolled (`P1`):** Passing `defaultValue`/`defaultOpen` initializes internal state safely and notifies `onChange`/`onOpenChange` on user transitions.
  * **Mode-Switch Guard (`CBR-003`, `DXR-008`):** Switching an instance between undefined (`uncontrolled`) and defined (`controlled`) emits a clear dev-mode warning identifying the component and prop name.

---

## 3. Composition Patterns (`FR-002` `PROPOSED`, `CBR-008` `PROPOSED`, `CBR-012`)

EVRA UI distinguishes **two explicit composition strategies** (`DESIGN_ACCEPTED_PENDING_EXECUTION` via [ADR-007](./adr/ADR-007-component-api-composition-events-and-polymorphism.md), `ACCEPTED` by `Ezhil` on `2026-12-16`, evaluating MUI/Radix/Base UI patterns under `Q-007` while keeping `FR-002` and `CBR-008` `PROPOSED` under the Phase 01 baseline):
1. **Named Slot Props (`STYLED_ONLY` / `STYLED_WITH_BASIC_BEHAVIOR`):** Simple controls accept `children` plus targeted secondary slots (`startIcon`, `endIcon`, `label`, `helperText`) where full subtree splitting is unnecessary.
2. **Compound Sub-Components (`HEADLESS_AND_STYLED`):** Multi-part interactive widgets expose both named parent-prefixed exports (`Dialog`, `DialogTrigger`, `DialogContent`, `DialogTitle`, `DialogActions`) and optional namespace grouping (`Dialog.Content`) sharing an implicit React Context (`FR-002` `PROPOSED`), failing fast with contextual diagnostic errors if sub-parts render outside their parent (`CBR-012`).

---

## 4. Event & Ref Contracts (`Q-019` & `CBR-009`–`CBR-010`)

### 4.1 Event Standardization vs. Platform Idioms (`CBR-005`, `Q-019`)
* **Semantic State Callbacks (`SHARED`):** `onChange`, `onValueChange`, `onOpenChange`, `onCheckedChange`, `onSelect` follow uniform platform-agnostic signatures (`(value) => void`).
* **Activation Callbacks (`Q-019`, `ADR-007` `ACCEPTED`):** Resolves the source discrepancy between `SRC-003` (`L517` universal `onPress`) and standard React Web ergonomics by adopting **platform-idiomatic activation props**: `onClick` on `@evra-ui/react` (`ButtonHTMLAttributes<HTMLButtonElement>`) and `onPress` on `@evra-ui/native` (`PressableProps`), documented clearly in Phase 04 `Web vs. Native Differences` tables (`CBR-015`). This avoids unnatural `onPress` adapters on native HTML buttons/links while keeping `Q-019` at `DESIGN_ACCEPTED_PENDING_EXECUTION` until Phase 04 `CBR-015` documentation tables are created.

### 4.2 Ref Forwarding (`CBR-009`, `CBR-010`)
* Web components wrapping primary host tags forward `ref` to the underlying semantic `HTMLElement` (supporting React 18 `React.forwardRef` compatibility and clean React 19 `ref`-prop readiness per [ADR-002](./adr/ADR-002-runtime-compatibility-floors-and-peer-dependencies.md)).
* Native components forward `ref` to their primary React Native host element (`View`, `TextInput`, `Pressable`) where React Native exposes an imperative handle (e.g., `focus()`).

---

## 5. Polymorphism Policy (`CBR-011` `PROPOSED`, `Q-007`) & Generic Type Inference (`CBR-016` `PROPOSED`)

* **Bounded Polymorphism (`CBR-011` `PROPOSED` in `ADR-007`):** Fixed-role primitives (`Checkbox`, `Switch`, `Input`) retain fixed host tags for guaranteed accessibility (`A11Y-001`). Text/navigation/trigger components needing semantic tag swaps (`Typography` `h1`–`p`, link-rendered `Button`) evaluate `render` prop / `asChild` composition (`Radix`/`Base UI`) vs. `as` generic prop (`MUI`), recommending `asChild` / `render` function on Web `HEADLESS_AND_STYLED` triggers and explicit `variant`/`tag` union on static `Typography` to avoid TypeScript union combinatorial explosion (`PRN-005`).
* **Zero-Config Generics (`CBR-016` `PROPOSED`):** Collection widgets infer item type `<T>` automatically from `options`/`items`/`value` props without requiring explicit `<Select<MyItem>>` annotations.
* **No `sx` Styling Prop (`TSR-010`, `Q-019`):** Evaluated and rejected in [ADR-007](./adr/ADR-007-component-api-composition-events-and-polymorphism.md); consumers use theme overrides, `--evra-*` variables + `className` on Web, or `style` arrays on Native (`FR-033`, `TSR-011`).

---

## 6. Illustrative Contract Comparison (Non-Implementation)

```ts
// Illustrative contract showing strict Web vs. Native separation — NOT production code
import type { ComponentSize, SemanticColor, ComponentVariant } from "@evra-ui/core";

export interface SharedButtonContract {
  variant?: ComponentVariant;
  color?: SemanticColor;
  size?: ComponentSize;
  disabled?: boolean;
  loading?: boolean;
}

// Web (@evra-ui/react): extends native button attributes, uses onClick & className
// Native (@evra-ui/native): extends PressableProps, uses onPress & style
```
