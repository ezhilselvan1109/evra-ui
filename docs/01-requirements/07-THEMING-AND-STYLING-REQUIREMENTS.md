# Theming and Styling Requirements

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-020` |
| **Title** | Theming and Styling Requirements |
| **Version** | `1.2.0` |
| **Status** | `APPROVED` |
| **Approved Date** | `2026-12-16` |
| **Approved By** | `Ezhil` |
| **Owner** | Design System Architect & Requirements Lead |
| **Created Date** | `2026-12-16` |
| **Updated Date** | `2026-12-16` |
| **Purpose** | Define requirements (`TSR-001`–`TSR-016`) for design tokens, semantic tokens, theme schemas, light/dark modes, CSS Variables, CSS Modules, React Native `StyleSheet`, overrides, density, typography, and color systems. |
| **Scope** | Shared visual contracts and separated Web (`CSS Modules + CSS Variables`) and Native (`StyleSheet`) styling requirements; concrete theme resolution implementation remains deferred (`Q-015`). |
| **Related Documents** | [04-ARCHITECTURE-BASELINE.md](../00-overview/04-ARCHITECTURE-BASELINE.md), [05-FUNCTIONAL-REQUIREMENTS.md](./05-FUNCTIONAL-REQUIREMENTS.md), [06-COMPONENT-BEHAVIOR-AND-API-REQUIREMENTS.md](./06-COMPONENT-BEHAVIOR-AND-API-REQUIREMENTS.md), [14-REQUIREMENTS-TRACEABILITY-MATRIX.md](./14-REQUIREMENTS-TRACEABILITY-MATRIX.md) |

---

## 1. Styling Architecture Guardrail

Per `EVRA-DOC-005`:
* **Web** uses **CSS Modules + CSS Variables** (`--evra-*`) with zero runtime CSS-in-JS.
* **Native** uses **React Native `StyleSheet`** fed by resolved JavaScript theme objects.
* Web CSS cascade, media queries, and custom properties are **not** assumed identical on React Native.

---

## 2. Theming & Styling Requirements (`TSR-001`–`TSR-016`)

| ID | Topic | Requirement Statement | Origin | Priority | Platform | Dependencies | Acceptance Criteria | Verification | Status |
|---|---|---|---|---|---|---|---|---|---|
| `TSR-001` | Canonical Raw Design Tokens | EVRA UI MUST define platform-agnostic raw design tokens for color scales, typography primitives, spacing steps, radii, borders, elevation/shadows, opacity, motion durations/easings, and z-index layers. | `APPROVED_PROJECT_BASELINE` (`SRC-002` Sec. 6; `EVRA-DOC-005`) | `P0` | `SHARED` | `FR-028` | Token package exports complete typed raw token maps with zero platform-specific runtime code. | `INSPECTION` | `APPROVED` |
| `TSR-002` | Semantic Token Mapping Layer | EVRA UI MUST separate semantic tokens (e.g., surface, text, border, primary/secondary/success/warning/error) from raw palette values so light/dark and brand themes swap cleanly without touching component styles. | `ENGINEERING_RECOMMENDATION` (`EVRA-DOC-005`) | `P0` | `SHARED` | `TSR-001` | Semantic tokens reference raw scale values and cover all documented component interaction states. | `INSPECTION` | `APPROVED` |
| `TSR-003` | Formal Theme Schema Contract | EVRA UI MUST enforce a typed theme schema defining required semantic and scale categories shared conceptually across web and native providers. | `APPROVED_PROJECT_BASELINE` (`EVRA-DOC-005`) | `P0` | `SHARED` | `FR-028`, `Q-015` | Invalid/incomplete custom theme objects fail TypeScript checks and/or schema validation tests. | `TEST` | `APPROVED` |
| `TSR-004` | Light & Dark Theme Modes | EVRA UI MUST ship cohesive built-in `light` and `dark` theme definitions conforming to the shared theme schema and contrast targets (`A11Y-009`). | `SOURCE_MATERIAL` (`SRC-002` L352) | `P0` | `PLATFORM_ADAPTED` | `TSR-002`, `A11Y-009` | Mode switching updates semantic surface/text/border tokens on both web and native without broken contrast. | `TEST` | `APPROVED` |
| `TSR-005` | Consumer Theme Customization | Consumers MUST be able to override individual semantic tokens, palette colors, typography families, spacing bases, and radii via a theme-creation helper without cloning the entire theme object. | `SOURCE_MATERIAL` (`SRC-002` L222–228, L351–354) | `P0` | `SHARED` | `FR-029`, `Q-015` | Partial override tests confirm deep-merged theme preserves default tokens for non-overridden keys. | `TEST` | `APPROVED` |
| `TSR-006` | Theme Inheritance & Scoped Nesting | Nested `ThemeProvider` instances MUST inherit outer theme values and override only specified keys within their subtree without leaking changes to ancestor or sibling trees. | `SOURCE_MATERIAL` (`SRC-002` L387) | `P1` | `PLATFORM_ADAPTED` | `FR-030`, `Q-015` | Nested provider tests verify subtree isolation on both web (scoped vars) and native (context). | `TEST` | `APPROVED` |
| `TSR-007` | Web CSS Variable Naming & Scoping | Web theme tokens MUST map to predictably prefixed CSS custom properties (`--evra-*`, replacing `--ez-*` from `SRC-002`) scoped cleanly to avoid colliding with consumer app CSS variables. | `SOURCE_MATERIAL` (`SRC-002` L371–387; `CONF-003`) | `P0` | `WEB_ONLY` | `FR-031`, `Q-014`, `Q-015` | Generated CSS variables use consistent `--evra-*` naming and resolve cleanly inside CSS Modules. | `INSPECTION` | `APPROVED` |
| `TSR-008` | Web CSS Modules Isolation & Distribution | Web component stylesheets MUST use CSS Modules to guarantee locally scoped class names and provide a documented, bundler-compatible CSS distribution mechanism for React and Next.js consumers. | `APPROVED_PROJECT_BASELINE` (`SRC-002` L515; `EVRA-DOC-005`) | `P0` | `WEB_ONLY` | `FR-031`, `Q-014` | Production web builds emit non-colliding scoped CSS classes usable in React/Next.js apps. | `TEST` | `APPROVED` |
| `TSR-009` | Native `StyleSheet` Theme Resolution | Native styled components MUST resolve shared theme tokens into `React Native StyleSheet` objects (with memoization/caching where appropriate) without attempting to parse CSS strings or CSS Variables. | `APPROVED_PROJECT_BASELINE` (`EVRA-DOC-005` Sec. 3.4, 5.3) | `P0` | `NATIVE_ONLY` | `FR-032`, `Q-015` | Native render tests verify `StyleSheet` output matches resolved active theme tokens with zero CSS imports. | `TEST` | `APPROVED` |
| `TSR-010` | Component-Level Styling & `sx` Boundary | Styled components MUST consume semantic theme tokens for all variants/states and MUST NOT adopt a runtime CSS-in-JS `sx` prop unless explicitly approved by a future ADR (`Q-019`). | `APPROVED_PROJECT_BASELINE` (`EVRA-DOC-005`, `Q-019`) | `P0` | `PLATFORM_ADAPTED` | `Q-019`, `FR-031` | Static inspections verify zero hardcoded color/spacing literals in styled components and no unapproved `sx` engine. | `INSPECTION` | `APPROVED` |
| `TSR-011` | Application-Level Style Overrides | Consumer apps MUST be able to apply local overrides (`className` or CSS variable overrides on web; `style` arrays/objects on native) without requiring `!important` hacks. | `ENGINEERING_RECOMMENDATION` | `P1` | `PLATFORM_ADAPTED` | `FR-033`, `TSR-008`, `TSR-009` | Override tests verify consumer `className`/`style` takes precedence cleanly over base component styles. | `TEST` | `APPROVED` |
| `TSR-012` | Responsive Breakpoints & Adaptation | Theme schemas MUST define canonical breakpoint keys used via CSS media/responsive utilities on web and explicit dimension/layout adaptation strategies on native. | `SOURCE_MATERIAL` (`SRC-002` L312; `SRC-003` L62) | `P1` | `PLATFORM_ADAPTED` | `TSR-003`, `FR-027` | Breakpoint tokens exist in shared schema; web and native responsive adapters document parity boundaries. | `INSPECTION` | `APPROVED` |
| `TSR-013` | Component Sizing & Density Scale | Interactive components and containers MUST share consistent semantic size tokens (`small`, `medium`, `large`) and spacing density rules across categories. | `SOURCE_MATERIAL` (`SRC-003` L154–157, L415–418) | `P1` | `SHARED` | `FR-004`, `TSR-001` | Controls of identical `size` (e.g., `Button` and `Input` at `medium`) align visually in height and typography. | `DEMONSTRATION` | `APPROVED` |
| `TSR-014` | Typography Scale & Platform Font Mapping | Typography tokens MUST define semantic text roles (headings, body, caption, label) with scale, weight, and line-height mapped cleanly to web font stacks and native `TextStyle` properties. | `SOURCE_MATERIAL` (`SRC-002` L304–308; `SRC-003` L405) | `P0` | `PLATFORM_ADAPTED` | `TSR-001` | Typography component tests confirm consistent visual hierarchy on web and React Native (`fontSize`, `lineHeight`, `fontWeight`). | `TEST` | `APPROVED` |
| `TSR-015` | Semantic Color & State Variants | Color tokens MUST define semantic roles (`primary`, `secondary`, `success`, `warning`, `error`, plus neutral surfaces/borders) with paired contrast tokens (`A11Y-009`) and platform-mapped state tokens (`hover`/`focus-visible` web, `pressed` native, `disabled` shared). | `SOURCE_MATERIAL` (`SRC-002` L296–332; `SRC-003` L159–165, L420–426) | `P0` | `SHARED` | `TSR-002`, `A11Y-009` | Every semantic color role provides background, border, and contrast-checked text token pairs mapped cleanly per platform. | `INSPECTION` | `APPROVED` |
| `TSR-016` | Zero-Theme Fallback Safety | Styled components rendered without an explicit wrapping `ThemeProvider` SHOULD fall back cleanly to the default EVRA UI theme tokens rather than crashing with undefined theme errors (exceptions permitted only for explicitly documented root-dependent portal managers). | `ENGINEERING_RECOMMENDATION` | `P1` | `PLATFORM_ADAPTED` | `FR-028`, `TSR-003` | Rendering a styled component standalone outside `ThemeProvider` succeeds using default theme tokens. | `TEST` | `PROPOSED` |
