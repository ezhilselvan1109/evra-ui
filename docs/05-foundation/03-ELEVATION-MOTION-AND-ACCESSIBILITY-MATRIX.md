# Phase 05 — Elevation, Motion and Accessibility Matrix

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-590` |
| **Title** | Phase 05 — Elevation, Motion and Accessibility Matrix |
| **Version** | `1.0.2` |
| **Status** | `APPROVED` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Purpose** | Specify candidate elevation and motion scales and define the accessibility verification matrix required before design-token ratification. |
| **Scope** | Web and Native shadows, dark-surface hierarchy, scrims, z-index, motion, reduced motion, contrast and interaction geometry. |
| **Related Documents** | [Governance](./00-PHASE-05-DESIGN-FOUNDATION-GOVERNANCE.md), [Color proposal](./01-COLOR-PALETTE-AND-SEMANTIC-TOKENS.md), [Typography and geometry](./02-TYPOGRAPHY-SPACING-AND-LAYOUT-SCALES.md), [Accessibility architecture](../02-architecture/16-ACCESSIBILITY-ARCHITECTURE.md) |

## Change History

| Version | Date | Author | Summary of Change | Approval Status |
|---|---|---|---|---|
| `1.0.0` | `2026-12-17` | Principal Design Systems Architect | Initial elevation, motion, and accessibility verification matrix (`eef0165`). | `IN_REVIEW` |
| `1.0.1` | `2026-12-17` | Principal Design Systems Architect & Delivery Lead | Added dated historical reconciliation addendum linking `EVRA-DOC-595`, `597`, `613`, `617`, and `623`. | `IN_REVIEW` |
| `1.0.2` | `2026-12-17` | Documentation Governance Engineer *(Maintainer Authority: Ezhil)* | Promoted `IN_REVIEW` -> `APPROVED` under `DEC-P5-M058-001` (`ACCEPT_M05_8_CLOSURE`, [`EVRA-DOC-625`](./16-PHASE-05-MAINTAINER-FINAL-DECISION-RECORD.md)); technical content, carried scalar notes, technical risks, and `NOT_TESTED` runtime gates preserved. | `APPROVED` |

## 1. Status

The scales in this document are `PROPOSED`. The accessibility requirements already approved in EVRA-DOC-052 remain authoritative. This document does not relax or replace them.

## 2. Elevation Model

Use semantic elevation levels rather than exposing arbitrary shadow parameters to components.

| Level | Semantic use | Web candidate | Native candidate |
|---|---|---|---|
| 0 | Flat / canvas | no shadow | no shadow |
| 1 | Raised control/card | subtle 0 1px 2px shadow | low elevation / subtle iOS shadow |
| 2 | Floating surface | 0 4px 12px shadow | medium elevation |
| 3 | Popover/menu | 0 8px 24px shadow | higher elevation |
| 4 | Modal surface | 0 16px 40px shadow | modal elevation |
| 5 | High overlay | 0 24px 56px shadow | highest practical overlay elevation |

These are descriptive candidate tiers, not final CSS shadow strings. A single shadow tuple cannot guarantee visual parity between CSS, iOS and Android.

### 2.1 Platform Mapping

- Web: use layered `box-shadow` values with neutral shadow color; keep shadow tokens in the token/elevation layer, not inline component literals.
- iOS: map semantic tiers to `shadowColor`, `shadowOffset`, `shadowOpacity`, and `shadowRadius`.
- Android: map to `elevation` and account for clipping, parent overflow, and API-level rendering.
- Dark mode: elevation must also use surface luminance/tint differentiation. Black shadows alone are insufficient on dark canvases.
- Overlays: scrim opacity is a separate semantic token from surface elevation.

## 3. Motion Scale

| Token | Candidate duration | Intended use |
|---|---:|---|
| `motion.duration.instant` | 0ms | Reduced motion / immediate state |
| `motion.duration.fast` | 100ms | Hover/pressed feedback |
| `motion.duration.normal` | 180ms | Common transitions |
| `motion.duration.slow` | 240ms | Disclosure/overlay |
| `motion.duration.slower` | 320ms | Deliberate transitions |

Candidate easing:
- `standard`: cubic-bezier(0.2, 0, 0, 1)
- `emphasized`: cubic-bezier(0.2, 0, 0, 1) pending motion review; do not duplicate names with identical curves in final tokens.
- `decelerate`: cubic-bezier(0, 0, 0.2, 1)
- `accelerate`: cubic-bezier(0.4, 0, 1, 1)

Use motion to communicate state change, not as decoration. Avoid animating layout dimensions when opacity/transform can provide equivalent feedback without layout thrashing.

## 4. React Native BottomSheet Spring Proposal

For `DES-PROP-003` and the EVRA-DOC-579 gap, propose named presets rather than exposing one global spring:
- `gentle`: lower stiffness, moderate damping for non-urgent settling;
- `standard`: balanced stiffness/damping for normal sheet movement;
- `snappy`: higher stiffness and damping for short, controlled settling.

Exact tension, friction, stiffness, damping and mass values are intentionally not assigned here because the repository must first identify the animation engine and its parameter model. Do not copy arbitrary React Native Animated/Reanimated parameters across incompatible engines.

## 5. Reduced Motion

Web must honor `prefers-reduced-motion: reduce`; Native must honor the platform accessibility reduced-motion preference. The exact event subscription requirement `A11Y-019` remains proposed and is handled as a draft decision package in EVRA-DOC-592.

When reduced motion is active:
- remove non-essential movement and parallax;
- replace long transitions with immediate state changes or minimal opacity changes;
- preserve essential status feedback;
- do not remove focus, selection or loading state information.

## 6. Z-Index Proposal

Existing approved strata include `base`, `sticky`, `dropdown`, `overlay`, `modal`, `toast`. Tooltip ordering and nested overlay rules need explicit reconciliation before extending the schema.

Candidate conceptual ordering:
`base < sticky < dropdown < overlay/backdrop < modal < popover < toast < tooltip`.

Do not assume this sequence can be represented by arbitrary consecutive numbers. Define a stable numeric scale and portal ownership policy after reviewing overlay interactions. Native uses platform modal/portal presentation, not Web z-index values.

## 7. Accessibility Verification Matrix

| Concern | Required baseline | Evidence required |
|---|---|---|
| Normal text contrast | >= 4.5:1 | Computed semantic foreground/background pair matrix |
| Large text contrast | >= 3:1 | Pair matrix with typography classification |
| Non-text UI / focus | >= 3:1 where applicable | Focus/border/icon state matrix |
| Web focus visibility | WCAG 2.2 AA | Keyboard and focus-visible review |
| Focus not obscured | SC 2.4.11 | Scroll/overlay behavior evidence |
| Web target size | >= 24x24 CSS px or documented exception | Geometry inspection |
| iOS target area | >= 44x44 pt | Native hitSlop spec |
| Android target area | >= 48x48 dp | Native hitSlop spec |
| Native font scaling | allowFontScaling | Large text/no clipping review |
| Reduced motion | platform preference respected | Web media query and Native behavior specification |
| Forced colors | A11Y-011 remains PROPOSED | Decision package and future forced-colors verification |

## 8. Chart Accessibility

For `DES-PROP-006`, use color plus redundant encodings such as marker shapes, line patterns, direct labels, or textures. The 8 categorical colors must be distinguishable against both Light and Dark chart surfaces. Contrast against the chart surface and pairwise series distinguishability are separate checks.

## 9. Validation Limits

This document is a specification proposal. No browser rendering, Native device rendering, VoiceOver, TalkBack, Playwright, axe, or automated runtime test has been executed as part of this documentation artifact. Contrast ratios in EVRA-DOC-588 are mathematical calculations for listed pairs only; full matrix coverage remains pending.

---

## Historical Reconciliation Addendum (`2026-12-17`)

> [!NOTE]
> Preserves the original `v1.0.0` authoring snapshot above intact while documenting subsequent contrast proof and accessibility traceability closure.

1. **Design & Requirement Approval (`EVRA-DOC-597`):** Section `1` (`PROPOSED`) predates [`EVRA-DOC-597`](./10-PHASE-05-MAINTAINER-APPROVAL-RECORD.md) (`APPROVED`, `2026-12-17`), which formally ratified baseline elevation/motion contracts (`DES-UNRES-001`), Dark-surface elevation hierarchy (`DES-PROP-009`), subtle-surface contrast boundaries (`DES-PROP-010`), and accessibility decisions `A11Y-011` (`forced-colors`), `A11Y-017` (RN hardware keyboard/switch navigation), and `A11Y-019` (RN reduced-motion listener).
2. **Matrix Coverage & Audit Status:** Complete mathematical WCAG 2.2 AA Light/Dark contrast validation was subsequently authored in [`EVRA-DOC-595`](./08-WCAG-CONTRAST-VALIDATION-MATRIX.md) (`v1.0.0`), mapped across all `155 / 155` canonical components in [`EVRA-DOC-613`](./component-token-mapping/15-ACCESSIBILITY-AND-CONTRAST-TRACEABILITY-MATRIX.md), and audited under [`EVRA-DOC-617`](./qa-m05-7/02-M05-7-CONSISTENCY-NAMING-AND-TRACEABILITY-AUDIT.md) (closing `M057-DEF-001` across `46` subtle-surface component records). Exact `opacity.*` decimals, `emphasized` curve naming, and numeric `zIndex` integers remain carried M05.9 constants (`EVRA-DOC-614`).
3. **Runtime Testing Unchanged:** Live browser rendering, Playwright/`axe-core`/`forced-colors` checks, and Native VoiceOver/TalkBack device runs remain **`NOT_TESTED`** ([`EVRA-DOC-623`](./14-RUNTIME-VERIFICATION-GATE-REGISTER.md), `M057-RUN-02..03`). This document stays `IN_REVIEW` pending Maintainer promotion via [`EVRA-DOC-621`](./12-M05-8-FINAL-MAINTAINER-ACCEPTANCE-REPORT.md).
