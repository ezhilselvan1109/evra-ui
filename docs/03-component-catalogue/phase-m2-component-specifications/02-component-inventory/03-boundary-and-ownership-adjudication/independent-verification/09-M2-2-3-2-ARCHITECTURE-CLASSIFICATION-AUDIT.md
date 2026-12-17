# Phase 03 M2.2.3.2 — Architecture Classification & TypeScript Contract Audit (`EVRA-ADR-003`)

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-296` |
| **Title** | Phase 03 M2.2.3.2 — Architecture Classification & TypeScript Contract Audit (`EVRA-ADR-003`) |
| **Version** | `1.0.0` |
| **Status** | `IN_REVIEW` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal TypeScript & Component Tier Architect |
| **Reviewer** | `Ezhil` *(Maintainer — Formal Approval Authority)* |
| **Approval Status** | `PENDING_MAINTAINER_REVIEW` |
| **Source References** | `EVRA-ADR-001`, `EVRA-ADR-003`, `EVRA-DOC-150`, `EVRA-DOC-265`, `EVRA-DOC-280`, `NFR-025` |
| **Scope** | Verify strict 3-tier `EVRA-ADR-003` compliance, zero category-wide cloning, acyclic package boundaries, and concrete TypeScript contract checks. |
| **Purpose** | Verify `35` / `33` / `93` / `1` projected tier arithmetic and illustrate TypeScript contract precision (`Slider`, `HStack`/`VStack`, `OutsidePressDetector`). |

## Change History

| Version | Date | Author | Summary of Change | Approval Status |
|---|---|---|---|---|
| `1.0.0` | `2026-12-17` | Principal TypeScript & Component Tier Architect | Initial independent M2.2.3.2 technical verification & audit deliverable. | `IN_REVIEW` |

---

## 1. Per-Component Tier Arithmetic & Rule Audit (`PASS`)

* Verified directly against primary `M2.2.2` records (`EVRA-DOC-207`–`214`):
  * **`STYLED_ONLY`:** `54` (`M2.2.2`) -> **`35`** (projected retained)
  * **`STYLED_WITH_BASIC_BEHAVIOR`:** `39` (`M2.2.2`) -> **`33`** (projected retained; adds `CAND-021 SplitButton` `Q-M22-043` + `CAND-207 OutsidePressDetector` `Q-M22-035`)
  * **`HEADLESS_AND_STYLED`:** `113` (`M2.2.2`) -> **`93`** (projected retained)
  * **`N/A` (`OUT_OF_SCOPE`):** `1` (`CAND-092 ProductCard`) -> **`1`**
* Zero 4th `HEADLESS_ONLY` tier exists (`Q-M22-044` verified compliant); zero category-level homogeneous tier cloning detected.

---

## 2. TypeScript Contract Verification Illustrations (Section 6)

1. **`Slider` Discriminated Overloads (`Q-M22-008`, `NFR-025`, `M2231-FND-003`):** Preventing an unsound `(v: number | [number, number]) => void` callback on single-thumb consumers requires discriminated overload branches:
```ts
export interface SingleSliderProps {
  range?: false;
  value?: number;
  defaultValue?: number;
  onValueChange?: (value: number) => void;
}
export interface RangeSliderProps {
  range: true;
  value?: readonly [number, number];
  defaultValue?: readonly [number, number];
  onValueChange?: (value: [number, number]) => void;
}
export type SliderProps = SingleSliderProps | RangeSliderProps;
```
2. **Convenience JSX Aliases (`HStack`/`VStack`, `Q-M22-001`):** Narrowing `Omit<StackProps, 'direction'>` guarantees zero conflicting `direction` overrides while pointing to `CAND-002 Stack`'s shared theme slot contract.
3. **Package Boundary Invariant (`EVRA-ADR-001`, `002`):** `Icon` (`@evra-ui/react` / `@evra-ui/native`) imports zero glyphs from `@evra-ui/icons`; `OutsidePressDetector` (`CAT-050`) imports only the platform-agnostic listener coordinator from `@evra-ui/core`.
