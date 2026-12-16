# EVRA-ADR-007 — Component API, Composition, Event Contracts (`onClick`/`onPress`), `sx` Exclusion & Polymorphism

| Field | Value |
|---|---|
| **ADR Identifier** | `EVRA-ADR-007` |
| **Title** | Platform-Idiomatic Events (`onClick`/`onPress`), `sx` Exclusion, Compound/Slot Composition & Bounded Polymorphism |
| **Status** | `PROPOSED` |
| **Date** | `2026-12-16` |
| **Related Requirements** | `FR-002` (`PROPOSED`), `FR-004`, `FR-006`, `FR-010`–`012`, `FR-033`, `CBR-002`, `CBR-005`, `CBR-008` (`PROPOSED`), `CBR-011` (`PROPOSED`), `CBR-012`, `CBR-015`–`016`, `TSR-010`–`011` |
| **Related Open Questions** | `Q-004`, `Q-007`, `Q-019` |
| **Related Architecture Documents** | [12-COMPONENT-CONTRACT-AND-COMPOSITION-ARCHITECTURE.md](../12-COMPONENT-CONTRACT-AND-COMPOSITION-ARCHITECTURE.md), [13-STYLING-ARCHITECTURE.md](../13-STYLING-ARCHITECTURE.md), [17-INTERACTION-AND-STATE-ARCHITECTURE.md](../17-INTERACTION-AND-STATE-ARCHITECTURE.md) |

---

## 1. Context
Source reconciliation (`EVRA-DOC-004`, `REC-006`, `REC-011`, `EVRA-DOC-006` `Q-007` & `Q-019`) identified key API conflicts across references:
1. `SRC-002` (`L422`) proposed an optional `sx` runtime styling prop (`CONF-005`).
2. `SRC-003` (`L517`) proposed `onPress` as a cross-platform activation callback including Web (`REC-011`), conflicting with native React Web HTML button/anchor attributes (`onClick`, `onKeyDown`, event metadata).
3. Reference ecosystems (`SRC-006`: MUI, Radix UI, Base UI, React Aria, RN Paper, Tamagui) offer competing patterns for composition (`asChild` / `render` prop / `as` generic / compound sub-components).

## 2. Problem Statement
Which event contracts (`onClick` vs. `onPress`), `sx` runtime styling boundary, and composition/polymorphism patterns should govern EVRA UI's public component APIs?

## 3. Decision Drivers
* Zero runtime CSS-in-JS injection (`CON-003`, `NFR-001`, `TSR-010`).
* Idiomatic HTML attributes & TypeScript ergonomics on Web (`FR-006`, `CBR-005`).
* Native `PressableProps` ergonomics on React Native (`FR-012`, `PLR-010`).
* Fast TypeScript typechecking & strict accessible semantic defaults (`NFR-025`, `A11Y-001`).

## 4. Considered Options
1. **`sx` Styling API (`Q-019`):**
   * *Option 1A — Adopt `sx` Runtime Prop:* Requires runtime style hashing/injection on Web, violating `CON-003` & `NFR-001`.
   * *Option 1B — Exclude `sx` Prop:* Styling flows through theme tokens, `--evra-*` CSS variables + `className` (Web), and `StyleSheet`/`style` (Native) (`TSR-010`–`011`).
2. **Activation Callback Contract (`Q-019`, `CBR-005`):**
   * *Option 2A — Universal `onPress` on Web & Native (`SRC-003` L517):* Forces non-standard `onPress` wrappers on `<button>`/`<a>`, surprises React/Next.js developers expecting native `MouseEvent` `onClick`, and interferes with native form `submit`/HTML link defaults.
   * *Option 2B — Unified Shared State Callbacks (`onChange`, `onOpenChange`, `onValueChange`) + Platform-Idiomatic Activation (`onClick` on Web, `onPress` on Native):* Documents exact differences cleanly in Phase 04 `CBR-015` tables.
3. **Composition & Polymorphism (`Q-007`, `FR-002` / `CBR-008` / `CBR-011` `PROPOSED`):**
   * *Option 3A — Polymorphic `as` Generic Prop Everywhere (MUI/Chakra style):* Severely slows TypeScript type inference across 50 categories and invites unsafe tag swaps on ARIA controls.
   * *Option 3B — Bounded Slot/Compound Composition (`Radix` `asChild` / `Base UI` `render` prop on triggers needing custom wrappers; explicit `tag` prop on `Typography`; compound sub-components for `HEADLESS_AND_STYLED`):* Preserves fast TypeScript types (`DXR-003`) and strict accessibility attributes (`A11Y-001`).

## 5. Decision *(Proposed — Awaiting Maintainer Ruling)*
**Proposed Recommendation: Option 1B (Reject `sx`), Option 2B (Platform-Idiomatic `onClick` Web / `onPress` Native with Shared State Callbacks), and Option 3B (Compound/Slot Composition + Bounded `asChild`/`render` Polymorphism).**

*(Note: Promoting `FR-002`, `CBR-008`, `CBR-011`, and `CBR-016` from `PROPOSED` to `APPROVED` remains subject to separate explicit Maintainer ruling on these options.)*

## 6. Rationale
Rejecting `sx` guarantees zero runtime CSS-in-JS. Using `onClick` on Web and `onPress` on Native respects both React ecosystems (`EVRA-DOC-005` Sec. 3) without forcing unnatural Web wrappers, while bounding polymorphism preserves fast IDE autocomplete (`DXR-003`, `DXR-005`) and clean host `ref` types (`CBR-009`–`010`).

## 7. Advantages & Disadvantages
* **Advantages:** Zero CSS runtime bloat; natural Web & Native TypeScript types; avoids TS `as`-prop compiler slowdowns; clear `CBR-015` migration notes.
* **Disadvantages:** Teams porting components across Web and Native map `onClick` <-> `onPress` at JSX call sites rather than sharing identical JSX activation prop names.

## 8. Consequences
* Phase 04 component templates mandate explicit `Web vs. Native Differences` (`CBR-015`) documenting `onClick`/`className` vs. `onPress`/`style`.
* Any future `sx` proposal requires a dedicated superseding ADR evaluating runtime cost (`EVRA-DOC-020` `TSR-010`).

## 9. Alternatives Rejected
* **Option 1A (`sx` prop):** Contradicts CSS Modules + zero runtime CSS baseline (`CON-003`).
* **Option 2A (`onPress` on Web):** Degrades Web React HTML idiomatic interoperability.
* **Option 3A (Universal `as` prop):** Harms TS compilation performance and weakens ARIA guarantees.

## 10. Review / Supersession History
* `2026-12-16` — `1.0.0` (`PROPOSED`): Phase 02 API ADR addressing `Q-004`, `Q-007`, and `Q-019`.
