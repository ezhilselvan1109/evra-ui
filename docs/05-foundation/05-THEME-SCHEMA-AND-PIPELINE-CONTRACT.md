# Phase 05 — Theme Schema and Token Pipeline Contract

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-592` |
| **Title** | Phase 05 — Theme Schema and Token Pipeline Contract |
| **Version** | `1.1.2` |
| **Status** | `APPROVED` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Purpose** | Specify the proposed design-token schema, reconciled color naming grammar (`EVRA-DOC-050`), Web/Native delivery contracts and draft decisions for pending theme requirements (`TSR-016`, `FR-041`). |
| **Scope** | ThemeSchema alignment, token schema and emission, normalized naming grammar, CSS variables, Native `StyleSheet` mapping, `TSR-016` and `FR-041` decision packages. |
| **Related Documents** | [Governance](./00-PHASE-05-DESIGN-FOUNDATION-GOVERNANCE.md), [Color Palette & Semantic Tokens](./01-COLOR-PALETTE-AND-SEMANTIC-TOKENS.md), [Layer 3 Sub-Scales](./04-LAYER-3-AND-COMPONENT-SUBSCALES.md), [Token architecture](../02-architecture/14-DESIGN-TOKEN-ARCHITECTURE.md), [Theme architecture](../02-architecture/15-THEME-ARCHITECTURE.md), [Styling architecture](../02-architecture/13-STYLING-ARCHITECTURE.md), [Requirements](../01-requirements/07-THEMING-AND-STYLING-REQUIREMENTS.md) |

## Change History

| Version | Date | Author | Summary of Change | Approval Status |
|---|---|---|---|---|
| `1.0.0` | `2026-12-17` | Senior UI Infrastructure Engineer | Initial Phase 05 theme schema, pipeline contract, and `TSR-016`/`FR-041` decision packages (`eef0165`). | `IN_REVIEW` |
| `1.1.0` | `2026-12-17` | Senior UI Infrastructure Engineer | Added Section `10` codifying the unified `colors.*` / `color.*` / `--evra-*` color naming grammar (`EVRA-DOC-050` reconciled), 145-primitive / 84-role Light & Dark emission rules, and Native `rgba` scrim contract. | `IN_REVIEW` |
| `1.1.1` | `2026-12-17` | Senior UI Infrastructure Engineer | Added Historical Reconciliation Addendum clarifying Section `9` historical checklist vs. `EVRA-DOC-597` (`APPROVED`) and preserving `M05.9` runtime exclusion. | `IN_REVIEW` |
| `1.1.2` | `2026-12-17` | Documentation Governance Engineer *(Maintainer Authority: Ezhil)* | Promoted `IN_REVIEW` -> `APPROVED` under `DEC-P5-M058-001` (`ACCEPT_M05_8_CLOSURE`, [`EVRA-DOC-625`](./16-PHASE-05-MAINTAINER-FINAL-DECISION-RECORD.md)); technical content, carried scalar notes, technical risks, and `NOT_TESTED` runtime gates preserved. | `APPROVED` |

## 1. Status and Scope

This is a documentation contract only. It does not create TypeScript source, CSS output, token JSON files, package manifests, or runtime providers. Existing approved `ThemeSchema`, `createTheme()`, `defaultLightTheme`, `defaultDarkTheme`, Web SSR helpers, and Native cache-key contracts remain authoritative.

## 2. Token Schema Contract

The canonical model remains:
- Layer 1: Primitive scales, owned by `@evra-ui/tokens`.
- Layer 2: Semantic roles, owned by `@evra-ui/tokens`.
- Layer 3: Component-local contracts, owned by `@evra-ui/react` and `@evra-ui/native`.

Schema design requirements:
1. Token keys are stable, typed and namespaced by domain.
2. Semantic values reference primitives; component values reference semantic tokens.
3. No raw hex, spacing or shadow literals inside component styles.
4. Light and Dark themes provide complete required semantic role sets.
5. Custom themes deep-merge without mutating defaults.
6. Schema version is explicit and compatibility reviewed.
7. CSS emitter output is deterministic and statically consumable.
8. Native values map to platform-native units and style properties without importing Web CSS.

## 3. Web Pipeline Contract

Future implementation, only after separate authorization:
- Emit static `tokens.css`.
- Use `:root, [data-evra-theme="light"]` for Light defaults and `[data-evra-theme="dark"]` for Dark overrides, preserving EVRA-DOC-050.
- CSS custom properties use `--evra-<domain>-<role>` with deterministic flattening and escaping.
- Component styles remain CSS Modules and `@layer evra`.
- Preserve zero runtime CSS-in-JS.
- Keep reset CSS opt-in and separate from token output.
- SSR and pre-hydration behavior must follow EVRA-DOC-051; do not invent a new provider wrapper strategy.

## 4. Native Pipeline Contract

Future implementation, only after separate authorization:
- Consume typed token objects.
- Resolve styles through React Native `StyleSheet.create`.
- Use platform-aware shadow mapping for iOS and Android.
- Preserve Native theme cache-key serialization rules in EVRA-DOC-051.
- Keep visual size separate from hitSlop.
- Respect `allowFontScaling` and safe-area/keyboard constraints.
- No CSS custom properties or Web-only imports in Native modules.

## 5. Draft Decision Package — TSR-016 Zero-Theme Fallback Safety

Current status: `APPROVED` by Maintainer decision EVRA-DOC-597.

Problem: standalone component rendering without an explicit ThemeProvider needs deterministic, safe defaults while avoiding undefined token access.

Draft recommendation:
- Web and Native components resolve to immutable default Light theme when no provider exists, unless the approved API explicitly selects another mode.
- No component may crash or read undefined semantic tokens because a provider is absent.
- Provider presence must not be required for baseline rendering.
- Explicit consumer theme always takes precedence over fallback.
- Nested provider isolation remains as defined in EVRA-DOC-051.
- System-mode SSR/hydration behavior remains governed by the existing seven-layer contract.

Review risks:
- avoid creating a second fallback source of truth;
- ensure default theme/cache key are referentially stable;
- verify no provider fallback masks invalid custom theme input;
- reconcile Native fallback note already present in EVRA-DOC-051 with requirement status before changing lifecycle.

Decision: **APPROVED** by Maintainer decision EVRA-DOC-597.

## 6. Draft Decision Package — FR-041 TypeScript Theme Module Augmentation

Current status: `APPROVED` by Maintainer decision EVRA-DOC-597.

Draft recommendation:
- expose documented augmentation interfaces only if consumer extension use cases require compile-time custom semantic roles;
- augmentation must not weaken required built-in tokens or permit invalid partial default themes;
- keep the unaugmented default API strict;
- distinguish consumer-defined optional extension keys from required built-in schema keys;
- ensure Web and Native public package types resolve the same shared theme augmentation contract;
- add type tests for augmentation, invalid keys, module resolution and declaration output when implementation is authorized.

Risks:
- global module augmentation can affect all consumers in a TypeScript compilation;
- duplicate declarations across package entry points can drift;
- augmentation should not become a runtime mutation mechanism.

Decision: **APPROVED** by Maintainer decision EVRA-DOC-597.

## 7. Pending Accessibility Requirement Decision Packages

Maintainer decision EVRA-DOC-597 approves the design contracts for all three accessibility proposals:
- `A11Y-011` forced-colors support — **APPROVED**.
- `A11Y-017` Native keyboard/switch navigation — **APPROVED**.
- `A11Y-019` Native reduce-motion change subscription — **APPROVED**.

Implementation and device-level verification remain future engineering work.

## 8. Theme Contract Type Illustration

The following is illustrative documentation, not source code:

```ts
type ThemeMode = "light" | "dark";

interface ThemeSchema {
  mode: ThemeMode;
  tokens: SemanticThemeTokens;
  schemaVersion: string;
}

// Built-in required tokens remain strict.
// Consumer augmentation is optional and separately governed.
```

## 9. Approval Checklist

- [ ] Confirm no conflict with ADR-005 / ADR-006.
- [ ] Approve or reject TSR-016 recommendation.
- [ ] Approve or reject FR-041 recommendation.
- [ ] Approve token schema and naming grammar.
- [ ] Approve Web static CSS output contract.
- [ ] Approve Native token mapping contract.
- [ ] Confirm implementation remains deferred to M05.9 and separate authorization.

---

## 10. Reconciled Multi-Hue Color Naming & Platform Emission Rules (`APPROVED DESIGN CONTRACT`)

### 10.1 Canonical Three-Layer Color Naming Grammar (`DES-PROP-008`)

| Layer | TypeScript Object Accessor | Semantic Token Path | Web CSS Custom Property | Ownership |
|---|---|---|---|---|
| **Layer 1: Primitive** | `colors.<family>[<shade>]` / `colors.<family>.<shade>` (`colors.base.<white\|black>`) | `colors.violet.600`, `colors.red.500`, `colors.slate.900` | `--evra-palette-<family>-<shade>` *(Internal emission only)* | `@evra-ui/tokens` |
| **Layer 2: Semantic** | `theme.tokens.color.<category>.<role>` | `color.surface.canvas`, `color.text.primary`, `color.action.primary.background`, `color.status.success.foreground` | `--evra-color-<kebab-category>-<kebab-role>` | `@evra-ui/tokens` + `@evra-ui/theme` |
| **Layer 3: Component** | Local resolver `tokens.<slot>` | `button.background`, `button.backgroundHover`, `input.border`, `input.borderFocus` | `--evra-<component>-<kebab-slot>` inside `@layer evra` | `@evra-ui/react` & `@evra-ui/native` |

### 10.2 Alignment with `EVRA-DOC-050` (`v1.2.1`)
1. Plural `colors.*` (and `--evra-palette-*` in internal CSS) isolates the `145` Layer 1 primitives cleanly from singular Layer 2 `color.*` (`--evra-color-*`) semantic keys so public theming hooks never expose raw shades as default API.
2. Full-word semantic identifiers (`background`, `backgroundHover`, `backgroundPressed`, `backgroundSolid`, `foreground`, `foregroundSolid`, `status.danger.*`) supersede `EVRA-DOC-050`'s summary shorthand (`bg`/`fg`/`error`) without shipping conflicting duplicate runtime aliases.
3. Native modal overlays resolve `color.overlay.scrimBase` + `opacity.scrim` into pre-computed `StyleSheet`-safe strings (`rgba(2, 6, 24, 0.50)` Light / `rgba(0, 0, 0, 0.70)` Dark) without Web CSS expressions, preserving `EVRA-ADR-005`'s `serializeThemeKey()` cache-key contract across Light, Dark, and custom `createTheme()` overrides.

---

## Historical Reconciliation Addendum (`2026-12-17`)

> [!NOTE]
> Preserves Section `9` above as the historical pre-decision checklist while synchronizing it with Sections `5`–`7`, `10`, and [`EVRA-DOC-597`](./10-PHASE-05-MAINTAINER-APPROVAL-RECORD.md).

1. **Checklist Reconciliation (`TSR-016` & `FR-041`):** The unchecked `- [ ]` items in Section `9` (`v1.0.0` snapshot) predate Maintainer approval. As recorded in Sections `5`–`7` and [`EVRA-DOC-597`](./10-PHASE-05-MAINTAINER-APPROVAL-RECORD.md) (`APPROVED`, `2026-12-17`), `TSR-016` (Zero-Theme Fallback), `FR-041` (strict optional TS theme augmentation), the unified `colors.*` / `color.*` / `--evra-*` grammar, and separate Web CSS / Native `StyleSheet` output contracts are formally **APPROVED** at design-decision level (`ADR-005`/`ADR-006` compliant).
2. **Runtime Pipeline Gate:** Unexecuted build/emission runtime checks (`tokens.css`, TypeScript compilation, CSS deduplication) remain **`NOT_TESTED`** under `M057-RUN-01..02` ([`EVRA-DOC-623`](./14-RUNTIME-VERIFICATION-GATE-REGISTER.md)), and **`M05.9` remains NOT AUTHORIZED**. This document stays `IN_REVIEW` pending final M05.8 Maintainer file-promotion under [`EVRA-DOC-621`](./12-M05-8-FINAL-MAINTAINER-ACCEPTANCE-REPORT.md).

