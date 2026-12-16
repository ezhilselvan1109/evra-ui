# Package Dependency and Boundary Rules

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-043` |
| **Title** | Package Dependency and Boundary Rules |
| **Version** | `1.0.0` |
| **Status** | `IN_REVIEW` |
| **Owner** | Principal Software Architect |
| **Reviewer** | Maintainer (Pending Review) |
| **Created Date** | `2026-12-16` |
| **Updated Date** | `2026-12-16` |
| **Purpose** | Define the exact allowed and forbidden dependency graph across EVRA UI packages and internal layers, platform isolation guarantees, public vs. internal import boundaries, and automated enforcement mechanisms. |
| **Scope** | Static dependency topology across all proposed packages (`@evra-ui/*`), internal component layering, and consumer import contracts. |
| **Related Documents** | [04-ARCHITECTURE-BASELINE.md](../00-overview/04-ARCHITECTURE-BASELINE.md), [08-PROJECT-BOUNDARIES.md](../00-overview/08-PROJECT-BOUNDARIES.md), [05-MONOREPO-AND-TOOLING-ARCHITECTURE.md](./05-MONOREPO-AND-TOOLING-ARCHITECTURE.md), [06-PACKAGE-ARCHITECTURE.md](./06-PACKAGE-ARCHITECTURE.md), [24-ARCHITECTURE-VALIDATION-AND-ACCEPTANCE.md](./24-ARCHITECTURE-VALIDATION-AND-ACCEPTANCE.md) |
| **Related Requirements** | `FR-003`, `FR-005`, `FR-009`, `FR-039`, `NFR-005`, `NFR-017`–`NFR-018`, `NFR-030`, `PLR-004`, `PLR-014`, `PLR-017`, `DXR-002`, `DTR-013` |

---

## 1. Package Dependency Graph Diagram

```mermaid
flowchart BT
    TOK["Layer 0: @evra-ui/tokens (Zero Deps)"]
    THM["Layer 1: @evra-ui/theme"]
    COR["Layer 2: @evra-ui/core (Pure TS + React Hooks/State Only)"]
    ICN["Layer 2b: @evra-ui/icons (Platform-Split Entries)"]

    HW["Layer 3W: @evra-ui/headless-web (DOM + ARIA + Keyboard/Focus)"]
    HN["Layer 3N: @evra-ui/headless-native (Pressable + RN A11y)"]

    WEB["Layer 4W: @evra-ui/react (Web Styled + CSS Modules + ThemeProvider)"]
    NAT["Layer 4N: @evra-ui/native (Native Styled + StyleSheet + ThemeProvider)"]

    APP_W["Web Consumer App (React / Next.js)"]
    APP_N["Native Consumer App (RN / Expo)"]

    THM --> TOK
    COR --> THM
    COR --> TOK
    ICN --> TOK

    HW --> COR
    HN --> COR

    WEB --> HW
    WEB --> COR
    WEB --> THM
    WEB --> TOK

    NAT --> HN
    NAT --> COR
    NAT --> THM
    NAT --> TOK

    APP_W --> WEB
    APP_W -. "Headless or icon opt-in" .-> HW
    APP_W -. "Icon opt-in" .-> ICN

    APP_N --> NAT
    APP_N -. "Headless or icon opt-in" .-> HN
    APP_N -. "Icon opt-in" .-> ICN
```

---

## 2. Explicit Dependency Matrix

| From Package \ May Depend On | `tokens` | `theme` | `core` | `headless-web` | `headless-native` | `react` | `native` | `icons` | `react-dom` | `react-native` |
|---|---|---|---|---|---|---|---|---|---|---|
| `@evra-ui/tokens` | — | **FORBIDDEN** | **FORBIDDEN** | **FORBIDDEN** | **FORBIDDEN** | **FORBIDDEN** | **FORBIDDEN** | **FORBIDDEN** | **FORBIDDEN** | **FORBIDDEN** |
| `@evra-ui/theme` | **ALLOWED** | — | **FORBIDDEN** | **FORBIDDEN** | **FORBIDDEN** | **FORBIDDEN** | **FORBIDDEN** | **FORBIDDEN** | **FORBIDDEN** | **FORBIDDEN** |
| `@evra-ui/core` | **ALLOWED** | **ALLOWED** | — | **FORBIDDEN** | **FORBIDDEN** | **FORBIDDEN** | **FORBIDDEN** | **FORBIDDEN** | **FORBIDDEN** | **FORBIDDEN** |
| `@evra-ui/headless-web` | Optional | Optional | **ALLOWED** | — | **FORBIDDEN** | **FORBIDDEN** | **FORBIDDEN** | **FORBIDDEN** | **PEER** | **FORBIDDEN** |
| `@evra-ui/headless-native` | Optional | Optional | **ALLOWED** | **FORBIDDEN** | — | **FORBIDDEN** | **FORBIDDEN** | **FORBIDDEN** | **FORBIDDEN** | **PEER** |
| `@evra-ui/react` | **ALLOWED** | **ALLOWED** | **ALLOWED** | **ALLOWED** | **FORBIDDEN** | — | **FORBIDDEN** | Optional | **PEER** | **FORBIDDEN** |
| `@evra-ui/native` | **ALLOWED** | **ALLOWED** | **ALLOWED** | **FORBIDDEN** | **ALLOWED** | **FORBIDDEN** | — | Optional | **FORBIDDEN** | **PEER** |
| `@evra-ui/icons` | Optional | **FORBIDDEN** | **FORBIDDEN** | **FORBIDDEN** | **FORBIDDEN** | **FORBIDDEN** | **FORBIDDEN** | — | Web Entry Only | Native Entry Only |

---

## 3. Intra-Package Component Layering Rules (`SRC-003` Sec. 6 & `FR-003`)

Within `@evra-ui/react` and `@evra-ui/native`, component-to-component imports must remain strictly downward and acyclic:
1. **Primitives / Foundation (`01–06`)** may depend only on `@evra-ui/core`, `@evra-ui/theme`, `@evra-ui/tokens`, and their own platform headless package — **never** on composite Form, Feedback, or Specialized components (`SRC-003` L584–585).
2. **Composite Components (`FR-003`)** (e.g., `IconButton` composing `Button` + `Icon`, `TextField` composing label/input/helper primitives, `AlertDialog` composing `Dialog` + `Button`) import siblings strictly via internal domain-index barrel contracts without bidirectional cycles (`Button` never imports `IconButton` or `AlertDialog`).
3. **Domain-Coupled Exclusion:** Domain compositions such as `ProductCard` (`Q-021`) are prohibited inside any `@evra-ui/*` package (`EVRA-DOC-009` Sec. 4).

---

## 4. Public vs. Internal Import Encapsulation (`FR-005`, `DXR-002`, `NFR-030`)

* **Package `exports` Enforcement:** Every package declares an explicit `"exports"` field in `package.json` mapping only public entry points (e.g., `"."`, `"./<subpath>"`, `"./styles.css"`) and omitting `"./src/*"` or `"./internal/*"` so Node, Next.js, TypeScript (`moduleResolution: "bundler"` / `"nodenext"`), and Metro block deep private path imports (`FR-005`, `DXR-002`).
* **Cross-Package Internal Access Prohibited:** `@evra-ui/react` may import only public entry points of `@evra-ui/core` and `@evra-ui/headless-web` — never relative `../../core/src/...` paths (`NFR-030`).

---

## 5. Automated Boundary Enforcement Strategy (`NFR-005`, `DTR-013`)

Every CI build and lint check validates these boundaries automatically via four layers:
1. **TypeScript `tsconfig` Isolation:** `@evra-ui/tokens`, `@evra-ui/theme`, and `@evra-ui/core` compile with `"lib": ["ES2022"]` (explicitly excluding `"DOM"` and `@types/react-native`), turning any accidental `window`, `document`, `HTMLElement`, or `ViewStyle` reference into a hard compile error (`PLR-014`).
2. **`pnpm` Strict Dependency Graph:** Disables hoisted phantom deps (`shamefully-hoist=false`) so cross-layer imports outside declared package manifests fail resolution immediately.
3. **ESLint / AST Import Restrictions:** `no-restricted-imports` + `eslint-plugin-import` rules enforce zero cycles (`import/no-cycle`) and reject `react-dom`/CSS imports in `native`/`headless-native`, `react-native` imports in `react`/`headless-web`, and intra-component upward imports.
4. **Consumer Bundler Smoke Verification (`DTR-013`):** Automated builds of `apps/nextjs-demo` and `apps/expo-demo` assert packed tarballs resolve cleanly without DOM references in Node SSR or CSS/HTML references in Metro.
