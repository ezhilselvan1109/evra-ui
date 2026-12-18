# EVRA UI — Reusable Figma Component Evidence Contract Template

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-639` |
| **Title** | EVRA UI — Reusable Figma Component Evidence Contract Template |
| **Version** | `1.1.0` |
| **Status** | `IN_REVIEW` |
| **Created Date** | `2026-12-18` |
| **Updated Date** | `2026-12-18` |
| **Owner** | Principal Design Systems Architect (`TASK-1001`) |
| **Reviewer** | `Ezhil` *(Maintainer Review Gate)* |
| **Purpose** | Provide a single standardized, reusable evidence contract template accommodating all `155` canonical EVRA UI components (`EVRA-COMP-001`–`155`) under the `DEC-FP-006` Figma-Free Local Visual UI/UX Workbench (plus optional Figma export compatibility) across visual, layout/geometry schematic, non-visual, and `WEB_ONLY` dispositions. |
| **Scope** | Reusable template for Pilot (`TASK-1007`–`1008`), Domain design batches (`TASK-1009`–`1016`), Platform adaptations (`TASK-1018`–`1019`), and Phase 06 audits (`TASK-1022`–`1024`). Does not contain fabricated Figma URLs/PNGs or authorize `M05.9` runtime code. |
| **Related Documents** | [05-FIGMA-DESIGN-GOVERNANCE.md](../05-FIGMA-DESIGN-GOVERNANCE.md), [03-EVRA-FIGMA-DESIGN-PLAN-AND-TASK-ROADMAP.md](../03-EVRA-FIGMA-DESIGN-PLAN-AND-TASK-ROADMAP.md), [03-DESIGN-SOURCE-INVENTORY.md](../03-DESIGN-SOURCE-INVENTORY.md), [04-DESIGN-GAP-REGISTER.md](../04-DESIGN-GAP-REGISTER.md), [01-MASTER-155-COMPONENT-TOKEN-MAPPING-MATRIX.md](../../05-foundation/component-token-mapping/01-MASTER-155-COMPONENT-TOKEN-MAPPING-MATRIX.md), [13-WEB-AND-NATIVE-ADAPTATION-MATRIX.md](../../05-foundation/component-token-mapping/13-WEB-AND-NATIVE-ADAPTATION-MATRIX.md), [14-COMPONENT-STATE-COVERAGE-MATRIX.md](../../05-foundation/component-token-mapping/14-COMPONENT-STATE-COVERAGE-MATRIX.md) |

## Change History

| Version | Date | Author | Summary of Change | Approval Status |
|---|---|---|---|---|
| `1.0.0` | `2026-12-18` | Principal Design Systems Architect *(TASK-1001 FlowPilot Execution)* | Authored standardized component evidence contract template covering `EVRA-COMP-001`–`155` metadata, Layer 2/3 token tables, `EVRA-DOC-612` interaction states, Light/Dark & Web/Native PNG slots, `WEB_ONLY`/schematic rules, Figma URLs, and Maintainer sign-off. | `IN_REVIEW` |
| `1.1.0` | `2026-12-18` | Principal Design Systems Architect *(DEC-FP-006 Transition)* | Updated Section B, C, and Usage Instructions for `DEC-FP-006` Figma-Free Local Visual UI/UX Workbench (local SVG artboard, interactive HTML showcase preview, prototype flow route, and browser-rendered PNG captures; external Figma URLs optional). | `IN_REVIEW` |

---

## Template Usage Instructions

1. **Instantiation Path:** Copy the contract block starting at `## Component Evidence Record` to `docs/06-figma-design/evidence/<domain>/EVRA-COMP-<NNN>-<slug>-EVIDENCE.md` (and link it from `docs/06-figma-design/evidence/<domain>/REVIEW.md`).
2. **Complete All `<...>` Slots:** Replace every `<...>` slot with verified empirical values before setting `Lifecycle Status` to `EVIDENCE_CAPTURED`. Never leave unresolved markers (such as `TBD`, `TODO`, `FIXME`, or `PLACEHOLDER`) in instantiated evidence files (`scripts/verify_design_evidence.py` rejects unresolved markers).
3. **Uniform Handling Across All `155` Components:**
   - **Visual Components (`128` items — `VALIDATED` / `VALIDATED_WITH_CARRIED_SCALE_NOTES`):** Populate all sections (Local SVG artboard + HTML Showcase route, Layer 2/3 token mappings, `EVRA-DOC-612` mapped states, and Light/Dark Web + Native browser-rendered PNG proofs).
   - **Layout / Geometry / Non-Visual Components (`27` items — `7` `VALIDATED_LAYOUT_ONLY`, `1` `VALIDATED_GEOMETRY_ONLY`, `19` `VALIDATED_NON_VISUAL`):** Set `Design Disposition` to `SCHEMATIC_ANNOTATION_ONLY` or `NOT_APPLICABLE`, mark unmapped visual rows `N/A (Non-Visual / Layout Schematic)`, and attach the schematic SVG/PNG diagram or justified `NOT_APPLICABLE` rationale (`GAP-DES-006`).
   - **`WEB_ONLY` Components (`4` items — `120 Kbd`, `146 SkipLink`, `149 ClientOnly`, `151 ThemeInitScript`):** Populate Web fields normally and set all React Native artboard paths, states, and PNG slots strictly to `NOT_APPLICABLE (WEB_ONLY)` (`GAP-DES-007`).
4. **Figma-Free Workbench & Optional Figma Export (`DEC-FP-006`):** Under `DEC-FP-006`, external `figma.com` URLs and `.fig` backups are **NOT required** (`N/A — Figma-Free Local Workbench`); record repo-relative paths inside `assets/`, `showcase/`, `prototypes/`, and `evidence/`.

---

## Component Evidence Record: `<EVRA-COMP-NNN>` — `<ComponentName>`

### Section A — Canonical Identity & Governance Metadata

| Field | Value | Source Authority |
|---|---|---|
| **Component ID** | `<EVRA-COMP-NNN>` | `EVRA-DOC-368` (Frozen `dbf28327`) |
| **Component Name** | `<PascalCaseName>` | `EVRA-DOC-368` |
| **Domain** | `<01-foundation \| 02-forms \| 03-navigation \| 04-data-display \| 05-feedback \| 06-advanced-layout \| 07-specialized \| 08-infrastructure>` | `EVRA-DOC-599` |
| **Category** | `<CAT-NNN — Category Name>` | `EVRA-DOC-013`, `EVRA-DOC-599` |
| **Architecture Tier (`ADR-003`)** | `<STYLED_ONLY \| STYLED_WITH_BASIC_BEHAVIOR \| HEADLESS_AND_STYLED>` | `EVRA-DOC-372` |
| **Platform Classification (`DOC-151`)** | `<SHARED_CONTRACT_WEB_NATIVE \| WEB_PRIMARY_NATIVE_ADAPTED \| WEB_ONLY>` | `EVRA-DOC-373`, `EVRA-DOC-611` |
| **Token Mapping Disposition (`DOC-615`)** | `<VALIDATED \| VALIDATED_WITH_CARRIED_SCALE_NOTES \| VALIDATED_LAYOUT_ONLY \| VALIDATED_GEOMETRY_ONLY \| VALIDATED_NON_VISUAL>` | `EVRA-DOC-599`, `EVRA-DOC-615` |
| **Figma Design Disposition** | `<NATIVE_FIGMA_COMPONENT \| SCHEMATIC_ANNOTATION_ONLY \| NOT_APPLICABLE>` | `EVRA-DOC-638` Sec. 6.4 |
| **Design Lifecycle Status** | `<NOT_STARTED \| SPEC_READY \| IN_FIGMA_BUILD \| EVIDENCE_CAPTURED \| QA_PASSED \| MAINTAINER_APPROVED \| NOT_APPLICABLE \| RETURN_FOR_REWORK>` | `EVRA-DOC-638` Sec. 7.1 |
| **Pilot Cohort Member?** | `<YES (Pilot Anchor) \| NO>` | `DEC-FP-004` |
| **Source Spec Reference (`v0.3.0`)** | `<Relative link to EVRA-COMP-NNN-*.md (v0.3.0)>` | `EVRA-DOC-631` |
| **M05.6 Token Mapping Reference** | `<Relative link to Domain Token Mapping doc #evra-comp-nnn>` | `EVRA-DOC-600`–`607` |
| **Figma Build Sheet Reference** | `<Relative link to docs/06-figma-design/components/<domain>/EVRA-COMP-NNN-*.md>` | `EVRA-DOC-630` |

---

### Section B — Visual Workbench Artboards, Showcase Routes, & Optional Figma Export

| Artifact / Target | Canonical Name / Repo-Relative Path | Verification Notes |
|---|---|---|
| **Hierarchical Design Name** | `<Domain>/<Category>/<EVRA-COMP-NNN_Name>/<State>/<Mode>` | Must follow `EVRA-DOC-638` Sec. 5.1 |
| **Workbench Section (`00`–`14`)** | `<03..09 Logical Section Name>` | Mapped to `showcase/` section view |
| **Vector SVG Artboard Path** | `<docs/06-figma-design/assets/components/<domain>/EVRA-COMP-NNN-slug.svg \| N/A (Non-Visual)>` | Valid XML, approved hexes, `0` `var(--*)` |
| **Interactive HTML Showcase Route** | `<docs/06-figma-design/showcase/...#evra-comp-nnn>` | Interactive Light/Dark & state matrix preview |
| **Native Adaptation Artboard** | `<docs/06-figma-design/assets/components/<domain>/EVRA-COMP-NNN-slug-native.svg \| NOT_APPLICABLE (WEB_ONLY)>` | Must be `NOT_APPLICABLE (WEB_ONLY)` for `120, 146, 149, 151` |
| **Interactive Prototype Route** | `<docs/06-figma-design/prototypes/... \| N/A (Not in TASK-1021 prototype scope)>` | Populated in `TASK-1021` if prototyped |
| **Authoring Mode (`DEC-FP-006`)** | `<Local SVG + HTML Showcase \| Schematic Annotation Frame \| Not Applicable>` | Figma-Free Workbench primary (`0` Figma clicks required) |
| **Optional Figma Export (`DEC-FP-003`)** | `<N/A (Figma-Free Workbench) \| Optional external .fig SHA-256>` | Optional external storage; zero Git LFS |

---

### Section C — Layer 2 & Layer 3 Token Mapping Table (`EVRA-DOC-588`–`615`)

> **Rule:** Only canonical full-word identifiers from `EVRA-DOC-588`–`615` are allowed (`background`, `foreground`, `backgroundHover`, `backgroundPressed`, `status.danger.*`, `space.*`). Legacy `v0.3.0` shorthands (`surface.*`, `action.*.hover`, `--evra-button-bg`, `status.error.*`) are prohibited.

| Layer | Canonical Token Key | Web CSS Variable | Figma Variable / Style Path | Light Value / Hex | Dark Value / Hex | Carried Scale Note (`EVRA-DOC-614`) | Parity Status |
|---|---|---|---|---|---|---|---|
| `<L2 \| L3>` | `<color.* \| space.* \| comp.*>` | `<--evra-* \| N/A (Native-only)>` | `<L2/... \| L3/...>` | `<#RRGGBB / px / dp>` | `<#RRGGBB / px / dp>` | `<None \| opacity/zIndex/space.0_5/detent note>` | `<MATCH \| CARRIED_SCALE_NOTE \| N/A>` |

- **Layer 2 Dependencies Count (`EVRA-DOC-599`):** `<N>`
- **Layer 3 Component Slots Count (`EVRA-DOC-609`):** `<N>`
- **Dark Theme Elevation / Ink Check:** `[ ]` Monotonic Dark elevation (`slate.950 -> 900 -> 800`) and Dark `slate.950` ink on solid `400`/`500` fills verified *(or `[x] N/A — Non-Visual/Layout`)*.

---

### Section D — Interaction State & Variant Coverage (`EVRA-DOC-612`)

#### D.1 Mandatory Interaction State Checklist
Mark every state strictly as `PASS`, `FAIL`, or `N/A` matching `EVRA-DOC-612` applicability (`Hover` is Web-only; `Pressed` applies to Native touch).

| Interaction State | `EVRA-DOC-612` Applicability | Web Light | Web Dark | Native Light | Native Dark | Token / Visual Evidence Note |
|---|---|---|---|---|---|---|
| **`Default`** | `<Mapped \| — \| N/A>` | `<PASS \| N/A>` | `<PASS \| N/A>` | `<PASS \| N/A \| WEB_ONLY>` | `<PASS \| N/A \| WEB_ONLY>` | `<Resting state token/contrast summary>` |
| **`Hover`** *(Web `@media(hover:hover)`)* | `<Mapped \| — \| N/A>` | `<PASS \| N/A>` | `<PASS \| N/A>` | `N/A (Touch)` | `N/A (Touch)` | `<Web hover token; zero hover on Native>` |
| **`FocusVisible`** *(`SC 2.4.11`)* | `<Mapped \| — \| N/A>` | `<PASS \| N/A>` | `<PASS \| N/A>` | `<PASS \| N/A \| WEB_ONLY>` | `<PASS \| N/A \| WEB_ONLY>` | `<color.focus.ring + 2px offset >= 5.13:1>` |
| **`Active`** *(Pressed)* | `<Mapped \| — \| N/A>` | `<PASS \| N/A>` | `<PASS \| N/A>` | `<PASS \| N/A \| WEB_ONLY>` | `<PASS \| N/A \| WEB_ONLY>` | `<backgroundPressed / RN Pressable / ripple>` |
| **`Disabled`** *(`SC 1.4.3` exempt)* | `<Mapped \| — \| N/A>` | `<PASS \| N/A>` | `<PASS \| N/A>` | `<PASS \| N/A \| WEB_ONLY>` | `<PASS \| N/A \| WEB_ONLY>` | `<EXEMPT_DISABLED surface/text/border>` |
| **`Error`** *(Invalid)* | `<Mapped \| — \| N/A>` | `<PASS \| N/A>` | `<PASS \| N/A>` | `<PASS \| N/A \| WEB_ONLY>` | `<PASS \| N/A \| WEB_ONLY>` | `<status.danger.* >= 3.0:1 border>` |
| **`Loading`** | `<Mapped \| — \| N/A>` | `<PASS \| N/A>` | `<PASS \| N/A>` | `<PASS \| N/A \| WEB_ONLY>` | `<PASS \| N/A \| WEB_ONLY>` | `<Spinner/skeleton preserving dimensions>` |
| **`Selected` / `Checked`** | `<Mapped \| — \| N/A>` | `<PASS \| N/A>` | `<PASS \| N/A>` | `<PASS \| N/A \| WEB_ONLY>` | `<PASS \| N/A \| WEB_ONLY>` | `<color.selection.* or N/A>` |
| **`ReadOnly`** | `<Mapped \| — \| N/A>` | `<PASS \| N/A>` | `<PASS \| N/A>` | `<PASS \| N/A \| WEB_ONLY>` | `<PASS \| N/A \| WEB_ONLY>` | `<Read-only visual treatment or N/A>` |

#### D.2 Variant, Size, & Compound Slot Matrix (`v0.3.0` Fidelity)

| Figma Property / Slot | Allowed Values (`v0.3.0` Spec) | Sizes Covered | Responsive / Platform Notes | Spec Parity (`PASS` / `N/A`) |
|---|---|---|---|---|
| `<variant \| size \| slotName>` | `<solid, outline, ghost \| sm, md, lg \| None>` | `<sm, md, lg \| Intrinsic>` | `<Web breakpoints / RN adaptation notes>` | `<PASS \| N/A>` |

---

### Section E — Light / Dark & Web / Native PNG Export Slots (`DEC-FP-003` Option A)

> **Rule:** Commit compressed `.png` exports directly inside `docs/06-figma-design/evidence/<domain>/` using the naming convention in `EVRA-DOC-638` Sec. 5.3. Never fabricate image files or link outside the repository.

| Export Slot | Platform & Theme | Expected Repo-Relative PNG Path | Disposition (`CAPTURED` / `N/A`) | PNG Signature & Size Verified? |
|---|---|---|---|---|
| **Web Light Board** | Web / Light | `<./EVRA-COMP-NNN-slug-web-light-states.png \| N/A>` | `<CAPTURED \| N/A>` | `<YES (PNG valid, XX KB) \| N/A>` |
| **Web Dark Board** | Web / Dark | `<./EVRA-COMP-NNN-slug-web-dark-states.png \| N/A>` | `<CAPTURED \| N/A>` | `<YES (PNG valid, XX KB) \| N/A>` |
| **Native Light Board** | RN (iOS/Android) / Light | `<./EVRA-COMP-NNN-slug-native-light-states.png \| NOT_APPLICABLE (WEB_ONLY)>` | `<CAPTURED \| N/A>` | `<YES (PNG valid, XX KB) \| N/A>` |
| **Native Dark Board** | RN (iOS/Android) / Dark | `<./EVRA-COMP-NNN-slug-native-dark-states.png \| NOT_APPLICABLE (WEB_ONLY)>` | `<CAPTURED \| N/A>` | `<YES (PNG valid, XX KB) \| N/A>` |
| **Anatomy / Responsive / Schematic** | Cross-Platform / Architectural | `<./EVRA-COMP-NNN-slug-anatomy-responsive.png \| ./EVRA-COMP-NNN-slug-schematic.png \| N/A>` | `<CAPTURED \| N/A>` | `<YES (PNG valid, XX KB) \| N/A>` |

#### Embedded Visual Proof Previews *(Populated Upon Capture)*
Use standard relative Markdown image syntax `![Label]` followed immediately by `(./EVRA-COMP-NNN-slug-...png)` when instantiated:
- **Web Light:** `<Embed ./EVRA-COMP-NNN-slug-web-light-states.png or N/A rationale>`
- **Web Dark:** `<Embed ./EVRA-COMP-NNN-slug-web-dark-states.png or N/A rationale>`
- **Native Light:** `<Embed ./EVRA-COMP-NNN-slug-native-light-states.png or NOT_APPLICABLE (WEB_ONLY)>`
- **Native Dark:** `<Embed ./EVRA-COMP-NNN-slug-native-dark-states.png or NOT_APPLICABLE (WEB_ONLY)>`

---

### Section F — Accessibility, Contrast, & Runtime Boundary Checklist

| Check ID | Governance & Accessibility Rule | Status (`PASS` / `FAIL` / `N/A`) | Measured / Evidenced Detail |
|---|---|---|---|
| **A11Y-DES-01** | Normal text `>= 4.5:1` & Large text / UI boundaries `>= 3.0:1` (`EVRA-DOC-595`) | `<PASS \| N/A>` | `<Smallest measured Light/Dark CR>` |
| **A11Y-DES-02** | `DES-PROP-010`: Zero `color.text.muted` on Light `color.surface.subtle` (`4.35:1`) | `<PASS \| N/A>` | `<Verified secondary/primary text used>` |
| **A11Y-DES-03** | Focus ring `>= 5.13:1` unobscured (`SC 2.4.11`) on Web focusable controls | `<PASS \| N/A>` | `<Focus ring & offset verified>` |
| **A11Y-DES-04** | Interactive borders use `color.border.default` (`>= 3.07:1`), never `border.subtle` | `<PASS \| N/A>` | `<Border token verified>` |
| **A11Y-DES-05** | `DES-PROP-006`: Chart `1px–2px` gaps + SVG patterns/dashes/markers *(Charts only)* | `<PASS \| N/A>` | `<Chart pattern/gap check or N/A>` |
| **PLAT-DES-01** | Native separation: `0` CSS vars, `dp` sizing, `hitSlop >= 44×44pt`/`48×48dp`, `allowFontScaling` | `<PASS \| N/A \| WEB_ONLY>` | `<Native spec parity summary>` |
| **PLAT-DES-02** | `WEB_ONLY` exclusion verified (`120, 146, 149, 151` excluded from Native boards) | `<PASS \| N/A>` | `<Confirmed excluded or non-WEB_ONLY>` |
| **BOUNDARY-01** | Runtime gates `M057-RUN-01`–`04` preserved `NOT_TESTED`; `M05.9` preserved `NOT AUTHORIZED` | `<PASS>` | `Static design proof only; runtime NOT_TESTED` |

---

### Section G — Defects, Limitations, & Carried Scale Notes

| Item ID | Category (`DEFECT` / `FIGMA_LIMITATION` / `CARRIED_SCALE_NOTE`) | Severity | Description & Impact | Disposition / Tracking Link | Status |
|---|---|---|---|---|---|
| `<None \| DEF-DES-NNN>` | `<None \| CARRIED_SCALE_NOTE>` | `<None \| LOW \| MED \| HIGH>` | `<Describe any Starter limitation, EVRA-DOC-614 note, or defect>` | `<04-DESIGN-DEFECT-REGISTER.md / EVRA-DOC-614>` | `<OPEN \| CLOSED \| CARRIED>` |

---

### Section H — Maintainer Review & Sign-Off Table

| Review Stage | Reviewer Role | Identity | Decision | Date (`YYYY-MM-DD`) | Notes / Conditions |
|---|---|---|---|---|---|
| **1. Authoring & Self-Check** | Design Author / AI Spec Preparer | `<Author Name>` | `<EVIDENCE_CAPTURED>` | `<YYYY-MM-DD>` | `<All <...> fields populated; verify script passed>` |
| **2. Independent Design QA** | Design QA Reviewer | `<Reviewer Name>` | `<QA_PASSED \| RETURN_FOR_REWORK>` | `<YYYY-MM-DD>` | `<Contrast, states, and PNG signatures verified>` |
| **3. Formal Maintainer Gate** | Project Maintainer *(Exclusive Approval Authority)* | `Ezhil` | `<APPROVED \| APPROVED_WITH_CONDITIONS \| RETURN_FOR_REWORK>` | `<YYYY-MM-DD>` | `<Maintainer sign-off; M05.9 remains NOT AUTHORIZED>` |
