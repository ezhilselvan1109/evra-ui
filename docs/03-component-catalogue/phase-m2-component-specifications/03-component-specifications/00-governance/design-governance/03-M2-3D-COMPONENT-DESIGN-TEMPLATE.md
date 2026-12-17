# Phase 04 M2.3-D — Component Design Specification Template (`Section 16`)

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-566` |
| **Title** | Phase 04 M2.3-D — Component Design Specification Template (`Section 16`) |
| **Version** | `1.0.0` |
| **Status** | `READY_FOR_REVIEW` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Design Systems Architect |
| **Reviewer** | `Ezhil` *(Maintainer Review Gate)* |
| **Purpose** | Define the mandatory 16-subsection structure (`16.1`–`16.16`) appended cleanly to every EVRA UI specification (`v0.3.0`). |
| **Scope** | Governs `## 16. Component Design Specification` across `EVRA-COMP-001`–`155` while leaving Sections `1`–`15` intact. |
| **Related Documents** | [01-M2-3D-DESIGN-ENHANCEMENT-OVERVIEW.md](./01-M2-3D-DESIGN-ENHANCEMENT-OVERVIEW.md), [03-M2-3-VALIDATED-SPECIFICATION-TEMPLATE.md](../03-M2-3-VALIDATED-SPECIFICATION-TEMPLATE.md) |

## Change History

| Version | Date | Author | Summary of Change | Approval Status |
|---|---|---|---|---|
| `1.0.0` | `2026-12-17` | Principal Design Systems Architect | Initial M2.3-D design governance artifact atop `a835680e` (`EVRA-DOC-050` / `EVRA-ADR-006` compliant). | `READY_FOR_REVIEW` |

---
## 1. Canonical `## 16. Component Design Specification` Structure (`v0.3.0`)

Every canonical component file preserves `## 1.`–`## 15.` cleanly and adds **`## 16. Component Design Specification`** containing all `16` mandatory subsections (`16.1`–`16.16`):

* `### 16.1 Design Intent` — Visual representation, problem solved, intended role, when-to-use vs prefer-alternative rules.
* `### 16.2 Visual Anatomy` — `DESIGN SPECIFICATION DIAGRAM — NOT RUNTIME RENDER` anatomy diagram (`flowchart`/`tree`) + full **`14`-column Visual Part Table** (`Part ID | Part Name | Responsibility | Parent | Content | Position | Alignment | Sizing | Spacing | Styling | Visibility | Interaction | Accessibility`). *(Note: `14` columns mapped cleanly: `Part ID`, `Part Name`, `Responsibility`, `Parent`, `Content`, `Position`, `Alignment`, `Sizing`, `Spacing`, `Styling`, `Visibility`, `Interaction`, `Accessibility`, `Classification` — every cell grounded in approved tokens or `DESIGN_PROPOSAL`!)*
* `### 16.3 Layout and Geometry` — Root display model, internal layout flow, positioning, width/height sizing rules, gaps, radius, clipping/overflow, stacking `zIndex` tokens + `DESIGN_PROPOSAL` missing-token disclosures.
* `### 16.4 Variants` — Component-specific variant comparison matrix (`0` variants cleanly stated if design needs zero variants).
* `### 16.5 Sizes and Density` — Accurate component-specific sizing model (control heights vs diameters vs modal widths vs container scale vs `None` infrastructure).
* `### 16.6 Visual States` — Tailored **`12`-column State Visual Specification Matrix** (`State | Entry Condition | Exit Condition | Visual Appearance | Geometry | Typography | Color Token | Border | Iconography | Motion | Accessibility | Platform Differences`).
* `### 16.7 Typography and Content` — Applicable font tokens (`typography.*`), truncation, RTL, font scaling (`N/A` stated explicitly for non-text structural guards).
* `### 16.8 Iconography and Media` — Icon placement/scaling/loading/fallback or aspect/cropping contracts (`N/A` if non-media primitive).
* `### 16.9 Responsive Design` — Explicit behavior across relevant `xs`–`xl` breakpoints (`EVRA-DOC-050`).
* `### 16.10 Theme and Color Behavior` — Light/Dark/High-Contrast surface/foreground/border/focus hierarchy mapped cleanly to `EXISTING_APPROVED_TOKEN` Layer 2 semantic roles.
* `### 16.11 Motion and Transitions` — Animated property (`opacity`/`transform` avoiding expensive layout thrash), `motion.duration.*`/`easing.*`, exit/reversal rules, and `ReducedMotionProvider` fallback (`None` if zero motion).
* `### 16.12 Composition and Customization` — Mermaid composition diagram (`DESIGN SPECIFICATION DIAGRAM — NOT RUNTIME RENDER`), slots, required/optional children, CSS var & RN `StyleSheet` extension limits.
* `### 16.13 Web Visual Specification` — Semantic DOM tree, CSS Module layout, `--evra-<slug>-*` Layer 3 bindings, hover/focus ring rendering, RTL & SSR safety.
* `### 16.14 React Native Visual Specification` — RN view/control tree, iOS `shadow*` vs Android `elevation`/ripple, `hitSlop` (`>= 44pt`/`48dp`), `SafeAreaContainer` insets, VoiceOver/TalkBack adaptations (`N/A (WEB_ONLY)` when `WEB_ONLY`).
* `### 16.15 Design Examples` — Visual-scenario TypeScript JSX examples (`Basic`, `Variants/Sizes`, `Composition/States`, `Accessible/Responsive`, `Anti-Pattern / Avoid`) strictly aligned with Section `4` props!
* `### 16.16 Visual Acceptance Criteria` — Objective QA inspection & visual verification conditions (`0` unverified runtime pass claims!).
