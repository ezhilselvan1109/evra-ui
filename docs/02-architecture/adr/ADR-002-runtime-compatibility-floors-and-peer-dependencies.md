# EVRA-ADR-002 — Runtime Compatibility Floors and Peer Dependencies

| Field | Value |
|---|---|
| **ADR Identifier** | `EVRA-ADR-002` |
| **Title** | Candidate Runtime Compatibility Floors (`Node.js`, `React`, `Next.js`, `React Native`, `Expo`) |
| **Status** | `PROPOSED` |
| **Date** | `2026-12-16` |
| **Related Requirements** | `FR-037`–`038`, `FR-047`, `NFR-011`, `PLR-001`–`002`, `PLR-008`–`009`, `PLR-018`, `CBR-009`–`010`, `DXR-001`, `RCR-003`, `RCR-008` |
| **Related Open Questions** | `Q-001`, `Q-011`, `Q-012` |
| **Related Architecture Documents** | [09-WEB-PLATFORM-ARCHITECTURE.md](../09-WEB-PLATFORM-ARCHITECTURE.md), [10-NATIVE-PLATFORM-ARCHITECTURE.md](../10-NATIVE-PLATFORM-ARCHITECTURE.md), [21-VERSIONING-AND-COMPATIBILITY-ARCHITECTURE.md](../21-VERSIONING-AND-COMPATIBILITY-ARCHITECTURE.md) |

---

## 1. Context
`EVRA-DOC-006` (`ASM-005`, `Q-001`, `Q-011`, `Q-012`) and `EVRA-DOC-022` deliberately avoided inventing minimum supported version ranges during Phase 00–01 before architecture evaluation (`PLR-001`, `PLR-002`, `PLR-008`, `PLR-009`, `PLR-018`).

## 2. Problem Statement
Which candidate compatibility floors and `peerDependencies` / `engines` ranges should EVRA UI propose for maintainer ratification across Node.js, React, Next.js, React Native, and Expo?

## 3. Decision Drivers
* Ensure React `useId()` (React `>= 18.0` SSR hydration determinism, `PLR-006`) and concurrent semantics (`ASM-005`).
* Preserve Expo managed-workflow compatibility (`CON-008`) without outdated React Native legacy bridges.
* Align `engines.node` with modern actively supported LTS lines required by `pnpm` and `Turborepo` (`PLR-018`).
* Avoid dropping widely used stable ecosystems unnecessarily.

## 4. Considered Options
* **Option A — Modern Balanced Baseline (`PROPOSED`):**
  * Node.js Tooling: `>= 20.11.0` (LTS baseline; verified across `20 LTS` & `22 LTS` in CI).
  * React & React DOM: `^18.2.0 || ^19.0.0` (`peerDependencies` supporting React 18 `forwardRef` and React 19 compatibility simultaneously).
  * Next.js Compatibility Target: `>= 14.2.0` (App Router `'use client'` RSC & Pages Router, covering `14.x` & `15.x`).
  * React Native & Expo Compatibility Target: React Native `>= 0.74.0` + Expo SDK `>= 51` (managed workflow pure JS/RN primitives).
* **Option B — Cutting-Edge Only (`React 19+` / `Next.js 15+` / `RN 0.76+` / `Node 22+`):** Drops React `18.2+` and Next.js `14.x` production apps prematurely.
* **Option C — Legacy Support (`React 17+` / `RN 0.70+` / `Node 18`):** Forces `useId()` polyfills (breaking zero-runtime minimalism and increasing hydration bugs) and maintains EOL Node 18.

## 5. Decision *(Proposed — Awaiting Maintainer Ruling)*
**Proposed Recommendation: Option A — Adopt the modern balanced peer/engine candidate floors (`React ^18.2.0 || ^19.0.0`, `RN >= 0.74`, `Next.js >= 14.2`, `Expo SDK >= 51`, `Node >= 20.11 LTS`).**

*(Important: These specific version ranges remain **`PROPOSED`** and unapproved until explicitly ratified by the Maintainer; published compatibility tables under `RCR-008` may claim only versions tested in CI.)*

## 6. Rationale
`React >= 18.2` provides built-in `useId()` (`PLR-006`) while allowing React `19` adopters via `^18.2.0 || ^19.0.0` `peerDependencies`. Using `forwardRef` during the initial `18.2 || 19` window works seamlessly in both React 18 and React 19 (`CBR-009`). Supporting `Node >= 20.11` avoids EOL Node 18 and guarantees native ESM/exports support.

## 7. Advantages & Disadvantages
* **Advantages:** Broad modern adoption across React 18/19, Next.js 14/15, and Expo 51+; zero `useId()` fallback hacks; dual React 18/19 compatibility.
* **Disadvantages:** Requires authoring `forwardRef` wrappers until a future major release (`RCR-003`) moves to a React 19-only floor; CI smoke apps must test both React 18 and React 19 lines.

## 8. Consequences
* Web components retain `forwardRef` compatibility (`CBR-009`) until React 18 support is formally retired in a future major version.
* `pnpm` workspace root will specify `"engines": { "node": ">=20.11.0" }` when Phase 05 scaffolding begins, subject to ADR approval.

## 9. Alternatives Rejected
* **Option B:** Too restrictive for existing React `18.x` / Next.js `14.x` enterprise consumers.
* **Option C:** Introduces unnecessary polyfills and obsolete Node 18 maintenance.

## 10. Review / Supersession History
* `2026-12-16` — `1.0.0` (`PROPOSED`): Initial Phase 02 compatibility proposal addressing `Q-001`, `Q-011`, and `Q-012`.
