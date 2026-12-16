# Versioning and Compatibility Architecture

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-057` |
| **Title** | Versioning and Compatibility Architecture |
| **Version** | `1.0.0` |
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

## 3. Platform Compatibility & Peer-Dependency Governance (`Q-001`, `Q-011`, `Q-012`)

EVRA UI strictly **does not invent unverified runtime compatibility claims** (`EVRA-DOC-022` Sec. 1):
* **Candidate Support Floors (`PROPOSED` in [ADR-002](./adr/ADR-002-runtime-compatibility-floors-and-peer-dependencies.md)):** Evaluates actively maintained ecosystems (React `>= 18.2` with React `19` support / React Native `>= 0.74` / Node.js `>= 20.11` LTS / Next.js `>= 14.x` / Expo SDK `>= 51`) **strictly as `PROPOSED` options awaiting Maintainer confirmation**.
* **Peer Dependency Declaration (`DXR-001`, `RCR-007`):** `react`, `react-dom` (Web), and `react-native` (Native) live strictly in `peerDependencies` (never bundled `dependencies`) to prevent duplicate React instance crashes.
* **Verified Matrix Gate (`NFR-011`, `RCR-008`, `RCR-009`):** Published compatibility tables may list only framework versions actively exercised in automated CI integration builds (`apps/nextjs-demo`, `apps/expo-demo`, and plain `.js` smoke fixtures).
