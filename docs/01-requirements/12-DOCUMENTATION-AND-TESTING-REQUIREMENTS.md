# Documentation and Testing Requirements

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-025` |
| **Title** | Documentation and Testing Requirements |
| **Version** | `1.2.0` |
| **Status** | `APPROVED` |
| **Approved Date** | `2026-12-16` |
| **Approved By** | `Ezhil` |
| **Owner** | QA Lead & Documentation Governance Lead |
| **Created Date** | `2026-12-16` |
| **Updated Date** | `2026-12-16` |
| **Purpose** | Define tool-agnostic requirements (`DTR-001`–`DTR-014`) for component/API/accessibility/platform/theming/migration documentation and unit/integration/a11y/visual/cross-platform/release testing. |
| **Scope** | Documentation quality gates and verification outcomes across Phases 02–08; specific test runners (`Q-017`) and CI doc tools (`Q-006`) remain open Phase 02/06 decisions. |
| **Related Documents** | [07-DOCUMENTATION-GOVERNANCE.md](../00-overview/07-DOCUMENTATION-GOVERNANCE.md), [08-NON-FUNCTIONAL-REQUIREMENTS.md](./08-NON-FUNCTIONAL-REQUIREMENTS.md), [10-ACCESSIBILITY-REQUIREMENTS.md](./10-ACCESSIBILITY-REQUIREMENTS.md), [11-DEVELOPER-EXPERIENCE-REQUIREMENTS.md](./11-DEVELOPER-EXPERIENCE-REQUIREMENTS.md), [14-REQUIREMENTS-TRACEABILITY-MATRIX.md](./14-REQUIREMENTS-TRACEABILITY-MATRIX.md), [19-REQUIREMENTS-DECISION-REGISTER.md](./19-REQUIREMENTS-DECISION-REGISTER.md) |

---

## 1. Tooling Neutrality Guardrail

Per `Q-006` and `Q-017`, Phase 01 does **not** mandate specific test frameworks or doc portals (such as Vitest, Jest, Playwright, Storybook, or RNTL). `DTR-001`–`DTR-014` specify **required documentation artifacts and verifiable testing outcomes** independently of tool selection.

---

## 2. Documentation Requirements (`DTR-001`–`DTR-007`)

| ID | Area | Requirement Statement | Origin | Priority | Platform | Dependencies | Acceptance Criteria | Verification | Status |
|---|---|---|---|---|---|---|---|---|---|
| `DTR-001` | **Component Documentation Completeness** | Every public component MUST have a dedicated documentation page covering purpose, classification (`STYLED_ONLY` / `STYLED_WITH_BASIC_BEHAVIOR` / `HEADLESS_AND_STYLED`), anatomy, variants, and states. | `APPROVED_PROJECT_BASELINE` (`EVRA-DOC-008`, `SRC-003` L720) | `P1` | `SHARED` | `FR-043`, `FR-044` | Docs audit confirms 100% of released components have complete overview pages. | `INSPECTION` | `APPROVED` |
| `DTR-002` | **Synchronized API Reference** | Every public component, hook, and theme helper MUST document all props/parameters, types, defaults, and return values synchronized with TypeScript definitions. | `SOURCE_MATERIAL` (`SRC-002` L529; `SRC-003` L737) | `P1` | `SHARED` | `CBR-004`, `FR-044` | API docs reference tables list all public props, types, and defaults accurately (`NFR-024`). | `INSPECTION` | `APPROVED` |
| `DTR-003` | **Runnable Usage Examples** | Documentation MUST include minimal, realistic, type-checked examples demonstrating controlled, uncontrolled, and variant/customization usage. | `SOURCE_MATERIAL` (`SRC-002` L32; `SRC-003` L744) | `P1` | `PLATFORM_ADAPTED` | `DXR-007` | Automated doc-example typecheck passes with `0` compilation errors. | `TEST` | `APPROVED` |
| `DTR-004` | **Accessibility Documentation** | Every interactive component doc MUST specify semantic HTML/native roles, keyboard shortcuts (web), screen-reader notes (ARIA / VoiceOver / TalkBack), and consumer labeling responsibilities. | `APPROVED_PROJECT_BASELINE` (`EVRA-DOC-006`, `023`) | `P1` | `PLATFORM_ADAPTED` | `FR-034`, `A11Y-001`–`A11Y-010`, `A11Y-012`–`A11Y-016`, `A11Y-018`–`A11Y-020` | Every interactive component page includes a completed Accessibility section. | `INSPECTION` | `APPROVED` |
| `DTR-005` | **Platform Differences Documentation** | Dual-platform component docs MUST document Web vs. Native behavioral, prop, and styling differences explicitly (`CBR-015`). | `APPROVED_PROJECT_BASELINE` (`EVRA-DOC-005`, `SRC-003` L721) | `P1` | `PLATFORM_ADAPTED` | `CBR-015`, `DXR-014` | Platform comparison section present on 100% of dual-platform components. | `INSPECTION` | `APPROVED` |
| `DTR-006` | **Theming & Token Documentation** | Documentation MUST provide a dedicated theming guide covering raw tokens, semantic tokens, light/dark modes, nested providers, CSS Variables (web), and `StyleSheet` theme resolution (native). | `SOURCE_MATERIAL` (`SRC-002` Sec. 6; `EVRA-DOC-020`) | `P1` | `PLATFORM_ADAPTED` | `TSR-001`–`TSR-016` | Theming docs cover both web and native provider setups with verified examples. | `INSPECTION` | `APPROVED` |
| `DTR-007` | **Migration & Upgrade Guides** | Every minor release introducing deprecations and every major release with breaking changes MUST include a dedicated migration guide with before/after examples. | `APPROVED_PROJECT_BASELINE` (`EVRA-DOC-002`) | `P1` | `SHARED` | `NFR-029`, `RCR-003` | Release review verifies migration guide exists before tagging any major/deprecating release (`RCR-005`). | `INSPECTION` | `APPROVED` |

---

## 3. Testing & Verification Requirements (`DTR-008`–`DTR-014`)

| ID | Area | Requirement Statement | Origin | Priority | Platform | Dependencies | Acceptance Criteria | Verification | Status |
|---|---|---|---|---|---|---|---|---|---|
| `DTR-008` | **Tiered Testing Strategy** | EVRA UI MUST enforce a proportional testing strategy matched to component complexity (`SRC-003` L747): unit logic tests, rendering/interaction tests, accessibility tests, and type tests without forcing superfluous keyboard tests onto static visual primitives (`STYLED_ONLY`). | `SOURCE_MATERIAL` (`SRC-003` L714–747) | `P0` | `SHARED` | `FR-001`, `Q-017` | Phase 02/06 testing standard maps required test suites per component tier. | `INSPECTION` | `APPROVED` |
| `DTR-009` | **Unit Testing (Shared & Pure Logic)** | Shared state models, controlled/uncontrolled hooks, theme merging utilities, and token helpers MUST have deterministic unit tests covering edge cases and failure modes (`NFR-027`). | `APPROVED_PROJECT_BASELINE` (`EVRA-DOC-005`) | `P0` | `SHARED` | `FR-009`, `NFR-027`, `Q-017` | Unit suite runs in pure Node/TS and passes 100% of shared logic test cases (`TARGET_PENDING` for coverage % — governed by `DEC-P1-002` `APPROVED` 4-step benchmark PR process in `EVRA-DOC-021` Sec. 3). | `TEST` | `APPROVED` |
| `DTR-010` | **Component Interaction & Integration Testing** | Interactive components (`STYLED_WITH_BASIC_BEHAVIOR`, `HEADLESS_AND_STYLED`) MUST have automated interaction tests covering click/press, keyboard navigation, controlled/uncontrolled transitions, disabled/loading suppression, and compound composition. | `SOURCE_MATERIAL` (`SRC-003` L609, L716) | `P0` | `PLATFORM_ADAPTED` | `FR-007`–`FR-012`, `Q-017` | Interaction test suite executes in CI across web and native test environments. | `TEST` | `APPROVED` |
| `DTR-011` | **Automated & Manual Accessibility Testing** | Interactive web and native components MUST pass automated accessibility assertions (ARIA roles/states against `WCAG 2.2 Level AA` per `DEC-P1-001`, labels, native accessibility props) supplemented by manual keyboard and screen-reader (NVDA/VoiceOver/TalkBack) verification before marking stable (without claiming legal certification). | `EXTERNAL_STANDARD` (`EVRA-DOC-023`, `DEC-P1-001`) | `P0` | `PLATFORM_ADAPTED` | `A11Y-001`–`A11Y-005`, `A11Y-007`–`A11Y-009`, `A11Y-012`–`A11Y-015`, `Q-017` | Zero critical/serious automated a11y failures + recorded manual check evidence per interactive component (`WCAG 2.2 AA` / APG / mobile guidelines). | `TEST` | `APPROVED` |
| `DTR-012` | **Visual Regression & Theme Mode Testing** | Styled components SHOULD support visual/snapshot verification across primary variants, sizes, interaction states, and light/dark modes (`SRC-003` L236); static structural spacers without styling states may omit snapshot baselines. | `SOURCE_MATERIAL` (`SRC-003` L236) | `P2` | `PLATFORM_ADAPTED` | `NFR-022`, `Q-017` | Visual verification strategy defined in Phase 06 covers light/dark & variant states. | `DEMONSTRATION` | `PROPOSED` |
| `DTR-013` | **Cross-Platform Boundary & Bundler Testing** | Automated tests MUST verify that web outputs build cleanly in React & Next.js (SSR + client) and native outputs build cleanly in React Native & Expo Metro with zero cross-platform imports (`FR-039`). | `APPROVED_PROJECT_BASELINE` (`EVRA-DOC-005`, `009`) | `P0` | `PLATFORM_ADAPTED` | `FR-037`–`FR-039`, `PLR-002`, `PLR-009`, `PLR-012` | CI integration smoke apps build and pass without SSR errors, Metro errors, or runtime leaks. | `TEST` | `APPROVED` |
| `DTR-014` | **Independent Release Verification Gate** | No release or FlowPilot implementation task MAY be marked complete without executing recorded verification commands (typecheck, lint, unit, interaction, a11y, build/pack checks) and capturing actual passing outputs (`EVRA-DOC-008` Sec. 9.2). | `APPROVED_PROJECT_BASELINE` (`EVRA-DOC-008`) | `P0` | `SHARED` | `FR-047`, `EVRA-DOC-008` | Release audit records reproducible verification command outputs with exit code `0` (`RCR-009`). | `INSPECTION` | `APPROVED` |
