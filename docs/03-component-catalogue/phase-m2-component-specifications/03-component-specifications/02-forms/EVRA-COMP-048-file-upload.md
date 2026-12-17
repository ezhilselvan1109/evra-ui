# EVRA-COMP-048: FileUpload

## Document Governance Metadata

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-442` |
| **Title** | Component Specification: `FileUpload` (`EVRA-COMP-048`) |
| **Version** | `0.1.0` |
| **Status** | `READY_FOR_REVIEW` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Forms & Attachment Workflow Architect |
| **Reviewer** | `Ezhil` *(Maintainer Review Gate)* |
| **Purpose** | Formal cross-platform engineering contract, TypeScript API, state machine, accessibility standard, token styling, and verification gates for `FileUpload`. |
| **Scope** | Architecture specification only for `EVRA-COMP-048` (`@evra-ui/react + @evra-ui/native (Web-Primary)`) atop frozen baseline `EVRA-DOC-368`; excludes runtime source implementation. |
| **Related Documents** | [00-COMPONENT-SPECIFICATION-INDEX.md](../00-COMPONENT-SPECIFICATION-INDEX.md), [01-SPECIFICATION-DEPENDENCY-REGISTER.md](../99-registers/01-SPECIFICATION-DEPENDENCY-REGISTER.md), [02-M2-3-REQUIREMENTS-TRACEABILITY-MATRIX.md](../99-registers/02-M2-3-REQUIREMENTS-TRACEABILITY-MATRIX.md), [04-M2-2-5-FINAL-CANONICAL-COMPONENT-REGISTRY.md](../../02-component-inventory/05-frozen-inventory-baseline/04-M2-2-5-FINAL-CANONICAL-COMPONENT-REGISTRY.md) |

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
| **Architecture Classification (`ADR-003`)** | `HEADLESS_AND_STYLED` |
| **Platform Coverage (`DOC-151`)** | `WEB_PRIMARY_NATIVE_ADAPTED` |
| **Canonical Package Owner (`ADR-001`)** | `@evra-ui/react + @evra-ui/native (Web-Primary)` |
| **Subpath Export Eligibility** | `@evra-ui/react/file-upload` (client-only (`'use client'`)) & `@evra-ui/native/file-upload` |
| **Related Components & Dependencies** | [`EVRA-COMP-011` (`Button`)](../01-foundation/EVRA-COMP-011-button.md), [`EVRA-COMP-012` (`IconButton`)](../01-foundation/EVRA-COMP-012-icon-button.md), [`EVRA-COMP-016` (`Icon`)](../01-foundation/EVRA-COMP-016-icon.md), [`EVRA-COMP-018` (`Surface`)](../01-foundation/EVRA-COMP-018-surface.md), [`EVRA-COMP-093` (`Progress`)](../05-feedback/EVRA-COMP-093-progress.md), [`EVRA-COMP-145` (`LiveRegion`)](../08-infrastructure/EVRA-COMP-145-live-region.md) |
| **Absorbed Aliases (`EVRA-DOC-369`)** | `CAND-064 (FileInput)` |
| **Retired Pre-v1 Synonyms (`EVRA-DOC-369`)** | `None` *(zero v1 runtime shims)* |
| **Owned Compound Subcomponents (`EVRA-DOC-370`)** | `FileUpload.FileAttachmentItem` (`FileUploadFileAttachmentItem`) |
| **Authoring Priority Proposal (`DEC-P3-M1-003`)** | `PROPOSED (Wave 3 - Q-021)` |

---

## 2. Purpose and Responsibility

### Primary Purpose
Complete UI workflow wrapper managing selected file queue, MIME/size validation errors, and upload progress UI (no network transport built in). Provides a cross-platform multi-file selection, constraint validation (MIME `accept`, `maxSize`, `maxFiles`), upload progress tracking, and attachment list orchestration component consolidating alias `FileInput` (`EVRA-DOC-369`) and owning `FileUpload.AttachmentItem` (`EVRA-DOC-370`).

### Architectural Boundaries & Invariants
* **Ownership Boundary:** Owns file queue validation, MIME/byte-size filtering, upload status metadata binding, and compound subpart `FileUpload.FileAttachmentItem` (`FileAttachmentItem` `CAND-065`).
* **Explicit Non-Goals:** Does NOT implement full-screen drag-and-drop visual drop zones (`EVRA-COMP-049` `Dropzone` composes atop `FileUpload` primitives) or multipart HTTP network transport.
* **Cross-Platform Fidelity:** Adapts cleanly from native HTML `<input type='file'>` on Web to an injected/consumer-bridged document picker callback (`onPickFiles`) on React Native (`WEB_PRIMARY_NATIVE_ADAPTED`).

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
| **Accessibility** | Integrates `FormField` `aria-describedby` / `FormErrorMessage` + `LiveRegion` polite announcements for added/rejected/removed files | Visible trigger `Button` describes constraints (`accept`, `maxSize`); removed item restores focus to trigger or next sibling attachment row (`A11Y-014`) | `accessibilityRole='button'` trigger + announced rejection messages via `AccessibilityInfo.announceForAccessibility` |
| **Styling** | Semantic token roles (`@evra-ui/tokens`, `@evra-ui/theme`) | CSS Modules (`@layer evra`) + `--evra-file-upload-*` vars | Static `StyleSheet.create` attachment card + `Progress` bar row cached via `themeCacheKey` |
| **Testing** | Vitest pure contract + StrictMode invariant checks | Vitest + RTL + `vitest-axe` + Playwright SSR/WCAG | Jest + RNTL mock `onPickFiles` resolution, constraint rejection handling, and item removal focus/announcement assertions |

---

## 4. Public API

* **Export Names:** Named `FileUpload` (`@evra-ui/react/file-upload`, `@evra-ui/native/file-upload`), compound members: `FileUpload.FileAttachmentItem`; RSC entry: Client-only (`'use client'`) stateful queue & file-picker trigger.
* **Required vs. Optional Props & `@default` Contracts:**

| Prop | Owner (`Shared`/`Web`/`Native`) | Type | Required | Default | Description |
|---|---|---|---|---|---|
| `files` | `Shared` | `readonly UploadedFileRecord[]` | `No` | `-` | Controlled array of active file records (`useControllableState`) |
| `defaultFiles` | `Shared` | `readonly UploadedFileRecord[]` | `No` | `[]` | Initial uncontrolled file array |
| `accept` | `Shared` | `string \| readonly string[]` | `No` | `-` | Allowed MIME types or extensions (e.g., `['image/png', '.pdf']`) |
| `maxFiles` | `Shared` | `number` | `No` | `Infinity` | Maximum total files permitted in queue (`multiple` implied if `> 1`) |
| `maxSizeBytes` | `Shared` | `number` | `No` | `-` | Maximum allowed single file size in bytes before `onReject` fires |
| `multiple` | `Shared` | `boolean` | `No` | `false` | Allows multi-file selection when supported by platform picker |
| `disabled` | `Shared` | `boolean` | `No` | `false` | Disables trigger, item removals, and picker activation (`FR-010`) |
| `onChange` | `Shared` | `(files: UploadedFileRecord[]) => void` | `No` | `-` | Fired synchronously after queue addition or removal |
| `onReject` | `Shared` | `(rejections: FileRejection[]) => void` | `No` | `-` | Fired when files violate `accept`, `maxSizeBytes`, or `maxFiles` |
| `name` | `Web` | `string` | `No` | `-` | HTML `<input type='file'>` form submission field name |
| `capture` | `Web` | `'user' \| 'environment'` | `No` | `-` | Mobile browser camera capture hint forwarded to `<input>` |
| `onPickFiles` | `Native` | `() => Promise<readonly UploadedFileRecord[]>` | `No` | `-` | Required async adapter on React Native (e.g. Expo DocumentPicker bridge) |
| `style` | `Native` | `StyleProp<ViewStyle>` | `No` | `-` | Container ViewStyle override on React Native |

* **Children Contract:** Accepts custom trigger composition plus one or more `FileUpload.AttachmentItem` (`FileUploadFileAttachmentItem`) children, or renders default attachment rows cleanly when omitted.
* **Ref Forwarding Behavior (`CBR-009`–`010`):** Web forwards `ref` to Root `<div role='group'>` container ref (plus optional internal `inputRef` forwarding if requested); Native: Root RN `View` container ref.
* **Polymorphism & Generics (`ADR-007`, `CBR-011`, `CBR-016`):** Bounded `asChild` / `render` slot delegation (`ADR-007`, `CBR-011` `PROPOSED`).
* **Prohibited / Deprecated API Patterns:** Strictly prohibits unstandardized `sx` styling prop (`ADR-007`), component-prefixed props (`fileuploadSize`), Web `onPress` aliases, and pre-v1 retired names (`None`).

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

---

## 5. Events and Callbacks

| Callback | Platform Scope | Signature & Payload | Invocation Conditions & Ordering | Cancellation / Suppression (`FR-010`) |
|---|---|---|---|---|
| `onChange` | `Shared` | `(files: UploadedFileRecord[]) => void` | Fires after valid selected files append or an attachment item is removed. | Suppressed when `disabled={true}`. |
| `onReject` | `Shared` | `(rejections: FileRejection[]) => void` | Fires synchronously whenever any selected item fails `accept`, `maxSizeBytes`, or `maxFiles`. | Suppressed when `disabled={true}`. |
| `onPickFiles` | `Native` | `() => Promise<readonly UploadedFileRecord[]>` | Invoked when Native trigger is pressed; returned items enter the exact same validation pipeline. | Guarded against concurrent calls while promise is pending or `disabled={true}`. |

---

## 6. State and Behavior

* **Internal State:** Manages uncontrolled queue when `files` is undefined plus transient OS picker pending flag and validation summary string for `LiveRegion`.
* **External (Controlled) State:** When `files` prop is supplied, `FileUpload` acts strictly as controlled presenter (`useControllableState`) without mutating internal queue state (`CBR-003`).
* **Controlled vs. Uncontrolled Transitions & Mode-Switch Dev Guard (`FR-007`–`008`, `CBR-003`, `CBR-006`):**

| Current State | Event / Prop Condition | Next State | Callback / Side Effect |
|---|---|---|---|
| `Idle` | Valid file(s) selected within `maxFiles`/`maxSizeBytes` | `QueueUpdated` | Appends file(s), invokes `onChange`, announces `{count} file(s) added` |
| `Idle` | File fails `accept` or `maxSizeBytes` | `Rejected` | Excludes invalid file, invokes `onReject`, announces validation error (`A11Y-020`) |
| `QueueUpdated` | User activates remove inside `FileAttachmentItem` | `Idle / Updated` | Removes item by `id`, invokes `onChange`, restores focus to trigger or next row |

* **Matrix of Special Component States:**
  * `Initial`: Empty queue with enabled selection trigger and optional helper constraint caption (`Max X MB`).
  * `Disabled`: Trigger `Button` and all `FileUpload.FileAttachmentItem` remove controls become inert (`FR-010`).
  * `Read-Only`: Allows viewing attachments while hiding add/remove mutating actions.
  * `Loading`: Per-item `status='uploading'` displays `EVRA-COMP-093` `Progress` indicator inside `FileAttachmentItem`.
  * `Error / Invalid`: Displays item-level error inside `FileAttachmentItem` or field-level error via `EVRA-COMP-020` `FormField`.
  * `Empty / Edge Cases`: Detached `<FileUpload.FileAttachmentItem />` outside `<FileUpload>` throws contextual `Error` (`CBR-012`); duplicate file name selection works cleanly because hidden `<input>` value resets after `onChange`; alias `FileInput` consolidated (`EVRA-DOC-369`).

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

* **Target Standard (`DEC-P1-001`):** Web `WCAG 2.2 Level AA` + `WAI-ARIA 1.2 APG` | Native `React Native Accessibility API` (VoiceOver iOS + TalkBack Android). *(EVRA UI supplies accessible component defaults; final application conformance remains consumer-verified.)*

| Accessibility Dimension | Web Specification | Native Specification |
|---|---|---|
| **Semantic Role & Attributes** | Outer `<div role='group'>` with inner hidden `<input type='file'>`, visible `Button` trigger, and `<ul role='list'>` attachments | Accessible trigger `'button'` + grouped attachment list rows |
| **Accessible Name & Description** | Integrates `FormField` label via `aria-labelledby` / `aria-describedby` constraint hints | `accessibilityLabel` on trigger includes constraint hints; item label includes filename + size + status |
| **State & Value** | `aria-disabled`, `aria-invalid`, and per-item `Progress` `aria-valuenow` | `accessibilityState={{ disabled, busy }}` |
| **Keyboard, Focus Order & Visibility** | Managed focus restoration when `FileAttachmentItem` is deleted | Clear linear traversal across attachments |
| **Target Geometry** | Trigger and item remove `IconButton` meet `SC 2.5.8` | `>= 44x44pt` / `48x48dp` on trigger & remove actions (`A11Y-016`) |
| **Screen Reader & Live Updates** | Integrates `EVRA-COMP-145` `LiveRegion` for `added` / `rejected` / `removed` announcements | `AccessibilityInfo.announceForAccessibility` on file acceptance/rejection |
| **Motion, Contrast & Scaling** | Item progress animations respect `prefers-reduced-motion` | Respects RN `allowFontScaling` and reduced-motion progress flags |

---

## 9. Styling and Theming

* **Layer 1 & 2 Design Token Dependencies (`@evra-ui/tokens` `ADR-006`):** `color.surface.*`, `color.border.*`, `color.danger.*` (rejection), `color.accent.*` (progress), `radius.md`, `space.*`.
* **Layer 3 Component CSS Variables (Web `@evra-ui/react`):** `--evra-file-upload-gap`, `--evra-file-upload-item-bg`, `--evra-file-upload-item-border`, `--evra-file-upload-radius` inside `@layer evra`.
* **Theme Modes (`light` / `dark` / `system`, `ADR-005`):** Semantic light/dark token pairs validated by `@evra-ui/theme` `calculateContrastRatio` (`>= 4.5:1` text, `>= 3:1` UI borders/focus rings) synchronized with pre-hydration SSR attribute resolution.
* **Variants, Sizes, Density & Slots:** Sizes: `sm`, `md`, `lg`; Attachment row states: `idle`, `uploading`, `uploaded`, `error`; consolidated alias: `FileInput` (`CAND-064`, `EVRA-DOC-369`).
* **Style Customization API:** `className` + `--evra-file-upload-*` CSS custom properties inside `@layer evra` CSS Modules (Web); `style` (`StyleProp<ViewStyle>`) + `ThemeProvider` token overrides (`ADR-005` — zero runtime CSS-in-JS or `sx`)
* **Native `StyleSheet` Responsibilities (`ADR-005`):** Static `StyleSheet.create` attachment item row, metadata column, and action spacing cached via `themeCacheKey`.

---

## 10. Composition

* **Parent / Child & Compound Sub-Components:**
  * **`FileUpload.FileAttachmentItem`** *(also `FileUploadFileAttachmentItem`)*: Renders individual selected/uploaded file metadata row with progress bar and remove action (`CAND-065`, `DEC-M223-Q12`).
* **Named Slots:** `FileUpload.FileAttachmentItem` (`FileAttachmentItem` `CAND-065`), optional `trigger` render element.
* **Provider & Infrastructure Dependencies:** [`EVRA-COMP-011` (`Button`)](../01-foundation/EVRA-COMP-011-button.md), [`EVRA-COMP-012` (`IconButton`)](../01-foundation/EVRA-COMP-012-icon-button.md), [`EVRA-COMP-016` (`Icon`)](../01-foundation/EVRA-COMP-016-icon.md), [`EVRA-COMP-018` (`Surface`)](../01-foundation/EVRA-COMP-018-surface.md), [`EVRA-COMP-093` (`Progress`)](../05-feedback/EVRA-COMP-093-progress.md), [`EVRA-COMP-145` (`LiveRegion`)](../08-infrastructure/EVRA-COMP-145-live-region.md)
* **Composition Restrictions (`EVRA-DOC-043`):** Strictly downward DAG composition; circular nesting with peer containers is disallowed and detached subparts throw contextual development errors (`CBR-012`).

---

## 11. Validation and Error Handling

* **Input / Prop Validation & Dev Warnings (`DXR-008`, `NFR-026`):** Warns in dev on React Native if `onPickFiles` is omitted without external file control; throws in dev/runtime if `<FileUpload.FileAttachmentItem>` mounts outside `<FileUpload>` context (`CBR-012`).
* **Invalid Values & Boundary Conditions:** Zero-byte files (`size === 0`) rejected safely when empty files disallowed or validated cleanly; fractional `maxSizeBytes` floored safely; malformed MIME strings matched case-insensitively.
* **SSR / Failure Recovery Boundaries:** Zero module-scope `window`, `document`, or `matchMedia` dereferences during SSR (`PLR-004`–`006`); compatible with parent `EVRA-COMP-150` (`ErrorBoundary`) isolation.

---

## 12. Performance

* **Rendering & Re-Render Behavior:** Client-only (`'use client'`) stateful queue & file-picker trigger; avoid unnecessary closure churn inside hot render paths and preserve stable prop references.
* **Large-Data / Virtualization / Lazy Loading:** Caps DOM row reflow on large queues (`maxFiles`); virtualizes cleanly if embedded inside `ScrollArea` for `50+` items.
* **Bundle & Native Impact:** Tree-shakeable ESM/CJS subpath bundle `@evra-ui/react/file-upload` and `@evra-ui/native/file-upload` (memoized via 14-case canonical `themeCacheKey`); quantitative bundle/render targets remain `TARGET_PENDING` per `DEC-P1-002`.

---

## 13. Testing Strategy (`EVRA-ADR-010`)

* **Pure Unit & State Tests (`Vitest` Node):** Unit-test MIME matching (`.pdf`, `image/*`), `maxSizeBytes`, `maxFiles` overflow, `useControllableState` controlled/uncontrolled parity.
* **Web Component & Interaction Tests (`Vitest + RTL`):** Verify `RTL` `userEvent.upload` fires `onChange`/`onReject`, `<input>` value resets after remove, focus recovers cleanly after deletion, detached `<FileUpload.AttachmentItem>` throws contextual error.
* **Web Accessibility Tests (`vitest-axe` + `Playwright`):** Zero critical/serious `vitest-axe` violations, WCAG `2.2 AA` keyboard focus order, `2.4.11` focus-not-obscured check, and `2.5.8` bounding-box check (`>= 24x24` CSS px or spacing).
* **Native Tests (`Jest + RNTL + Expo Metro`):** Jest + RNTL mock `onPickFiles` resolution, constraint rejection handling, and item removal focus/announcement assertions
* **Type-Level Tests (`tsc --skipLibCheck: false` + `attw`):** Strict verification of exported TS interfaces, `.d.mts`/`.d.cts` dual-format parity, ref types, and exclusion of `sx` / Web-only handlers on Native.
* **Visual / SSR / Consumer Tests (`apps/nextjs-demo`, `apps/expo-demo`):** SSR markup matches client hydration with zero flash-of-unstyled-theme (`ThemeInitScript`) and consistent theme switching.

---

## 14. Measurable Acceptance Criteria

| Criterion Domain | Verifiable Pass Condition | Verification Method |
|---|---|---|
| **Public API & Types** | `FileUpload` compiles cleanly with zero `any` leaks and accurate defaults in both `.d.mts` and `.d.cts` outputs | `tsc --noEmit` + `attw` + `Vitest` |
| **Behavior & State** | State transitions, `FR-010` disabled/loading suppression, and controlled/uncontrolled parity pass 100% | `Vitest` + `RTL` + `RNTL` |
| **Accessibility** | Zero critical/serious `vitest-axe` findings, complete keyboard path, and SC `2.4.11`/`2.5.8` + `A11Y-016` Native hitSlop compliance | `vitest-axe` + `Playwright` + manual audit |
| **Web & Next.js Compatibility** | Renders identically under Next.js SSR + client hydration with zero mismatch warnings | `apps/nextjs-demo` + Playwright |
| **Native & Expo Compatibility** | Bundles cleanly in Expo/Metro for `FileUpload` with static `StyleSheet` parity and valid VoiceOver/TalkBack semantics | `apps/expo-demo` + `RNTL` + `tsc` |
| **Styling & Theming** | Light/dark theme swaps update `--evra-file-upload-*` / `StyleSheet` tokens deterministically while passing contrast checks | Token contrast tests + snapshots |
| **Testing & Documentation** | Exported props match `apps/docs` AST extraction (`docs:validate`) with runnable snippets | `docs:validate` CI gate |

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
