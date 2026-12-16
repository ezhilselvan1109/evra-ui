# Versioning and Compatibility Architecture

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-057` |
| **Title** | Versioning and Compatibility Architecture |
| **Version** | `1.1.0` |
| **Status** | `IN_REVIEW` |
| **Owner** | Release & Compatibility Architect |
| **Reviewer** | Maintainer (Pending Review) |
| **Created Date** | `2026-12-16` |
| **Updated Date** | `2026-12-16` |
| **Purpose** | Define semantic versioning mechanics, public API stability invariants, breaking-change and deprecation policies, peer-dependency floor governance (`Q-001`, `Q-011`, `Q-012`), and pre-release compatibility validation. |
| **Scope** | Release governance across all `@evra-ui/*` packages (`ADR-002`, `ADR-011`), preserving open version floors (`Q-001`, `Q-011`, `Q-012`) as explicit `PROPOSED` candidates rather than unapproved baselines. |
| **Related Documents** | [13-RELEASE-AND-COMPATIBILITY-REQUIREMENTS.md](../01-requirements/13-RELEASE-AND-COMPATIBILITY-REQUIREMENTS.md), [09-PLATFORM-AND-COMPATIBILITY-REQUIREMENTS.md](../01-requirements/09-PLATFORM-AND-COMPATIBILITY-REQUIREMENTS.md), [18-BUILD-AND-DISTRIBUTION-ARCHITECTURE.md](./18-BUILD-AND-DISTRIBUTION-ARCHITECTURE.md), [ADR-002](./adr/ADR-002-runtime-compatibility-floors-and-peer-dependencies.md), [ADR-011](./adr/ADR-011-versioning-compatibility-and-supply-chain-governance.md) |
| **Related Requirements** | `FR-005`, `FR-046`–`047`, `NFR-011`–`012`, `NFR-029`–`030`, `PLR-001`–`002`, `PLR-008`–`009`, `PLR-015`, `PLR-018`, `DXR-013`, `DTR-007`, `DTR-014`, `RCR-001`–`RCR-010` |

---

## 1. Semantic Versioning & Release Coordination (`ADR-011` `PROPOSED`)

* **Strict `SemVer` (`RCR-001`, `NFR-029`):** Pre-`1.0.0` releases mark experimental API evolution cleanly; post-`1.0.0` releases preserve full compatibility within a `MAJOR` version (`RCR-002`).
* **Coordinated vs. Independent Versioning (`ADR-011`):** Proposes **synchronized package versioning across the core `@evra-ui/*` suite** (tokens, theme, core, headless, react, native, icons) managed via `Changesets` in `pnpm`, eliminating subtle version-skew bugs between `theme`/`core` contracts and styled UI packages during early ecosystem releases.
* **Stability Boundary (`FR-005`, `NFR-030`, `RCR-002`):** Compatibility promises cover documented public TypeScript/JS exports, component prop contracts, CSS custom-property names (`--evra-*`), and `ThemeSchema` keys — internal unexported files remain private and refactorable across patch/minor releases.

---

## 2. Breaking Change, Deprecation & Migration Policy

1. **Breaking Change Gate (`RCR-003`):** Removing exports, tightening required props, altering visual defaults incompatibly, or raising a `peerDependencies`/`engines.node` floor requires a `MAJOR` bump (or explicit pre-`1.0` minor release note), an ADR/migration entry (`RCR-005`, `DTR-007`), and maintainer approval.
2. **Deprecation Lifecycle (`RCR-004` `PROPOSED`, `DXR-013`):** Prior to major removal, legacy props/APIs first receive `@deprecated` TypeScript JSDoc tags (surfacing IDE strikethrough + replacement pointer) and optional dev-only `console.warn` diagnostics across at least one minor release cycle, except urgent security fixes.
3. **Structured Release Notes & Support Policy (`RCR-006`, `RCR-010` `PROPOSED`):** Every release publishes categorized `CHANGELOG` notes (`Added`, `Changed`, `Deprecated`, `Fixed`, `Breaking Changes`), updates the verified compatibility matrix (`RCR-008`), and clarifies latest-line maintenance vs. post-`1.0` LTS windows (`RCR-010` `PROPOSED`).

---

## 3. Platform Compatibility & Peer-Dependency Governance (`COR-002` / `FND-002`, `Q-001`, `Q-011`, `Q-012`)

EVRA UI strictly **does not invent unverified runtime compatibility claims** (`EVRA-DOC-022` Sec. 1) and **separates Web and Native `peerDependencies`** (`ADR-002` `PROPOSED`):

| Layer / Package Set | Candidate Floor (`PROPOSED` — `ADR-002`) | Official Reference Basis (Verified `2026-12-16`) | Status |
|---|---|---|---|
| **Web (`headless-web`, `react`, `icons`)** | `react`: `^18.2.0 \|\| ^19.0.0`, `react-dom`: `^18.2.0 \|\| ^19.0.0`; Next.js `>= 14.x` / `15.x` | Next.js docs (`https://nextjs.org/docs`): Next.js `14` pairs with React `18` (`Node >= 18.17.0`); Next.js `15` requires `Node >= 18.18.0`, supports React `18`/`19` on Pages Router and ships React `19` support on App Router. | `PROPOSED` (`Q-001`, `Q-012`) |
| **Native (`native`, `icons/native`)** | `react`: `^18.2.0` (`^19.0.0` evaluated as Expo SDKs upgrade); `react-native`: `>= 0.74.0`; Expo SDK `>= 51` (SDK `52` target); `react-native-svg` optional peer | Expo docs (`https://docs.expo.dev`) & React Native docs (`https://reactnative.dev`): Expo SDK `51` targets `React Native 0.74` (`React 18.2`/`18.3`); Expo SDK `52` targets `React Native 0.76` (New Architecture enabled by default on new projects). Both keep Metro `unstable_enablePackageExports` `false` by default (enabled by default in `Expo SDK 53` / `RN 0.79`). | `PROPOSED` (`Q-001`, `Q-012`) |
| **Shared (`core`) & Node Tooling** | `react` peer `^18.2.0 \|\| ^19.0.0` (zero `react-dom`/`react-native`); workspace `engines.node`: `>= 20.11.0` LTS (`PLR-015`) | Exceeds Next.js `14`/`15` minimum Node floors (`18.17.0` / `18.18.0`) on active LTS. | `PROPOSED` (`Q-011`) |

* **Peer Dependency Declaration (`DXR-001`, `RCR-007`):** `react`, `react-dom` (Web only), and `react-native` (Native only, with `react-native-svg` optional via `peerDependenciesMeta` in `@evra-ui/icons`) live strictly in `peerDependencies` — never bundled in `dependencies`.
* **Metro Fallback Compatibility (`FND-002`):** Because RN `0.74`/`0.76` Metro defaults disable `unstable_enablePackageExports`, published packages ship top-level `"main"`, `"module"`, `"types"`, and `"react-native"` fallback fields alongside `"exports"`.
* **Verified Matrix Gate (`NFR-011`, `RCR-008`, `RCR-009`):** Published compatibility tables may list only framework versions actively exercised in automated CI integration builds (`apps/nextjs-demo`, `apps/expo-demo`, and plain `.js` smoke fixtures).
