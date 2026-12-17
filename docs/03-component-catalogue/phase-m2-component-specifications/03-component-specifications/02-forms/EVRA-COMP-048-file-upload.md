# EVRA-COMP-048: FileUpload

## Document Governance Metadata

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-442` |
| **Title** | Component Specification: `FileUpload` (`EVRA-COMP-048`) |
| **Version** | `0.3.0` *(Deep Engineering + Deep Design Specification)* |
| **Status** | `READY_FOR_REVIEW` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Forms & Attachment Workflow Architect |
| **Reviewer** | `Ezhil` *(Maintainer Review Gate)* |
| **Purpose** | Implementation-ready cross-platform engineering contract, complete TypeScript public/compound API, state model, accessibility guarantee, token/CSS/Native styling contract, edge-case matrix, and runnable integration examples for `FileUpload`. |
| **Scope** | Architecture specification only for `EVRA-COMP-048` (`@evra-ui/react + @evra-ui/native (Web-Primary)`) atop frozen Phase 03 baseline `EVRA-DOC-368` (`dbf28327`); excludes runtime production implementation (`Phase 05`). |
| **Related Documents** | [00-COMPONENT-SPECIFICATION-INDEX.md](../00-COMPONENT-SPECIFICATION-INDEX.md), [09-M2-3-ENHANCEMENT-GOVERNANCE-AND-METHODOLOGY.md](../00-governance/09-M2-3-ENHANCEMENT-GOVERNANCE-AND-METHODOLOGY.md), [01-SPECIFICATION-DEPENDENCY-REGISTER.md](../99-registers/01-SPECIFICATION-DEPENDENCY-REGISTER.md), [02-M2-3-REQUIREMENTS-TRACEABILITY-MATRIX.md](../99-registers/02-M2-3-REQUIREMENTS-TRACEABILITY-MATRIX.md) |

## Change History

| Version | Date | Author | Summary of Change | Approval Status |
|---|---|---|---|---|
| `0.1.0` | `2026-12-17` | M2.3 Specification Architect | Initial baseline M2.3 15-section component specification (`e2a51e59`). | `READY_FOR_REVIEW` |
| `0.2.0` | `2026-12-17` | Principal UI Library Architect | Deep-engineering upgrade (`EVRA-DOC-557`): added `C5` complexity rating, `10`-col prop governance (`FROZEN_CONTRACT` vs `PROPOSED`), complete TS compound/generic contracts, controlled/uncontrolled mode matrix, platform adaptation table, bespoke edge cases, API self-review, and runnable TypeScript/Next.js/RN examples. | `READY_FOR_REVIEW` |
| `0.3.0` | `2026-12-17` | Principal Design Systems Architect | Added Section 16 Deep Component Design Specification (`EVRA-DOC-564` M2.3-D: 14-col visual anatomy, layout/geometry tokens, variant/size matrices, 12-col states, motion, Web/RN visual specs & acceptance gates). | `READY_FOR_REVIEW` |

---

## 1. Component Identity

| Field | Value |
|---|---|
| **Component ID** | `EVRA-COMP-048` |
| **Canonical Name** | `FileUpload` |
| **Subpath / Directory Slug** | `file-upload` |
| **Component Status** | `READY_FOR_REVIEW` *(Frozen Inventory `FROZEN_V1`; awaiting Maintainer spec acceptance)* |
| **Category** | `CAT-013` — File Upload & Dropzones |
| **Domain** | `02 — Forms` |
| **Provenance** | `SOURCE_DERIVED` (`SRC-003` L575) |
| **Architecture Classification (`ADR-003`)** | `HEADLESS_AND_STYLED` *(Immutable Frozen Baseline)* |
| **Platform Coverage (`DOC-151`)** | `WEB_PRIMARY_NATIVE_ADAPTED` *(Immutable Frozen Baseline)* |
| **Complexity Tier (`EVRA-DOC-557`)** | `C5` *(Proposed Documentation Enhancement Classification)* |
| **Canonical Package Owner (`ADR-001`)** | `@evra-ui/react + @evra-ui/native (Web-Primary)` |
| **Subpath Export Eligibility** | `@evra-ui/react/file-upload` (client-only (`'use client'`)) & `@evra-ui/native/file-upload` |
| **Related Components & Dependencies** | [`EVRA-COMP-011` (`Button`)](../01-foundation/EVRA-COMP-011-button.md), [`EVRA-COMP-012` (`IconButton`)](../01-foundation/EVRA-COMP-012-icon-button.md), [`EVRA-COMP-016` (`Icon`)](../01-foundation/EVRA-COMP-016-icon.md), [`EVRA-COMP-018` (`Surface`)](../01-foundation/EVRA-COMP-018-surface.md), [`EVRA-COMP-093` (`Progress`)](../05-feedback/EVRA-COMP-093-progress.md), [`EVRA-COMP-145` (`LiveRegion`)](../08-infrastructure/EVRA-COMP-145-live-region.md) |
| **Absorbed Aliases (`EVRA-DOC-369`)** | `CAND-064 (FileInput)` |
| **Retired Pre-v1 Synonyms (`EVRA-DOC-369`)** | `None` *(zero v1 runtime shims)* |
| **Owned Compound Subcomponents (`EVRA-DOC-370`)** | `FileUpload.FileAttachmentItem` (`FileUploadFileAttachmentItem`) |
| **Authoring Priority Proposal (`DEC-P3-M1-003`)** | `PROPOSED (Wave 3 - Q-021)` |
| **Pre-Enhancement Quality Score (`EVRA-DOC-558`)** | `3.4 / 5.0` (`NEEDS_REFINEMENT`) |

---

## 2. Purpose and Responsibility

### Primary Purpose & Problem Solved
Complete UI workflow wrapper managing selected file queue, MIME/size validation errors, and upload progress UI (no network transport built in). Provides a cross-platform multi-file selection, constraint validation (MIME `accept`, `maxSize`, `maxFiles`), upload progress tracking, and attachment list orchestration component consolidating alias `FileInput` (`EVRA-DOC-369`) and owning `FileUpload.AttachmentItem` (`EVRA-DOC-370`).

### Responsibilities vs. Explicit Non-Responsibilities
* **Core Responsibilities:** Owns file queue validation, MIME/byte-size filtering, upload status metadata binding, and compound subpart `FileUpload.FileAttachmentItem` (`FileAttachmentItem` `CAND-065`).
* **Explicit Non-Goals (Out of Boundary):** Does NOT implement full-screen drag-and-drop visual drop zones (`EVRA-COMP-049` `Dropzone` composes atop `FileUpload` primitives) or multipart HTTP network transport.
* **Cross-Platform Design Philosophy:** Adapts cleanly from native HTML `<input type='file'>` on Web to an injected/consumer-bridged document picker callback (`onPickFiles`) on React Native (`WEB_PRIMARY_NATIVE_ADAPTED`).
* **Intended Consumers & Use Cases:** Production React Web SPA/SSR apps, Next.js App Router applications, and React Native / Expo mobile apps requiring predictable accessibility, semantic tokens, and tree-shakeable bundles without CSS-in-JS runtime penalties.

---

## 3. Architecture and Platform Classification (`ADR-003` & `DOC-151`)

### Classification Rationale
* **`ADR-003` Tier (`HEADLESS_AND_STYLED`):** Manages queue state (`controlled` via `files` or `uncontrolled` via `defaultFiles`), per-item validation errors, live region status announcements (`A11Y-020`), and compound context coordination across `FileUpload.FileAttachmentItem`; requires `HEADLESS_AND_STYLED` (`EVRA-ADR-003`).
* **`EVRA-DOC-151` Platform (`WEB_PRIMARY_NATIVE_ADAPTED`):** Web exposes native browser `<input type='file'>` and `DataTransfer` selection natively, whereas React Native lacks a built-in OS file dialog in core RN and delegates file picking via `onPickFiles` adapter; classified `WEB_PRIMARY_NATIVE_ADAPTED` (`EVRA-DOC-151`).

### Three-Way Cross-Platform Separation (`Shared | Web | Native`)

| Layer Dimension | Shared (`@evra-ui/core` / `@evra-ui/tokens` / `@evra-ui/theme`) | Web (`@evra-ui/react` / `@evra-ui/headless-web`) | Native (`@evra-ui/native` / Platform Status) |
|---|---|---|---|
| **Contracts & Types** | `FileUploadSharedProps`, `UploadedFileRecord` (`id`, `name`, `size`, `mimeType`, `progress`, `status`, `error`), `FileRejection` | `FileUploadWebProps` adding hidden `<input type='file'>` forwarding (`accept`, `multiple`, `capture`, `name`) | `FileUploadNativeProps` replacing HTML file input with explicit `onPickFiles?: () => Promise<readonly UploadedFileRecord[]>` adapter callback |
| **State Model** | `useControllableState<readonly UploadedFileRecord[]>` managing selected file list, queue additions/removals, and size/count/MIME validation | `'use client'` hook binding DOM `<input type='file'>` reset on removal so re-selecting the same file works reliably | Async `isPicking` guard preventing duplicate modal picker sheets during pending OS selection |
| **Interaction** | Adding files triggers MIME/size/`maxFiles` validator -> emits valid list via `onChange` and invalid entries via `onReject` | Trigger `Button` activates hidden `<input type='file'>` via keyboard (`Enter`/`Space`) or click; each `FileAttachmentItem` remove `IconButton` announces file removal | Pressing trigger invokes `onPickFiles()`; each `FileUpload.FileAttachmentItem` renders accessible file summary + `44pt/48dp` remove trigger |
| **Accessibility** | Integrates `FormField` `aria-describedby` / `FormErrorMessage` + `LiveRegion` polite announcements for added/rejected/removed files | Visible trigger `Button` describes constraints (`accept`, `maxSize`); removed item restores focus to trigger or next sibling attachment row (`A11Y-014`) | `accessibilityRole='summary'` (`accessibilityState` & `accessibilityLabel` mapped faithfully from shared contract) |
| **Styling** | Layer 1–2 design token keys (`@evra-ui/tokens`, `@evra-ui/theme`) | CSS Modules (`@layer evra`) + `--evra-file-upload-*` vars | Static `StyleSheet.create` attachment card + `Progress` bar row cached via `themeCacheKey` |
| **Testing** | Vitest pure contract + StrictMode invariant checks | Vitest + RTL + `vitest-axe` + Playwright SSR/WCAG | Jest + RNTL mock `onPickFiles` resolution, constraint rejection handling, and item removal focus/announcement assertions |

### Next.js RSC & Hydration Boundary Contract (`PLR-002` / `004` / `005`)
* **Server Component Eligibility:** Client-only (`'use client'`) stateful queue & file-picker trigger.
* **Serialization Rules:** Must execute inside a Client Component boundary (`"use client"`) because callbacks, state hooks, DOM refs, or browser/RN event handlers cannot cross RSC serialization.
* **SSR Safety:** Zero module-scope `window`, `document`, `matchMedia`, or viewport measurements executed during module import or initial render pass.

#### `WEB_PRIMARY_NATIVE_ADAPTED` Explicit Platform Reconciliation (`EVRA-DOC-151`)

| Adaptation Dimension | Contract Classification |
|---|---|
| **Consistent Web & Native Surface** | File validation, `uploadedFileRecord` queue, `maxSizeBytes`, & `accept` filter rules |
| **Native Adapted Strategy** | Delegates OS picker to async `onPickFiles` (`DocumentPicker` adapter) instead of hidden `<input type='file'>` |
| **Unavailable Native Capability** | HTML5 `DataTransfer` & camera `capture` HTML attribute |
| **Architectural Justification** | Core RN intentionally omits synchronous OS filesystem dialogs (`PLR-009`) |

---

## 4. Public API

* **Export Names (Dual Dot & Prefixed Conventions `EVRA-DOC-149`):** `FileUpload`, `FileUpload.FileAttachmentItem` / `FileUploadFileAttachmentItem` via `@evra-ui/react/file-upload` and `@evra-ui/native/file-upload`; RSC eligibility: Client-only (`'use client'`) stateful queue & file-picker trigger.
* **Complete Public Prop Governance Matrix (`10` Required Definitions):**

| Name | Owner | Type | Required | Default | Purpose | Behavior | Constraints | A11y Impact | Stability |
|---|---|---|---|---|---|---|---|---|---|
| `files` | `Shared` | `readonly UploadedFileRecord[]` | `No` | `-` | Controlled array of active file records (`useControllableState`) | Binds `files` directly onto `Shared` structure, label, or controlled state slot | Valid strict TypeScript value; prohibits `sx` style overrides or prefixed duplicate names | Propagates structural/event contract | `FROZEN_CONTRACT` *(v0.2 baseline alignment)* |
| `defaultFiles` | `Shared` | `readonly UploadedFileRecord[]` | `No` | `[]` | Initial uncontrolled file array | Binds `defaultFiles` directly onto `Shared` structure, label, or controlled state slot | Valid strict TypeScript value; prohibits `sx` style overrides or prefixed duplicate names | Propagates structural/event contract | `FROZEN_CONTRACT` *(v0.2 baseline alignment)* |
| `accept` | `Shared` | `string \| readonly string[]` | `No` | `-` | Allowed MIME types or extensions (e.g., `['image/png', '.pdf']`) | Selects `accept` token/branch modifier cleanly inside `Shared` styling/logic layer | Closed union (`string \| readonly string[]`); unknown literal logs dev warning & coerces safely (`DXR-008`) | Propagates structural/event contract | `FROZEN_CONTRACT` *(v0.2 baseline alignment)* |
| `maxFiles` | `Shared` | `number` | `No` | `Infinity` | Maximum total files permitted in queue (`multiple` implied if `> 1`) | Scales `maxFiles` dimension/index/bounds deterministically within `Shared` metrics | Finite JS numeric scalar; non-finite (`NaN`/`Infinity`) clamped cleanly with dev warning | Propagates structural/event contract | `FROZEN_CONTRACT` *(v0.2 baseline alignment)* |
| `maxSizeBytes` | `Shared` | `number` | `No` | `-` | Maximum allowed single file size in bytes before `onReject` fires | Scales `maxSizeBytes` dimension/index/bounds deterministically within `Shared` metrics | Finite JS numeric scalar; non-finite (`NaN`/`Infinity`) clamped cleanly with dev warning | Propagates structural/event contract | `FROZEN_CONTRACT` *(v0.2 baseline alignment)* |
| `multiple` | `Shared` | `boolean` | `No` | `false` | Allows multi-file selection when supported by platform picker | Switches `multiple` state semantics & attributes (`aria-*` / `accessibilityState`) across `Shared` | Strict JS boolean (`false` default); coerces truthy/falsy defensively in dev | Propagates structural/event contract | `FROZEN_CONTRACT` *(v0.2 baseline alignment)* |
| `disabled` | `Shared` | `boolean` | `No` | `false` | Disables trigger, item removals, and picker activation (`FR-010`) | Switches `disabled` state semantics & attributes (`aria-*` / `accessibilityState`) across `Shared` | Strict JS boolean (`false` default); coerces truthy/falsy defensively in dev | Directly controls ARIA / RN accessibility semantics | `FROZEN_CONTRACT` *(v0.2 baseline alignment)* |
| `onChange` | `Shared` | `(files: UploadedFileRecord[]) => void` | `No` | `-` | Fired synchronously after queue addition or removal | Invoked synchronously upon matching `Shared` user/lifecycle transition; zero infinite feedback loops | Invocable callback matching `(files: UploadedFileRecord[]) => void`; omit or memoize to preserve shallow render equality | Propagates structural/event contract | `FROZEN_CONTRACT` *(v0.2 baseline alignment)* |
| `onReject` | `Shared` | `(rejections: FileRejection[]) => void` | `No` | `-` | Fired when files violate `accept`, `maxSizeBytes`, or `maxFiles` | Invoked synchronously upon matching `Shared` user/lifecycle transition; zero infinite feedback loops | Invocable callback matching `(rejections: FileRejection[]) => void`; omit or memoize to preserve shallow render equality | Propagates structural/event contract | `FROZEN_CONTRACT` *(v0.2 baseline alignment)* |
| `name` | `Web` | `string` | `No` | `-` | HTML `<input type='file'>` form submission field name | Binds `name` directly onto `Web` structure, label, or controlled state slot | Valid strict TypeScript value; prohibits `sx` style overrides or prefixed duplicate names | Propagates structural/event contract | `FROZEN_CONTRACT` *(v0.2 baseline alignment)* |
| `capture` | `Web` | `'user' \| 'environment'` | `No` | `-` | Mobile browser camera capture hint forwarded to `<input>` | Selects `capture` token/branch modifier cleanly inside `Web` styling/logic layer | Closed union (`'user' \| 'environment'`); unknown literal logs dev warning & coerces safely (`DXR-008`) | Propagates structural/event contract | `FROZEN_CONTRACT` *(v0.2 baseline alignment)* |
| `onPickFiles` | `Native` | `() => Promise<readonly UploadedFileRecord[]>` | `No` | `-` | Required async adapter on React Native (e.g. Expo DocumentPicker bridge) | Invoked synchronously upon matching `Native` user/lifecycle transition; zero infinite feedback loops | Invocable callback matching `() => Promise<readonly UploadedFileRecord[]>`; omit or memoize to preserve shallow render equality | Propagates structural/event contract | `FROZEN_CONTRACT` *(v0.2 baseline alignment)* |
| `style` | `Native` | `StyleProp<ViewStyle>` | `No` | `-` | Container ViewStyle override on React Native | Binds `style` directly onto `Native` structure, label, or controlled state slot | Valid strict TypeScript value; prohibits `sx` style overrides or prefixed duplicate names | Governs visual contrast/spacing geometry | `FROZEN_CONTRACT` *(v0.2 baseline alignment)* |

* **Children & Slot Contract:** No open `children` passthrough slot — `FileUpload` renders deterministically from structured configuration props (`Section 4`).
* **Ref Forwarding Behavior (`CBR-009`–`010`):** Web forwards `ref` to Root `<div role='group'>` container ref (plus optional internal `inputRef` forwarding if requested); Native: Root RN `View` container ref. Imperative handles (`useImperativeHandle`) intentionally avoided unless documented so DOM/View measurement stays clean.
* **Polymorphism & Generics (`ADR-007`, `CBR-011`, `CBR-016`):** Bounded `asChild` / `render` slot delegation (`ADR-007`, `CBR-011` `PROPOSED`).
* **Prohibited / Deprecated API Patterns:** Strictly forbids unstandardized `sx` styling prop (`ADR-007`), component-prefixed props (`fileuploadSize`), Web `onPress` aliases, and pre-v1 retired names (`None`).

### Complete TypeScript Interface Contract *(Documentation Only — Not Production Code)*

```ts
// Illustrative TypeScript Contract — Documentation Only (NOT Production Implementation)
import type { ReactNode } from 'react';
import type { StyleProp, ViewStyle } from 'react-native';

export type UploadStatus = 'idle' | 'uploading' | 'uploaded' | 'error';

export interface UploadedFileRecord {
  id: string;
  name: string;
  size: number;
  mimeType: string;
  progress?: number;
  status: UploadStatus;
  error?: string;
}

export interface FileRejection {
  name: string;
  reason: 'file-too-large' | 'invalid-type' | 'too-many-files';
}

export interface FileUploadSharedProps {
  files?: readonly UploadedFileRecord[];
  defaultFiles?: readonly UploadedFileRecord[];
  accept?: string | readonly string[];
  maxFiles?: number;
  maxSizeBytes?: number;
  multiple?: boolean;
  disabled?: boolean;
  onChange?: (files: UploadedFileRecord[]) => void;
  onReject?: (rejections: FileRejection[]) => void;
  children?: ReactNode;
}

export interface FileUploadWebProps extends FileUploadSharedProps {
  name?: string;
  capture?: 'user' | 'environment';
  className?: string;
}

export interface FileUploadNativeProps extends FileUploadSharedProps {
  onPickFiles?: () => Promise<readonly UploadedFileRecord[]>;
  style?: StyleProp<ViewStyle>;
}

export interface FileAttachmentItemProps {
  file: UploadedFileRecord;
  onRemove?: (id: string) => void;
  disabled?: boolean;
}
```

#### Runnable TypeScript Usage Examples *(Illustrative Contract — Not Yet Implemented)*

```tsx
// 1. React Web (@evra-ui/react/file-upload)
import { FileUpload } from '@evra-ui/react/file-upload';

export function FileUploadWebExample() {
  return (
    <FileUpload >
  <FileUpload.FileAttachmentItem></FileUpload.FileAttachmentItem>
</FileUpload>
  );
}
```

```tsx
// 2. Next.js Integration (Client Boundary)
// Next.js App Router — Client Component required ('use client')
'use client';
import { FileUpload } from '@evra-ui/react/file-upload';
```

```tsx
// 3. React Native / Expo (@evra-ui/native/file-upload)
import { FileUpload } from '@evra-ui/native/file-upload';

export function FileUploadNativeExample() {
  return (
    <FileUpload />
  );
}
```

---

## 5. Events and Callbacks

| Callback | Platform Scope | Signature & Payload | Invocation Conditions & Exact Ordering | Programmatic Change Rule | Cancellation / Suppression (`FR-010`) |
|---|---|---|---|---|---|
| `onChange` | `Shared` | `(files: UploadedFileRecord[]) => void` | Fires after valid selected files append or an attachment item is removed. | Synchronous (does NOT fire on external controlled prop updates or programmatic resets) | Suppressed when `disabled={true}`. |
| `onReject` | `Shared` | `(rejections: FileRejection[]) => void` | Fires synchronously whenever any selected item fails `accept`, `maxSizeBytes`, or `maxFiles`. | Synchronous (does NOT fire on external controlled prop updates or programmatic resets) | Suppressed when `disabled={true}`. |
| `onPickFiles` | `Native` | `() => Promise<readonly UploadedFileRecord[]>` | Invoked when Native trigger is pressed; returned items enter the exact same validation pipeline. | Synchronous (does NOT fire on external controlled prop updates or programmatic resets) | Guarded against concurrent calls while promise is pending or `disabled={true}`. |

* **Propagation & Sync Safety:** Standard synthetic events bubble naturally unless an explicit inner trigger consumes activation; callbacks never mutate parent props in place.

---

## 6. State and Behavior

* **Internal State:** Manages uncontrolled queue when `files` is undefined plus transient OS picker pending flag and validation summary string for `LiveRegion`.
* **External (Controlled) State:** When `files` prop is supplied, `FileUpload` acts strictly as controlled presenter (`useControllableState`) without mutating internal queue state (`CBR-003`).
* **Controlled vs Uncontrolled Contract (`FR-007`–`008`, `CBR-003`, `CBR-006`):**
  * **State Ownership:** Controlled when primary state prop (`value` / `open` / `checked` / `pressed`) !== `undefined`; uncontrolled internally via `useControllableState` when omitted.
  * **Initial Value & `default*` Mutation Rule:** `default*` props initialize state strictly once on initial mount — runtime mutations to `default*` props in subsequent renders are ignored with zero retroactive reset (`CBR-003`).
  * **External Controlled Sync:** External prop updates reflect immediately in UI **without** firing `onChange`/`onOpenChange` back to parent (`prevents infinite update loops`).
  * **Mode-Switch Development Guard (`FR-007`):** Switching cleanly from `uncontrolled -> controlled` (or vice versa) between renders emits an immediate dev console error identifying `FileUpload` (`CBR-006`).

### Formal State Transition Matrix

| Current State | Event / Prop Condition | Next State | Callback / Side Effect |
|---|---|---|---|
| `Idle` | Valid file(s) selected within `maxFiles`/`maxSizeBytes` | `QueueUpdated` | Appends file(s), invokes `onChange`, announces `{count} file(s) added` |
| `Idle` | File fails `accept` or `maxSizeBytes` | `Rejected` | Excludes invalid file, invokes `onReject`, announces validation error (`A11Y-020`) |
| `QueueUpdated` | User activates remove inside `FileAttachmentItem` | `Idle / Updated` | Removes item by `id`, invokes `onChange`, restores focus to trigger or next row |

### Special Component States
* `Initial`: Mounts `FileUpload` with deterministic `@default` prop values without layout flicker (`PLR-004`).
* `Disabled`: Communicates disabled semantics (`aria-disabled` / `disabled` / `accessibilityState.disabled`) and suppresses interactive callbacks synchronously (`FR-010`).
* `Read-Only`: Not applicable (`FileUpload` carries no editable value buffer).
* `Loading`: Composes seamlessly inside `FileUpload` `Skeleton` / `LoadingOverlay` suspense states.
* `Error / Invalid`: Surfaces invalid inputs cleanly with development warning diagnostics (`DXR-008`) and safe fallback rendering without throwing unhandled exceptions on optional props.

---

## 7. Interaction Contract

### Web Interaction
* **Pointer:** Click on upload `Button` triggers hidden `<input type='file'>` cleanly without nested interactive button-in-button markup.
* **Keyboard:** `Enter`/`Space` on upload trigger opens OS dialog; `Tab` moves across attachment rows and remove `IconButton`s.
* **Focus & Focus Management:** On removing row `i`, focus moves smoothly to row `i+1`, previous row `i-1`, or back to upload trigger (`FocusScope` safe).
* **Browser Requirements:** Never reads `FileReader` or DOM APIs during SSR initial render (`PLR-004`).

### Native Interaction
* **Touch & Press:** Uses `Button` trigger invoking `onPickFiles`; each attachment row remove button guarantees `44x44pt` / `48x48dp` hit bounds (`A11Y-016`).
* **Native Focus & Keyboard/Switch:** VoiceOver/TalkBack navigates trigger -> file rows -> remove actions sequentially.
* **Gestures & Hardware Keys:** Canceling native OS document picker rejects zero items and cleanly resets picking state.
* **Platform Differences (`CBR-015`):** Web wraps native HTML `<input type='file'>`; Native abstracts OS file picking behind `onPickFiles` (`WEB_PRIMARY_NATIVE_ADAPTED`).

---

## 8. Accessibility

* **Target Standard (`DEC-P1-001`):** Web `WCAG 2.2 Level AA` + `WAI-ARIA 1.2 APG` | Native `React Native Accessibility API` (VoiceOver iOS + TalkBack Android). *(EVRA UI enforces accessible contracts by default; shipped app compliance requires consumer integration verification.)*
* **Requirement Level Breakdown:**
  * **Required (`MUST`):** Valid semantic role/tag matching interaction model, non-color distinction (`A11Y-002`), deterministic focus indicator (`>= 3:1`, `SC 2.4.11`), labeled triggers (`FR-036`), and `FR-010` inert suppression.
  * **Recommended (`SHOULD`):** Explicit `aria-describedby` guidance on form/data controls, reduced-motion snap choreography (`A11Y-010`), and descriptive consumer headings.
  * **Platform-Specific (`Web` vs `Native`):** Web implements DOM keyboard roving/traps and WAI-ARIA properties; Native binds OS VoiceOver/TalkBack roles, `accessibilityViewIsModal`, `hitSlop` (`A11Y-016`), and `allowFontScaling` (`A11Y-018`).
  * **Known Limitations & Verification Method:** Verified via `vitest-axe`, `Playwright` keyboard + bounding-box checks (`2.4.11`, `2.5.8`), `RNTL` prop tests, and manual AT sanity sweeps (`NVDA`/`VoiceOver`/`TalkBack`) once Phase 05 implementation begins.

| Accessibility Dimension | Web Specification | Native Specification |
|---|---|---|
| **Semantic Role & Attributes** | Outer `<div role='group'>` with inner hidden `<input type='file'>`, visible `Button` trigger, and `<ul role='list'>` attachments | `accessibilityRole='summary'` |
| **Accessible Name & Description** | Integrates `FormField` label via `aria-labelledby` / `aria-describedby` constraint hints | `accessibilityLabel` on trigger includes constraint hints; item label includes filename + size + status |
| **State & Value** | `aria-disabled`, `aria-invalid`, and per-item `Progress` `aria-valuenow` | `accessibilityState` & `accessibilityLabel` mapped faithfully from shared contract |
| **Keyboard, Focus Order & Visibility** | Managed focus restoration when `FileAttachmentItem` is deleted | Clear linear traversal across attachments |
| **Target Geometry** | Trigger and item remove `IconButton` meet `SC 2.5.8` | `>= 44x44pt` / `48x48dp` on trigger & remove actions (`A11Y-016`) |
| **Screen Reader & Live Updates** | Integrates `EVRA-COMP-145` `LiveRegion` for `added` / `rejected` / `removed` announcements | `AccessibilityInfo.announceForAccessibility` on file acceptance/rejection |
| **Motion, Contrast & Scaling** | Item progress animations respect `prefers-reduced-motion` | Respects RN `allowFontScaling` and reduced-motion progress flags |

---

## 9. Styling and Theming

* **Layer 1 & 2 Design Token Dependencies (`@evra-ui/tokens` `ADR-006`):** `color.surface.*`, `color.border.*`, `color.danger.*` (rejection), `color.accent.*` (progress), `radius.md`, `space.*`. *(Final internal palette key names remain governed strictly by `@evra-ui/tokens`; zero hardcoded arbitrary colors permitted).*
* **Layer 3 Component CSS Variables (Web `@evra-ui/react`):** `--evra-file-upload-gap`, `--evra-file-upload-item-bg`, `--evra-file-upload-item-border`, `--evra-file-upload-radius` inside `@layer evra`.
* **Theme Modes (`light` / `dark` / `system` & High Contrast, `ADR-005`):** Semantic foreground/background pairs verified by `@evra-ui/theme` `calculateContrastRatio` (`>= 4.5:1` body text, `>= 3:1` borders/icons/focus rings); respects `@media (forced-colors: active)` system outline preservation.

### Visual Configuration & Dimension Semantics
* **Visual Dimensions:** Single structural configuration (`variant`/`size` intentionally omitted to keep `{name}` minimal and predictable per API review criteria).

* **Style Customization API:** `className` + `--evra-file-upload-*` CSS custom properties inside `@layer evra` CSS Modules (Web); `style` (`StyleProp<ViewStyle>`) + `ThemeProvider` tokens (`ADR-005`). Zero CSS-in-JS runtime extraction.
* **Native `StyleSheet` Responsibilities (`ADR-005`):** Static `StyleSheet.create` attachment item row, metadata column, and action spacing cached via `themeCacheKey`.

---

## 10. Composition

* **Parent / Child Hierarchy & Compound Sub-Components (`EVRA-DOC-149`, `EVRA-DOC-370`):**
  * **Dual Exports:** `FileUpload`, `FileUpload.FileAttachmentItem` / `FileUploadFileAttachmentItem`
  * **Context Isolation Rule (`CBR-012`):** Compound sub-parts consume shared React Context owned strictly by `<FileUpload>` and throw an explicit diagnostic `Error` if rendered standalone without parent provider.
* **Named Slots:** `FileUpload.FileAttachmentItem` (`FileAttachmentItem` `CAND-065`), optional `trigger` render element.
* **Provider & Infrastructure Dependencies:** [`EVRA-COMP-011` (`Button`)](../01-foundation/EVRA-COMP-011-button.md), [`EVRA-COMP-012` (`IconButton`)](../01-foundation/EVRA-COMP-012-icon-button.md), [`EVRA-COMP-016` (`Icon`)](../01-foundation/EVRA-COMP-016-icon.md), [`EVRA-COMP-018` (`Surface`)](../01-foundation/EVRA-COMP-018-surface.md), [`EVRA-COMP-093` (`Progress`)](../05-feedback/EVRA-COMP-093-progress.md), [`EVRA-COMP-145` (`LiveRegion`)](../08-infrastructure/EVRA-COMP-145-live-region.md)
* **Composition Restrictions (`EVRA-DOC-043`):** Strictly downward DAG dependencies (`EVRA-DOC-551`). Never renders reciprocal circular dependencies against sibling domain components.

---

## 11. Validation and Error Handling

* **Input / Prop Validation & Dev Warnings (`DXR-008`, `NFR-026`):** Warns in dev on React Native if `onPickFiles` is omitted without external file control; throws in dev/runtime if `<FileUpload.FileAttachmentItem>` mounts outside `<FileUpload>` context (`CBR-012`).
* **Invalid Values & Boundary Conditions:** Zero-byte files (`size === 0`) rejected safely when empty files disallowed or validated cleanly; fractional `maxSizeBytes` floored safely; malformed MIME strings matched case-insensitively.
* **SSR / Failure Recovery Boundaries:** Safe SSR execution with zero browser globals during evaluation (`PLR-004`–`006`); integrates safely inside `EVRA-COMP-150` (`ErrorBoundary`).

### Component-Specific Edge-Case Matrix

| Edge-Case Scenario | Triggering Condition | Guaranteed Contract Resolution |
|---|---|---|
| `Disabled/Inert Transition` | Parent sets `disabled=true` mid-interaction | Suppresses active press/drag/input callbacks immediately (`FR-010`) and clears active press ripple |
| `Unmount During Async/Overlay` | Component unmounts while timer/observer/promise pending | Cleans listeners (`AbortController`, `clearTimeout`, `ResizeObserver.disconnect`) leaving zero leaked handlers (`NFR-003`) |
| `StrictMode Double Invocation` | React 18/19 StrictMode mounts -> cleans -> remounts effect | Context registrations (`FocusScope`, `Stack`, `RovingFocusGroup`, `PortalHost`) stay idempotent (`len === 1`) |
| `SSR -> Client Hydration` | Next.js SSR HTML followed by client hydration | Initial DOM attributes (`id` via `React.useId()`, zero `typeof window` branches at render) match 100% (`PLR-004`) |
| `Extreme Text Scaling & RTL` | 200% browser zoom or RN `fontScale=2.0` + RTL `'rtl'` dir | Wraps text gracefully without truncation overlap (`A11Y-018`) and mirrors directional axes via `DirectionProvider` |
| `Detached Compound Child` | Child `FileUpload.FileAttachmentItem` mounted outside `<FileUpload>` | Throws explicit contextual dev/runtime Error citing `FileUpload` root requirement (`CBR-012`) |
| `Rapid Repeated Events / Race` | Fast repeated open/close, clicks, or concurrent async triggers | Latest intent wins via monotonic request/animation sequence without stale closure overwrite |

---

## 12. Performance

* **Rendering & Re-Render Behavior:** Client-only (`'use client'`) stateful queue & file-picker trigger.
* **Algorithmic & Complexity Characteristics (`C5`):** Primary lookup/state transitions execute deterministically (`O(1)` per keystroke/focus step; `O(log N)`–`O(N)` bounded cleanly over item/event collections without quadratic nested loops). Imperative observers (`ResizeObserver`, scroll listeners, document pointer captures) attach strictly while active/mounted and disconnect synchronously on cleanup.
* **Memoization & Render Isolation:** Internal sub-parts subscribe cleanly via sliced selectors/contexts so unrelated parent re-renders never force full list/grid invalidations.
* **Bundle & Native Impact:** Tree-shakeable ESM/CJS subpath bundle `@evra-ui/react/file-upload` and `@evra-ui/native/file-upload` (memoized cleanly via 14-case canonical `themeCacheKey`); quantitative bundle/runtime thresholds remain **`TARGET_PENDING`** (`DEC-P1-002`) — no benchmark budgets are fabricated.

---

## 13. Testing Strategy (`EVRA-ADR-010`)

* **Pure Unit & State Tests (`Vitest` Node):** Unit-test MIME matching (`.pdf`, `image/*`), `maxSizeBytes`, `maxFiles` overflow, `useControllableState` controlled/uncontrolled parity.
* **Web Component & Interaction Tests (`Vitest + RTL`):** Verify `RTL` `userEvent.upload` fires `onChange`/`onReject`, `<input>` value resets after remove, focus recovers cleanly after deletion, detached `<FileUpload.AttachmentItem>` throws contextual error.
* **Web Accessibility Tests (`vitest-axe` + `Playwright`):** Zero critical/serious `vitest-axe` violations, WCAG `2.2 AA` keyboard sequence, SC `2.4.11` non-obscured focus, and SC `2.5.8` bounding-box assertions.
* **Native Tests (`Jest + RNTL + Expo Metro`):** Jest + RNTL mock `onPickFiles` resolution, constraint rejection handling, and item removal focus/announcement assertions
* **Type-Level Tests (`tsc --skipLibCheck: false` + `attw`):** Strict verification of exported TS interfaces, `.d.mts`/`.d.cts` parity, zero unbound generic parameters, and strict exclusion of `sx` / platform-invalid props.
* **Visual / SSR / Consumer Tests (`apps/nextjs-demo`, `apps/expo-demo`):** SSR markup matches hydrated DOM cleanly (`ThemeInitScript`) with zero hydration warnings (`All test suites remain NOT_RUN in M2.3 pending Phase 05 implementation`).

---

## 14. Measurable Acceptance Criteria & API Quality Review

### API Quality Self-Review (`EVRA-DOC-557`)
* **Responsibility & Minimality:** Boundary strictly separated from sibling `02 — Forms` controls (`Section 2`).
* **Type Precision & Generic Safety:** Every exported prop union is explicitly enumerated; generics (`<TData>` / `<TItem>`) and companion interfaces are declared completely in Section 4 (`0` unbound type identifiers).
* **Proposed Enhancements (`PROPOSED` — Pending Maintainer Sign-Off):** Optional `C5` complexity tier annotation and explicit dual compound sub-part interfaces + 10-column prop stability tagging introduced cleanly at revision `0.2.0` without mutating frozen Phase 03 metadata.

| Criterion Domain | Verifiable Pass Condition | Verification Method |
|---|---|---|
| **Public API & Types** | `FileUpload` compiles strictly for TypeScript and plain JS consumers across `.d.mts` & `.d.cts` with zero `any` leaks | `tsc --noEmit` + `attw` + `Vitest` |
| **Behavior & State** | State transitions, `FR-010` suppression, and controlled/uncontrolled mode-switch dev warnings pass 100% | `Vitest` + `RTL` + `RNTL` |
| **Accessibility** | Zero critical/serious `vitest-axe` violations, complete keyboard path, and SC `2.4.11`/`2.5.8` + `A11Y-016` Native hitSlop parity | `vitest-axe` + `Playwright` + manual audit |
| **Web & Next.js Compatibility** | Respects `'use client'` boundary & hydrates cleanly in Next.js SSR | `apps/nextjs-demo` + Playwright |
| **Native & Expo Compatibility** | Bundles cleanly in Expo/Metro for `FileUpload` with static `StyleSheet` parity and valid VoiceOver/TalkBack semantics | `apps/expo-demo` + `RNTL` + `tsc` |
| **Styling & Theming** | Deterministic `--evra-file-upload-*` CSS vars / RN `StyleSheet` tokens reflect `light`/`dark`/custom themes smoothly | Token contrast tests + snapshots |
| **Testing & Documentation** | Exported AST prop signatures match Section 4 matrix & runnable examples typecheck cleanly | `docs:validate` CI gate |

---

## 15. Requirement Traceability (`EVRA-DOC-027` Exact Phase 01 IDs Only)

| Phase 01 Requirement ID | Requirement Title | Status (`EVRA-DOC-035`) | Spec Satisfaction Coverage | Gaps / Open Dependencies |
|---|---|---|---|---|
| `FR-001` | Selective Hybrid Tier Assignment | `APPROVED` | Sections 2, 4, 5, 6 (functional API, props, state, and interaction contract) | None |
| `FR-016` | Router-Agnostic Navigation Components | `APPROVED` | Sections 2, 4, 5, 6 (functional API, props, state, and interaction contract) | None |
| `PLR-009` | Expo Compatibility | `APPROVED` | Sections 3, 4, 7, 14 (platform coverage, RSC boundary, and responsive Web/Native parity) | None |
| `A11Y-014` | Accessible Labels & Hints | `APPROVED` | Sections 7, 8, 13, 14 (WCAG 2.2 AA / WAI-ARIA 1.2 Web + RN Accessibility API) | None |
| `FR-008` | Uncontrolled Mode with Default State | `APPROVED` | Sections 2, 4, 5, 6 (functional API, props, state, and interaction contract) | None |
| `CBR-003` | Controlled & Uncontrolled Consistency | `APPROVED` | Sections 4, 5, 6, 10, 11 (prop naming, controllable state, refs, and failsafe context) | None |
| `CBR-012` | Fail-Fast Context & Misuse Diagnostics | `APPROVED` | Sections 4, 5, 6, 10, 11 (prop naming, controllable state, refs, and failsafe context) | None |
| `A11Y-020` | Accessible Native Feedback & Announcements | `APPROVED` | Sections 7, 8, 13, 14 (WCAG 2.2 AA / WAI-ARIA 1.2 Web + RN Accessibility API) | None |
| `CBR-001` | Component Naming Conventions | `APPROVED` | Sections 4, 5, 6, 10, 11 (prop naming, controllable state, refs, and failsafe context) | None |
| `CBR-002` | Prop API Consistency | `APPROVED` | Sections 4, 5, 6, 10, 11 (prop naming, controllable state, refs, and failsafe context) | None |
| `CBR-009` | Web Ref Forwarding | `APPROVED` | Sections 4, 5, 6, 10, 11 (prop naming, controllable state, refs, and failsafe context) | None |
| `CBR-010` | Native Ref Compatibility | `APPROVED` | Sections 4, 5, 6, 10, 11 (prop naming, controllable state, refs, and failsafe context) | None |
| `CBR-015` | Documented Platform API Differences | `APPROVED` | Sections 4, 5, 6, 10, 11 (prop naming, controllable state, refs, and failsafe context) | None |
| `DXR-008` | Actionable Error & Warning Messages | `APPROVED` | Sections 4, 11, 13, 14 (TypeScript types, JSDoc defaults, and dev warnings) | None |
| `TSR-001` | Canonical Raw Design Tokens | `APPROVED` | Sections 3, 9 (Layer 1–3 semantic tokens, CSS custom properties, and RN theme cache) | None |
| `NFR-003` | 2. Reliability | `APPROVED` | Sections 9, 12, 13 (render boundaries, SSR hydration parity, and StrictMode stability) | None |
| `DTR-001` | Component Documentation Completeness | `APPROVED` | Sections 4, 13, 14 (test suite matrix, AST docgen, and cross-platform snapshots) | None |
| `PLR-001` | React (Web) | `APPROVED` | Sections 3, 4, 7, 14 (platform coverage, RSC boundary, and responsive Web/Native parity) | None |
| `PLR-006` | Hydration Consistency | `APPROVED` | Sections 3, 4, 7, 14 (platform coverage, RSC boundary, and responsive Web/Native parity) | None |
---

## 16. Component Design Specification *(M2.3-D `v0.3.0` — `READY_FOR_REVIEW`)*

### 16.1 Design Intent
* **Visual Role & Representation:** `FileUpload` establishes a clear visual boundary under the **Composite Input / Picker** archetype (`C5` complexity), rendering consistent hierarchy and focus/touch affordances across Web and React Native.
* **Problem Solved & When to Use:** Complete UI workflow wrapper managing selected file queue, MIME/size validation errors, and upload progress UI (no network transport built in). Choose `FileUpload` whenever users need the exact visual grammar defined in Sections `2` & `16.2`.
* **When NOT to Use / Preferred Alternatives:** Evaluate simpler `01-foundation` primitives if formatting/state behaviors of `FileUpload` are not needed, or higher composites in `Forms` when richer workflow chrome is required.

### 16.2 Visual Anatomy

```text
DESIGN SPECIFICATION DIAGRAM — NOT RUNTIME RENDER
FileUploadRoot (ControlRoot)
├── FloatingPopupSurface [Visible when `open=true`]
└── ValidationFocusBorder [Focused or `invalid=true`]
└── CompoundSubparts -> FileUpload.FileAttachmentItem
```

| Part ID | Part Name | Responsibility | Parent | Content | Position | Alignment | Sizing | Spacing | Styling | Visibility | Interaction | Accessibility | Decision Class |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `P01` | `ControlRoot` | Outer wrapper coordinating field alignment, border state & spacing | `None` | Field subparts | Block / inline-flex | Stretch width | `control.height.*` (inputs) or intrinsic stack | `inset.*`, `layout.gap.*` | `surface.*`, `border.*`, `radius.control` | Always visible | Focuses inner control | Field grouping / input semantics | `EXISTING_APPROVED_TOKEN` |
| `P05` | `FloatingPopupSurface` | Elevated listbox/calendar/picker panel mounted inside `Portal` + `Positioner` | `PortalRoot` | `Option` rows / `Calendar` / `FileAttachmentItem` | Collision-aware anchor edge | Trigger width or intrinsic | Max height scroll bounded | Popover `inset.*` | `surface.raised`, `elevation.overlay.popover`, `zIndex.dropdown` | Visible when `open=true` | Arrow/Enter/Escape active | `role='listbox'` / `role='dialog'` | `EXISTING_APPROVED_TOKEN` |
| `P06` | `ValidationFocusBorder` | Combined semantic focus & `aria-invalid` outline indicator | `P01` | Zero content | Control perimeter | Mirrors root radius | `focusRingWidth` / `border.*` | Zero layout shift | `focus.ring` / `status.error.border` (`>= 3:1`) | Focused or `invalid=true` | Non-interactive | Non-color error pair (`A11Y-002`) | `EXISTING_APPROVED_TOKEN` |

### 16.3 Layout and Geometry
* **Root Box Model & Alignment:** Web uses CSS Flexbox/Grid inside `@layer evra`; React Native uses Yoga `View` flex rules keeping deterministic axis flow without margin collapse (`EXISTING_APPROVED_TOKEN`: `inset.*`, `layout.gap.*`).
* **Dimensions, Overflow & Stacking:** Overflow uses explicit scroll/truncation rules without clipping `:focus-visible` focus rings (`SC 2.4.11`); overlay layers bind strictly to `EVRA-DOC-050` `zIndex` tokens (`base < sticky < dropdown < overlay < modal < toast`).
* **Design-Token Gaps (`DESIGN_PROPOSAL`):** Any component-specific optical ratio (divider hairline thickness, checkbox tick stroke, or floating arrow sizing) absent from `EVRA-DOC-050` is logged explicitly as **`DESIGN_PROPOSAL`** awaiting Phase 05 visual token approval (`0` invented hex/pixel magic numbers).

### 16.4 Variants
**`0` Visual Variants (`None`):** `FileUpload` exposes a single canonical visual structural model by deliberate design (`EXISTING_APPROVED_CONTRACT`) — avoiding unnecessary variant fragmentation.

### 16.5 Sizes and Density
**Intrinsic / Container-Bound Sizing:** `FileUpload` derives dimensions cleanly from parent container constraints (`width: 100%` / `flex: 1`) and Layer 1 `space.*` padding scales rather than discrete `sm`/`md`/`lg` button height tiers (`EXISTING_APPROVED_CONTRACT`).

### 16.6 Visual States

| State | Entry Condition | Exit Condition | Visual Appearance | Geometry | Typography | Color Token | Border | Iconography | Motion | Accessibility | Platform Differences |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `Default / Rest` | Mounted cleanly outside interaction | Any pointer/focus/state trigger | Standard Layer 2 surface, border, & foreground contrast | Nominal box (`no jitter`) | `typography.*` baseline | `surface.*`, `text.primary` | `border.subtle` / solid | Standard icons visible | Idle | Readable semantic state | Identical resting tokens across Web CSS & RN StyleSheet |
| `Focus-Visible` | Keyboard `Tab`/arrow moves focus inside component | `Blur` / Escape | Crisp non-obscured outer ring (`>= 3:1` contrast) | Zero layout shift (`outline` / shadow ring) | Unchanged | `focus.ring` | `focusRingWidth` offset border | Unchanged | Instant focus reveal (`16.11`) | `SC 2.4.11` Focus-Not-Obscured verified | Web `:focus-visible` CSS ring vs OS VoiceOver/TalkBack outline |
| `Hover / Pressed` | Web pointer hover / touch `Pressable` press-in | Pointer leave / release | Tinted background shift + slight RN press opacity/ripple | Zero box shift | Unchanged | `action.*.hover` / `pressed` | Stronger subtle border tint | Unchanged | `motion.duration.fast` (`<= 150ms`) | State unchanged on hover alone | Web `@media (hover: hover)` vs Native `android_ripple` / iOS opacity (`no hover on touch`) |
| `Disabled` | `disabled={true}` prop or enclosing `Fieldset`/`Form` | `disabled` returns `false` | Uniform muted foreground & dimmed fill via `opacity.disabled` | No geometry jump | Muted text step | `opacity.disabled` token | Muted border contrast | Dimmed matching text | Instant transition | `aria-disabled`/`disabled` + `FR-010` suppression | Web `cursor: not-allowed` vs RN `accessibilityState.disabled=true` |

### 16.7 Typography and Content
* **Token Family:** `typography.label.* / body.*` (`EXISTING_APPROVED_TOKEN`).
* **Overflow, Wrapping & RTL:** Long localized labels wrap cleanly (`whitespace: normal`) unless `truncate`/`lineClamp` explicitly applied; text flows logically (`text-align: start`) mirroring under `DirectionProvider` RTL while honoring OS `allowFontScaling={true}` (`A11Y-018`).

### 16.8 Iconography and Media
* **Icon & Graphic Rules:** Uses `EVRA-COMP-016` (`Icon`) sized proportionally to adjacent typography step (`icon.size.*` `DESIGN_PROPOSAL`) separated by `layout.gap.*` (`EXISTING_APPROVED_TOKEN`), preserving `aria-hidden='true'` on decorative glyphs (`FR-036`).

### 16.9 Responsive Design
* **Compact Mobile -> Desktop (`breakpoint.xs`–`xl`):** Reflows down to `320px` compact mobile screens without triggering horizontal scroll (`WCAG 1.4.10 Reflow`); multi-item tracks wrap or shrink proportional gaps cleanly using `EVRA-DOC-050` breakpoints.

### 16.10 Theme and Color Behavior
* **Semantic Light & Dark Surfaces (`EXISTING_APPROVED_TOKEN`):** Maps strictly to `EVRA-DOC-050` Layer 2 semantic roles (`surface.*`, `text.*`, `border.*`, `action.*`, `status.*`, `focus.ring`) paired cleanly via `@evra-ui/theme` `calculateContrastRatio` (`>= 4.5:1` text / `>= 3:1` borders & focus outlines).
* **Component Layer 3 Variables (`DESIGN_PROPOSAL`):** `--evra-file-upload-bg`, `--evra-file-upload-fg`, `--evra-file-upload-border`, `--evra-file-upload-radius` default directly to Layer 2 semantic tokens (`EVRA-ADR-006`).
* **High Contrast (`forced-colors`):** Preserves crisp system `1px solid CanvasText` / `Highlight` outline visibility so active and focus states never disappear.

### 16.11 Motion and Transitions
* **Motion Applicability (`None`):** Static structural/presentational render (`0` animated transition loops allocated cleanly).

### 16.12 Composition and Customization

```mermaid
%% DESIGN SPECIFICATION DIAGRAM — NOT RUNTIME RENDER
flowchart TB
    Root["FileUpload (EVRA-COMP-048)"]
    Root --> P1["FileUpload.FileAttachmentItem"]
    Root -. uses .-> D1["EVRA-COMP-011: Button"]
    Root -. uses .-> D2["EVRA-COMP-012: IconButton"]
    Root -. uses .-> D3["EVRA-COMP-016: Icon"]
    Root -. uses .-> D4["EVRA-COMP-018: Surface"]
    Root -. uses .-> D5["EVRA-COMP-093: Progress"]
```

* **Customization Boundary:** Consumers extend styles safely via `className` + `--evra-file-upload-*` CSS custom properties (Web) or `style` + `ThemeProvider` overrides (Native) cleanly preserving core state & accessibility invariants (`ADR-004`/`005`/`007`).

### 16.13 Web Visual Specification
* Renders semantic HTML elements cleanly inside CSS Modules scoped under `@layer evra`, isolating hover effects behind `@media (hover: hover)`, mirroring horizontal insets under `[dir="rtl"]`, and staying `100%` SSR-hydration identical (`PLR-004`).

### 16.14 React Native Visual Specification
* **Native Visual Tree:** Builds clean React Native `View` / `Text` / `Pressable` / `Modal` primitives styled via cached static `StyleSheet.create` (`themeCacheKey` LRU `ADR-005`), distinguishing iOS subtle `shadow*` + press opacity from Android `elevation` + `android_ripple`, respecting `SafeAreaContainer` insets (`PLR-006`), `allowFontScaling` (`A11Y-018`), and `>= 44pt`/`48dp` touch bounds (`A11Y-016`).

### 16.15 Design Examples *(TypeScript — Consistent With Section 4 Contract)*

```tsx
// Visual & Token Customization Scenario (CSS Modules Layer 3 — Web)
import { FileUpload } from '@evra-ui/react/file-upload';

// Semantic variant + Layer 3 CSS variable customization without hardcoded colors
export function FileUploadDesignShowcase() {
  return (
    <div style={{ '--evra-file-upload-radius': 'var(--evra-radius-md)' } as React.CSSProperties}>
      <FileUpload />
    </div>
  );
}

// ANTI-PATTERN — Reject arbitrary inline styles or unregistered 'sx' overrides (ADR-007 / TSR-010)
// <FileUpload sx={{ backgroundColor: '#123456', padding: 13 }} />
```

### 16.16 Visual Acceptance Criteria
1. **Anatomy Completeness:** Every visible part (`P01`–`P06`) renders strictly in documented parent-child hierarchy with conditionally hidden parts cleanly omitted.
2. **Token Discipline:** Zero hardcoded color hex strings or arbitrary spacing literals appear in stylesheets — all values trace cleanly to `EVRA-DOC-050` semantic tokens or registered `DESIGN_PROPOSAL` `--evra-file-upload-*` vars.
3. **State & Focus Clarity:** `:focus-visible` indicator passes `>= 3:1` contrast without clipping (`SC 2.4.11`), and disabled/error states stay visually distinguishable without relying solely on color (`A11Y-002`).
4. **Reflow & Platform Parity:** Layout maintains `0` unintended horizontal overflow at compact `breakpoint.xs` (`320px`) Web viewports and preserves `>= 44pt`/`48dp` RN tap bounds + VoiceOver/TalkBack structure cleanly.
