# M05.6 Component Token Mapping Governance

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-598` |
| **Title** | M05.6 Component Token Mapping Governance |
| **Version** | `1.0.1` |
| **Status** | `APPROVED` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Design Systems Architect & Token Mapping Lead |
| **Reviewer** | `Ezhil` *(Maintainer Review Gate; authoritative approvals via `EVRA-DOC-597`)* |
| **Purpose** | Establish normative rules, minimal token-assignment discipline, compound ownership, Light/Dark & Web/Native separation, and validation criteria governing the 155-component token mapping (`EVRA-COMP-001`–`155`). |
| **Scope** | Phase 05 Milestone M05.6 (`EVRA-DOC-598`–`615`); zero runtime source code or frozen Phase 03 modifications. |
| **Related Documents** | [10-PHASE-05-MAINTAINER-APPROVAL-RECORD.md](../10-PHASE-05-MAINTAINER-APPROVAL-RECORD.md), [01-MASTER-155-COMPONENT-TOKEN-MAPPING-MATRIX.md](./01-MASTER-155-COMPONENT-TOKEN-MAPPING-MATRIX.md), [04-LAYER-3-AND-COMPONENT-SUBSCALES.md](../04-LAYER-3-AND-COMPONENT-SUBSCALES.md) |

## Change History

| Version | Date | Author | Summary of Change | Approval Status |
|---|---|---|---|---|
| `1.0.0` | `2026-12-17` | Principal Design Systems Architect | Authored M05.6 component token mapping deliverable atop `EVRA-DOC-597` (`db12c9f`). | `IN_REVIEW` |
| `1.0.1` | `2026-12-17` | Documentation Governance Engineer *(Maintainer Authority: Ezhil)* | Promoted `IN_REVIEW` -> `APPROVED` under `DEC-P5-M058-001` (`ACCEPT_M05_8_CLOSURE`, [`EVRA-DOC-625`](../16-PHASE-05-MAINTAINER-FINAL-DECISION-RECORD.md)); technical content, carried scalar notes, technical risks, and `NOT_TESTED` runtime gates preserved. | `APPROVED` |

---
## 1. Authoritative Baseline (`EVRA-DOC-597`)

Per [10-PHASE-05-MAINTAINER-APPROVAL-RECORD.md](../10-PHASE-05-MAINTAINER-APPROVAL-RECORD.md) (`EVRA-DOC-597`, `APPROVED`), EVRA UI operates on ratified Phase 05 visual primitives and semantic roles (`EVRA-DOC-588`–`596`), with `M05.6` and `M05.7` required to map and verify all `155` canonical specifications (`EVRA-COMP-001`–`155`) prior to `M05.8` handover. **`M05.9` runtime implementation remains NOT AUTHORIZED.**

## 2. Mandatory Minimal-Mapping & Separation Rules

1. **Need-Driven Assignment:** Map ONLY token families actually rendered by the component (`28`-field specification). Non-visual behavioral wrappers (`19` infrastructure primitives in Domain `08`) and transparent layout boxes (`7` layout primitives + `BreakpointShow`) carry explicit `N/A` visual entries (`0` synthetic color inflation).
2. **Layer 2 Reuse First:** Layer 3 tokens (`--evra-<comp>-*`) are created ONLY when component-specific override surfaces or differentiations are justified (`80` unique component slots across canonical visual controls). Composite wrappers (`ButtonGroup`, `SplitButton`, `ToastProvider`, `BarChart`–`Sparkline`) inherit parent/canonical tokens rather than duplicating identical slots.
3. **Immutable Classifications Preserved:** Every record preserves frozen `EVRA-ADR-003` architecture classification (`35` `STYLED_ONLY`, `33` `STYLED_WITH_BASIC_BEHAVIOR`, `87` `HEADLESS_AND_STYLED`) and `EVRA-DOC-151` platform coverage (`136` `SHARED_CONTRACT_WEB_NATIVE`, `15` `WEB_PRIMARY_NATIVE_ADAPTED`, `4` `WEB_ONLY`).
4. **Approved Accessibility Restrictions Enforced:**
   * `color.text.muted` (`#62748E` Light = `4.35:1` on `color.surface.subtle` `#F1F5F9`) MUST NOT be assigned to small body/badge/tab/table-header text atop subtle surfaces (`DES-PROP-010`); mapped components enforce `color.text.secondary` (`6.92:1`).
   * Categorical charts (`EVRA-COMP-082`–`087`) enforce `1px–2px` `color.surface.default` separating gaps plus SVG patterns/markers (`DES-PROP-006`).
5. **Strict Web / Native Isolation:** Web contracts consume `@layer evra` CSS Modules and `--evra-*` custom properties; Native contracts consume `ThemeSchema.tokens` + `StyleSheet.create` + `hitSlop` + `allowFontScaling`, with `N/A (WEB_ONLY)` enforced for `Kbd`, `SkipLink`, `ClientOnly`, and `ThemeInitScript`.

## 3. Complete `M05.6` Package Index (`EVRA-DOC-598`–`615`)

| Doc ID | Deliverable | Coverage | Status |
|---|---|---|---|
| `EVRA-DOC-598` | Component Mapping Governance | Normative rules & scope | `IN_REVIEW` |
| `EVRA-DOC-599` | Master `155`-Component Matrix | `EVRA-COMP-001`–`155` | `IN_REVIEW` |
| `EVRA-DOC-600`–`607` | Domain `01`–`08` Detailed Mappings (`28` fields each) | All `155` canonical specs | `IN_REVIEW` |
| `EVRA-DOC-608` | Layer 2 Semantic Dependency Matrix | `182` approved L2 roles | `IN_REVIEW` |
| `EVRA-DOC-609` | Layer 3 Component Token Registry | `80` deduplicated L3 slots | `IN_REVIEW` |
| `EVRA-DOC-610` | Light & Dark Theme Mapping Matrix | Dual-mode verification | `IN_REVIEW` |
| `EVRA-DOC-611` | Web & Native Adaptation Matrix | `155` platform boundaries | `IN_REVIEW` |
| `EVRA-DOC-612` | Component-State Coverage Matrix | Web vs Native states | `IN_REVIEW` |
| `EVRA-DOC-613` | Accessibility & Contrast Traceability Matrix | WCAG 2.2 AA & RN AT | `IN_REVIEW` |
| `EVRA-DOC-614` | Unresolved Mapping Register | Carried non-color constants | `IN_REVIEW` |
| `EVRA-DOC-615` | Validation & `M05.6` Completion Report | Programmatic QA summary | `IN_REVIEW` |
