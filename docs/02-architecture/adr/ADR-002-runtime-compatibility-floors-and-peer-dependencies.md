# EVRA-ADR-002 — Runtime Compatibility Floors and Peer Dependencies

| Field | Value |
|---|---|
| **ADR Identifier** | `EVRA-ADR-002` |
| **Title** | Platform-Split Runtime Compatibility Floors & Peer Dependencies (`Node.js`, `React`, `Next.js`, `React Native`, `Expo`) |
| **Status** | `PROPOSED` |
| **Date** | `2026-12-16` |
| **Version** | `1.1.0` *(Phase 02.2 Refinement)* |

---

## 1. Context
`EVRA-DOC-006` (`ASM-005`, `Q-001`, `Q-011`, `Q-012`) and `EVRA-DOC-022` deliberately refrained from inventing runtime version floors in Phases 00–01 prior to architectural verification. Phase 02.1 audit (`FND-002`, `COR-002`) identified that Web and Native peer matrices must be cleanly separated and anchored against verified official React, Next.js, Expo, and React Native documentation rather than assumptions.

## 2. Problem Statement
Which candidate compatibility floors and platform-separated `peerDependencies` / `engines` declarations should EVRA UI propose for Maintainer ratification without misrepresenting untested version combinations or blocking Expo SDK 51/52 Metro resolution?

## 3. Decision Drivers
* Require React `>= 18` built-in `useId()` for hydration-safe Web IDs (`PLR-006`) without legacy polyfills (`ASM-005`).
* Separate Web peers (`react`, `react-dom`) from Native peers (`react`, `react-native`, optional `react-native-svg`) cleanly per package (`FND-002`).
* Support Next.js App Router (`14.x` / `15.x`) and Expo managed workflows (`SDK 51` / `52`) cleanly (`PLR-002`, `CON-008`, `PLR-009`).
* Ensure Node `engines` satisfies modern actively maintained LTS toolchains (`PLR-018`).

## 4. Considered Options
* **Option A — Platform-Split Modern Baseline (`PROPOSED` Recommendation, Verified Against `2026-12-16` Official Docs):**
  * **Shared (`@evra-ui/core`):** `peerDependencies: { "react": "^18.2.0 || ^19.0.0" }` (zero `react-dom` / `react-native`).
  * **Web (`@evra-ui/headless-web`, `@evra-ui/react`, Web `@evra-ui/icons`):** `peerDependencies: { "react": "^18.2.0 || ^19.0.0", "react-dom": "^18.2.0 || ^19.0.0" }`; candidate app targets Next.js `14.x` / `15.x` (`https://nextjs.org/docs`, verified `2026-12-16`: Next.js `14` pairs with React `18` and Node `>= 18.17.0`; Next.js `15` requires Node `>= 18.18.0`, supports React `18`/`19` on Pages Router and React `19` on App Router).
  * **Native (`@evra-ui/native`, Native `@evra-ui/icons`):** `peerDependencies: { "react": "^18.2.0", "react-native": ">=0.74.0" }` (`^19.0.0` evaluated as Expo SDKs upgrade); optional `react-native-svg` via `peerDependenciesMeta` (`CBR-013`). Candidate Expo target: Expo SDK `51` (`React Native 0.74`, `React 18.2`/`18.3`) and SDK `52` (`React Native 0.76`, New Architecture default in new projects) per `https://docs.expo.dev` & `https://reactnative.dev` (verified `2026-12-16`). Both keep Metro `unstable_enablePackageExports: false` by default (`SDK 53` / `RN 0.79` enables it by default).
  * **Monorepo & CLI Engine:** `"engines": { "node": ">=20.11.0" }` (`20 LTS` baseline; verified above Next.js `18.17`/`18.18` floors).
* **Option B — React 19 / Next.js 15 / RN 0.76+ Only:** Prematurely excludes production React `18.2+`, Next.js `14`, and Expo SDK `51` applications.
* **Option C — Legacy Support (`React 17` / `RN 0.70` / `Node 18`):** Forces `useId()` fallbacks and maintains EOL Node 18.

## 5. Proposed Decision *(Awaiting Maintainer Ruling)*
**Proposed Recommendation: Option A — Adopt platform-separated peer declarations (`React ^18.2.0 || ^19.0.0` on Web/Core; `React ^18.2.0` + `RN >= 0.74.0` on Native; `Node >= 20.11.0` LTS) paired with top-level Metro legacy fields (`EVRA-ADR-009`).**

*(Candidate version floors remain **`PROPOSED`** awaiting Maintainer ruling on `Q-001`, `Q-011`, and `Q-012`.)*

## 6. Rationale
Separating Web and Native peer matrices eliminates false assumptions that React Native `0.74` / Expo SDK `51` runs React `19` concurrently with Next.js `15`, while supporting both React `18` (`forwardRef` compatibility via `CBR-009`) and React `19` on Web avoids alienating either ecosystem. Declaring top-level `"main"`, `"module"`, `"types"`, and `"react-native"` fallback fields prevents Metro failures in RN `0.74`/`0.76` where `unstable_enablePackageExports` defaults to `false`.

## 7. Advantages
* Accurate platform separation between Web (`react-dom` + Next.js `14`/`15`) and Native (`react-native >= 0.74` + Expo `51`/`52`).
* Grounded strictly in verified official Next.js, Expo, and React Native docs (`2026-12-16`).
* Zero React 17 `useId()` hydration polyfill baggage; broad React 18/19 Web adoption.
* Prevents duplicate React copies via strict `peerDependencies` (`DXR-001`).

## 8. Disadvantages
* Web components must retain `React.forwardRef` compatibility for React 18 consumers until a future `MAJOR` raises the floor to React 19 (`CBR-009`).
* CI matrices must verify both React 18 + Next.js 14 and React 19 + Next.js 15, plus Expo Metro bundling.

## 9. Consequences
* Published compatibility matrices (`RCR-008`) may cite ONLY versions actively tested in CI smoke fixtures (`apps/nextjs-demo`, `apps/expo-demo`, `js-smoke`).
* Packages export both `"exports"` and legacy resolution fields (`EVRA-ADR-009`).

## 10. Alternatives Rejected
* **Option B (Cutting-Edge Only):** Unnecessarily drops active React 18 / Next.js 14 / Expo SDK 51 codebases.
* **Option C (Legacy React 17 / Node 18):** Forces hydration workarounds and unsupported EOL runtimes.

## 11. Related Requirements
* **Directly Addressed:** `PLR-001` (`APPROVED`), `PLR-002` (`APPROVED`), `PLR-008` (`APPROVED`), `PLR-009` (`APPROVED`), `PLR-018` (`APPROVED`), `DXR-001` (`APPROVED`), `RCR-008` (`APPROVED`).
* **Supporting:** `FR-037` (`APPROVED`), `FR-038` (`APPROVED`), `FR-047` (`APPROVED`), `NFR-011` (`APPROVED`), `PLR-006` (`APPROVED`), `CBR-009` (`APPROVED`), `CBR-010` (`APPROVED`), `CBR-013` (`APPROVED`).
* **Related:** `PLR-012` (`APPROVED`), `PLR-015` (`APPROVED`), `RCR-003` (`APPROVED`).

## 12. Related Open Questions
* `Q-001` (Supported React Native & Expo floor), `Q-011` (Minimum Node.js runtime baseline), `Q-012` (Web React & Next.js target matrix).

## 13. Related Architecture Documents
* [09-WEB-PLATFORM-ARCHITECTURE.md](../09-WEB-PLATFORM-ARCHITECTURE.md) (`EVRA-DOC-045`)
* [10-NATIVE-PLATFORM-ARCHITECTURE.md](../10-NATIVE-PLATFORM-ARCHITECTURE.md) (`EVRA-DOC-046`)
* [18-BUILD-AND-DISTRIBUTION-ARCHITECTURE.md](../18-BUILD-AND-DISTRIBUTION-ARCHITECTURE.md) (`EVRA-DOC-054`)
* [21-VERSIONING-AND-COMPATIBILITY-ARCHITECTURE.md](../21-VERSIONING-AND-COMPATIBILITY-ARCHITECTURE.md) (`EVRA-DOC-057`)

## 14. Validation Criteria
* CI `pnpm pack` + consumer smoke apps verify Next.js `14.x` (`React 18`), Next.js `15.x` (`React 19`), and Expo SDK `51`/`52` Metro default builds (`RCR-008`).
* Verify `package.json` audit confirms zero `react`, `react-dom`, or `react-native` entries inside `dependencies` (`DXR-001`).

## 15. Review History
* `2026-12-16` — `1.0.0` (`PROPOSED`): Initial Phase 02 compatibility proposal.
* `2026-12-16` — `1.1.0` (`PROPOSED`): Split Web vs. Native `peerDependencies`, added Expo/RN Metro `unstable_enablePackageExports` analysis with `2026-12-16` official external refs (`COR-002` / `FND-002`), and standardized 20-element ADR structure (`COR-007`).

## 16. Supersession Information
* No prior ADR superseded. Remains `PROPOSED` awaiting Maintainer decision on `Q-001`, `Q-011`, `Q-012`.
