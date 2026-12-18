# EVRA UI — Figma Design Governance, Naming, and Evidence Contract

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-638` |
| **Title** | EVRA UI — Figma Design Governance, Naming, and Evidence Contract |
| **Version** | `1.1.0` |
| **Status** | `IN_REVIEW` |
| **Created Date** | `2026-12-18` |
| **Updated Date** | `2026-12-18` |
| **Owner** | Principal Design Systems Architect (`TASK-1001`) |
| **Reviewer** | `Ezhil` *(Maintainer Review Gate)* |
| **Purpose** | Define EVRA UI's authoritative Figma-Free Local Visual UI/UX Workbench topology (`showcase/`, `assets/`, `prototypes/`, `evidence/`), slash/component naming convention, Light/Dark and Web/Native organization standard, lifecycle statuses, change-control rules, and component evidence contract across `TASK-1000`–`1026`. |
| **Scope** | Design-only governance for `TASK-1000`–`TASK-1026` (`PHASE-00`–`PHASE-06`) across all `155` canonical components (`EVRA-COMP-001`–`155`) on `ezhilselvan1109/evra-ui` (`dev/figma-design`). Preserves frozen Phase 03 inventory (`dbf28327`), approved Phase 05 docs (`EVRA-DOC-587`–`624`), accepted ADRs (`EVRA-ADR-001`–`011`), `v0.3.0` component specs, `M057-RUN-01`–`04 = NOT_TESTED`, and `M05.9 = NOT AUTHORIZED`. |
| **Related Documents** | [03-EVRA-FIGMA-DESIGN-PLAN-AND-TASK-ROADMAP.md](./03-EVRA-FIGMA-DESIGN-PLAN-AND-TASK-ROADMAP.md), [03-DESIGN-SOURCE-INVENTORY.md](./03-DESIGN-SOURCE-INVENTORY.md), [04-DESIGN-GAP-REGISTER.md](./04-DESIGN-GAP-REGISTER.md), [05-FLOWPILOT-MAINTAINER-DECISION-PACKAGE.md](./05-FLOWPILOT-MAINTAINER-DECISION-PACKAGE.md), [FIGMA-COMPONENT-EVIDENCE-TEMPLATE.md](./templates/FIGMA-COMPONENT-EVIDENCE-TEMPLATE.md), [07-DOCUMENTATION-GOVERNANCE.md](../00-overview/07-DOCUMENTATION-GOVERNANCE.md), [00-PHASE-05-DESIGN-FOUNDATION-GOVERNANCE.md](../05-foundation/00-PHASE-05-DESIGN-FOUNDATION-GOVERNANCE.md), [01-COLOR-PALETTE-AND-SEMANTIC-TOKENS.md](../05-foundation/01-COLOR-PALETTE-AND-SEMANTIC-TOKENS.md), [05-THEME-SCHEMA-AND-PIPELINE-CONTRACT.md](../05-foundation/05-THEME-SCHEMA-AND-PIPELINE-CONTRACT.md), [08-WCAG-CONTRAST-VALIDATION-MATRIX.md](../05-foundation/08-WCAG-CONTRAST-VALIDATION-MATRIX.md), [13-WEB-AND-NATIVE-ADAPTATION-MATRIX.md](../05-foundation/component-token-mapping/13-WEB-AND-NATIVE-ADAPTATION-MATRIX.md), [14-COMPONENT-STATE-COVERAGE-MATRIX.md](../05-foundation/component-token-mapping/14-COMPONENT-STATE-COVERAGE-MATRIX.md) |

## Change History

| Version | Date | Author | Summary of Change | Approval Status |
|---|---|---|---|---|
| `1.0.0` | `2026-12-18` | Principal Design Systems Architect *(TASK-1001 FlowPilot Execution)* | Authored authoritative Figma file topology, `Domain/Category/Component/State/Mode` naming convention, Light/Dark & Web/Native rules, `WEB_ONLY` and non-visual schematic exclusions, prefix collision governance (`GAP-DES-001`), contingent Starter rules (`GAP-DES-009`), and review/QA gates (`TASK-1000`–`1026`). | `IN_REVIEW` |
| `1.1.0` | `2026-12-18` | Principal Design Systems Architect *(DEC-FP-006 Transition)* | Updated governance to **`DEC-FP-006` Figma-Free Local Visual UI/UX Workbench**: replaces manual Figma Starter authoring & Figma URL requirements with local interactive HTML/CSS/JS showcase (`showcase/`), SVG artboards (`assets/`), clickable prototypes (`prototypes/`), and browser-rendered PNG proofs (`evidence/`), resolving `GAP-DES-009` as `NOT_APPLICABLE`. | `IN_REVIEW` |

---

## 1. Governance Authority & Immutable Baselines

EVRA UI operates under a **specification-first, documentation-driven** model ([EVRA-DOC-008](../00-overview/07-DOCUMENTATION-GOVERNANCE.md)). Figma serves as the visual design source of truth for design-phase construction, **never** as an override of approved engineering or visual specifications.

### 1.1 Authority Hierarchy
1. **Frozen Canonical Component Inventory (`dbf28327`):** [EVRA-DOC-368](../03-component-catalogue/phase-m2-component-specifications/02-component-inventory/05-frozen-inventory-baseline/04-M2-2-5-FINAL-CANONICAL-COMPONENT-REGISTRY.md), [EVRA-DOC-372](../03-component-catalogue/phase-m2-component-specifications/02-component-inventory/05-frozen-inventory-baseline/08-M2-2-5-FINAL-CATEGORY-AND-ARCHITECTURE-MATRIX.md), [EVRA-DOC-373](../03-component-catalogue/phase-m2-component-specifications/02-component-inventory/05-frozen-inventory-baseline/09-M2-2-5-FINAL-PLATFORM-COVERAGE-MATRIX.md), and [EVRA-DOC-382](../03-component-catalogue/phase-m2-component-specifications/02-component-inventory/05-frozen-inventory-baseline/18-M2-2-5-FORMAL-M2-2-5-APPROVAL-AND-FREEZE-RECORD.md) lock all **`155` canonical components (`EVRA-COMP-001`–`155`)**, **`8` domains (`18/34/11/24/14/13/18/23`)**, **`3` architecture tiers (`35/33/87`, `EVRA-ADR-003`)**, and **`3` platform classifications (`136/15/4`, `EVRA-DOC-151`)**.
2. **Accepted Architecture Decision Records (`ACCEPTED`):** `EVRA-ADR-001` through `EVRA-ADR-011` govern monorepo packages (`@evra-ui/*`), Web styling (`CSS Modules` + `--evra-*` CSS variables inside `@layer evra`), Native styling (`StyleSheet.create` + `ThemeSchema` LRU cache), three-layer token ownership, component composition/polymorphism (`sx` excluded), and WCAG 2.2 Level AA contracts.
3. **Approved Phase 05 Foundations & Mappings (`APPROVED`):** `EVRA-DOC-587` through `EVRA-DOC-624` define the **`145`** Tailwind v4.x Layer 1 color primitives, **`84`** Light/Dark Layer 2 color roles, **`182`** total Layer 2 semantic roles, **`80`** deduplicated Layer 3 component token slots, contrast proofs (`EVRA-DOC-595`), interaction-state applicability (`EVRA-DOC-612`), Web/Native adaptation rules (`EVRA-DOC-611`), and unresolved scalar notes (`EVRA-DOC-614`).
4. **Component Design Specifications (`v0.3.0`, `READY_FOR_REVIEW`):** Individual files `EVRA-COMP-001`–`155` govern component anatomy, props, slots, variants, and accessibility behavior. Where historical Section `16` blocks contain pre-Phase-05 shorthands (`GAP-DES-004`), **Phase 05 canonical full-word identifiers (`EVRA-DOC-588`–`615`) strictly prevail**.
5. **Figma Design Plan & Governance (`EVRA-DOC-630`–`639`):** Governs workflow execution across `TASK-1000`–`1026`.

### 1.2 Hard Execution & Tool Boundaries
- **No Runtime Implementation (`M05.9 = NOT AUTHORIZED`):** No TypeScript packages, React/React Native runtime code, CSS token emitters, or monorepo build configs may be authored during `TASK-1000`–`1026`.
- **Runtime Verification Boundary (`M057-RUN-01`–`04 = NOT_TESTED`):** Visual inspection inside Figma (and static PNG/contrast checks) does **not** constitute browser DOM testing, React Native device rendering, TypeScript compilation, or VoiceOver/TalkBack verification.
- **Figma-Free Local Visual Authoring (`DEC-FP-006`):** Primary visual UI/UX authoring takes place in the local `docs/06-figma-design/` Visual Workbench (SVG artboards, HTML/CSS/JS interactive showcase & clickable UX prototypes, W3C token JSON, and browser-rendered PNG proofs). Figma Starter accounts, Figma MCP, experimental IDE UI adapters (`allow_experimental_adapters: false`), and live `figma.com` URLs are **not required**. All generated SVG/JSON files remain optionally Figma-importable.
- **External Orchestrator Containment:** `ezhilselvan1109/flowpilot` (`dev`, `v1.0.1`) remains untouched. All EVRA UI tasks, rules, evidence, and verification scripts remain strictly inside `ezhilselvan1109/evra-ui` (`dev/figma-design`).

---

## 2. Decision Alignment & Explicitly Contingent Clauses

All governance rules below reflect Maintainer rulings recorded in [EVRA-DOC-634](./05-FLOWPILOT-MAINTAINER-DECISION-PACKAGE.md) and [EVRA-DOC-632](./04-DESIGN-GAP-REGISTER.md). Items awaiting live Figma Starter account inspection (`TASK-1002`, `GAP-DES-009`) or Pilot conventions lock (`TASK-1008`) are explicitly marked **`CONTINGENT`**.

| Decision / Gate ID | Current Status | Normative Governance Binding | Contingent Scope (If Any) |
|---|---|---|---|
| **`DEC-FP-001`** | `APPROVED` (`2026-12-18`) | Use `TASK-1000`–`1026` and `PHASE-00`–`06` (`D00`–`D06` roadmap stage mapping) without altering FlowPilot `TaskId.java`. | None. |
| **`DEC-FP-002`** | `APPROVED` (`2026-12-18`) | Enforce `13 MANUAL / 11 HYBRID / 3 AUTOMATIC` split, `RESPECT_TASK_EXECUTION_MODE`, human pause on `HIGH`/`CRITICAL`, and explicit `PHASE-05` gate (`TASK-1020`). | None. |
| **`DEC-FP-003`** | `APPROVED` (`2026-12-18`) | **Option A:** Commit compressed `.png` visual exports, `.svg` reference sheets, `.json`/`.csv` manifests, and `.md` checklists in Git. Keep `.fig` working backups **outside Git** (zero Git LFS / `.gitattributes`). | Backup filename/SHA logging verified per phase gate. |
| **`DEC-FP-004`** | `APPROVED` (`2026-12-18`) | **Option A:** Standardize Phase 02 Pilot (`TASK-1006`–`1008`) on the **`8` Pilot anchors** (`001 Box`, `011 Button`, `025 Input`, `039 Select`, `077 Table`, `096 Dialog`, `115 Calendar`, `137 Portal`). | Reusable Auto Layout / Variant conventions locked post-Pilot in **`TASK-1008`** (`CONTINGENT`). |
| **`DEC-FP-005`** | `APPROVED_WITH_CONDITIONS` (`2026-12-18`) | Scopes `1`–`4` initialized (Option 6A `docs/06-figma-design/tasks/phase-XX/`). `TASK-1000`–`1001` completed; `TASK-1002`–`1026` follow `DEC-FP-006`. | Execution progression gated sequentially per task. |
| **`DEC-FP-006`** | `APPROVED` (`2026-12-18`) | Transition execution (`TASK-1002`–`1026`) to **Figma-Free Local Visual UI/UX Workbench** (`showcase/`, `assets/`, `prototypes/`, `evidence/` rendered PNGs); `GAP-DES-009` superseded (`NOT_APPLICABLE`). | `TASK-1002` validates local rendering/export environment. |

---

## 3. Document Numbering & Filename Prefix Governance (`GAP-DES-001`)

Inspection during `TASK-1000` recorded three numeric filename-prefix collisions inside `docs/06-figma-design/`:
1. **`03-`:** `03-EVRA-FIGMA-DESIGN-PLAN-AND-TASK-ROADMAP.md` (`EVRA-DOC-630`) vs. `03-DESIGN-SOURCE-INVENTORY.md` (`EVRA-DOC-631`).
2. **`05-`:** `05-FLOWPILOT-MAINTAINER-DECISION-PACKAGE.md` (`EVRA-DOC-634`) vs. `05-FIGMA-DESIGN-GOVERNANCE.md` (`EVRA-DOC-638`, this document).
3. **`06-`:** `EVRA-DOC-630` assigns `06-` to both `TASK-1002` (`docs/06-figma-design/06-FIGMA-FREE-CAPABILITY-AUDIT.md`) and `TASK-1024` (`docs/06-figma-design/06-DESIGN-DELIVERABLE-REGISTER.md`).

### Mandatory Prefix Rules
- **Do Not Rename Existing or Validator-Bound Files:** Existing files (`EVRA-DOC-630`, `631`, `634`) and downstream roadmap targets hardcoded in `scripts/verify_figma_plan.py` (`06-FIGMA-FREE-CAPABILITY-AUDIT.md`, `06-DESIGN-DELIVERABLE-REGISTER.md`, `07-MAINTAINER-DESIGN-APPROVAL-RECORD.md`, `08-DESIGN-PHASE-CLOSURE-REPORT.md`) MUST keep their exact filenames so automated validators and task DAG contracts remain intact.
- **Disambiguation Rule:** Every cross-reference in `docs/06-figma-design/` MUST cite both the **immutable `EVRA-DOC-NNN` ID** and the **exact repo-relative filename** (e.g., `EVRA-DOC-638` / `05-FIGMA-DESIGN-GOVERNANCE.md` vs. `EVRA-DOC-634` / `05-FLOWPILOT-MAINTAINER-DECISION-PACKAGE.md`; `TASK-1002` `06-FIGMA-FREE-CAPABILITY-AUDIT.md` vs. `TASK-1024` `06-DESIGN-DELIVERABLE-REGISTER.md`).
- **New Root Files Rule:** No additional unscheduled `03-`, `05-`, or `06-` prefixed files may be created directly under `docs/06-figma-design/`. Any new Maintainer-approved root document beyond `08-DESIGN-PHASE-CLOSURE-REPORT.md` MUST start at prefix `09-`.

---

## 4. Local Visual UI/UX Workbench Topology & Section Architecture (`DEC-FP-006`)

> [!NOTE]
> **Figma-Free Execution (`DEC-FP-006`):** Section `00`–`14` visual boards live directly inside `docs/06-figma-design/` so the entire UI/UX system is inspectable in any modern browser and archived deterministically in Git—with zero Figma Free Starter file/page/mode ceiling blockers. Generated `.svg` artboards and W3C token JSON remain cleanly importable if Figma is ever used optionally later.

### 4.1 Local Workbench Directory Architecture
1. **`docs/06-figma-design/showcase/` — Interactive UI/UX Visual Studio (`HTML + CSS + JS`):**
   - Master index (`index.html`) linking all `15` logical sections (`00`–`14`), with live **Light / Dark theme toggle**, **Web vs. React Native frame toggle**, interactive `8`-state inspector, W3C token lookup, and WCAG contrast annotations.
   - Strictly static design-studio documentation/preview HTML only (never imported into runtime `packages/`, `M05.9` remains `NOT AUTHORIZED`).
2. **`docs/06-figma-design/assets/` — Deterministic Vector Artboards & Token JSON (`SVG + JSON`):**
   - `assets/foundations/*.svg` (`TASK-1004`), `assets/components/<domain>/*.svg` (`TASK-1006`, `1009`–`1016`), and `foundations/*.json` / `assets/ASSET-MANIFEST.json` (`TASK-1023`).
3. **`docs/06-figma-design/prototypes/` — Clickable Interactive UX Prototype Flows (`HTML + JS + MD`):**
   - End-to-end clickable flows (`Button`/`Input`/`Select`/`Dialog`/`Calendar`/navigation/data-table/feedback flows) plus `PROTOTYPE-INDEX.md` (`TASK-1021`).
4. **`docs/06-figma-design/evidence/` — Browser-Rendered Visual Proof PNGs & Review Records:**
   - Genuine compressed PNG captures rendered directly from the local SVG/HTML artboards, paired with per-component evidence records (`EVRA-COMP-NNN-slug-EVIDENCE.md`) and `REVIEW.md`.

### 4.2 Logical `15`-Section Structure (`00`–`14`)
Applies uniformly across `showcase/`, SVG artboard suites, and `06-DESIGN-DELIVERABLE-REGISTER.md`:

| Logical Index | Page / Section Name | Primary Content Scope | Canonical Component / Task Mapping |
|---|---|---|---|
| `00` | `00 Cover & Governance` | Project cover, `EVRA-DOC-638` rules summary, baseline SHAs, legend, status badges | `TASK-1001`, `TASK-1002`, `TASK-1024` |
| `01` | `01 Foundations` | `145` L1 hex swatches, typography specimen, `4px` spacing, radius, elevation, motion, focus rings | `TASK-1003`–`1005` |
| `02` | `02 Semantic Variables` | `84` L2 color roles (`Light`/`Dark`), `80` L3 component slots, `DES-PROP-006` chart patterns, `DES-PROP-010` guard | `TASK-1003`–`1005` |
| `03` | `03 Core Components` | `8` Pilot anchors (`TASK-1007`–`1008`) + Domain `01` Foundation (`EVRA-COMP-001`–`018`) | `TASK-1006`–`1009` |
| `04` | `04 Forms & Navigation` | Domain `02` Forms (`EVRA-COMP-019`–`052`) & Domain `03` Navigation (`EVRA-COMP-053`–`063`) | `TASK-1010`, `TASK-1011` |
| `05` | `05 Data Display` | Domain `04` Data Display (`EVRA-COMP-064`–`087`, incl. `chart.1`–`8` pattern series) | `TASK-1012` |
| `06` | `06 Feedback & Overlays` | Domain `05` Feedback (`EVRA-COMP-088`–`101`, scrims `0.50`/`0.70`, `DES-PROP-003` widths) | `TASK-1013` |
| `07` | `07 Advanced Layout` | Domain `06` Advanced Layout (`EVRA-COMP-102`–`114`, incl. RN `BottomSheet` detents `0.25/0.50/0.90`) | `TASK-1014` |
| `08` | `08 Specialized` | Domain `07` Specialized (`EVRA-COMP-115`–`132`, tagging `120 Kbd` `[WEB_ONLY]`) | `TASK-1015` |
| `09` | `09 Infrastructure` | Domain `08` Infrastructure (`EVRA-COMP-133`–`155`, schematic frames for `19` non-visual items, `[WEB_ONLY]` tags on `146, 149, 151`) | `TASK-1016` |
| `10` | `10 Web Adaptations` | Desktop/Tablet/Mobile breakpoints, `@media(hover:hover)`, `:focus-visible`, `15` Web-primary & `4` `WEB_ONLY` boards | `TASK-1018` |
| `11` | `11 React Native Adaptations` | iOS & Android adaptations (`151` eligible components; `4/4` `WEB_ONLY` excluded), `hitSlop`, `allowFontScaling`, safe areas | `TASK-1019` |
| `12` | `12 Patterns & Templates` | Auth, forms, nav, data tables, dashboard, dialog, empty/loading/error, responsive shell compositions (no new IDs) | `TASK-1020` |
| `13` | `13 Prototypes` | Interactive Figma flows (`Button`/`Input`/`Select`/`Dialog`/`Calendar`/nav/data) + documented limitations | `TASK-1021` |
| `14` | `14 Design QA & Evidence` | Contrast audit boards, defect pins, `155`-component visual sign-off checklist | `TASK-1022`–`1025` |

- **Section Routing:** Each logical item `00`–`14` above corresponds to a dedicated showcase view (`showcase/sections/<slug>.html` or anchored board) and SVG folder so deep links stay 100% deterministic without external SaaS URLs.

### 4.3 Standard Component Board Frame Structure
Every canonical component (`EVRA-COMP-001`–`155`) occupies one top-level Component Board frame arranged consistently left-to-right / top-to-bottom:
1. `01_Header_Metadata` — Canonical ID (`EVRA-COMP-NNN`), Name, Domain, `CAT-NNN`, `EVRA-ADR-003` tier, `EVRA-DOC-151` platform tag, `EVRA-DOC-615` disposition, spec version (`v0.3.0`), and status badge (`NOT_STARTED`..`MAINTAINER_APPROVED`).
2. `02_Anatomy_and_Slots` — Structural callouts matching `v0.3.0` slots/compound subcomponents (`Box`/`Root`/`Trigger`/`Content`/etc.).
3. `03_Variants_and_Sizes` — Side-by-side **Light** (`#F8FAFC` / `#FFFFFF` backdrop) and **Dark** (`#020618` / `#0F172B` backdrop) matrix of approved variants and sizes.
4. `04_Interaction_States` — Applicable states per `EVRA-DOC-612` (`Default`, `Hover`, `FocusVisible`, `Active`, `Disabled`, `Error`, `Loading`, `Selected`, `ReadOnly`) across Light & Dark.
5. `05_Platform_Web_vs_Native` — Web vs. React Native (iOS/Android) comparison frames, or explicit `[WEB_ONLY — EXCLUDED FROM NATIVE]` / `[SCHEMATIC — NON-VISUAL / LAYOUT ONLY]` banner.
6. `06_Accessibility_and_Tokens` — Contrast ratio annotations (`EVRA-DOC-595`), focus-ring offset check, touch target (`>= 44×44pt` / `48×48dp`), and Layer 2/3 token table link.

---

## 5. Authoritative Naming Conventions

Zero ambiguity is permitted between Figma layer/component names and repository specifications (`EVRA-COMP-001`–`155` and `EVRA-DOC-588`–`615`).

### 5.1 Figma Component & Frame Slash Naming (`Domain/Category/Component/State/Mode`)
All native Figma Components, Component Sets, and exportable showcase frames MUST follow the 5-segment slash hierarchy:

```text
<Domain>/<Category>/<Component>/<State>/<Mode>
```

| Segment | Allowed Canonical Values | Source Authority | Example |
|---|---|---|---|
| **`<Domain>`** | `01-Foundation`, `02-Forms`, `03-Navigation`, `04-DataDisplay`, `05-Feedback`, `06-AdvancedLayout`, `07-Specialized`, `08-Infrastructure` | `EVRA-DOC-599` | `01-Foundation` |
| **`<Category>`** | `CAT-001` through `CAT-050` (e.g., `CAT-003_Buttons`, `CAT-008_TextInputs`) | `EVRA-DOC-013`, `EVRA-DOC-599` | `CAT-003_Buttons` |
| **`<Component>`** | `EVRA-COMP-<NNN>_<PascalCaseName>` (exact ID & name from `EVRA-DOC-368`) | `EVRA-DOC-368` (Frozen) | `EVRA-COMP-011_Button` |
| **`<State>`** | `Default`, `Hover`, `FocusVisible`, `Active`, `Disabled`, `Error`, `Loading`, `Selected`, `ReadOnly` (or `Schematic` for non-visual/layout) | `EVRA-DOC-612` | `FocusVisible` |
| **`<Mode>`** | `Light-Web`, `Dark-Web`, `Light-Native-iOS`, `Light-Native-Android`, `Dark-Native-iOS`, `Dark-Native-Android` (or `Light` / `Dark` when shared visual parity holds) | `EVRA-DOC-588`, `610`, `611` | `Dark-Web` |

- **Compound Subcomponents:** Attach subcomponent names using a dot after `<Component>`: e.g., `02-Forms/CAT-011_Selection/EVRA-COMP-039_Select.Trigger/Default/Light-Web`.
- **Figma Component Set Variant Properties (`CONTINGENT` on `TASK-1002` depth check):** Inside a Figma Component Set named `<Domain>/<Category>/EVRA-COMP-<NNN>_<PascalCaseName>`, expose lowercase engineering-aligned property keys (`variant`, `size`, `state`, `theme=light|dark`, `platform=web|native-ios|native-android`) without inventing unapproved APIs.
- **Imported SVG Reference Prefix:** Any imported reference SVG (`TASK-1004`, `TASK-1012` chart patterns) MUST carry the `REF/` prefix (e.g., `REF/Foundations/ColorSwatches`, `REF/Charts/Pattern-02`). **`REF/` frames are never counted as native Figma components.**

### 5.2 Figma Variables & Styles Naming (`EVRA-DOC-588`–`615`)
Figma Variable names and Style names MUST map 1:1 to Phase 05 canonical full-word dot-paths and Web CSS custom properties (`--evra-*`):

| Token Layer | Repository Canonical Path | Web CSS Custom Property | Figma Variable / Style Path | Ownership & Usage Rule |
|---|---|---|---|---|
| **Layer 1 (Primitives)** | `colors.<family>.<shade>` (`colors.violet.600`, `colors.base.white`) | `--evra-palette-<family>-<shade>` | `L1/colors/<family>/<shade>` | `145` hexes (`EVRA-DOC-588`). Internal reference only; components bind to Layer 2/3. |
| **Layer 2 (Semantic Colors)** | `color.<category>.<role>` (e.g., `color.action.primary.background`) | `--evra-color-action-primary-background` | `L2/color/action/primary/background` | `84` keys (`EVRA-DOC-588`); Light & Dark modes (`EVRA-DOC-610`). |
| **Layer 2 (Non-Color Scales)** | `space.*`, `radius.*`, `border.width.*`, `elevation.*`, `motion.*`, `icon.size.*`, `avatar.size.*`, `dialog.maxWidth.*` | `--evra-<domain>-<key>` | `L2/<domain>/<key>` | `98` non-color L2 roles (`182` total L2 roles, `EVRA-DOC-615`). |
| **Layer 3 (Component Tokens)** | `comp.<slug>.<role>` (`80` slots across `19` families) | `--evra-<slug>-<role>` | `L3/<slug>/<role>` | Defined in `EVRA-DOC-591` & `EVRA-DOC-609`. Must resolve to a valid L2 fallback. |

- **Strict Legacy Shorthand Ban (`GAP-DES-004`, `DES-PROP-008`):** Pre-Phase-05 shorthands found in `v0.3.0` Section 16 blocks (`surface.*`, `action.*.hover`, `--evra-button-bg`, `status.error.*`, `spacing.*`) are **FORBIDDEN** in Figma Variables, Styles, and Evidence tables. Always use `color.surface.*`, `backgroundHover`, `backgroundPressed`, `foreground`, `status.danger.*`, and `space.*`.
- **Starter Variable Modes Contingency (`GAP-DES-009`):** If Figma Free Starter restricts a Variable Collection to `1` mode (Light only) or restricts Variables count, `TASK-1002` records the exact limit and `TASK-1005` partitions Dark tokens into an explicit `L2-Dark/...` Style/Variable group or side-by-side Dark Style tokens (`[Light]` / `[Dark]` suffixes) while preserving identical `84`-key names.

### 5.3 Repository Asset & Evidence Path Naming (`DEC-FP-003` Option A)
All repository-stored design artifacts live inside `docs/06-figma-design/` using deterministic lowercase kebab-case filenames paired with uppercase `EVRA-COMP-NNN`:
- **Component Build Specs:** `docs/06-figma-design/components/<domain>/EVRA-COMP-<NNN>-<slug>.md` (and `README.md` index per domain).
- **Component Evidence Records:** `docs/06-figma-design/evidence/<domain>/EVRA-COMP-<NNN>-<slug>-EVIDENCE.md` (instantiated from [FIGMA-COMPONENT-EVIDENCE-TEMPLATE.md](./templates/FIGMA-COMPONENT-EVIDENCE-TEMPLATE.md)) plus domain index `docs/06-figma-design/evidence/<domain>/REVIEW.md`.
- **PNG Visual Proof Exports (Committed in Git):**
  - Rendered directly from the local SVG/HTML visual artboards (no fabricated or manual Figma exports):
  - `docs/06-figma-design/evidence/<domain>/EVRA-COMP-<NNN>-<slug>-web-light-<board>.png`
  - `docs/06-figma-design/evidence/<domain>/EVRA-COMP-<NNN>-<slug>-web-dark-<board>.png`
  - `docs/06-figma-design/evidence/<domain>/EVRA-COMP-<NNN>-<slug>-native-light-<board>.png` *(omitted for `4` `WEB_ONLY` components)*
  - `docs/06-figma-design/evidence/<domain>/EVRA-COMP-<NNN>-<slug>-native-dark-<board>.png` *(omitted for `4` `WEB_ONLY` components)*
  - Allowed `<board>` suffixes: `states`, `variants`, `anatomy`, `responsive`, `schematic`.
  - **Size Hygiene (`DEC-FP-003` Option A):** Export compressed `@1x`/`@2x` PNGs targeted cleanly at review readability (~`50–300 KB` per board); never commit multi-megabyte raw dumps or `.fig` binaries.
- **Optional External `.fig` Exports (Outside Git, Not Required):** If the Maintainer ever imports SVGs into Figma manually later, `.fig` files stay outside Git (`EVRA-UI-<FileTag>_<YYYY-MM-DD>_<TASK-10XX>_v<X.Y.Z>.fig`).

---

## 6. Light/Dark Parity, Interaction States, & Platform Split Rules

### 6.1 Light & Dark Theme Parity (`EVRA-DOC-588`, `595`, `610`)
Every visual component (`128` components = `50 VALIDATED` + `78 VALIDATED_WITH_CARRIED_SCALE_NOTES`) MUST demonstrate **full Light and Dark theme parity** using separately authored semantic mappings:
1. **No Mechanical Inversion:** Dark surfaces step monotonically upward (`slate.950 #020618` canvas -> `slate.900 #0F172B` default -> `slate.800 #1D293D` raised/overlay/subtle).
2. **Ink Polarity Switch:** Dark primary/status solid fills (`violet.400`, `green.400`, `yellow.400`, `red.400`, `sky.400`) pair strictly with dark ink (`slate.950 #020618`), never `#FFFFFF`.
3. **Interactive Control Border Floor (`SC 1.4.11`):** Interactive bounds (`Input`, `Select`, `Checkbox`, `Radio`, `Switch`, `Secondary Button`) MUST use `color.border.default` (`#62748E`, `>= 3.07:1`), never decorative `color.border.subtle` (`1.23:1` L / `1.72:1` D).
4. **`DES-PROP-010` Subtle-Surface Guard:** `color.text.muted` (`#62748E`) is **prohibited** for `<18pt` text atop Light `color.surface.subtle` (`#F1F5F9`, `4.35:1 < 4.5:1`); use `color.text.secondary` (`#45556C`, `6.92:1`) or `color.text.primary` (`#0F172B`, `16.28:1`).
5. **`DES-PROP-006` Chart Pattern Guard:** All `color.chart.1`–`8` visualizations MUST render `1px–2px` `color.surface.default` gaps between abutting slices/bars AND include redundant pattern/dash/marker encodings.
6. **Carried Non-Color Scalar Notes (`EVRA-DOC-614`):** The `78` components carrying `opacity.*`, `zIndex`, `space.0_5`, `BottomSheet` spring/detents (`[0.25, 0.50, 0.90]`), or `breakpoint.2xl` notes MUST annotate those values visually as `CARRIED_SCALE_NOTE (M05.9 pending)` rather than claiming locked TS literals.

### 6.2 Canonical Interaction State Matrix (`EVRA-DOC-612`)
Figma state boards cover the `7` core visual states plus `Selected` and `ReadOnly` strictly according to each component's applicability in [EVRA-DOC-612](../05-foundation/component-token-mapping/14-COMPONENT-STATE-COVERAGE-MATRIX.md):

| State | Visual & Token Requirement | Applicability Rule |
|---|---|---|
| **`Default`** | Baseline resting surface, border, and foreground tokens | Required on all visual components |
| **`Hover`** *(Web)* | `@media(hover:hover)` pointer feedback (`backgroundHover`, `border.strong`) | Web artboards only (`0` hover states on Native touch artboards) |
| **`FocusVisible`** | `color.focus.ring` (`violet.600` L / `violet.400` D) + `2px` `color.focus.ringOffset`, `>= 5.13:1` unobscured (`SC 2.4.11`) | Required on all focusable components |
| **`Active`** *(Pressed)* | `backgroundPressed` (Web) / RN `Pressable` pressed fill or `android_ripple` (Native) | Required on interactive triggers/controls |
| **`Disabled`** | `color.surface.disabled`, `color.text.disabled`, `color.border.disabled` (`EXEMPT_DISABLED` under `SC 1.4.3`) | Required where `Disabled = Mapped` in `EVRA-DOC-612` |
| **`Error`** *(Invalid)* | `color.status.danger.border` (`>= 3.0:1`), error text/icon (`color.status.danger.foreground`) | Required where `Error / Invalid = Mapped` in `EVRA-DOC-612` |
| **`Loading`** | Spinner/skeleton/aria-busy visual representation preserving layout bounds | Required where `Loading = Mapped` in `EVRA-DOC-612` |
| **`Selected` / `ReadOnly`** | `color.selection.*` tokens / read-only non-editable surface cues | Required where `Mapped` in `EVRA-DOC-612` |

### 6.3 Web vs. React Native Split & `WEB_ONLY` Exclusions (`EVRA-DOC-373`, `611`)
- **`SHARED_CONTRACT_WEB_NATIVE` (`136` components):** Maintain shared semantic tokens while separating Web (`CSS Modules`, hover, focus ring, responsive breakpoints) and Native (`StyleSheet.create`, unitless `dp`, `hitSlop >= 44×44pt` / `48×48dp`, iOS `shadow*` vs. Android `elevation`, `allowFontScaling`, safe areas). Zero CSS custom properties (`var(--evra-*)`) may appear in Native Figma annotations.
- **`WEB_PRIMARY_NATIVE_ADAPTED` (`15` components):** Author full desktop/tablet/mobile Web design plus dedicated mobile-adapted Native artboards (replacing hover tables/menus with touch sheets/scroll behavior per `EVRA-DOC-611`).
- **`WEB_ONLY` (`4` components — Strict Native Exclusion):**
  - **`EVRA-COMP-120` `Kbd`** (`07-specialized`)
  - **`EVRA-COMP-146` `SkipLink`** (`08-infrastructure`)
  - **`EVRA-COMP-149` `ClientOnly`** (`08-infrastructure`)
  - **`EVRA-COMP-151` `ThemeInitScript`** (`08-infrastructure`)
  - **Rule:** Tag `[WEB_ONLY]` on Web boards and **strictly exclude** from Page `11 React Native Adaptations` (`TASK-1019`) and Native PNG exports. Record `NOT_APPLICABLE (WEB_ONLY)` in the component's evidence sheet.

### 6.4 Non-Visual, Layout-Only, & Geometry-Only Disposition (`27` Components, `GAP-DES-006`)
Do **not** fabricate fake UI chrome (cards, buttons, or borders) for components lacking painted surfaces in `EVRA-DOC-615`:
- **`7` `VALIDATED_LAYOUT_ONLY`** (`Stack`, `Flex`, `Spacer`, `AspectRatio`, `Grid`, `MasonryGrid`, `Container`): Author dashed-guide Auto Layout / spacing schematic frames consuming `space.*` / `breakpoint.*` tokens.
- **`1` `VALIDATED_GEOMETRY_ONLY`** (`EVRA-COMP-152` `BreakpointShow`): Author responsive viewport visibility schematic diagram.
- **`19` `VALIDATED_NON_VISUAL`** (Domain `08` Infrastructure providers/hooks/behavioral wrappers): Author standardized `[SCHEMATIC / NON-VISUAL]` architectural boundary cards documenting contract behavior (`Portal`, `FocusTrap`, `ThemeProvider`, etc.) or justified `NOT_APPLICABLE` visual disposition in `TASK-1016`.

---

## 7. Lifecycle States, Review/QA Gates, & Change Control

### 7.1 Component Design Lifecycle States
Every canonical ID (`EVRA-COMP-001`–`155`) tracks exactly one lifecycle status in its evidence sheet and `155-COMPONENT-DESIGN-TRACEABILITY.csv`:
- `NOT_STARTED` — Baseline spec inspected; no Figma build spec or artboard started.
- `SPEC_READY` — Repo-side Figma build sheet authored (`TASK-1006` / `1009`–`1016`) and traceable to `v0.3.0` + `EVRA-DOC-599`.
- `IN_FIGMA_BUILD` — Maintainer actively authoring native Figma Component Set / Schematic frame.
- `EVIDENCE_CAPTURED` — Figma URLs, token table, state matrix, and valid Git-committed `.png` exports populated.
- `QA_PASSED` — Automated script checks + visual contrast/platform QA passed (`TASK-1008`, `1017`, `1022`, `1023`) with zero open critical defects.
- `MAINTAINER_APPROVED` — Explicitly signed off by Maintainer (`Ezhil`) at Pilot/Domain/Phase approval gate.
- `NOT_APPLICABLE` — Justified non-visual or `WEB_ONLY` Native exclusion approved at `TASK-1016` / `1019` / `1025`.
- `RETURN_FOR_REWORK` — Returned by QA or Maintainer with logged defect ID (`EVRA-DOC-618` / `04-DESIGN-DEFECT-REGISTER.md`).

### 7.2 Sequential Stage Gates (`TASK-1000`–`TASK-1026`)
1. **`PHASE-00` (`D00`, `TASK-1000`–`1002`):** Intake baseline (`COMPLETED`) -> Governance & Template (`TASK-1001`, `COMPLETED`) -> Local Visual UI/UX Workbench Capability & Rendering Audit (`TASK-1002`, `DEC-FP-006`).
2. **`PHASE-01` (`D01`, `TASK-1003`–`1005`):** Foundation spec -> Deterministic SVG/JSON/HTML Foundations Studio generation -> Browser-rendered Foundation PNG proofs & `FOUNDATIONS-REVIEW.md` (`MANUAL` Maintainer visual sign-off).
3. **`PHASE-02` (`D02`, `TASK-1006`–`1008`):** `8`-Pilot specs -> Pilot SVG/HTML visual artboards & rendered PNG proofs -> Pilot QA (`01-PILOT-DESIGN-QA-REPORT.md`) & conventions lock updating `EVRA-DOC-638`.
4. **`PHASE-03` (`D03`, `TASK-1009`–`1017`):** Sequential `8` Domain visual batches (`18/34/11/24/14/13/18/23`) -> `155`-component completeness & CSV audit (`TASK-1017`, `CRITICAL`).
5. **`PHASE-04` (`D04`, `TASK-1018`–`1019`):** Web adaptations showcase (`155` comps) -> React Native adaptations showcase (`151` eligible + `4/4` `WEB_ONLY` excluded).
6. **`PHASE-05` (`D05`, `TASK-1020`–`1021`):** Application patterns (`MANUAL`/`HYBRID` explicit `PHASE-05` human approval gate per `DEC-FP-002`) -> Clickable interactive HTML/JS UX prototype flows (`TASK-1021`).
7. **`PHASE-06` (`D06`, `TASK-1022`–`1026`):** Visual Accessibility QA (`M057-RUN-01`–`04` preserved `NOT_TESTED`) -> Automated Asset/Evidence SHA-256 & PNG validation (`TASK-1023`) -> Documentation Reconciliation (`TASK-1024`) -> Maintainer Approval (`TASK-1025`, `Ezhil` only) -> Design Closure (`TASK-1026`, `M05.9 = NOT AUTHORIZED`).

### 7.3 Change-Control & Verification Rules
- **No Unilateral API/Token Invention:** If a Figma designer discovers an API or token ambiguity during `TASK-1007`–`1021`, log a defect/proposal in `04-DESIGN-DEFECT-REGISTER.md` / `04-DESIGN-GAP-REGISTER.md` and escalate to the Maintainer; never silently alter `EVRA-COMP-001`–`155` contracts or invent new component IDs.
- **No Agent Self-Promotion:** AI agents keep documents at `IN_REVIEW` (or `DRAFT`). Only Maintainer `Ezhil` may authorize `APPROVED` transitions (`EVRA-DOC-008`).
- **Independent Verification Gate:** Every task runs its designated `scripts/verify_*.py` check after final edits; missing or skipped checks must be reported honestly as `NOT_RUN` / `BLOCKED`.
- **Evidence Integrity:** Fabricating PNGs, Figma URLs, SHA-256 hashes, or runtime verification passes is a hard failure condition.
