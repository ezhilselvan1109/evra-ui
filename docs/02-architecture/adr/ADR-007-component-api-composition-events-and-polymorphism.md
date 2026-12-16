# EVRA-ADR-007 — Component API, Composition, Event Contracts (`onClick`/`onPress`), `sx` Exclusion & Polymorphism

| Field | Value |
|---|---|
| **ADR Identifier** | `EVRA-ADR-007` |
| **Title** | Platform-Idiomatic Events (`onClick`/`onPress`), `sx` Exclusion, Compound/Slot Composition & Bounded Polymorphism |
| **Status** | `ACCEPTED` |
| **Date** | `2026-12-16` |
| **Version** | `1.1.0` *(Phase 02.2 Refinement)* |

---

## 1. Context
Source reconciliation (`EVRA-DOC-004`, `REC-006`, `REC-011`, `EVRA-DOC-006` `Q-007` & `Q-019`) identified key API conflicts across reference materials:
1. `SRC-002` (`L422`) proposed an optional `sx` runtime styling prop (`CONF-005`).
2. `SRC-003` (`L517`) proposed `onPress` as a cross-platform activation callback including Web (`REC-011`), conflicting with React DOM HTML button/anchor attributes (`onClick`, `onKeyDown`, event metadata).
3. Reference ecosystems (`SRC-006`: MUI, Radix UI, Base UI, React Aria, RN Paper, Tamagui) offer competing patterns for composition (`asChild` / `render` prop / `as` generic / compound sub-components). Additionally, `COR-003` (`EVRA-ADR-005`) removed any dependency of Web `ThemeProvider` on unapproved `asChild` polymorphism.

## 2. Problem Statement
Which event contracts (`onClick` vs. `onPress`), `sx` runtime styling boundary, and composition/polymorphism patterns should govern EVRA UI's public component APIs without hurting TypeScript typecheck latency (`NFR-025`) or forcing platform compromises?

## 3. Decision Drivers
* Enforce zero runtime CSS-in-JS injection (`CON-003`, `NFR-001`, `TSR-010`).
* Preserve idiomatic HTML attributes & TypeScript ergonomics on Web (`FR-006`, `CBR-005`).
* Preserve native `PressableProps` ergonomics on React Native (`FR-012`, `PLR-010`).
* Maintain fast TypeScript type inference and strict accessible semantic defaults (`NFR-025`, `A11Y-001`).
* Decouple core infrastructure (`ThemeProvider`, `COR-003`) from optional/proposed polymorphism APIs (`CBR-011` `PROPOSED`).

## 4. Considered Options
1. **`sx` Styling API (`Q-019`):**
   * *Option 1A — Adopt `sx` Runtime Prop:* Requires runtime style hashing/injection on Web, violating `CON-003` & `NFR-001`.
   * *Option 1B — Exclude `sx` Prop:* Styling flows strictly through theme tokens, `--evra-*` CSS variables + `className` (Web), and `StyleSheet`/`style` (Native) (`TSR-010`–`011`).
2. **Activation Callback Contract (`Q-019`, `CBR-005`):**
   * *Option 2A — Universal `onPress` on Web & Native (`SRC-003` L517):* Forces non-standard `onPress` wrappers on HTML `<button>`/`<a>`, surprises React/Next.js consumers expecting `MouseEvent` `onClick`, and interferes with native HTML form submission.
   * *Option 2B — Unified Shared State Callbacks (`onChange`, `onOpenChange`, `onValueChange`) + Platform-Idiomatic Activation (`onClick` on Web, `onPress` on Native):* Documents exact differences transparently in Phase 04 `CBR-015` tables.
3. **Composition & Polymorphism (`Q-007`, `FR-002` / `CBR-008` / `CBR-011` `PROPOSED`):**
   * *Option 3A — Polymorphic `as` Generic Prop Everywhere:* Degrades TypeScript inference latency across 50 component categories and invites unsafe tag swaps on ARIA controls.
   * *Option 3B — Bounded Slot/Compound Composition (`render` prop / opt-in `asChild` strictly on trigger wrappers needing link/custom composition; explicit `tag` prop on `Typography`; compound sub-components for `HEADLESS_AND_STYLED`):* Preserves fast TypeScript types (`DXR-003`) and strict accessibility semantics (`A11Y-001`).

## 5. Accepted Decision *(Maintainer Approved — `Ezhil`, `2026-12-16`)*
**Accepted Decision: Option 1B (Exclude `sx`), Option 2B (Platform-Idiomatic `onClick` Web / `onPress` Native + Shared State Callbacks `onChange`/`onOpenChange`/`onValueChange`), and Option 3B (Bounded Compound/Slot Composition & Trigger Polymorphism), requiring component-level API and platform-difference documentation (`CBR-015`).**

*(Promoting `FR-002`, `CBR-008`, `CBR-011`, and `CBR-016` from `PROPOSED` to `APPROVED` remains subject to explicit Maintainer ruling on these options; `ThemeProvider` itself uses Root/`display:contents`/`getRootProps()` independently per `EVRA-ADR-005`.)*

## 6. Rationale
Rejecting `sx` guarantees zero runtime CSS-in-JS. Using `onClick` on Web and `onPress` on Native respects both React ecosystems (`EVRA-DOC-005` Sec. 3) without forcing unnatural Web wrappers, while bounding polymorphism preserves fast IDE autocomplete (`DXR-003`, `DXR-005`) and clean host `ref` forwarding (`CBR-009`–`010`).

## 7. Advantages
* Zero CSS runtime injection overhead (`NFR-001`).
* Idiomatic Web HTML & Native `Pressable` TypeScript developer experience (`CBR-005`).
* Avoids TypeScript `as`-prop compiler lag across 50 component categories (`DXR-003`).
* Clear `CBR-015` Web vs. Native migration tables in every component doc.

## 8. Disadvantages
* Developers porting JSX directly between Web and Native translate `onClick` <-> `onPress` and `className` <-> `style` explicitly at platform boundaries rather than using identical trigger prop names.

## 9. Consequences
* Phase 04 `EVRA-COMP-xxx` templates MUST enforce the `Web vs. Native Differences` (`CBR-015`) section covering `onClick`/`className` vs. `onPress`/`style`.
* Any future `sx` proposal requires a dedicated superseding ADR (`EVRA-DOC-020` `TSR-010`).

## 10. Alternatives Rejected
* **Option 1A (`sx` prop):** Contradicts CSS Modules + zero runtime CSS baseline (`CON-003`).
* **Option 2A (`onPress` on Web):** Degrades Web HTML interoperability and form semantics.
* **Option 3A (Universal generic `as` prop):** Slows TS compilation and weakens semantic HTML defaults.

## 11. Related Requirements
* **Directly Addressed:** `FR-004` (`APPROVED`), `FR-006` (`APPROVED`), `FR-033` (`APPROVED`), `CBR-005` (`APPROVED`), `CBR-012` (`APPROVED`), `CBR-015` (`APPROVED`), `TSR-010` (`APPROVED`), `TSR-011` (`APPROVED`).
* **Supporting:** `FR-010`–`012` (`APPROVED`), `CBR-002` (`APPROVED`), `CBR-009` (`APPROVED`), `CBR-010` (`APPROVED`), `NFR-001` (`APPROVED`), `NFR-025` (`APPROVED`).
* **Related (`PROPOSED` Contract Extensions):** `FR-002` (`PROPOSED`), `CBR-008` (`PROPOSED`), `CBR-011` (`PROPOSED`), `CBR-016` (`PROPOSED`).

## 12. Related Open Questions
* `Q-004` (API conventions across packages), `Q-007` (Composition & polymorphism strategy), `Q-019` (`sx` exclusion & activation event naming).

## 13. Related Architecture Documents
* [12-COMPONENT-CONTRACT-AND-COMPOSITION-ARCHITECTURE.md](../12-COMPONENT-CONTRACT-AND-COMPOSITION-ARCHITECTURE.md) (`EVRA-DOC-048`)
* [13-STYLING-ARCHITECTURE.md](../13-STYLING-ARCHITECTURE.md) (`EVRA-DOC-049`)
* [15-THEME-ARCHITECTURE.md](../15-THEME-ARCHITECTURE.md) (`EVRA-DOC-051`)
* [17-INTERACTION-AND-STATE-ARCHITECTURE.md](../17-INTERACTION-AND-STATE-ARCHITECTURE.md) (`EVRA-DOC-053`)

## 14. Validation Criteria
* TypeScript check (`tsc --noEmit`) on Phase 05+ components confirms zero `sx` prop exposure, idiomatic `onClick`/`MouseEvent` on Web and `onPress`/`GestureResponderEvent` on Native, and host `ref` forwarding (`CBR-009`–`010`).

## 15. Review History
* `2026-12-16` — `1.0.0` (`PROPOSED`): Initial Phase 02 component API ADR.
* `2026-12-16` — `1.1.0` (`PROPOSED`): Noted decoupling of `ThemeProvider` from `asChild` (`COR-003`), verified exact `PROPOSED` statuses of `FR-002`/`CBR-008`/`CBR-011`/`CBR-016` (`COR-006`), and standardized 20-element ADR template (`COR-007`).
* `2026-12-16` — `1.1.0` (`ACCEPTED`): Explicitly **`ACCEPTED`** by Maintainer (`Ezhil`, Phase 02.3 ruling), affirming `sx` exclusion, Web `onClick` / Native `onPress`, shared state callbacks, bounded compound/slot composition, and mandatory component-level API & platform-difference documentation (`CBR-015`).

## 16. Supersession Information
* Supersedes `SRC-002` `L422` (`sx`) and `SRC-003` `L517` (`onPress` on Web). Status: `ACCEPTED` (`2026-12-16` — `Ezhil`).
