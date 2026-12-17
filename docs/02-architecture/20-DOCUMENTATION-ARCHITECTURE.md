# Documentation Architecture

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-056` |
| **Title** | Documentation Architecture |
| **Version** | `1.2.1` |
| **Status** | `APPROVED` |
| **Owner** | Documentation Engineering Lead & DX Architect |
| **Reviewer** | Maintainer (`Ezhil` — Approved `2026-12-17`) |
| **Created Date** | `2026-12-16` |
| **Updated Date** | `2026-12-17` |
| **Purpose** | Define the consumer and contributor documentation architecture across Markdown specifications, automated TypeScript API extraction, runnable Web/Native examples, accessibility & theming guides, and docs-site synchronization. |
| **Scope** | Specification governance (`docs/00`–`08/`), interactive docs portal (`apps/docs`), and automated documentation parity checks (`NFR-023`–`024`, `DTR-001`–`007`, `DXR-005`–`007`, `DXR-014`). |
| **Related Documents** | [07-DOCUMENTATION-GOVERNANCE.md](../00-overview/07-DOCUMENTATION-GOVERNANCE.md), [12-DOCUMENTATION-AND-TESTING-REQUIREMENTS.md](../01-requirements/12-DOCUMENTATION-AND-TESTING-REQUIREMENTS.md), [19-TESTING-ARCHITECTURE.md](./19-TESTING-ARCHITECTURE.md), [ADR-010](./adr/ADR-010-testing-documentation-and-ci-verification-architecture.md) |
| **Related Requirements** | `FR-043`–`FR-045`, `CBR-004`, `CBR-015`, `NFR-010`, `NFR-023`–`024`, `DXR-005`–`007`, `DXR-011`, `DXR-013`–`014`, `DTR-001`–`007` |

---

## 1. Two-Tier Documentation Ecosystem

EVRA UI separates **internal engineering governance specs** from **consumer-facing developer documentation** while keeping them programmatically synchronized:

```mermaid
flowchart LR
    SPEC["1. Authoritative Specs (docs/04-component-specifications/ EVRA-COMP-xxx + TS Interfaces & JSDoc)"]
    EXT["2. Automated Extractor & Validator (tooling/scripts: TS AST -> API JSON + Link/Metadata Check)"]
    PORTAL["3. Consumer Docs Portal (apps/docs: Component Pages, Prop Tables, Web/Native Examples, Theme & A11y Guides)"]
    EX_CI["4. Example Typecheck Harness (tsc verification against built @evra-ui/* outputs)"]

    SPEC -->|"Validates behavior & platform diff tables"| EXT
    EXT -->|"Feeds generated API prop/default tables"| PORTAL
    PORTAL -->|"Extracts fenced TS/JSX snippets"| EX_CI
```

---

## 2. Synchronized Documentation Pipeline (`NFR-024`, `DTR-001`–`007`)

1. **Single-Source API Reference (`DTR-002`, `CBR-004`, `DXR-005`):** Component prop tables in `apps/docs` are generated or cross-checked via TypeScript AST parsing directly against exported component interfaces and JSDoc `@default` annotations (`NFR-024`), preventing manual doc drift.
2. **Mandatory Component Page Sections (`DTR-001`, `DTR-004`, `DTR-005`, `DXR-006`):** Every stable component documentation page MUST render:
   * Overview, 3-tier classification badge (`STYLED_ONLY` / `STYLED_WITH_BASIC_BEHAVIOR` / `HEADLESS_AND_STYLED`), and anatomy.
   * Side-by-side **Web (React/Next.js)** and **Native (React Native/Expo)** usage examples (`DXR-007`) compiled cleanly in CI (`DTR-003`).
   * Complete TypeScript/JS prop & default table + slot/compound parts reference.
   * **Web vs. Native Differences** table (`CBR-015`: e.g., `onClick` vs. `onPress`, `className` vs. `style`, keyboard vs. touch targets).
   * **Accessibility Guidance** (`DTR-004`: ARIA roles, keyboard map, consumer `aria-label`/label obligations, VoiceOver/TalkBack behavior).
   * **Customization & Theming Hooks** (CSS custom properties `--evra-*`, native `StyleSheet` overrides, or headless primitive usage).
3. **Platform Setup, Theming & Upgrade Guides (`DTR-006`, `DTR-007`, `DXR-013`–`014`):** Dedicated top-level guides document Next.js App Router `'use client'` boundaries & `styles.css` imports, Expo Metro setup, `createTheme()` light/dark/nested providers, contributor spec-first workflows (`DXR-011`), and major/deprecation migration guides (`RCR-005`).
4. **Single Core Docs & Showcase Architecture (`COR-009` / `FND-012`, `EVRA-ADR-010` `ACCEPTED`):** EVRA UI standardizes on **one integrated Next.js/MDX Docs Portal (`apps/docs`)** paired with `apps/nextjs-demo` (Next.js App/Pages RSC smoke suite) and `apps/expo-demo` (Expo Metro smoke suite) as the core workspace documentation and visual verification platform. Storybook (`SRC-002` L512) is **excluded from core workspace infrastructure** (reconciled in `REC-007` / `EVRA-ADR-010`) so visual sandboxes never drift from real Next.js RSC and Metro build behavior; an isolated optional contributor workshop remains out of core maintenance scope unless explicitly approved later.
