# EVRA UI — Component Architecture Classification Standard (`ADR-003` & `Q-020`)

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-150` |
| **Title** | EVRA UI — Component Architecture Classification Standard (`ADR-003` & `Q-020`) |
| **Version** | `1.0.0` |
| **Status** | `APPROVED` |
| **Approved Date** | `2026-12-17` |
| **Approved By** | `Ezhil` *(Maintainer — `DEC-P3-M2-004` `APPROVED`)* |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Software Architect & Selective Hybrid Architecture Lead |
| **Reviewer** | Maintainer (`Ezhil` — Approved `2026-12-17`) |
| **Purpose** | Codify the mandatory component-level classification standard under accepted `EVRA-ADR-003` and ratified decision `DEC-P3-M1-002` (`Q-020`), strictly distinguishing component tiers from taxonomy groupings. |
| **Scope** | Binding assignment rules for `STYLED_ONLY`, `STYLED_WITH_BASIC_BEHAVIOR`, and `HEADLESS_AND_STYLED` across every M2 component specification. |
| **Related Documents** | [ADR-003](../../../02-architecture/adr/ADR-003-selective-hybrid-component-architecture.md), [11-SELECTIVE-HYBRID-COMPONENT-ARCHITECTURE.md](../../../02-architecture/11-SELECTIVE-HYBRID-COMPONENT-ARCHITECTURE.md), [03-M1-2-Q020-RESOLUTION.md](../../phase-m1-2-ratification/03-M1-2-Q020-RESOLUTION.md), [05-PLATFORM-COVERAGE-STANDARD.md](./05-PLATFORM-COVERAGE-STANDARD.md) |
| **Source References** | `EVRA-ADR-003` (`ACCEPTED`), `DEC-P3-M1-002` (`ACCEPT`, `2026-12-17`), `EVRA-DOC-047`, `REC-013`. |

---

## 1. Authoritative Three-Tier Classification Set (`ADR-003`, No Fourth Tier)

Every `EVRA-COMP-NNN` specification **must** be assigned **exactly one** of these three accepted classifications:

1. **`STYLED_ONLY`**
   * **Criteria:** Purely visual presentation, typography, layout containers, or static structural elements with zero meaningful interactive state, keyboard navigation widgets, or overlay focus trapping.
   * **Behavior Rules:** Exposes **no** public headless primitive; stateless Web variants are eligible for zero-hook Next.js Server Component exports (`@evra-ui/react/server`) (`COR-008`, `EVRA-ADR-009`).
   * **Mandatory Prohibition:** Static styled primitives must **never** be wrapped in artificial headless hooks or runtime `'use client'` boundaries unnecessarily.

2. **`STYLED_WITH_BASIC_BEHAVIOR`**
   * **Criteria:** Single-control user triggers or direct inputs with localized state or simple press/focus/disabled/loading suppression (e.g., `Button`, `IconButton`, basic `Input`, `Spinner`, `Progress`, `Image`), where maintaining a separate standalone headless package API adds complexity without justified consumer customization benefit.
   * **Behavior Rules:** Consumes lightweight shared contracts/utilities from `@evra-ui/core` (`useControllableState`, `isInteractive`, `clamp`), maps native `<button>`/`<input>` on Web or `<Pressable>`/`<TextInput>` on Native directly inside `@evra-ui/react` and `@evra-ui/native`, and exposes **no** separate public headless package export.

3. **`HEADLESS_AND_STYLED`**
   * **Criteria:** Complex interactive state machines, multi-part compound sub-components, roving keyboard focus, modal/floating overlay portals, focus trapping/restoration, backdrop/Escape dismissal, or complex accessible widgets (`Dialog`, `Select`, `Combobox`, `Menu`, `Tabs`, `Popover`, `Accordion`, `Drawer`, `DataTable`, `Calendar`, etc.).
   * **Behavior Rules (`REC-013` Strict Boundary Split):**
     * **`@evra-ui/core`:** Pure platform-independent state reducers, controlled/uncontrolled hooks, collection/selection indexing, numeric math (zero DOM, zero RN, zero theme/tokens).
     * **`@evra-ui/headless-web`:** DOM semantics, `FocusScope`, `DismissableLayer` (`Escape` + outside click), roving `tabIndex`, `Portal`, WAI-ARIA bindings.
     * **`@evra-ui/native/headless`:** Zero-style React Native `Pressable` hooks, `Modal`/`onRequestClose`, `hitSlop`, `accessibilityViewIsModal`, `AccessibilityInfo` listeners.
     * **`@evra-ui/react` & `@evra-ui/native`:** Default token-styled compound/slot UI shells bound to the platform headless layer.

---

## 2. Binding Per-Component Rule (`DEC-P3-M1-002` — `Q-020` Resolved)

> **Architecture classification belongs to an individual component, not its category.**

* A single approved category (`CAT-001`–`CAT-050`) may contain components across multiple tiers (for example: `Card` `STYLED_ONLY` vs. `Accordion` `HEADLESS_AND_STYLED` in `CAT-019`; `Table` `STYLED_ONLY` vs. `DataTable` `HEADLESS_AND_STYLED` in `CAT-021`; `Overlay` `STYLED_WITH_BASIC_BEHAVIOR` vs. `Portal` `HEADLESS_AND_STYLED` in `CAT-045`).
* M1 domain summary Field 14 tier notes (`EVRA-DOC-122`–`129`) are advisory only and never lock component-level M2 assignments.

---

## 3. Mandatory Six-Part Classification Justification in Every Spec

Per `DEC-P3-M1-002` Section 4, every `EVRA-COMP-NNN` specification (Section `3` of the template) must document all six items:
1. **Individual Component Classification** (`STYLED_ONLY` | `STYLED_WITH_BASIC_BEHAVIOR` | `HEADLESS_AND_STYLED`).
2. **Classification Rationale** justifying the tier against interaction, state, and focus complexity.
3. **Shared Behavior Responsibilities** (`@evra-ui/core`, `@evra-ui/tokens`, `@evra-ui/theme`).
4. **Web-Specific Behavior Responsibilities** (`@evra-ui/headless-web` / `@evra-ui/react`).
5. **Native-Specific Behavior Responsibilities** (`@evra-ui/native/headless` / `@evra-ui/native`).
6. **Headless Behavior Justification** stating explicitly whether headless extraction is justified (`HEADLESS_AND_STYLED`) or intentionally omitted (`STYLED_ONLY` / `STYLED_WITH_BASIC_BEHAVIOR`).

---

## 4. Non-Interference & Conflict Rules

* Do **not** invent a fourth classification (`HEADLESS_ONLY`, `MIXED`, `UNCLASSIFIED` are prohibited).
* Do **not** modify `EVRA-ADR-003`. Any edge case not cleanly represented under these three tiers must be logged as a formal blocker rather than redefining the ADR.
