# EVRA-ADR-006 — Design-Token Architecture and Layering

| Field | Value |
|---|---|
| **ADR Identifier** | `EVRA-ADR-006` |
| **Title** | Three-Layer Design-Token Hierarchy (`Primitive`/`Semantic` in `@evra-ui/tokens` -> Local `Component` Overrides) & Single-Owner Contrast Validation |
| **Status** | `ACCEPTED` |
| **Date** | `2026-12-16` |
| **Version** | `1.1.0` *(Phase 02.2 Refinement)* |

---

## 1. Context
`TSR-001` and `TSR-002` mandate platform-agnostic raw design tokens separated cleanly from semantic intent (`surface`, `text`, `border`, `action`, `status`, `focus.ring`), `light`/`dark` switching (`TSR-004`), and contrast-verified pairs (`A11Y-009`), while keeping `@evra-ui/tokens` decoupled from downstream components (`NFR-007`). Phase 02.1 audit (`FND-009`, `COR-009`) spotted minor doc inconsistencies where `EVRA-DOC-042`/`050` still implied Layer 3 component files or duplicate contrast-ratio checkers lived inside `@evra-ui/tokens`.

## 2. Problem Statement
Which package owns each layer of the 3-layer token hierarchy (`Primitive`, `Semantic`, `Component`) and which shared package owns the canonical WCAG contrast-ratio validator (`A11Y-009`) without creating cross-layer duplication or coupling?

## 3. Decision Drivers
* Support seamless `light`/`dark` mode switching via semantic indirection (`TSR-002`, `TSR-004`).
* Prevent adding new components in Phase 04/05 from mutating `@evra-ui/tokens` core schemas (`NFR-007`, `SRC-003` L583).
* Establish **one canonical owner** (`@evra-ui/theme`) for relative-luminance / WCAG contrast-ratio calculations (`A11Y-009`, `COR-009`).
* Avoid coupling `@evra-ui/tokens` to `@evra-ui/react` or `@evra-ui/native` (`NFR-005`).

## 4. Considered Options
* **Option A — Flat Single-Layer Token Dictionary (`--evra-blue`, `--evra-gray`):** Forces components to hardcode color names directly, breaking dark mode and brand theme swaps.
* **Option B — Central Component-Token Definitions Inside `@evra-ui/tokens` for All 50 Categories:** Couples core tokens directly to every future widget (`NFR-007` violation).
* **Option C — Split-Owner Three-Layer Model + Canonical Theme Contrast Checker (`PROPOSED` Recommendation):**
  1. **Layer 1 (Primitive Tokens — owned by `@evra-ui/tokens`):** Context-free numeric & hue scales.
  2. **Layer 2 (Semantic Tokens — owned by `@evra-ui/tokens`):** Mode-aware intent & contrast pairs (`surface.*`, `text.*`, `action.*`, `status.*`, `focus.ring`).
  3. **Layer 3 (Component Tokens — owned locally inside `@evra-ui/react` & `@evra-ui/native`):** Scoped `--evra-<comp>-*` CSS variables / native resolvers defaulting to Layer 2 semantic tokens without touching `@evra-ui/tokens`.
  4. **Single Contrast Validator (`@evra-ui/theme`):** `calculateContrastRatio` / luminance helpers reside strictly in `@evra-ui/theme` and are invoked by CI/build checks validating `@evra-ui/tokens` default sets (`A11Y-009`).

## 5. Accepted Decision *(Maintainer Approved — `Ezhil`, `2026-12-16`)*
**Accepted Decision: Option C — Confine `@evra-ui/tokens` strictly to Layer 1 + Layer 2, locate Layer 3 component tokens locally inside `react`/`native`, and assign canonical contrast calculation exclusively to `@evra-ui/theme` — cleanly distinguishing (1) contrast calculation math (`@evra-ui/theme`), (2) normative WCAG validation policy (`A11Y-009`), (3) automated CI token-pair checks (`@evra-ui/tokens` defaults), and (4) optional runtime custom-theme validation (`ThemeSchema` / dev warnings).**

## 6. Rationale
Isolating Layer 1 + Layer 2 in `@evra-ui/tokens` keeps `tokens` stable across all 50 future component specs (`NFR-007`), while assigning contrast math solely to `@evra-ui/theme` (`EVRA-DOC-042` / `044`) eliminates duplicate luminance code (`FND-009`) and aligns runtime custom-theme checks with CI default-token checks.

## 7. Advantages
* Zero breaking edits to `@evra-ui/tokens` when new components ship in Phase 04+.
* Single authoritative contrast-ratio implementation (`@evra-ui/theme`), zero formula drift.
* Emits static `--evra-*` CSS variables (`tokens.css`) and strict `as const` TypeScript types cleanly (`NFR-025`).

## 8. Disadvantages
* Phase 04 component specs must follow strict `--evra-<comp>-*` naming discipline to avoid Layer 3 naming collisions.
* Concrete palette hex values and scale numerals remain deferred to Phase 05 Foundation token authoring.

## 9. Consequences
* `@evra-ui/tokens` contains NO `component/` source module and NO duplicate contrast calculator; build-time verification tests execute `@evra-ui/theme`'s `calculateContrastRatio` over `defaultLightTheme` and `defaultDarkTheme`.
* Concrete palette literals await Phase 05 visual approval.

## 10. Alternatives Rejected
* **Option A (Flat tokens):** Breaks dark mode and consumer theming (`TSR-004`, `TSR-005`).
* **Option B (All Layer 3 in `@evra-ui/tokens`):** Prematurely couples core tokens to 50 components (`SRC-003` L583).

## 11. Related Requirements
* **Directly Addressed:** `TSR-001` (`APPROVED`), `TSR-002` (`APPROVED`), `TSR-004` (`APPROVED`), `NFR-007` (`APPROVED`), `A11Y-009` (`APPROVED`).
* **Supporting:** `FR-025` (`APPROVED`), `FR-028` (`APPROVED`), `TSR-007` (`APPROVED`), `TSR-012`–`TSR-015` (`APPROVED`), `NFR-006` (`APPROVED`), `NFR-018` (`APPROVED`), `A11Y-005` (`APPROVED`).
* **Related:** `A11Y-010` (`APPROVED`), `NFR-025` (`APPROVED`).

## 12. Related Open Questions
* `Q-003` (Package boundary responsibilities), `Q-014` (`tokens.css` distribution), `Q-015` (Theme schema integration).

## 13. Related Architecture Documents
* [06-PACKAGE-ARCHITECTURE.md](../06-PACKAGE-ARCHITECTURE.md) (`EVRA-DOC-042`)
* [08-SHARED-FOUNDATION-ARCHITECTURE.md](../08-SHARED-FOUNDATION-ARCHITECTURE.md) (`EVRA-DOC-044`)
* [14-DESIGN-TOKEN-ARCHITECTURE.md](../14-DESIGN-TOKEN-ARCHITECTURE.md) (`EVRA-DOC-050`)
* [15-THEME-ARCHITECTURE.md](../15-THEME-ARCHITECTURE.md) (`EVRA-DOC-051`)
* [16-ACCESSIBILITY-ARCHITECTURE.md](../16-ACCESSIBILITY-ARCHITECTURE.md) (`EVRA-DOC-052`)

## 14. Validation Criteria
* Pure Node unit suite verifies `calculateContrastRatio` lives solely in `@evra-ui/theme`, and CI passes `>= 4.5:1` / `>= 3:1` checks across all default semantic `light` and `dark` token pairings (`A11Y-009`).
* Package linter confirms `@evra-ui/tokens` contains no Layer 3 component overrides or runtime CSS imports.

## 15. Review History
* `2026-12-16` — `1.0.0` (`PROPOSED`): Initial Phase 02 design-token layering ADR.
* `2026-12-16` — `1.1.0` (`PROPOSED`): Harmonized Layer 3 ownership & single contrast owner `@evra-ui/theme` across all docs (`COR-009` / `FND-009`), and standardized 20-element ADR template (`COR-007`).
* `2026-12-16` — `1.1.0` (`ACCEPTED`): Explicitly **`ACCEPTED`** by Maintainer (`Ezhil`, Phase 02.3 ruling), distinguishing contrast calculation, validation policy, CI checks, and runtime custom-theme validation (`14-DESIGN-TOKEN-ARCHITECTURE.md`).

## 16. Supersession Information
* No prior ADR superseded. Status: `ACCEPTED` (`2026-12-16` — `Ezhil`).
