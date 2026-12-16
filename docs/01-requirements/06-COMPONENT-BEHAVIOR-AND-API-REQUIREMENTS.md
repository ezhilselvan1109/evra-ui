# Component Behavior and API Requirements

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-019` |
| **Title** | Component Behavior and API Requirements |
| **Version** | `1.2.0` |
| **Status** | `APPROVED` |
| **Approved Date** | `2026-12-16` |
| **Approved By** | `Ezhil` |
| **Owner** | UI Library Architect & Requirements Lead |
| **Created Date** | `2026-12-16` |
| **Updated Date** | `2026-12-16` |
| **Purpose** | Define atomic component contract, naming, prop consistency, state, event, composition, ref, polymorphism, error-handling, lifecycle, and cross-platform API requirements (`CBR-001`–`CBR-016`). |
| **Scope** | Public API and behavioral contract rules governing Phase 02 architecture ADRs and Phase 04 component specifications. |
| **Related Documents** | [05-FUNCTIONAL-REQUIREMENTS.md](./05-FUNCTIONAL-REQUIREMENTS.md), [07-THEMING-AND-STYLING-REQUIREMENTS.md](./07-THEMING-AND-STYLING-REQUIREMENTS.md), [09-PLATFORM-AND-COMPATIBILITY-REQUIREMENTS.md](./09-PLATFORM-AND-COMPATIBILITY-REQUIREMENTS.md), [14-REQUIREMENTS-TRACEABILITY-MATRIX.md](./14-REQUIREMENTS-TRACEABILITY-MATRIX.md) |

---

## 1. Contract Design Principles

Component contracts bridge shared TypeScript definitions and separated Web/Native implementations (`EVRA-DOC-005`). Unresolved Phase 00 decisions (`Q-002`, `Q-003`, `Q-007`, `Q-019`, `Q-020`) are explicitly flagged as dependencies rather than prematurely resolved.

---

## 2. Component Behavior & API Requirements (`CBR-001`–`CBR-016`)

| ID | Topic | Requirement Statement | Origin | Priority | Platform | Dependencies | Acceptance Criteria | Verification | Status |
|---|---|---|---|---|---|---|---|---|---|
| `CBR-001` | Component Naming Conventions | Public component identifiers MUST use `PascalCase`, compound sub-parts MUST follow a consistent parent-prefixed or dot-notation convention decided in Phase 02, and category slugs MUST follow kebab-case. | `ENGINEERING_RECOMMENDATION` (`SRC-003` Sec. 4, 7) | `P0` | `SHARED` | `Q-007`, `Q-020` | Naming rules verified in Phase 02 API ADR and 100% of Phase 04 component specs. | `INSPECTION` | `APPROVED` |
| `CBR-002` | Prop API Consistency | Shared visual/state props MUST use standardized names (`variant`, `color`, `size`, `disabled`, `loading`, `value`, `defaultValue`, `open`, `defaultOpen`) instead of component-prefixed synonyms (e.g., avoid `buttonType` or `dialogOpen`). | `SOURCE_MATERIAL` (`SRC-002` L393–425) | `P0` | `SHARED` | `FR-004` | Phase 04 API review rejects inconsistent component-prefixed prop names. | `INSPECTION` | `APPROVED` |
| `CBR-003` | Controlled & Uncontrolled Consistency | Interactive stateful components supporting controlled mode (`FR-007`) and optional uncontrolled mode (`FR-008`) MUST follow consistent `value`/`onChange` (or `open`/`onOpenChange`) and `defaultValue`/`defaultOpen` contracts and warn in development on mode switches. | `SOURCE_MATERIAL` (`SRC-002` L427–442) | `P0` | `SHARED` | `FR-007` | Unit tests verify controlled parity (`P0`), uncontrolled defaults where supported, and mode-switch dev warnings. | `TEST` | `APPROVED` |
| `CBR-004` | Explicit Default Values | Every optional component prop MUST specify its default value in TypeScript/JSDoc and component specification tables so JS and TS consumers observe identical defaults. | `ENGINEERING_RECOMMENDATION` | `P1` | `SHARED` | `FR-044`, `FR-046` | Prop tables in `EVRA-COMP-xxx` list explicit defaults matching runtime behavior. | `INSPECTION` | `APPROVED` |
| `CBR-005` | Cross-Platform vs. Idiomatic Event Contracts | State-change callbacks (`onChange`, `onValueChange`, `onOpenChange`) MUST share consistent signatures across platforms; activation callbacks (`onClick` on web vs. `onPress` across platforms per `SRC-003` L517) MUST remain flagged until `Q-019` is resolved by ADR. | `SOURCE_MATERIAL` (`SRC-003` L517) | `P0` | `PLATFORM_ADAPTED` | `Q-019` | Phase 02 API ADR explicitly settles web `onClick` vs. unified `onPress` contract. | `ANALYSIS` | `APPROVED` |
| `CBR-006` | Single Source of State Ownership | A component MUST never duplicate or fork controlled external state internally in a way that drifts from incoming prop updates. | `APPROVED_PROJECT_BASELINE` (`EVRA-DOC-005`) | `P0` | `SHARED` | `FR-007`, `FR-009` | Controlled prop-update tests confirm immediate DOM/Native synchronization with zero stale state. | `TEST` | `APPROVED` |
| `CBR-007` | Domain-Agnostic API Boundaries | Component APIs MUST NOT accept domain-specific business objects, HTTP endpoints, or routing state; data MUST pass as generic primitives/render props/children. | `APPROVED_PROJECT_BASELINE` (`EVRA-DOC-009`) | `P0` | `SHARED` | `FR-019`, `Q-021` | API reviews reject business-entity-coupled props in core component specs. | `INSPECTION` | `APPROVED` |
| `CBR-008` | Predictable Children & Slot Composition | Components MUST use standard `children` for primary content and named slot props or compound sub-components (`Header`, `Content`, `Actions`, `icon`) for secondary regions. | `ENGINEERING_RECOMMENDATION` (`SRC-003` Sec. 7) | `P1` | `PLATFORM_ADAPTED` | `FR-002`, `Q-007` | Complex widget specs define explicit slot/sub-component composition contracts. | `INSPECTION` | `PROPOSED` |
| `CBR-009` | Web Ref Forwarding | Web components wrapping a primary DOM element MUST forward `ref` cleanly to the underlying semantic DOM node (supporting React 18 `forwardRef` or React 19 `ref`-as-prop once `Q-001` resolves). | `SOURCE_MATERIAL` (`SRC-002` L423) | `P0` | `WEB_ONLY` | `FR-006`, `Q-001` | Ref tests verify `ref.current` points to the expected `HTMLElement` instance. | `TEST` | `APPROVED` |
| `CBR-010` | Native Ref Compatibility | Native interactive components MUST forward refs to their underlying React Native host primitive where supported by React Native. | `ENGINEERING_RECOMMENDATION` | `P1` | `NATIVE_ONLY` | `FR-006`, `Q-001` | Native ref tests verify host ref access (e.g., `TextInput.focus()`). | `TEST` | `APPROVED` |
| `CBR-011` | Justified Polymorphism / Element Customization | Web components requiring semantic tag flexibility (e.g., `Typography`, link-buttons) SHOULD support an explicit polymorphism mechanism (`as`, `asChild`, or render-prop evaluated in Phase 02 ADR) without breaking TypeScript inference or accessibility; components fixed to one host tag may omit polymorphism. | `ENGINEERING_RECOMMENDATION` (`SRC-001` Sec. 8 Radix/Base UI) | `P2` | `WEB_ONLY` | `Q-007`, `FR-016` | Phase 02 ADR evaluates `as` vs. `asChild`/render-prop trade-offs; polymorphic components pass TS & role tests. | `TEST` | `PROPOSED` |
| `CBR-012` | Fail-Fast Context & Misuse Diagnostics | Compound sub-components rendered outside their parent provider/root MUST throw a clear, actionable error identifying the missing parent component rather than failing with undefined property errors. | `ENGINEERING_RECOMMENDATION` | `P1` | `SHARED` | `FR-002` | Unit tests assert contextual error messages (`DXR-008`) when compound sub-parts render standalone. | `TEST` | `APPROVED` |
| `CBR-013` | Non-Throwing Graceful Optional Props | Optional visual props (e.g., missing optional icon or empty children where allowed) MUST degrade gracefully without runtime exceptions in JS or TS consumers. | `ENGINEERING_RECOMMENDATION` | `P1` | `SHARED` | `FR-046` | Render tests with minimal/omitted optional props pass without uncaught errors. | `TEST` | `APPROVED` |
| `CBR-014` | Standard 8-Stage Component Lifecycle | Every EVRA UI component MUST progress through `Planning -> Design -> Architecture -> Web -> Native -> Testing -> Documentation -> Release` with explicit acceptance criteria (`SRC-003` Sec. 9). | `SOURCE_MATERIAL` (`SRC-003` L681–747) | `P0` | `SHARED` | `FR-043` | Release gates verify all lifecycle checklist artifacts exist before marking a component stable. | `INSPECTION` | `APPROVED` |
| `CBR-015` | Documented Platform API Differences | Wherever Web and Native component APIs diverge (e.g., `className` vs. `style`, `href` vs. `onPress`, hover vs. press), differences MUST be explicitly specified in `EVRA-COMP-xxx` specs (`FR-043`) prior to consumer doc publication (`FR-044`). | `APPROVED_PROJECT_BASELINE` (`EVRA-DOC-005`) | `P0` | `PLATFORM_ADAPTED` | `FR-006`, `FR-043` | Every dual-platform `EVRA-COMP-xxx` spec includes a dedicated "Web vs. Native Differences" table. | `INSPECTION` | `APPROVED` |
| `CBR-016` | Type-Safe Generic Inference | Generic interactive components (such as typed `Select`/`Autocomplete`/`Table`) MUST infer item/value types cleanly in TypeScript without requiring explicit manual generic annotations in common usage. | `ENGINEERING_RECOMMENDATION` | `P1` | `SHARED` | `FR-046`, `DXR-003` | Type-level tests confirm generic value callbacks infer item types accurately. | `TEST` | `PROPOSED` |
