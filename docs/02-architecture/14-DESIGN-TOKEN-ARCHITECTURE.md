# Design-Token Architecture

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-050` |
| **Title** | Design-Token Architecture |
| **Version** | `1.2.1` |
| **Status** | `APPROVED` |
| **Owner** | Design System Architect |
| **Reviewer** | Maintainer (`Ezhil` — Approved `2026-12-17`) |
| **Created Date** | `2026-12-16` |
| **Updated Date** | `2026-12-17` |
| **Purpose** | Define the three-layer EVRA UI design-token taxonomy, canonical token naming schema, contrast validation rules, TypeScript contract generation, Web CSS custom-property compilation, and Native token mapping without inventing final palette hex values. |
| **Scope** | Architecture of Layer 1 (Primitive) and Layer 2 (Semantic) tokens in `@evra-ui/tokens`, plus Layer 3 component-token override ownership in `@evra-ui/react` and `@evra-ui/native` (`ADR-006`). |
| **Related Documents** | [07-THEMING-AND-STYLING-REQUIREMENTS.md](../01-requirements/07-THEMING-AND-STYLING-REQUIREMENTS.md), [13-STYLING-ARCHITECTURE.md](./13-STYLING-ARCHITECTURE.md), [15-THEME-ARCHITECTURE.md](./15-THEME-ARCHITECTURE.md), [16-ACCESSIBILITY-ARCHITECTURE.md](./16-ACCESSIBILITY-ARCHITECTURE.md), [ADR-006](./adr/ADR-006-design-token-architecture-and-layers.md) |
| **Related Requirements** | `FR-025`, `FR-028`, `TSR-001`–`TSR-004`, `TSR-007`, `TSR-012`–`TSR-015`, `NFR-006`, `NFR-018`, `A11Y-005`, `A11Y-009`–`A11Y-010` |

---

## 1. Three-Layer Token Hierarchy (`ADR-006` `ACCEPTED`)

```mermaid
flowchart TB
    L1["Layer 1: Primitive Tokens (@evra-ui/tokens — Context-Free Scale Steps: color.blue.600, space.4, radius.md)"]
    L2["Layer 2: Semantic Tokens (@evra-ui/tokens — Intent & Contrast Pairs: color.surface.canvas, color.action.primary.bg/fg)"]
    L3W["Layer 3 Web: Local Component Overrides (@evra-ui/react — --evra-<comp>-* defaulting to Layer 2)"]
    L3N["Layer 3 Native: Local Component Resolvers (@evra-ui/native — component style resolvers defaulting to Layer 2)"]

    L1 -->|"Referenced by"| L2
    L2 -->|"Bound by default"| L3W
    L2 -->|"Bound by default"| L3N
    L3W -->|"CSS Modules"| WEB["Web CSS Output"]
    L3N -->|"Memoized StyleSheet"| NAT["Native StyleSheet Output"]
```

*(Note: EVRA UI defines the schema, scale categories, and naming structure in Phase 02; concrete brand color hex codes and visual scale literals remain deferred to Phase 05 foundation token authoring & maintainer visual approval.)*

---

## 2. Token Categories & Naming Schema (`TSR-001`–`002`, `TSR-012`–`015`)

| Domain Category | Primitive Scale Structure | Semantic Role Keys | Platform Mapping |
|---|---|---|---|
| **Color (`color`)** | Ordered ramp keys per hue + neutral scale | `surface.*`, `text.*`, `border.*`, `action.<role>.(bg\|fg\|border\|hover\|pressed)`, `status.<success\|warning\|error\|info>.*`, `focus.ring` | Web: `--evra-color-*`; Native: hex/rgba strings in `ThemeSchema` |
| **Typography (`typography`)** | Font families, numeric weight steps, base sizes, line-height & letter-spacing primitives | Semantic roles (`display`, `heading.*`, `body.*`, `label.*`, `caption`, `code`) (`TSR-014`) | Web: `--evra-font-*` (`rem`/CSS stacks); Native: `TextStyle` (`fontSize`, numeric `lineHeight`, `fontWeight`) |
| **Spacing & Sizing (`spacing`)** | Discrete spacing scale steps (`0`, `1`..`N`) + control density tokens (`small`, `medium`, `large`) (`TSR-013`) | `layout.gap.*`, `inset.*`, `control.height.(sm\|md\|lg)` | Web: `rem`/`px` vars; Native: unitless density-independent numbers |
| **Radius & Border (`radius`, `border`)** | Scale (`none`, `xs`, `sm`, `md`, `lg`, `full`) + hairline/standard widths | `control`, `container`, `overlay`, `focusRingWidth`, `focusRingOffset` | Web: `--evra-radius-*`; Native: numeric `borderRadius`/`borderWidth` |
| **Elevation (`elevation`)** | Levels `0`..`N` abstract shadow parameters (`offsetY`, `blur`, `opacity`, `androidElevation`) | `surface.raised`, `overlay.popover`, `overlay.modal` | Web: CSS `box-shadow` var; Native: iOS `shadow*` + Android `elevation` (`PLR-013`) |
| **Motion & Opacity (`motion`, `opacity`)** | Durations (`instant`, `fast`, `normal`, `slow`), easing curves (`standard`, `emphasized`), opacity steps | `transition.interactive`, `overlay.backdrop`, `disabled` | Web: CSS transitions zeroed under `prefers-reduced-motion` (`A11Y-010`); Native: numeric ms/easing or disabled under `AccessibilityInfo` (`A11Y-019`) |
| **Z-Index & Breakpoints (`zIndex`, `breakpoint`)** | Stacking tiers (`base`, `sticky`, `dropdown`, `overlay`, `modal`, `toast`); responsive widths (`xs`..`xl`) (`FR-023`, `TSR-012`) | Semantic layering & viewport adaptation keys | Web: `--evra-z-*` + CSS media queries; Native: `Modal` layering + `useWindowDimensions` breakpoint mapping |

---

## 3. Token Ownership, Validation & Build Emitters

1. **Split Layer Ownership (`@evra-ui/tokens` vs. Component Packages, `COR-009` / `FND-009`):** `@evra-ui/tokens` owns strictly **Layer 1 (Primitives)** and **Layer 2 (Semantic)** token contracts (`tokens.css` & TypeScript scales). **Layer 3 (Component Tokens, e.g., `--evra-button-bg`)** are owned locally inside **`@evra-ui/react`** and **`@evra-ui/native`** component folders and MUST default to Layer 2 semantic tokens — keeping `@evra-ui/tokens` completely decoupled from the 50 component definitions (`EVRA-ADR-006`). Raw literal hex/spacing values inside component stylesheets are forbidden (`TSR-010`, `SRC-002` L523).
2. **Four Distinct Contrast Governance Layers (`ADR-006` `ACCEPTED` Condition, `A11Y-009`):**
   * *Contrast Calculation (`@evra-ui/theme`):* Pure TypeScript relative-luminance / contrast math (`calculateContrastRatio`) lives exclusively in `@evra-ui/theme` (`0` duplicate math in `tokens` or components).
   * *Validation Policy (`A11Y-009`):* Normative contrast policy enforces `>= 4.5:1` for normal text pairings and `>= 3:1` for large text, UI boundaries, and `:focus-visible` rings across default `light` and `dark` token sets.
   * *Automated CI Token-Pair Checks (`@evra-ui/tokens` build/test gate):* Build-time CI tests execute `@evra-ui/theme`'s `calculateContrastRatio` across all default paired `*.bg`, `*.fg`, and `focus.ring` semantic sets (`0` hardcoded hex failures allowed).
   * *Runtime Custom-Theme Validation (Optional Dev Helper):* Applications passing custom overrides to `createTheme()` MAY invoke optional `@evra-ui/theme` validation helpers (plus dev-mode contrast warnings when enabled), keeping validation policy distinct from core math and build-time gates.
3. **Deterministic Emitters:**
   * TypeScript AST / schema generates strongly typed token objects (`as const`) and key union types (`NFR-025`).
   * Static CSS emitter writes `:root, [data-evra-theme="light"] { --evra-... }` and `[data-evra-theme="dark"] { --evra-... }` into `@evra-ui/tokens/tokens.css` cleanly for bundlerless or Next.js SSR usage (`Q-014`, `PLR-006`).
