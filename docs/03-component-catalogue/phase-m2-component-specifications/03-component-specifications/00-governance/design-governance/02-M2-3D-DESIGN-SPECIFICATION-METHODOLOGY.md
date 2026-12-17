# Phase 04 M2.3-D — Design Specification Methodology & Terminology Glossary

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-565` |
| **Title** | Phase 04 M2.3-D — Design Specification Methodology & Terminology Glossary |
| **Version** | `1.0.0` |
| **Status** | `READY_FOR_REVIEW` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Design Systems Architect & Cross-Platform Component Architect |
| **Reviewer** | `Ezhil` *(Maintainer Review Gate)* |
| **Purpose** | Establish canonical design glossary (22 terms), component-archetype tailoring rules, and staged pilot-to-catalogue workflow. |
| **Scope** | Standardizes Section 16 terminology across all 155 EVRA UI component design specifications. |
| **Related Documents** | [01-M2-3D-DESIGN-ENHANCEMENT-OVERVIEW.md](./01-M2-3D-DESIGN-ENHANCEMENT-OVERVIEW.md), [03-M2-3D-COMPONENT-DESIGN-TEMPLATE.md](./03-M2-3D-COMPONENT-DESIGN-TEMPLATE.md) |

## Change History

| Version | Date | Author | Summary of Change | Approval Status |
|---|---|---|---|---|
| `1.0.0` | `2026-12-17` | Principal Design Systems Architect | Initial M2.3-D design governance artifact atop `a835680e` (`EVRA-DOC-050` / `EVRA-ADR-006` compliant). | `READY_FOR_REVIEW` |

---
## 1. Standardized Design Terminology (`22` Binding Definitions)

| Term | Authoritative EVRA UI Definition |
|---|---|
| **Anatomy** | Complete hierarchical structural breakdown of visual parts, slots, and conditional surfaces composing one component. |
| **Region** | Distinct spatial zone inside a composite layout (e.g., `Dialog.Header`, `Table.Footer`, `AppShell.Sidebar`). |
| **Part** | Named atomic structural element inside anatomy (`Track`, `Thumb`, `Bullet`, `LeadingIcon`, `Label`). |
| **Slot** | Consumer-customizable mount point (`startIcon`, `endIcon`, `header`, `emptyState`, `renderItem`) preserving layout geometry. |
| **Surface** | Visual plane carrying background fill, optional border stroke, and semantic contrast relationship (`canvas`, `surface`, `raised`). |
| **Container** | Structural wrapper enforcing padding, spacing, width cap, or border containment without semantic widget affordance. |
| **Trigger** | Focusable interactive control initiating open, toggle, expand, select, or action execution (`Button`, `Select.Trigger`). |
| **Content** | Primary child payload rendered inside an owner surface or floating panel (`Dialog.Content`, `Accordion.Content`). |
| **Indicator** | Non-text or micro-status glyph communicating state without relying solely on hue (`Spinner`, `CheckGlyph`, `StatusDot`). |
| **Affordance** | Visual cue signaling possible interaction (`elevation`, cursor pointer, chevron rotation, focus ring, drag grip dots). |
| **Variant** | Named chromatic/structural treatment altering visual hierarchy without changing semantic component role (`solid`, `outline`, `ghost`). |
| **Size** | Discrete dimensional scale preset controlling target box, internal padding, typography step, and icon geometry. |
| **Density** | Vertical/horizontal compactness multiplier (`compact`, `normal`, `comfortable`) applied to multi-row containers (`Table`, `List`). |
| **State** | Observable appearance shift driven by pointer, keyboard, focus, async, validation, or expanded/open lifecycle transitions. |
| **Responsive Behavior** | Deterministic layout, stacking, truncation, or overlay-sheet transformation across `xs`–`xl` breakpoints. |
| **Visual Hierarchy** | Relative prominence communicated via foreground luminance, weight, size scale, elevation, and negative space. |
| **Composition** | Validated parent-child assembly combining foundation leaves, compound parts, and slots strictly down the dependency DAG. |
| **Overlay** | Floating or modal layer rendered above document flow via `Portal`/`Modal` + backdrop `Overlay` + `zIndex` tokens. |
| **Elevation** | Perceived Z-depth hierarchy conveyed cleanly through light-mode shadows + dark-mode lightness steps (`ADR-005`/`006`). |
| **Motion** | Purposeful property transition governed by `motion.duration.*` / `easing.*` tokens and suppressed safely under `ReducedMotionProvider`. |
| **Design Token** | Named Layer 1 primitive (`space.*`, `radius.*`), Layer 2 semantic role (`action.primary.bg`), or Layer 3 `--evra-<comp>-*` binding. |
| **Platform Adaptation** | Explicit visual divergence honoring Web DOM/CSS conventions vs Native iOS/Android typography, safe areas, touch bounds, and sheets. |

## 2. Archetype-Driven Depth Tailoring (`Section 7` Enforcement)

Design specifications adapt proportional focus cleanly across the `8` architectural families — layout primitives emphasize box-model/wrapping, inputs emphasize label/helper/error/focus geometry, navigation emphasizes active indicators/overflow, data widgets emphasize density/truncation/virtualization, feedback overlays emphasize layering/dismissal/motion, specialized widgets emphasize internal multi-region precision controls, and headless infrastructure specifies **zero synthetic color variants** while detailing DOM/RN rendering boundaries cleanly.
