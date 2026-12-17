# EVRA UI — Component Specification Acceptance Checklist (`18` Quality Gates)

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-152` |
| **Title** | EVRA UI — Component Specification Acceptance Checklist (`18` Quality Gates) |
| **Version** | `1.0.0` |
| **Status** | `APPROVED` |
| **Approved Date** | `2026-12-17` |
| **Approved By** | `Ezhil` *(Maintainer — `DEC-P3-M2-006` `APPROVED`)* |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Software Architect & Specification QA Lead |
| **Reviewer** | Maintainer (`Ezhil` — Approved `2026-12-17`) |
| **Purpose** | Enforce all 18 mandatory component-level quality gates (`Section 10`), specification lifecycle states, ADR conflict logging procedures (`Section 11`), and Phase 01 traceability integrity before marking any spec `READY_FOR_REVIEW`. |
| **Scope** | All component specifications authored across M2.3–M2.12 under `03-component-specifications/`. |
| **Related Documents** | [02-COMPONENT-SPECIFICATION-TEMPLATE.md](./02-COMPONENT-SPECIFICATION-TEMPLATE.md), [03-COMPONENT-IDENTITY-AND-NAMING-STANDARD.md](./03-COMPONENT-IDENTITY-AND-NAMING-STANDARD.md), [04-ARCHITECTURE-CLASSIFICATION-STANDARD.md](./04-ARCHITECTURE-CLASSIFICATION-STANDARD.md), [05-PLATFORM-COVERAGE-STANDARD.md](./05-PLATFORM-COVERAGE-STANDARD.md) |
| **Source References** | M2 `Section 10`, `Section 11`, `Section 12`, `EVRA-ADR-001`–`011`, `EVRA-DOC-027` (`186` Phase 01 requirements). |

---

## 1. Specification Lifecycle Statuses

| Status | Permitted Meaning & Transition Rule |
|---|---|
| `DRAFT` | Initial authoring in progress; incomplete gates |
| `IN_REVIEW` | Technical review or Maintainer correction cycle underway |
| `READY_FOR_REVIEW` | Passed all `18` Quality Gates below; awaiting Maintainer acceptance (**maximum status settable without Maintainer approval**) |
| `APPROVED` | **Maintainer-only formal sign-off** (`MANUAL` authorization required — never self-assigned) |
| `BLOCKED` | Unresolved architectural conflict against an accepted ADR (`Sec. 3` below) or missing upstream dependency |
| `DEFERRED` | Explicitly postponed scope per Maintainer ruling (preserving canonical category ownership under `DEC-P3-M1-003`) |

---

## 2. Eighteen Mandatory Quality Gates (`M2-GATE-01` – `M2-GATE-18`)

Every `EVRA-COMP-NNN` specification **must** pass all `18` checks before transitioning to `READY_FOR_REVIEW`:

| Gate ID | Verification Criterion | Concrete Pass Evidence Required |
|---|---|---|
| `M2-GATE-01` | **Unique Component ID** | Sequential unique `EVRA-COMP-NNN` registered in M2.2 inventory (`0` collision with `CAT-NNN` / `EVRA-DOC-NNN`) |
| `M2-GATE-02` | **Unique Canonical Ownership** | Assigned cleanly without duplicating another spec; `ProductCard` stays `OUT_OF_SCOPE` |
| `M2-GATE-03` | **Valid Category Mapping** | References exactly one valid `CAT-001`–`CAT-050` in `EVRA-DOC-121` |
| `M2-GATE-04` | **All 15 Mandatory Sections** | Template Sections `1`–`15` (`6.1`–`6.15`) present cleanly in order |
| `M2-GATE-05` | **Valid `ADR-003` Tier** | Exactly one of `STYLED_ONLY`, `STYLED_WITH_BASIC_BEHAVIOR`, `HEADLESS_AND_STYLED` + 6-item rationale (`DEC-P3-M1-002`) |
| `M2-GATE-06` | **Valid Platform Coverage** | Exactly one of `SHARED_CONTRACT_WEB_NATIVE`, `WEB_PRIMARY_NATIVE_ADAPTED`, `WEB_ONLY`, `NATIVE_ONLY` (`Sec. 7`) |
| `M2-GATE-07` | **Public API Contract** | Named exports, full prop/default table, children/ref/generic/polymorphism rules, illustrative TypeScript interfaces |
| `M2-GATE-08` | **State & Behavior** | Controlled/uncontrolled modes (`useControllableState`), transitions, disabled/loading/error/empty/read-only & edge cases |
| `M2-GATE-09` | **Accessibility** | Web `WCAG 2.2 AA` (`2.4.11`/`2.5.7`/`2.5.8`, WAI-ARIA, keyboard/focus) & Native (`accessibilityRole/State/Label`, `hitSlop`, `allowFontScaling`) |
| `M2-GATE-10` | **Web/Native Separation** | Complete 6-row `Shared \| Web \| Native` table; DOM never leaks to Native/core; `onClick` vs `onPress` kept distinct |
| `M2-GATE-11` | **Styling & Theming** | Layer 1–2 tokens (`ADR-006`), `--evra-<comp>-*` CSS Modules `@layer evra` (`ADR-004`), RN `StyleSheet` + LRU (`ADR-005`), no `sx`/Tailwind |
| `M2-GATE-12` | **Testing Strategy** | `Vitest`/Node, `RTL`, `vitest-axe`, `Playwright`, `Jest`/`RNTL`, `tsc`, & smoke targets matching `ADR-010` |
| `M2-GATE-13` | **Measurable Acceptance Criteria** | Verifiable criteria covering API, behavior, state, a11y, Web, Native, styling, testing, & docs (`0` fake claims) |
| `M2-GATE-14` | **Requirement Traceability** | Maps verbatim Phase 01 req IDs (`EVRA-DOC-027`); never invents req IDs; flags `PROPOSED`/`DEFERRED` (`FR-021`, etc.) & `TARGET_PENDING` (`DEC-P1-002`) |
| `M2-GATE-15` | **Dependencies & Composition** | Downward package & component deps (`EVRA-DOC-043`), slots, compound context guards (`CBR-012`), provider links |
| `M2-GATE-16` | **Zero ADR Conflicts** | Reconciled against all `11` accepted ADRs (`EVRA-ADR-001`–`011`) |
| `M2-GATE-17` | **Zero Unsupported Claims** | `Officially Supported = NONE` (`ADR-002`), `Strict-ESM Edge = UNVERIFIED` (`ADR-009`), zero invented benchmark targets |
| `M2-GATE-18` | **Zero Unresolved Critical/High Issues** | Automated links/tables/fences & editorial review pass cleanly |

---

## 3. ADR Conflict Resolution Protocol (`Section 11`)

Accepted Phase 02 ADRs (`EVRA-ADR-001`–`011`) **must never be silently altered** during M2. If any component requirement or API conflicts with an accepted ADR:
1. Record the conflict explicitly inside M2 validation/review documentation.
2. Identify the affected `EVRA-COMP-NNN`.
3. Cite the exact conflicting `EVRA-ADR-NNN` section.
4. Explain the technical contradiction clearly.
5. Propose a Maintainer resolution path.
6. Leave the accepted ADR unchanged.
7. Mark the affected component specification **`BLOCKED`** pending Maintainer ruling.
