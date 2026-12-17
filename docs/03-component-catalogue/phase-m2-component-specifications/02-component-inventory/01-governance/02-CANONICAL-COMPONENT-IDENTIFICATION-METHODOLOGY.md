# Phase 03 M2.2.1 — Canonical Component Identification Methodology

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-180` |
| **Title** | Phase 03 M2.2.1 — Canonical Component Identification Methodology |
| **Version** | `1.0.0` |
| **Status** | `APPROVED` |
| **Approved Date** | `2026-12-17` |
| **Approved By** | `Ezhil` *(Maintainer — `DEC-P3-M2-008` `ACCEPT`)* |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Software Architect & Component System Lead |
| **Reviewer** | Maintainer (`Ezhil` — Approved `2026-12-17`) |
| **Purpose** | Define the deterministic 7-step evidence-driven methodology, entity classification distinctions, boundary test questions, and conflict resolution protocol used to derive canonical EVRA UI components from `CAT-001`–`CAT-050`. |
| **Scope** | Governing methodology for `M2.2.2`–`M2.2.7`; creates no actual component candidates or `EVRA-COMP-NNN` allocations during `M2.2.1`. |
| **Related Documents** | [01-M2-2-INVENTORY-GOVERNANCE-OVERVIEW.md](./01-M2-2-INVENTORY-GOVERNANCE-OVERVIEW.md), [03-COMPONENT-INVENTORY-DATA-DICTIONARY.md](./03-COMPONENT-INVENTORY-DATA-DICTIONARY.md), [04-SCOPE-AND-PROVENANCE-RULES.md](./04-SCOPE-AND-PROVENANCE-RULES.md), [05-COMPONENT-ID-ALLOCATION-STANDARD.md](./05-COMPONENT-ID-ALLOCATION-STANDARD.md), [11-COMPONENT-CATEGORY-OWNERSHIP-MATRIX.md](../../../11-COMPONENT-CATEGORY-OWNERSHIP-MATRIX.md) |

---

## 1. Seven-Step Evidence-Driven Methodology

Every category (`CAT-001`–`CAT-050`) across all eight domains MUST traverse all seven steps sequentially:

### Step 1 — Inspect Category Definition (`M2.2.2`)
Inspect the authoritative master catalogue ([02-50-CATEGORY-MASTER-CATALOGUE.md](../../../02-50-CATEGORY-MASTER-CATALOGUE.md)) and corresponding M1 domain catalogue ([03-FOUNDATION-CATEGORIES.md](../../../03-FOUNDATION-CATEGORIES.md)–[10-INFRASTRUCTURE-CATEGORIES.md](../../../10-INFRASTRUCTURE-CATEGORIES.md)), plus [11-COMPONENT-CATEGORY-OWNERSHIP-MATRIX.md](../../../11-COMPONENT-CATEGORY-OWNERSHIP-MATRIX.md), extracting verbatim:
`Category ID`, `Category Name`, `Purpose`, `Scope`, `Responsibilities`, `Representative Components`, `Inclusions`, `Exclusions`, and `Provenance`.

### Step 2 — Identify Entity Types & Candidate Components (`M2.2.2`)
Classify every named item or requirement concept cleanly into one of ten mutually distinct entity types rather than defaulting every noun to a public component:

| Entity Classification | Canonical `EVRA-COMP-NNN` Eligibility | Placement / Handling |
|---|---|---|
| **Standalone Component** | **Eligible (`IN_SCOPE` candidate)** | Dedicated canonical component spec & public export |
| **Compound Component Root** | **Eligible (`IN_SCOPE` candidate)** | Owns shared implicit Context + bundled sub-parts inside parent spec |
| **Compound Subcomponent** | **Parent-owned by default** *(exception only if independently reusable cross-widget)* | Documented under compound parent (`EVRA-DOC-149` Sec. `2.2`) |
| **Internal Implementation Element** | **Not eligible** *(Zero standalone public ID)* | Private internal module / helper (`_internal/`) |
| **Component Variant** | **Not standalone** *(Modeled as `variant`/`size`/`tone` prop)* | Consolidated inside owning component spec (`FR-004`, `CBR-002`) |
| **Utility Function** | **Not component (`EVRA-COMP-NNN`)** unless wrapped UI primitive | Pure helper in `@evra-ui/core` / `@evra-ui/theme` / `@evra-ui/react/server` |
| **Hook (`use*`)** | **Paired with headless/styled owner** (not standalone unless headless API spec) | Owned by `@evra-ui/core`, `@evra-ui/headless-web`, or `@evra-ui/native/headless` |
| **Provider Component** | **Eligible** *(Infrastructure `CAT-044` or Context boundary)* | Canonical provider entry (e.g., `ThemeProvider`, `PortalHost`) |
| **Design Token Set** | **Not component** (`@evra-ui/tokens` only, `ADR-006`) | Governed by token architecture; never assigned `EVRA-COMP-NNN` |
| **Infrastructure Primitive / Guard** | **Eligible** if public/cross-cutting (`Portal`, `FocusScope`, `ErrorBoundary`) | Canonical Infrastructure entry (`CAT-044`–`050`) |

### Step 3 — Evaluate the Eight Mandatory Component Boundary Criteria (`M2.2.2`–`M2.2.3`)
For every candidate component, answer and document all eight questions explicitly:
1. **Independent Responsibility:** Does it solve a cohesive UI/interaction problem distinct from existing components?
2. **Public API Need:** Does it require an independent public prop/event TypeScript interface?
3. **Independent Accessibility Behavior:** Does it establish its own semantic role, keyboard sequence, focus behavior, or RN accessibility mapping (`WCAG 2.2 AA` / VoiceOver / TalkBack)?
4. **Own Interaction Contract:** Does it own distinct controlled/uncontrolled state or press/keyboard mechanics?
5. **Reusable Composition Primitive:** Is it composed across multiple unrelated higher-order components (`Portal`, `Overlay`, `FocusScope`, `FloatingAnchor`)?
6. **Slot vs. Child Boundary:** Is it merely a named slot (`startIcon`) or internal compound child (`DialogTitle`) tightly bound to one parent?
7. **Variant vs. Entity Boundary:** Is it merely a styling/density variant (`variant="outlined"`) rather than an independent component?
8. **Independent Export Justification:** Should consumers import it cleanly (`@evra-ui/react/<slug>` / `@evra-ui/native/<slug>`) without pulling unrelated dependencies?

### Step 4 — Resolve Duplicate & Overlapping Candidates (`M2.2.3`)
Cross-check candidate names and responsibilities across all 50 categories (`M1` ownership baseline + ADR contracts):
* Select **one and only one** primary `CAT-NNN` canonical owner per component.
* Record secondary composition or functional links in `Secondary Category Relationships` without splitting ownership.
* Document explicit ownership rationale; mark genuinely ambiguous boundaries **`NEEDS_DECISION`** rather than inventing unverified consensus.

### Step 5 — Determine Inventory Scope Status (`M2.2.3`)
Assign one explicit inventory scope state per [04-SCOPE-AND-PROVENANCE-RULES.md](./04-SCOPE-AND-PROVENANCE-RULES.md): `IN_SCOPE`, `PROPOSED`, `DEFERRED`, `OUT_OF_SCOPE`, or `NEEDS_DECISION`. *(Never equate inventory scope with wave implementation priority per `DEC-P3-M1-003`.)*

### Step 6 — Assign Canonical Identifiers (`M2.2.4` Only)
Allocate `EVRA-COMP-NNN` IDs cleanly to approved `IN_SCOPE` components strictly after `M2.2.3` sign-off per [05-COMPONENT-ID-ALLOCATION-STANDARD.md](./05-COMPONENT-ID-ALLOCATION-STANDARD.md). Never mint IDs earlier in `M2.2.1`–`M2.2.3`.

### Step 7 — Validate All Invariants (`M2.2.5`–`M2.2.7`)
Run every identity, ownership, `ADR-003` tier, platform coverage, dependency, composition, provenance, Phase 01 traceability, and master-vs-domain parity check before marking `M2.2` `READY_FOR_REVIEW`.

---

## 2. Valid Per-Category Inventory Outcomes (All 8 Domains)

Across `Foundation` (`CAT-001`–`006`), `Forms` (`CAT-007`–`014`), `Navigation` (`CAT-015`–`017`), `Data Display` (`CAT-018`–`023`), `Feedback` (`CAT-024`–`029`), `Advanced Layout` (`CAT-030`–`035`), `Specialized` (`CAT-036`–`043`), and `Infrastructure` (`CAT-044`–`050`), **every category must receive explicit documented coverage** and may legitimately yield:
1. One standalone canonical component (`CAT-004` -> e.g., glyph primitive `Icon`, subject to M2.2.2 review);
2. Multiple distinct canonical components or compound component families;
3. Zero independently exported UI components (e.g., pure server utility / composition-only family — explicitly explained);
4. Only internal composition primitives or infrastructure hooks;
5. Explicit `DEFERRED` or `OUT_OF_SCOPE` candidate records with documented rationale.
